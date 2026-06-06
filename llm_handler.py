import requests
from typing import List, Dict


class LLMHandler:
    def generate_answer(self, question: str, chunks: List[Dict]) -> str:
        context_parts = []

        for i, chunk in enumerate(chunks, 1):
            context_parts.append(
                f"[Source {i} | {chunk['metadata']['source']} | Page {chunk['metadata']['page_number']}]\n"
                f"{chunk['text']}"
            )

        context = "\n\n".join(context_parts)

        prompt = f"""
Answer the question based only on the context below.
Cite sources like [Source 1].

Context:
{context}

Question:
{question}

Answer:
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]