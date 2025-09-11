# real_time_monitor.py
import asyncio
import random
from datetime import datetime

class RealTimeMonitor:
    """
    مراقبة حية (قد تستخدم APIs أو WebSockets لالتقاط تحديثات مستمرة).
    """
    def __init__(self, update_callback):
        self.update_callback = update_callback
        self.running = False

    async def start_monitoring(self):
        self.running = True
        while self.running:
            await asyncio.sleep(5)
            update = {
                "time": datetime.now().strftime("%H:%M:%S"),
                "update": random.choice(["ارتفاع المخاطر", "ظهور مؤشر جديد"])
            }
            self.update_callback(update)

    def stop_monitoring(self):
        self.running = False
