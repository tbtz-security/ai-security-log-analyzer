"""
analyzer.py
===========

Core parsing and detection engine for the AI Security Log Analyzer.

This module is responsible for:
    * Parsing Linux ``auth.log`` style entries
    * Extracting timestamps, usernames, and IP addresses
    * Classifying events into attack/activity categories
    * Scoring severity for each event
    * Mapping each event to a MITRE ATT&CK technique
    * Aggregating brute-force sequences from repeated failures
    * Producing summary statistics used by the dashboard and report

The module has zero dependency on Streamlit or any AI provider so it can be
unit-tested and reused independently (e.g. from a CLI or a CI pipeline).
"""

from __future__ import annotations

import logging
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Optional

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger("analyzer")

# --------------------------------------------------------------------------- #
# Constants
# --------------------------------------------------------------------------- #

# Standard syslog timestamp, e.g. "Jan 15 03:12:44"
_TIMESTAMP_RE = re.compile(r"^(?P<ts>[A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})")
_IP_RE = re.compile(r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})")
_USER_RE = re.compile(r"(?:user|User)\s+(?P<user>[A-Za-z0-9_\-\.]+)")
_INVALID_USER_RE = re.compile(r"Invalid user (?P<user>\S+)")
_PORT_RE = re.compile(r"port\s+(?P<port>\d+)")

# Number of failures from the same IP within the sliding window required to
# escalate an event chain into a "SSH Brute Force" classification.
BRUTE_FORCE_THRESHOLD = 4

# Severity ranking used for sorting / display
SEVERITY_ORDER = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1, "Info": 0}


# --------------------------------------------------------------------------- #
# Data model
# --------------------------------------------------------------------------- #

@dataclass
class SecurityEvent:
    """A single normalized security-relevant log event."""

    timestamp: str
    raw_line: str
    ip_address: Optional[str]
    username: Optional[str]
    attack_type: str
    severity: str
    mitre_technique: str
    mitre_id: str
    recommendation: str

    def to_dict(self) -> dict:
        return {
            "Timestamp": self.timestamp,
            "IP Address": self.ip_address or "N/A",
            "Username": self.username or "N/A",
            "Attack Type": self.attack_type,
            "Severity": self.severity,
            "MITRE Technique": f"{self.mitre_id} - {self.mitre_technique}",
            "Recommendation": self.recommendation,
        }


@dataclass
class AnalysisResult:
    """Aggregated output of a full log analysis run."""

    events: list[SecurityEvent] = field(default_factory=list)
    total_lines: int = 0
    parsed_lines: int = 0

    # -- derived helpers ---------------------------------------------------
    @property
    def counts_by_severity(self) -> dict[str, int]:
        c = Counter(e.severity for e in self.events)
        return {level: c.get(level, 0) for level in SEVERITY_ORDER}

    def top_attacking_ips(self, n: int = 5) -> list[tuple[str, int]]:
        """Return the top `n` most frequent source IPs, most common first."""
        ips = [e.ip_address for e in self.events if e.ip_address]
        return Counter(ips).most_common(n)

    def most_targeted_users(self, n: int = 5) -> list[tuple[str, int]]:
        """Return the top `n` most frequently targeted usernames."""
        users = [e.username for e in self.events if e.username]
        return Counter(users).most_common(n)

    @property
    def attack_type_breakdown(self) -> dict[str, int]:
        return dict(Counter(e.attack_type for e in self.events))


# --------------------------------------------------------------------------- #
# MITRE ATT&CK mapping table
# --------------------------------------------------------------------------- #

MITRE_MAP: dict[str, tuple[str, str]] = {
    "SSH Brute Force":            ("T1110.001", "Brute Force: Password Guessing"),
    "Failed Login":                ("T1110",     "Brute Force"),
    "Invalid User Attempt":        ("T1078",     "Valid Accounts (Probing)"),
    "Successful Login":            ("T1078",     "Valid Accounts"),
    "Root Login":                  ("T1078.003", "Valid Accounts: Local Accounts"),
    "Privilege Escalation (sudo)": ("T1548.003", "Abuse Elevation Control Mechanism: Sudo"),
    "Unknown / Unclassified":      ("T1078",     "Valid Accounts"),
}

# Recommendation text per attack type
RECOMMENDATIONS: dict[str, str] = {
    "SSH Brute Force": (
        "Block or rate-limit the source IP at the firewall, enforce key-based "
        "SSH authentication, and enable fail2ban or an equivalent IPS."
    ),
    "Failed Login": (
        "Monitor for repeated attempts from this source; consider account "
        "lockout policies and MFA."
    ),
    "Invalid User Attempt": (
        "Disable password authentication for non-existent/legacy accounts and "
        "review username enumeration exposure."
    ),
    "Successful Login": (
        "Verify the login aligns with expected user behavior (time, source "
        "IP, geolocation). No action needed if expected."
    ),
    "Root Login": (
        "Disable direct root SSH login (PermitRootLogin no) and require sudo "
        "from a named account instead."
    ),
    "Privilege Escalation (sudo)": (
        "Review sudoers policy, confirm the command executed was authorized, "
        "and audit for scope creep in sudo privileges."
    ),
    "Unknown / Unclassified": (
        "Manually review this log entry; it did not match a known signature."
    ),
}

# Severity per attack type baseline (may be escalated by heuristics below)
BASE_SEVERITY: dict[str, str] = {
    "SSH Brute Force": "Critical",
    "Failed Login": "Medium",
    "Invalid User Attempt": "Medium",
    "Successful Login": "Info",
    "Root Login": "High",
    "Privilege Escalation (sudo)": "High",
    "Unknown / Unclassified": "Low",
}


# --------------------------------------------------------------------------- #
# Parsing helpers
# --------------------------------------------------------------------------- #

def _extract_timestamp(line: str) -> str:
    match = _TIMESTAMP_RE.match(line)
    return match.group("ts") if match else "Unknown"


def _extract_ip(line: str) -> Optional[str]:
    match = _IP_RE.search(line)
    return match.group("ip") if match else None


def _extract_username(line: str) -> Optional[str]:
    invalid = _INVALID_USER_RE.search(line)
    if invalid:
        return invalid.group("user")
    user = _USER_RE.search(line)
    if user:
        return user.group("user")
    # sshd "Accepted password for X from" pattern without the word "user"
    accepted = re.search(r"for\s+(?:invalid user\s+)?(?P<user>[A-Za-z0-9_\-\.]+)\s+from", line)
    if accepted:
        return accepted.group("user")
    return None


def _classify_line(line: str) -> str:
    """Return the raw attack_type classification for a single log line."""
    lower = line.lower()

    if "invalid user" in lower:
        return "Invalid User Attempt"
    if "failed password" in lower and "root" in lower:
        return "Failed Login"  # root failures are still counted as failed logins
    if "failed password" in lower:
        return "Failed Login"
    if "accepted password" in lower and "root" in lower:
        return "Root Login"
    if "accepted password" in lower:
        return "Successful Login"
    if re.search(r"\bsudo\b", lower) and ("command" in lower or "session opened" in lower):
        return "Privilege Escalation (sudo)"
    if "session opened for user root" in lower:
        return "Root Login"
    return "Unknown / Unclassified"


# --------------------------------------------------------------------------- #
# Core analysis
# --------------------------------------------------------------------------- #

def analyze_log(content: str) -> AnalysisResult:
    """
    Parse raw auth.log text and return a populated :class:`AnalysisResult`.

    Brute-force detection works as a second pass: any IP with 4 or more
    "Failed Login" / "Invalid User Attempt" events is retro-actively
    upgraded to "SSH Brute Force" with Critical severity.
    """
    lines = [ln.strip() for ln in content.splitlines() if ln.strip()]
    result = AnalysisResult(total_lines=len(lines))

    ip_failure_tracker: dict[str, int] = defaultdict(int)
    raw_events: list[SecurityEvent] = []

    for line in lines:
        try:
            attack_type = _classify_line(line)
            timestamp = _extract_timestamp(line)
            ip_address = _extract_ip(line)
            username = _extract_username(line)
            severity = BASE_SEVERITY.get(attack_type, "Low")
            mitre_id, mitre_name = MITRE_MAP.get(
                attack_type, MITRE_MAP["Unknown / Unclassified"]
            )
            recommendation = RECOMMENDATIONS.get(
                attack_type, RECOMMENDATIONS["Unknown / Unclassified"]
            )

            event = SecurityEvent(
                timestamp=timestamp,
                raw_line=line,
                ip_address=ip_address,
                username=username,
                attack_type=attack_type,
                severity=severity,
                mitre_technique=mitre_name,
                mitre_id=mitre_id,
                recommendation=recommendation,
            )
            raw_events.append(event)
            result.parsed_lines += 1

            if attack_type in ("Failed Login", "Invalid User Attempt") and ip_address:
                ip_failure_tracker[ip_address] += 1

        except Exception as exc:  # defensive: never let one bad line kill the run
            logger.warning("Failed to parse line: %s | error=%s", line[:80], exc)
            continue

    # Second pass: escalate brute-force IPs
    brute_force_ips = {
        ip for ip, count in ip_failure_tracker.items() if count >= BRUTE_FORCE_THRESHOLD
    }

    for event in raw_events:
        if event.ip_address in brute_force_ips and event.attack_type in (
            "Failed Login",
            "Invalid User Attempt",
        ):
            event.attack_type = "SSH Brute Force"
            event.severity = "Critical"
            mitre_id, mitre_name = MITRE_MAP["SSH Brute Force"]
            event.mitre_id = mitre_id
            event.mitre_technique = mitre_name
            event.recommendation = RECOMMENDATIONS["SSH Brute Force"]

    result.events = raw_events
    logger.info(
        "Analysis complete: %d/%d lines parsed, %d brute-force IPs detected",
        result.parsed_lines,
        result.total_lines,
        len(brute_force_ips),
    )
    return result


def analyze_log_file(path: str | Path) -> AnalysisResult:
    """Convenience wrapper to analyze a log file directly from disk."""
    path = Path(path)
    content = path.read_text(encoding="utf-8", errors="ignore")
    return analyze_log(content)


def parsed_timestamp(ts: str, reference_year: int | None = None) -> Optional[datetime]:
    """
    Convert a syslog-style timestamp ("Jan 15 03:12:44") into a real
    ``datetime`` object. Syslog timestamps have no year, so the current
    year (or a supplied reference year) is assumed.
    """
    if ts == "Unknown":
        return None
    year = reference_year or datetime.now().year
    try:
        return datetime.strptime(f"{year} {ts}", "%Y %b %d %H:%M:%S")
    except ValueError:
        return None
