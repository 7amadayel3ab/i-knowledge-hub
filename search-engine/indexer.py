"""
Simple keyword indexer using Whoosh.
Indexes all markdown articles with frontmatter.
"""
import os
import yaml
import markdown
from whoosh.index import create_in, open_dir
from whoosh.fields import Schema, TEXT, KEYWORD, DATETIME, STORED
from whoosh.qparser import QueryParser
from datetime import datetime

CONTENT_DIR = "../content/articles"
INDEX_DIR = "indexdir"

def extract_frontmatter(content):
    """Extract YAML frontmatter from markdown file."""
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            frontmatter = yaml.safe_load(parts[1])
            body = parts[2].strip()
            return frontmatter, body
    return {}, content

def index_articles():
    if not os.path.exists(INDEX_DIR):
        os.mkdir(INDEX_DIR)
    
    schema = Schema(
        title=TEXT(stored=True),
        path=STORED,
        content=TEXT,
        tags=KEYWORD(commas=True, lowercase=True),
        category=TEXT(stored=True),
        last_updated=DATETIME(stored=True),
        source=TEXT(stored=True)
    )
    
    ix = create_in(INDEX_DIR, schema)
    writer = ix.writer()
    
    for filename in os.listdir(CONTENT_DIR):
        if filename.endswith(".md"):
            filepath = os.path.join(CONTENT_DIR, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                raw = f.read()
            
            frontmatter, body = extract_frontmatter(raw)
            html_body = markdown.markdown(body)
            
            # Parse last_updated
            last_updated = datetime.now()
            if "last_updated" in frontmatter:
                try:
                    last_updated = datetime.strptime(frontmatter["last_updated"], "%Y-%m-%d")
                except:
                    pass
            
            writer.add_document(
                title=frontmatter.get("title", filename),
                path=filepath,
                content=html_body,
                tags=",".join(frontmatter.get("tags", [])),
                category=frontmatter.get("category", ""),
                last_updated=last_updated,
                source=frontmatter.get("source", "")
            )
    
    writer.commit()
    print(f"Indexed {len(os.listdir(CONTENT_DIR))} articles.")

def search(query_str):
    ix = open_dir(INDEX_DIR)
    with ix.searcher() as searcher:
        query = QueryParser("content", ix.schema).parse(query_str)
        results = searcher.search(query, limit=10)
        for hit in results:
            print(f"Title: {hit['title']}")
            print(f"Category: {hit['category']}")
            print(f"Score: {hit.score}")
            print("-" * 40)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "search":
        search(" ".join(sys.argv[2:]))
    else:
        index_articles()