"""
Unit tests for utils.py and notifier.py
"""
import pytest
from utils import is_valid_email, is_valid_phone, is_valid_contact, is_valid_pincode, sanitize_input, create_badge
from notifier import notify


def test_validation_utilities():
    assert is_valid_email("test@example.com") is True
    assert is_valid_email("invalid-email") is False
    
    assert is_valid_phone("9876543210") is True
    assert is_valid_phone("+91 98765 43210") is True
    assert is_valid_phone("123") is False

    assert is_valid_contact("test@example.com") is True
    assert is_valid_contact("9876543210") is True
    assert is_valid_contact("invalid") is False

    assert is_valid_pincode("110001") is True
    assert is_valid_pincode("010001") is False  # Cannot start with 0
    assert is_valid_pincode("11000") is False   # Must be 6 digits


def test_sanitize_input():
    assert sanitize_input("  hello world  ") == "hello world"
    assert sanitize_input(123) == ""


def test_create_badge_escapes():
    badge = create_badge("<script>alert(1)</script>", color="green")
    assert "<script>" not in badge
    assert "&lt;script&gt;" in badge


def test_notify_empty_contact():
    assert notify("", "Subject", "Message") is False
    assert notify("invalid-contact", "Subject", "Message") is False
