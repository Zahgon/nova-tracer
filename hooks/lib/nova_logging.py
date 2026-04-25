"""
Nova-tracer - Centralized Logging Module.
Agent Monitoring and Visibility

Provides a plugin-based logging system with handler discovery.
Handlers are loaded from hooks/loggers/ directory.

Usage:
    from nova_logging import get_logger

    logger = get_logger(session_id)
    logger.info("Event occurred", extra={"hook_input": input_data})
"""

import datetime
import importlib.util
import json
import logging
import os
import platform
import threading
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

# =============================================================================
# CONSTANTS
# =============================================================================

DEFAULT_LOG_LEVEL = "INFO"
LOGGERS_DIR_NAME = "loggers"


# =============================================================================
# JSON FORMATTER
# =============================================================================

class NovaJSONFormatter(logging.Formatter):
    """
    JSON formatter that includes extra fields in structured output.
    
    Produces JSON logs with:
    - timestamp: ISO 8601 format
    - level: Log level name
    - message: Human-readable log message
    - session_id: Session identifier (from logger name or extra)
    - All extra fields from the log record
    """

    def format(self, record: logging.LogRecord) -> str:
        """Format a log record as JSON."""
        pass


# =============================================================================
# HANDLER REGISTRY
# =============================================================================

class HandlerRegistry:
    """
    Registry that discovers and loads handler plugins from hooks/loggers/.
    
    Each plugin must export:
    - HANDLER_NAME: str - unique identifier for the handler
    - create_handler(config: dict, session_id: str) -> logging.Handler
    """

    _instance: Optional["HandlerRegistry"] = None
    _lock = threading.Lock()

    def __new__(cls) -> "HandlerRegistry":
        """Singleton pattern implementation."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._plugins: Dict[str, Any] = {}
                    cls._instance._discovered = False
        return cls._instance

    def _get_loggers_dir(self) -> Optional[Path]:
        """Get the path to the loggers directory."""
        pass

    def discover_plugins(self) -> None:
        """Discover and load all handler plugins from the loggers directory."""
        pass

    def get_handler(
        self,
        name: str,
        config: Dict[str, Any],
        session_id: str,
    ) -> Optional[logging.Handler]:
        """
        Get an instantiated handler by name.
        
        Args:
            name: Handler plugin name (e.g., "file")
            config: Logging configuration dictionary
            session_id: Current session ID
            
        Returns:
            Instantiated handler, or None if not found/failed
        """
        pass

    @property
    def available_handlers(self) -> List[str]:
        """Get list of available handler names."""
        pass


# =============================================================================
# CONFIGURATION
# =============================================================================

def _load_logging_config() -> Dict[str, Any]:
    """
    Load logging configuration from nova-config.yaml.
    
    Returns:
        Logging configuration dictionary
    """
    pass


# =============================================================================
# LOGGER FACTORY
# =============================================================================

# Cache for configured loggers (keyed by session_id)
_loggers: Dict[str, logging.Logger] = {}
_setup_lock = threading.Lock()


def get_logger(session_id: str) -> logging.Logger:
    """
    Get or create a logger for the specified session.
    
    The logger is configured with all enabled handlers from the plugin registry.
    The session_id is automatically included in all log records.
    
    Args:
        session_id: The session identifier (e.g., "f67dc0e8-efb4-4d6f-94f1-aefd81e5a8e2")
        
    Returns:
        Configured logging.Logger instance
    """
    pass


def reset_loggers() -> None:
    """
    Reset all cached loggers.
    
    Useful for testing or when configuration changes.
    """
    pass


def log_event(event_data: Dict[str, Any], message: Optional[str] = None) -> None:
    """
    Log an event to the session log.
    """
    pass
