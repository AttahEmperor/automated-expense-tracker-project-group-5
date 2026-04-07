import sqlite3

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect("expenses.db", check_same_thread=False)
        self.cursor = self.conn.cursor()