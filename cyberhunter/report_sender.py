# report_sender.py

import smtplib
from email.mime.text import MIMEText
import requests
import logging

class ReportSender:
    """
    إرسال التقارير بالبريد الإلكتروني أو Telegram.
    """

    def send_email(self, report_text, sender_email, sender_password, receiver_email, smtp_server="smtp.gmail.com", smtp_port=465):
        msg = MIMEText(report_text, _charset="UTF-8")
        msg["Subject"] = "OSINT Report"
        msg["From"] = sender_email
        msg["To"] = receiver_email

        try:
            with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
                server.login(sender_email, sender_password)
                server.send_message(msg)
            return "تم إرسال التقرير عبر البريد الإلكتروني بنجاح"
        except Exception as e:
            logging.error(f"Email sending failed: {e}")
            return f"فشل إرسال البريد: {e}"

    def send_telegram(self, report_text, bot_token, chat_id):
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        data = {
            "chat_id": chat_id,
            "text": report_text
        }
        try:
            resp = requests.post(url, data=data)
            if resp.status_code == 200:
                return "تم إرسال التقرير عبر Telegram بنجاح"
            else:
                return f"فشل إرسال Telegram، الرمز: {resp.status_code}"
        except Exception as e:
            logging.error(f"Telegram sending failed: {e}")
            return f"خطأ في إرسال Telegram: {e}"
