#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
detailed_analysis.py - نافذة التحليل الدقيق (Detailed Analysis)
تتيح للمستخدم تحليل الروابط (مثل حسابات فيسبوك وإنستغرام وتيك توك)
وتحليل الصور للحصول على معلومات مفصلة.
يتضمن:
  1. تحليل الروابط:
     - تنظيف الرابط وإزالة أحرف Unicode غير المرغوبة.
     - جلب الصفحة باستخدام requests واستخلاص العنوان والوصف والرؤوس.
     - محاولة إجراء تحليل whois للنطاق (إذا كانت مكتبة whois مثبتة).
     - إذا كان الرابط من فيسبوك أو إنستغرام، استخدام أدوات متخصصة (facebook_scraper وinstaloader)
       لعرض معلومات تفصيلية في جدول.
  2. تحليل الصور:
     - عرض المعلومات الأساسية (الصيغة، الأبعاد، وضع اللون) باستخدام Pillow.
     - استخراج بيانات EXIF باستخدام Pillow، exifread، وpiexif.
     - معالجة بيانات GPS (إن وُجدت) وتحويلها إلى إحداثيات عشرية.
     - استخراج النصوص داخل الصورة باستخدام pytesseract (OCR).
"""

import sys
import os
import re
import json
import logging
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, quote

from PyQt5.QtWidgets import (
    QDialog, QTabWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QTextEdit, QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt

from PIL import Image, ExifTags

# مكتبات EXIF الإضافية
import piexif
import exifread

# محاولة استيراد whois لتحليل بيانات النطاق
try:
    import whois
except ImportError:
    logging.warning("مكتبة whois غير مثبتة، يمكن تثبيتها عبر: pip install python-whois")
    whois = None

# محاولة استيراد pytesseract لتحليل النصوص داخل الصور (OCR)
try:
    import pytesseract
except ImportError:
    logging.warning("مكتبة pytesseract غير مثبتة، يمكن تثبيتها عبر: pip install pytesseract")
    pytesseract = None

# محاولة استيراد tabulate لعرض الجداول بشكل منسق
try:
    from tabulate import tabulate
except ImportError:
    logging.warning("مكتبة tabulate غير مثبتة، يمكن تثبيتها عبر: pip install tabulate")
    tabulate = None

# محاولة استيراد facebook_scraper لتحليل حسابات فيسبوك
try:
    from facebook_scraper import get_profile
except ImportError:
    logging.warning("مكتبة facebook_scraper غير مثبتة، يمكن تثبيتها عبر: pip install facebook-scraper")
    get_profile = None

# محاولة استيراد instaloader لتحليل حسابات إنستغرام
try:
    import instaloader
except ImportError:
    logging.warning("مكتبة instaloader غير مثبتة، يمكن تثبيتها عبر: pip install instaloader")
    instaloader = None

# ===================== دوال مساعدة =====================

def sanitize_url(url):
    """
    تُزيل أحرف التشكيل أو أحرف الاتجاه (مثل \u200f و\u202a) من الرابط.
    """
    return re.sub(r'[\u200f\u202a]', '', url).strip()

def convert_to_degrees(value):
    """
    يحول قيمة GPS من صيغة (Degrees, Minutes, Seconds) إلى قيمة عشرية.
    """
    d, m, s = value
    return d + (m / 60.0) + (s / 3600.0)

# ===================== تحليل حساب فيسبوك =====================

def analyze_facebook_profile(url):
    """
    تحليل حساب فيسبوك باستخدام facebook_scraper.
    يحاول استخراج معرف الحساب من الرابط وجلب البيانات التفصيلية.
    يعرض النتائج في جدول منسق.
    """
    try:
        # استخراج المعرف من الرابط
        m = re.search(r"profile\.php\?id=(\d+)", url)
        if m:
            profile_id = m.group(1)
        else:
            parsed = urlparse(url)
            profile_id = parsed.path.rstrip('/').split('/')[-1]
        if not get_profile:
            return "مكتبة facebook_scraper غير مثبتة لتحليل حساب فيسبوك."

        # استخدام ملف cookies.json إذا وُجد، وإلا استخدام None (سيؤدي ذلك إلى استخراج بيانات محدودة)
        cookies_path = "cookies.json"
        cookies = cookies_path if os.path.exists(cookies_path) else None
        if not cookies:
            logging.warning("ملف cookies.json غير موجود. البيانات المستخرجة قد تكون محدودة.")

        profile = get_profile(profile_id, cookies=cookies, extra_info=True)

        # إعداد الجدول مع محاولة استخراج مزيد من التفاصيل
        data = []
        data.append(["الاسم", profile.get("Name", "غير متوفر")])
        data.append(["اسم المستخدم", profile.get("Username", "غير متوفر")])
        data.append(["عدد المتابعين", profile.get("Followers", "غير متوفر")])
        data.append(["عدد المتابعين (Following)", profile.get("Following", "غير متوفر")])
        data.append(["عدد الأصدقاء", profile.get("Friends", "غير متوفر")])
        data.append(["نبذة", profile.get("About", "غير متوفر")])
        data.append(["تاريخ الانضمام", profile.get("Joined", "غير متوفر")])
        data.append(["الرابط الأساسي", profile.get("Profile URL", "غير متوفر")])
        data.append(["صورة الحساب", profile.get("Profile Picture", "غير متوفر")])
        # يمكن إضافة المزيد من الحقول مثل "أول منشور" أو "آخر ظهور" إن وُجدت
        if tabulate:
            table_str = tabulate(data, headers=["المعلومة", "القيمة"], tablefmt="grid")
        else:
            table_str = "\n".join([f"{row[0]}: {row[1]}" for row in data])
        return table_str
    except Exception as e:
        return f"حدث خطأ أثناء تحليل حساب فيسبوك: {e}"

# ===================== تحليل حساب إنستغرام =====================

def analyze_instagram_profile(url):
    """
    تحليل حساب إنستغرام باستخدام instaloader.
    يتم استخراج المعلومات الأساسية مثل الاسم، الوصف، عدد المتابعين وغيرها.
    """
    try:
        if not instaloader:
            return "مكتبة instaloader غير مثبتة لتحليل حساب إنستغرام."
        # استخراج اسم المستخدم من الرابط
        parsed = urlparse(url)
        # افتراض أن اسم المستخدم هو آخر جزء في المسار
        username = parsed.path.rstrip('/').split('/')[-1]
        if not username:
            return "لا يمكن استخراج اسم المستخدم من الرابط."
        L = instaloader.Instaloader()
        # في حال الحاجة لتسجيل الدخول يمكن استخدام L.login(username, password)
        profile = instaloader.Profile.from_username(L.context, username)
        data = []
        data.append(["الاسم", profile.full_name if profile.full_name else "غير متوفر"])
        data.append(["اسم المستخدم", profile.username])
        data.append(["عدد المتابعين", profile.followers])
        data.append(["عدد المتابعين (Following)", profile.followees])
        data.append(["السيرة الذاتية", profile.biography if profile.biography else "غير متوفر"])
        data.append(["الرابط الأساسي", f"https://www.instagram.com/{profile.username}/"])
        data.append(["صورة الحساب", profile.profile_pic_url if hasattr(profile, 'profile_pic_url') else "غير متوفر"])
        if tabulate:
            table_str = tabulate(data, headers=["المعلومة", "القيمة"], tablefmt="grid")
        else:
            table_str = "\n".join([f"{row[0]}: {row[1]}" for row in data])
        return table_str
    except Exception as e:
        return f"حدث خطأ أثناء تحليل حساب إنستغرام: {e}"

# ===================== نافذة التحليل الدقيق =====================

class DetailedAnalysisDialog(QDialog):
    def __init__(self, parent=None):
        super(DetailedAnalysisDialog, self).__init__(parent)
        self.setWindowTitle("التحليل الدقيق")
        self.resize(850, 650)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.tabs = QTabWidget()

        # تبويب لتحليل الروابط
        self.url_tab = self.create_url_analysis_tab()
        # تبويب لتحليل الصور
        self.image_tab = self.create_image_analysis_tab()

        self.tabs.addTab(self.url_tab, "تحليل الروابط")
        self.tabs.addTab(self.image_tab, "تحليل الصور")

        layout.addWidget(self.tabs)
        self.setLayout(layout)

    def create_url_analysis_tab(self):
        widget = QDialog()
        layout = QVBoxLayout()

        h_layout = QHBoxLayout()
        label = QLabel("أدخل رابط الحساب:")
        self.url_input = QLineEdit()
        analyze_btn = QPushButton("تحليل")
        analyze_btn.clicked.connect(self.analyze_url)
        h_layout.addWidget(label)
        h_layout.addWidget(self.url_input)
        h_layout.addWidget(analyze_btn)

        self.url_result = QTextEdit()
        self.url_result.setReadOnly(True)

        layout.addLayout(h_layout)
        layout.addWidget(self.url_result)
        widget.setLayout(layout)
        return widget

    def analyze_url(self):
        raw_url = self.url_input.text()
        url = sanitize_url(raw_url)
        if not url:
            QMessageBox.warning(self, "تنبيه", "يرجى إدخال رابط صالح للتحليل.")
            return

        result_lines = []
        # تحديد نوع المنصة بناءً على الرابط
        if "facebook.com" in url:
            result_lines.append("=== تحليل حساب فيسبوك التفصيلي ===")
            result_lines.append(analyze_facebook_profile(url))
        elif "instagram.com" in url:
            result_lines.append("=== تحليل حساب إنستغرام التفصيلي ===")
            result_lines.append(analyze_instagram_profile(url))
        else:
            try:
                headers = {"User-Agent": "Mozilla/5.0 (compatible; DetailedAnalysis/1.0)"}
                response = requests.get(url, headers=headers, timeout=10)
                result_lines.append(f"Status Code: {response.status_code}")
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    title = soup.title.string if soup.title else "غير متوفر"
                    meta_desc = ""
                    meta = soup.find("meta", attrs={"name": "description"})
                    if meta:
                        meta_desc = meta.get("content", "")
                    result_lines.append(f"العنوان: {title}")
                    result_lines.append(f"الوصف: {meta_desc}")
                    result_lines.append("\n=== Headers ===")
                    for k, v in response.headers.items():
                        result_lines.append(f"{k}: {v}")
                else:
                    result_lines.append("فشل الوصول للرابط.")
            except Exception as e:
                result_lines.append(f"حدث خطأ أثناء جلب الصفحة: {e}")

            try:
                parsed = urlparse(url)
                domain = parsed.netloc
                if domain and whois:
                    domain_info = whois.whois(domain)
                    result_lines.append("\n=== معلومات النطاق (Whois) ===")
                    for key, value in domain_info.items():
                        result_lines.append(f"{key}: {value}")
                elif not whois:
                    result_lines.append("\nمكتبة whois غير مثبتة لتحليل النطاق.")
            except Exception as e:
                result_lines.append(f"\nحدث خطأ أثناء تحليل whois: {e}")

        self.url_result.setPlainText("\n".join(result_lines))

    def create_image_analysis_tab(self):
        widget = QDialog()
        layout = QVBoxLayout()

        h_layout = QHBoxLayout()
        choose_btn = QPushButton("اختيار صورة")
        choose_btn.clicked.connect(self.choose_image)
        h_layout.addWidget(choose_btn)
        layout.addLayout(h_layout)

        self.image_result = QTextEdit()
        self.image_result.setReadOnly(True)
        layout.addWidget(self.image_result)

        widget.setLayout(layout)
        return widget

    def choose_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "اختر صورة", "", "Images (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            self.analyze_image(file_path)

    def analyze_image(self, file_path):
        result_lines = []
        try:
            # فتح الصورة باستخدام Pillow
            image = Image.open(file_path)
            result_lines.append(f"الصيغة: {image.format}")
            result_lines.append(f"الأبعاد: {image.size[0]}x{image.size[1]}")
            result_lines.append(f"وضع اللون: {image.mode}")

            # استخراج بيانات EXIF باستخدام Pillow
            exif_data = image._getexif()
            if exif_data:
                result_lines.append("\n=== بيانات EXIF (من Pillow) ===")
                for tag_id, value in exif_data.items():
                    tag = ExifTags.TAGS.get(tag_id, tag_id)
                    result_lines.append(f"{tag}: {value}")
                    # إذا كانت بيانات GPS موجودة، نحاول تحويلها إلى إحداثيات عشرية
                    if tag == "GPSInfo":
                        try:
                            gps_data = {}
                            for t in value:
                                sub_tag = ExifTags.GPSTAGS.get(t, t)
                                gps_data[sub_tag] = value[t]
                            if "GPSLatitude" in gps_data and "GPSLatitudeRef" in gps_data:
                                lat = convert_to_degrees(gps_data["GPSLatitude"])
                                if gps_data["GPSLatitudeRef"] != "N":
                                    lat = -lat
                                result_lines.append(f"خط العرض: {lat}")
                            if "GPSLongitude" in gps_data and "GPSLongitudeRef" in gps_data:
                                lon = convert_to_degrees(gps_data["GPSLongitude"])
                                if gps_data["GPSLongitudeRef"] != "E":
                                    lon = -lon
                                result_lines.append(f"خط الطول: {lon}")
                        except Exception as ge:
                            result_lines.append(f"\nحدث خطأ أثناء تحويل GPS: {ge}")
            else:
                result_lines.append("\nلا توجد بيانات EXIF باستخدام Pillow.")

            # استخراج بيانات EXIF باستخدام exifread
            try:
                with open(file_path, 'rb') as f:
                    tags = exifread.process_file(f, details=False)
                    if tags:
                        result_lines.append("\n=== بيانات EXIF (من exifread) ===")
                        for tag, value in tags.items():
                            result_lines.append(f"{tag}: {value}")
                    else:
                        result_lines.append("\nلا توجد بيانات EXIF باستخدام exifread.")
            except Exception as e:
                result_lines.append(f"\nحدث خطأ أثناء استخدام exifread: {e}")

            # استخراج بيانات EXIF باستخدام piexif
            try:
                exif_dict = piexif.load(file_path)
                if exif_dict:
                    result_lines.append("\n=== بيانات EXIF (من piexif) ===")
                    for ifd in exif_dict:
                        result_lines.append(f"--- {ifd} ---")
                        for tag in exif_dict[ifd]:
                            try:
                                tag_name = piexif.TAGS[ifd][tag]["name"]
                            except Exception:
                                tag_name = tag
                            result_lines.append(f"{tag_name}: {exif_dict[ifd][tag]}")
                else:
                    result_lines.append("\nلا توجد بيانات EXIF باستخدام piexif.")
            except Exception as e:
                result_lines.append(f"\nحدث خطأ أثناء استخدام piexif: {e}")

            # استخراج النصوص داخل الصورة باستخدام pytesseract (OCR)
            if pytesseract:
                try:
                    ocr_text = pytesseract.image_to_string(image, lang='eng+ara')
                    if ocr_text.strip():
                        result_lines.append("\n=== النص المستخرج (OCR) ===")
                        result_lines.append(ocr_text)
                    else:
                        result_lines.append("\nلم يتم استخراج نص من الصورة باستخدام OCR.")
                except Exception as e:
                    result_lines.append(f"\nحدث خطأ أثناء تنفيذ OCR: {e}")
            else:
                result_lines.append("\nمكتبة pytesseract غير مثبتة لاستخراج النصوص.")
        except Exception as e:
            result_lines.append(f"حدث خطأ أثناء تحليل الصورة: {e}")

        self.image_result.setPlainText("\n".join(result_lines))

def convert_to_degrees(value):
    """
    يحول قيمة GPS من صيغة (Degrees, Minutes, Seconds) إلى قيمة عشرية.
    """
    d, m, s = value
    return d + (m / 60.0) + (s / 3600.0)

if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    dialog = DetailedAnalysisDialog()
    dialog.show()
    sys.exit(app.exec_())
