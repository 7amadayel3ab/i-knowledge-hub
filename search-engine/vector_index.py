"""
Builds a FAISS index of embeddings for articles chunks.
"""
import os
import yaml
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'rag-pipeline'))
from chunker import chunk_article

CONTENT_DIR = "../content/articles"
MODEL_NAME = "all-MiniLM-L6-v2"
INDEX_FILE = "faiss_index.bin"
META_FILE = "chunks.pkl"

def build_vector_index():
    model = SentenceTransformer(MODEL_NAME)
    chunks = []
    chunk_texts = []
    
    for filename in os.listdir(CONTENT_DIR):
        if filename.endswith(".md"):
            filepath = os.path.join(CONTENT_DIR, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                raw = f.read()
            
            # Chunk the article (use chunker from rag-pipeline)
            article_chunks = chunk_article(raw)
            for chunk in article_chunks:
                chunks.append({
                    "file": filename,
                    "text": chunk["text"],
                    "metadata": chunk["metadata"]
                })
                chunk_texts.append(chunk["text"])
    
    # Create embeddings
    embeddings = model.encode(chunk_texts)
    
    # Build FAISS index
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings.astype(np.float32))
    
    # Save index and metadata
    faiss.write_index(index, INDEX_FILE)
    with open(META_FILE, "wb") as f:
        pickle.dump(chunks, f)
    
    print(f"Indexed {len(chunks)} chunks.")

if __name__ == "__main__":
    build_vector_index()