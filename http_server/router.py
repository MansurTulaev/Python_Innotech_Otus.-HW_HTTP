# http_server/router.py
import re

class Router:
    def __init__(self):
        self.routes = {
            'GET': [],
            'HEAD': [],
            'POST': []
        }

    def add_route(self, method, path, handler):
        pattern = re.sub(r'<(\w+)>', r'(?P<\1>[^/]+)', path)
        self.routes[method].append((re.compile(f'^{pattern}$'), handler))

    def find_handler(self, method, path):
        if method not in self.routes:
            return None
            
        for pattern, handler in self.routes[method]:
            match = pattern.match(path)
            if match:
                request = {'path_params': match.groupdict()}
                return lambda req: handler({**req, **request})
        return None