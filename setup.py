#!/usr/bin/env python
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages
import os

# قراءة ملف README
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# قراءة متطلبات النظام
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="cyberhunter-osint-pro",
    version="2.0.0",
    author="CyberHunter Team",
    author_email="contact@cyberhunter.com",
    description="منصة متطورة لتحليل الاستخبارات المفتوحة المصدر (OSINT)",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/cyberhunter/osint-pro",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
        "Topic :: Internet :: WWW/HTTP :: Indexing/Search",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-asyncio>=0.18.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.950",
        ],
        "gui": [
            "PyQt5>=5.15.0",
            "qasync>=0.28.0",
        ],
        "ai": [
            "openai>=1.0.0",
            "transformers>=4.20.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "cyberhunter=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "cyberhunter": [
            "*.json",
            "*.yaml",
            "*.txt",
            "data/*",
            "templates/*",
            "static/*",
        ],
    },
    keywords=[
        "osint",
        "intelligence",
        "security",
        "investigation",
        "cybersecurity",
        "open-source",
        "arabic",
        "english",
    ],
    project_urls={
        "Bug Reports": "https://github.com/cyberhunter/osint-pro/issues",
        "Source": "https://github.com/cyberhunter/osint-pro",
        "Documentation": "https://cyberhunter.readthedocs.io/",
    },
)
