#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
test_basic.py - اختبارات أساسية لبرنامج CyberHunter OSINT Pro
Basic tests for CyberHunter OSINT Pro
"""

import unittest
import sys
import os

# إضافة مسار المشروع إلى Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class TestBasicFunctionality(unittest.TestCase):
    """اختبارات الوظائف الأساسية - Basic functionality tests"""
    
    def test_imports(self):
        """اختبار استيراد الوحدات الأساسية - Test basic module imports"""
        try:
            from cyberhunter.config import Config
            from cyberhunter.settings_manager import SettingsManager
            from cyberhunter.database_manager import DatabaseManager
            self.assertTrue(True, "تم استيراد الوحدات بنجاح")
        except ImportError as e:
            self.fail(f"فشل استيراد الوحدات: {e}")
    
    def test_config_loading(self):
        """اختبار تحميل التكوين - Test configuration loading"""
        try:
            from cyberhunter.config import Config
            config = Config()
            self.assertIsNotNone(config.APP_NAME)
            self.assertIsNotNone(config.APP_VERSION)
            self.assertTrue(len(config.SEARCH_ENGINES) > 0)
        except Exception as e:
            self.fail(f"فشل تحميل التكوين: {e}")
    
    def test_settings_manager(self):
        """اختبار مدير الإعدادات - Test settings manager"""
        try:
            from cyberhunter.settings_manager import SettingsManager
            settings = SettingsManager()
            self.assertIsNotNone(settings)
            # اختبار الحصول على إعداد افتراضي
            theme = settings.get("theme", "light")
            self.assertIn(theme, ["light", "dark"])
        except Exception as e:
            self.fail(f"فشل اختبار مدير الإعدادات: {e}")
    
    def test_database_manager(self):
        """اختبار مدير قاعدة البيانات - Test database manager"""
        try:
            from cyberhunter.database_manager import DatabaseManager
            db = DatabaseManager()
            self.assertIsNotNone(db)
            # اختبار إنشاء الجداول
            db.create_tables()
            self.assertTrue(True, "تم إنشاء الجداول بنجاح")
        except Exception as e:
            self.fail(f"فشل اختبار مدير قاعدة البيانات: {e}")

class TestSearchEngines(unittest.TestCase):
    """اختبارات محركات البحث - Search engines tests"""
    
    def test_search_engines_config(self):
        """اختبار تكوين محركات البحث - Test search engines configuration"""
        try:
            from cyberhunter.config import Config
            config = Config()
            
            # التحقق من وجود محركات البحث الأساسية
            required_engines = ["google", "bing", "duckduckgo"]
            for engine in required_engines:
                self.assertIn(engine, config.SEARCH_ENGINES)
                self.assertTrue(config.SEARCH_ENGINES[engine]["enabled"])
        except Exception as e:
            self.fail(f"فشل اختبار تكوين محركات البحث: {e}")

class TestSocialMedia(unittest.TestCase):
    """اختبارات الشبكات الاجتماعية - Social media tests"""
    
    def test_social_media_config(self):
        """اختبار تكوين الشبكات الاجتماعية - Test social media configuration"""
        try:
            from cyberhunter.config import Config
            config = Config()
            
            # التحقق من وجود الشبكات الاجتماعية الأساسية
            required_platforms = ["twitter", "facebook", "instagram"]
            for platform in required_platforms:
                self.assertIn(platform, config.SOCIAL_MEDIA)
        except Exception as e:
            self.fail(f"فشل اختبار تكوين الشبكات الاجتماعية: {e}")

class TestDataSources(unittest.TestCase):
    """اختبارات مصادر البيانات - Data sources tests"""
    
    def test_data_sources_config(self):
        """اختبار تكوين مصادر البيانات - Test data sources configuration"""
        try:
            from cyberhunter.config import Config
            config = Config()
            
            # التحقق من وجود مصادر البيانات الأساسية
            required_sources = ["haveibeenpwned", "dehashed"]
            for source in required_sources:
                self.assertIn(source, config.DATA_SOURCES)
        except Exception as e:
            self.fail(f"فشل اختبار تكوين مصادر البيانات: {e}")

if __name__ == '__main__':
    # تشغيل الاختبارات
    unittest.main(verbosity=2)
