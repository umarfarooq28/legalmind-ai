import os
from langchain_chroma import Chroma
from rag.embeddings import embeddings
import hashlib
# This always finds chroma_db regardless of where you run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")
COLLECTION_NAME = "legal_docs"


def make_chunk_id(filename: str, chunk_index: int, content: str) -> str:

    content_hash = hashlib.sha256(content.encode()).hexdigest()[:12]
    return f"{filename}_{chunk_index}_{content_hash}"


def Vector_store(chunks):
    embedder = embeddings() # 10s

    chunk_ids = [
        make_chunk_id(chunk.metadata.get("source", "unknown"), i, chunk.page_content)
        for i, chunk in enumerate(chunks)
    ]

    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedder,
        persist_directory=CHROMA_PATH,
    )
    vectorstore.add_documents(documents=chunks, ids=chunk_ids)
    return vectorstore

def load_the_vector():
    embedder = embeddings()
    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedder,
        collection_name=COLLECTION_NAME
    )
    print(f"[VectorStore] Loaded from {CHROMA_PATH}")
    return vectorstore