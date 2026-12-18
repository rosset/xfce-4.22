#!/usr/bin/env bash
set -euo pipefail

BRANCH="${1:-rawhide}"
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TIERS_FILE="${WORKDIR}/build-tiers.txt"

if ! command -v fedrq >/dev/null 2>&1; then
  echo "ERROR: fedrq is not installed. Install with: sudo dnf install fedrq" >&2
  exit 1
fi

[[ -f "$TIERS_FILE" ]] || { echo "ERROR: Missing $TIERS_FILE" >&2; exit 1; }

python3 - "$TIERS_FILE" "$BRANCH" <<'PYEOF'
import re
import subprocess
import sys
from collections import defaultdict

tiers_file, branch = sys.argv[1], sys.argv[2]

pkgs = []
seen = set()
current_tier = None

with open(tiers_file) as f:
    for line in f:
        s = line.strip()
        m = re.match(r"^#\s*Tier\s+(\d+)", s)
        if m:
            current_tier = int(m.group(1))
            continue
        if current_tier in (1, 2, 3, 4) and s and not s.startswith("#"):
            if s not in seen:
                pkgs.append(s)
                seen.add(s)

pkg_set_lower = {p.lower() for p in pkgs}
missing_src = defaultdict(set)
cap_cache = {}

print(f"=== Checking external BuildRequires on branch: {branch} ({len(pkgs)} packages) ===")

for pkg in pkgs:
    res = subprocess.run(
        ["fedrq", "pkgs", "--branch", branch, "--src", "-F", "requires", pkg],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print(f"  [WARN] fedrq failed for {pkg}: {res.stderr.strip()}", file=sys.stderr)
        continue

    for line in res.stdout.splitlines():
        req = line.strip()
        if not req:
            continue
        cap = re.split(r"\s*[<>=]", req)[0].strip()
        if not cap or cap.startswith("rpmlib("):
            continue

        if cap not in cap_cache:
            wp = subprocess.run(
                ["fedrq", "pkgs", "--branch", branch, "-P", cap, "-F", "source"],
                capture_output=True,
                text=True,
            )
            cap_cache[cap] = [
                src.strip() for src in wp.stdout.splitlines() if src.strip()
            ]

        for src_name in cap_cache[cap]:
            if src_name.lower() not in pkg_set_lower:
                missing_src[src_name].add(pkg)

print(f"\n=== External BuildRequires source packages ({len(missing_src)}) ===")
for src in sorted(missing_src, key=str.lower):
    needed_by = ", ".join(sorted(missing_src[src]))
    print(f"{src:35s} <- {needed_by}")
PYEOF
