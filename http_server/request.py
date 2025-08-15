# http_server/request.py
from urllib.parse import parse_qs, urlparse

class HTTPRequest:
    def __init__(self, data):
        self.method = None
        self.path = None
        self.query_params = {}
        self.path_params = {}
        self.headers = {}
        self.body = None
        self.parse(data)

    def parse(self, data):
        lines = data.decode().split('\r\n')
        request_line = lines[0]
        self.parse_request_line(request_line)
        
        # Парсинг заголовков
        for line in lines[1:]:
            if not line:
                break
            key, value = line.split(': ', 1)
            self.headers[key] = value

    def parse_request_line(self, request_line):
        parts = request_line.split(' ')
        self.method = parts[0]
        
        url_parts = urlparse(parts[1])
        self.path = url_parts.path
        self.query_params = parse_qs(url_parts.query)