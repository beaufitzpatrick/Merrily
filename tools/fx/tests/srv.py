import http.server,sys,os,functools
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def end_headers(self): self.send_header('Cache-Control','no-store'); super().end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(H,directory='/tmp/w/srv')).serve_forever()
