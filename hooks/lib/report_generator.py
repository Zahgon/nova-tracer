"""
Report Generator Module for Nova-tracer.
Agent Monitoring and Visibility

Converts session JSON data to self-contained HTML reports.

Story 3.2: Report Generator Module
- Generates complete, self-contained HTML reports
- All CSS embedded in <style> tags
- All JavaScript embedded in <script> tags
- Session data embedded as const SESSION_DATA = {...}
- Includes aggregate statistics and metadata
"""

import html
import json
import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional

# Configure logging
logging.basicConfig(
    level=logging.WARNING,
    format="[NOVA %(levelname)s] %(message)s",
    stream=sys.stderr,
)
logger = logging.getLogger("nova-tracer.report")

# Nova-tracer version
NOVA_VERSION = "0.1.0"

# Tool icons (SVG) - Simple, recognizable icons for each tool type
TOOL_ICONS = {
    "Read": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
        <polyline points="14 2 14 8 20 8"></polyline>
        <line x1="16" y1="13" x2="8" y2="13"></line>
        <line x1="16" y1="17" x2="8" y2="17"></line>
        <polyline points="10 9 9 9 8 9"></polyline>
    </svg>''',
    "Edit": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
        <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
    </svg>''',
    "Write": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
        <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
    </svg>''',
    "Bash": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polyline points="4 17 10 11 4 5"></polyline>
        <line x1="12" y1="19" x2="20" y2="19"></line>
    </svg>''',
    "Glob": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <circle cx="11" cy="11" r="8"></circle>
        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
    </svg>''',
    "Grep": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <circle cx="11" cy="11" r="8"></circle>
        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
    </svg>''',
    "WebFetch": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <circle cx="12" cy="12" r="10"></circle>
        <line x1="2" y1="12" x2="22" y2="12"></line>
        <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
    </svg>''',
    "WebSearch": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <circle cx="12" cy="12" r="10"></circle>
        <line x1="2" y1="12" x2="22" y2="12"></line>
        <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
    </svg>''',
    "Task": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
        <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
        <circle cx="12" cy="16" r="1"></circle>
    </svg>''',
    "_default": '''<svg class="tool-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <circle cx="12" cy="12" r="3"></circle>
        <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
    </svg>''',
    # MCP (Model Context Protocol) server icon - network/connection symbol
    "MCP": '''<svg class="tool-icon mcp-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <circle cx="12" cy="12" r="3"></circle>
        <path d="M12 2v4m0 12v4M2 12h4m12 0h4"></path>
        <path d="M4.93 4.93l2.83 2.83m8.48 8.48l2.83 2.83M4.93 19.07l2.83-2.83m8.48-8.48l2.83-2.83"></path>
    </svg>''',
    # Skill icon - lightning bolt / slash command symbol
    "Skill": '''<svg class="tool-icon skill-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
    </svg>''',
}


def get_tool_icon(tool_name: str) -> str:
    """Get the SVG icon for a tool type."""
    pass


def _format_timestamp(timestamp: str) -> str:
    """Format an ISO timestamp for display."""
    pass


def _json_for_html(data: Any) -> str:
    """
    Convert data to JSON and escape for safe embedding in HTML script tags.

    Prevents XSS by escaping characters that could break out of script context.
    """
    pass


def generate_html_report(session_data: Dict[str, Any]) -> str:
    """
    Generate a self-contained HTML report from session data.

    Args:
        session_data: Complete session object with events and summary

    Returns:
        Complete HTML string
    """
    pass


def _generate_mcp_section_html(summary: Dict[str, Any]) -> str:
    """
    Generate HTML for the MCP Server Activity section.

    Shows MCP-specific statistics including server breakdown.

    Args:
        summary: Session summary containing MCP stats

    Returns:
        HTML string for the MCP section, or empty string if no MCP calls
    """
    pass


def _generate_skill_section_html(summary: Dict[str, Any]) -> str:
    """
    Generate HTML for the Agent Skills Activity section.

    Shows Skill-specific statistics including skill breakdown.

    Args:
        summary: Session summary containing Skill stats

    Returns:
        HTML string for the Skill section, or empty string if no Skill calls
    """
    pass


def _generate_activity_metrics_html(activity_metrics: Optional[Dict[str, Any]]) -> str:
    """
    Generate HTML for the Session Activity section.

    Shows estimated token usage based on tool input/output character counts.
    Uses heuristic: ~4 characters per token.

    Args:
        activity_metrics: Dictionary with estimated metrics from session_manager

    Returns:
        HTML string for the activity section, or empty string if no metrics
    """
    pass


def _generate_conversation_trace_html(events: list, summary: dict) -> str:
    """
    Generate HTML for the Conversation Trace section.

    Shows user prompts interleaved with tool calls chronologically.
    This provides a complete debugging trace of the session.

    Args:
        events: List of events (includes both user_prompt and event types)
        summary: Session summary with prompt stats

    Returns:
        HTML string for the conversation trace section
    """
    pass


def _generate_timeline_html(events: list) -> str:
    """Generate HTML for the visual timeline with clickable nodes."""
    pass


def _format_content_for_display(content: Any, max_size: int = 10000) -> tuple[str, bool]:
    """
    Format content for display with truncation if needed.

    Args:
        content: The content to format (can be string, dict, list, etc.)
        max_size: Maximum size in characters before truncation

    Returns:
        Tuple of (formatted_string, was_truncated)
    """
    pass


def _generate_events_html(events: list) -> str:
    """Generate HTML for expandable event cards."""
    pass


def _generate_error_report(error: str) -> str:
    """Generate a minimal error report when generation fails."""
    pass


def save_report(html_content: str, report_path: Path) -> bool:
    """
    Save HTML report to file.

    Args:
        html_content: The HTML string to save
        report_path: Path where to save the report

    Returns:
        True on success, False on failure
    """
    pass
