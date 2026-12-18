%global xfceversion 4.21
%global debug_package %{nil}

Name:           thunar-volman
Version:        4.21.0
Release:        %autorelease
Summary:        Automatic management of removable drives and media for Thunar
License:        GPL-2.0-or-later
URL:            https://goodies.xfce.org/projects/thunar-plugins/%{name}
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  glib2-devel >= 2.80.0
BuildRequires:  gtk3-devel >= 3.24.41
BuildRequires:  libgudev1-devel >= 238
BuildRequires:  libnotify-devel >= 0.8.3
BuildRequires:  libxfce4ui-devel >= 4.21.8
BuildRequires:  libxfce4util-devel >= %{xfceversion}
BuildRequires:  xfconf-devel >= %{xfceversion}
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  meson
BuildRequires:  ninja-build
Requires:       Thunar >= %{xfceversion}

%description
The Thunar Volume Manager is an extension for the Thunar file manager, which
enables automatic management of removable drives and media. For example, if
thunar-volman is installed and configured properly, and you plug in your
digital camera, it will automatically launch your preferred photo application
and import the new pictures from the camera into your photo collection.


%prep
%autosetup


%build
%meson
%meson_build


%install
%meson_install

# rpmlint rejects the obsolete 'hye' locale code; upstream po/ still ships hye.po
rm -rf %{buildroot}%{_localedir}/hye

%find_lang %{name}

desktop-file-install \
%if (0%{?fedora} && 0%{?fedora} < 19) || (0%{?rhel} && 0%{?rhel} < 7)
    --vendor fedora                        \
%endif
    --dir ${RPM_BUILD_ROOT}%{_datadir}/applications         \
    --add-only-show-in=XFCE                                 \
    --delete-original                                       \
    ${RPM_BUILD_ROOT}%{_datadir}/applications/%{name}-settings.desktop


%files -f %{name}.lang
%doc AUTHORS NEWS README.md THANKS
%license COPYING
%{_bindir}/thunar-volman
%{_bindir}/thunar-volman-settings
%{_datadir}/icons/*/*/*/*
%{_datadir}/applications/*thunar-volman-settings.desktop


%changelog
%autochangelog
