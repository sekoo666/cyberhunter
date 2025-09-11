#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
run.py - أداة تشغيل مبسطة لبرنامج CyberHunter OSINT Pro
Simplified launcher for CyberHunter OSINT Pro
"""

import os
import sys
import subprocess
import platform

def check_dependencies():
    """التحقق من التبعيات المطلوبة - Check required dependencies"""
    required_modules = [
        'PyQt5', 'qasync', 'aiohttp', 'requests', 
        'selenium', 'beautifulsoup4', 'openai'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        print("❌ المكتبات المفقودة:")
        for module in missing_modules:
            print(f"   - {module}")
        print("\n🔧 لتثبيت المكتبات المفقودة:")
        print("   python install.py")
        return False
    
    print("✅ جميع المكتبات المطلوبة متوفرة")
    return True

def check_tor():
    """التحقق من تثبيت Tor - Check Tor installation"""
    system = platform.system().lower()
    
    if system == "linux":
        try:
            result = subprocess.run(['which', 'tor'], capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Tor مثبت")
                return True
        except:
            pass
    elif system == "windows":
        tor_path = os.path.join("Tor", "tor", "tor.exe")
        if os.path.exists(tor_path):
            print("✅ Tor متوفر")
            return True
    
    print("⚠️  Tor غير مثبت أو غير متوفر")
    print("📋 لتثبيت Tor:")
    print("   Linux: sudo apt install tor")
    print("   Windows: تحميل Tor Browser")
    return False

def main():
    """الدالة الرئيسية - Main function"""
    print("🚀 CyberHunter OSINT Pro - أداة التشغيل")
    print("=" * 50)
    
    # التحقق من التبعيات
    if not check_dependencies():
        sys.exit(1)
    
    # التحقق من Tor
    check_tor()
    
    # تشغيل البرنامج الرئيسي
    print("\n🎯 تشغيل CyberHunter OSINT Pro...")
    print("=" * 50)
    
    try:
        # تشغيل main.py
        subprocess.run([sys.executable, 'main.py'], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ خطأ في تشغيل البرنامج: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n👋 تم إيقاف البرنامج بواسطة المستخدم")
        sys.exit(0)

if __name__ == "__main__":
    main()
