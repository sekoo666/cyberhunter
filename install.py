#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
install.py - أداة تثبيت متطلبات CyberHunter OSINT Pro
Installation tool for CyberHunter OSINT Pro requirements
"""

import subprocess
import sys
import os
import platform

def run_command(command, description):
    """تشغيل أمر مع رسالة وصفية - Run command with descriptive message"""
    print(f"\n{'='*50}")
    print(f"🔄 {description}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ نجح: {description}")
        if result.stdout:
            print(f"📤 الإخراج: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ فشل: {description}")
        print(f"📤 الخطأ: {e.stderr}")
        return False

def check_python_version():
    """التحقق من إصدار Python - Check Python version"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ يتطلب Python 3.8 أو أحدث")
        print(f"📋 الإصدار الحالي: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ إصدار Python مناسب: {version.major}.{version.minor}.{version.micro}")
    return True

def install_system_dependencies():
    """تثبيت التبعيات على مستوى النظام - Install system-level dependencies"""
    system = platform.system().lower()
    
    if system == "linux":
        commands = [
            ("sudo apt update", "تحديث قائمة الحزم"),
            ("sudo apt install -y python3-pip python3-venv python3-dev", "تثبيت Python و pip"),
            ("sudo apt install -y tesseract-ocr tesseract-ocr-ara", "تثبيت Tesseract OCR"),
            ("sudo apt install -y tor", "تثبيت Tor"),
            ("sudo apt install -y chromium-browser", "تثبيت Chromium")
        ]
    elif system == "darwin":  # macOS
        commands = [
            ("brew install python3", "تثبيت Python"),
            ("brew install tesseract", "تثبيت Tesseract OCR"),
            ("brew install tor", "تثبيت Tor"),
            ("brew install chromium", "تثبيت Chromium")
        ]
    elif system == "windows":
        print("🪟 Windows: يرجى تثبيت المتطلبات يدوياً")
        print("📋 المتطلبات:")
        print("   - Python 3.8+")
        print("   - Tesseract OCR")
        print("   - Tor Browser")
        print("   - Chrome/Chromium")
        return True
    else:
        print(f"❓ نظام غير مدعوم: {system}")
        return False
    
    success = True
    for command, description in commands:
        if not run_command(command, description):
            success = False
    
    return success

def install_python_packages():
    """تثبيت حزم Python - Install Python packages"""
    packages = [
        "PyQt5>=5.15.0",
        "qasync>=0.28.0",
        "aiohttp>=3.8.0",
        "aiohttp-socks>=0.10.0",
        "requests>=2.28.0",
        "selenium>=4.0.0",
        "webdriver-manager>=3.8.0",
        "fake-useragent>=1.2.0",
        "beautifulsoup4>=4.11.0",
        "openai>=1.0.0",
        "Pillow>=9.0.0",
        "piexif>=1.1.0",
        "pytesseract>=0.3.10",
        "facebook-scraper>=0.2.50",
        "instaloader>=4.10.0",
        "pyqtgraph>=0.13.0",
        "networkx>=3.0",
        "matplotlib>=3.6.0",
        "fpdf2>=2.7.0",
        "python-dotenv>=1.0.0"
    ]
    
    print(f"\n{'='*50}")
    print("🐍 تثبيت حزم Python")
    print(f"{'='*50}")
    
    # محاولة تثبيت مع --break-system-packages
    install_command = f"{sys.executable} -m pip install --break-system-packages {' '.join(packages)}"
    
    if not run_command(install_command, "تثبيت حزم Python"):
        # محاولة تثبيت للمستخدم فقط
        install_command = f"{sys.executable} -m pip install --user {' '.join(packages)}"
        return run_command(install_command, "تثبيت حزم Python للمستخدم")

def setup_playwright():
    """إعداد Playwright - Setup Playwright"""
    commands = [
        (f"{sys.executable} -m pip install playwright", "تثبيت Playwright"),
        (f"{sys.executable} -m playwright install chromium", "تثبيت متصفح Chromium لـ Playwright"),
        (f"{sys.executable} -m playwright install-deps", "تثبيت تبعيات Playwright")
    ]
    
    success = True
    for command, description in commands:
        if not run_command(command, description):
            success = False
    
    return success

def create_directories():
    """إنشاء المجلدات المطلوبة - Create required directories"""
    directories = [
        "data",
        "exports",
        "logs",
        "graphs",
        "temp",
        "plugins"
    ]
    
    print(f"\n{'='*50}")
    print("📁 إنشاء المجلدات المطلوبة")
    print(f"{'='*50}")
    
    for directory in directories:
        try:
            os.makedirs(directory, exist_ok=True)
            print(f"✅ تم إنشاء مجلد: {directory}")
        except Exception as e:
            print(f"❌ فشل إنشاء مجلد {directory}: {e}")
            return False
    
    return True

def main():
    """الدالة الرئيسية - Main function"""
    print("🚀 CyberHunter OSINT Pro - أداة التثبيت")
    print("=" * 50)
    
    # التحقق من إصدار Python
    if not check_python_version():
        sys.exit(1)
    
    # تثبيت التبعيات على مستوى النظام
    print("\n🔧 تثبيت التبعيات على مستوى النظام...")
    install_system_dependencies()
    
    # تثبيت حزم Python
    print("\n🐍 تثبيت حزم Python...")
    if not install_python_packages():
        print("❌ فشل تثبيت بعض حزم Python")
        sys.exit(1)
    
    # إعداد Playwright
    print("\n🎭 إعداد Playwright...")
    setup_playwright()
    
    # إنشاء المجلدات
    print("\n📁 إنشاء المجلدات...")
    if not create_directories():
        print("❌ فشل إنشاء بعض المجلدات")
        sys.exit(1)
    
    print(f"\n{'='*50}")
    print("🎉 تم التثبيت بنجاح!")
    print("=" * 50)
    print("📋 الخطوات التالية:")
    print("1. قم بتشغيل: python main.py")
    print("2. تأكد من تثبيت Tor")
    print("3. قم بتكوين مفاتيح API في ملف .env")
    print("4. استمتع بالاستخدام! 🎯")

if __name__ == "__main__":
    main()
