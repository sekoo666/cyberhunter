#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
reverse_image_search.py
-------------------------
نسخة مطورة لاستخدام البحث العكسي عن الصور بدون الحاجة لواجهات API خارجية.
يستخدم هذا الملف تقنية التصفح الآلي (Playwright) لأداء البحث العكسي عن الصور على Google Images.
تتضمن العملية:
  1. فتح صفحة Google Images.
  2. النقر على أيقونة البحث العكسي (زر "Search by image").
  3. اختيار تبويب "Upload an image" وتحميل الصورة المطلوبة.
  4. انتظار ظهور النتائج واستخراج روابط الصور ذات الصلة.
"""

import asyncio
import logging
from bs4 import BeautifulSoup

from playwright.async_api import async_playwright

async def reverse_image_search_no_api(file_path):
    results = []
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context()
            page = await context.new_page()
            # الانتقال إلى صفحة Google Images
            await page.goto("https://www.google.com/imghp?hl=en", timeout=60000)
            # النقر على أيقونة البحث العكسي عن الصور باستخدام المحدد الجديد
            await page.click("a[aria-label='Search by image']", timeout=60000)
            # الانتظار لظهور خيار "Upload an image" ثم النقر عليه
            await page.wait_for_selector("a[aria-label='Upload an image']", timeout=60000)
            await page.click("a[aria-label='Upload an image']", timeout=60000)
            # رفع الصورة عبر عنصر الإدخال (input[type='file'])
            file_input = await page.query_selector("input[type='file']")
            if not file_input:
                logging.error("لم يتم العثور على عنصر رفع الملف.")
                return results
            await file_input.set_input_files(file_path)
            # الانتظار حتى تحميل النتائج
            await page.wait_for_selector("div#search", timeout=60000)
            content = await page.content()
            soup = BeautifulSoup(content, "html.parser")
            # استخراج روابط الصور من صفحة النتائج
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if "imgurl=" in href:
                    parts = href.split("imgurl=")
                    if len(parts) > 1:
                        url_part = parts[1].split("&")[0]
                        results.append(url_part)
            await browser.close()
    except Exception as e:
        logging.error(f"Error in reverse image search (no API): {e}")
    return results

async def reverse_image_search(file_path):
    return await reverse_image_search_no_api(file_path)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python reverse_image_search.py <image_file_path>")
        sys.exit(1)
    file_path = sys.argv[1]
    loop = asyncio.get_event_loop()
    res = loop.run_until_complete(reverse_image_search(file_path))
    print("Reverse image search results:")
    for r in res:
        print(r)
