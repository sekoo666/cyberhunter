# voice_interface.py
import logging

try:
    import speech_recognition as sr
except Exception as e:
    sr = None

class VoiceInterface:
    """
    واجهة بسيطة للتعرف على الصوت.
    """
    @staticmethod
    def listen_and_recognize():
        if sr is None:
            return "مكتبة التعرف على الصوت غير متوفرة."
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("استمع... تحدث الآن")
            audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language="ar-EG")
            return text
        except Exception as e:
            logging.error(f"Voice recognition error: {e}")
            return "لم يتم التعرف على الصوت."
