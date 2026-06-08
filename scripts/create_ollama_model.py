#!/usr/bin/env python3
"""Create Flakes model in Ollama from Modelfile."""

import subprocess
import sys
from pathlib import Path

def create_ollama_model(version="1.0"):
    """Build Flakes model in Ollama."""
    if version == "1.5":
        modelfile = Path(__file__).parent.parent / "Modelfile.llama31"
        model_name = "flakes-1.5"
    else:
        modelfile = Path(__file__).parent.parent / "Modelfile"
        model_name = "flakes"
    
    if not modelfile.exists():
        print(f"[ERROR] {modelfile.name} not found")
        sys.exit(1)
    
    try:
        result = subprocess.run(
            ["ollama", "create", model_name, "-f", str(modelfile)],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(f"[DONE] Flakes {version} model created in Ollama")
            print(f"Usage: ollama run {model_name}")
        else:
            print(f"[ERROR] {result.stderr}")
            sys.exit(1)
            
    except FileNotFoundError:
        print("[ERROR] Ollama not found. Install from https://ollama.com")
        sys.exit(1)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", "-v", default="1.0", help="Flakes version")
    args = parser.parse_args()
    create_ollama_model(args.version)