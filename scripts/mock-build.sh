#!/usr/bin/env bash
set -euo pipefail

WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MOCKCFG_DIR="${MOCKCFG_DIR:-/home/opc/mockcfg}"
TARGET="${1:-rawhide}"
PKG="${2:-}"
EXTRA_ARGS=("${@:3}")

usage() {
  cat <<USAGE
Usage: $(basename "$0") <rawhide|el10> <package> [extra mock args...]

Examples:
  $(basename "$0") rawhide xfce4-dev-tools
  $(basename "$0") el10 libxfce4util
  $(basename "$0") rawhide xfwl4 --no-clean
USAGE
}

if [[ "$TARGET" == "-h" || "$TARGET" == "--help" || -z "$PKG" ]]; then
  usage
  exit 0
fi

case "$TARGET" in
  rawhide|fc*|fedora*)
    MOCK_CFG="${MOCKCFG_DIR}/xfce-4.22-rawhide.cfg"
    ;;
  el10|ol10|epel-10*)
    MOCK_CFG="${MOCKCFG_DIR}/xfce-4.22-el10.cfg"
    ;;
  *)
    echo "ERROR: Unknown target '$TARGET' (use 'rawhide' or 'el10')." >&2
    usage
    exit 1
    ;;
esac

PKG_DIR="${WORKDIR}/${PKG}"
SPEC_FILE="${PKG_DIR}/${PKG}.spec"

[[ -f "$MOCK_CFG" ]]  || { echo "ERROR: Mock config not found: $MOCK_CFG" >&2; exit 1; }
[[ -d "$PKG_DIR" ]]   || { echo "ERROR: Package directory not found: $PKG_DIR" >&2; exit 1; }
[[ -f "$SPEC_FILE" ]] || { echo "ERROR: Spec file not found: $SPEC_FILE" >&2; exit 1; }

echo "=== Fetching sources for ${PKG} ==="
cd "$PKG_DIR"
spectool -g -C "$PKG_DIR" "$SPEC_FILE"

echo "=== Running mock (${TARGET}) using ${MOCK_CFG} ==="
mock -r "$MOCK_CFG" \
  --spec "$SPEC_FILE" \
  --sources "$PKG_DIR" \
  "${EXTRA_ARGS[@]}"

# Mirror built RPMs into ~/rpmbuild/RPMS/${TARGET} and refresh local repo metadata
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
