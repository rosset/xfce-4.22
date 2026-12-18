%global xfceversion 4.21
%global namespc Garcon

Name:           garcon
Version:        4.21.1
Release:        %autorelease
Summary:        Implementation of the freedesktop.org menu specification

# garcon's source code is licensed under the LGPLv2+,
# while its documentation is licensed under the GFDL 1.1
# Automatically converted from old format: LGPLv2+ and GFDL - review is highly recommended.
License:        LicenseRef-Callaway-LGPLv2+ AND LicenseRef-Callaway-GFDL
URL:            https://xfce.org/
#VCS git:git://git.xfce.org/xfce/garcon
Source:         https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz
Source:         Documentation.directory
Patch:          garcon-4.21-fedora-menus.patch

BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(glib-2.0) >= 2.80.0
BuildRequires:  pkgconfig(libxfce4util-1.0) >= %{xfceversion}
BuildRequires:  pkgconfig(libxfce4ui-2) >= 4.20.0
BuildRequires:  pkgconfig(gtk+-3.0) >= 3.24.41
BuildRequires:  gtk-doc
BuildRequires:  gettext
BuildRequires:  gobject-introspection-devel
BuildRequires:  redhat-menus

%description
Garcon is an implementation of the freedesktop.org menu specification replacing
the former Xfce menu library libxfce4menu. It is based on GLib/GIO only and
aims at covering the entire specification except for legacy menus.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       pkgconfig(gtk+-3.0) >= 3.24.41
Requires:       pkgconfig

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.


%prep
%autosetup -p1


%build
%meson \
  -Dgtk-doc=true \
  -Dintrospection=true
%meson_build


%install
%meson_install

%find_lang %{name}
install -pm 644 %{SOURCE1} %{buildroot}%{_datadir}/desktop-directories

%check
# test-menu-parser and test-menu-spec resolve menus/xfce-applications.menu
# via garcon_config_lookup(), which checks g_get_user_config_dir()
# ($HOME/.config) first. The menu is only installed to the buildroot in
# %install (after %check), so stage it into the build user's config dir.
# redhat-menus provides /etc/xdg/menus/applications.menu for the parser test.
mkdir -p $HOME/.config/menus
cp data/xfce/xfce-applications.menu $HOME/.config/menus/
%meson_test

%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS
%config(noreplace) %{_sysconfdir}/xdg/menus/xfce-applications.menu
%{_libdir}/*.so.*
%{_libdir}/girepository-1.0/%{namespc}*
%{_datadir}/icons/hicolor/*/apps/org.xfce.garcon.png
%{_datadir}/gir-1.0/%{namespc}*
%{_datadir}/desktop-directories/*.directory

%files devel
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%doc %{_datadir}/gtk-doc/

%changelog
%autochangelog
