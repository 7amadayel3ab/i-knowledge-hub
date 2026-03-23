"""
Simple RAG pipeline: retrieve + generate answer (using mock LLM).
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))
from retriever import retrieve

def generate_answer(query, retrieved_chunks):
    # Build a simple mock answer
    context_titles = [c['chunk']['metadata'].get('title', 'Unknown') for c in retrieved_chunks]
    answer = f"[Mock] Based on the retrieved knowledge, I would answer: {query}\n\n"
    answer += f"Context used: {', '.join(context_titles)}"
    return answer

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python rag_qa.py 'your question'")
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    retrieved = retrieve(query, top_k=2)
    if not retrieved:
        print("No relevant context found.")
    else:
        answer = generate_answer(query, retrieved)
        print("Answer:", answer)
    