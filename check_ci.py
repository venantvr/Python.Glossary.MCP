"""The gate: exits with code 1 if a file uses a word its context forbids.

    .venv/bin/python check_ci.py sales proposals/breaking.py

A page withheld as suspicious also blocks: its rules could not be applied, a human must look at it first.
"""
import sys
from pathlib import Path

from mcp_glossary_ro import check_vocabulary

if len(sys.argv) < 3:
    sys.exit("Usage: check_ci.py context file [other_file ...]")

rejected = 0
for path in sys.argv[2:]:
    advice = check_vocabulary(sys.argv[1], Path(path).read_text(encoding="utf-8"))
    blocked = not advice["compliant"] or bool(advice["rules_not_applied"])
    rejected += blocked
    print(f"{'REJECTED' if blocked else 'ACCEPTED'}  {path}")
    for p in advice["problems"]:
        print(f"          line {p['line']}: \"{p['found']}\" is forbidden here, say \"{p['use']}\"")
    for url in advice["rules_not_applied"]:
        print(f"          suspicious page to review: {url}")
sys.exit(1 if rejected else 0)
