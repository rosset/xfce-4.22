%global xfceversion 4.21

%global namespc Libxfce4ui

Name:           libxfce4ui
Version:        4.21.11
Release:        %autorelease
Summary:        Commonly used Xfce widgets

# Automatically converted from old format: LGPLv2+ - review is highly recommended.
License:        LicenseRef-Callaway-LGPLv2+
URL:            http://xfce.org/
#VCS git:git://git.xfce.org/xfce/libxfce4ui
Source0:        https://archive.xfce.org/xfce/4.22pre1/src/%{name}-%{version}.tar.xz

# Relax libgtop requirement: 2.41.3 not available in the target release
Patch1:         %{name}-%{version}-libgtop-version.patch


BuildRequires:  gcc-c++
BuildRequires:  libSM-devel
BuildRequires:  pkgconfig(libxfce4util-1.0) >= %{xfceversion}
BuildRequires:  pkgconfig(libxfconf-0) >= %{xfceversion}
BuildRequires:  pkgconfig(libstartup-notification-1.0) >= 0.4
BuildRequires:  gtk-doc
BuildRequires:  desktop-file-utils
BuildRequires:  gtk3-devel
BuildRequires:  gettext
BuildRequires:  gobject-introspection-devel
BuildRequires:  vala
BuildRequires:  meson
BuildRequires:  libgtop2-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  libgudev1-devel
BuildRequires:  libepoxy-devel

%description
Libxfce4ui is used to share commonly used Xfce widgets among the Xfce
applications.


%package -n     xfce4-about
Summary:        Xfce 4 'About' dialog

%description -n xfce4-about
This package contains the 'About Xfce' dialog with info on the desktop
environment, it's contributors, and it's licensing.


%package        devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       gtk3-devel
Requires:       libxfce4util-devel
Requires:       pkgconfig

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.


%prep
%autosetup

%build
%meson -Dgtk-doc=false
%meson_build

%install
%meson_install

# fix permissions for installed libraries
chmod 755 %{buildroot}%{_libdir}/*.so

find %{buildroot} -name '*.la' -exec rm -f {} ';'
%find_lang %{name}

# Move xfce4-about to the 'Documentation' category
desktop-file-install \
  --delete-original \
  --remove-category=X-Xfce-Toplevel \
  --add-category=Documentation \
  --add-category=System \
  --dir=%{buildroot}%{_datadir}/applications \
  %{buildroot}%{_datadir}/applications/xfce4-about.desktop


%ldconfig_scriptlets


%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS THANKS
%config(noreplace) %{_sysconfdir}/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml
%{_libdir}/*.so.*
%{_libdir}/girepository-1.0/%{namespc}-2.0.typelib
%{_datadir}/gir-1.0/%{namespc}-2.0.gir
%{_datadir}/vala/vapi/%{name}-2.deps
%{_datadir}/vala/vapi/%{name}-2.vapi
%{_bindir}/xfce-open
%{_bindir}/xfce-desktop-item-edit
%{_libdir}/girepository-1.0/Libxfce4kbdprivate-3.0.typelib
%{_datadir}/gir-1.0/Libxfce4kbdprivate-3.0.gir
%{_datadir}/pixmaps/libxfce4ui/*

%files -n xfce4-about
%{_bindir}/xfce4-about
%{_datadir}/applications/xfce4-about.desktop
%{_datadir}/icons/hicolor/*/apps/*xfce*

%files devel
%doc TODO
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc

%changelog
%autochangelog
