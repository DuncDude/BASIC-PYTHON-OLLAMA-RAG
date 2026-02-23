"""
server.py

FastAPI server for RAG codebase queries.

Endpoints:
- POST /query : Ask a question about the codebase.
- POST /reindex : Rebuild the FAISS index from the repository.

This server keeps the embedding model and FAISS index loaded in memory for faster responses.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag import rag_query
from indexer import rebuild_index as index_repo  # Rebuild FAISS index
from config import TOP_K

app = FastAPI(title="RAG Codebase Server")

# ---------------------------
# Request body models
# ---------------------------

class QueryRequest(BaseModel):
    question: str
    top_k: int = TOP_K  # Optional: override default top-k

class ReindexRequest(BaseModel):
    pass  # Placeholder, no fields needed


# ---------------------------
# Routes
# ---------------------------

@app.post("/query")
async def query(request: QueryRequest):
    """
    Query the codebase using RAG.
    """
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    print(f"[server.py] Received query: {request.question}")
    try:
        answer = rag_query(request.question, top_k=request.top_k)
        print("[server.py] Returning answer.")
        return {"answer": answer}
    except Exception as e:
        print(f"[server.py] Error during RAG query: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/reindex")
async def reindex(request: ReindexRequest):
    """
    Rebuild the FAISS index from the code repository.
    """
    print("[server.py] Reindexing request received.")
    try:
        success = index_repo()
        if success:
            print("[server.py] Reindexing completed successfully.")
            return {"status": "success", "message": "Index rebuilt."}
        else:
            print("[server.py] Reindexing failed or no files found.")
            return {"status": "failed", "message": "No files found to index."}
    except Exception as e:
        print(f"[server.py] Error during reindexing: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    return {"message": "RAG Codebase Server is running. Use /query or /reindex."}


# ---------------------------
# Run with: uvicorn server:app --reload
# ---------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)

# or uvicorn server:app --reload
