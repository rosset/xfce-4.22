%global xfceversion 4.21
%global namespc Libxfce4util

Name:           libxfce4util
Version:        4.21.2
Release:        %autorelease
Summary:        Utility library for the Xfce4 desktop environment

License:        LGPL-2.0-or-later
URL:            http://www.xfce.org/
Source: https://archive.xfce.org/xfce/4.22pre1/src/libxfce4util-4.21.2.tar.xz
#VCS: git:git://git.xfce.org/xfce/libxfce4util

# EPEL 10 ships gobject-introspection 1.79.1; upstream requires >= 1.80.1
# only as a version check (gnome.generate_gir does not use the dependency).
Patch0: libxfce4util-4.21.2-gir-version.patch

BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(glib-2.0) >= 2.80.0
BuildRequires:  gettext
BuildRequires:  gobject-introspection-devel
BuildRequires:  vala

%description
This package includes basic utility non-GUI functions for Xfce4.

%package devel
Summary: Development tools for libxfce4util library
Requires: %{name} = %{version}-%{release}
Requires: glib2-devel
Requires: gtk3-devel
Requires: pkgconfig

%description devel
This package includes header files for the libxfce4util library.

%prep
%autosetup -p1

%build
%meson \
  -Dintrospection=true \
  -Dvala=enabled \
  -Dgtk-doc=false
%meson_build

%install
%meson_install

%find_lang %{name}

%ldconfig_scriptlets

%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS
%{_libdir}/lib*.so.*
%{_sbindir}/xfce4-kiosk-query
%{_libdir}/girepository-1.0/%{namespc}-1.0.typelib
%{_datadir}/gir-1.0/%{namespc}-1.0.gir
%{_datadir}/vala/vapi/%{name}-1.0.vapi
%{_datadir}/vala/vapi/%{name}-1.0.deps

%files devel
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/xfce4

%changelog
%autochangelog
