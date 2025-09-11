import os
import json
import logging

class SettingsManager:
    """
    مدير الإعدادات العامة للتطبيق.
    يسمح بحفظ واسترجاع الإعدادات مثل مستوى الـLogging، تفعيل/تعطيل بعض الخصائص، إلخ.
    """
    DEFAULTS = {
        "log_level": "INFO",
        "enable_voice": True,
        "enable_ai_summarizer": True,
        "enable_ai_classifier": True,
        "max_concurrent_tasks": 20,  # زيادة عدد المهام المتزامنة
        "cache_ttl": 3600,
        "dark_mode": False,
        "search_engines": True,     # تفعيل البحث في محركات البحث
        "social_media": True,       # تفعيل البحث في الشبكات الاجتماعية
        "data_sources": True,       # تفعيل البحث في مصادر البيانات
        "osint_sites": True         # تفعيل البحث في مواقع OSINT المدرجة
    }

    def __init__(self, config_file="settings.json"):
        self.config_file = config_file
        self.settings = self.DEFAULTS.copy()
        self.load_settings()

    def load_settings(self):
        if os.path.isfile(self.config_file):
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                self.settings.update(loaded)
            except Exception as e:
                logging.warning(f"Failed to load settings from {self.config_file}: {e}")

    def save_settings(self):
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logging.error(f"Failed to save settings to {self.config_file}: {e}")

    def get(self, key):
        return self.settings.get(key, self.DEFAULTS.get(key))

    def set(self, key, value):
        self.settings[key] = value
        self.save_settings()
