"""
Codebase indexer for the RAG backend.

This module:
- Walks the target repository directory
- Splits text files into overlapping chunks
- Embeds them using an embedding model
- Stores results in a FAISS index + metadata file

The resulting artifacts ("code.index" and "meta.json") are used for fast vector search.
"""

import os
import faiss
import json
import numpy as np
from config import REPO_PATH, CHUNK_SIZE, CHUNK_OVERLAP, EMBED_MODEL
from models import embed_text


def chunk_text(text: str) -> list[str]:
    """
    Split raw file text into overlapping chunks.

    Args:
        text (str): File contents to chunk.

    Returns:
        list[str]: List of chunked text segments.
    """
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def index_repo() -> bool:
    """
    Build a FAISS index from the target repository.

    Walks through every supported file extension, generates text chunks,
    embeds each chunk, and stores all vectors in a FAISS index.

    Writes:
        - code.index: Binary FAISS index
        - meta.json: Associated metadata for chunks (file paths + text)

    Returns:
        bool: True when indexing completes successfully.
    """
    print("Scanning repository for files...")

    all_chunks = []
    metadata = []

    # Walk through all files in the repository
    for root, _, files in os.walk(REPO_PATH):
        for f in files:
            if f.endswith((".py", ".js", ".ts", ".md", ".json", ".txt")):
                path = os.path.join(root, f)

                try:
                    with open(path, "r", errors="ignore") as fp:
                        text = fp.read()
                except Exception:
                    continue  # Skip unreadable files

                # Split file into chunks
                chunks = chunk_text(text)

                for c in chunks:
                    all_chunks.append(c)
                    metadata.append({"file": path, "text": c})

    print(f"Collected {len(all_chunks)} chunks. Beginning embedding...")

    # Embed all collected chunks
    vectors = []
    for chunk in all_chunks:
        vec = embed_text(chunk, EMBED_MODEL)
        vectors.append(vec)

    # Convert to matrix
    vectors = np.vstack(vectors)

    # Build FAISS index
    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)

    # Save index + metadata
    faiss.write_index(index, "code.index")

    with open("meta.json", "w") as f:
        json.dump(metadata, f)

    print("Indexing complete.")
    return True


def rebuild_index() -> bool:
    """
    Rebuild the FAISS index from scratch.

    Returns:
        bool: True when complete.
    """
    return index_repo()
"""
Codebase indexer for the RAG backend.

This module:
- Walks the target repository directory
- Splits text files into overlapping chunks
- Embeds them using an embedding model
- Stores results in a FAISS index + metadata file

The resulting artifacts ("code.index" and "meta.json") are used for fast vector search.
"""

import os
import faiss
import json
import numpy as np
from config import REPO_PATH, CHUNK_SIZE, CHUNK_OVERLAP, EMBED_MODEL
from models import embed_text


def chunk_text(text: str) -> list[str]:
    """
    Split raw file text into overlapping chunks.

    Args:
        text (str): File contents to chunk.

    Returns:
        list[str]: List of chunked text segments.
    """
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def index_repo() -> bool:
    """
    Build a FAISS index from the target repository.

    Walks through every supported file extension, generates text chunks,
    embeds each chunk, and stores all vectors in a FAISS index.

    Writes:
        - code.index: Binary FAISS index
        - meta.json: Associated metadata for chunks (file paths + text)

    Returns:
        bool: True when indexing completes successfully.
    """
    print("Scanning repository for files...")

    all_chunks = []
    metadata = []

    # Walk through all files in the repository
    for root, _, files in os.walk(REPO_PATH):
        for f in files:
            if f.endswith((".py", ".js", ".ts", ".md", ".json", ".txt" ".p8")):
                path = os.path.join(root, f)

                try:
                    with open(path, "r", errors="ignore") as fp:
                        text = fp.read()
                except Exception:
                    continue  # Skip unreadable files

                # Split file into chunks
                chunks = chunk_text(text)

                for c in chunks:
                    all_chunks.append(c)
                    metadata.append({"file": path, "text": c})

    print(f"Collected {len(all_chunks)} chunks. Beginning embedding...")

    # Embed all collected chunks
    vectors = []
    for chunk in all_chunks:
        vec = embed_text(chunk, EMBED_MODEL)
        vectors.append(vec)

    # Convert to matrix
    vectors = np.vstack(vectors)

    # Build FAISS index
    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)

    # Save index + metadata
    faiss.write_index(index, "code.index")

    with open("meta.json", "w") as f:
        json.dump(metadata, f)

    print("Indexing complete.")
    return True


def rebuild_index() -> bool:
    """
    Rebuild the FAISS index from scratch.

    Returns:
        bool: True when complete.
    """
    return index_repo()
if __name__ == "__main__":
    rebuild_index()
