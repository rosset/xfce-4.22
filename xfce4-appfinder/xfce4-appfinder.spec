%global xfceversion 4.21

Name:           xfce4-appfinder
Version:        4.21.3
Release:        %autorelease
Summary:        Appfinder for the Xfce4 Desktop Environment

License:        GPL-2.0-or-later
URL:            https://www.xfce.org/
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz

BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  garcon-devel >= %{xfceversion}
BuildRequires:  gettext
BuildRequires:  glib2-devel >= 2.80.0
BuildRequires:  gtk3-devel >= 3.24.41
BuildRequires:  libappstream-glib
BuildRequires:  libxfce4ui-devel >= %{xfceversion}
BuildRequires:  libxfce4util-devel >= %{xfceversion}
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconf
BuildRequires:  xfconf-devel >= %{xfceversion}

%description
xfce-appfinder shows system wide installed applications.


%prep
%autosetup


%build
%meson
%meson_build


%install
%meson_install

desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/xfce4-run.desktop

appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/org.xfce.%{name}.appdata.xml

%find_lang %{name}


%files -f %{name}.lang
%license COPYING
%doc TODO NEWS AUTHORS
%{_bindir}/xfce4-appfinder
%{_bindir}/xfrun4
%{_datadir}/applications/xfce4-*.desktop
%{_datadir}/icons/hicolor/*/apps/org.xfce.appfinder*
%{_metainfodir}/org.xfce.%{name}.appdata.xml

%changelog
%autochangelog
