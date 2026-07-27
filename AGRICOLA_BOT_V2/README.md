# 🌱 Manual del Colaborador AGRICOLA_BOT_V2

<p align="center">

<img src="docs/taller_ensamblado.jpg" width="850">

</p>

<p align="center">

<b>Asistente Inteligente basado en Inteligencia Artificial Generativa para la consulta del Manual del Colaborador.</b>

</p>

---

# 📖 Descripción

**AGRICOLA_BOT** es un asistente inteligente desarrollado para facilitar la consulta de procedimientos de armado y ensamble contenidos en el **Manual del Colaborador**.

El objetivo principal del proyecto es **reducir los tiempos de búsqueda de información técnica**, evitando que los colaboradores deban interrumpir constantemente a sus compañeros para resolver dudas durante el proceso de producción.

Mediante el uso de **Inteligencia Artificial Generativa** y la arquitectura **Retrieval-Augmented Generation (RAG)**, el sistema interpreta preguntas escritas en lenguaje natural y localiza automáticamente la información más relevante del manual para generar respuestas claras y precisas.

Esta solución también facilita el proceso de incorporación de nuevos colaboradores, disminuyendo significativamente el tiempo de entrenamiento y reduciendo la dependencia del conocimiento informal dentro del equipo.

Además, elimina la necesidad de utilizar manuales impresos o libretas físicas que suelen deteriorarse, ensuciarse o perderse dentro del entorno de trabajo.

---

# 🚀 Características

✅ Consulta del Manual del Colaborador mediante lenguaje natural.

✅ Implementación completa de arquitectura **RAG (Retrieval-Augmented Generation)**.

✅ Búsqueda semántica mediante **Embeddings**.

✅ Vector Store utilizando **FAISS**.

✅ Integración con **Google Gemini**.

✅ Lectura automática de documentos PDF.

✅ Interfaz Web desarrollada con **Flask**.

✅ Despliegue sobre **Oracle Cloud Infrastructure (OCI)**.

✅ Servidor de aplicaciones **Gunicorn**.

✅ Proxy inverso mediante **Nginx**.

✅ Diseño modular y fácilmente escalable.

---

# 🏗 Arquitectura del Proyecto

```text
                           ┌──────────────────────┐
                           │      Usuario         │
                           └──────────┬───────────┘
                                      │
                                      ▼
                         ┌─────────────────────────┐
                         │     Interfaz Flask      │
                         └──────────┬──────────────┘
                                    │
                                    ▼
                    ┌────────────────────────────────┐
                    │ Recepción de la pregunta       │
                    └──────────────┬─────────────────┘
                                   │
                                   ▼
                 ┌─────────────────────────────────────┐
                 │ Retriever (Embeddings + FAISS)      │
                 └──────────────┬──────────────────────┘
                                │
                                ▼
          ┌───────────────────────────────────────────────┐
          │ Fragmentos relevantes del Manual PDF          │
          └────────────────┬──────────────────────────────┘
                           │
                           ▼
             ┌────────────────────────────────────┐
             │ Google Gemini (LLM)                │
             └────────────────┬───────────────────┘
                              │
                              ▼
                  ┌────────────────────────────┐
                  │ Respuesta al colaborador   │
                  └────────────────────────────┘
```

---

# 🛠 Tecnologías Utilizadas

| Tecnología | Descripción |
|------------|-------------|
| Python 3.11 | Backend |
| Flask | Aplicación Web |
| LangChain | Framework RAG |
| Google Gemini | Modelo de IA Generativa |
| FAISS | Base de datos vectorial |
| PyMuPDF | Lectura de documentos PDF |
| Sentence Transformers | Embeddings |
| Gunicorn | Servidor WSGI |
| Nginx | Reverse Proxy |
| Oracle Cloud Infrastructure | Despliegue |
| GitHub | Control de versiones |
| Visual Studio Code | Desarrollo |
| GitHub Copilot | Asistencia de programación |
| HTML5 | Interfaz |
| CSS3 | Estilos |

---

# 📂 Estructura del Proyecto

```text
AGRICOLA_BOT_V2/
│
├── documentos/
│     └── MANUAL-DEL-COLABORADOR-AGRICOLA-BOT.pdf
│
├── templates/
│     └── index.html
│
├── main.py
├── requirements.txt
├── README.md
│
└── venv/
```

---

# ⚙ Instalación

Clonar el repositorio

```bash
git clone https://github.com/drox132/AGRICOLA_BOT_RAG.git
```

Ingresar al proyecto

```bash
cd AGRICOLA_BOT_RAG
```

Crear entorno virtual

```bash
python -m venv venv
```

Activar entorno

Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# ▶ Ejecución

Ejecutar la aplicación

```bash
python main.py
```

La aplicación estará disponible en

```
http://localhost:5000
```

---

# 💡 ¿Cómo utilizar AGRICOLA_BOT?

1. Abrir la aplicación desde el navegador.

2. Escribir una pregunta relacionada con el Manual del Colaborador.

Ejemplo

```
¿Cómo se arma el peine?
```

3. Presionar el botón **Consultar**.

4. El sistema localizará automáticamente la información más relevante del manual.

5. Google Gemini generará una respuesta basada únicamente en la documentación proporcionada.

---

# 📸 Capturas de Pantalla

## Página Principal

<img width="874" height="254" alt="image" src="https://github.com/user-attachments/assets/28972c26-f7a7-44ec-84a3-2baec022158e" />


---

## Consulta realizada y Respuesta del modelo

<img width="581" height="558" alt="image" src="https://github.com/user-attachments/assets/9881a37e-60dd-4110-8bb9-dfafd4fedb61" />
<img width="668" height="521" alt="image" src="https://github.com/user-attachments/assets/bd8ad2f8-b177-4718-908e-98d62f65763e" />
<img width="580" height="410" alt="image" src="https://github.com/user-attachments/assets/28204252-0715-4c99-9cc2-eb9742fc1519" />
<img width="652" height="400" alt="image" src="https://github.com/user-attachments/assets/33300a8a-cbf1-40fc-9a54-ad93a283e5db" />
<img width="686" height="365" alt="image" src="https://github.com/user-attachments/assets/390ac6ed-3863-4312-837f-27f0af81d6a5" />


---

## 


# 🔮 Mejoras Futuras

- Implementación de historial de conversaciones.
- Autenticación de usuarios.
- Carga dinámica de múltiples manuales PDF.
- Persistencia de la base vectorial.
- Integración con OCR para documentos escaneados.
- Streaming de respuestas en tiempo real.
- Panel de administración para actualización de documentos.
- Contenedor Docker.
- Despliegue mediante Docker Compose.
- Integración con Kubernetes.
- Registro de preguntas frecuentes.
- Sistema de métricas y monitoreo.
- Soporte para múltiples idiomas.
- Aplicación móvil.
- Búsqueda híbrida (Keyword + Vector Search).

---

# 👨‍💻 Autor

**Fran Burgos**

Desarrollador de Software

GitHub

https://github.com/drox132

# 🚀 Evidencia Deploy
#http://158.179.209.139

<img width="827" height="185" alt="image" src="https://github.com/user-attachments/assets/d0efbe13-5f48-4b30-8197-6d635c3fdbe6" />
<img width="1269" height="667" alt="image" src="https://github.com/user-attachments/assets/93be8bf8-bf35-4e8a-ad5a-8a74e8b5905d" />
<img width="1271" height="606" alt="image" src="https://github.com/user-attachments/assets/5d011d42-dec1-466d-902a-9bc5fd1ef12f" />


---

# ⭐ Si este proyecto te resulta interesante...

No olvides dejar una ⭐ al repositorio.
