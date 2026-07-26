from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def cargar_documentos(carpeta="documentos"):

    documentos = []

    ruta = Path(carpeta)

    if not ruta.exists():
        raise FileNotFoundError(
            f"No existe la carpeta {carpeta}"
        )

    pdfs = list(ruta.glob("*.pdf"))

    if len(pdfs) == 0:
        raise Exception(
            "No se encontraron archivos PDF."
        )

    print("=" * 60)
    print("CARGANDO DOCUMENTOS")
    print("=" * 60)

    for pdf in pdfs:

        print(f"Cargando {pdf.name}")

        loader = PyMuPDFLoader(str(pdf))

        documentos.extend(loader.load())

    print()

    print(f"Documentos cargados: {len(documentos)}")

    return documentos


def dividir_documentos(documentos):

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,

        chunk_overlap=50

    )

    chunks = splitter.split_documents(documentos)

    print(f"Chunks generados: {len(chunks)}")

    return chunks