%global xfceversion 4.21

Name:           xfwl4
Version:        4.21.2
Release:        %autorelease
Summary:        Wayland compositor for Xfce

License:        GPL-2.0-or-later
URL:            https://gitlab.xfce.org/xfce/xfwl4
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz

# Xfce 4.22 Wayland compositor requires newer pixman than EL10 ships (0.43.4)
BuildRequires:  meson >= 0.61.0
BuildRequires:  ninja-build
BuildRequires:  cmake
BuildRequires:  libxfce4ui-devel
BuildRequires:  pkgconfig(libdisplay-info)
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

%build
%meson
%meson_build

%install
%meson_install

%files
%license COPYING
%doc README.md NEWS
%{_bindir}/xfwl4
%{_datadir}/wayland-sessions/xfwl4*.desktop

%changelog
%autochangelog
