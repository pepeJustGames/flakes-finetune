#!/usr/bin/env python3
"""Quick test of Flakes vs baseline responses."""

import json
import ollama
from pathlib import Path

EVAL_PROMPTS = [
    "How do I add auth to a Next.js app with Supabase?",
    "What's the leanest way to build a SaaS MVP?",
    "Explain the difference between SSR and ISR in Next.js",
    "How should I structure my database for multi-tenancy?",
    "What's a good pricing strategy for indie SaaS?"
]

def quick_evaluate():
    """Test current model responses."""
    print("Testing Flakes (Qwen3 4B via Ollama)\n")
    
    for prompt in EVAL_PROMPTS:
        print(f"Q: {prompt}")
        try:
            response = ollama.chat(model="qwen3:4b", messages=[{"role": "user", "content": prompt}])
            print(f"A: {response['message']['content'][:200]}...\n")
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    quick_evaluate()