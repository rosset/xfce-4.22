#!/usr/bin/env bash
set -euo pipefail

ACTION="${1:-}"
COPR_PROJECT="${COPR_PROJECT:-filiperosset/xfce-4.22}"
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_TIERS="${WORKDIR}/scripts/build-tiers.sh"

usage() {
  echo "Usage: $(basename "$0") <enable|disable>"
  echo ""
  echo "Toggles epel-10-x86_64 and epel-10-aarch64 on ${COPR_PROJECT} and in scripts/build-tiers.sh."
}

case "$ACTION" in
  enable)
    CHROOTS=(
      epel-10-x86_64
      epel-10-aarch64
      fedora-45-x86_64
      fedora-45-aarch64
      fedora-rawhide-x86_64
      fedora-rawhide-aarch64
    )
    ;;
  disable)
    CHROOTS=(
      fedora-45-x86_64
      fedora-45-aarch64
      fedora-rawhide-x86_64
      fedora-rawhide-aarch64
    )
    ;;
  -h|--help|"")
    usage
    [[ -z "$ACTION" ]] && exit 1 || exit 0
    ;;
  *)
    echo "ERROR: Invalid action '$ACTION' (expected 'enable' or 'disable')." >&2
    usage
    exit 1
    ;;
esac

CHROOTS_CSV="$(IFS=','; echo "${CHROOTS[*]}")"
CHROOT_ARGS=()
for ch in "${CHROOTS[@]}"; do
  CHROOT_ARGS+=(--chroot "$ch")
done

[[ -f "$BUILD_TIERS" ]] || { echo "ERROR: Missing $BUILD_TIERS" >&2; exit 1; }
command -v copr-cli >/dev/null 2>&1 || { echo "ERROR: copr-cli not found" >&2; exit 1; }

echo "=== Setting Copr chroots on ${COPR_PROJECT} (${ACTION}) ==="
copr-cli modify "$COPR_PROJECT" "${CHROOT_ARGS[@]}"

echo "=== Updating CHROOTS_CSV in ${BUILD_TIERS} ==="
sed -i "s|^CHROOTS_CSV=.*|CHROOTS_CSV=\"\${CHROOT:-${CHROOTS_CSV}}\"|" "$BUILD_TIERS"

echo "=== Done ==="
grep -n '^CHROOTS_CSV=' "$BUILD_TIERS"
