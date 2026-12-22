%global minorversion 2.8
%global xfceversion 4.20

Name:           xfce4-diskperf-plugin
Version:        2.8.1
Release:        %autorelease
Summary:        Disk performance plugin for the Xfce panel

# Automatically converted from old format: BSD - review is highly recommended.
License:        BSD-2-Clause
URL:            https://goodies.xfce.org/projects/panel-plugins/xfce4-diskperf-plugin
#VCS: git:git://git.xfce.org/panel-plugins/xfce4-diskperf-plugin
Source0:        https://archive.xfce.org/src/panel-plugins/%{name}/%{minorversion}/%{name}-%{version}.tar.xz

BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  libxfce4ui-devel >= %{xfceversion}
BuildRequires:  xfce4-panel-devel >= %{xfceversion}
BuildRequires:  meson
Requires:       xfce4-panel >= %{xfceversion}

%description
The DiskPerf plugin displays disk/partition performance (bytes transfered per
second) based on data provided by the kernel.

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install

# Upstream ships a bogus 'hye' locale (Transifex code; real Armenian is hy/hy_AM).
rm -f %{buildroot}%{_datadir}/locale/hye/LC_MESSAGES/%{name}.mo

%find_lang %{name}


%files -f %{name}.lang
%doc AUTHORS NEWS
%license COPYING
%{_libdir}/xfce4/panel/plugins/*.so
%{_datadir}/xfce4/panel/plugins/*.desktop


%changelog
* Thu Dec 25 2025 Filip Rosset <filiperosset@fedoraproject.org> - 2.8.1-1
- Update to 2.8.1

