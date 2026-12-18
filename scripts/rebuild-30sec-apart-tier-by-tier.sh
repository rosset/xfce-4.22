cd ~/rpmbuild/my/xfce-4.22

CHROOTS="-r fedora-45-x86_64 -r fedora-45-aarch64 -r fedora-rawhide-x86_64 -r fedora-rawhide-aarch64"
SLEEP_SEC=30

for tier in 1 2 3 4; do
  echo "================================"
  echo "=== Starting Tier ${tier} (PARALLEL) ==="
  echo "================================"
  mapfile -t PKGS < <(awk -v t="$tier" '
    $0 ~ "^#[[:space:]]*Tier[[:space:]]+" t "([^0-9]|$)" { in_t=1; next }
    /^#[[:space:]]*Tier[[:space:]]/ { in_t=0 }
    in_t && $0 !~ /^[[:space:]]*(#|$)/ { gsub(/^[[:space:]]+|[[:space:]]+$/, ""); print }
  ' build-tiers.txt)

  BUILD_IDS=()
  for pkg in "${PKGS[@]}"; do
    echo ">>> [Tier ${tier}] Submitting ${pkg} (--nowait)..."
    out="$(copr-cli buildscm filiperosset/xfce-4.22 \
      --clone-url https://github.com/rosset/xfce-4.22.git \
      --subdir "${pkg}" \
      --spec "${pkg}.spec" \
      --method make_srpm \
      --nowait \
      $CHROOTS)"
    echo "$out"
    bid="$(printf '%s\n' "$out" | grep -oE 'Created builds: [0-9]+' | awk '{print $3}')"
    [[ -n "$bid" ]] && BUILD_IDS+=("$bid")
    echo ">>> Sleeping ${SLEEP_SEC}s before next submission..."
    sleep "$SLEEP_SEC"
  done

  if [[ ${#BUILD_IDS[@]} -gt 0 ]]; then
    echo ">>> Waiting for Tier ${tier} builds to complete: ${BUILD_IDS[*]}"
    copr-cli watch-build "${BUILD_IDS[@]}"
  fi
done

