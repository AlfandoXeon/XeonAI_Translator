class SettingsModel:
    """Manages persistent key-value configuration in SQLite database."""
    def __init__(self, db):
        self.db = db

    def get(self, key: str, default=None) -> str:
        rows = self.db.execute("SELECT value FROM settings WHERE key = ?", (key,), fetch=True)
        if rows and len(rows) > 0:
            return rows[0]["value"]
        return default

    def set(self, key: str, value: str):
        self.db.execute("""
            INSERT INTO settings (key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
        """, (key, value))
