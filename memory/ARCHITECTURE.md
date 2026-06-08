# Local Memory Architecture Proposal

## Overview

Flakes uses a lightweight session-based memory system designed for single-developer workflows.

## Storage Layers

### 1. Session Memory (Current Conversation)
- **Location**: In-memory (dict)
- **TTL**: Until session ends
- **Size Limit**: 2048 tokens
- **Structure**:
```python
session = {
    "context": {"project": "name", "stack": ["React", "Supabase"]},
    "history": [{"role": "user", "content": "..."}],
    "preferences": {"concise": True, "code_first": True}
}
```

### 2. Project Memory (Per Project)
- **Location**: `./memory/projects/{project_id}.json`
- **TTL**: Persistent
- **Max Size**: 10MB/project
- **Content**:
  - Architecture decisions
  - Code snippets
  - API keys (local only, .gitignore)
  - Preferences

### 3. User Memory (Global Preferences)
- **Location**: `./memory/user.json`
- **Content**:
  - Preferred tech stack
  - Communication style
  - Common workflows

## Implementation

```python
# memory/store.py
import json
from pathlib import Path

class MemoryStore:
    def __init__(self, base_path: Path = Path("./memory")):
        self.base = base_path
        self.base.mkdir(exist_ok=True)
    
    def get_context(self, project_id: str) -> dict:
        path = self.base / f"{project_id}.json"
        return json.loads(path.read_text()) if path.exists() else {}
    
    def save_context(self, project_id: str, data: dict):
        path = self.base / f"{project_id}.json"
        path.write_text(json.dumps(data, indent=2))
```

## Integration with Ollama

```python
# inference.py
import ollama
from memory.store import MemoryStore

def chat_with_memory(messages, project_id="default"):
    store = MemoryStore()
    context = store.get_context(project_id)
    
    # Inject context into system prompt
    system = f"You are Flakes. Context: {json.dumps(context)}"
    
    response = ollama.chat(
        model="qwen3-4b",
        messages=[{"role": "system", "content": system}] + messages
    )
    
    return response
```

## Future Extensions

- Vector memory with sentence-transformers
- Automatic context summarization
- Project templates integration