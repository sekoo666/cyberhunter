# advanced_analytics.py
import json
import re
try:
    import spacy
    nlp = spacy.load("en_core_web_sm")
except Exception:
    nlp = None

class AdvancedAnalytics:
    def __init__(self):
        self.ioc_patterns = {
            'ipv4': r'\b(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b',
            'domain': r'\b(?:[a-z0-9]+(?:-[a-z0-9]+)*\.)+[a-z]{2,}\b',
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
            'phone': r'\b(?:\+?(\d{1,3}))?[-. (]*(\d{3})[-. )]*(\d{3})[-. ]*(\d{4})\b',
            'md5': r'\b[a-fA-F0-9]{32}\b',
            'sha1': r'\b[a-fA-F0-9]{40}\b',
            'url': r'https?://[^\s]+'
        }

    def extract_iocs(self, data):
        text = json.dumps(data).lower()
        return {k: list(set(re.findall(v, text))) for k, v in self.ioc_patterns.items()}

    def calculate_risk(self, data):
        score = 0
        iocs = self.extract_iocs(data)
        for k, v in iocs.items():
            score += len(v) * 5
        return min(score, 100)

    def rank_results(self, results):
        ranked = {}
        for source, data in results.items():
            if isinstance(data, list):
                ranked[source] = sorted(data, key=lambda x: len(json.dumps(x)), reverse=True)
            else:
                ranked[source] = data
        return ranked

    def extract_entities(self, data):
        text = json.dumps(data)
        if nlp:
            doc = nlp(text)
            return [(ent.text, ent.label_) for ent in doc.ents]
        return []

    def assign_reliability(self, results):
        for source, items in results.items():
            if not isinstance(items, list):
                continue
            for item in items:
                if not isinstance(item, dict):
                    continue
                url = item.get('url') or item.get('link')
                if url:
                    item['reliability'] = self.check_domain_reliability(url)

    def check_domain_reliability(self, url):
        if any(ext in url for ext in [".gov", ".edu", ".mil"]):
            return "عالي"
        return "متوسط"

    def analyze(self, results, target_name=None):
        analysis = {
            'iocs': self.extract_iocs(results),
            'risk_score': self.calculate_risk(results),
            'entities': self.extract_entities(results)
        }
        self.assign_reliability(results)
        ranked = self.rank_results(results)
        analysis['ranked'] = ranked
        return analysis

class AdvancedAnalyticsExtended(AdvancedAnalytics):
    def analyze(self, results, target_name=None):
        # استدعاء تحليل الفئة الأم والذي سيضمن تنفيذ assign_reliability
        analysis = super().analyze(results, target_name)
        full_text = json.dumps(results, ensure_ascii=False)
        truncated_text = full_text[:512] if len(full_text) > 512 else full_text
        # يمكنك هنا استدعاء دوال تلخيص وتصنيف من AIEnhancer إذا كانت متوفرة
        # على سبيل المثال:
        # analysis['summary'] = AIEnhancer.summarize_text(truncated_text)
        # analysis['classification'] = AIEnhancer.classify_result(truncated_text)
        analysis['summary'] = "ملخص افتراضي"
        analysis['classification'] = "تصنيف افتراضي"
        return analysis
