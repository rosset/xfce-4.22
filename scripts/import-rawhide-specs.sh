#!/usr/bin/env bash
set -euo pipefail

WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TIERS_FILE="${WORKDIR}/build-tiers.txt"
TMPDIR="$(mktemp -d /tmp/rawhide-import.XXXXXX)"
trap 'rm -rf "$TMPDIR"' EXIT

# Usage:
#   ./scripts/import-rawhide-specs.sh 4          # import all packages from Tier 4
#   ./scripts/import-rawhide-specs.sh Thunar xfdashboard  # import specific packages
#   FORCE=1 ./scripts/import-rawhide-specs.sh 4  # re-import even if spec exists

FORCE="${FORCE:-0}"
ARGS=("$@")
PKGS=()

if [[ ${#ARGS[@]} -eq 0 ]]; then
  echo "Usage: $(basename "$0") <tier-number | pkg1 pkg2 ...>"
  exit 1
fi

if [[ ${#ARGS[@]} -eq 1 && "${ARGS[0]}" =~ ^[0-9]+$ ]]; then
  TIER="${ARGS[0]}"
  mapfile -t PKGS < <(awk -v t="$TIER" '
    $0 ~ "^#[[:space:]]*Tier[[:space:]]+" t "([^0-9]|$)" { in_t=1; next }
    /^#[[:space:]]*Tier[[:space:]]/ { in_t=0 }
    in_t && $0 !~ /^[[:space:]]*(#|$)/ { gsub(/^[[:space:]]+|[[:space:]]+$/, ""); print }
  ' "$TIERS_FILE")
else
  PKGS=("${ARGS[@]}")
fi

if [[ ${#PKGS[@]} -eq 0 ]]; then
  echo "ERROR: No packages found to import." >&2
  exit 1
fi

skipped=0
imported=0
failed=()

for pkg in "${PKGS[@]}"; do
  dest="${WORKDIR}/${pkg}"
  spec="${dest}/${pkg}.spec"

  if [[ "$FORCE" != "1" && -f "$spec" ]]; then
    echo "[SKIP] ${pkg} (already exists: ${pkg}/${pkg}.spec)"
    ((skipped++)) || true
    continue
  fi

  echo "[IMPORT] ${pkg} -> cloning rawhide..."
  rm -rf "${TMPDIR:?}/${pkg}"
  if git clone --quiet -b rawhide --depth 1 "https://src.fedoraproject.org/rpms/${pkg}.git" "${TMPDIR}/${pkg}"; then
    if [[ ! -f "${TMPDIR}/${pkg}/${pkg}.spec" ]]; then
      echo "  [WARN] Cloned ${pkg}, but ${pkg}.spec was not found"
      failed+=("$pkg")
      continue
    fi
    mkdir -p "$dest"
    cp -av "${TMPDIR}/${pkg}/${pkg}.spec" "${dest}/"
    cp -av "${TMPDIR}/${pkg}"/*.patch "${dest}/" 2>/dev/null || true
    ((imported++)) || true
  else
    echo "  [WARN] Failed to clone ${pkg} from Fedora dist-git"
    failed+=("$pkg")
  fi
done

echo ""
echo "=== Summary ==="
echo "  Imported: ${imported}"
echo "  Skipped:  ${skipped}"
if [[ ${#failed[@]} -gt 0 ]]; then
  echo "  Failed:   ${#failed[@]} (${failed[*]})"
fi
