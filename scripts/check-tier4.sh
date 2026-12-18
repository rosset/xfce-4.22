cd ~/rpmbuild/my/xfce-4.22

copr-cli monitor filiperosset/xfce-4.22 \
  | python3 -c "
import json, sys, re

chroots = [
    'fedora-45-x86_64',
    'fedora-45-aarch64',
    'fedora-rawhide-x86_64',
    'fedora-rawhide-aarch64',
]

pkgs = []
in_t = False
with open('build-tiers.txt') as f:
    for line in f:
        s = line.strip()
        if re.match(r'^#\s*Tier\s+4([^0-9]|$)', s):
            in_t = True
            continue
        if re.match(r'^#\s*Tier\s+', s):
            in_t = False
        if in_t and s and not s.startswith('#'):
            pkgs.append(s)

data = json.load(sys.stdin)
status = {(item.get('name'), item.get('chroot')): item for item in data}

for pkg in pkgs:
    print(f'=== {pkg} ===')
    for ch in chroots:
        info = status.get((pkg, ch))
        if not info:
            print(f'  {ch:24s} none       (build -)')
        else:
            state = info.get('state', 'none')
            bid = info.get('build_id', '-')
            ver = info.get('pkg_version', '')
            print(f'  {ch:24s} {state:10s} (build {bid}) {ver}')
"

