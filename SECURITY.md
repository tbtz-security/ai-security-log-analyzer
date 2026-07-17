# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| 1.0.x | ✅ |
| < 1.0 | ❌ |

## Reporting a Vulnerability

This is a portfolio/demo project, not a production security tool. That said, if you find a real vulnerability (e.g. a way to trigger unsafe file handling, injection via crafted log content, or credential leakage through the AI provider integration), please report it by opening a GitHub issue tagged `security` or contacting the maintainer directly rather than filing a public exploit walkthrough.

Please include:
- A description of the issue and its potential impact
- Steps to reproduce (a minimal crafted log file, if relevant)
- Your suggested fix, if you have one

## Scope Notes

- This tool parses untrusted log files. Log content is treated as data, not executed — but if you extend the parser, avoid `eval`/`exec` on any field derived from log content.
- API keys (`OPENAI_API_KEY`) are read from environment variables only and are never logged or written to `reports/`. Do not commit a populated `.env` file.
- The bundled sample log (`sample_logs/auth.log`) is synthetic. No real IP, hostname, or credential data is included.
