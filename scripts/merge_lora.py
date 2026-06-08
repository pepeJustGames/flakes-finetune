#!/usr/bin/env python3
"""Merge LoRA adapter with base model for standalone inference."""

import argparse
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
import torch

def merge_model(base_model: str, lora_adapter: str, output_dir: str):
    print(f"Loading base model: {base_model}")
    tokenizer = AutoTokenizer.from_pretrained(base_model)
    base = AutoModelForCausalLM.from_pretrained(
        base_model,
        torch_dtype=torch.float16,
        device_map="auto"
    )
    
    print(f"Loading LoRA adapter: {lora_adapter}")
    model = PeftModel.from_pretrained(base, lora_adapter)
    model = model.merge_and_unload()
    
    print(f"Saving merged model to: {output_dir}")
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    print("Done! Model ready for GGUF conversion.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="unsloth/Meta-Llama-3.1-8B")
    parser.add_argument("--lora", required=True)
    parser.add_argument("--output", default="./outputs/flakes-1.5-merged")
    args = parser.parse_args()
    merge_model(args.base, args.lora, args.output)