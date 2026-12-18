%global minorversion 0.8
%global xfceversion 4.16

Name:           xfce4-datetime-plugin
Version:        0.8.2
Release:        %autorelease
Summary:        Date/time plugin for the Xfce panel

License:        GPL-2.0-or-later
URL:            https://goodies.xfce.org/projects/panel-plugins/%{name}
Source:         https://archive.xfce.org/src/archive/%{name}/%{minorversion}/%{name}-%{version}.tar.bz2

BuildRequires:  make
BuildRequires:  gcc-c++
BuildRequires:  libxfce4ui-devel >= %{xfceversion}
BuildRequires:  xfce4-panel-devel >= %{xfceversion}
BuildRequires:  gettext
BuildRequires:  intltool
Requires:       xfce4-panel >= %{xfceversion}

%description
An alternative clock plugin for the Xfce panel. A calendar appears when you 
left-click on it.


%prep
%autosetup


%build
%configure --disable-static
%make_build


%install
%make_install

# remove la file
find %{buildroot} -name '*.la' -exec rm -f {} ';'

# make sure debuginfo is generated properly
chmod -c +x %{buildroot}%{_libdir}/xfce4/panel/plugins/*.so

%find_lang %{name}


%files -f %{name}.lang
%doc AUTHORS ChangeLog NEWS THANKS
%license COPYING
%{_libdir}/xfce4/panel/plugins/*.so
%{_datadir}/xfce4/panel/plugins/*.desktop


%changelog
%autochangelog
