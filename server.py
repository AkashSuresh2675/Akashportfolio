import http.server
import socketserver
import webbrowser

PORT = 5051

Handler = http.server.SimpleHTTPRequestHandler

# Allow reusing the address to avoid "Address already in use" errors on restart
socketserver.TCPServer.allow_reuse_address = True

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    # Optional: Automatically open the browser
    # webbrowser.open(f"http://localhost:{PORT}") 
    httpd.serve_forever()
