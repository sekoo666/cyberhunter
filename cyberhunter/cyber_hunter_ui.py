#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
cyber_hunter_ui.py - الواجهة الرئيسية لبرنامج CyberHunter OSINT Pro.
يتضمن النظام الأساسي للبحث والتحليل، بالإضافة إلى ميزة جديدة للبحث العكسي عن صورة.
"""

import asyncio
import json
import re
import random
import logging
import csv
import os
import time
import webbrowser
from datetime import datetime

from PyQt5.QtWidgets import (
    QMainWindow, QGroupBox, QVBoxLayout, QHBoxLayout, QWidget, QFormLayout,
    QLineEdit, QComboBox, QCheckBox, QPushButton, QProgressBar, QTextEdit,
    QTabWidget, QLabel, QScrollArea, QGridLayout, QSplitter, QToolBar,
    QAction, QStatusBar, QFileDialog, QMessageBox, QFrame, QApplication, QDialog
)
from PyQt5.QtGui import QFont, QIcon, QPixmap
from PyQt5.QtCore import Qt, QTimer

import aiohttp
import qasync

# الوحدات الأساسية
from .settings_manager import SettingsManager
from .plugin_manager import PluginManager
from .database_manager import DatabaseManager
from .interactive_visualizer import InteractiveVisualizer
from .real_time_monitor import RealTimeMonitor
from .advanced_analytics import AdvancedAnalyticsExtended
from .pdf_exporter import PDFExporter
from .blockchain_logger import BlockchainLogger
from .graph_analyzer import GraphAnalyzer
from .voice_interface import VoiceInterface
from .deep_web_searcher import DeepWebSearcher
from .cyber_search_engine import CyberSearchEngine
from .settings_dialog import SettingsDialog

# الوحدات الخاصة بالميزات الإضافية
from .ai_analyzer import AIAnalyzer
from .network_analyzer import NetworkAnalyzer
from .report_sender import ReportSender
from .network_osint import run_all_network_osint
from .detailed_analysis import DetailedAnalysisDialog

# الوحدة الجديدة للبحث العكسي عن صورة
from .reverse_image_search import reverse_image_search

class CyberHunterUI(QMainWindow):
    """
    الواجهة الرئيسية للتطبيق مع دمج كافة التحسينات:
      - واجهة تفاعلية حديثة.
      - تقسيم النتائج إلى فئات (نتائج عامة، روابط قابلة للفتح، صور، عبارات، تحليل، أرقام هواتف، نتائج الشبكة، OSINT Framework).
      - دمج تحليل الذكاء الاصطناعي.
      - رسم مخطط علاقات.
      - إرسال التقارير عبر البريد الإلكتروني.
      - دعم البحث الشبكي عبر أدوات OSINT الخارجية.
      - إضافة ميزة البحث العكسي عن صورة.
    """
    def __init__(self):
        super().__init__()
        self.settings = SettingsManager()
        self._apply_log_level()

        self.engine = None
        self.analytics = AdvancedAnalyticsExtended()
        self.plugin_manager = PluginManager()
        self.plugin_manager.load_plugins()
        self.results = {}
        self.db_manager = DatabaseManager()
        self.rt_monitor = RealTimeMonitor(self.handle_realtime_update)
        self.visualizer = InteractiveVisualizer()

        # كائنات للميزات الإضافية
        self.ai_analyzer = AIAnalyzer(api_key=None, language="ar")
        self.network_analyzer = NetworkAnalyzer()
        self.report_sender = ReportSender()

        self.init_ui()
        QTimer.singleShot(0, self.start_initialize_engine)

    def _apply_log_level(self):
        log_level = self.settings.get("log_level")
        numeric_level = getattr(logging, log_level.upper(), None)
        if isinstance(numeric_level, int):
            logging.getLogger().setLevel(numeric_level)

    def start_initialize_engine(self):
        asyncio.create_task(self.initialize_engine())
        asyncio.create_task(self.rt_monitor.start_monitoring())

    async def initialize_engine(self):
        self.engine = CyberSearchEngine(self.settings)
        await self.engine.update_proxies()

    def init_ui(self):
        self.setWindowTitle("CyberHunter OSINT Pro - منصة تحليل استخبارات متطورة")
        self.resize(1600, 900)
        self.setWindowIcon(QIcon("icon.png"))

        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        exportJsonAction = QAction(QIcon(), "تصدير JSON", self)
        exportJsonAction.triggered.connect(self.export_results_json)
        toolbar.addAction(exportJsonAction)

        exportCsvAction = QAction(QIcon(), "تصدير CSV", self)
        exportCsvAction.triggered.connect(self.export_results_csv)
        toolbar.addAction(exportCsvAction)

        exportPdfAction = QAction(QIcon(), "تصدير PDF", self)
        exportPdfAction.triggered.connect(self.export_results_pdf)
        toolbar.addAction(exportPdfAction)

        voiceAction = QAction(QIcon(), "بحث صوتي", self)
        voiceAction.triggered.connect(self.start_voice_search)
        toolbar.addAction(voiceAction)

        blockchainAction = QAction(QIcon(), "توثيق البلوك تشين", self)
        blockchainAction.triggered.connect(self.log_to_blockchain)
        toolbar.addAction(blockchainAction)

        graphAction = QAction(QIcon(), "تحليل الشبكة Neo4j", self)
        graphAction.triggered.connect(self.send_to_graph)
        toolbar.addAction(graphAction)

        settingsAction = QAction(QIcon(), "الإعدادات", self)
        settingsAction.triggered.connect(self.show_settings_dialog)
        toolbar.addAction(settingsAction)

        phoneNumbersAction = QAction(QIcon(), "أرقام هواتف", self)
        phoneNumbersAction.triggered.connect(self.open_phone_numbers_tab)
        toolbar.addAction(phoneNumbersAction)

        aiAnalysisAction = QAction(QIcon(), "تحليل بالذكاء الاصطناعي", self)
        aiAnalysisAction.triggered.connect(self.ai_analysis_action)
        toolbar.addAction(aiAnalysisAction)

        networkAction = QAction(QIcon(), "مخطط العلاقات", self)
        networkAction.triggered.connect(self.build_network_graph)
        toolbar.addAction(networkAction)

        sendReportAction = QAction(QIcon(), "إرسال التقرير", self)
        sendReportAction.triggered.connect(self.send_report_action)
        toolbar.addAction(sendReportAction)

        networkOsintAction = QAction(QIcon(), "نتائج الشبكة", self)
        networkOsintAction.triggered.connect(self.search_network_osint)
        toolbar.addAction(networkOsintAction)

        # الزر الجديد للبحث العكسي عن صورة
        reverseImageAction = QAction(QIcon(), "بحث عكسي عن صورة", self)
        reverseImageAction.triggered.connect(self.open_reverse_image_search_dialog)
        toolbar.addAction(reverseImageAction)

        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        controlPanel = QGroupBox("لوحة التحكم")
        controlPanel.setMinimumWidth(300)
        controlLayout = QVBoxLayout()

        searchGroup = QGroupBox("إعدادات البحث")
        searchLayout = QFormLayout()
        self.query_input = QLineEdit()
        self.search_type = QComboBox()
        self.search_type.addItems(["شخص", "هاتف", "منظمة", "نطاق"])
        self.deep_scan = QCheckBox("بحث عميق (Deep Scan)")
        self.language_selector = QComboBox()
        self.language_selector.addItems(["العربية", "English"])
        searchLayout.addRow("الهدف:", self.query_input)
        searchLayout.addRow("نوع البحث:", self.search_type)
        searchLayout.addRow("اللغة:", self.language_selector)
        searchLayout.addRow(self.deep_scan)
        searchGroup.setLayout(searchLayout)

        filterGroup = QGroupBox("إعدادات متقدمة")
        filterLayout = QHBoxLayout()
        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("أدخل نص الفلتر...")
        filter_btn = QPushButton("تطبيق")
        filter_btn.clicked.connect(self.apply_filter)
        self.dark_mode_toggle = QCheckBox("الوضع الليلي")
        self.dark_mode_toggle.setChecked(self.settings.get("dark_mode"))
        self.dark_mode_toggle.stateChanged.connect(self.toggle_dark_mode)
        filterLayout.addWidget(QLabel("فلتر النتائج:"))
        filterLayout.addWidget(self.filter_input)
        filterLayout.addWidget(filter_btn)
        filterLayout.addWidget(self.dark_mode_toggle)
        filterGroup.setLayout(filterLayout)

        searchButton = QPushButton("بدء البحث الاستخباراتي")
        searchButton.setFont(QFont("Arial", 12, QFont.Bold))
        searchButton.clicked.connect(lambda: asyncio.create_task(self.start_search()))
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)

        controlLayout.addWidget(searchGroup)
        controlLayout.addWidget(filterGroup)
        controlLayout.addWidget(searchButton)
        controlLayout.addWidget(self.progress_bar)
        controlLayout.addStretch()
        controlPanel.setLayout(controlLayout)

        resultPanel = QWidget()
        resultLayout = QVBoxLayout()

        self.tabs = QTabWidget()

        # تبويب "نتائج عامة"
        self.results_tab = QWidget()
        resultsLayout = QVBoxLayout()
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        resultsLayout.addWidget(self.results_text)
        self.results_tab.setLayout(resultsLayout)
        self.tabs.addTab(self.results_tab, "نتائج عامة")

        # تبويب "روابط قابلة للفتح"
        self.clickable_results_widget = QWidget()
        self.clickable_results_layout = QVBoxLayout()
        self.clickable_results_widget.setLayout(self.clickable_results_layout)
        self.tabs.addTab(self.clickable_results_widget, "روابط قابلة للفتح")

        # تبويب "الصور"
        self.images_tab = QWidget()
        imagesLayout = QVBoxLayout()
        self.images_scroll = QScrollArea()
        self.images_container = QWidget()
        self.images_layout = QGridLayout()
        self.images_container.setLayout(self.images_layout)
        self.images_scroll.setWidgetResizable(True)
        self.images_scroll.setWidget(self.images_container)
        imagesLayout.addWidget(self.images_scroll)
        self.images_tab.setLayout(imagesLayout)
        self.tabs.addTab(self.images_tab, "الصور")

        # تبويب "عبارات مرتبطة"
        self.related_tab = QWidget()
        relatedLayout = QVBoxLayout()
        self.related_text = QTextEdit()
        self.related_text.setReadOnly(True)
        relatedLayout.addWidget(self.related_text)
        self.related_tab.setLayout(relatedLayout)
        self.tabs.addTab(self.related_tab, "عبارات مرتبطة")

        # تبويب "تحليل النتائج"
        self.analysis_tab = QWidget()
        analysisLayout = QVBoxLayout()
        self.analysis_view = QTextEdit()
        self.analysis_view.setReadOnly(True)
        analysisLayout.addWidget(self.analysis_view)
        self.analysis_tab.setLayout(analysisLayout)
        self.tabs.addTab(self.analysis_tab, "تحليل النتائج")

        # تبويب "أرقام الهواتف"
        self.phone_numbers_tab = QWidget()
        phoneLayout = QVBoxLayout()
        self.phone_numbers_text = QTextEdit()
        self.phone_numbers_text.setReadOnly(True)
        phoneLayout.addWidget(self.phone_numbers_text)
        self.phone_numbers_tab.setLayout(phoneLayout)
        self.tabs.addTab(self.phone_numbers_tab, "أرقام الهواتف")

        # تبويب "نتائج الشبكة"
        self.network_tab = QWidget()
        networkLayout = QVBoxLayout()
        self.network_text = QTextEdit()
        self.network_text.setReadOnly(True)
        networkLayout.addWidget(self.network_text)
        self.network_tab.setLayout(networkLayout)
        self.tabs.addTab(self.network_tab, "نتائج الشبكة")

        # تبويب "OSINT Framework"
        self.osintframework_tab = QWidget()
        osintframeworkLayout = QVBoxLayout()
        self.osintframework_scroll = QScrollArea()
        self.osintframework_scroll.setWidgetResizable(True)
        self.osintframework_container = QWidget()
        self.osintframework_layout = QGridLayout()
        self.osintframework_container.setLayout(self.osintframework_layout)
        self.osintframework_scroll.setWidget(self.osintframework_container)
        osintframeworkLayout.addWidget(self.osintframework_scroll)
        self.osintframework_tab.setLayout(osintframeworkLayout)
        self.tabs.addTab(self.osintframework_tab, "osintframework")

        dashboardGroup = QGroupBox("لوحة التحكم الرسومية")
        dashboardLayout = QVBoxLayout()
        import pyqtgraph as pg
        self.dashboard = pg.PlotWidget(title="Dashboard - تحليل المخاطر")
        self.dashboard.plot([], [], pen='g', symbol='o')
        dashboardLayout.addWidget(self.dashboard)
        dashboardGroup.setLayout(dashboardLayout)

        resultLayout.addWidget(self.tabs)
        resultLayout.addWidget(dashboardGroup)
        resultPanel.setLayout(resultLayout)

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(controlPanel)
        splitter.addWidget(resultPanel)
        splitter.setSizes([300, 1300])

        mainLayout = QVBoxLayout()
        mainLayout.addWidget(splitter)
        centralWidget = QWidget()
        centralWidget.setLayout(mainLayout)
        self.setCentralWidget(centralWidget)

        self._apply_stylesheet()

    def _apply_stylesheet(self):
        dark_mode = self.settings.get("dark_mode")
        if dark_mode:
            self.setStyleSheet("""
                QMainWindow { background-color: #2E2E2E; color: #FFFFFF; }
                QGroupBox { background-color: #3C3F41; border: 2px solid #6A6A6A; border-radius: 8px; margin-top: 10px; }
                QGroupBox:title { subcontrol-origin: margin; subcontrol-position: top center; padding: 0 3px; font-size: 14pt; color: #FFFFFF; }
                QLabel, QLineEdit, QComboBox, QCheckBox, QProgressBar, QTextEdit, QPushButton { font-size: 12pt; color: #FFFFFF; }
                QPushButton { background-color: #6A6A6A; color: #FFFFFF; border-radius: 5px; padding: 5px 10px; }
                QPushButton:hover { background-color: #505050; }
                QProgressBar { border: 1px solid #6A6A6A; border-radius: 5px; text-align: center; }
                QProgressBar::chunk { background-color: #6A6A6A; }
                QTabWidget::pane { border: 2px solid #6A6A6A; border-radius: 8px; }
                QTabBar::tab { background: #3C3F41; border: 1px solid #6A6A6A; padding: 8px; border-top-left-radius: 4px; border-top-right-radius: 4px; }
                QTabBar::tab:selected { background: #6A6A6A; color: #FFFFFF; }
                QStatusBar { background-color: #3C3F41; }
            """)
        else:
            self.setStyleSheet("""
                QMainWindow { background-color: #f0f2f5; }
                QGroupBox { background-color: #ffffff; border: 2px solid #4a90e2; border-radius: 8px; margin-top: 10px; }
                QGroupBox:title { subcontrol-origin: margin; subcontrol-position: top center; padding: 0 3px; font-size: 14pt; color: #4a90e2; }
                QLabel, QLineEdit, QComboBox, QCheckBox, QProgressBar, QTextEdit, QPushButton {
                    font-size: 12pt; color: #333333;
                }
                QPushButton { background-color: #4a90e2; color: #ffffff; border-radius: 5px; padding: 5px 10px; }
                QPushButton:hover { background-color: #357ABD; }
                QProgressBar { border: 1px solid #4a90e2; border-radius: 5px; text-align: center; }
                QProgressBar::chunk { background-color: #4a90e2; }
                QTabWidget::pane { border: 2px solid #4a90e2; border-radius: 8px; }
                QTabBar::tab { background: #ffffff; border: 1px solid #4a90e2; padding: 8px; border-top-left-radius: 4px; border-top-right-radius: 4px; }
                QTabBar::tab:selected { background: #4a90e2; color: #ffffff; }
                QStatusBar { background-color: #ffffff; }
            """)

    async def start_search(self):
        query = self.query_input.text().strip()
        if not query:
            QMessageBox.warning(self, "خطأ", "الرجاء إدخال استعلام بحث")
            return
        if not self.engine:
            QMessageBox.warning(self, "خطأ", "جاري تهيئة النظام...")
            return

        self.progress_bar.setValue(0)
        results = {
            "search_engines": [],
            "social_media": [],
            "phones": [],
            "dark_web": [],
            "images": [],
            "related": [],
            "osintframework": [],
            "specialized": []
        }
        try:
            async with self.engine as engine:
                if self.settings.get("search_engines"):
                    engine_list = list(engine.Config.SEARCH_ENGINES.keys())
                    for i, eng in enumerate(engine_list, start=1):
                        partial = await engine.search_engine(eng, query)
                        results["search_engines"].extend(partial)
                        self.progress_bar.setValue(int(i * 100 / (len(engine_list)+1)))

                if self.settings.get("social_media"):
                    social_list = list(engine.Config.SOCIAL_MEDIA.keys())
                    for i, soc in enumerate(social_list, start=1):
                        partial = await engine.playwright_search(soc, query)
                        results["social_media"].extend(partial)

                if self.settings.get("data_sources"):
                    data_list = list(engine.Config.DATA_SOURCES.keys())
                    for i, ds in enumerate(data_list, start=1):
                        partial = await engine.search_data_source(ds, query)
                        results["search_engines"].extend(partial)

                specialized = await self.specialized_search(query)
                results["specialized"].extend(specialized)

                # المصادر الإضافية: Censys, FOFA, IntelligenceX
                extended_tasks = [
                    engine.search_censys(query),
                    engine.search_fofa(query),
                    engine.search_intelligencex(query)
                ]
                extended_results = await asyncio.gather(*extended_tasks)
                results["censys"] = extended_results[0]
                results["fofa"] = extended_results[1]
                results["intelligencex"] = extended_results[2]

                dark_results = await DeepWebSearcher.search_dark_web(query)
                results["dark_web"].extend(dark_results)

                images = await engine.search_images(query)
                results["images"].extend(images)

                # تغليف استدعاء البحث عن العبارات المرتبطة لحماية التطبيق إذا لم توجد الدالة
                try:
                    related = await engine.search_related(query)
                except AttributeError:
                    related = []
                results["related"].extend(related)

                osint_sites_results = await engine.search_osint_sites(query)
                results["osintframework"].extend(osint_sites_results)

                self.extract_phones(results)

                custom_results = await engine.google_custom_search(query)
                results["search_engines"].extend(custom_results)

                shodan_results = await engine.search_shodan(query)
                results["search_engines"].extend(shodan_results)

                phone_numbers = await self.search_phone_numbers(query)
                results["phones"].extend(phone_numbers)

                analysis = self.analytics.analyze(results, target_name=query)

                results = self.plugin_manager.run_plugins(results)
                self.results = results

                # عرض النتائج مع تضمين المصادر الإضافية في تبويب "نتائج عامة"
                final_dict = {
                    "محركات البحث": results["search_engines"],
                    "الشبكات الاجتماعية": results["social_media"],
                    "مصادر إضافية": {
                        "censys": results.get("censys", []),
                        "fofa": results.get("fofa", []),
                        "intelligencex": results.get("intelligencex", [])
                    },
                    "أرقام هواتف": results["phones"],
                    "دارك ويب": results["dark_web"],
                    "صور": results["images"][:5],
                    "OSINT Framework": results["osintframework"]
                }
                self.results_text.setPlainText(json.dumps(final_dict, indent=2, ensure_ascii=False))

                self.display_clickable_results(results)
                self.display_osintframework_results(results)
                self.display_phone_numbers(results["phones"])

                self.db_manager.insert_results(results)
                self.update_dashboard(analysis['risk_score'])
                self.progress_bar.setValue(100)
                self.status_bar.showMessage("تم الانتهاء من البحث", 5000)

        except Exception as e:
            self.show_error(str(e))
            logging.error(f"Search error: {e}")

    def extract_phones(self, results):
        for section, items in results.items():
            if section in ["phones", "images", "dark_web", "related", "osintframework"]:
                continue
            if isinstance(items, list):
                for item in items:
                    text = json.dumps(item, ensure_ascii=False)
                    matches = re.findall(r'\b(?:\+?(\d{1,3}))?[-. (]*(\d{3})[-. )]*(\d{3})[-. ]*(\d{4})\b', text)
                    for m in matches:
                        phone_str = "".join(m)
                        if phone_str not in results["phones"]:
                            results["phones"].append(phone_str)

    async def specialized_search(self, query):
        return []

    async def search_phone_numbers(self, query):
        country_code = "IQ"
        url = f"https://caller-id.saedhamdan.com/index.php/UserManagement/search_number?country_code={country_code}&name={query}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, verify_ssl=False, timeout=30) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        output = []
                        if data.get("result") and len(data["result"]) > 0:
                            i = 1
                            for numbers in data["result"]:
                                number = numbers.get("number", "")
                                owner_name = numbers.get("name", "")
                                cc = numbers.get("country_code", "")
                                address = numbers.get("address", "")
                                result_str = (f"{i} {{\n"
                                              f"  [-] Name : {owner_name}\n"
                                              f"  [-] Number : {number}\n"
                                              f"  [-] CountryCode : {cc}\n"
                                              f"  [-] Address : {address}\n"
                                              f"}}")
                                output.append(result_str)
                                i += 1
                        return output
                    else:
                        logging.error(f"PhoneNumbers API error: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_phone_numbers: {e}")
            return []

    async def google_custom_search(self, query):
        return await asyncio.to_thread(self._google_custom_search, query)

    def _google_custom_search(self, query):
        url = f"https://www.googleapis.com/customsearch/v1?key={self.engine.Config.GOOGLE_API_KEY}&cx={self.engine.Config.GOOGLE_CX}&q={quote(query)}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                items = data.get("items", [])
                results = []
                for item in items:
                    results.append({
                        "title": item.get("title", ""),
                        "link": item.get("link", ""),
                        "snippet": item.get("snippet", "")
                    })
                return results
            else:
                logging.error(f"Google Custom Search API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in google_custom_search: {e}")
            return []

    async def search_shodan(self, query):
        return await asyncio.to_thread(self._search_shodan, query)

    def _search_shodan(self, query):
        url = f"https://api.shodan.io/shodan/host/search?key={self.engine.Config.SHODAN_API_KEY}&query={quote(query)}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("matches", [])
                formatted = []
                for item in results:
                    formatted.append({
                        "ip_str": item.get("ip_str", ""),
                        "port": item.get("port", ""),
                        "hostnames": item.get("hostnames", []),
                        "org": item.get("org", ""),
                        "location": item.get("location", {})
                    })
                return formatted
            else:
                logging.error(f"Shodan API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_shodan: {e}")
            return []

    async def search_osint_sites(self, query):
        if not self.settings.get("osint_sites"):
            return []
        results = []
        for site in self.engine.Config.OSINT_SITES:
            results.append({"title": site, "url": f"{site}?q={query}"})
        return results

    async def search_related(self, query):
        return []

    async def search_dark_web_deep(self, query):
        tasks = [
            self.engine.search_dark_web_torch(query),
            self.engine.search_dark_web_notevil(query),
            self.engine.search_dark_web_ahmia(query),
            self.engine.search_dark_web_darksearch(query)
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = []
        for res in results:
            if isinstance(res, Exception):
                logging.error(f"Error in dark web deep search: {res}")
            else:
                merged.extend(res)
        return merged

    async def search_all_sources(self, query):
        tasks = [
            self.engine.search_engine("google", query),
            self.engine.playwright_search("twitter", query),
            self.search_dark_web_deep(query),
            self.engine.search_leaks_pastebin(query),
            self.engine.search_leaks_dehashed(query),
            self.engine.search_leaks_hibp(query) if "@" in query else asyncio.sleep(0, result=[]),
            self.engine.search_leaks_leaklooker(query),
            self.engine.search_social_leaks(query),
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = {}
        source_names = ["google", "twitter", "dark_web", "pastebin", "dehashed", "hibp", "leaklooker", "socialleaks"]
        for name, res in zip(source_names, results):
            if isinstance(res, Exception):
                logging.error(f"Error in {name}: {res}")
                merged[name] = []
            else:
                merged[name] = res
        return merged

    def display_results(self, results, analysis):
        final_dict = {
            "محركات البحث": results["search_engines"],
            "الشبكات الاجتماعية": results["social_media"],
            "مصادر إضافية": {
                "censys": results.get("censys", []),
                "fofa": results.get("fofa", []),
                "intelligencex": results.get("intelligencex", [])
            },
            "أرقام هواتف": results["phones"],
            "دارك ويب": results["dark_web"],
            "صور": results["images"][:5],
            "OSINT Framework": results["osintframework"]
        }
        self.results_text.setPlainText(json.dumps(final_dict, indent=2, ensure_ascii=False))
        self.show_images(results["images"])
        self.related_text.setPlainText("\n".join(results["related"]))

        analysis_text = [
            f"درجة المخاطر: {analysis['risk_score']}%",
            "\nالمؤشرات الأمنية (IOCs):"
        ]
        for k, v in analysis['iocs'].items():
            analysis_text.append(f" - {k}: {len(v)}")
        analysis_text.append("\nالكيانات (NER):")
        for ent in analysis.get('entities', []):
            analysis_text.append(f" - {ent[0]} ({ent[1]})")
        analysis_text.append("\nالملخص:")
        analysis_text.append(analysis.get('summary', "لا يوجد ملخص."))
        analysis_text.append("\nالتصنيف العام:")
        analysis_text.append(analysis.get('classification', "غير مصنف"))
        self.analysis_view.setPlainText("\n".join(analysis_text))

    def display_clickable_results(self, results):
        for i in reversed(range(self.clickable_results_layout.count())):
            widget = self.clickable_results_layout.takeAt(i).widget()
            if widget is not None:
                widget.deleteLater()
        for section in ["search_engines", "social_media", "dark_web", "specialized"]:
            items = results.get(section, [])
            if isinstance(items, list):
                for item in items:
                    url = item.get('link') or item.get('url')
                    if url:
                        item_widget = QWidget()
                        item_layout = QHBoxLayout()
                        title_text = item.get('title', 'بدون عنوان')
                        label = QLabel(title_text)
                        btn = QPushButton("فتح الرابط")
                        def open_url_closure(u=url):
                            self.open_url(u)
                        btn.clicked.connect(open_url_closure)
                        item_layout.addWidget(label)
                        item_layout.addWidget(btn)
                        item_widget.setLayout(item_layout)
                        self.clickable_results_layout.addWidget(item_widget)

    def display_osintframework_results(self, results):
        for i in reversed(range(self.osintframework_layout.count())):
            widgetToRemove = self.osintframework_layout.itemAt(i).widget()
            if widgetToRemove is not None:
                widgetToRemove.setParent(None)
        osint_results = results.get('osintframework', [])
        row = 0
        col = 0
        for item in osint_results:
            title = item.get('title', 'بدون عنوان')
            url = item.get('url', '')
            frame = QFrame()
            frame.setFrameShape(QFrame.StyledPanel)
            frame.setStyleSheet("background-color: #ffffff; border: 1px solid #4a90e2; border-radius: 5px; padding: 10px;")
            layout = QVBoxLayout()
            title_label = QLabel(f"<b>{title}</b>")
            link_label = QLabel(f'<a href="{url}">{url}</a>')
            link_label.setTextFormat(Qt.RichText)
            link_label.setTextInteractionFlags(Qt.TextBrowserInteraction)
            link_label.setOpenExternalLinks(True)
            layout.addWidget(title_label)
            layout.addWidget(link_label)
            frame.setLayout(layout)
            self.osintframework_layout.addWidget(frame, row, col)
            col += 1
            if col >= 2:
                col = 0
                row += 1

    def display_phone_numbers(self, phone_numbers):
        if phone_numbers:
            self.phone_numbers_text.setPlainText("\n".join(phone_numbers))
        else:
            self.phone_numbers_text.setPlainText("لا توجد نتائج لأرقام الهواتف.")

    def show_images(self, image_urls):
        for i in reversed(range(self.images_layout.count())):
            widget = self.images_layout.takeAt(i).widget()
            if widget is not None:
                widget.deleteLater()
        row = col = 0
        max_cols = 3
        for url in image_urls:
            label = QLabel()
            label.setFixedSize(200, 200)
            label.setScaledContents(True)
            asyncio.create_task(self.set_image(label, url))
            self.images_layout.addWidget(label, row, col)
            col += 1
            if col >= max_cols:
                col = 0
                row += 1

    async def set_image(self, label, url):
        data = await self.download_image(url)
        if data:
            pixmap = QPixmap()
            pixmap.loadFromData(data)
            label.setPixmap(pixmap)
        else:
            label.setText("No Image")

    async def download_image(self, url):
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as resp:
                    if resp.status == 200:
                        return await resp.read()
        except Exception as e:
            logging.error(f"Error downloading image {url}: {e}")
        return None

    def update_dashboard(self, risk_score):
        self.dashboard.clear()
        x = [1, 2, 3, 4, 5]
        y = [risk_score * random.uniform(0.8, 1.2) for _ in x]
        self.dashboard.plot(x, y, pen='g', symbol='o')

    def apply_filter(self):
        filter_text = self.filter_input.text().strip().lower()
        if not filter_text:
            return
        try:
            data = json.loads(self.results_text.toPlainText())
            filtered = {}
            for section, items in data.items():
                text_section = json.dumps(items, ensure_ascii=False).lower()
                if filter_text in text_section:
                    filtered[section] = items
            self.results_text.setPlainText(json.dumps(filtered, indent=2, ensure_ascii=False))
        except Exception as e:
            QMessageBox.warning(self, "تنبيه", "حدث خطأ أثناء تطبيق الفلتر")

    def toggle_dark_mode(self, state):
        self.settings.set("dark_mode", bool(state))
        self._apply_stylesheet()

    def export_results_json(self):
        if not self.results:
            QMessageBox.warning(self, "تنبيه", "لا توجد نتائج لتصديرها")
            return
        filename, _ = QFileDialog.getSaveFileName(self, "تصدير النتائج", "", "JSON Files (*.json)")
        if filename:
            try:
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(self.results, f, ensure_ascii=False, indent=2)
                QMessageBox.information(self, "نجاح", "تم تصدير النتائج بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل تصدير النتائج:\n{str(e)}")
    
    def export_results_csv(self):
        if not self.results:
            QMessageBox.warning(self, "تنبيه", "لا توجد نتائج لتصديرها")
            return
        filename, _ = QFileDialog.getSaveFileName(self, "تصدير النتائج", "", "CSV Files (*.csv)")
        if filename:
            try:
                with open(filename, "w", newline='', encoding="utf-8") as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(["المصدر", "البيانات"])
                    for source, data in self.results.items():
                        writer.writerow([source, json.dumps(data, ensure_ascii=False)])
                QMessageBox.information(self, "نجاح", "تم تصدير النتائج بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل تصدير النتائج:\n{str(e)}")
    
    def export_results_pdf(self):
        if not self.results:
            QMessageBox.warning(self, "تنبيه", "لا توجد نتائج لتصديرها")
            return
        exporter = PDFExporter()
        filename, _ = QFileDialog.getSaveFileName(self, "تصدير النتائج", "", "PDF Files (*.pdf)")
        if filename:
            try:
                exporter.export(self.results, filename)
                QMessageBox.information(self, "نجاح", "تم تصدير النتائج بنجاح")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"فشل تصدير النتائج:\n{str(e)}")

    def start_voice_search(self):
        if self.settings.get("enable_voice"):
            recognized_text = VoiceInterface.listen_and_recognize()
            self.query_input.setText(recognized_text)
            self.status_bar.showMessage("تم التعرف على الصوت: " + recognized_text, 5000)
        else:
            QMessageBox.warning(self, "تنبيه", "الخاصية معطلة أو المكتبة غير متوفرة.")

    def log_to_blockchain(self):
        result = BlockchainLogger.log_result(self.results)
        self.status_bar.showMessage(result, 5000)
    
    def send_to_graph(self):
        result = GraphAnalyzer.send_to_neo4j(self.results)
        self.status_bar.showMessage(result, 5000)
    
    def handle_realtime_update(self, update):
        self.status_bar.showMessage(f"تحديث حي: {update['time']} - {update['update']}", 5000)
    
    def show_error(self, error):
        QMessageBox.critical(self, "خطأ", f"فشل في البحث:\n{error}")

    def show_settings_dialog(self):
        dialog = SettingsDialog(self.settings, self)
        dialog.exec_()
        self._apply_log_level()

    # الإجراءات الجديدة:
    def ai_analysis_action(self):
        if not self.results:
            QMessageBox.information(self, "تنبيه", "لا توجد نتائج لتحليلها.")
            return
        data_summary = self.build_data_summary(self.results)
        target_name = self.query_input.text().strip()
        analysis_text = self.ai_analyzer.analyze_data(data_summary, target_name)
        self.analysis_view.append("\n--- التحليل بالذكاء الاصطناعي ---\n" + analysis_text)

    def build_data_summary(self, results):
        lines = []
        for section, items in results.items():
            if isinstance(items, list):
                for it in items:
                    title = it.get("title") or it.get("url") or ""
                    lines.append(title)
        return "\n".join(lines)

    def build_network_graph(self):
        G = self.network_analyzer.build_graph(self.query_input.text(), self.results)
        out_path = self.network_analyzer.draw_graph(G, filename="network.png")
        if out_path:
            self.analysis_view.append(f"\n[مخطط العلاقات محفوظ في: {out_path}]")

    def send_report_action(self):
        report_text = self.build_data_summary(self.results)
        msg = self.report_sender.send_email(
            report_text,
            sender_email="your_email@gmail.com",
            sender_password="APP_PASSWORD",
            receiver_email="target@example.com"
        )
        self.status_bar.showMessage(msg, 5000)

    def open_url(self, url):
        try:
            webbrowser.get("chrome").open(url)
        except Exception:
            webbrowser.open(url)

    def open_phone_numbers_tab(self):
        asyncio.create_task(self.update_phone_numbers_tab())
        index = self.tabs.indexOf(self.phone_numbers_tab)
        if index != -1:
            self.tabs.setCurrentIndex(index)

    async def update_phone_numbers_tab(self):
        query = self.query_input.text().strip()
        if not query:
            QMessageBox.warning(self, "تنبيه", "الرجاء إدخال استعلام بحث للحصول على أرقام الهواتف.")
            return
        phone_numbers = await self.search_phone_numbers(query)
        self.display_phone_numbers(phone_numbers)

    def search_network_osint(self):
        target = self.query_input.text().strip()
        if not target:
            QMessageBox.warning(self, "تنبيه", "الرجاء إدخال اسم الهدف")
            return
        self.network_text.clear()
        self.network_text.append("جاري البحث باستخدام أدوات OSINT الشبكية...\n")
        asyncio.create_task(self._run_network_osint(target))
        index = self.tabs.indexOf(self.network_tab)
        if index != -1:
            self.tabs.setCurrentIndex(index)

    async def _run_network_osint(self, target):
        from .network_osint import run_all_network_osint
        results = await asyncio.to_thread(run_all_network_osint, target)
        output = ""
        for tool, res in results.items():
            output += f"--- نتائج {tool} ---\n{res}\n\n"
        self.network_text.setPlainText(output)

    # إجراء البحث العكسي عن صورة:
    def open_reverse_image_search_dialog(self):
        dialog = ReverseImageSearchDialog(self)
        dialog.exec_()

    # نهاية الإجراءات الجديدة:

    async def google_custom_search(self, query):
        return await asyncio.to_thread(self._google_custom_search, query)

    def _google_custom_search(self, query):
        url = f"https://www.googleapis.com/customsearch/v1?key={self.engine.Config.GOOGLE_API_KEY}&cx={self.engine.Config.GOOGLE_CX}&q={quote(query)}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                items = data.get("items", [])
                results = []
                for item in items:
                    results.append({
                        "title": item.get("title", ""),
                        "link": item.get("link", ""),
                        "snippet": item.get("snippet", "")
                    })
                return results
            else:
                logging.error(f"Google Custom Search API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in google_custom_search: {e}")
            return []

    async def search_shodan(self, query):
        return await asyncio.to_thread(self._search_shodan, query)

    def _search_shodan(self, query):
        url = f"https://api.shodan.io/shodan/host/search?key={self.engine.Config.SHODAN_API_KEY}&query={quote(query)}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("matches", [])
                formatted = []
                for item in results:
                    formatted.append({
                        "ip_str": item.get("ip_str", ""),
                        "port": item.get("port", ""),
                        "hostnames": item.get("hostnames", []),
                        "org": item.get("org", ""),
                        "location": item.get("location", {})
                    })
                return formatted
            else:
                logging.error(f"Shodan API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_shodan: {e}")
            return []

    async def search_osint_sites(self, query):
        if not self.settings.get("osint_sites"):
            return []
        results = []
        for site in self.engine.Config.OSINT_SITES:
            results.append({"title": site, "url": f"{site}?q={query}"})
        return results

    async def search_related(self, query):
        return []

    async def search_dark_web_deep(self, query):
        tasks = [
            self.engine.search_dark_web_torch(query),
            self.engine.search_dark_web_notevil(query),
            self.engine.search_dark_web_ahmia(query),
            self.engine.search_dark_web_darksearch(query)
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = []
        for res in results:
            if isinstance(res, Exception):
                logging.error(f"Error in dark web deep search: {res}")
            else:
                merged.extend(res)
        return merged

    async def search_all_sources(self, query):
        tasks = [
            self.engine.search_engine("google", query),
            self.engine.playwright_search("twitter", query),
            self.search_dark_web_deep(query),
            self.engine.search_leaks_pastebin(query),
            self.engine.search_leaks_dehashed(query),
            self.engine.search_leaks_hibp(query) if "@" in query else asyncio.sleep(0, result=[]),
            self.engine.search_leaks_leaklooker(query),
            self.engine.search_social_leaks(query),
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = {}
        source_names = ["google", "twitter", "dark_web", "pastebin", "dehashed", "hibp", "leaklooker", "socialleaks"]
        for name, res in zip(source_names, results):
            if isinstance(res, Exception):
                logging.error(f"Error in {name}: {res}")
                merged[name] = []
            else:
                merged[name] = res
        return merged

class ReverseImageSearchDialog(QDialog):
    def __init__(self, parent=None):
        super(ReverseImageSearchDialog, self).__init__(parent)
        self.setWindowTitle("بحث عكسي عن صورة")
        self.resize(700, 500)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        self.image_path_input = QLineEdit()
        browse_btn = QPushButton("اختر صورة")
        browse_btn.clicked.connect(self.browse_image)
        h_layout = QHBoxLayout()
        h_layout.addWidget(self.image_path_input)
        h_layout.addWidget(browse_btn)
        layout.addLayout(h_layout)
        search_btn = QPushButton("بحث")
        search_btn.clicked.connect(self.perform_reverse_search)
        layout.addWidget(search_btn)
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        layout.addWidget(self.results_text)
        self.setLayout(layout)

    def browse_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "اختر صورة", "", "Images (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            self.image_path_input.setText(file_path)

    def perform_reverse_search(self):
        file_path = self.image_path_input.text().strip()
        if not file_path or not os.path.exists(file_path):
            QMessageBox.warning(self, "تنبيه", "يرجى اختيار صورة صالحة.")
            return
        self.results_text.setPlainText("جاري البحث... يرجى الانتظار.")
        asyncio.create_task(self.async_reverse_search(file_path))

    async def async_reverse_search(self, file_path):
        results = await reverse_image_search(file_path)
        if results:
            self.results_text.setPlainText("\n".join(results))
        else:
            self.results_text.setPlainText("لم يتم الحصول على نتائج للبحث العكسي.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CyberHunterUI()
    window.show()
    sys.exit(qasync.QEventLoop(app).run_forever())
