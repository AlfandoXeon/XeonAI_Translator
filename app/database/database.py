import sqlite3
from pathlib import Path
from threading import RLock

class DatabaseManager:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self._lock = RLock()
        self._connection = None

    def connect(self):
        with self._lock:
            if self._connection is None:
                self._connection = sqlite3.connect(self.db_path, check_same_thread=False)
                self._connection.row_factory = sqlite3.Row
                self._connection.execute("PRAGMA journal_mode=WAL")
                self._connection.execute("PRAGMA synchronous=NORMAL")
                self._initialize()
        return self._connection

    def _initialize(self):
        self._connection.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_language TEXT NOT NULL,
                target_language TEXT NOT NULL,
                source_code TEXT NOT NULL,
                target_code TEXT NOT NULL,
                source_text TEXT NOT NULL,
                translated_text TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self._connection.execute("CREATE INDEX IF NOT EXISTS idx_history_created_at ON history(created_at DESC)")
        self._connection.execute("CREATE INDEX IF NOT EXISTS idx_history_languages ON history(source_code, target_code)")
        self._connection.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        try:
            from datetime import datetime
            now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self._connection.execute("UPDATE history SET created_at = ? WHERE created_at > ?", (now_str, now_str))
        except Exception:
            pass
        self._connection.commit()

    def execute(self, query, params=(), fetch=False, many=False):
        with self._lock:
            conn = self.connect()
            cursor = conn.cursor()
            if many:
                cursor.executemany(query, params)
            else:
                cursor.execute(query, params)
            rows = cursor.fetchall() if fetch else None
            conn.commit()
            return rows

    def close(self):
        with self._lock:
            if self._connection is not None:
                self._connection.commit()
                self._connection.close()
                self._connection = None
