# Versioning Strategy

## Components

| Component | Version Format | Description |
|-----------|--------------|-------------|
| Dataset | semantic (v1.0.0) | Data schema & content |
| Model | git tag + date | Fine-tuned model checkpoint |
| Code | semantic | Scripts and utilities |
| Prompts | semantic | Template versions |

## Dataset Versioning

### Schema Version (X.y.z)
- X: Breaking changes (new format)
- y: New fields (backwards compatible)
- z: Content additions

### Content Version (x.Y.z)
- Major content milestone
- Quality threshold reached

### Build Version (x.y.Z)
- Daily/synthetic additions

## Tagging Convention

```
datasets/v1.0.0     # Initial dataset
models/qwen3-lora-v1.0.0-20260607  # Model + date
scripts/v0.1.0      # Initial scripts
prompts/v1.0.0      # Initial templates
```

## Branch Strategy

```
main       # Production-ready dataset/model
dev        # Active development
feat/*     # New features/datasets
hotfix/*   # Quick fixes
eval/*     # Evaluation experiments
```

## Release Process

1. Validate all datasets
2. Run synthetic generation
3. Merge and shuffle
4. Tag dataset version
5. Train model (optional)
6. Evaluate quality
7. Update tag if acceptable

## Example

Current: `datasets/v0.1.0` (500 examples, basic format)
Next: `datasets/v0.2.0` (add synthetic + 1000 total)