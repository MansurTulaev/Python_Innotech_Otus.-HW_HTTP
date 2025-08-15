# http_server/server.py
import socket
import threading
from .request import HTTPRequest
from .response import HTTPResponse
from .router import Router

class HTTPServer:
    def __init__(self, host='0.0.0.0', port=8080):
        self.host = host
        self.port = port
        self.router = Router()
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Регистрация стандартных маршрутов
        self.router.add_route('GET', '/', self.handle_root)
        self.router.add_route('GET', '/static/<file>', self.handle_static)
        self.router.add_route('HEAD', '/static/<file>', self.handle_static)

    def start(self):
        self.socket.bind((self.host, self.port))
        self.socket.listen(5)
        print(f"Server started on {self.host}:{self.port}")
        
        while True:
            conn, addr = self.socket.accept()
            thread = threading.Thread(target=self.handle_connection, args=(conn, addr))
            thread.start()

    def handle_connection(self, conn, addr):
        with conn:
            try:
                request_data = conn.recv(1024)
                if not request_data:
                    return
                
                request = HTTPRequest(request_data)
                response = self.handle_request(request)
                conn.sendall(response.to_bytes())
            except Exception as e:
                print(f"Error handling connection: {e}")
                error_response = HTTPResponse(500, body="Internal Server Error")
                conn.sendall(error_response.to_bytes())

    def handle_request(self, request):
        handler = self.router.find_handler(request.method, request.path)
        if handler:
            return handler(request)
        return HTTPResponse(404, body="Not Found")

    def handle_root(self, request):
        body = "<html><body><h1>Welcome to Simple HTTP Server</h1></body></html>"
        return HTTPResponse(200, body=body)

    def handle_static(self, request):
        filename = request.path_params['file']
        try:
            with open(f'http_server/static/{filename}', 'rb') as f:
                content = f.read()
            return HTTPResponse(200, body=content, headers={
                'Content-Type': self.get_content_type(filename)
            })
        except FileNotFoundError:
            return HTTPResponse(404, body="File Not Found")

    @staticmethod
    def get_content_type(filename):
        if filename.endswith('.html'):
            return 'text/html'
        elif filename.endswith('.css'):
            return 'text/css'
        elif filename.endswith('.js'):
            return 'application/javascript'
        elif filename.endswith('.png'):
            return 'image/png'
        elif filename.endswith('.jpg') or filename.endswith('.jpeg'):
            return 'image/jpeg'
        return 'application/octet-stream'