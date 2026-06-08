# Flakes - AI Assistant for ZalomoLabs

**Flakes** (future: Atmosphere) is a specialized AI assistant for ZalomoLabs, initially based on Llama 3.1 8B via Ollama with plans for LoRA fine-tuning.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Validate your dataset (334 examples)
python scripts/validate_dataset.py datasets/raw/

# Merge datasets
python scripts/merge_datasets.py --output datasets/merged/flakes-1.5.jsonl datasets/raw/ datasets/synthetic/

# Generate synthetic examples
python scripts/generate_synthetic.py --count 100 --output datasets/synthetic/
```

## Current Model

Flakes 1.5 is available: `ollama run flakes-1.5` (based on Llama 3.1 8B)

## Web Search (Cheap IA)

Uses DuckDuckGo + Phi-3 Mini (3.8B, free):
```bash
python scripts/web_search.py "typescript best practices 2026"
```

## Use Flakes in Ollama

```bash
# Run the assistant
ollama run flakes-1.5

# Or use chat.py for session
python scripts/chat.py
```

## Project Structure

```
flakes-finetune/
├── .vscode/
│   └── settings.json           # VS Code config
├── datasets/
│   ├── raw/                   # Original datasets
│   │   ├── supabase-auth.jsonl
│   │   ├── deployment-strategy.jsonl
│   │   ├── firebase-vs-supabase.jsonl
│   │   └── saas-mvp.jsonl
│   ├── merged/                # Merged datasets
│   └── synthetic/             # Generated examples
├── scripts/                   # Utility scripts
│   ├── validate_dataset.py
│   ├── merge_datasets.py
│   ├── export_conversations.py
│   ├── generate_synthetic.py
│   ├── create_ollama_model.py
│   ├── chat.py
│   ├── web_search.py            # DuckDuckGo + Phi-3 Mini
│   └── test_baseline.py
├── configs/                   # Configuration templates
│   ├── qwen3-lora.yaml
│   └── llama31-lora.yaml
├── templates/                 # Prompt templates
│   └── prompts.md
├── eval/                      # Evaluation datasets
│   ├── coding-supabase-rls.jsonl
│   ├── product-monorepo.jsonl
│   └── startup-pricing.jsonl
├── docs/
│   ├── PERSONALITY.md
│   ├── PROJECT-OVERVIEW.md
│   ├── ROADMAP.md
│   ├── TESTING.md
│   └── VERSIONING.md
├── memory/                    # Local memory architecture
│   └── ARCHITECTURE.md
├── outputs/                   # Fine-tuned model outputs
├── Modelfile                    # Ollama model definition
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Personality

Flakes is professional yet approachable, with expertise in coding, product design, startups, and modern web technologies (React, TypeScript, Firebase, Supabase). Think indie developer with limited resources - avoid unnecessary complexity and explain decisions clearly.

## Roadmap

- v0.1: Dataset preparation and validation (current)
- v0.2: Synthetic data generation
- v0.3: LoRA fine-tuning with axolotl
- v0.4: Local memory integration
- v0.5: Cloud deployment preparation