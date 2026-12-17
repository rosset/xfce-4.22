#!/usr/bin/env bash
set -euo pipefail

COPR_PROJECT="${COPR_PROJECT:-filiperosset/xfce-4.22}"
CHROOTS_CSV="${CHROOT:-epel-10-x86_64,epel-10-aarch64,fedora-45-x86_64,fedora-45-aarch64,fedora-rawhide-x86_64,fedora-rawhide-aarch64}"
WORKDIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TIERS_FILE="${WORKDIR}/build-tiers.txt"
GITHUB_REPO="${GITHUB_REPO:-https://github.com/rosset/xfce-4.22.git}"
ONLY_TIER=""
ONLY_PKGS=()
DRY_RUN=0
FORCE=0

usage() {
  echo "Usage: $(basename "$0") [-p OWNER/NAME] [-c CHROOT1,CHROOT2] [-t N] [--pkg NAME]... [-n] [--force]"
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -p|--project) COPR_PROJECT="$2"; shift 2 ;;
    -c|--chroot)  CHROOTS_CSV="$2"; shift 2 ;;
    -t|--tier)    ONLY_TIER="$2"; shift 2 ;;
    --pkg|--package) ONLY_PKGS+=("$2"); shift 2 ;;
    -f|--file)    TIERS_FILE="$2"; shift 2 ;;
    -n|--dry-run) DRY_RUN=1; shift ;;
    --force)      FORCE=1; shift ;;
    -h|--help)    usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 1 ;;
  esac
done

pkg_selected() {
  local target="$1"
  [[ ${#ONLY_PKGS[@]} -eq 0 ]] && return 0
  local p
  for p in "${ONLY_PKGS[@]}"; do
    [[ "$p" == "$target" ]] && return 0
  done
  return 1
}

IFS=',' read -r -a CHROOTS <<< "$CHROOTS_CSV"
CHROOT_ARGS=()
for ch in "${CHROOTS[@]}"; do
  ch="${ch#"${ch%%[![:space:]]*}"}"; ch="${ch%"${ch##*[![:space:]]}"}"
  [[ -n "$ch" ]] && CHROOT_ARGS+=(--chroot "$ch")
done

[[ ${#CHROOT_ARGS[@]} -gt 0 ]] || { echo "ERROR: no chroots specified" >&2; exit 1; }
[[ -f "$TIERS_FILE" ]] || { echo "ERROR: missing $TIERS_FILE" >&2; exit 1; }
command -v copr-cli >/dev/null 2>&1 || { echo "ERROR: copr-cli not found" >&2; exit 1; }

get_copr_state() {
  local pkg="$1"
  local ch="$2"
  copr-cli get-package "$COPR_PROJECT" --name "$pkg" --with-latest-chroot-build 2>/dev/null \
    | python3 -c "
import json, sys
ch = sys.argv[1]
try:
    d = json.load(sys.stdin)
    builds = d.get('builds', {}).get('latest', {})
    if isinstance(builds, dict) and ch in builds:
        print(builds[ch].get('state', 'none'))
    elif isinstance(builds, dict) and 'state' in builds:
        print(builds['state'])
    else:
        print('none')
except Exception:
    print('none')
" "$ch" 2>/dev/null || echo "none"
}

submit_tier() {
  local tier_name="$1"; shift
  local pkgs=("$@")
  [[ ${#pkgs[@]} -eq 0 ]] && return 0

  if [[ -n "$ONLY_TIER" && ! "$tier_name" =~ ^Tier[[:space:]]+${ONLY_TIER}([[:space:]]|$) ]]; then
    return 0
  fi

  local matched_pkgs=()
  for pkg in "${pkgs[@]}"; do
    pkg_selected "$pkg" && matched_pkgs+=("$pkg")
  done
  [[ ${#matched_pkgs[@]} -eq 0 ]] && return 0

  echo ""; echo "=== ${tier_name} (${#matched_pkgs[@]} packages) ==="
  local to_build=() build_ids=()
  for pkg in "${matched_pkgs[@]}"; do
    local spec="${WORKDIR}/${pkg}/${pkg}.spec"
    [[ -f "$spec" ]] || { echo "[WARN] Missing $spec, skipping"; continue; }

    if [[ "$FORCE" -eq 0 ]]; then
      local all_done=1 any_running=0
      for ch in "${CHROOTS[@]}"; do
        local state; state="$(get_copr_state "$pkg" "$ch")"
        if [[ "$state" =~ ^(running|pending|importing)$ ]]; then
          any_running=1; all_done=0
        elif [[ "$state" != "succeeded" ]]; then
          all_done=0
        fi
      done
      [[ "$all_done" -eq 1 ]] && { echo "[SKIP] ${pkg}: succeeded in ${CHROOTS_CSV}"; continue; }
      [[ "$any_running" -eq 1 ]] && { echo "[WAIT] ${pkg}: build in progress"; continue; }
    fi
    to_build+=("$pkg")
  done

  [[ ${#to_build[@]} -eq 0 ]] && { echo "Nothing to submit."; return 0; }
  for pkg in "${to_build[@]}"; do
    echo "[BUILD] ${pkg} -> ${COPR_PROJECT} (${CHROOTS_CSV})"
    [[ "$DRY_RUN" -eq 1 ]] && continue
    local out bid
    out="$(copr-cli buildscm --method make_srpm "$COPR_PROJECT" --clone-url "$GITHUB_REPO" --subdir "$pkg" --spec "${pkg}.spec" "${CHROOT_ARGS[@]}" --nowait 2>&1)" || { echo "[ERROR] $out" >&2; exit 1; }
    echo "        $out"
    bid="$(echo "$out" | grep -oE 'Created builds: [0-9]+' | awk '{print $3}' || true)"
    [[ -n "$bid" ]] && build_ids+=("$bid")
  done

  if [[ "$DRY_RUN" -eq 0 && ${#build_ids[@]} -gt 0 ]]; then
    echo "Waiting on: ${build_ids[*]}"
    copr-cli watch-build "${build_ids[@]}"
  fi
}

current_tier=""
current_pkgs=()
while IFS= read -r line || [[ -n "$line" ]]; do
  line="${line#"${line%%[![:space:]]*}"}"
  line="${line%"${line##*[![:space:]]}"}"
  if [[ "$line" =~ ^#[[:space:]]*(Tier[[:space:]].*)$ ]]; then
    local_tier="${BASH_REMATCH[1]}"
    [[ -n "$current_tier" ]] && submit_tier "$current_tier" "${current_pkgs[@]}"
    current_tier="$local_tier"; current_pkgs=()
  elif [[ -n "$line" && ! "$line" =~ ^# ]]; then
    current_pkgs+=("$line")
  fi
done < "$TIERS_FILE"
[[ -n "$current_tier" ]] && submit_tier "$current_tier" "${current_pkgs[@]}"
echo "=== Done for ${COPR_PROJECT} (${CHROOTS_CSV}) ==="
