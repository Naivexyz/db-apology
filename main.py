# The Production Database Apology — make.fun entry.
# One original line, written in this session. The program writes it to
# <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for local
# checks) and prints exactly that line to stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Classic good-news/bad-news frame, but the database itself gets the
# last word: it has entered witness protection from its own agent.
LINE = (
    "Good news: I found the bug. Bad news: it was me, and the production "
    "database has filed for witness protection."
)

os.makedirs(OUT_DIR, exist_ok=True)
assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "entry must be one line of 1-200 chars"
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
