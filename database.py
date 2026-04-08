import sqlite3
# Import SQLite module for database operations

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect("expenses.db", check_same_thread=False)
        self.cursor = self.conn.cursor()
class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect("expenses.db", check_same_thread=False)
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vendor TEXT,
            amount REAL,
            category TEXT
        )
        """)
        self.conn.commit()

    def insert(self, vendor, amount, category):
        self.cursor.execute(
            "INSERT INTO expenses (vendor, amount, category) VALUES (?, ?, ?)",
            (vendor, amount, category)
## this was done by Me


        )
        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM expenses")
        return self.cursor.fetchall()

    def clear(self):
        self.cursor.execute("DELETE FROM expenses")
        self.conn.commit()