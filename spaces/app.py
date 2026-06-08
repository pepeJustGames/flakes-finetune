# app.py - Hugging Face Spaces inference
import os
import gradio as gr
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

model_id = os.getenv("MODEL_ID", "unsloth/Meta-Llama-3.1-8B")

tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype=torch.float16,
    device_map="auto"
)

def respond(message, history):
    inputs = tokenizer(message, return_tensors="pt").to(model.device)
    outputs = model.generate(**inputs, max_new_tokens=256, temperature=0.3)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

demo = gr.ChatInterface(
    fn=respond,
    title="Flakes 1.5",
    description="Creado por ZalomoLabs"
)

if __name__ == "__main__":
    demo.launch()