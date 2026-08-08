from datetime import datetime
from . import __init__  # keep package import explicit

class HistoryModel:
    def __init__(self, db, max_records=10000):
        self.db = db
        self.max_records = max_records

    def save(self, source_language, target_language, source_code, target_code, source_text, translated_text):
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.db.execute("""
            INSERT INTO history (source_language, target_language, source_code, target_code, source_text, translated_text, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (source_language, target_language, source_code, target_code, source_text, translated_text, created_at))
        self._trim()

    def _trim(self):
        self.db.execute("""
            DELETE FROM history
            WHERE id NOT IN (SELECT id FROM history ORDER BY created_at DESC, id DESC LIMIT ?)
        """, (self.max_records,))

    def _order_clause(self, sort_by):
        mapping = {
            "newest": "created_at DESC, id DESC",
            "oldest": "created_at ASC, id ASC",
            "source": "source_language ASC, created_at DESC, id DESC",
            "target": "target_language ASC, created_at DESC, id DESC",
        }
        return mapping.get(sort_by, "created_at DESC, id DESC")

    def get_all(self, limit=500, sort_by="newest"):
        order = self._order_clause(sort_by)
        return self.db.execute(f"SELECT * FROM history ORDER BY {order} LIMIT ?", (limit,), fetch=True)

    def search(self, query, limit=500, sort_by="newest"):
        q = f"%{query}%"
        order = self._order_clause(sort_by)
        return self.db.execute(f"""
            SELECT * FROM history
            WHERE source_text LIKE ? OR translated_text LIKE ? OR source_language LIKE ? OR target_language LIKE ?
            ORDER BY {order} LIMIT ?
        """, (q, q, q, q, limit), fetch=True)

    def get(self, history_id):
        rows = self.db.execute("SELECT * FROM history WHERE id = ?", (history_id,), fetch=True)
        return rows[0] if rows else None

    def delete(self, history_id):
        self.db.execute("DELETE FROM history WHERE id = ?", (history_id,))

    def clear_all(self):
        self.db.execute("DELETE FROM history")
