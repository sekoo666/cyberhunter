# pdf_exporter.py
import json
from fpdf import FPDF

class PDFExporter:
    """
    تصدير النتائج كملف PDF باستخدام fpdf.
    """
    def __init__(self):
        self.pdf = FPDF()
    
    def export(self, results, filename="results.pdf"):
        self.pdf.add_page()
        self.pdf.set_font("Arial", size=12)
        for source, data in results.items():
            self.pdf.cell(200, 10, txt=f"Source: {source}", ln=True)
            self.pdf.multi_cell(0, 10, txt=json.dumps(data, indent=2, ensure_ascii=False))
            self.pdf.ln()
        self.pdf.output(filename)
