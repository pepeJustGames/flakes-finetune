# Entrenamiento en Google Colab (GRATIS)
# GPU: Tesla T4/K80 (12h session)

# 1. Upload to Hugging Face primero
# git clone https://github.com/[TU_USUARIO]/flakes-finetune
# pip install huggingface_hub

# 2. En Colab:
# !pip install -q axolotl transformers peft bitsandbytes
# 
# from huggingface_hub import notebook_login
# notebook_login()
# 
# !git clone https://github.com/[TU_USUARIO]/flakes-finetune
# %cd flakes-finetune
# !accelerate launch -m axolotl.train configs/llama31-lora.yaml

# 3. Push trained model
# !huggingface-cli login
# !git lfs install
# !git clone https://huggingface.co/[TU_USUARIO]/flakes-1.5-trained
# cp -r outputs/flakes-1.5 checkpoints/
# !cd checkpoints && git add . && git commit -m "trained" && git push