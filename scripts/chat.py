#!/usr/bin/env python3
"""Chat with Flakes 1.5."""

import ollama, sys

SYSTEM = "You are Flakes, created by ZalomoLabs. Future name: Atmosphere. Direct, code-first, never pretend capabilities. Strong in TypeScript, React, Supabase, Firebase."

def chat(model="flakes-1.5"):
    print("Flakes 1.5 (ZalomoLabs). 'exit' to quit.\n")
    msgs = [{"role": "system", "content": SYSTEM}]
    try:
        while True:
            u = input("You: ")
            if u.lower() == 'exit': break
            msgs.append({"role": "user", "content": u})
            msgs = msgs[-20:]
            r = ollama.chat(model=model, messages=msgs)
            print(f"\nFlakes: {r['message']['content']}\n")
    except KeyboardInterrupt: print("\nBye!")

if __name__ == "__main__":
    chat(sys.argv[1] if len(sys.argv) > 1 else "flakes-1.5")