import requests
from html.parser import HTMLParser
from ..utils.constants import DEVELOPER_URL

class _TextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self._in_title = False
        self._meta = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title": self._in_title = True
        if tag == "meta":
            name = attrs.get("name", "").lower()
            if name in ("description",): self._meta.append((name, attrs.get("content", "")))
    def handle_endtag(self, tag):
        if tag == "title": self._in_title = False
    def handle_data(self, data):
        if self._in_title: self.title += data.strip()

class GitHubService:
    def __init__(self, timeout=10):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "XeonAI-Translater/1.0"})
        self._cache = None

    def get_developer_info(self):
        if self._cache:
            return self._cache
        try:
            response = self.session.get(DEVELOPER_URL, timeout=self.timeout)
            response.raise_for_status()
            parser = _TextParser(); parser.feed(response.text)
            description = next((v for k, v in parser._meta if k == "description"), "")
            self._cache = {
                "name": "Grateo Alfando Atmojo",
                "handle": "@AlfandoXeon",
                "role": "Developer • Content Creator • Editor",
                "website": DEVELOPER_URL,
                "title": parser.title or "AlfandoXeon",
                "description": description or "Personal developer portfolio and project hub.",
            }
            return self._cache
        except Exception:
            self._cache = {
                "name": "Grateo Alfando Atmojo",
                "handle": "@AlfandoXeon",
                "role": "Developer • Content Creator • Editor",
                "website": DEVELOPER_URL,
                "title": "AlfandoXeon",
                "description": "Developer portfolio information is temporarily unavailable.",
            }
            return self._cache

    def close(self):
        self.session.close()
