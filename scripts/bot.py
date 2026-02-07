import os
import json
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
from colorama import Fore, Style, init

# Initialize
init(autoreset=True)
load_dotenv()

VECTOR_STORE_PATH = r'./vector_store.json'
API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    print(f"{Fore.YELLOW}[WARNING] No OpenAI API Key found. Using Mock Mode (Random Retrieval/Responses).{Style.RESET_ALL}")

client = OpenAI(api_key=API_KEY) if API_KEY else None

def load_store():
    try:
        with open(VECTOR_STORE_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"{Fore.RED}[ERROR] vector_store.json not found. Run ingest.py first.{Style.RESET_ALL}")
        return []

def get_embedding(text):
    if not client:
        return np.random.rand(1536).tolist()
    text = text.replace("\n", " ")
    return client.embeddings.create(input=[text], model="text-embedding-3-small").data[0].embedding

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def retrieve(query, store, top_k=3):
    query_vec = get_embedding(query)
    scores = []
    
    for chunk in store:
        if 'embedding' not in chunk: continue
        score = cosine_similarity(query_vec, chunk['embedding'])
        scores.append((score, chunk))
    
    # Sort by score desc
    scores.sort(key=lambda x: x[0], reverse=True)
    return scores[:top_k]

def generate_answer(query, context_chunks):
    if not client:
        return f"[MOCK ANSWER] Based on the docs, here is how you handle '{query}'..."

    context_text = "\n\n".join([f"--- {c['title']} ---\n{c['content']}" for score, c in context_chunks])
    
    system_prompt = """You are WiseBot, an expert support agent for the Wise.live platform. 
    Use the provided CONTEXT to answer the user's question accurately. 
    If the answer is not in the context, say "I don't have that information in the support guide."
    Keep answers professional, concise, and instructional."""

    user_prompt = f"Context:\n{context_text}\n\nUser Question: {query}"

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content

def main():
    store = load_store()
    if not store: return

    print(f"{Fore.CYAN}--- WiseBot Assistant (Type 'exit' to quit) ---{Style.RESET_ALL}")
    
    while True:
        query = input(f"{Fore.GREEN}You: {Style.RESET_ALL}")
        if query.lower() in ['exit', 'quit']:
            break
            
        # 1. Retrieve
        top_chunks = retrieve(query, store)
        
        # 2. Show Sources (Transparency)
        print(f"\n{Fore.yellow}Thinking... Found relevant sections:{Style.RESET_ALL}")
        for score, chunk in top_chunks:
            print(f" - [{score:.4f}] {chunk['title']}")
            
        # 3. Generate
        print(f"\n{Fore.CYAN}WiseBot:{Style.RESET_ALL}")
        answer = generate_answer(query, top_chunks)
        print(answer + "\n")

if __name__ == "__main__":
    main()
