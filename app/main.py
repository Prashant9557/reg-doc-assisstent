from fastapi import FastAPI, UploadFile
from app.services.parser import parse_pdf
from app.utils.chunking import chunk_text
from app.services.embedder import get_embeddings
from app.db.vector_store import VectorStore
from app.services.retreiver import retrieve
from app.services.llm import generate_answer

import os

app = FastAPI()
vector_store = None

@app.post("/upload/")
async def upload(file: UploadFile):
    global vector_store

    path = f"data/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())

    text = parse_pdf(path)
    chunks = chunk_text(text)

    embeddings = get_embeddings(chunks)
    vector_store = VectorStore(len(embeddings[0]))
    vector_store.add(embeddings, chunks)

    return {"message": "Document processed successfully."}

@app.get("/query/")
def query(q: str):
    context = retrieve(q, vector_store)
    answer = generate_answer(context, q)

    return {"answer": answer}

@app.get("/")
def home():
    return {"message": "RAG API is running 🚀"}