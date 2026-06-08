# Flakes 1.5 GGUF Conversion Guide

## Prerequisites
- Entrenar con axolotl primero
- Modelo mergeado en outputs/flakes-1.5-merged/

## Convert to GGUF (Run after training)

### Option 1: llama.cpp (Recommended)
```bash
# Install llama.cpp
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp

# Convert
python convert_hf_to_gguf.py \
  ../../outputs/flakes-1.5-merged/ \
  --outtype q4_k_m \
  --outfile ../../outputs/flakes-1.5.Q4_K_M.gguf
```

### Option 2: unsloth
```python
from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(
    "./outputs/flakes-1.5-merged", load_in_4bit=True
)
model.save_pretrained_gguf("outputs/", "flakes-1.5.Q4_K_M.gguf", quantization_method="q4_k_m")
```

### Option 3: ollama direct
```bash
# Once you have the merged HuggingFace model
# Upload to Hugging Face Hub, then:
ollama create flakes-1.5-independent \
  --from docker.io/hf.co/[username]/flakes-1.5-merged:Q4_K_M
```

## Test the GGUF
```bash
# Local test
llama.cpp/main -m outputs/flakes-1.5.Q4_K_M.gguf -p "Hola, quien eres?"

# In Ollama (standalone)
ollama create flakes-final --from outputs/flakes-1.5.Q4_K_M.gguf
ollama run flakes-final
```

## Deploy to Hugging Face
1. Create model repo on huggingface.co
2. Upload GGUF file
3. Add spaces/app.py for inference API