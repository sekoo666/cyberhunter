# ai_enhancer.py

try:
    from transformers import pipeline
    summarizer = pipeline("summarization")
    classifier = pipeline("text-classification")
except Exception:
    summarizer = None
    classifier = None

class AIEnhancer:
    @staticmethod
    def contextual_analysis(text):
        text = text[:1000] if len(text) > 1000 else text
        if summarizer:
            summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
            return summary[0]['summary_text']
        return "تحليل السياق غير متوفر."

    @staticmethod
    def classify_result(text):
        text = text[:512] if len(text) > 512 else text
        if classifier:
            result = classifier(text)
            return result[0]['label']
        return "غير مصنف"

    @staticmethod
    def summarize_text(text):
        text = text[:1000] if len(text) > 1000 else text
        if summarizer:
            summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
            return summary[0]['summary_text']
        return "لا يوجد ملخص."
