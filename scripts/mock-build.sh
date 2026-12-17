#!/usr/bin/env bash
set -euo pipefail

WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MOCKCFG_DIR="${MOCKCFG_DIR:-/home/opc/mockcfg}"
TARGETS_CSV="${1:-rawhide}"
PKG="${2:-}"
EXTRA_ARGS=("${@:3}")

usage() {
  cat <<USAGE
Usage: $(basename "$0") <target[,target2]> <package> [extra mock args...]

Targets: rawhide, f45 (or fedora-45), epel10 (or el10)

Examples:
  $(basename "$0") rawhide libxfce4util
  $(basename "$0") f45 libxfce4util
  $(basename "$0") rawhide,f45,epel10 libxfce4util
USAGE
}

if [[ "$TARGETS_CSV" == "-h" || "$TARGETS_CSV" == "--help" || -z "$PKG" ]]; then
  usage
  exit 0
fi

PKG_DIR="${WORKDIR}/${PKG}"
SPEC_FILE="${PKG_DIR}/${PKG}.spec"

[[ -d "$PKG_DIR" ]]   || { echo "ERROR: Package directory not found: $PKG_DIR" >&2; exit 1; }
[[ -f "$SPEC_FILE" ]] || { echo "ERROR: Spec file not found: $SPEC_FILE" >&2; exit 1; }

echo "=== Fetching sources for ${PKG} ==="
cd "$PKG_DIR"
spectool -g -C "$PKG_DIR" "$SPEC_FILE"

IFS=',' read -r -a TARGETS <<< "$TARGETS_CSV"
for raw_target in "${TARGETS[@]}"; do
  case "$raw_target" in
    f45|fc45|fedora-45|fedora45)
      TARGET="f45"
      MOCK_CFG="${MOCKCFG_DIR}/xfce-4.22-f45.cfg"
      ;;
    rawhide|fc*|fedora*)
      TARGET="rawhide"
      MOCK_CFG="${MOCKCFG_DIR}/xfce-4.22-rawhide.cfg"
      ;;
    el10|epel10|ol10|epel-10*)
      TARGET="epel10"
      MOCK_CFG="${MOCKCFG_DIR}/xfce-4.22-epel10.cfg"
      ;;
    *)
      echo "ERROR: Unknown target '$raw_target' (use 'rawhide', 'f45', or 'epel10')." >&2
      usage
      exit 1
      ;;
  esac

  [[ -f "$MOCK_CFG" ]] || { echo "ERROR: Mock config not found: $MOCK_CFG" >&2; exit 1; }

  echo "=== Running mock (${TARGET}) using ${MOCK_CFG} ==="
  mock -r "$MOCK_CFG" \
    --spec "$SPEC_FILE" \
    --sources "$PKG_DIR" \
    "${EXTRA_ARGS[@]}"

  RESULT_DIR="/var/lib/mock/xfce-4.22-${TARGET}-x86_64/result"
  if [[ -d "$RESULT_DIR" ]]; then
    DEST_DIR="${HOME}/rpmbuild/RPMS/${TARGET}"
    mkdir -p "$DEST_DIR"
    cp -v "${RESULT_DIR}"/*.rpm "$DEST_DIR/"

    if command -v createrepo_c >/dev/null 2>&1; then
      echo "=== Updating local repo metadata in ${DEST_DIR} ==="
      createrepo_c --update "$DEST_DIR"
    else
      echo "WARNING: createrepo_c not found; run 'sudo dnf install -y createrepo_c' to update repo metadata." >&2
    fi
  fi
done
