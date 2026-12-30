"""
utils/logger.py

Logging utility for the framework.

Purpose:
- Provide a configured logger instance for any module that needs
  to emit informational or diagnostic messages.

Reason:
- Centralised logging configuration ensures consistent log format
  across the framework.
- Prevents duplicate handler registration when get_logger is called
  multiple times for the same logger name.

Execution:
- Import get_logger and create a module-level logger:
  from utils.logger import get_logger
  logger = get_logger(__name__)
- Call logger.info(), logger.error(), etc. during test execution.

Integration:
- Used by page objects, API clients, utilities, and agents to
  record execution flow and errors.
"""

import logging
import sys


def get_logger(name):
    """
    Create or retrieve a configured logger.

    Args:
        name: Logger name, typically __name__ of the calling module.

    Returns:
        logging.Logger: A logger configured with a StreamHandler
        writing to stdout.

    Execution:
        - If the logger already has handlers, it is returned as-is
          to avoid duplicate log output.
        - Otherwise, a new StreamHandler is attached with a format
          that includes timestamp, logger name, level, and message.

    Integration:
        - Called once per module at import time.
    """
    # Retrieve an existing logger or create a new one by name.
    logger = logging.getLogger(name)

    # Only configure handlers the first time this logger is requested.
    # This prevents duplicate log lines if get_logger is called repeatedly.
    if not logger.handlers:
        logger.setLevel(logging.INFO)

        # Output logs to standard output so pytest can capture them.
        handler = logging.StreamHandler(sys.stdout)

        # Define a readable log format with timestamps.
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)

        # Attach the handler to the logger.
        logger.addHandler(handler)

    # Return the configured logger.
    return logger
