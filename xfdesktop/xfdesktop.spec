%global xfceversion 4.21

Name:           xfdesktop
Version:        4.21.2
Release:        %autorelease
Summary:        Desktop manager for the Xfce Desktop Environment

License:        GPL-2.0-or-later
URL:            https://www.xfce.org/
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  glib2-devel
BuildRequires:  gtk3-devel
BuildRequires:  gtk-layer-shell-devel
BuildRequires:  gstreamer1-devel
BuildRequires:  gstreamer1-plugins-base
BuildRequires:  gstreamer1-plugins-good-gtk
BuildRequires:  libX11-devel
BuildRequires:  libxfce4ui-devel >= %{xfceversion}
BuildRequires:  libxfce4util-devel >= %{xfceversion}
BuildRequires:  libxfce4windowing-devel >= 4.20.6
BuildRequires:  xfce4-session-devel >= %{xfceversion}
BuildRequires:  xfconf-devel >= %{xfceversion}
BuildRequires:  garcon-devel >= 0.1.2
BuildRequires:  Thunar-devel >= 1.8.0
BuildRequires:  libnotify-devel >= 0.8.3
BuildRequires:  libyaml-devel
BuildRequires:  meson
BuildRequires:  desktop-file-utils

Requires:       xfwm4 >= %{xfceversion}
Requires:       xfce4-panel >= %{xfceversion}
Requires:       redhat-menus
Requires:       desktop-backgrounds-compat
%if 0%{?fedora} >= 37 && 0%{?fedora} < 43
Requires:       webp-pixbuf-loader%{?_isa}
%endif

%description
This package includes a desktop manager for the Xfce Desktop Environment.

%prep
%autosetup

%build
%meson \
  -Ddefault-backdrop-filename=%{_datadir}/backgrounds/images/default.jxl

%meson_build

%install
%meson_install

desktop-file-validate \
    %{buildroot}/%{_datadir}/applications/xfdesktop-settings.desktop

%find_lang %{name}

%files -f %{name}.lang
%license COPYING
%doc NEWS AUTHORS
%{_bindir}/*
%{_datadir}/applications/*
%{_datadir}/xfce4/applications/*
%{_datadir}/icons/hicolor/*/*/*
%{_datadir}/pixmaps/*
%{_datadir}/backgrounds/xfce
%{_mandir}/man1/*

%changelog
%autochangelog
