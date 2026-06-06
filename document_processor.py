import os
import PyPDF2
from typing import List, Dict


def extract_text_from_pdf(filepath: str) -> List[Dict]:
    """PDF se text aur page number nikalunga"""
    pages = []

    with open(filepath, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                pages.append({
                    "page_number": page_num + 1,
                    "text": text.strip()
                })

    return pages


def extract_text_from_txt(filepath: str) -> List[Dict]:
    """yaha per Text file ko single page treat karega"""
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    return [{
        "page_number": 1,
        "text": text.strip()
    }]


def chunk_text(pages: List[Dict], chunk_size: int = 300, overlap: int = 50) -> List[Dict]:
    """Text ko word-based chunks mein todna"""
    chunks = []
    chunk_id = 0

    for page in pages:
        words = page["text"].split()
        start = 0

        while start < len(words):
            end = start + chunk_size
            chunk_words = words[start:end]
            chunk_text = " ".join(chunk_words)

            chunks.append({
                "id": f"chunk_{chunk_id}",
                "text": chunk_text,
                "page_number": page["page_number"]
            })

            start = end - overlap
            chunk_id += 1

    return chunks


def process_document(filepath: str) -> List[Dict]:
    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".pdf":
        pages = extract_text_from_pdf(filepath)
    elif ext in [".txt", ".md"]:
        pages = extract_text_from_txt(filepath)
    else:
        raise ValueError("Unsupported file format")

    chunks = chunk_text(pages)

    filename = os.path.basename(filepath)
    for chunk in chunks:
        chunk["source"] = filename

    return chunks