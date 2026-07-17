# Release Notes

## v1.0.0 — Initial Release

**Suggested GitHub repository description:**
> AI-powered SOC dashboard that parses Linux auth.log files, detects SSH brute-force/privilege-escalation activity, maps events to MITRE ATT&CK, and auto-generates incident reports using a local or cloud LLM.

**Suggested GitHub topics/tags:**
`cybersecurity` `soc` `siem` `log-analysis` `mitre-attack` `python` `streamlit` `ai` `llm` `ollama` `openai` `blue-team` `infosec` `threat-detection` `security-automation`

### Highlights
- Rule-based detection engine for 7 event categories (failed/accepted login, invalid user, root login, sudo privilege escalation, SSH brute force, unclassified)
- Two-pass brute-force escalation: any source IP with ≥4 failed/invalid-user events is automatically upgraded to Critical severity
- Full MITRE ATT&CK technique mapping per event
- Ollama (local, offline) and OpenAI (cloud) AI backends, selectable at runtime, with graceful fallback if unreachable
- Interactive Streamlit dashboard: metric cards, severity/attack-type charts, top attacking IPs, most targeted users, searchable/filterable event table, expandable incident detail cards
- One-click Markdown SOC incident report generation with executive summary, threat overview, MITRE table, risk ratings, recommendations, and conclusion
- CSV and Markdown export
- Bundled 144-line realistic sample `auth.log` covering normal logins, sudo usage, invalid-user probing, three concurrent brute-force campaigns, and a simulated root compromise

### Known Limitations
- Timestamp parsing assumes the current year (standard syslog format has no year field)
- Detection is signature/heuristic based, not ML-based — intentional for transparency and explainability in a portfolio context
- Screenshots directory is empty; add real captures after running locally
