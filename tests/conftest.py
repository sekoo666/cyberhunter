#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
conftest.py - إعدادات الاختبارات لبرنامج CyberHunter OSINT Pro
Test configuration for CyberHunter OSINT Pro
"""

import pytest
import tempfile
import os
import sys

# إضافة مسار المشروع إلى Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

@pytest.fixture
def temp_dir():
    """إنشاء مجلد مؤقت للاختبارات - Create temporary directory for tests"""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir

@pytest.fixture
def sample_config():
    """إعدادات عينة للاختبارات - Sample configuration for tests"""
    return {
        "search_engines": True,
        "social_media": True,
        "data_sources": True,
        "dark_mode": False,
        "log_level": "INFO",
        "language": "ar"
    }

@pytest.fixture
def sample_search_results():
    """نتائج بحث عينة للاختبارات - Sample search results for tests"""
    return {
        "search_engines": [
            {"title": "نتيجة 1", "url": "https://example.com/1", "snippet": "وصف النتيجة 1"},
            {"title": "نتيجة 2", "url": "https://example.com/2", "snippet": "وصف النتيجة 2"}
        ],
        "social_media": [
            {"platform": "twitter", "username": "test_user", "url": "https://twitter.com/test_user"},
            {"platform": "facebook", "username": "test_user", "url": "https://facebook.com/test_user"}
        ],
        "phones": ["+1234567890", "+0987654321"],
        "images": ["https://example.com/image1.jpg", "https://example.com/image2.jpg"]
    }
