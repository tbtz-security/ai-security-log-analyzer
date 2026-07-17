# Changelog

All notable changes to this project are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] — 2026-07-17

### Added
- Log parsing and detection engine (`analyzer.py`) covering failed/accepted logins, invalid-user probing, root logins, sudo privilege escalation, and SSH brute-force sequences
- Automatic brute-force escalation: any source IP with 4+ failed/invalid-user events is upgraded to Critical severity
- MITRE ATT&CK technique mapping for every detected event
- AI narration layer (`ai.py`) with Ollama (local) and OpenAI (cloud) backends, selectable at runtime
- Streamlit dashboard (`app.py`): metric cards, severity/attack-type charts, top attacking IPs, most targeted users, searchable/filterable event table, expandable incident detail cards
- Automated Markdown SOC incident report generation (`report.py`)
- CSV and Markdown export from the dashboard
- Bundled 144-line realistic sample `auth.log`
- MIT License, `.env.example`, and full documentation set

### Improved
- Replaced two `@property` methods with regular methods to fix a parameter bug (see Fixed)

### Fixed
- `AnalysisResult.top_attacking_ips` and `AnalysisResult.most_targeted_users` were declared as `@property` while also accepting an `n` parameter — since properties can't take arguments, `n` was dead code and the result count could never be customized from the default of 5. Converted both to regular methods (`top_attacking_ips(n=5)`, `most_targeted_users(n=5)`) and updated all call sites in `app.py` and `report.py`.

### Known Issues
- Timestamp parsing assumes the current year, since standard syslog format omits it
- Detection is signature/heuristic-based rather than ML-based (by design, for explainability)
- No persistent storage — each analysis run is stateless within the session
