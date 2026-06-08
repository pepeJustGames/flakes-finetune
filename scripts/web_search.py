#!/usr/bin/env python3
"""Web search assistant using DuckDuckGo + Phi-3 Mini."""

import requests, ollama, sys, json
from urllib.parse import quote_plus

def search_ddg(query: str) -> list:
    """Search DuckDuckGo instant answer API."""
    try:
        url = f"https://api.duckduckgo.com/?q={quote_plus(query)}&format=json&no_html=1"
        resp = requests.get(url, timeout=5)
        data = resp.json()
        
        results = []
        if data.get('Abstract'):
            results.append(data['Abstract'])
        if data.get('RelatedTopics'):
            for r in data['RelatedTopics'][:3]:
                results.append(r.get('Text', ''))
        return results[:5]
    except:
        return ["Search failed"]

def summarize_with_phi(query: str) -> str:
    """Summarize search results with Phi-3 Mini."""
    results = search_ddg(query)
    context = "\n".join(results)
    
    prompt = f"Query: {query}\nResults:\n{context}\n\nSummarize key points in 3 lines."
    
    try:
        r = ollama.chat(model="phi3:mini", messages=[{"role": "user", "content": prompt}])
        return r['message']['content']
    except:
        return f"Phi-3 Mini unavailable. Raw: {context[:200]}"

def web_search(query: str):
    """Flakes web search - search + summarize."""
    print(f"Buscando: {query}")
    summary = summarize_with_phi(query)
    print(f"\nResumen:\n{summary}\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python web_search.py <query>")
        sys.exit(1)
    web_search(" ".join(sys.argv[1:]))