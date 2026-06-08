#!/bin/bash
# One-command setup: entrena en Colab y deploy automático
# Requiere: cuenta HF, token en secrets

set -e

echo "🚀 Flakes 1.5 Quick Deploy (100% free)"

# 1. Prep dataset
python3 scripts/validate_dataset.py datasets/merged/flakes-1.5.jsonl || python scripts/validate_dataset.py datasets/merged/flakes-1.5.jsonl

# 2. Push to Hugging Face for Colab
echo "📤 Push to Hugging Face..."
git add datasets/merged/flakes-1.5.jsonl
git commit -m "Update dataset" || true
git push origin main

# 3. Instruction manual
cat << 'EOF'

===========================================
📋 SIGUE ESTOS PASOS (5 minutos):
===========================================

1. ve a: https://colab.research.google.com/github/zalomos/flakes-finetune/blob/main/docs/COLAB-TRAIN.ipynb
2. ejecuta todas las celdas (entrenará gratis)
3. al terminar, GitHub Actions convertirá a GGUF automaticamente
4. descarga el .gguf de Actions y sube a Hugging Face

EOF