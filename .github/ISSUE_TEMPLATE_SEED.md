# Seed Issues (paste into GitHub Issues when setting up the repo)

Delete this file once the issues are created, or keep it as a reference — it's not used by the app.

1. **Support Windows Event Logs (.evtx)** — `enhancement` `parser` — Add a parser for Windows Security event logs alongside Linux auth.log.
2. **GeoIP enrichment for attacking IPs** — `enhancement` — Resolve country/ASN for each detected IP and surface it in the dashboard and report.
3. **VirusTotal reputation lookup** — `enhancement` `integration` — Query VirusTotal for attacking IPs and flag known-malicious sources.
4. **YARA rule support** — `enhancement` `detection` — Allow custom YARA-style pattern matching against log content.
5. **Sigma rule import** — `enhancement` `detection` — Support importing community Sigma rules for detection logic.
6. **Dark mode polish** — `ui` `good first issue` — Audit contrast and chart colors specifically for Streamlit's dark theme.
7. **Docker support** — `enhancement` `devops` — Add a Dockerfile and docker-compose.yml for one-command local deployment.
8. **SQLite persistence** — `enhancement` — Store analysis runs so trends can be tracked across multiple uploads.
9. **Real-time log tailing** — `enhancement` `major` — Support streaming ingestion instead of static file upload only.
10. **REST API** — `enhancement` `major` — Expose detection/report generation via FastAPI, decoupled from the Streamlit UI.
11. **PDF report export** — `enhancement` — Add PDF export alongside the existing Markdown/CSV export.
12. **Unit test suite for analyzer.py** — `testing` `good first issue` — Add pytest coverage for each detection category and the brute-force escalation logic.
13. **Config-driven detection thresholds** — `enhancement` — Move `BRUTE_FORCE_THRESHOLD` and severity mappings into a YAML/JSON config file instead of hardcoded constants.
14. **Multi-file upload** — `enhancement` — Allow analyzing multiple log files in one session and merging results.
15. **Timezone-aware timestamp parsing** — `bug` `good first issue` — Syslog timestamps have no year or timezone; add configurable timezone handling in `parsed_timestamp()`.
16. **Export incident report as HTML** — `enhancement` — Render `report.md` to a styled standalone HTML file.
17. **Custom regex signature editor in-app** — `enhancement` `ui` — Let users add detection patterns from the sidebar without editing `analyzer.py`.
18. **Slack/email alerting for Critical events** — `enhancement` `integration` — Send a notification when a Critical severity event is detected.
19. **Nginx/Apache access log support** — `enhancement` `parser` — Extend beyond SSH auth logs to web server access logs for correlated detection.
20. **Improve MITRE mapping granularity** — `enhancement` `detection` — Some events currently map to a parent technique (e.g. T1078) where a more specific sub-technique would be more accurate; review mappings against the current MITRE ATT&CK matrix.

## Milestones

**v1.1 — Enrichment & Export**: Issues 2, 3, 6, 7, 11, 12
**v1.2 — Detection Depth**: Issues 1, 4, 5, 9 (partial), 13, 15, 20
**v2.0 — Platform**: Issues 8, 9, 10, 14, 16, 17, 18, 19
