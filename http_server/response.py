# http_server/response.py
from datetime import datetime

class HTTPResponse:
    def __init__(self, status_code=200, body='', headers=None):
        self.status_code = status_code
        self.body = body
        self.headers = headers or {}
        self.status_messages = {
            200: 'OK',
            404: 'Not Found',
            500: 'Internal Server Error'
        }

    def to_bytes(self):
        response = [
            f"HTTP/1.1 {self.status_code} {self.status_messages.get(self.status_code, '')}",
            f"Date: {datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')}",
            f"Server: SimpleHTTP/1.0",
            f"Content-Length: {len(self.body)}",
        ]
        
        # Добавляем пользовательские заголовки
        for key, value in self.headers.items():
            response.append(f"{key}: {value}")
        
        response.append("\r\n")
        headers = '\r\n'.join(response)
        
        if isinstance(self.body, str):
            return headers.encode() + self.body.encode()
        return headers.encode() + self.body