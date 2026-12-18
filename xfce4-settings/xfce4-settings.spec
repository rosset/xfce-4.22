%global xfceversion 4.21

Name:           xfce4-settings
Version:        4.21.4
Release:        %autorelease
Summary:        Settings Manager for Xfce

License:        GPL-2.0-or-later
URL:            https://www.xfce.org/
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz
# Use Fedora theme and font settings
Patch10:        xfce4-settings-%{xfceversion}-fedora.patch

BuildRequires:  colord-devel
BuildRequires:  desktop-file-utils >= 0.7
BuildRequires:  exo-devel >= 0.5.0
BuildRequires:  garcon-devel >= %{xfceversion}
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  gtk-layer-shell-devel
BuildRequires:  intltool
BuildRequires:  libXrandr-devel
BuildRequires:  libcanberra-devel
BuildRequires:  libnotify-devel
BuildRequires:  libxfce4ui-devel >= %{xfceversion}
BuildRequires:  libxfce4util-devel >= %{xfceversion}
BuildRequires:  libxklavier-devel
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  make
BuildRequires:  cmake
BuildRequires:  wlr-protocols-devel
BuildRequires:  xfce4-session-devel >= %{xfceversion}
BuildRequires:  xfconf-devel >= %{xfceversion}
%ifnarch s390 s390x
BuildRequires:  xorg-x11-drv-libinput-devel
%endif

Requires:       xfconf

%description
This package includes the settings manager applications for the Xfce desktop. 

%prep
%autosetup -p0

%build
%meson -Dsound-settings=true -Dxorg-libinput=enabled
%meson_build

%install
%meson_install

%find_lang %{name}

%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS
%config(noreplace) %{_sysconfdir}/xdg/xfce4/xfconf/xfce-perchannel-xml/xsettings.xml
%config(noreplace) %{_sysconfdir}/xdg/autostart/xfsettingsd.desktop
%config(noreplace) %{_sysconfdir}/xdg/menus/xfce-settings-manager.menu
%config(noreplace) %{_sysconfdir}/xdg/xfce4/helpers.rc
%{_bindir}/xfce4-mime-helper
%{_bindir}/xfce4-*-settings
%{_bindir}/xfce4-settings-editor
%{_bindir}/xfce4-settings-manager
%{_bindir}/xfsettingsd
%{_bindir}/xfce4-find-cursor
%{_datadir}/applications/xfce*.desktop
%{_libdir}/xfce4
%{_libdir}/gtk-3.0/modules/libxfsettingsd-gtk-settings-sync.so
%{_datadir}/icons/hicolor/*/*/*xfce*
%{_datadir}/xfce4/helpers/*.desktop

%changelog
%autochangelog
