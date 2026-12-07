#!/usr/bin/env python3
"""C11: fail if .py fetch scripts appear outside the registered data-access scripts dir."""
from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOW_DIR = ROOT / ".agents/skills/data-access/scripts"
allowed = {p.resolve() for p in ALLOW_DIR.glob("*.py")}
# Also allow this checker and calc/
violations = []
for p in (ROOT / ".agents/skills").rglob("*.py"):
    if p.name == "check_fetch_allowlist.py":
        continue
    # only flag scripts that look like fetchers outside allow dir
    if "data-access/scripts" in str(p).replace("\\", "/"):
        continue
    text = p.read_text(encoding="utf-8", errors="ignore")[:4000]
    if any(k in text for k in ("requests.get", "urllib.request", "httpx.", "baostock", "akshare")):
        violations.append(str(p.relative_to(ROOT)))

# ensure allow dir exists and non-empty
if not allowed:
    print("FAIL: no registered scripts in", ALLOW_DIR)
    sys.exit(2)
if violations:
    print("FAIL unregistered fetch-like scripts:")
    print("\n".join(violations))
    sys.exit(1)
print(f"OK allowlist: {len(allowed)} registered scripts; no extras flagged")
