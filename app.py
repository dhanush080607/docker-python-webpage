from http.server import SimpleHTTPRequestHandler, HTTPServer
PORT = 9000
server = HTTPServer(("0.0.0.0", PORT) , SimpleHTTPRequestHandler)
print(f"Server is running in PORT: {PORT}")
server.serve_forever()
