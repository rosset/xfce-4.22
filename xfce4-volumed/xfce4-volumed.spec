%global upstreamname xfce4-volumed-pulse

Name:           xfce4-volumed
Version:        0.3.1
Release:        %autorelease
Summary:        Daemon to add additional functionality to the volume keys of the keyboard
License:        GPL-3.0-or-later
URL:            https://gitlab.xfce.org/apps/%{upstreamname}
Source0:        https://archive.xfce.org/src/apps/%{upstreamname}/0.3/%{upstreamname}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  meson
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libpulse-mainloop-glib)
BuildRequires:  pkgconfig(keybinder-3.0)
BuildRequires:  pkgconfig(libnotify)
BuildRequires:  pkgconfig(libxfconf-0)
BuildRequires:  desktop-file-utils

Provides:       %{upstreamname} = %{version}-%{release}

%description
The xfce4-volumed adds additional functionality to the volume up/down and mute
keys of the keyboard. It makes the keys work without configuration and uses
the XFCE 4 mixer's defined card and track for choosing which track to act on.
The volume level is shown in a notification.

%prep
%autosetup -n %{upstreamname}-%{version}

%build
%meson
%meson_build

%install
%meson_install
%find_lang %{upstreamname}

# one launcher is enough, we don't want to have a daemon in the menu
rm -rf %{buildroot}/%{_datadir}/applications/

%files -f %{upstreamname}.lang
%doc AUTHORS NEWS README THANKS
%license COPYING
%{_sysconfdir}/xdg/autostart/%{upstreamname}.desktop
%{_bindir}/%{upstreamname}

%changelog
%autochangelog
