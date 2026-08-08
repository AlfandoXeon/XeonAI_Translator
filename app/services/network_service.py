import time
import requests
from ..utils.constants import COLORS

class NetworkService:
    """Service to measure real-time connection latency (ping) and evaluate signal quality."""
    ENDPOINT = "https://api.mymemory.translated.net/get"

    def __init__(self, timeout=1.5):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "XeonAI-Translater/1.0"})

    def check_ping(self):
        start = time.perf_counter()
        try:
            # Send lightweight GET request to check connectivity & latency
            response = self.session.get(self.ENDPOINT, params={"q": "a", "langpair": "en|id"}, timeout=self.timeout)
            elapsed = (time.perf_counter() - start) * 1000  # in milliseconds
            ping = round(elapsed)

            if response.status_code == 200:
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
