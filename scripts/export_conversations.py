#!/usr/bin/env python3
"""Export conversations from various formats into training JSONL format."""

import json
from pathlib import Path
from typing import List, Dict, Any

def export_chat_format(input_path: Path, output_path: Path):
    """Export from simple chat format: [Q, A, Q, A, ...] pairs."""
    with open(input_path, 'r', encoding='utf-8') as f:
        lines = [l.strip() for l in f.readlines()]
    
    conversations = []
    for i in range(0, len(lines) - 1, 2):
        if lines[i] and lines[i+1]:
            conversations.append({
                "messages": [
                    {"role": "user", "content": lines[i]},
                    {"role": "assistant", "content": lines[i+1]}
                ]
            })
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for conv in conversations:
            f.write(json.dumps(conv) + '\n')
    
    print(f"Exported {len(conversations)} conversations")

def export_dialogue_format(input_path: Path, output_path: Path):
    """Export from Human:/Assistant: format."""
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    conversations = []
    current_conv = []
    
    for line in content.split('\n'):
        if line.startswith('Human:'):
            current_conv.append({"role": "user", "content": line[6:].strip()})
        elif line.startswith('Assistant:') or line.startswith('AI:'):
            current_conv.append({"role": "assistant", "content": line.split(':', 1)[1].strip()})
        elif not line.strip() and current_conv:
            if len(current_conv) >= 2:
                conversations.append({"messages": current_conv})
            current_conv = []
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for conv in conversations:
            f.write(json.dumps(conv) + '\n')
    
    print(f"Exported {len(conversations)} conversations")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="Input file")
    parser.add_argument("--output", "-o", default="output.jsonl")
    parser.add_argument("--format", "-f", choices=["chat", "dialogue"], default="chat")
    
    args = parser.parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)
    
    if args.format == "chat":
        export_chat_format(input_path, output_path)
    else:
        export_dialogue_format(input_path, output_path)