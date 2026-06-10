"""Recompute the commitment hash over aggregate.json.

Standalone — needs only the Python standard library.

    python verify.py

Expected output:
    sha256:b233af4fa5051a6d1990fb0d8d9ce03c01c4f9aa71629239dcc2d2a55a7b36e6

The hash is SHA-256 over the canonical serialization of aggregate.json:
keys sorted, compact separators (no insignificant whitespace), UTF-8,
non-ASCII characters preserved (ensure_ascii=False).
"""

import hashlib
import json
import pathlib

obj = json.loads(pathlib.Path(__file__).with_name("aggregate.json").read_text(encoding="utf-8"))
canonical = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
print("sha256:" + hashlib.sha256(canonical).hexdigest())
