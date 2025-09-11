# database_manager.py
import sqlite3
import json

class DatabaseManager:
    """
    إدارة SQLite لتخزين النتائج.
    """
    def __init__(self, db_path="results.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.create_table()
    
    def create_table(self):
        query = """CREATE TABLE IF NOT EXISTS results (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        source TEXT,
                        data TEXT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                   )"""
        self.conn.execute(query)
        self.conn.commit()
    
    def insert_results(self, results):
        for source, data in results.items():
            query = "INSERT INTO results (source, data) VALUES (?, ?)"
            self.conn.execute(query, (source, json.dumps(data, ensure_ascii=False)))
        self.conn.commit()
    
    def close(self):
        self.conn.close()
