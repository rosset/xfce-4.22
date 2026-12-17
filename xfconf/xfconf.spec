Name:           xfconf
Version:        4.21.3
Release:        %autorelease
Summary:        Hierarchical configuration system for Xfce

License:        GPL-2.0-or-later
URL:            http://www.xfce.org/
Source: https://archive.xfce.org/xfce/4.22pre1/src/xfconf-4.21.3.tar.xz

# EPEL 10 ships gobject-introspection 1.79.1; upstream requires >= 1.80.1
Patch1: 0001-lower-gobject-introspection-version-requirement.patch

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  glib2-devel
BuildRequires:  pkgconfig(libxfce4util-1.0) >= 4.21.0
BuildRequires:  gettext
BuildRequires:  gobject-introspection-devel
BuildRequires:  vala
BuildRequires:  systemd-rpm-macros

Requires:       dbus

%description
Xfconf is a hierarchical (tree-like) configuration system where the
immediate child nodes of the root are called "channels".  All settings
beneath the channel nodes are called "properties."

%package        devel
Summary:        Development tools for xfconf
Requires:       %{name} = %{version}-%{release}
Requires:       pkgconfig
Requires:       glib2-devel
Obsoletes:      libxfce4mcs-devel < 4.4.3-3
Obsoletes:      xfce-mcs-manager-devel < 4.4.3-3

%description devel
This package includes the libraries and header files you will need
to compile applications for xfconf.

%prep
%autosetup -p1

%build
%meson -Dtests=false -Dgtk-doc=false
%meson_build

%install
%meson_install

%find_lang %{name}

%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS
%{_libdir}/lib*.so.*
%{_bindir}/xfconf-query
%{_libdir}/xfce4/xfconf/
%{_libdir}/girepository-1.0/Xfconf-0.typelib
%{_datadir}/vala/vapi/libxfconf-0.deps
%{_datadir}/vala/vapi/libxfconf-0.vapi
%{_datadir}/dbus-1/services/org.xfce.Xfconf.service
%{_datadir}/gir-1.0/Xfconf-0.gir
%{_datadir}/bash-completion/completions/xfconf-query
%{_userunitdir}/xfconfd.service

%files devel
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/xfce4/xfconf-0
%{_libdir}/gio/modules/libxfconfgsettingsbackend.so

%changelog
%autochangelog
