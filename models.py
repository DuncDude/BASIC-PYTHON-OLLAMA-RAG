"""
models.py

Core models for RAG backend.

Provides:
- Embedding functions for text chunks (FAISS)
- Ollama LLM wrapper for code generation / question answering
"""

import json
import subprocess
import numpy as np
from config import EMBED_MODEL, OLLAMA_MODEL

# ---------------------------
# Embedding setup
# ---------------------------

print("[models.py] Loading SentenceTransformer embedding model...")
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(EMBED_MODEL)
print("[models.py] Embedding model loaded.")


# ---------------------------
# Functions
# ---------------------------

def embed_text(text: str, model: str = EMBED_MODEL) -> np.ndarray:
    """
    Generate embedding vector for a given text using SentenceTransformer.

    Args:
        text (str): Text to embed
        model (str): Model name (currently for info/debug)

    Returns:
        np.ndarray: Embedding vector
    """
    try:
        print(f"[embed_text] Embedding text of length {len(text)} characters...")
        vec = embedding_model.encode(text)
        print(f"[embed_text] Generated embedding of shape {vec.shape}")
        return np.array(vec, dtype=np.float32)
    except Exception as e:
        print(f"[embed_text] Error generating embedding: {e}")
        return np.zeros((embedding_model.get_sentence_embedding_dimension(),), dtype=np.float32)


def run_llm(prompt: str, model: str = OLLAMA_MODEL) -> str:
    """
    Send a prompt to Ollama and return the generated response.

    Uses the updated langchain_ollama package.

    Args:
        prompt (str): Text prompt for the model
        model (str): Ollama model name

    Returns:
        str: Generated text from Ollama
    """
    print(f"[run_llm] Sending prompt of length {len(prompt)} to Ollama model '{model}'...")
    try:
        from langchain_ollama import OllamaLLM  # updated LangChain import

        llm = OllamaLLM(model=model)
        result = llm.generate([prompt])  # generate returns a Generation object
        answer = result.generations[0][0].text
        print(f"[run_llm] Received response of length {len(answer)}")
        return answer

    except Exception as e:
        print(f"[run_llm] Error calling Ollama: {e}")
        return "[Error generating response]"
