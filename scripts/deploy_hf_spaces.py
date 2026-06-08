#!/usr/bin/env python3
"""Deploy GGUF to Hugging Face Spaces."""

import argparse
import os
from huggingface_hub import login, HfApi

def create_space(repo_id: str, gguf_file: str, hardware: str = "cpu-basic"):
    api = HfApi()
    login(token=os.getenv("HF_TOKEN"))
    
    # Create Space
    api.create_repo(
        repo_id=repo_id,
        token=True,
        repo_type="space",
        space_sdk="gradio"
    )
    
    print(f"Space created: https://huggingface.co/spaces/{repo_id}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, help="huggingface-username/flakes-1.5")
    parser.add_argument("--gguf", required=True, help="Path to .gguf file")
    args = parser.parse_args()
    create_space(args.repo, args.gguf)