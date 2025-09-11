# settings_dialog.py
from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QLineEdit,
    QComboBox, QCheckBox, QPushButton, QMessageBox
)
from PyQt5.QtCore import Qt

class SettingsDialog(QDialog):
    """
    نافذة بسيطة تتيح للمستخدم تعديل بعض الإعدادات مثل مستوى الـLogging.
    """
    def __init__(self, settings, parent=None):
        super().__init__(parent)
        self.settings = settings
        self.setWindowTitle("إعدادات التطبيق")
        self.resize(400, 300)

        layout = QVBoxLayout()

        # مثال على بعض الإعدادات
        form_layout = QFormLayout()
        self.log_level_combo = QComboBox()
        self.log_level_combo.addItems(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"])
        self.log_level_combo.setCurrentText(self.settings.get("log_level"))
        
        self.max_tasks_input = QLineEdit(str(self.settings.get("max_concurrent_tasks")))
        self.cache_ttl_input = QLineEdit(str(self.settings.get("cache_ttl")))

        self.enable_ai_sum_checkbox = QCheckBox("تفعيل التلخيص بالذكاء الاصطناعي")
        self.enable_ai_sum_checkbox.setChecked(self.settings.get("enable_ai_summarizer"))

        self.enable_ai_cls_checkbox = QCheckBox("تفعيل التصنيف بالذكاء الاصطناعي")
        self.enable_ai_cls_checkbox.setChecked(self.settings.get("enable_ai_classifier"))

        form_layout.addRow("مستوى التسجيل (Logging)", self.log_level_combo)
        form_layout.addRow("أقصى عدد مهام متزامنة", self.max_tasks_input)
        form_layout.addRow("مدة صلاحية الكاش (ثواني)", self.cache_ttl_input)
        form_layout.addRow(self.enable_ai_sum_checkbox)
        form_layout.addRow(self.enable_ai_cls_checkbox)

        layout.addLayout(form_layout)

        # زر الحفظ
        save_btn = QPushButton("حفظ")
        save_btn.clicked.connect(self.save_settings)
        layout.addWidget(save_btn, alignment=Qt.AlignRight)

        self.setLayout(layout)

    def save_settings(self):
        self.settings.set("log_level", self.log_level_combo.currentText())
        self.settings.set("max_concurrent_tasks", int(self.max_tasks_input.text()))
        self.settings.set("cache_ttl", int(self.cache_ttl_input.text()))
        self.settings.set("enable_ai_summarizer", self.enable_ai_sum_checkbox.isChecked())
        self.settings.set("enable_ai_classifier", self.enable_ai_cls_checkbox.isChecked())
        QMessageBox.information(self, "تم", "تم حفظ الإعدادات. قد تحتاج لإعادة تشغيل التطبيق لتطبيق بعضها.")
        self.close()
