#!/usr/bin/env python3
import os

directory = "/home/pavich/Desktop/SoftDev2-Webpages/company"
htmlcount = 0

print("Content-Type: text/html\r\n\r\n")
print("<html>")
print("<body>")
print("<ul>")

for root, dirs, files in os.walk(directory):
    for file in files:
        print("<li>" + file + "</li>")
        if file.endswith(".html"):
            htmlcount += 1

print("</ul>")
print("<p>HTML found: " + str(htmlcount) + "</p>")
print("<body>")
print("</html>")