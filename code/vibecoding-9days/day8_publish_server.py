# Day8 发布最小演示（纯标准库 http.server，已实测可启动并响应）
# 本地运行后打开 http://127.0.0.1:8000 ；真发布再换云服务器/托管平台，并加权限与限流。
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"ok": True, "msg": "我的第一个AI应用"},
                          ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a): pass

if __name__ == "__main__":
    print("http://127.0.0.1:8000  Ctrl+C 停止")
    HTTPServer(("127.0.0.1", 8000), H).serve_forever()
