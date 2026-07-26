import os
from annotated_types import doc
from dotenv import load_dotenv
from langchain.schema import Document
from langchain_core.runnables import chain
from streamlit import context
from transformers import AutoTokenizer
from langchain_text_splitters import CharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, OllamaLLM, embeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader , PyMuPDFLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import re
from flask import Flask, render_template, request




#======================================================================================
#CREACION DE LLAVES DE API PARA GOOGLE GENAI Y LANGSMITH
#======================================================================================

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING")
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING")


#======================================================================================
#CREACION DE FUNCIONES PARA CREAR DOCUMENTOS POR SECCION EN VEZ DE CHUNKS, ESTO PERMITE QUE EL RAG SEA MAS PRECISO Y NO SE PIERDA INFORMACION
#======================================================================================
def crear_documentos_por_seccion(texto: str):
    patron = r"(?=\n\d+\.\s*¿?)"
    secciones = re.split(patron, texto)
    documentos = []
    for seccion in secciones:
        seccion = seccion.strip()
        if not seccion:
            continue
        primera_linea = seccion.split("\n")[0]
        numero = None
        coincidencia = re.match(r"(\d+)\.", primera_linea)
        if coincidencia:
            numero = int(coincidencia.group(1))
        documentos.append(
            Document(
                page_content=seccion,
                metadata={
                    "numero": numero,
                    "titulo": primera_linea
                }
            )
        )
    return documentos


#======================================================================================
#CREACION DE LA FUNCION PRINCIPAL QUE EJECUTA TODO EL AGENTE
#======================================================================================
def main():

#creando el modelo
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0,
       # top_p=0.95,
       # top_k=20,
        max_output_tokens=8192,
        google_api_key=GEMINI_API_KEY

)
    
#======================================================================================
    #CARGAMOS EL PDF
#======================================================================================
    print("Cargando PDF...")
    paginas = PyMuPDFLoader("documentos/MANUAL-DEL-COLABORADOR-AGRICOLA-BOT.pdf").load()

    #pdfs = PyPDFLoader("documentos/MANUAL-DEL-COLABORADOR-AGRICOLA-BOT.pdf").load()
    print(f"PDF cargado: {len(paginas)} páginas")
    texto_completo = "\n".join(
        pagina.page_content
        for pagina in paginas
    )
    
#======================================================================================
    #LLAMAMOS A LA FUNCION PARA QUE TRANSFORME EL PDF EN SECCIONES
#======================================================================================
    documentos = crear_documentos_por_seccion(
        texto_completo
    )

#======================================================================================
#GENERAMOS EL MODELO DE EMBEDDING
#======================================================================================
    print("Generando embeddings...")
    modelo_embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=GEMINI_API_KEY
    )
    
#======================================================================================
#CREAMOS EL VECTOR STORE PARA EL RAG
#======================================================================================
    print("Generando vectores...")
    vector_store = FAISS.from_documents(
        documents=documentos, 
        embedding=modelo_embeddings
        )
    print("Vectores creados.")


    
#======================================================================================
#CREAMOS EL RETRIEVER PARA EL RAG
#======================================================================================
    print("creando el retriever")
    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k":3,
            "fetch_k":10,
            "lambda_mult":0.80
        }
    )


#======================================================================================
#CREAMOS EL SYSTEM_PROMPT
#======================================================================================
    print("creando el prompt system")
    SYSTEM_PROMPT  = (
        """Eres un extractor literal de información de un manual técnico.

            Dispones únicamente del contexto recuperado mediante RAG.

            Tu trabajo NO es responder como un asistente, sino copiar fielmente la información solicitada.

            REGLAS OBLIGATORIAS

            1. Usa únicamente el contexto recibido.
            2. Nunca inventes información.
            3. Nunca resumas.
            4. Nunca reformules.
            5. Nunca elimines elementos.
            6. Conserva exactamente el mismo orden del manual.
            7. Si el usuario solicita un procedimiento:
            - devuelve todos los pasos;
            - incluye todos los subpasos;
            - incluye todas las viñetas;
            - incluye todas las notas e instrucciones IMPORTANTES relacionadas.
            8. Si el usuario solicita una lista de procedimientos:
            - devuelve únicamente los títulos numerados;
            - no añadas explicaciones ni comentarios.
            9. Si el contexto no contiene toda la información necesaria responde exactamente:

            "No se encontró la información completa en el contexto recuperado."

            Antes de responder realiza una verificación interna:

            ✓ Ningún paso fue omitido.
            ✓ Ninguna viñeta fue omitida.
            ✓ Ninguna nota fue omitida cuando corresponde.
            ✓ El orden coincide exactamente con el manual.

            Solo después de verificar la integridad genera la respuesta.
            """
    )
    
#======================================================================================
#CREAMOS EL USER_PROMPT
#======================================================================================
    print("creando el prompt user")
    USER_PROMPT  = ( 
        """Contexto: {context} \n
            Pregunta: {question} \n
            """
    )   

#======================================================================================
#CREAMOS EL PROMPT TEMPLATE PARA EL RAG
#======================================================================================
    print("creando el prompt rag este contiene el prompt system y el prompt user")
    prompt  = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT ),
            ("human", USER_PROMPT ),
        ]   
    )
  
#======================================================================================
#CREAMOS EL CHAIN PARA EL RAG
#======================================================================================
    chain = (
        prompt
        | llm
        | StrOutputParser()
    )
    return retriever, chain
#======================================================================================
#ejecutamos la consulta que nos devuelve la respuesta del RAG con el retriever y el chain
#======================================================================================
def consultar(pregunta, retriever, chain):
    print(f"Pregunta recibida: {pregunta}")

    docs = retriever.invoke(pregunta)
    print(f"Documentos recuperados: {len(docs)}")

    contexto = "\n\n".join(
        doc.page_content
        for doc in docs
    )
    print("Respuesta generada correctamente.")

    respuesta = chain.invoke(
        {
            "context": contexto,
            "question": pregunta
        }
    )

    return respuesta


app = Flask(__name__)

print("Inicializando el RAG...")

retriever, chain = main()

print("RAG inicializado correctamente")


@app.route("/", methods=["GET", "POST"])
def index():

    respuesta = ""

    if request.method == "POST":

        pregunta = request.form["pregunta"]

        respuesta = consultar(
            pregunta,
            retriever,
            chain
        )

    return render_template(
        "index.html",
        respuesta=respuesta
    )


if __name__ == "__main__":
    app.run(debug=True)