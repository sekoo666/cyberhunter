# دليل الإصدارات - Release Guide

## كيفية إنشاء إصدار جديد - How to Create a New Release

### 1. التحضير للإصدار - Prepare for Release
```bash
# تحديث الإصدار في الملفات
# Update version in files
```

### 2. إنشاء الإصدار - Create Release
```bash
# إنشاء tag جديد
git tag -a v2.0.0 -m "Release version 2.0.0"

# دفع التغييرات
git push origin main
git push origin v2.0.0
```

### 3. إنشاء Release في GitHub
1. اذهب إلى [Releases](https://github.com/cyberhunter/osint-pro/releases)
2. انقر على "Create a new release"
3. اختر Tag الجديد
4. اكتب عنوان الإصدار
5. اكتب وصف الإصدار
6. أرفق الملفات المطلوبة
7. انشر الإصدار

## قالب وصف الإصدار - Release Description Template

```markdown
# CyberHunter OSINT Pro v2.0.0

## 🎉 ما الجديد - What's New
- ميزة جديدة 1
- ميزة جديدة 2
- تحسين 1
- تحسين 2

## 🐛 إصلاحات - Fixes
- إصلاح مشكلة 1
- إصلاح مشكلة 2
- إصلاح مشكلة 3

## 📚 تغييرات - Changes
- تغيير 1
- تغيير 2
- تغيير 3

## 🔧 تحسينات - Improvements
- تحسين الأداء
- تحسين الواجهة
- تحسين الأمان

## 📋 ملاحظات مهمة - Important Notes
- ملاحظة 1
- ملاحظة 2
- ملاحظة 3

## 📥 التحميل - Download
- [Windows](https://github.com/cyberhunter/osint-pro/releases/download/v2.0.0/cyberhunter-windows.zip)
- [Linux](https://github.com/cyberhunter/osint-pro/releases/download/v2.0.0/cyberhunter-linux.tar.gz)
- [macOS](https://github.com/cyberhunter/osint-pro/releases/download/v2.0.0/cyberhunter-macos.dmg)

## 🚀 التثبيت - Installation
```bash
# تحميل وتشغيل
git clone https://github.com/cyberhunter/osint-pro.git
cd cyberhunter-osint-pro
python install.py
python main.py
```

## 📖 الوثائق - Documentation
- [دليل البدء](README.md)
- [دليل المساهمة](CONTRIBUTING.md)
- [سجل التغييرات](CHANGELOG.md)

## 🆘 الدعم - Support
- [الإبلاغ عن مشاكل](https://github.com/cyberhunter/osint-pro/issues)
- [المناقشات](https://github.com/cyberhunter/osint-pro/discussions)
- [الدعم](https://github.com/cyberhunter/osint-pro/blob/main/.github/SUPPORT.md)

## 🙏 شكر وتقدير - Acknowledgments
نشكر جميع المساهمين والمستخدمين الذين ساعدوا في جعل هذا الإصدار ممكناً.

---

**ملاحظة**: تأكد من قراءة [CHANGELOG.md](CHANGELOG.md) للحصول على قائمة كاملة بالتغييرات.
```

## أنواع الإصدارات - Release Types

### Major Release (X.0.0)
- تغييرات كبيرة في الواجهة
- تغييرات غير متوافقة مع الإصدارات السابقة
- ميزات جديدة رئيسية

### Minor Release (X.Y.0)
- ميزات جديدة
- تحسينات
- إصلاحات

### Patch Release (X.Y.Z)
- إصلاحات للأخطاء
- تحسينات صغيرة
- تحديثات الأمان

## جدولة الإصدارات - Release Schedule

### الإصدارات المنتظمة - Regular Releases
- **Major**: كل 6 أشهر
- **Minor**: كل شهر
- **Patch**: حسب الحاجة

### الإصدارات الأمنية - Security Releases
- فورية عند اكتشاف ثغرات أمنية
- إشعار مسبق للمستخدمين
- تحديثات فورية

## اختبار الإصدارات - Testing Releases

### Beta Releases
- للمستخدمين المتقدمين
- اختبار الميزات الجديدة
- جمع التعليقات

### Release Candidates
- نسخة شبه نهائية
- اختبار شامل
- مراجعة نهائية

## توزيع الإصدارات - Distribution

### GitHub Releases
- الملفات المصدرية
- ملفات التثبيت
- الوثائق

### Package Managers
- PyPI للـ Python
- Homebrew للـ macOS
- Snap للـ Linux

### Docker
- صور Docker
- docker-compose
- Kubernetes manifests

## التواصل - Communication

### الإعلان - Announcement
- GitHub Releases
- Twitter
- Discord
- البريد الإلكتروني

### التحديثات - Updates
- إشعارات GitHub
- قائمة البريد الإلكتروني
- RSS Feed

## المراجعة - Review

### قبل الإصدار - Before Release
- [ ] جميع الاختبارات تمر
- [ ] الوثائق محدثة
- [ ] CHANGELOG محدث
- [ ] الإصدار محدث في الملفات
- [ ] الملفات المطلوبة جاهزة

### بعد الإصدار - After Release
- [ ] الإعلان عن الإصدار
- [ ] مراقبة المشاكل
- [ ] جمع التعليقات
- [ ] التخطيط للإصدار التالي
