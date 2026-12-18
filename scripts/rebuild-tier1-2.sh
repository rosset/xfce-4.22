cd ~/rpmbuild/my/xfce-4.22

CHROOTS="-r fedora-45-x86_64 -r fedora-45-aarch64 -r fedora-rawhide-x86_64 -r fedora-rawhide-aarch64"
SLEEP_SEC=60

for tier in 1 2 ; do
  echo "=============================="
  echo "=== Starting Tier ${tier} (SERIAL) ==="
  echo "=============================="
  awk -v t="$tier" '
    $0 ~ "^#[[:space:]]*Tier[[:space:]]+" t "([^0-9]|$)" { in_t=1; next }
    /^#[[:space:]]*Tier[[:space:]]/ { in_t=0 }
    in_t && $0 !~ /^[[:space:]]*(#|$)/ { gsub(/^[[:space:]]+|[[:space:]]+$/, ""); print }
  ' build-tiers.txt | while read -r pkg; do
    echo ">>> [Tier ${tier}] Building ${pkg} (waiting for completion)..."
    copr-cli buildscm filiperosset/xfce-4.22 \
      --clone-url https://github.com/rosset/xfce-4.22.git \
      --subdir "${pkg}" \
      --spec "${pkg}.spec" \
      --method make_srpm \
      $CHROOTS
    echo ">>> Sleeping ${SLEEP_SEC}s before next submission..."
    sleep "$SLEEP_SEC"
  done
done

