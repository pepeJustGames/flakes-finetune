# Fine-tuning Roadmap

## Phase 0: Foundation (v0.1) - Complete
- [x] Dataset structure and validation scripts
- [x] Synthetic data generation
- [x] Initial 327 examples
- [x] Flakes 1.5 running on Llama 3.1 8B

## Phase 1: LoRA Training (v0.2) - Next
- [ ] Train on Llama 3.1 8B with LoRA (configs/llama31-lora.yaml)
- [ ] Evaluate loss and quality metrics
- [ ] Iterate on dataset quality (target 2000+ examples)

## Phase 2: Merge & Standalone (v0.3)
- [ ] Merge LoRA adapter with base model
- [ ] Convert to GGUF standalone
- [ ] Replace flakes-1.5 with independent model

## Phase 3: Memory Integration (v0.4)
- [ ] Add conversation memory layer
- [ ] Implement context window management
- [ ] Test with real workflows

## Phase 4: Agent Features (v0.5)
- [ ] Email/calendar tool integration
- [ ] Create inference script
- [ ] CI/CD for model updates

## Resource Requirements

| Phase | VRAM | Time | Examples |
|-------|------|------|----------|
| 0 | 8GB | 1 hour | 500 |
| 1 | 12GB | 2-4 hours | 2000+ |
| 2 | 8GB | 1 hour | - |
| 3 | 8GB | 30 min | 100 eval |
| 4 | 6GB | 1 hour | - |