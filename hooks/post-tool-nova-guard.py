# /// script
# requires-python = ">=3.9"
# dependencies = ["nova-hunting", "pyyaml"]
# ///
"""
Nova-tracer - PostToolUse Hook
Agent Monitoring and Visibility
==============================================================

Scans tool outputs using NOVA Framework's three-tier detection:
1. Keywords (regex patterns) - Fast, deterministic
2. Semantics (ML-based similarity) - Catches paraphrased attacks
3. LLM (AI-powered evaluation) - Sophisticated attack detection

This hook also captures every tool call to the session log for audit trails.

This hook runs AFTER tool execution and provides warnings to Claude about
suspicious content in tool outputs (files, web pages, command results).

Exit codes:
  0 = Allow with optional warning (JSON output with decision/reason)

JSON output for warnings:
  {"decision": "block", "reason": "Warning message for Claude"}

Note: In PostToolUse, "block" doesn't prevent execution (tool already ran),
but sends the reason message to Claude as a warning.
"""

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

# Add hooks/lib to path for session_manager imports
sys.path.insert(0, str(Path(__file__).parent / "lib"))

# Session capture imports (fail-open if not available)
try:
    from session_manager import (
        append_event,
        extract_files_accessed,
        get_active_session,
        get_next_event_id,
        truncate_output,
    )
    SESSION_CAPTURE_AVAILABLE = True
except ImportError:
    SESSION_CAPTURE_AVAILABLE = False

try:
    import yaml
except ImportError:
    yaml = None

# NOVA Framework imports
try:
    from nova.core.parser import NovaRuleFileParser
    from nova.core.scanner import NovaScanner
    NOVA_AVAILABLE = True
except ImportError:
    NOVA_AVAILABLE = False


def load_config() -> Dict[str, Any]:
    """Load NOVA configuration from config file.

    Checks multiple locations in order:
    1. Script's own directory (installed location)
    2. Parent config directory (development location)
    3. Project hooks directory (custom installation)
    """
    script_dir = Path(__file__).parent

    config_paths = [
        script_dir / "config" / "nova-config.yaml",
        script_dir.parent / "config" / "nova-config.yaml",
    ]

    # Check project directory
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR")
    if project_dir:
        config_paths.append(
            Path(project_dir) / ".claude" / "hooks" / "nova-guard" / "config" / "nova-config.yaml"
        )

    for path in config_paths:
        if path.exists():
            return _load_yaml(path)

    # Default configuration
    return {
        "llm_provider": "anthropic",
        "model": "claude-3-5-haiku-20241022",
        "enable_keywords": True,
        "enable_semantics": True,
        "enable_llm": True,
        "semantic_threshold": 0.7,
        "llm_threshold": 0.7,
        "min_severity": "low",
        "debug": False,
    }


def _load_yaml(path: Path) -> Dict[str, Any]:
    """Load YAML file safely."""
    if yaml is None:
        return {}

    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except Exception:
        return {}


def get_rules_directory() -> Optional[Path]:
    """Find the rules directory.

    Checks multiple locations in order:
    1. Script's sibling rules directory (installed location)
    2. Parent rules directory (development location)
    3. Project hooks directory
    """
    pass


def extract_text_content(tool_name: str, tool_result: Any) -> str:
    """Extract text content from tool result based on tool type.

    Different tools return results in different formats. This function
    normalizes them into a single string for scanning.
    """
    pass


def scan_with_nova(text: str, config: Dict[str, Any], rules_dir: Path) -> List[Dict]:
    """Scan text using NOVA Framework rules.

    Args:
        text: The text content to scan
        config: Configuration dict with NOVA settings
        rules_dir: Path to directory containing .nov rule files

    Returns:
        List of detection dicts with rule_name, severity, description, etc.
    """
    pass


def format_warning(detections: List[Dict], tool_name: str, source_info: str) -> str:
    """Format NOVA detections into a warning message for Claude.

    Groups detections by severity and provides actionable guidance.
    """
    pass


def extract_input_text(tool_input: Dict[str, Any]) -> str:
    """Extract scannable text from tool input.

    Focuses on fields that could contain prompt injection payloads:
    - command: Bash commands that might echo malicious content
    - content: Write tool content
    - prompt: Task/agent prompts
    - query: Search queries
    - file_path: Could contain encoded payloads in path
    - url: Could contain injection in URL params
    """
    pass


def get_source_info(tool_name: str, tool_input: Dict[str, Any]) -> str:
    """Extract source information from tool input for the warning message."""
    pass


def filter_by_severity(detections: List[Dict], min_severity: str) -> List[Dict]:
    """Filter detections by minimum severity level."""
    pass


def parse_mcp_tool_name(tool_name: str) -> Dict[str, Any]:
    """
    Parse MCP tool name to extract server and function.

    MCP tools follow the naming convention: mcp__<server>__<function>
    Examples:
    - mcp__github__list_prs -> server="github", function="list_prs"
    - mcp__brave-search__brave_web_search -> server="brave-search", function="brave_web_search"
    - mcp_ide_getDiagnostics -> server="ide", function="getDiagnostics"

    Args:
        tool_name: Full tool name (e.g., "mcp__github__list_prs")

    Returns:
        Dict with:
        - is_mcp: bool
        - mcp_server: str or None
        - mcp_function: str or None
    """
    pass


def parse_skill_tool(tool_name: str, tool_input: Dict[str, Any]) -> Dict[str, Any]:
    """
    Parse Skill tool invocation to extract skill name.

    Skills are invoked via the "Skill" tool with a "skill" parameter.
    Examples:
    - tool_name="Skill", tool_input={"skill": "commit"} -> skill_name="commit"
    - tool_name="Skill", tool_input={"skill": "review-pr", "args": "123"} -> skill_name="review-pr"
    - tool_name="Skill", tool_input={"skill": "bmad:bmm:workflows:dev-story"} -> skill_name="bmad:bmm:workflows:dev-story"

    Args:
        tool_name: Tool name (should be "Skill" for skill invocations)
        tool_input: Tool input containing the skill name

    Returns:
        Dict with:
        - is_skill: bool
        - skill_name: str or None (the skill being invoked)
        - skill_args: str or None (optional arguments passed to the skill)
    """
    pass


def capture_event(
    tool_name: str,
    tool_input: Dict[str, Any],
    tool_output_text: str,
    timestamp_start: datetime,
    timestamp_end: datetime,
    nova_verdict: str = "allowed",
    nova_severity: Optional[str] = None,
    nova_rules_matched: Optional[List[str]] = None,
    nova_scan_time_ms: int = 0,
    is_error: bool = False,
) -> Dict[str, Any]:
    """
    Capture a tool event to the session log.

    Fail-open: Never raises, logs errors and continues.
    """
    pass

def main() -> None:
    """Main entry point for the PostToolUse hook."""
    pass


if __name__ == "__main__":
    main()
