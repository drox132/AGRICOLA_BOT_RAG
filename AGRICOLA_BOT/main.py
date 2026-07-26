from rag.loader import cargar_documentos
from rag.loader import dividir_documentos

from rag.embeddings import VectorStore

print()

print("=" * 60)
print("AGRICOLA BOT")
print("=" * 60)

docs = cargar_documentos()

chunks = dividir_documentos(docs)

vector = VectorStore()

vector.crear(chunks)

print()

print("Proyecto inicializado correctamente.")