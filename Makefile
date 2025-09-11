# CyberHunter OSINT Pro - Makefile
# تبسيط المهام الشائعة - Simplify common tasks

.PHONY: help install run test clean setup

# المساعدة - Help
help:
	@echo "CyberHunter OSINT Pro - المهام المتاحة"
	@echo "======================================"
	@echo "install    - تثبيت المتطلبات"
	@echo "run        - تشغيل البرنامج"
	@echo "test       - تشغيل الاختبارات"
	@echo "clean      - تنظيف الملفات المؤقتة"
	@echo "setup      - إعداد البيئة بالكامل"
	@echo "docs       - إنشاء الوثائق"

# التثبيت - Installation
install:
	@echo "🔧 تثبيت المتطلبات..."
	python install.py

# التشغيل - Run
run:
	@echo "🚀 تشغيل CyberHunter OSINT Pro..."
	python run.py

# الاختبارات - Tests
test:
	@echo "🧪 تشغيل الاختبارات..."
	python -m pytest tests/ -v

# التنظيف - Clean
clean:
	@echo "🧹 تنظيف الملفات المؤقتة..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type f -name "*.log" -delete
	find . -type f -name "*.tmp" -delete
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/

# الإعداد الكامل - Full Setup
setup: clean install
	@echo "✅ تم الإعداد بنجاح!"

# الوثائق - Documentation
docs:
	@echo "📚 إنشاء الوثائق..."
	python -m pydoc -w cyberhunter
	@echo "✅ تم إنشاء الوثائق في cyberhunter.html"

# التطوير - Development
dev:
	@echo "🛠️  وضع التطوير..."
	export CYBERHUNTER_ENV=development
	python main.py

# الإنتاج - Production
prod:
	@echo "🏭 وضع الإنتاج..."
	export CYBERHUNTER_ENV=production
	python main.py

# التحقق من الكود - Code Check
check:
	@echo "🔍 فحص الكود..."
	python -m flake8 cyberhunter/
	python -m black --check cyberhunter/
	python -m mypy cyberhunter/

# تنسيق الكود - Format Code
format:
	@echo "🎨 تنسيق الكود..."
	python -m black cyberhunter/
	python -m isort cyberhunter/

# التحديث - Update
update:
	@echo "🔄 تحديث المشروع..."
	git pull origin main
	python install.py

# النسخ الاحتياطي - Backup
backup:
	@echo "💾 إنشاء نسخة احتياطية..."
	tar -czf cyberhunter_backup_$(shell date +%Y%m%d_%H%M%S).tar.gz \
		--exclude='.git' \
		--exclude='__pycache__' \
		--exclude='*.pyc' \
		--exclude='venv' \
		--exclude='.env' \
		.

# إحصائيات المشروع - Project Stats
stats:
	@echo "📊 إحصائيات المشروع:"
	@echo "==================="
	@echo "عدد ملفات Python: $$(find . -name '*.py' | wc -l)"
	@echo "عدد الأسطر: $$(find . -name '*.py' -exec wc -l {} + | tail -1)"
	@echo "عدد الدوال: $$(grep -r '^def ' . --include='*.py' | wc -l)"
	@echo "عدد الكلاسات: $$(grep -r '^class ' . --include='*.py' | wc -l)"
