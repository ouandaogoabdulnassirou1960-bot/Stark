from http.server import BaseHTTPRequestHandler
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from html.parser import HTMLParser
import json
import re

class ResultsParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.current = None
        self.capture = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag == "a" and "result__a" in classes:
            self.current = {"title": "", "url": attrs.get("href", ""), "snippet": ""}
            self.capture = "title"
        elif tag in ("a", "div", "td") and self.current and (
            "result__snippet" in classes or "result-snippet" in classes
        ):
            self.capture = "snippet"

    def handle_data(self, data):
        if self.current and self.capture in ("title", "snippet"):
            self.current[self.capture] += data

    def handle_endtag(self, tag):
        if self.current and tag == "a" and self.capture == "title":
            self.capture = None
            if self.current["title"].strip() and self.current["url"].startswith(("http://", "https://")):
                self.items.append(self.current)
                self.current = None
        elif self.capture == "snippet" and tag in ("div", "td"):
            self.capture = None

class handler(BaseHTTPRequestHandler):
    def _json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        from urllib.parse import urlparse, parse_qs
        query = parse_qs(urlparse(self.path).query).get("q", [""])[0].strip()
        query = re.sub(r"\s+", " ", query)[:180]
        if len(query) < 2:
            return self._json(400, {"error": "Entre au moins deux caractères pour rechercher."})
        try:
            request = Request(
                "https://html.duckduckgo.com/html/",
                data=urlencode({"q": query}).encode("utf-8"),
                headers={
                    "User-Agent": "Mozilla/5.0 (compatible; STARKSearch/1.0)",
                    "Content-Type": "application/x-www-form-urlencoded",
                    "Accept": "text/html"
                },
                method="POST"
            )
            with urlopen(request, timeout=8) as response:
                html = response.read(1_500_000).decode("utf-8", "replace")
            parser = ResultsParser()
            parser.feed(html)
            results = parser.items[:8]
            if not results:
                return self._json(502, {
                    "error": "Le moteur externe n'a pas fourni de résultats. Réessaie plus tard.",
                    "results": []
                })
            return self._json(200, {"query": query, "provider": "DuckDuckGo", "results": results})
        except Exception:
            return self._json(502, {
                "error": "La recherche externe est momentanément indisponible. Réessaie plus tard.",
                "results": []
            })

    def do_POST(self):
        return self._json(405, {"error": "Utilise la méthode GET."})

    def log_message(self, format, *args):
        return
