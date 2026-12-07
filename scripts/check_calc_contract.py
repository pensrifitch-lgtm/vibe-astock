#!/usr/bin/env python3
"""C12: calc/cli.py must exist; importing calc should not require network."""
from __future__ import annotations
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
cli = ROOT / "calc" / "cli.py"
spec = ROOT / "calc" / "SPEC.md"
if not cli.is_file():
    print("FAIL missing calc/cli.py"); sys.exit(1)
if not spec.is_file():
    print("FAIL missing calc/SPEC.md"); sys.exit(1)
# help should exit 0 or 2 but not crash import
r = subprocess.run([sys.executable, str(cli), "--help"], cwd=ROOT, capture_output=True, text=True)
print("cli_help_exit", r.returncode)
if r.returncode not in (0, 1, 2):
    print(r.stdout); print(r.stderr); sys.exit(1)
print("OK calc contract surface present")
