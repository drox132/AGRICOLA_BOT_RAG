# rag/__init__.py

from .config import llm, embeddings
from .loader import cargar_documentos, dividir_documentos
from .embeddings import VectorStore