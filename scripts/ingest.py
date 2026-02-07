import os
import re
import json
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
from colorama import Fore, Style, init

# Initialize colors
init(autoreset=True)

# Load environment variables
load_dotenv()

# Config
INPUT_FILE = r'../docs/Support_Guide_Master_v1.md'
OUTPUT_FILE = r'./vector_store.json'
API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    print(f"{Fore.YELLOW}[WARNING] OPENAI_API_KEY not found in .env. Embeddings will be skipped (Mock Mode).{Style.RESET_ALL}")

client = OpenAI(api_key=API_KEY) if API_KEY else None

def parse_markdown_to_chunks(file_path):
    """
    Splits a markdown file into semantic chunks based on headers.
    Returns a list of dicts: {'id': str, 'title': str, 'content': str}
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"{Fore.RED}[ERROR] File not found: {file_path}{Style.RESET_ALL}")
        return []

    # Regex to find headers (e.g., "# Unit 1", "## 1.1 Overview")
    # Captures the level (#), the title text, and the content following it
    header_pattern = re.compile(r'^(#{1,3})\s+(.+)$', re.MULTILINE)
    
    chunks = []
    matches = list(header_pattern.finditer(text))
    
    for i, match in enumerate(matches):
        level = match.group(1)
        title = match.group(2).strip()
        start = match.end()
        
        # End is the start of the next match, or end of file
        end = matches[i+1].start() if i + 1 < len(matches) else len(text)
        
        content = text[start:end].strip()
        
        if content:  # Only save if there is content
            chunks.append({
                "id": f"chunk_{i}",
                "level": len(level),
                "title": title,
                "content": content,
                "full_text": f"{title}\n\n{content}"
            })
            
    print(f"{Fore.GREEN}[INFO] Parsed {len(chunks)} chunks from {file_path}{Style.RESET_ALL}")
    return chunks

def get_embedding(text):
    """
    Generates embedding using OpenAI API.
    """
    if not client:
        return np.random.rand(1536).tolist() # Mock embedding for testing
    
    try:
        text = text.replace("\n", " ")
        return client.embeddings.create(input=[text], model="text-embedding-3-small").data[0].embedding
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Embedding failed: {e}{Style.RESET_ALL}")
        return []

def main():
    print(f"{Fore.CYAN}--- WiseBot RAG Ingestion ---{Style.RESET_ALL}")
    
    # 1. Parse
    chunks = parse_markdown_to_chunks(INPUT_FILE)
    if not chunks:
        return

    # 2. Embed
    print(f"{Fore.CYAN}[INFO] Generating embeddings...{Style.RESET_ALL}")
    vector_store = []
    
    for i, chunk in enumerate(chunks):
        print(f"Processing chunk {i+1}/{len(chunks)}: {chunk['title'][:30]}...")
        embedding = get_embedding(chunk['full_text'])
        
        chunk['embedding'] = embedding
        vector_store.append(chunk)

    # 3. Save
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(vector_store, f, indent=2)
        
    print(f"{Fore.GREEN}[SUCCESS] Vector store saved to {OUTPUT_FILE} ({len(vector_store)} records){Style.RESET_ALL}")

if __name__ == "__main__":
    main()
