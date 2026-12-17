#!/usr/bin/env python3

import subprocess
from html import escape
from pathlib import Path

project = Path(__file__).resolve().parent.parent

result = subprocess.run(
    ["xmllint", "--noout", "--valid", "about_dtd.xml"],
    cwd=project,
    capture_output=True,
    text=True
)

print("Content-Type: text/html; charset=utf-8")
print()

if result.returncode == 0:
    print("""
        <iframe src="/about_dtd.xml"
        style="width:100%; height:98vh; border:none;">
        </iframe>
    """)
else:
    print("<h1 style='color:red'>DTD Validation Error</h1>")
    print(f"<pre>{escape(result.stderr)}</pre>")