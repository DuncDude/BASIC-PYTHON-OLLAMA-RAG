"""
rag.py

RAG pipeline for your codebase:
- Loads FAISS index + metadata
- Retrieves top-k relevant chunks for a query
- Sends assembled prompt to Ollama
"""

import json
import faiss
import numpy as np
from models import embed_text, run_llm
from config import DB_PATH, TOP_K

# Load FAISS index and metadata once
print("[rag.py] Loading FAISS index...")
index = faiss.read_index("code.index")
print(f"[rag.py] FAISS index contains {index.ntotal} vectors.")

with open("meta.json", "r") as f:
    metadata = json.load(f)
print(f"[rag.py] Loaded metadata for {len(metadata)} chunks.")


def rag_query(question: str, top_k: int = 5) -> str:
    """
    Run a question through the RAG pipeline and get an answer from Ollama.

    Args:
        question (str): The user question
        top_k (int): Number of chunks to retrieve

    Returns:
        str: Ollama-generated answer
    """
    # Embed the question
    q_vec = embed_text(question)
    q_vec = np.expand_dims(q_vec, axis=0)

    # Retrieve top-k similar chunks
    D, I = index.search(q_vec, top_k)
    chunks = [metadata[i]["text"] for i in I[0]]

    # Assemble prompt
    prompt = "You are a helpful coding assistant. Use the following code snippets to answer the question.\n\n"
    for i, c in enumerate(chunks):
        prompt += f"Chunk {i+1}:\n{c}\n\n"
    prompt += f"Question: {question}\nAnswer:"

    # Send to Ollama
    answer = run_llm(prompt)
    return answer
