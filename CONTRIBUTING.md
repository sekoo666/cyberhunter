# دليل المساهمة - Contributing Guide

شكراً لاهتمامك بالمساهمة في CyberHunter OSINT Pro! 🎉

## كيفية المساهمة - How to Contribute

### 1. Fork المشروع
- انقر على زر "Fork" في أعلى الصفحة
- استنسخ المشروع إلى حسابك الشخصي

### 2. إنشاء فرع جديد - Create New Branch
```bash
git checkout -b feature/your-feature-name
# أو
git checkout -b fix/your-fix-name
```

### 3. إجراء التغييرات - Make Changes
- قم بالتعديلات المطلوبة
- تأكد من اتباع معايير الكود
- أضف تعليقات باللغة العربية والإنجليزية

### 4. اختبار التغييرات - Test Changes
```bash
python -m pytest tests/
python run.py  # للتأكد من عمل البرنامج
```

### 5. Commit التغييرات - Commit Changes
```bash
git add .
git commit -m "Add: وصف التغيير - Description of change"
```

### 6. Push إلى GitHub - Push to GitHub
```bash
git push origin feature/your-feature-name
```

### 7. إنشاء Pull Request - Create Pull Request
- انقر على "New Pull Request"
- اكتب وصفاً واضحاً للتغييرات
- انتظر مراجعة الكود

## معايير الكود - Code Standards

### تنسيق الكود - Code Formatting
- استخدم Python 3.8+
- اتبع PEP 8
- استخدم docstrings للدوال والكلاسات
- أضف تعليقات باللغة العربية والإنجليزية

### مثال على الكود - Code Example
```python
def search_target(target: str, search_type: str) -> Dict[str, Any]:
    """
    البحث عن هدف معين في مصادر متعددة
    
    Args:
        target (str): الهدف المراد البحث عنه
        search_type (str): نوع البحث (person, phone, organization, domain)
    
    Returns:
        Dict[str, Any]: نتائج البحث من جميع المصادر
    """
    results = {}
    # كود البحث هنا
    return results
```

### أسماء الملفات - File Naming
- استخدم snake_case للملفات Python
- استخدم أسماء وصفية واضحة
- تجنب الاختصارات غير الواضحة

## أنواع المساهمات - Types of Contributions

### 🐛 إصلاح الأخطاء - Bug Fixes
- أبلغ عن الأخطاء في Issues
- قدم إصلاحات واضحة ومختبرة
- اشرح سبب المشكلة والحل

### ✨ ميزات جديدة - New Features
- ناقش الميزة الجديدة في Issues أولاً
- تأكد من أنها مفيدة للمستخدمين
- اكتب اختبارات للميزة الجديدة

### 📚 تحسين الوثائق - Documentation
- حسّن README.md
- أضف أمثلة للاستخدام
- ترجم الوثائق للغات أخرى

### 🧪 اختبارات - Testing
- أضف اختبارات للكود الجديد
- حسّن التغطية الموجودة
- تأكد من عمل جميع الاختبارات

## الإبلاغ عن المشاكل - Reporting Issues

### قبل الإبلاغ - Before Reporting
1. تحقق من وجود المشكلة في Issues الموجودة
2. تأكد من استخدام أحدث إصدار
3. جرب إعادة تشغيل البرنامج

### معلومات مطلوبة - Required Information
- وصف واضح للمشكلة
- خطوات إعادة إنتاج المشكلة
- معلومات النظام (OS, Python version)
- رسائل الخطأ كاملة
- لقطات شاشة إن أمكن

## الأسئلة الشائعة - FAQ

### س: كيف أبدأ المساهمة؟
ج: ابدأ بقراءة الكود وفهم هيكل المشروع، ثم اختر مشكلة بسيطة أو ميزة صغيرة.

### س: هل يمكنني المساهمة بالوثائق فقط؟
ج: نعم! الوثائق مهمة جداً ونرحب بجميع أنواع المساهمات.

### س: ما هي اللغة المستخدمة في التعليقات؟
ج: نستخدم العربية والإنجليزية. التعليقات المهمة بالعربية، والتفاصيل التقنية بالإنجليزية.

## التواصل - Communication

- GitHub Issues: للمناقشات التقنية
- GitHub Discussions: للأسئلة العامة
- Email: contact@cyberhunter.com

## شكر وتقدير - Acknowledgments

نقدر جميع المساهمات، مهما كانت صغيرة. كل مساهمة تساعد في جعل CyberHunter OSINT Pro أفضل!

---

**ملاحظة**: عند المساهمة، تأكد من اتباع قوانين الاستخدام الأخلاقي والمسؤول.
