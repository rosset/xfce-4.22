#!/usr/bin/env bash
set -euo pipefail

WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TIERS_FILE="${WORKDIR}/build-tiers.txt"
BRANCH="${BRANCH:-rawhide}"
APPLY=0

for arg in "$@"; do
  case "$arg" in
    --apply) APPLY=1 ;;
    -h|--help)
      echo "Usage: $(basename "$0") [--apply]"
      echo "  (default)  Print internal requirements, optimal build waves, and warnings."
      echo "  --apply    Back up build-tiers.txt to build-tiers.txt.bak and rewrite it"
      echo "             using the computed waves (preserving Tier 0)."
      exit 0
      ;;
  esac
done

if ! command -v fedrq >/dev/null 2>&1; then
  echo "ERROR: fedrq is not installed. Install with: sudo dnf install fedrq" >&2
  exit 1
fi

[[ -f "$TIERS_FILE" ]] || { echo "ERROR: Missing $TIERS_FILE" >&2; exit 1; }

python3 - "$TIERS_FILE" "$BRANCH" "$APPLY" <<'PYEOF'
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from graphlib import TopologicalSorter, CycleError

tiers_file, branch, apply_flag = sys.argv[1], sys.argv[2], sys.argv[3] == "1"

# Read raw lines so we can preserve Tier 0 (and anything before Tier 1) verbatim
preserved_lines = []
pkgs = []
seen = set()
orig_tier = {}
current_tier = None
in_preserved = True

with open(tiers_file, "r") as f:
    for raw_line in f:
        s = raw_line.strip()
        m = re.match(r"^#\s*Tier\s+(\d+)", s)
        if m:
            current_tier = int(m.group(1))
            if current_tier >= 1:
                in_preserved = False
        if in_preserved:
            preserved_lines.append(raw_line)
        elif current_tier in (1, 2, 3, 4) and s and not s.startswith("#"):
            if s not in seen:
                pkgs.append(s)
                seen.add(s)
                orig_tier[s] = current_tier

if not pkgs:
    print("No packages found in Tiers 1-4.", file=sys.stderr)
    sys.exit(1)

lower_to_pkg = {p.lower(): p for p in pkgs}
requires = {p: set() for p in pkgs}
whatrequires = defaultdict(set)

print(f"=== Querying fedrq whatrequires-src (branch: {branch}) for {len(pkgs)} packages ===\n")

for pkg in pkgs:
    res = subprocess.run(
        ["fedrq", "whatrequires-src", "--branch", branch, "--format", "source", "--exclude-subpackages", pkg],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        print(f"  [WARN] fedrq failed for {pkg}: {res.stderr.strip()}", file=sys.stderr)
        continue

    for line in res.stdout.splitlines():
        dep_raw = line.strip()
        if not dep_raw:
            continue
        target = lower_to_pkg.get(dep_raw.split()[0].lower())
        if target and target != pkg:
            whatrequires[pkg].add(target)
            requires[target].add(pkg)

print("=== Suggested Optimal Build Order (Waves) ===")
ts = TopologicalSorter(requires)
waves = []

try:
    ts.prepare()
    while ts.is_active():
        ready = sorted(ts.get_ready())
        waves.append(ready)
        ts.done(*ready)
except CycleError as e:
    print("\n[ERROR] Circular dependency detected!", file=sys.stderr)
    print(f"  Cycle: {' -> '.join(e.args[1])}", file=sys.stderr)
    sys.exit(2)

for idx, wave in enumerate(waves, start=1):
    print(f"\n# Tier {idx} ({len(wave)} pkg{'s' if len(wave) != 1 else ''})")
    for p in wave:
        deps = sorted(requires[p])
        note = f"  # after: {', '.join(deps)}" if deps else ""
        print(f"{p}{note}")

if apply_flag:
    backup = tiers_file + ".bak"
    shutil.copy2(tiers_file, backup)
    with open(tiers_file, "w") as out:
        for line in preserved_lines:
            out.write(line)
        if preserved_lines and not preserved_lines[-1].endswith("\n"):
            out.write("\n")
        for idx, wave in enumerate(waves, start=1):
            out.write(f"\n# Tier {idx}\n")
            for p in wave:
                out.write(f"{p}\n")
    print(f"\n=== Applied ===")
    print(f"  Backup saved to: {backup}")
    print(f"  Rewrote {tiers_file} with {len(waves)} optimal tiers.")
PYEOF
