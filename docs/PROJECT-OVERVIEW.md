# Flakes-Finetune: Project Overview

## File Tree

```
flakes-finetune/
├── .vscode/
│   └── settings.json           # VS Code config
├── datasets/
│   ├── raw/
│   │   ├── supabase-auth.jsonl # Auth example
│   │   ├── deployment-strategy.jsonl
│   │   ├── firebase-vs-supabase.jsonl
│   │   └── saas-mvp.jsonl
│   ├── merged/                 # Merged training data
│   └── synthetic/              # Generated examples
├── scripts/
│   ├── validate_dataset.py     # JSONL validation
│   ├── merge_datasets.py       # Combine datasets
│   ├── export_conversations.py # Format conversion
│   ├── generate_synthetic.py   # Synthetic data
│   └── test_baseline.py        # Ollama test runner
├── configs/
│   └── qwen3-lora.yaml         # Axolotl config
├── templates/
│   └── prompts.md              # Prompt templates
├── eval/
│   ├── coding-supabase-rls.jsonl
│   ├── product-monorepo.jsonl
│   └── startup-pricing.jsonl
├── docs/
│   ├── PERSONALITY.md          # Flakes traits
│   ├── ROADMAP.md              # Fine-tuning roadmap
│   ├── TESTING.md              # Testing strategy
│   └── VERSIONING.md           # Versioning guide
├── memory/
│   └── ARCHITECTURE.md         # Memory proposal
├── .env.example                # Environment template
├── .gitignore
├── README.md
└── requirements.txt
```

## Script Responsibilities

| Script | Purpose | Usage |
|--------|---------|-------|
| `validate_dataset.py` | Check JSONL format | `python scripts/validate_dataset.py datasets/` |
| `merge_datasets.py` | Combine multiple files | `python scripts/merge_datasets.py --output datasets/merged/train.jsonl datasets/raw/` |
| `export_conversations.py` | Convert formats | `python scripts/export_conversations.py chat.txt --format chat` |
| `generate_synthetic.py` | Create training data | `python scripts/generate_synthetic.py --count 100` |
| `test_baseline.py` | Test with Ollama | `python scripts/test_baseline.py` |

## Quick Start

```bash
pip install -r requirements.txt

# Generate more data
python scripts/generate_synthetic.py --count 200 --output datasets/synthetic/more.jsonl

# Merge and validate
python scripts/merge_datasets.py datasets/raw/ datasets/synthetic/ --output datasets/merged/train.jsonl
python scripts/validate_dataset.py datasets/merged/train.jsonl
```