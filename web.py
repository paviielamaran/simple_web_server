
from http.server import HTTPServer, BaseHTTPRequestHandler

content = """
<html>
<title>Top Software Industries</title>
<body>
<table border="2" cellspacing="10" cellpadding="6">
<caption>Top 5 Revenue Generating Software Companies</caption>

<tr>
<th>s.no</th>
<th>companies</th>
<th>revenue</th>
</tr>

<tr>
<td>1</td>
<td>Microsoft</td>
<td>65 billion</td>
</tr>

<tr>
<td>2</td>
<td>oracle</td>
<td>29.6 billion</td>
</tr>

<tr>
<td>3</td>
<td>IBM</td>
<td>29.1 billion</td>
</tr>

<tr>
<td>4</td>
<td>SAP</td>
<td>6.4 billion</td>
</tr>

<tr>
<td>5</td>
<td>symantec</td>
<td>5.6 billion</td>
</tr>

</table>
</body>
</html>
"""

class myhandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("request received")
        self.send_response(200)
        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode())

server_address = ('', 8000)
httpd = HTTPServer(server_address, myhandler)

print("my webserver is running...")
httpd.serve_forever()
