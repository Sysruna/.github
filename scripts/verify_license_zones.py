#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Four-Zone SPDX / Category-X license firewall for Sysruna repositories."""
from __future__ import annotations
import json, re, sys
from pathlib import Path

FORBIDDEN_SPDX = re.compile(r"\b(AGPL-3\.0|AGPL-1\.0|GPL-2\.0-only|GPL-3\.0|SSPL-1\.0|ELv2|Elastic-2\.0|BSL-1\.1|PolyForm)\b", re.I)

def scan_repo(root: Path) -> list[str]:
    errs: list[str] = []
    mf = root / "manifest" / "sysruna-service.json"
    if mf.is_file():
        m = json.loads(mf.read_text(encoding="utf-8"))
        if m.get("license") != "Apache-2.0":
            errs.append(f"manifest license must be Apache-2.0, got {m.get('license')!r}")
    for fname in ("pyproject.toml", "Cargo.toml"):
        p = root / fname
        if p.is_file() and FORBIDDEN_SPDX.search(p.read_text(encoding="utf-8")):
            errs.append(f"{fname} references a Category-X license")
    return errs

def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    errs = scan_repo(root)
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print("OK: Four-Zone license gate passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
