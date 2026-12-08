#!/usr/bin/env python3
import os
import urllib.parse

print("Content-Type: text/html\r\n\r\n")

query_string = os.environ.get("QUERY_STRING", "")
params = urllib.parse.parse_qs(query_string)

a_str = params.get("a", [""])[0]
b_str = params.get("b", [""])[0]

print("<html><body>")
print("<h2>Add Two Numbers</h2>")
print('<form method="get" action="/cgi-bin/plus.py">')
print(f'  Number A: <input type="number" name="a" value="{a_str}" required><br><br>')
print(f'  Number B: <input type="number" name="b" value="{b_str}" required><br><br>')
print('  <input type="submit" value="Calculate Sum">')
print("</form>")

if a_str and b_str:
    a = int(a_str)
    b = int(b_str)
    total = a + b
    print(f"<h1>Sum: {total}</h1>")

print("</body></html>")