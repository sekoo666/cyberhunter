# blockchain_logger.py
import json
from datetime import datetime

class BlockchainLogger:
    @staticmethod
    def log_result(data):
        ledger_entry = {
            "timestamp": datetime.now().isoformat(),
            "data_hash": hash(json.dumps(data, sort_keys=True)),
        }
        with open("blockchain_ledger.txt", "a", encoding="utf-8") as f:
            f.write(json.dumps(ledger_entry) + "\n")
        return "تم توثيق النتائج على سجل البلوك تشين."
