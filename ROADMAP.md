# Roadmap

## v1.1 — Enrichment & Export
- [ ] GeoIP lookup for attacking IPs (country, ASN)
- [ ] PDF export of the incident report (in addition to Markdown)
- [ ] Dark/light theme toggle in the dashboard
- [ ] Unit test suite (`pytest`) for `analyzer.py` detection rules
- [ ] Dockerfile + `docker-compose.yml` for one-command local deployment

## v1.2 — Detection Depth
- [ ] Sigma rule import for community-defined detection logic
- [ ] YARA-style pattern support for custom signatures
- [ ] VirusTotal IP/domain reputation lookups for attacking IPs
- [ ] Windows Event Log (`.evtx`) parser alongside Linux `auth.log`
- [ ] SQLite persistence for historical trend analysis across multiple uploads

## v2.0 — Platform
- [ ] REST API (FastAPI) exposing detection/report generation independent of the Streamlit UI
- [ ] Real-time log tailing / streaming ingestion (not just static file upload)
- [ ] Slack/email alerting for Critical severity events
- [ ] Multi-log-source correlation (e.g. auth.log + nginx access log)
- [ ] Role-based multi-user support for shared SOC dashboards

Have a feature request that isn't listed? Open an issue — see [CONTRIBUTING.md](CONTRIBUTING.md).
