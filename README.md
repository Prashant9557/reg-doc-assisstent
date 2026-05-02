# 🚀 AI Document Assistant (RAG + LLM)

An AI-powered document query system built using Retrieval-Augmented Generation (RAG).
Upload documents and ask questions — the system retrieves relevant context and generates accurate answers.

---

## ✨ Features

- 📄 Upload PDF documents
- 🔍 Semantic search using embeddings
- 🤖 Context-aware answer generation using LLM
- ⚡ FastAPI backend with interactive Swagger UI
- 🧠 Uses FAISS for efficient vector similarity search

---

## 🛠️ Tech Stack

- **Backend:** FastAPI
- **Vector DB:** FAISS
- **Embeddings:** Sentence Transformers
- **LLM:** HuggingFace (FLAN-T5)
- **Language:** Python

---

## ⚙️ How It Works (RAG Pipeline)

1. Document is uploaded and parsed
2. Text is split into chunks
3. Each chunk is converted into embeddings
4. Stored in FAISS vector database
5. User query → converted into embedding
6. Top relevant chunks retrieved
7. LLM generates answer using context

---

## 🚀 Setup Instructions

```bash
git clone https://github.com/your-username/rag-doc-assistant.git
cd rag-doc-assistant

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

👉 Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 📌 API Endpoints

| Endpoint  | Method | Description                |
| --------- | ------ | -------------------------- |
| `/upload` | POST   | Upload PDF document        |
| `/query`  | GET    | Ask question from document |

---

## 💡 Example Queries

- What is this document about?
- What are the technical skills mentioned?
- What internships are listed in the resume?

---

## 🚧 Future Improvements

- 💬 Chat UI (React-based interface)
- 📂 Multi-document support
- 💾 Persistent vector database
- 🌐 Deployment (Render / AWS)

---

## 🧠 Learnings

- Implemented end-to-end RAG pipeline
- Improved answer accuracy using contextual retrieval
- Worked with embeddings and vector databases
- Understood LLM prompt engineering

---

## 👨‍💻 Author

**Prashant Gangwar**

- GitHub: https://github.com/your-username

---
