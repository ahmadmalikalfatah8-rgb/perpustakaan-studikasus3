import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self, config):
        self.config = config
        self.conn = None

    def connect(self):
        try:
            self.conn = mysql.connector.connect(**self.config)
            return True
        except Error as e:
            print(f"[ERROR] Gagal terhubung ke database: {e}")
            return False

    def execute(self, sql, params=None):
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, params or ())
            self.conn.commit()
            return cursor.rowcount
        except Error as e:
            self.conn.rollback()
            print(f"[ERROR] Query gagal: {e}")
            return None
        finally:
            cursor.close()

    def fetch_one(self, sql, params=None):
        cursor = self.conn.cursor(dictionary=True)
        try:
            cursor.execute(sql, params or ())
            return cursor.fetchone()
        except Error as e:
            print(f"[ERROR] Query gagal: {e}")
            return None
        finally:
            cursor.close()

    def fetch_all(self, sql, params=None):
        cursor = self.conn.cursor(dictionary=True)
        try:
            cursor.execute(sql, params or ())
            return cursor.fetchall()
        except Error as e:
            print(f"[ERROR] Query gagal: {e}")
            return []
        finally:
            cursor.close()

    def close(self):
        if self.conn and self.conn.is_connected():
            self.conn.close()
