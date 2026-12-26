from http.server import BaseHTTPRequestHandler
from html.parser import HTMLParser
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen
import json
import re


def clean_text(value):
    return re.sub(r"\\s+", " ", value or "").strip()


def destination_url(value):
    """Convertit les liens de redirection du moteur en URL de site."""
    value = (value or "").strip()
    if value.startswith("//"):
        value = "https:" + value
    parsed = urlparse(value)
    if parsed.netloc.endswith("duckduckgo.com") and parsed.path.startswith("/l/"):
        target = parse_qs(parsed.query).get("uddg", [""])[0]
        if target:
            value = target
    parsed = urlparse(value)
    if parsed.scheme in ("http", "https") and parsed.netloc:
        return value
    return ""


class SearchResultsParser(HTMLParser):
    """Lit les titres, adresses et extraits des résultats DuckDuckGo HTML."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.results = []
        self.current = None
        self.capture = None
        self.buffer = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()

        if tag == "a" and "result__a" in classes:
            self.current = {
                "title": "",
                "url": destination_url(attrs.get("href", "")),
                "snippet": ""
            }
            self.capture = "title"
            self.buffer = []
        elif self.current and any(
            name in classes for name in ("result__snippet", "result-snippet")
        ):
            self.capture = "snippet"
            self.buffer = []

    def handle_data(self, data):
        if self.current and self.capture:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if not self.current or not self.capture:
            return

        if self.capture == "title" and tag == "a":
            self.current["title"] = clean_text(" ".join(self.buffer))
            self.capture = None
            self.buffer = []
            if self.current["title"] and self.current["url"]:
                self.results.append(self.current)
                self.current = None

        elif self.capture == "snippet" and tag in ("div", "td"):
            self.current["snippet"] = clean_text(" ".join(self.buffer))
            self.capture = None
            self.buffer = []


class handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        query = parse_qs(urlparse(self.path).query).get("q", [""])[0]
        query = clean_text(query)[:180]

        if len(query) < 2:
            return self.send_json(400, {
                "error": "Entre au moins deux caractères pour rechercher.",
                "results": []
            })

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

            with urlopen(request, timeout=10) as response:
                html = response.read(1_500_000).decode("utf-8", "replace")

            parser = SearchResultsParser()
            parser.feed(html)
            results = parser.results[:10]

            if not results:
                return self.send_json(502, {
                    "error": "Aucun résultat reçu du moteur externe. Réessaie plus tard.",
                    "results": []
                })

            return self.send_json(200, {
                "query": query,
                "provider": "DuckDuckGo",
                "count": len(results),
                "results": results
            })

        except Exception:
            return self.send_json(502, {
                "error": "Le moteur de recherche est momentanément indisponible.",
                "results": []
            })

    def do_POST(self):
        return self.send_json(405, {"error": "Utilise la méthode GET."})

    def log_message(self, format, *args):
        return
