# Supported AI Models

The AI narration layer (`ai.py`) is provider-agnostic. Set `AI_PROVIDER` in `.env` to switch.

## Ollama (local, default)

Any model available via `ollama pull` works. Tested/recommended:

| Model | Notes |
|---|---|
| `llama3` | Default. Good balance of speed and quality for incident explanations. |
| `llama3.1` | Slightly better reasoning, larger download. |
| `mistral` | Fast, lighter weight — good for lower-spec machines. |
| `qwen2.5` | Strong structured-output adherence for the fixed prompt format used here. |

```bash
ollama pull llama3
ollama serve
```

Set in `.env`:
```
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3
```

## OpenAI (cloud, optional)

Requires an API key from [platform.openai.com](https://platform.openai.com).

| Model | Notes |
|---|---|
| `gpt-4o-mini` | Default. Cheap, fast, sufficient for this prompt structure. |
| `gpt-4o` | Higher quality narration, higher cost. |
| `gpt-4.1-mini` | Alternative if available on your account. |

Set in `.env`:
```
AI_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
```

## Adding a New Provider

`ai.py` exposes `generate_explanation(prompt, config)` as the single routing point. To add a provider:
1. Write a `_call_<provider>(prompt, config)` function following the existing error-handling pattern (catch exceptions, return `FALLBACK_NOTICE + ...` rather than raising)
2. Add a branch in `generate_explanation`
3. Document required environment variables here
