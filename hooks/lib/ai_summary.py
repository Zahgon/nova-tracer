"""
AI Summary Module for Nova-tracer.
Agent Monitoring and Visibility

Generates intelligent session summaries using Claude Haiku API.
Falls back to stats-only summaries when API is unavailable.

Story 3.3: AI Summary Module
- Generate 2-3 sentence summaries via Claude Haiku
- Stats-only fallback when API key missing or call fails
- Fail-open error handling (never block report generation)
"""

import logging
import os
import sys
from typing import Any, Dict, Optional

# Configure logging
logging.basicConfig(
    level=logging.WARNING,
    format="[NOVA %(levelname)s] %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger("nova-tracer.ai-summary")

# Claude Haiku model for summaries
HAIKU_MODEL = "claude-3-5-haiku-20241022"
MAX_SUMMARY_TOKENS = 256


def generate_stats_summary(session_data: Dict[str, Any]) -> str:
    """
    Generate a stats-only fallback summary.

    This is used when the API is unavailable or fails.

    Args:
        session_data: Complete session object with events and summary

    Returns:
        A stats-based summary string
    """
    pass


def _build_summary_prompt(session_data: Dict[str, Any]) -> str:
    """
    Build a prompt for the Claude API to generate a session summary.

    Args:
        session_data: Complete session object with events and summary

    Returns:
        The prompt string
    """
    pass


def generate_ai_summary(
    session_data: Dict[str, Any],
    ai_enabled: bool = True,
) -> str:
    """
    Generate an AI summary of the session using Claude Haiku.
    Falls back to stats-only summary if API unavailable or disabled.

    Args:
        session_data: Complete session object with events and summary
        ai_enabled: Whether AI summaries are enabled (from config).
                   If False, uses stats-only summary without API call.

    Returns:
        A 2-3 sentence summary string
    """
    pass
