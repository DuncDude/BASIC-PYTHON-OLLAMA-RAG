"""
Configuration settings for the RAG backend.

This file centralizes all tunable constants, including:
- paths for your code repository
- chunk sizes for text splitting
- model names for embeddings and LLM inference

Adjust these values to match your environment or preferences.
"""

import os

# Absolute path to the code repository that should be indexed for RAG
REPO_PATH = "./put_repo_to_scan_here/"

# Where to store FAISS index and metadata
DB_PATH = "./db/"

# Number of characters in each chunk when splitting repo files
CHUNK_SIZE = 1200

# Overlap between consecutive chunks to preserve context
CHUNK_OVERLAP = 200

# Local embedding model (SentenceTransformer)
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Ollama LLM model used for inference after retrieval

OLLAMA_MODEL = "llama3.1:8b"
#OLLAMA_MODEL = "codellama:7b"
#OLLAMA_MODEL = "deepcoder:14b"

# Number of top chunks to retrieve from FAISS for each query
TOP_K = 5
