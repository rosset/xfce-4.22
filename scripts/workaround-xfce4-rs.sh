cd ~/rpmbuild/my/xfce-4.22

# Build SRPM locally (bundles Source0 + Source1)
rpmbuild -bs \
  --define "_sourcedir $(pwd)/xfce4-rs" \
  --define "_specdir $(pwd)/xfce4-rs" \
  --define "_srcrpmdir /tmp" \
  xfce4-rs/xfce4-rs.spec

# Test build in mock for Fedora Rawhide (using your Copr repo for Xfce 4.22 deps)

mock -r fedora-rawhide-x86_64 \
  --addrepo https://download.copr.fedorainfracloud.org/results/filiperosset/xfce-4.22/fedora-rawhide-x86_64/ \
  /tmp/xfce4-rs-0.3.0-1.*.src.rpm


# Upload and build in Copr on Fedora 45 & Rawhide
# copr-cli build filiperosset/xfce-4.22 \
#  -r fedora-45-x86_64 -r fedora-45-aarch64 \
#  -r fedora-rawhide-x86_64 -r fedora-rawhide-aarch64 \
#  /tmp/xfce4-rs-0.3.0-1.*.src.rpm

