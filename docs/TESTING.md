# Evaluation Testing Roadmap

## Unit Tests (per script)

1. `test_validate_dataset.py` - Dataset validation
2. `test_merge_datasets.py` - Merge correctness
3. `test_export_conversations.py` - Format conversion

## Integration Tests

1. Full pipeline: export → validate → merge → synthetic
2. Ollama inference test with sample prompts
3. Memory architecture mock tests

## Quality Tests (manual)

1. **Coding Tasks**: Compare baseline vs fine-tuned code quality
2. **Product Advice**: Evaluate practicality of suggestions
3. **Startup Guidance**: Measure actionability of recommendations

## Metrics

| Metric | Target | Method |
|--------|--------|--------|
| Dataset Validity | 100% | validate_dataset.py |
| Helpfulness | 4/5 | Manual rating |
| Code Correctness | 90% | Runs without errors |
| Conciseness | <200 tokens | Average response |

## Test Execution

```bash
# Run unit tests
pytest tests/ -v

# Validate pipeline
python scripts/validate_dataset.py datasets/merged/

# Manual quality check
python -c "import ollama; print(ollama.chat('qwen3-4b', 'How to deploy React?'))"
```