"""
Configuration and security module for Complaint Analytics Dashboard
Manages environment variables, validates config, and provides secure defaults
"""
from __future__ import annotations

import os
from typing import Optional
from pathlib import Path
from functools import lru_cache

import streamlit as st
from dotenv import load_dotenv

# Load environment variables
_env_path = Path(__file__).resolve().parent.parent / ".env"
if _env_path.exists():
    load_dotenv(_env_path)


@lru_cache(maxsize=1)
def get_config() -> dict[str, str | bool | int]:
    """Get application configuration from environment variables with defaults."""
    return {
        # Admin credentials - SHOULD BE CHANGED IN PRODUCTION
        "ADMIN_USERNAME": os.getenv("ADMIN_USERNAME", "admin"),
        "ADMIN_PASSWORD": os.getenv("ADMIN_PASSWORD", "admin123"),
        "ADMIN_SECRET_KEY": os.getenv("ADMIN_SECRET_KEY", "change-this-in-production"),
        
        # Database
        "DATABASE_URL": os.getenv("DATABASE_URL", "sqlite:///data/complaints.db"),
        "SUPABASE_URL": os.getenv("SUPABASE_URL", ""),
        "SUPABASE_KEY": os.getenv("SUPABASE_KEY", ""),
        
        # Email
        "GMAIL_SENDER_EMAIL": os.getenv("GMAIL_SENDER_EMAIL", ""),
        "GMAIL_APP_PASSWORD": os.getenv("GMAIL_APP_PASSWORD", ""),
        "GMAIL_SMTP_SERVER": os.getenv("GMAIL_SMTP_SERVER", "smtp.gmail.com"),
        "GMAIL_SMTP_PORT": int(os.getenv("GMAIL_SMTP_PORT", "587")),
        
        # SMS
        "TWILIO_ACCOUNT_SID": os.getenv("TWILIO_ACCOUNT_SID", ""),
        "TWILIO_AUTH_TOKEN": os.getenv("TWILIO_AUTH_TOKEN", ""),
        "TWILIO_PHONE_NUMBER": os.getenv("TWILIO_PHONE_NUMBER", ""),
        
        # App settings
        "APP_ENV": os.getenv("APP_ENV", "development"),
        "APP_NAME": os.getenv("APP_NAME", "Complaint Analytics Dashboard"),
        "APP_VERSION": os.getenv("APP_VERSION", "2.0.0"),
        "DEBUG_MODE": os.getenv("DEBUG_MODE", "false").lower() == "true",
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
        
        # Feature flags
        "ENABLE_NOTIFICATIONS": os.getenv("ENABLE_NOTIFICATIONS", "true").lower() == "true",
        "ENABLE_IMAGE_UPLOAD": os.getenv("ENABLE_IMAGE_UPLOAD", "true").lower() == "true",
        "ENABLE_EXPORT": os.getenv("ENABLE_EXPORT", "true").lower() == "true",
        "ENABLE_ANALYTICS": os.getenv("ENABLE_ANALYTICS", "true").lower() == "true",
        "ENABLE_API": os.getenv("ENABLE_API", "true").lower() == "true",
        
        # Security
        "MAX_UPLOAD_SIZE_MB": int(os.getenv("MAX_UPLOAD_SIZE_MB", "10")),
        "SESSION_TIMEOUT_MINUTES": int(os.getenv("SESSION_TIMEOUT_MINUTES", "30")),
        "ENABLE_RATE_LIMITING": os.getenv("ENABLE_RATE_LIMITING", "true").lower() == "true",
        "ENABLE_AUDIT_LOG": os.getenv("ENABLE_AUDIT_LOG", "true").lower() == "true",
    }


def validate_config() -> tuple[bool, list[str]]:
    """Validate that all required configurations are set correctly."""
    errors = []
    config = get_config()
    
    # Check production security
    if config["APP_ENV"] == "production":
        if config["ADMIN_PASSWORD"] == "admin123":
            errors.append("⚠️ WARNING: Default admin password in production! Change ADMIN_PASSWORD immediately.")
        if config["ADMIN_SECRET_KEY"] == "change-this-in-production":
            errors.append("⚠️ WARNING: Default secret key in production! Change ADMIN_SECRET_KEY immediately.")
    
    # Check Twilio if enabled
    if config["ENABLE_NOTIFICATIONS"] and not (config["TWILIO_ACCOUNT_SID"] and config["TWILIO_AUTH_TOKEN"]):
        errors.append("⚠️ Notifications enabled but Twilio credentials missing.")
    
    # Check Gmail if enabled
    if config["ENABLE_NOTIFICATIONS"] and not (config["GMAIL_SENDER_EMAIL"] and config["GMAIL_APP_PASSWORD"]):
        errors.append("⚠️ Notifications enabled but Gmail credentials missing.")
    
    return len(errors) == 0, errors


def get_safe_config() -> dict[str, str | bool | int]:
    """Get configuration and warn about security issues in development."""
    config = get_config()
    is_valid, errors = validate_config()
    
    if not is_valid:
        if config["DEBUG_MODE"]:
            for error in errors:
                if "production" in error.lower():
                    st.warning(error)
    
    return config


def is_secure_mode() -> bool:
    """Check if running in secure production mode."""
    config = get_config()
    return config["APP_ENV"] == "production" and config["ADMIN_PASSWORD"] != "admin123"


def get_credentials() -> tuple[str, str]:
    """Get admin credentials from config."""
    config = get_config()
    return config["ADMIN_USERNAME"], config["ADMIN_PASSWORD"]


def is_notification_enabled() -> bool:
    """Check if notifications are enabled."""
    config = get_config()
    return config["ENABLE_NOTIFICATIONS"]


def is_image_upload_enabled() -> bool:
    """Check if image upload is enabled."""
    config = get_config()
    return config["ENABLE_IMAGE_UPLOAD"]
