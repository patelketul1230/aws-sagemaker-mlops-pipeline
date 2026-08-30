import os
import json
import http.server
import socketserver

PORT = 8080
UI_DIR = os.path.dirname(os.path.abspath(__file__))

class UIHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=UI_DIR, **kwargs)

if __name__ == "__main__":
    config_file = os.path.join(UI_DIR, "config.json")
    if not os.path.exists(config_file):
        with open(config_file, "w") as f:
            json.dump({"api_endpoint": "http://localhost:8000"}, f, indent=2)

    with socketserver.TCPServer(("", PORT), UIHandler) as httpd:
        print(f"AWS SageMaker & Bedrock MLOps Web UI running at http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down Web UI server.")
