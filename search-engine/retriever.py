"""
Retrieves relevant chunks from FAISS index given a query.
"""
import numpy as np
import faiss
import pickle
import sys
import os
sys.path.append(os.path.dirname(__file__))
from embedder import embed

INDEX_FILE = "faiss_index.bin"
META_FILE = "chunks.pkl"

def load_index():
    index = faiss.read_index(INDEX_FILE)
    with open(META_FILE, "rb") as f:
        chunks = pickle.load(f)
    return index, chunks

def retrieve(query, top_k=3):
    index, chunks = load_index()
    query_vec = embed([query])[0].astype(np.float32).reshape(1, -1)
    distances, indices = index.search(query_vec, top_k)
    
    results = []
    for i, idx in enumerate(indices[0]):
        if idx != -1:
            results.append({
                "chunk": chunks[idx],
                "score": distances[0][i]
            })
    return results

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python retriever.py 'your query'")
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    results = retrieve(query)
    for r in results:
        print(f"Score: {r['score']:.4f}")
        print(r['chunk']['text'][:300])
        print("-" * 40)