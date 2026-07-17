"""
report.py
=========

Generates the professional Markdown SOC Incident Report (``reports/report.md``)
from an :class:`analyzer.AnalysisResult`, optionally enriched with AI-generated
narrative sections from ``ai.py``.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from analyzer import AnalysisResult, SEVERITY_ORDER

REPORT_DIR = Path(__file__).parent / "reports"


def _severity_badge(sev: str) -> str:
    icons = {
        "Critical": "🔴 Critical",
        "High": "🟠 High",
        "Medium": "🟡 Medium",
        "Low": "🟢 Low",
        "Info": "⚪ Info",
    }
    return icons.get(sev, sev)


def build_stats(result: AnalysisResult) -> dict:
    counts = result.counts_by_severity
    return {
        "total_lines": result.total_lines,
        "total_events": len(result.events),
        "critical": counts.get("Critical", 0),
        "high": counts.get("High", 0),
        "medium": counts.get("Medium", 0),
        "low": counts.get("Low", 0),
        "top_ips": result.top_attacking_ips(),
        "top_users": result.most_targeted_users(),
    }


def generate_markdown_report(
    result: AnalysisResult,
    executive_summary: str,
    source_filename: str = "auth.log",
) -> str:
    """Compose the full Markdown incident report as a single string."""
    stats = build_stats(result)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    sorted_events = sorted(
        result.events,
        key=lambda e: SEVERITY_ORDER.get(e.severity, 0),
        reverse=True,
    )

    lines: list[str] = []
    lines.append(f"# SOC Incident Report — {source_filename}")
    lines.append(f"*Generated: {now}*")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 1. Executive Summary")
    lines.append("")
    lines.append(executive_summary.strip())
    lines.append("")
    lines.append("## 2. Threat Overview")
    lines.append("")
    lines.append(f"- **Total log lines analyzed:** {stats['total_lines']}")
    lines.append(f"- **Total security events detected:** {stats['total_events']}")
    lines.append(f"- **Critical severity events:** {stats['critical']}")
    lines.append(f"- **High severity events:** {stats['high']}")
    lines.append(f"- **Medium severity events:** {stats['medium']}")
    lines.append(f"- **Low severity events:** {stats['low']}")
    lines.append("")
    if stats["top_ips"]:
        lines.append("**Top Attacking IPs:**")
        lines.append("")
        lines.append("| IP Address | Event Count |")
        lines.append("|---|---|")
        for ip, count in stats["top_ips"]:
            lines.append(f"| {ip} | {count} |")
        lines.append("")
    if stats["top_users"]:
        lines.append("**Most Targeted Usernames:**")
        lines.append("")
        lines.append("| Username | Event Count |")
        lines.append("|---|---|")
        for user, count in stats["top_users"]:
            lines.append(f"| {user} | {count} |")
        lines.append("")

    lines.append("## 3. Detected Events")
    lines.append("")
    lines.append("| Timestamp | IP Address | Username | Attack Type | Severity | MITRE Technique |")
    lines.append("|---|---|---|---|---|---|")
    for e in sorted_events:
        d = e.to_dict()
        lines.append(
            f"| {d['Timestamp']} | {d['IP Address']} | {d['Username']} | "
            f"{d['Attack Type']} | {_severity_badge(d['Severity'])} | {d['MITRE Technique']} |"
        )
    lines.append("")

    lines.append("## 4. MITRE ATT&CK Mapping")
    lines.append("")
    lines.append("| Technique ID | Technique Name | Occurrences |")
    lines.append("|---|---|---|")
    mitre_counts: dict[str, int] = {}
    for e in result.events:
        key = f"{e.mitre_id} - {e.mitre_technique}"
        mitre_counts[key] = mitre_counts.get(key, 0) + 1
    for technique, count in sorted(mitre_counts.items(), key=lambda x: -x[1]):
        tid, tname = technique.split(" - ", 1)
        lines.append(f"| {tid} | {tname} | {count} |")
    lines.append("")

    lines.append("## 5. Risk Ratings")
    lines.append("")
    lines.append("| Severity | Count |")
    lines.append("|---|---|")
    for sev in SEVERITY_ORDER:
        lines.append(f"| {_severity_badge(sev)} | {stats.get(sev.lower(), result.counts_by_severity.get(sev, 0))} |")
    lines.append("")

    lines.append("## 6. Recommendations")
    lines.append("")
    seen_recs = set()
    for e in sorted_events:
        if e.recommendation not in seen_recs:
            lines.append(f"- **{e.attack_type}:** {e.recommendation}")
            seen_recs.add(e.recommendation)
    lines.append("")

    lines.append("## 7. SOC Analyst Notes")
    lines.append("")
    lines.append(
        "This report was generated automatically by AI-Security-Log-Analyzer. "
        "All Critical and High severity findings should be triaged first. "
        "Findings marked 'Unknown / Unclassified' should be manually reviewed, "
        "as they did not match an existing detection signature."
    )
    lines.append("")

    lines.append("## 8. Conclusion")
    lines.append("")
    total_critical_high = stats["critical"] + stats["high"]
    if total_critical_high > 0:
        lines.append(
            f"This analysis identified **{total_critical_high} Critical/High severity events** "
            "requiring immediate SOC attention. Prioritize source IP blocking and account "
            "hardening as outlined in the Recommendations section above."
        )
    else:
        lines.append(
            "No Critical or High severity events were identified in this log window. "
            "Continue routine monitoring."
        )
    lines.append("")
    lines.append("---")
    lines.append("*Report generated by [AI-Security-Log-Analyzer](https://github.com/) — for portfolio/demo purposes.*")

    return "\n".join(lines)


def save_report(content: str, filename: str = "report.md") -> Path:
    """Write the report to the reports/ directory and return its path."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = REPORT_DIR / filename
    out_path.write_text(content, encoding="utf-8")
    return out_path
