#!/usr/bin/env bash
set -euo pipefail

WORKDIR="${HOME}/rpmbuild/my/xfce-4.22"
REMOTE_URL="https://github.com/rosset/xfce-4.22.git"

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

echo "=== 1. Pulling Fedora Rawhide dist-git skeleton into ${WORKDIR} ==="
TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

for pkg in "${PKGS[@]}"; do
  if [[ -d "${WORKDIR}/${pkg}" ]]; then
    echo "    Skipping ${pkg} (already exists)"
    continue
  fi

  echo "--> Fetching ${pkg} (rawhide)..."
  if command -v fedpkg >/dev/null 2>&1; then
    (cd "$TMPDIR" && fedpkg clone --anonymous --branch rawhide "rpms/${pkg}" >/dev/null)
  else
    git clone --depth 1 --branch rawhide "https://src.fedoraproject.org/rpms/${pkg}.git" "${TMPDIR}/${pkg}" >/dev/null
  fi

  mkdir -p "${WORKDIR}/${pkg}"
  rsync -a --exclude='.git' "${TMPDIR}/${pkg}/" "${WORKDIR}/${pkg}/"
done

echo "=== 2. Writing repo metadata files ==="
cat <<'EOF' > "${WORKDIR}/.gitignore"
# Build artifacts & tarballs
*.tar.*
*.tgz
*.zip
*.rpm
*.src.rpm
build/
results/
.build/
EOF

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

cat <<'EOF' > "${WORKDIR}/README.md"
# xfce-4.22

RPM packaging repository for **Xfce 4.22** (pre-release / 4.22 Pre1) and **LightDM**, targeting Fedora Rawhide and EL10/OL10 via Copr.

- **Depends on:** `filiperosset/xorg-26.1` for Xorg 26.1.0 X11 session support on EL10/OL10.
- **Build order:** See `build-tiers.txt` (Tier 0 → Tier 3).
- **Upstream notes:** Xfce 4.22 Pre1 (feature and string freeze, December 2026) migrates core components to Meson and marks `exo`'s final release.
EOF

echo "=== 3. Initializing Git repository ==="
if [[ ! -d "${WORKDIR}/.git" ]]; then
  git init -b main
fi

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "$REMOTE_URL"
else
  git remote add origin "$REMOTE_URL"
fi

git add .
git commit -m "Initial skeleton: Fedora Rawhide Xfce + LightDM specs and tier order"

echo ""
echo "=== Done! Repo ready at ${WORKDIR} ==="
echo "Make sure the empty repo exists at https://github.com/rosset/xfce-4.22, then run:"
echo "  cd ${WORKDIR} && git push -u origin main"
