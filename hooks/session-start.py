#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""
Nova-tracer - Session Start Hook
Agent Monitoring and Visibility

Initializes session capture when Claude Code session starts.
Creates .jsonl file for event logging with an init record.

Hook Event: SessionStart
Fires: When Claude Code session starts or resumes

This hook implements:
- AC1: New session initialization (generate ID, create .jsonl)
- AC2: Session resume detection (detect existing active session)
- AC3: Fail-open error handling (always exit 0)
"""

import json
import logging
import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional

# Add hooks/lib to path for imports
sys.path.insert(0, str(Path(__file__).parent / "lib"))

from nova_logging import log_event
from session_manager import generate_session_id, get_active_session, init_session_file

# Configure logging to stderr (never stdout - reserved for Claude feedback)
logging.basicConfig(
    level=logging.WARNING,
    format="[NOVA %(levelname)s] %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger("nova-tracer.session-start")


def parse_hook_input() -> Optional[Dict[str, Any]]:
    """
    Parse JSON input from stdin.

    Returns:
        Parsed JSON dict or None if parsing fails
    """
    pass


def get_project_dir(hook_input: Optional[Dict[str, Any]]) -> str:
    """
    Determine the project directory.

    Uses CLAUDE_PROJECT_DIR environment variable if set by Claude Code,
    otherwise falls back to current working directory.

    Args:
        hook_input: Parsed hook input (may contain hints)

    Returns:
        Absolute path to project directory
    """
    pass


def handle_session_start(project_dir: str) -> bool:
    """
    Handle session start event.

    Implements:
    - AC1: New session initialization
    - AC2: Session resume detection

    Args:
        project_dir: Path to the project directory

    Returns:
        True on success, False on failure (but never raises)
    """
    pass


def print_banner() -> None:
    """Print Nova-tracer protection active banner to stderr."""
    pass


def main() -> None:
    """
    Main entry point for the session-start hook.

    Implements AC3: Fail-open error handling.
    Always exits with code 0 to never block Claude Code.
    """
    pass


if __name__ == "__main__":
    main()
