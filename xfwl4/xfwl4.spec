%global xfceversion 4.21

Name:           xfwl4
Version:        4.21.3
Release:        %autorelease
Summary:        Wayland compositor for Xfce

License:        GPL-2.0-or-later
URL:            https://gitlab.xfce.org/xfce/xfwl4
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz
# Vendored cargo dependencies (sealed chroot has no network access)
Source1:        %{name}-%{version}-cargo-vendor.tar.xz

# Xfce 4.22 Wayland compositor requires newer pixman than EL10 ships (0.43.4)
BuildRequires:  meson >= 0.61.0
BuildRequires:  ninja-build
BuildRequires:  cmake
BuildRequires:  libxfce4ui-devel
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(libseat)
BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(pixman-1) >= 0.44.0
BuildRequires:  pkgconfig(wayland-server) >= 1.22
BuildRequires:  pkgconfig(wayland-protocols) >= 1.45
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glib-2.0) >= 2.80.0
BuildRequires:  pkgconfig(libxfce4util-1.0)
BuildRequires:  pkgconfig(libxfconf-0)

%description
xfwl4 is the Wayland compositor developed for the Xfce 4.22 desktop
environment, designed to work alongside Xfwm4 (X11).

%prep
%autosetup -p1
# Install vendored cargo sources so the build works offline
mkdir -p .cargo
tar xf %{SOURCE1} --strip-components=0 -C .

%build
%meson
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md NEWS
%{_bindir}/xfwl4
%{_datadir}/wayland-sessions/xfwl4*.desktop
%{_datadir}/icons/hicolor/scalable/apps/xfce4-xfwl4.svg
%{_datadir}/xfce4/xfwl4/defaults
%{_datadir}/locale/*/LC_MESSAGES/xfwl4.mo

%changelog
%autochangelog
