"""
ai.py
=====

AI explanation layer for the AI Security Log Analyzer.

Supports two interchangeable backends:
    * Ollama  (default, local, free — e.g. llama3, mistral)
    * OpenAI  (optional, cloud — requires OPENAI_API_KEY)

The backend is selected via the ``AI_PROVIDER`` environment variable
(``ollama`` or ``openai``), or overridden per-call. All network/parsing
errors are caught and surfaced as a graceful fallback string rather than
raising, so a missing local model or an expired API key never crashes the
Streamlit app.
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from typing import Optional

import requests
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger("ai")

DEFAULT_OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
DEFAULT_OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
DEFAULT_OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

FALLBACK_NOTICE = (
    "> ⚠️ AI explanation unavailable (provider unreachable or misconfigured). "
    "Showing rule-based summary only.\n"
)


@dataclass
class AIConfig:
    provider: str = AI_PROVIDER          # "ollama" | "openai"
    ollama_url: str = DEFAULT_OLLAMA_URL
    ollama_model: str = DEFAULT_OLLAMA_MODEL
    openai_model: str = DEFAULT_OPENAI_MODEL
    temperature: float = 0.3
    max_tokens: int = 700


# --------------------------------------------------------------------------- #
# Prompt construction
# --------------------------------------------------------------------------- #

def build_incident_prompt(event: dict) -> str:
    """Build the analyst-style prompt for a single detected event."""
    return f"""You are a Senior SOC Analyst writing a concise incident note.

Event details:
- Timestamp: {event.get('Timestamp')}
- Source IP: {event.get('IP Address')}
- Username: {event.get('Username')}
- Attack Type: {event.get('Attack Type')}
- Severity: {event.get('Severity')}
- MITRE Technique: {event.get('MITRE Technique')}

Respond in this exact structure, using short, direct sentences (no fluff):

**Incident Explanation:** (1-2 sentences on what happened)
**Why It Is Dangerous:** (1-2 sentences on the risk/impact)
**Recommended Mitigation:** (1-2 concrete, actionable steps)
**Risk Assessment:** (one word: Critical/High/Medium/Low, plus a 1-sentence justification)
"""


def build_executive_summary_prompt(stats: dict) -> str:
    """Build the prompt for the report's executive summary section."""
    return f"""You are a Senior SOC Analyst producing an executive summary for a
security incident report aimed at a non-technical stakeholder audience.

Statistics:
- Total log lines analyzed: {stats.get('total_lines')}
- Total security events detected: {stats.get('total_events')}
- Critical severity: {stats.get('critical', 0)}
- High severity: {stats.get('high', 0)}
- Medium severity: {stats.get('medium', 0)}
- Low severity: {stats.get('low', 0)}
- Top attacking IPs: {stats.get('top_ips')}
- Most targeted usernames: {stats.get('top_users')}

Write a concise executive summary (max 150 words) covering:
1. Overall security posture in one sentence
2. The most significant threat observed
3. Immediate priority action for the SOC team

Use plain business language, avoid jargon overload, and do not repeat the raw numbers verbatim — interpret them.
"""


# --------------------------------------------------------------------------- #
# Provider calls
# --------------------------------------------------------------------------- #

def _call_ollama(prompt: str, config: AIConfig) -> str:
    try:
        response = requests.post(
            f"{config.ollama_url}/api/generate",
            json={
                "model": config.ollama_model,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": config.temperature},
            },
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()
    except requests.exceptions.ConnectionError:
        logger.error("Ollama unreachable at %s", config.ollama_url)
        return FALLBACK_NOTICE + "Could not connect to local Ollama instance."
    except Exception as exc:
        logger.error("Ollama call failed: %s", exc)
        return FALLBACK_NOTICE + f"Error: {exc}"


def _call_openai(prompt: str, config: AIConfig) -> str:
    try:
        from openai import OpenAI

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return FALLBACK_NOTICE + "OPENAI_API_KEY is not set."

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=config.openai_model,
            messages=[
                {"role": "system", "content": "You are a precise, senior SOC analyst."},
                {"role": "user", "content": prompt},
            ],
            temperature=config.temperature,
            max_tokens=config.max_tokens,
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        logger.error("OpenAI call failed: %s", exc)
        return FALLBACK_NOTICE + f"Error: {exc}"


def generate_explanation(prompt: str, config: Optional[AIConfig] = None) -> str:
    """Route a prompt to the configured provider and return the raw text."""
    config = config or AIConfig()
    if config.provider == "openai":
        return _call_openai(prompt, config)
    return _call_ollama(prompt, config)


def explain_event(event: dict, config: Optional[AIConfig] = None) -> str:
    """Generate an AI explanation for a single security event dict."""
    prompt = build_incident_prompt(event)
    return generate_explanation(prompt, config)


def generate_executive_summary(stats: dict, config: Optional[AIConfig] = None) -> str:
    """Generate the executive summary section of the report."""
    prompt = build_executive_summary_prompt(stats)
    return generate_explanation(prompt, config)


def rule_based_fallback_summary(stats: dict) -> str:
    """
    A deterministic, non-AI summary used when no provider is configured or
    reachable — ensures the app is always usable offline.
    """
    return (
        f"This log analysis processed {stats.get('total_lines')} lines and identified "
        f"{stats.get('total_events')} security-relevant events. "
        f"{stats.get('critical', 0)} were rated Critical and {stats.get('high', 0)} were rated High. "
        f"The most active source IP was {stats.get('top_ips')[0][0] if stats.get('top_ips') else 'N/A'}. "
        "Immediate review of Critical and High severity events is recommended."
    )
