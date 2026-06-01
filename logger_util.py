"""
Logging and monitoring utilities for Complaint Analytics Dashboard
"""
from __future__ import annotations

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Any

# Create logs directory
LOGS_DIR = Path(__file__).resolve().parent / "logs"
LOGS_DIR.mkdir(exist_ok=True)

# Configure logging
LOG_FILE = LOGS_DIR / f"dashboard_{datetime.now().strftime('%Y%m%d')}.log"


class ColoredFormatter(logging.Formatter):
    """Custom formatter with colors for console output."""
    
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
        'RESET': '\033[0m'        # Reset
    }
    
    def format(self, record: logging.LogRecord) -> str:
        log_color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
        record.levelname = f"{log_color}{record.levelname}{self.COLORS['RESET']}"
        return super().format(record)


def setup_logger(name: str, level: str = 'INFO') -> logging.Logger:
    """Set up a logger with both console and file handlers."""
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    
    # Remove existing handlers
    logger.handlers.clear()
    
    # Console handler with colors
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, level.upper(), logging.INFO))
    console_formatter = ColoredFormatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(console_formatter)
    
    # File handler
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(getattr(logging, level.upper(), logging.INFO))
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger


# Global logger instance
logger = setup_logger('dashboard', level='INFO')


def log_action(action: str, details: dict[str, Any] | None = None, level: str = 'INFO') -> None:
    """Log an action with details."""
    message = f"[ACTION] {action}"
    if details:
        message += f" | {details}"
    getattr(logger, level.lower())(message)


def log_error(error: Exception, context: str = "", details: dict[str, Any] | None = None) -> None:
    """Log an error with context."""
    message = f"[ERROR] {context}: {str(error)}"
    if details:
        message += f" | {details}"
    logger.error(message, exc_info=True)


def log_warning(message: str, details: dict[str, Any] | None = None) -> None:
    """Log a warning."""
    if details:
        message += f" | {details}"
    logger.warning(f"[WARNING] {message}")


def log_user_action(user: str, action: str, status: str = "success", details: dict[str, Any] | None = None) -> None:
    """Log user actions for audit trail."""
    audit_message = f"USER_ACTION | User: {user} | Action: {action} | Status: {status}"
    if details:
        audit_message += f" | {details}"
    logger.info(audit_message)
