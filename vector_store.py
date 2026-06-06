import chromadb
from chromadb.utils import embedding_functions
from typing import List, Dict


class VectorStore:
    def __init__(self, db_path: str = "./chroma_db"):
        self.client = chromadb.PersistentClient(path=db_path)

        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )

        self.collection = self.client.get_or_create_collection(
            name="documents",
            embedding_function=self.embedding_fn
        )

    def add_chunks(self, chunks: List[Dict]):
        ids = []
        documents = []
        metadatas = []

        for chunk in chunks:
            ids.append(f"{chunk['source']}_{chunk['id']}")
            documents.append(chunk["text"])
            metadatas.append({
                "source": chunk["source"],
                "page_number": chunk["page_number"]
            })

        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )

    def search(self, query: str, top_k: int = 2) -> List[Dict]:
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )

        formatted = []

        for i in range(len(results["documents"][0])):
            formatted.append({
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i]
            })

        return formatted

    def list_documents(self):
        data = self.collection.get(include=["metadatas"])
        sources = set(meta["source"] for meta in data["metadatas"])
        return list(sources)