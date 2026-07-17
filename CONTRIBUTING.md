# Contributing to AI Security Log Analyzer

Thanks for considering a contribution — this started as a portfolio project but PRs and issues are genuinely welcome.

## Getting Started

```bash
git clone https://github.com/<your-username>/AI-Security-Log-Analyzer.git
cd AI-Security-Log-Analyzer
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

## How to Contribute

1. Check open [Issues](../../issues) for something to work on, or open a new one to discuss your idea first for larger changes
2. Fork the repo and create a branch: `git checkout -b feature/short-description`
3. Make your changes, keeping to the existing style (type hints, docstrings, PEP 8)
4. Test manually against `sample_logs/auth.log` and, ideally, a log you construct to cover your new detection case
5. Commit with a clear, descriptive message (see commit style below)
6. Open a pull request describing **what** changed and **why**

## Commit Style

Use short, imperative-mood messages, e.g.:
```
Add GeoIP enrichment for attacking IPs
Fix brute-force threshold off-by-one
Update README architecture diagram
```

## Code Style

- Python 3.11+, type hints on public functions
- Docstrings on modules and non-trivial functions
- Keep `analyzer.py` free of UI/AI dependencies — it should remain independently testable
- Run `python -m py_compile *.py` before submitting to catch syntax errors

## Reporting Bugs

Open an issue with:
- What you expected vs. what happened
- A minimal log snippet that reproduces it (sanitize any real IPs/hostnames)
- Python version and OS

## Feature Requests

Open an issue describing the use case, not just the feature — it helps prioritize against the [Roadmap](ROADMAP.md).
