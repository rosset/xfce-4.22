# xfce-4.22

RPM packaging repository for **Xfce 4.22** (pre-release / 4.22 Pre1)  targeting Fedora Rawhide and F45.
Status: WIP

plus **LightDM**, targeting EPEL10 via Copr => *on-hold for now, isn't ready*
- **Depends on:** `filiperosset/xorg-26.1` for Xorg 26.1.0 X11 session support on EPEL
- **Build order:** See `build-tiers.txt` (Tier 0 → Tier 4).
- **Upstream notes:** Xfce 4.22 Pre1 (feature and string freeze, December 2026) migrates
core components to Meson and marks `exo`'s final release.
