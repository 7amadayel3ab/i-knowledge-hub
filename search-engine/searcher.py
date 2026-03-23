"""
Wrapper to easily run searches from command line.
"""
import sys
from indexer import search

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python searcher.py 'your query'")
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    search(query)