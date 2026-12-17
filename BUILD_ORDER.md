# Xfce 4.22 + LightDM Build Order

Repository: `filiperosset/xfce-4.22`  
External dependency: `copr://filiperosset/xorg-26.1` (provides `Xorg` / X.Org Server 26.1.0 for EL10/OL10)  
Target chroots: `epel-10-x86_64`, `fedora-rawhide-x86_64`

Each tier must finish and publish to Copr before the next tier starts so `-devel` packages resolve in mock chroots.

| Tier | Package(s) | Role |
| :--- | :--- | :--- |
| **Tier 0** | `xfce4-dev-tools` | Build macros and developer tools |
| **Tier 1** | `libxfce4util` → `xfconf` → `libxfce4ui` → `garcon` → `exo` → `libxfce4windowing` | Core libraries (`exo` is retained as legacy/final 4.22 release) |
| **Tier 2** | `lightdm`, `lightdm-gtk`, `xfce4-panel`, `xfwm4`, `xfdesktop`, `xfce4-settings`, `xfce4-session`, `xfce4-appfinder` | Display manager & core X11 desktop (`xfce4-session` provides `/usr/share/xsessions/xfce.desktop`) |
| **Tier 3** | `Thunar`, `thunar-volman`, `tumbler`, `xfce4-power-manager`, `xfce4-terminal`, `xfce4-notifyd` | File manager, apps, and desktop daemons (note capital-T `Thunar`) |

## Usage

```bash
# Dry run all tiers
./scripts/build-tiers.sh --dry-run

# Run a single tier
./scripts/build-tiers.sh --tier 0
./scripts/build-tiers.sh --tier 1

# Target Fedora Rawhide instead of EL10
./scripts/build-tiers.sh -c fedora-rawhide-x86_64 --tier 0
