# ai_analyzer.py

import openai
import logging
import os


class AIAnalyzer:
    def __init__(self, api_key=None, language="ar"):
        # استخدم متغير بيئة إذا ما تم تمرير مفتاح
        if api_key:
            self.api_key = api_key
        else:
            self.api_key = os.getenv("OPENAI_API_KEY")

        if self.api_key:
            openai.api_key = self.api_key
        else:
            logging.warning("No OpenAI API key provided. AI analysis will be disabled.")

        self.language = language

    def analyze_data(self, data_summary, target_name):
        if not self.api_key:
            return "لم يتم تفعيل التحليل بالذكاء الاصطناعي (لا يوجد مفتاح API)."

        prompt = self._build_prompt(data_summary, target_name)
        try:
            response = openai.Completion.create(
                engine="text-davinci-003",
                prompt=prompt,
                max_tokens=500,
                temperature=0.7,
                n=1
            )
            analysis_text = response.choices[0].text.strip()
            return analysis_text
        except Exception as e:
            logging.error(f"AI Analysis error: {e}")
            return f"حدث خطأ أثناء التحليل بالذكاء الاصطناعي: {e}"

    def _build_prompt(self, data_summary, target_name):
        if self.language == "en":
            return (
                f"Analyze the following OSINT data about the target '{target_name}'. "
                "Provide key insights and potential next steps:\n"
                f"{data_summary}\n"
                "Answer in English."
            )
        else:
            return (
                f"حلل المعلومات التالية المرتبطة بالهدف '{target_name}' واستنتج أهم الاستنتاجات المفيدة "
                "والخطوات التالية الممكنة:\n"
                f"{data_summary}\n"
                "أجب باللغة العربية."
            )
