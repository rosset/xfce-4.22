#!/usr/bin/env bash
set -euo pipefail

WORKDIR="${1:-${HOME}/rpmbuild/my/xfce-4.22}"
mkdir -p "$WORKDIR"
cd "$WORKDIR"

# Ordered Xfce + LightDM stack (Fedora Rawhide dist-git names)
PKGS=(
  # Tier 0: Build tools
  xfce4-dev-tools

  # Tier 1: Core libraries
  libxfce4util
  xfconf
  libxfce4ui
  garcon
  exo
  libxfce4windowing

  # Tier 2: Display manager & core desktop
  lightdm
  lightdm-gtk
  xfce4-panel
  xfwm4
  xfdesktop
  xfce4-settings
  xfce4-session
  xfce4-appfinder

  # Tier 3: Essential apps & daemons
  Thunar
  thunar-volman
  tumbler
  xfce4-power-manager
  xfce4-terminal
  xfce4-notifyd
)

echo "=== Pulling Fedora Rawhide dist-git skeleton into ${WORKDIR} ==="
TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

for pkg in "${PKGS[@]}"; do
  echo "--> Fetching ${pkg} (rawhide)..."
  if [[ -d "${WORKDIR}/${pkg}" ]]; then
    echo "    Skipping ${pkg} (already exists)"
    continue
  fi

  if command -v fedpkg >/dev/null 2>&1; then
    (cd "$TMPDIR" && fedpkg clone --anonymous --branch rawhide "rpms/${pkg}" >/dev/null)
  else
    git clone --depth 1 --branch rawhide "https://src.fedoraproject.org/rpms/${pkg}.git" "${TMPDIR}/${pkg}" >/dev/null
  fi

  # Copy skeleton without nested .git metadata
  mkdir -p "${WORKDIR}/${pkg}"
  rsync -a --exclude='.git' "${TMPDIR}/${pkg}/" "${WORKDIR}/${pkg}/"
done

# Write tier manifest for your Copr build script
cat <<'EOF' > "${WORKDIR}/build-tiers.txt"
# Tier 0 (build tools)
xfce4-dev-tools

# Tier 1 (base libraries)
libxfce4util
xfconf
libxfce4ui
garcon
exo
libxfce4windowing

# Tier 2 (display manager & core desktop)
lightdm
lightdm-gtk
xfce4-panel
xfwm4
xfdesktop
xfce4-settings
xfce4-session
xfce4-appfinder

# Tier 3 (apps & daemons)
thunar
thunar-volman
tumbler
xfce4-power-manager
xfce4-terminal
xfce4-notifyd
EOF

echo "=== Done! Skeleton ready in ${WORKDIR} ==="
echo "Next: review specs, initialize git, push to GitHub, and start Tier 0/1 builds in filiperosset/xfce-el10."


