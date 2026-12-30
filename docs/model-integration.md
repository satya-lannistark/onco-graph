# Model integration

**Strategy:** Deterministic graph retrieval baseline; optional local foundation model can summarize retrieved fictional evidence, with citations returned separately.

## Model references

- [MedGemma](https://developers.google.com/health-ai-developer-foundations/medgemma)
- [MedGemma model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card)
- [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)

The optional adapter expects an operator-provided HTTP server on loopback that implements `/v1/chat/completions`. It does not install a runtime or download models. Check model terms, memory, tokenizer and server capabilities before use. Example configuration (macOS/Linux):

```bash
export LAB_MODEL_ENDPOINT=http://127.0.0.1:8000/v1/chat/completions
export LAB_MODEL_ID=YOUR_LOCAL_MODEL_ID
```

Use a different dashboard port (e.g. `python -m lab --serve --port 8080`). Set the appropriate optional field only in projects with implemented inference calls (`use_local_model: true` or MedGuard's `mode: "local-model"`). The baseline remains the default. The current build verifies the adapter's local-only safety guards, not compatibility with any particular model runtime or performance of model weights.

MedGemma and Qwen are external models, governed by their own terms. Their weights are not redistributed. This project's MIT license covers the new code only.
