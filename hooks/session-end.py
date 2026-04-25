#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["anthropic", "pyyaml"]
# ///
"""
Nova-tracer - Session End Hook
Agent Monitoring and Visibility

This hook fires when a Claude Code session ends.
It finalizes the session JSONL, generates an HTML report, and cleans up.

Exit codes:
  0 = Success (always - fail-open design)
"""

import json
import logging
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

# Add lib directory to path for imports
lib_dir = Path(__file__).parent / "lib"
sys.path.insert(0, str(lib_dir))

from ai_summary import generate_ai_summary
from nova_logging import log_event
from report_generator import generate_html_report, save_report
from session_manager import (
    build_session_object,
    estimate_activity_metrics,
    finalize_session,
    get_active_session,
    get_session_paths,
)

from config import get_config

# Configure logging - only warnings and errors to stderr
logging.basicConfig(
    level=logging.WARNING,
    format="[NOVA %(levelname)s] %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger("nova-tracer.session-end")


def main() -> None:
    """
    Main entry point for the SessionEnd hook.

    Reads session info from stdin, generates HTML report, finalizes session.
    Always exits 0 (fail-open design).
    """
    pass


if __name__ == "__main__":
    main()
