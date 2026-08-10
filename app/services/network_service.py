import time
import requests
from ..utils.constants import COLORS


class NetworkService:
    """Service to measure real-time connection latency (ping) to Google Translate."""
    ENDPOINT = "https://translate.google.com"

    def __init__(self, timeout=2.0):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "XeonAI-Translator/2.0"})

    def check_ping(self):
        start = time.perf_counter()
        try:
            response = self.session.head(self.ENDPOINT, timeout=self.timeout)
            elapsed = (time.perf_counter() - start) * 1000  # in milliseconds
            ping = round(elapsed)

            if response.status_code < 400:
                if ping < 150:
                    return f"{ping} ms", COLORS["success"]
                elif ping < 350:
                    return f"{ping} ms", COLORS["warning"]
                else:
                    return f"{ping} ms", COLORS["danger"]
            else:
                return "Offline", COLORS["danger"]
        except Exception:
            return "Offline", COLORS["danger"]

    def close(self):
        try:
            self.session.close()
        except Exception:
            pass
