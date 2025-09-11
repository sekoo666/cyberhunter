<<<<<<< HEAD
# CyberHunter OSINT Pro 🕵️‍♂️

## نظرة عامة - Overview

**CyberHunter OSINT Pro** هو منصة متطورة لتحليل الاستخبارات المفتوحة المصدر (OSINT) مصممة للباحثين الأمنيين والمحققين الرقميين. يوفر أدوات شاملة للبحث والتحليل في مصادر متعددة.

**CyberHunter OSINT Pro** is an advanced Open Source Intelligence (OSINT) analysis platform designed for security researchers and digital investigators. It provides comprehensive tools for searching and analyzing multiple sources.

## المميزات الرئيسية - Key Features

### 🔍 البحث المتقدم - Advanced Search
- **محركات البحث**: Google, Bing, DuckDuckGo, Yandex
- **الشبكات الاجتماعية**: Twitter, Facebook, Instagram, LinkedIn
- **الويب المظلم**: Tor, Ahmia, DarkSearch
- **قواعد البيانات**: HaveIBeenPwned, DeHashed, IntelligenceX

### 🤖 الذكاء الاصطناعي - Artificial Intelligence
- تحليل البيانات بالذكاء الاصطناعي
- استخراج الكيانات (NER)
- تحليل المشاعر والمخاطر
- تصنيف تلقائي للنتائج

### 📊 التحليل والتصور - Analysis & Visualization
- مخططات العلاقات التفاعلية
- لوحة تحكم رسومية
- تحليل الشبكات
- تصدير النتائج (PDF, CSV, JSON)

### 🔒 الأمان والخصوصية - Security & Privacy
- دعم Tor للتصفح الآمن
- إدارة البروكسي
- تشفير البيانات
- سجل البلوك تشين

## التثبيت - Installation

### المتطلبات - Requirements
- Python 3.8+
- Linux/Windows/macOS
- متصفح Chrome أو Firefox

### خطوات التثبيت - Installation Steps

1. **استنساخ المشروع - Clone the Project**
```bash
git clone https://github.com/your-repo/cyberhunter-osint-pro.git
cd cyberhunter-osint-pro
```

2. **تثبيت المتطلبات - Install Requirements**
```bash
pip install -r requirements.txt
```

3. **تشغيل البرنامج - Run the Application**
```bash
python main.py
```

## الاستخدام - Usage

### الواجهة الرئيسية - Main Interface

1. **إدخال الهدف**: أدخل اسم الشخص أو المنظمة أو النطاق
2. **اختيار نوع البحث**: شخص، هاتف، منظمة، نطاق
3. **تحديد اللغة**: العربية أو الإنجليزية
4. **تفعيل البحث العميق**: للحصول على نتائج أكثر تفصيلاً
5. **بدء البحث**: اضغط على "بدء البحث الاستخباراتي"

### الميزات المتقدمة - Advanced Features

- **البحث العكسي عن الصور**: رفع صورة للبحث عن مصادرها
- **تحليل أرقام الهواتف**: البحث عن معلومات الهواتف
- **مخطط العلاقات**: تصور الروابط بين الكيانات
- **التصدير**: حفظ النتائج بصيغ مختلفة

## الهيكل - Structure

```
cyberhunter-osint-pro/
├── main.py                 # نقطة الدخول الرئيسية
├── requirements.txt        # متطلبات النظام
├── README.md              # دليل المستخدم
├── cyberhunter/           # المجلد الرئيسي
│   ├── __init__.py
│   ├── cyber_hunter_ui.py # الواجهة الرئيسية
│   ├── cyber_search_engine.py # محرك البحث
│   ├── settings_manager.py # إدارة الإعدادات
│   ├── database_manager.py # إدارة قاعدة البيانات
│   ├── ai_analyzer.py     # تحليل الذكاء الاصطناعي
│   ├── network_analyzer.py # تحليل الشبكات
│   ├── pdf_exporter.py    # تصدير PDF
│   └── ...
├── data/                  # بيانات النظام
├── graphs/               # الرسوم البيانية
└── plugins/              # الإضافات
```

## التكوين - Configuration

### ملف الإعدادات - Settings File
```json
{
    "search_engines": true,
    "social_media": true,
    "data_sources": true,
    "dark_mode": false,
    "log_level": "INFO",
    "enable_voice": false
}
```

### مفاتيح API - API Keys
- Google Custom Search API
- Shodan API
- OpenAI API
- Social Media APIs

## المساهمة - Contributing

نرحب بالمساهمات! يرجى اتباع الخطوات التالية:

1. Fork المشروع
2. إنشاء فرع للميزة الجديدة
3. Commit التغييرات
4. Push إلى الفرع
5. إنشاء Pull Request

## الترخيص - License

هذا المشروع مرخص تحت رخصة MIT. راجع ملف LICENSE للتفاصيل.

## الدعم - Support

للحصول على الدعم أو الإبلاغ عن مشاكل:
- إنشاء Issue في GitHub
- التواصل عبر البريد الإلكتروني
- الانضمام إلى مجتمع Discord

## التحديثات - Updates

### الإصدار الحالي - Current Version: 2.0.0

#### التحديثات الأخيرة - Recent Updates
- تحسين واجهة المستخدم
- إضافة دعم الذكاء الاصطناعي
- تحسين أداء البحث
- إصلاح مشاكل الأمان

---

**ملاحظة**: هذا البرنامج مخصص للأغراض التعليمية والبحثية فقط. يرجى استخدامه بمسؤولية ووفقاً للقوانين المحلية.
=======
# 🕵️ CyberHunter OSINT Pro

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![OS](https://img.shields.io/badge/Supported_OS-Linux%20%7C%20Windows%20%7C%20macOS-orange)

CyberHunter OSINT Pro is an advanced **Open Source Intelligence (OSINT)** analysis platform for  
security researchers and digital investigators.  
It combines **AI-powered data analysis**, **multi-source search**, and **interactive visualization**  
into one unified toolkit.  

---

## 🚀 Features
- 🔍 Advanced search across search engines, social media, and dark web.  
- 🤖 AI-powered entity extraction, sentiment analysis, and classification.  
- 📊 Interactive dashboards and relationship mapping.  
- 🔒 Security & Privacy: Tor support, proxy management, blockchain logging.  
- 📑 Export results to **PDF, CSV, JSON**.  

---

## 📦 Installation
```bash
git clone https://github.com/sekoo666/cyberhunter.git
cd cyberhunter
pip install -r requirements.txt
python main.py

>>>>>>> 85d52cde80c3b9e378699d91328fdbf6fdf2ad2a
