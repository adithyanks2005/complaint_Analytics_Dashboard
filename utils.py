"""
Utility functions for Complaint Analytics Dashboard
"""
from __future__ import annotations

import re
import os
from pathlib import Path
from typing import Optional, Callable, Any, TypeVar

import streamlit as st
import pandas as pd

from logger_util import log_error, log_warning

T = TypeVar('T')


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def safe_execute(func: Callable[..., T], *args, **kwargs) -> T | None:
    """Safely execute a function with error handling."""
    try:
        return func(*args, **kwargs)
    except Exception as e:
        log_error(e, f"Error executing {func.__name__}")
        st.error(f"An error occurred: {str(e)}")
        return None


def is_valid_email(email: str) -> bool:
    """Validate email address."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email.strip()))


def is_valid_phone(phone: str) -> bool:
    """Validate phone number (Indian format and international)."""
    # Remove spaces, hyphens, and plus signs
    cleaned = re.sub(r'[\s\-+]', '', phone)
    # Must be 7-15 digits
    return bool(re.match(r'^[0-9]{7,15}$', cleaned))


def is_valid_contact(value: str) -> bool:
    """Validate contact (email or phone)."""
    value = value.strip()
    return is_valid_email(value) or is_valid_phone(value)


def is_valid_pincode(pincode: str) -> bool:
    """Validate Indian pincode (6 digits, first digit not 0)."""
    return bool(re.match(r'^[1-9][0-9]{5}$', pincode.strip()))


def is_valid_text(text: str, min_length: int = 1, max_length: Optional[int] = None) -> bool:
    """Validate text length."""
    stripped = text.strip()
    if len(stripped) < min_length:
        return False
    if max_length and len(stripped) > max_length:
        return False
    return True


def sanitize_input(text: str) -> str:
    """Sanitize user input to prevent injection attacks."""
    if not isinstance(text, str):
        return ""
    # Remove leading/trailing whitespace
    text = text.strip()
    # Remove control characters
    text = ''.join(char for char in text if ord(char) >= 32 or char in '\n\t\r')
    return text


def format_date(date_obj, format_str: str = "%Y-%m-%d") -> str:
    """Safely format date object."""
    try:
        if pd.isna(date_obj):
            return "N/A"
        return date_obj.strftime(format_str) if hasattr(date_obj, 'strftime') else str(date_obj)
    except Exception as e:
        log_warning(f"Error formatting date: {e}")
        return "Invalid date"


def format_number(value: Any, decimal_places: int = 0) -> str:
    """Format number with thousands separator."""
    try:
        if pd.isna(value) or value is None:
            return "0"
        num = float(value)
        if decimal_places == 0:
            return f"{int(num):,}"
        return f"{num:,.{decimal_places}f}"
    except (ValueError, TypeError):
        return "0"


def truncate_text(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """Truncate text to a maximum length."""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def safe_get_dict_value(d: dict, key: str, default: Any = None) -> Any:
    """Safely get a value from a dictionary."""
    if not isinstance(d, dict):
        return default
    return d.get(key, default)


def validate_file_upload(uploaded_file, allowed_extensions: list[str], max_size_mb: float) -> tuple[bool, str]:
    """
    Validate uploaded file.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if uploaded_file is None:
        return False, "No file uploaded"
    
    # Check file extension
    file_ext = Path(uploaded_file.name).suffix.lower().lstrip('.')
    if file_ext not in allowed_extensions:
        return False, f"File type .{file_ext} not allowed. Allowed: {', '.join(allowed_extensions)}"
    
    # Check file size
    file_size_mb = uploaded_file.size / (1024 * 1024)
    if file_size_mb > max_size_mb:
        return False, f"File size {file_size_mb:.2f}MB exceeds limit of {max_size_mb}MB"
    
    return True, ""


def get_file_size_display(size_bytes: int) -> str:
    """Convert bytes to human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f}{unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f}TB"


def ensure_directory_exists(path: Path) -> Path:
    """Ensure a directory exists, create if needed."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_env_var(key: str, default: str = "", required: bool = False) -> str:
    """Get environment variable with optional requirement check."""
    value = os.getenv(key, default)
    if required and not value:
        log_warning(f"Required environment variable missing: {key}")
    return value


import html

def create_badge(label: str, color: str = "blue", icon: str = "✓") -> str:
    """Create an HTML badge safely escaped."""
    color_map = {
        "blue": "#3b82f6",
        "green": "#10b981",
        "red": "#ef4444",
        "yellow": "#f59e0b",
        "purple": "#8b5cf6",
        "gray": "#6b7280",
    }
    bg_color = color_map.get(color, color_map["blue"])
    escaped_label = html.escape(str(label))
    escaped_icon = html.escape(str(icon))
    return f'<span style="background-color: {bg_color}; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px;"><strong>{escaped_icon} {escaped_label}</strong></span>'
