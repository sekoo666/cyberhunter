#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
main.py
------
نقطة الدخول الرئيسية لتطبيق CyberHunter OSINT Pro.
يقوم بتعيين مجلد العمل، تشغيل برنامج تور (Tor Expert Bundle) تلقائياً،
وتشغيل واجهة المستخدم باستخدام PyQt5 ودورة أحداث qasync.
"""

import os
import sys
import asyncio
import subprocess
import time
import qasync
import platform
from PyQt5.QtWidgets import QApplication
from cyberhunter.cyber_hunter_ui import CyberHunterUI


def start_tor():
    """
    تشغيل Tor على حسب النظام:
    - Windows: يبحث عن tor.exe داخل مجلد Tor/Tor
    - Linux / Unix: يستخدم /usr/bin/tor (المثبت عبر apt أو غيره)
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    system = platform.system()
    if system == "Windows":
        tor_path = os.path.join(script_dir, "Tor", "Tor", "tor.exe")
    else:
        tor_path = "/usr/bin/tor"  # المسار الافتراضي في لينكس

    print("Current working directory:", os.getcwd())
    print("Looking for Tor at:", tor_path)

    if not os.path.exists(tor_path):
        print("Tor executable not found at:", tor_path)
        return None

    try:
        tor_process = subprocess.Popen(
            [tor_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        # إعطاء تور وقت للإقلاع
        time.sleep(10)
        print("Tor started successfully.")
        return tor_process
    except Exception as e:
        print("Error starting Tor:", e)
        return None


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    tor_process = start_tor()
    if tor_process is None:
        print("Unable to start Tor. Exiting.")
        sys.exit(1)

    app = QApplication(sys.argv)
    loop = qasync.QEventLoop(app)
    asyncio.set_event_loop(loop)

    window = CyberHunterUI()
    window.show()

    try:
        with loop:
            sys.exit(loop.run_forever())
    except KeyboardInterrupt:
        print("Application interrupted by user.")
    finally:
        if tor_process:
            tor_process.terminate()
            print("Tor process terminated.")


if __name__ == '__main__':
    main()
