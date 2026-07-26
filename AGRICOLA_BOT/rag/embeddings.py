from langchain_community.vectorstores import FAISS

from rag.config import embeddings


class VectorStore:

    def __init__(self):

        self.vectorstore = None

    def crear(self, chunks):

        print()

        print("=" * 60)
        print("CREANDO VECTORSTORE")
        print("=" * 60)

        self.vectorstore = FAISS.from_documents(

            chunks,

            embeddings

        )

        print("VectorStore creado correctamente")

        return self.vectorstore

    def retriever(self):

        return self.vectorstore.as_retriever(

            search_type="similarity_score_threshold",

            search_kwargs={

                "score_threshold":0.30,

                "k":4

            }

        )