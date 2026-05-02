from app.services.embedder import get_embeddings

def retrieve(query, vector_store):
    query_emb = get_embeddings([query])
    results = vector_store.search(query_emb, k=3)
    return " ".join(results)