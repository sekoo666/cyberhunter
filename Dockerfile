# CyberHunter OSINT Pro - Dockerfile
FROM python:3.11-slim

# تعيين متغيرات البيئة - Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DEBIAN_FRONTEND=noninteractive

# تثبيت التبعيات النظام - Install system dependencies
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-ara \
    tesseract-ocr-eng \
    tor \
    chromium \
    wget \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# إنشاء مستخدم غير root - Create non-root user
RUN useradd --create-home --shell /bin/bash cyberhunter

# تعيين مجلد العمل - Set working directory
WORKDIR /app

# نسخ ملفات المشروع - Copy project files
COPY requirements.txt .
COPY . .

# تثبيت متطلبات Python - Install Python requirements
RUN pip install --no-cache-dir -r requirements.txt

# تثبيت Playwright - Install Playwright
RUN pip install playwright && playwright install chromium

# تغيير ملكية الملفات - Change file ownership
RUN chown -R cyberhunter:cyberhunter /app

# التبديل إلى المستخدم غير root - Switch to non-root user
USER cyberhunter

# إنشاء المجلدات المطلوبة - Create required directories
RUN mkdir -p data exports logs graphs temp plugins

# تعيين المنفذ - Set port
EXPOSE 8080

# الأمر الافتراضي - Default command
CMD ["python", "main.py"]
