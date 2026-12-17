%global prerel pre1
%global xfceversion 4.22pre1

Name:           xfce4-dev-tools
Version:        4.21.4
Release:        %autorelease
Summary:        Xfce developer tools

License:        GPL-2.0-or-later
URL:            https://docs.xfce.org/xfce/xfce4-dev-tools/start
#VCS git:https://gitlab.xfce.org/xfce/xfce4-dev-tools.git
Source0:        https://archive.xfce.org/xfce/%{xfceversion}/src/%{name}-%{version}.tar.xz

BuildRequires:  docbook-style-xsl
BuildRequires:  gcc
BuildRequires:  gettext-devel
BuildRequires:  glib2-devel
BuildRequires:  intltool
BuildRequires:  libxslt-devel
BuildRequires:  meson

Requires:       autoconf
Requires:       automake
Requires:       gawk
Requires:       git
Requires:       glib2-devel
Requires:       grep
Requires:       intltool

%description
This package contains common tools required by Xfce developers and people
that want to build Xfce from Git.

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install

%files
%license COPYING
%doc AUTHORS HACKING NEWS
%{_bindir}/xfce-build
%{_bindir}/xfce-do-release
%{_bindir}/xfce-get-release-notes
%{_bindir}/xfce-get-translations
%{_bindir}/xfce-update-news
%{_bindir}/xdt-autogen
%{_bindir}/xdt-check-abi
%{_bindir}/xdt-csource
%{_bindir}/xdt-gen-visibility
%{_libdir}/cppcheck/cfg/xfce.cfg
%{_datadir}/aclocal/*
%{_mandir}/man1/xdt-csource.1*

%changelog
%autochangelog
