#!/usr/bin/env bash
set -euo pipefail

WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TIERS_FILE="${WORKDIR}/build-tiers.txt"
BRANCH="${BRANCH:-rawhide}"

if ! command -v fedrq >/dev/null 2>&1; then
  echo "ERROR: fedrq is not installed. Install with: sudo dnf install fedrq" >&2
  exit 1
fi

if [[ ! -f "$TIERS_FILE" ]]; then
  echo "ERROR: Missing $TIERS_FILE" >&2
  exit 1
fi

python3 - "$TIERS_FILE" "$BRANCH" <<'PYEOF'
import sys
import re
import subprocess
from collections import defaultdict
from graphlib import TopologicalSorter, CycleError

tiers_file = sys.argv[1]
branch = sys.argv[2]

# 1. Read all packages in Tiers 1-4 (preserving original tier info)
pkgs = []
seen = set()
orig_tier = {}
current_tier = None

with open(tiers_file, "r") as f:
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
                orig_tier[s] = current_tier

if not pkgs:
    print("No packages found in Tiers 1-4.", file=sys.stderr)
    sys.exit(1)

pkg_set = set(pkgs)
# Case-insensitive lookup in case fedrq returns 'thunar' for 'Thunar'
lower_to_pkg = {p.lower(): p for p in pkgs}

# 2. Query fedrq whatrequires-src for each package
#    requires[B] = set of A in pkg_set such that B requires A
requires = {p: set() for p in pkgs}
whatrequires = defaultdict(set)

print(f"=== Querying fedrq whatrequires-src (branch: {branch}) for {len(pkgs)} packages ===\n")

for pkg in pkgs:
    cmd = [
        "fedrq", "whatrequires-src",
        "--branch", branch,
        "--format", "source",
        "--exclude-subpackages",
        pkg,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"  [WARN] fedrq failed for {pkg}: {res.stderr.strip()}", file=sys.stderr)
        continue

    for line in res.stdout.splitlines():
        dep_raw = line.strip()
        if not dep_raw:
            continue
        # Strip any trailing version/epoch if fedrq prints NEVRA-like output
        dep_name = dep_raw.split()[0]
        target = lower_to_pkg.get(dep_name.lower())
        if target and target != pkg:
            whatrequires[pkg].add(target)
            requires[target].add(pkg)

# 3. Print per-package internal requirements list
print("=== Internal Build Requirements (within Tiers 1-4) ===")
for pkg in pkgs:
    deps = sorted(requires[pkg])
    req_by = sorted(whatrequires[pkg])
    t = orig_tier[pkg]
    if deps:
        print(f"[T{t}] {pkg}")
        print(f"      requires:     {', '.join(deps)}")
    else:
        print(f"[T{t}] {pkg}")
        print(f"      requires:     (none in Tiers 1-4)")
    if req_by:
        print(f"      required by:  {', '.join(req_by)}")

# 4. Compute optimal build waves using TopologicalSorter
print("\n=== Suggested Optimal Build Order (Waves) ===")
ts = TopologicalSorter(requires)

try:
    ts.prepare()
    wave_num = 1
    suggested_order = []
    while ts.is_active():
        ready = sorted(ts.get_ready())
        print(f"\n# Wave {wave_num} ({len(ready)} pkg{'s' if len(ready) != 1 else ''})")
        for p in ready:
            deps = sorted(requires[p])
            note = f"  # after: {', '.join(deps)}" if deps else ""
            print(f"{p}{note}")
            suggested_order.append(p)
        ts.done(*ready)
        wave_num += 1
except CycleError as e:
    print("\n[ERROR] Circular dependency detected!", file=sys.stderr)
    print(f"  Cycle: {' -> '.join(e.args[1])}", file=sys.stderr)
    sys.exit(2)

# 5. Flag packages currently placed in a tier earlier than their dependencies
print("\n=== Tier Ordering Warnings ===")
warnings = 0
for pkg in pkgs:
    for dep in sorted(requires[pkg]):
        if orig_tier[pkg] < orig_tier[dep]:
            print(f"  [WARN] {pkg} (Tier {orig_tier[pkg]}) requires {dep} (Tier {orig_tier[dep]})")
            warnings += 1
        elif orig_tier[pkg] == orig_tier[dep]:
            print(f"  [INFO] {pkg} and {dep} are both in Tier {orig_tier[pkg]} ({dep} must build first)")
            warnings += 1
if warnings == 0:
    print("  None — current Tier 1-4 ordering satisfies all detected dependencies.")
PYEOF
