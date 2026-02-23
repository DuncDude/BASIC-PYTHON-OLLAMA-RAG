# BASIC-PYTHON-RAG
A lightweight Retrieval-Augmented Generation system using FAISS, FastAPI, and a local Ollama LLM.  
Simple, fast, and easy-to-run RAG for any Python codebase or documentation.

---

## 📦 Requirements & Installation

### 1. Clone the repo
```bash
git clone <your repo url>
cd BASIC-PYTHON-RAG
```

### 2. (Optional) Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install an Ollama model  
Recommended lightweight model:

```bash
ollama pull llama3.2
```

Update this in `config.py`:

```python
LLM_MODEL = "llama3.2"
```

---

## 📚 Indexing Your Repository (Must Be Done First)

Put the code or documents you want indexed inside:

```
put_repo_to_scan_here/
```

Then run:

```bash
python indexer.py
```

This will:

- Scan your repo  
- Split files into text chunks  
- Create vector embeddings  
- Store the FAISS index in `code.index`

Whenever your repo changes, **run this again**.

---

## 🚀 Running the RAG API Server

```bash
python server.py
```

You should see:

```
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

This loads:

- The FAISS index  
- Metadata  
- Embedding & LLM pipeline  

---

## 🧪 Querying the RAG Server

### Using cURL

```bash
curl -X POST http://127.0.0.1:8000/query \
-H "Content-Type: application/json" \
-d '{"question": "Explain the function of add_numbers.py"}'
```

Example response:

```json
{
  "answer": "This file defines..."
}
```

If you see:
```
"[Error generating response]"
```
then check:

- Ollama is running (`ollama serve`)
- The model exists
- The name matches `config.py`
- You have indexed at least one file

---

## ⚙ How BASIC-PYTHON-RAG Works

### `indexer.py`
- Scans your repo  
- Splits files into chunks  
- Creates embeddings  
- Writes FAISS index → `code.index`

### `rag.py`
- Loads FAISS index  
- Finds top-k relevant text chunks  
- Builds a retrieval prompt  
- Calls the Ollama model  
- Returns the final RAG answer  

### `server.py`
- FastAPI endpoint (`/query`)
- Accepts JSON question
- Runs the RAG pipeline
- Returns the answer

---

## 🖥 GPU Monitoring (Optional)

```bash
watch -n 1 nvidia-smi
```

---

## ✔ Workflow Summary

1. Add files → `put_repo_to_scan_here/`  
2. Build index → `python indexer.py`  
3. Run server → `python server.py`  
4. Query → `curl POST /query`  
5. Re-index whenever repo changes  

---

## 📝 License
MIT (or your choice)
