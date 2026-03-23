"""
Splits markdown content into logical chunks based on headings.
Each chunk inherits frontmatter metadata.
"""
import yaml
import re

def extract_frontmatter(content):
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            frontmatter = yaml.safe_load(parts[1])
            body = parts[2].strip()
            return frontmatter, body
    return {}, content

def chunk_article(raw_content):
    frontmatter, body = extract_frontmatter(raw_content)
    chunks = []
    
    # Split by headings (lines starting with #)
    lines = body.split("\n")
    current_chunk = []
    current_heading = "Overview"
    chunk_counter = 1
    
    for line in lines:
        if line.startswith("#"):
            # Save previous chunk if any
            if current_chunk:
                chunks.append({
                    "text": "\n".join(current_chunk).strip(),
                    "metadata": {
                        **frontmatter,
                        "section": current_heading,
                        "chunk_id": chunk_counter
                    }
                })
                chunk_counter += 1
                current_chunk = []
            # New heading
            current_heading = line.lstrip("#").strip()
            current_chunk.append(line)
        else:
            current_chunk.append(line)
    
    # Last chunk
    if current_chunk:
        chunks.append({
            "text": "\n".join(current_chunk).strip(),
            "metadata": {
                **frontmatter,
                "section": current_heading,
                "chunk_id": chunk_counter
            }
        })
    
    return chunks