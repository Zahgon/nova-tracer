#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""
Nova-tracer - User Prompt Capture Hook
Agent Monitoring and Visibility

This hook fires on UserPromptSubmit to capture user prompts for debugging and tracing.
Prompts are saved to the session JSONL alongside tool events for a complete conversation trace.

Exit codes:
  0 = Success (always - fail-open design)
"""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

# Add lib directory to path for imports
lib_dir = Path(__file__).parent / "lib"
sys.path.insert(0, str(lib_dir))

from session_manager import append_event, get_active_session, get_next_event_id


def main() -> None:
    """
    Main entry point for the UserPromptSubmit hook.

    Reads prompt from stdin, saves to session JSONL.
    Always exits 0 (fail-open design).
    """
    pass


if __name__ == "__main__":
    main()
