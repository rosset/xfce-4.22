%global xfceversion 4.20

Name:           xfce4-mixer
Version:        4.20.1
Release:        %autorelease
Summary:        Volume control plugin for the Xfce 4 panel

License:        GPL-2.0-or-later
URL:            https://docs.xfce.org/apps/xfce4-mixer/start
Source0:        https://archive.xfce.org/src/apps/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig(glib-2.0) >= 2.66.0
BuildRequires:  pkgconfig(gthread-2.0) >= 2.66.0
BuildRequires:  pkgconfig(gtk+-3.0) >= 3.24.0
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(libxfce4ui-2) >= %{xfceversion}
BuildRequires:  pkgconfig(libxfce4util-1.0) >= %{xfceversion}
BuildRequires:  pkgconfig(libxfce4panel-2.0) >= %{xfceversion}
BuildRequires:  pkgconfig(libxfconf-0) >= %{xfceversion}
BuildRequires:  pkgconfig(keybinder-3.0)
BuildRequires:  pkgconfig(libpulse-mainloop-glib)
BuildRequires:  alsa-lib-devel
BuildRequires:  gettext
%if 0%{?rhel}
BuildRequires:  pulseaudio-libs-devel
%endif

Requires:       xfce4-panel%{?_isa} >= %{xfceversion}

%description
The Xfce mixer is a volume control application for the Xfce Desktop Environment.
It provides both a volume control plugin for the Xfce Panel and a standalone
mixer application.

%prep
%autosetup -p1

%build
%meson \
  -Dkeybinder=enabled \
  -Dpulse=enabled \
  -Dalsa=enabled \
  -Dsndio=disabled
%meson_build

%install
%meson_install

%find_lang %{name}

%files -f %{name}.lang
%doc NEWS README.md
%license COPYING
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_libdir}/xfce4/panel/plugins/libmixer.so
%{_datadir}/xfce4/panel/plugins/mixer.desktop
%{_datadir}/xfce4/mixer/

%changelog
%autochangelog
