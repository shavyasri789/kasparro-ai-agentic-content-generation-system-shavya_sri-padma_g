import http.server
import socketserver
import webbrowser
import os
import sys

# Ensure we are in the correct directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 8000
DIRECTORY = "."
URL = f"http://localhost:{PORT}/dashboard/index.html"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def start_server():
    # Allow reuse of address to avoid "Address already in use" errors during restarts
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"\n✅ Dashboard serving at: {URL}")
            print("❌ Press Ctrl+C to stop the server\n")
            
            # Open the browser automatically
            print("🚀 Opening browser...")
            webbrowser.open(URL)
            
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98 or e.errno == 10048: # Address already in use
            print(f"Error: Port {PORT} is busy. Please stop any other running servers.")
        else:
            print(f"Error: {e}")

if __name__ == "__main__":
    start_server()
