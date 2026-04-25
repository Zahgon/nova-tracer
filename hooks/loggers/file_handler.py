"""
Nova-tracer - File Handler Plugin.
Agent Monitoring and Visibility

Writes JSON-formatted log entries to a file named after the session ID.
Files are placed in .nova-tracer/logs/ by default.

Configuration in nova-config.yaml:
    logging:
      handlers:
        - file
      file:
        output_dir: ""  # Empty = default .nova-tracer/logs/
"""

import logging
import os
from pathlib import Path
from typing import Any, Dict

# =============================================================================
# PLUGIN EXPORTS
# =============================================================================

HANDLER_NAME = "file"


def create_handler(config: Dict[str, Any], session_id: str) -> logging.Handler:
    """
    Create a file handler for the given session.
    
    Args:
        config: Logging configuration dictionary
        session_id: Current session ID (used for filename)
        
    Returns:
        Configured logging.FileHandler instance
    """
    pass


