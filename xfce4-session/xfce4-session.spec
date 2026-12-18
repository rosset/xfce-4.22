# VCS   https://gitlab.xfce.org/xfce/xfce4-session.git

%global xfceversion 4.21

Name:           xfce4-session
Version:        4.21.3
Release:        %autorelease
Summary:        Xfce session manager

License:        GPL-2.0-or-later
URL:            https://www.xfce.org/
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz
# Add a xfce-mimeapps.list to allow setting mime handlers for Xfce apps
Source2:        xfce-mimeapps.list

# Patch startxfce4 to keep it on the same vty for logind
# https://bugzilla.redhat.com/show_bug.cgi?id=1117682
Patch1:         xfce-session-%{xfceversion}-startxfce4.patch

BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  glib2-devel >= 2.80.0
BuildRequires:  gobject-introspection-devel
BuildRequires:  gtk-layer-shell-devel >= 0.8.2
BuildRequires:  gtk3-devel >= 3.24.41
BuildRequires:  iceauth
BuildRequires:  libICE-devel
BuildRequires:  libSM-devel
BuildRequires:  libX11-devel
BuildRequires:  libwnck3-devel >= 3.10.0
BuildRequires:  libxfce4ui-devel >= %{xfceversion}
BuildRequires:  libxfce4util-devel >= %{xfceversion}
BuildRequires:  libxfce4windowing-devel >= %{xfceversion}
BuildRequires:  meson
BuildRequires:  polkit-devel
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  vala
BuildRequires:  xfconf-devel >= %{xfceversion}
BuildRequires:  xrdb
BuildRequires:  xset

Requires:       exo
Requires:       iceauth
Requires:       systemd >= 195
Requires:       xfce-polkit >= 0.2-2
Requires:       xrdb
Requires:       xset
# Need this to pull in the right imsettings in groupinstalls
# See https://bugzilla.redhat.com/show_bug.cgi?id=1349743
Suggests:       imsettings-xfce
Suggests:       xfce4-screensaver

%description
xfce4-session is the session manager for the Xfce desktop environment.

%package devel
Summary:        Development files for libxfce4session-client
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for libxfce4session-client.

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

# remove xscreensaver autostart file
rm -fr %{buildroot}%{_sysconfdir}/xdg/autostart/xscreensaver.desktop

# Remove non-standard hye locale to prevent invalid-lc-messages-dir rpmlint error
rm -rf %{buildroot}%{_datadir}/locale/hye

# Make xinitrc executable as it has a shebang and is meant to be run
chmod 755 %{buildroot}%{_sysconfdir}/xdg/xfce4/xinitrc

%find_lang %{name}

# install our xfce-mimeapps.list file to set mime handlers
mkdir -p %{buildroot}%{_datadir}/applications
cp -a %{SOURCE2} %{buildroot}%{_datadir}/applications/xfce-mimeapps.list

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/xfce4-session-settings.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/xfce4-session-logout.desktop

%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS
%doc doc/FAQ doc/NEWS.pre-4.3 doc/README.Kiosk
%dir %{_sysconfdir}/xdg/xfce4
%config(noreplace) %{_sysconfdir}/xdg/xfce4/Xft.xrdb
%{_sysconfdir}/xdg/xfce4/xinitrc
%dir %{_sysconfdir}/xdg/xfce4/xfconf
%dir %{_sysconfdir}/xdg/xfce4/xfconf/xfce-perchannel-xml
%config(noreplace) %{_sysconfdir}/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-session.xml
%{_bindir}/startxfce4
%{_bindir}/xfce4-session
%{_bindir}/xfce4-session-logout
%{_bindir}/xfce4-session-settings
%{_bindir}/xflock4
%dir %{_libdir}/xfce4/session/
%{_libdir}/xfce4/session/xfsm-shutdown-helper
%{_datadir}/xdg-desktop-portal/xfce-portals.conf
%{_datadir}/applications/*.desktop
%{_datadir}/applications/xfce-mimeapps.list
%{_datadir}/xsessions/xfce.desktop
%{_datadir}/icons/hicolor/*/*/*
%{_datadir}/polkit-1/actions/org.xfce.session.policy
%{_mandir}/man1/*
%{_libdir}/libxfce4session-client-1.so.0*

%files devel
%{_includedir}/xfce4/libxfce4session-client-1/*
%{_libdir}/libxfce4session-client-1.so
%{_libdir}/pkgconfig/libxfce4session-client-1.pc
%{_libdir}/girepository-1.0/Libxfce4sessionclient-1.0.typelib
%{_datadir}/gir-1.0/Libxfce4sessionclient-1.0.gir
%{_datadir}/vala/vapi/libxfce4session-client-1.vapi
%{_datadir}/vala/vapi/libxfce4session-client-1.deps

%changelog
%autochangelog
