from document_processor import process_document
from vector_store import VectorStore
from llm_handler import LLMHandler
import os


class RAGEngine:
    def __init__(self):
        self.vector_store = VectorStore()
        self.llm = LLMHandler()

    def upload_document(self, filepath: str):
        chunks = process_document(filepath)
        self.vector_store.add_chunks(chunks)

    def ask_question(self, question: str):
        relevant_chunks = self.vector_store.search(question)

        if not relevant_chunks:
            return "No relevant content found."

        answer = self.llm.generate_answer(question, relevant_chunks)

        return answer

    def list_documents(self):
        return self.vector_store.list_documents()