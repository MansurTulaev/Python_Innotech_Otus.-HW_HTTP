# tests/functional/test_server.py
import unittest
import requests
import threading
from http_server.server import HTTPServer

class TestHTTPServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(port=8080)
        cls.server_thread = threading.Thread(target=cls.server.start)
        cls.server_thread.daemon = True
        cls.server_thread.start()

    def test_get_root(self):
        response = requests.get('http://localhost:8080/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Welcome to Simple HTTP Server', response.text)

    def test_head_method(self):
        response = requests.head('http://localhost:8080/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.text, '')

    def test_static_files(self):
        response = requests.get('http://localhost:8080/static/index.html')
        self.assertEqual(response.status_code, 200)
        self.assertIn('html', response.text)

    def test_not_found(self):
        response = requests.get('http://localhost:8080/not_existing')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()