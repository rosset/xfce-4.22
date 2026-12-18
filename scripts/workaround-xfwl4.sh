cd ~/rpmbuild/my/xfce-4.22/xfwl4

# Make sure Source0 (xfwl4-4.21.3.tar.xz) is also in this directory
spectool -g -C . xfwl4.spec

# Build the SRPM (bundles the local vendor tarball inside it)
rpmbuild -bs \
  --define "_sourcedir $(pwd)" \
  --define "_specdir $(pwd)" \
  --define "_srcrpmdir /tmp" \
  xfwl4.spec

# Upload and build in Copr on Fedora 45 & Rawhide
copr-cli build filiperosset/xfce-4.22 \
  -r fedora-45-x86_64 -r fedora-45-aarch64 \
  -r fedora-rawhide-x86_64 -r fedora-rawhide-aarch64 \
  /tmp/xfwl4-4.21.3-*.src.rpm

