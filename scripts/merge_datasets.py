#!/usr/bin/env python3
"""Merge multiple JSONL datasets into a single training file."""

import json
import sys
from pathlib import Path
from typing import List, Dict, Any

def load_jsonl(filepath: Path) -> List[Dict[str, Any]]:
    """Load all conversations from a JSONL file."""
    conversations = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                conversations.append(json.loads(line))
    return conversations

def merge_datasets(input_paths: List[Path], output_path: Path, shuffle: bool = True):
    """Merge multiple datasets into one."""
    all_conversations = []
    
    for path in input_paths:
        if path.is_file():
            convs = load_jsonl(path)
            print(f"Loaded {len(convs)} conversations from {path.name}")
            all_conversations.extend(convs)
        elif path.is_dir():
            for jsonl in path.glob("*.jsonl"):
                convs = load_jsonl(jsonl)
                print(f"Loaded {len(convs)} conversations from {jsonl.name}")
                all_conversations.extend(convs)
    
    if shuffle:
        import random
        random.shuffle(all_conversations)
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for conv in all_conversations:
            f.write(json.dumps(conv) + '\n')
    
    print(f"\n[DONE] Merged {len(all_conversations)} total conversations to {output_path}")

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Merge JSONL datasets")
    parser.add_argument("inputs", nargs="+", help="Input files or directories")
    parser.add_argument("--output", "-o", required=True, help="Output JSONL file")
    parser.add_argument("--no-shuffle", action="store_true", help="Don't shuffle output")
    
    args = parser.parse_args()
    input_paths = [Path(p) for p in args.inputs]
    output_path = Path(args.output)
    
    merge_datasets(input_paths, output_path, shuffle=not args.no_shuffle)

if __name__ == "__main__":
    main()