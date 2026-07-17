<p align="center">
  <img src="assets/logo.png" width="180" alt="AI Security Log Analyzer logo">
</p>

<h1 align="center">AI Security Log Analyzer</h1>

<p align="center">
  Upload a Linux <code>auth.log</code>, detect suspicious activity, map it to MITRE ATT&CK,<br/>
  and generate a professional SOC incident report — all in a Streamlit dashboard.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white">
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-1.38-FF4B4B?logo=streamlit&logoColor=white">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green">
  <img alt="MITRE ATT&CK" src="https://img.shields.io/badge/MITRE%20ATT%26CK-mapped-critical">
  <img alt="Status" src="https://img.shields.io/badge/status-portfolio--ready-blueviolet">
</p>

---

## Overview

**AI Security Log Analyzer** is a self-contained SOC triage tool built to demonstrate practical, end-to-end security engineering: log parsing, detection logic, threat classification, MITRE ATT&CK mapping, AI-assisted analyst narration, and automated incident reporting — wrapped in a dashboard a real analyst could use on day one.

It was built as a portfolio project for Junior SOC Analyst / AI Security Engineer applications, and is designed to run entirely offline using a local [Ollama](https://ollama.com) model, with optional OpenAI API support.

## Features

- 📤 **Upload & parse** Linux `auth.log` files (or use the bundled 144-line sample)
- 🕵️ **Detection engine** for failed/accepted logins, invalid users, root logins, sudo privilege escalation, and SSH brute-force sequences
- 🗺️ **MITRE ATT&CK mapping** for every detected event
- 🚦 **Severity scoring** (Critical / High / Medium / Low / Info) with automatic escalation logic for repeated brute-force attempts
- 🤖 **AI-generated analyst narration** — incident explanations, risk assessment, and executive summaries via Ollama (local) or OpenAI (cloud)
- 📊 **Interactive dashboard** — metric cards, severity/attack-type charts, top attacking IPs, most targeted users, searchable & filterable event table
- 📄 **One-click SOC incident report** generation (`report.md`) with executive summary, MITRE table, risk ratings, and recommendations
- ⬇️ **CSV and Markdown export**
- 🧱 **Graceful degradation** — works fully offline with a deterministic rule-based summary if no AI provider is reachable

## Screenshots

> Screenshots are omitted from this repository since it was generated in a headless environment. Replace this section with real screenshots after running the app locally — recommended captures:

| View | Description |
|---|---|
| `screenshots/dashboard.png` | Main dashboard with metric cards and severity chart |
| `screenshots/events.png` | Searchable/filterable event table with expandable incident details |
| `screenshots/report.png` | Rendered SOC incident report preview tab |

## Architecture

```mermaid
flowchart LR
    A[Uploaded auth.log] --> B[analyzer.py<br/>Parse + Classify + MITRE Map]
    B --> C[report.py<br/>Build Markdown Report]
    B --> D[app.py<br/>Streamlit Dashboard]
    D -->|optional| E[ai.py<br/>Ollama / OpenAI]
    E --> C
    E --> D
    C --> F[(reports/report.md)]
    D --> G[CSV / Markdown Export]
```

**Design principles:**
- `analyzer.py` has zero UI or AI dependencies — it's pure, testable detection logic.
- `ai.py` is provider-agnostic and fails gracefully; the app never crashes if Ollama/OpenAI is unavailable.
- `report.py` consumes analyzer output + AI narration to produce a single Markdown artifact.

## Installation

```bash
git clone git clone https://github.com/tbtz-security/ai-security-log-analyzer.git
cd AI-Security-Log-Analyzer

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env            # then edit .env if using OpenAI
```

**Optional — local AI via Ollama:**

```bash
# Install Ollama: https://ollama.com/download
ollama pull llama3
ollama serve
```

## Usage

```bash
streamlit run app.py
```

Then in the sidebar:
1. Upload an `auth.log` file, or leave **"Use bundled sample log"** checked
2. Choose your AI provider (`ollama` or `openai`) and model
3. Click **Analyze Log**
4. Explore the **Overview**, **Events**, and **Report** tabs
5. Download `report.md` and/or `events.csv` from the sidebar

## Folder Structure

```
AI-Security-Log-Analyzer/
├── app.py                 # Streamlit dashboard
├── analyzer.py             # Log parsing, detection, MITRE mapping
├── ai.py                   # Ollama / OpenAI explanation layer
├── report.py                # Markdown SOC report generator
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
├── sample_logs/
│   └── auth.log             # 144-line realistic sample log
├── reports/
│   └── report.md             # Example generated report
├── screenshots/              # Add real screenshots here
└── assets/
    └── logo.png
```

## Example Output

A generated report includes:

```
# SOC Incident Report — sample_logs/auth.log

## 1. Executive Summary
## 2. Threat Overview
## 3. Detected Events
## 4. MITRE ATT&CK Mapping
## 5. Risk Ratings
## 6. Recommendations
## 7. SOC Analyst Notes
## 8. Conclusion
```

See [`reports/report.md`](reports/report.md) for a full example generated from the bundled sample log.

## MITRE ATT&CK Explanation

[MITRE ATT&CK](https://attack.mitre.org/) is a globally accessible knowledge base of adversary tactics and techniques based on real-world observations. This project maps each detected event to a relevant technique, for example:

| Detected Activity | MITRE Technique |
|---|---|
| Repeated SSH login failures from one IP | T1110.001 — Brute Force: Password Guessing |
| Login attempts against non-existent accounts | T1078 — Valid Accounts (Probing) |
| Direct root SSH login | T1078.003 — Valid Accounts: Local Accounts |
| sudo command execution | T1548.003 — Abuse Elevation Control Mechanism: Sudo |

Mapping detections to ATT&CK gives analysts a shared vocabulary for describing adversary behavior and prioritizing response.

## Future Improvements

- [ ] Support Windows Event Log (`.evtx`) and additional syslog formats
- [ ] Persistent storage (SQLite) for historical trend analysis across uploads
- [ ] Real-time log tailing / streaming ingestion
- [ ] GeoIP enrichment for attacker IP addresses
- [ ] Slack/email alerting for Critical severity events
- [ ] Unit test suite (`pytest`) for `analyzer.py` detection rules
- [ ] Dockerfile for one-command deployment

## Contributing

Contributions, issues, and feature requests are welcome.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes with clear messages
4. Open a pull request describing the change and motivation

## License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

<p align="center"><sub>Built as a cybersecurity/AI portfolio project — SOC analyst workflow, automated end-to-end.</sub></p>
