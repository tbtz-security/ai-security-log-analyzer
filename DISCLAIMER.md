# Disclaimer

AI Security Log Analyzer is an educational and portfolio project. It is **not** a certified or production-grade SIEM/SOC tool.

- Detection logic is signature/heuristic-based and will produce both false positives and false negatives on real-world traffic.
- AI-generated explanations (via Ollama/OpenAI) are advisory only and should never be the sole basis for an incident response decision.
- Do not upload logs containing real, sensitive, or production credential/PII data to a cloud AI provider (OpenAI) without reviewing your organization's data handling policies first. The local Ollama backend keeps all data on-device.
- The bundled sample log is entirely synthetic; any resemblance to real IP addresses or hostnames is coincidental.
- No warranty is provided — see [LICENSE](LICENSE) (MIT).
