#!/usr/bin/env python3
"""Validate JSONL datasets for fine-tuning format."""

import json
import sys
from pathlib import Path
from typing import List, Dict, Any

def validate_conversation(conv: Dict[str, Any], line_num: int) -> List[str]:
    """Validate a single conversation entry."""
    errors = []
    
    if "messages" not in conv:
        errors.append(f"Line {line_num}: Missing 'messages' key")
        return errors
    
    messages = conv["messages"]
    if not isinstance(messages, list) or len(messages) < 2:
        errors.append(f"Line {line_num}: 'messages' must be list with 2+ entries")
        return errors
    
    for i, msg in enumerate(messages):
        if "role" not in msg:
            errors.append(f"Line {line_num}, message {i}: Missing 'role'")
        elif msg["role"] not in ["user", "assistant", "system"]:
            errors.append(f"Line {line_num}, message {i}: Invalid role '{msg['role']}'")
        if "content" not in msg:
            errors.append(f"Line {line_num}, message {i}: Missing 'content'")
    
    user_count = sum(1 for m in messages if m.get("role") == "user")
    assistant_count = sum(1 for m in messages if m.get("role") == "assistant")
    
    if user_count == 0:
        errors.append(f"Line {line_num}: No user messages found")
    if assistant_count == 0:
        errors.append(f"Line {line_num}: No assistant messages found")
    
    return errors

def validate_file(filepath: Path) -> bool:
    """Validate an entire JSONL file."""
    errors = []
    
    with open(filepath, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                conv = json.loads(line)
                errors.extend(validate_conversation(conv, line_num))
            except json.JSONDecodeError as e:
                errors.append(f"Line {line_num}: Invalid JSON - {e}")
    
    if errors:
        print(f"\n[ERROR] {filepath.name} has {len(errors)} errors:")
        for err in errors[:10]:
            print(f"  {err}")
        return False
    
    print(f"[OK] {filepath.name} is valid ({line_num} entries)")
    return True

def main(paths: List[str]):
    """Validate all JSONL files in given paths."""
    all_valid = True
    
    for path_str in paths:
        path = Path(path_str)
        if path.is_file() and path.suffix == '.jsonl':
            all_valid &= validate_file(path)
        elif path.is_dir():
            for jsonl in path.glob("*.jsonl"):
                all_valid &= validate_file(jsonl)
    
    sys.exit(0 if all_valid else 1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_dataset.py <file-or-dir> [more...]")
        sys.exit(1)
    main(sys.argv[1:])