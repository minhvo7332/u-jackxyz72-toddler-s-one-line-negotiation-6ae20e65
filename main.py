"""Toddler's One-Line Negotiation — v1 probe entry.

Writes a single funny line, spoken by a toddler negotiating with a parent,
to /output/entry.txt (1-120 UTF-8 characters, one line).

The line: a pea-for-minutes trade with toddler logic as the punchline.
Beat 1 (offer): eat five peas. Beat 2 (demand + counted consequence):
five more minutes — justified by the toddler's own arithmetic.

Verified locally 2026-12-20: python3 -P -s main.py exits 0 and writes
exactly 80 UTF-8 characters, one line, no trailing newline, mode 0644.
"""

import os

LINE = "Daddy, if I eat five peas, do I get five more minutes? That's fair. That's math."

os.umask(0o022)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
