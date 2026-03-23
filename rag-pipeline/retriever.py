"""
Retrieves relevant chunks from FAISS index given a query.
"""
import numpy as np
import faiss
import pickle
import sys
import os

# Add current directory to path so that embedder can be imported
sys.path.append(os.path.dirname(__file__))

from embedder import embed

INDEX_FILE = "faiss_index.bin"
META_FILE = "chunks.pkl"

def load_index():
    """Load the FAISS index and the chunk metadata."""
    index = faiss.read_index(INDEX_FILE)
    with open(META_FILE, "rb") as f:
        chunks = pickle.load(f)
    return index, chunks

def retrieve(query, top_k=3):
    """
    Retrieve top_k chunks relevant to the query.

    Parameters:
        query (str): The search query.
        top_k (int): Number of chunks to retrieve.

    Returns:
        list: A list of dictionaries, each containing 'chunk' and 'score'.
    """
    index, chunks = load_index()
    # Encode the query to a vector
    query_vec = embed([query])[0].astype(np.float32).reshape(1, -1)
    distances, indices = index.search(query_vec, top_k)

    results = []
    for i, idx in enumerate(indices[0]):
        if idx != -1:
            results.append({
                "chunk": chunks[idx],
                "score": float(distances[0][i])  # lower distance = better match
            })
    return results

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python retriever.py 'your query'")
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    results = retrieve(query)
    if not results:
        print("No results found.")
    else:
        for r in results:
            print(f"Score (distance): {r['score']:.4f}")
            print(f"File: {r['chunk']['metadata'].get('title', 'Unknown')}")
            print(f"Section: {r['chunk']['metadata'].get('section', '')}")
            print("Text preview:")
            print(r['chunk']['text'][:300])
            print("-" * 40)