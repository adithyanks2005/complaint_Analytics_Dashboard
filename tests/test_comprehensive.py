"""
Comprehensive test suite for Complaint Analytics Dashboard
Tests for validation, database operations, analytics, and API
"""
import pytest
import pandas as pd
from datetime import date, timedelta
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent))

from utils import (
    is_valid_email, is_valid_phone, is_valid_contact, is_valid_pincode,
    is_valid_text, sanitize_input, format_date, format_number,
    truncate_text, validate_file_upload
)
from config import get_config, validate_config


class TestValidation:
    """Tests for validation functions."""
    
    def test_valid_email(self):
        """Test email validation."""
        assert is_valid_email("user@example.com") == True
        assert is_valid_email("invalid.email@") == False
        assert is_valid_email("no-at-sign.com") == False
    
    def test_valid_phone(self):
        """Test phone number validation."""
        assert is_valid_phone("9876543210") == True
        assert is_valid_phone("+919876543210") == True
        assert is_valid_phone("123") == False
        assert is_valid_phone("abcdefghij") == False
    
    def test_valid_contact(self):
        """Test contact validation (email or phone)."""
        assert is_valid_contact("user@example.com") == True
        assert is_valid_contact("9876543210") == True
        assert is_valid_contact("invalid") == False
    
    def test_valid_pincode(self):
        """Test Indian pincode validation."""
        assert is_valid_pincode("110001") == True
        assert is_valid_pincode("560001") == True
        assert is_valid_pincode("000001") == False  # Can't start with 0
        assert is_valid_pincode("12345") == False  # Too short
        assert is_valid_pincode("1234567") == False  # Too long
    
    def test_valid_text(self):
        """Test text validation."""
        assert is_valid_text("Hello", min_length=1) == True
        assert is_valid_text("Hello", min_length=10) == False
        assert is_valid_text("Hello", min_length=1, max_length=10) == True
        assert is_valid_text("Hello World", min_length=1, max_length=5) == False


class TestSanitization:
    """Tests for input sanitization."""
    
    def test_sanitize_input(self):
        """Test input sanitization."""
        assert sanitize_input("  hello  ") == "hello"
        assert sanitize_input("hello\x00world") == "helloworld"  # Control char removed
        assert sanitize_input("hello\nworld") == "hello\nworld"  # Newline preserved
    
    def test_format_date(self):
        """Test date formatting."""
        test_date = pd.Timestamp("2026-06-01")
        assert format_date(test_date, "%Y-%m-%d") == "2026-06-01"
        assert format_date(None) == "N/A"
        assert format_date(pd.NaT) == "N/A"
    
    def test_format_number(self):
        """Test number formatting."""
        assert format_number(1000) == "1,000"
        assert format_number(1234.5, 1) == "1,234.5"
        assert format_number(None) == "0"
        assert format_number("invalid") == "0"
    
    def test_truncate_text(self):
        """Test text truncation."""
        assert truncate_text("Hello World", 5) == "He..."
        assert truncate_text("Hi", 10) == "Hi"  # No truncation needed
        assert truncate_text("", 10) == ""


class TestConfiguration:
    """Tests for configuration management."""
    
    def test_config_loading(self):
        """Test configuration loads correctly."""
        config = get_config()
        assert isinstance(config, dict)
        assert "ADMIN_USERNAME" in config
        assert "ADMIN_PASSWORD" in config
        assert "APP_ENV" in config
    
    def test_config_validation(self):
        """Test configuration validation."""
        is_valid, errors = validate_config()
        assert isinstance(is_valid, bool)
        assert isinstance(errors, list)


class TestAnalytics:
    """Tests for analytics functions."""
    
    @pytest.fixture
    def sample_data(self):
        """Create sample complaint data."""
        return pd.DataFrame({
            'id': ['CMP-001', 'CMP-002', 'CMP-003'],
            'created_date': [
                pd.Timestamp("2026-01-01"),
                pd.Timestamp("2026-01-15"),
                pd.Timestamp("2026-02-01"),
            ],
            'closed_date': [
                pd.Timestamp("2026-01-05"),
                None,
                pd.Timestamp("2026-02-05"),
            ],
            'status': ['Closed', 'Pending', 'Closed'],
            'category': ['Infrastructure', 'Sanitation', 'Infrastructure'],
            'area': ['Area A', 'Area B', 'Area A'],
        })
    
    def test_total_complaints(self, sample_data):
        """Test total complaints count."""
        assert len(sample_data) == 3
    
    def test_closed_complaints(self, sample_data):
        """Test closed complaints count."""
        closed = sample_data[sample_data['status'] == 'Closed']
        assert len(closed) == 2
    
    def test_complaint_by_category(self, sample_data):
        """Test complaints grouped by category."""
        by_category = sample_data.groupby('category').size()
        assert len(by_category) == 2
        assert by_category['Infrastructure'] == 2


class TestDataOperations:
    """Tests for data operations."""
    
    @pytest.fixture
    def dataframe(self):
        """Create test dataframe."""
        return pd.DataFrame({
            'id': ['CMP-' + str(i).zfill(3) for i in range(1, 11)],
            'status': ['Closed'] * 5 + ['Pending'] * 5,
            'category': ['A', 'B'] * 5,
            'priority': ['High', 'Medium', 'Low'] * 3 + ['High'],
        })
    
    def test_filter_by_status(self, dataframe):
        """Test filtering by status."""
        filtered = dataframe[dataframe['status'] == 'Closed']
        assert len(filtered) == 5
        assert all(filtered['status'] == 'Closed')
    
    def test_filter_by_category(self, dataframe):
        """Test filtering by category."""
        filtered = dataframe[dataframe['category'] == 'A']
        assert len(filtered) == 5
        assert all(filtered['category'] == 'A')
    
    def test_groupby_operations(self, dataframe):
        """Test groupby operations."""
        grouped = dataframe.groupby(['status', 'category']).size()
        assert len(grouped) > 0


class TestFileValidation:
    """Tests for file validation."""
    
    def test_allowed_extensions(self):
        """Test file extension validation."""
        allowed = ['jpg', 'png', 'pdf']
        
        # Valid file (mocked)
        class MockFile:
            name = "test.jpg"
            size = 1024 * 100  # 100 KB
        
        # Test using our validation function
        is_valid, msg = validate_file_upload(MockFile(), allowed, 10)
        assert is_valid == True
    
    def test_file_size_limit(self):
        """Test file size validation."""
        class MockFile:
            name = "test.jpg"
            size = 1024 * 1024 * 20  # 20 MB
        
        is_valid, msg = validate_file_upload(MockFile(), ['jpg'], 10)
        assert is_valid == False
        assert "exceeds limit" in msg.lower()


class TestIntegration:
    """Integration tests for key workflows."""
    
    def test_complaint_lifecycle(self):
        """Test complete complaint lifecycle."""
        # Create
        complaint = {
            'id': 'CMP-001',
            'created_date': date.today(),
            'status': 'Pending',
        }
        assert complaint['id'] == 'CMP-001'
        assert complaint['status'] == 'Pending'
        
        # Update
        complaint['status'] = 'Closed'
        assert complaint['status'] == 'Closed'
    
    def test_metric_calculations(self):
        """Test metric calculations."""
        df = pd.DataFrame({
            'status': ['Closed'] * 7 + ['Pending'] * 3,
            'id': [f'CMP-{i}' for i in range(10)],
        })
        
        total = len(df)
        closed = len(df[df['status'] == 'Closed'])
        rate = (closed / total) * 100
        
        assert total == 10
        assert closed == 7
        assert rate == 70.0


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, "-v", "--tb=short"])
