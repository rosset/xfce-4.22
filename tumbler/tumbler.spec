%global xfceversion 4.21

Name:           tumbler
Version:        4.21.2
Release:        %autorelease
Summary:        D-Bus service for applications to request thumbnails

License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://git.xfce.org/xfce/tumbler/
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfceversion}/%{name}-%{version}.tar.xz

BuildRequires:  freetype-devel >= 2.13.2
BuildRequires:  gdk-pixbuf2-devel >= 2.42.10
BuildRequires:  gettext
BuildRequires:  glib2-devel >= 2.80.0
BuildRequires:  gstreamer1-devel
BuildRequires:  gtk-doc
BuildRequires:  libcurl-devel >= 8.5.0
%{?fedora:BuildRequires: libgsf-devel}
BuildRequires:  libjpeg-devel >= 2.1.5
%{?fedora:BuildRequires: libopenraw-gnome-devel}
BuildRequires:  libpng-devel >= 1.6.43
BuildRequires:  libxfce4util-devel >= 4.20.0
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  poppler-glib-devel >= 24.02.0
BuildRequires:  systemd-rpm-macros
BuildRequires:  xfce4-dev-tools
BuildRequires:  gcc ffmpegthumbnailer-devel cmake libgepub-devel rust-gstreamer-tag-devel


%description
Tumbler is a D-Bus service for applications to request thumbnails for various
URI schemes and MIME types. It is an implementation of the thumbnail
management D-Bus specification described on
http://live.gnome.org/ThumbnailerSpec written in an object-oriented fashion

Additional thumbnailers can be found in the tumbler-extras package


%package extras
Summary:       Additional thumbnailers for %{name}
Requires:      %{name}%{?_isa} = %{version}-%{release}

%description extras
This package contains additional thumbnailers for file types, which are not used
very much and require additional libraries to be installed.


%package devel
Summary:       Development files for %{name}
Requires:      %{name}%{?_isa} = %{version}-%{release}

%description devel
This package contains libraries and header files for developing applications
that use %{name}.


%prep
%autosetup


%build
%meson -Dgtk-doc=true
%meson_build


%install
%meson_install

# rename hye (three letter code) to hy (two letter code) for Armenian
if [ -d %{buildroot}%{_datadir}/locale/hye ]; then
    mv %{buildroot}%{_datadir}/locale/hye %{buildroot}%{_datadir}/locale/hy
fi

%find_lang %{name}

%ldconfig_scriptlets

%files -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS
%config(noreplace) %{_sysconfdir}/xdg/tumbler/
%{_datadir}/dbus-1/services/org.xfce.Tumbler.*.service
%{_libdir}/libtumbler-*.so.*
%dir %{_libdir}/tumbler-1
%dir %{_libdir}/tumbler-1/plugins
%dir %{_libdir}/tumbler-1/plugins/cache
%{_libdir}/tumbler-1/plugins/cache/tumbler-cache-plugin.so
%{_libdir}/tumbler-1/plugins/cache/tumbler-xdg-cache.so
%{_libdir}/tumbler-1/plugins/tumbler-cover-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-desktop-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-font-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-jpeg-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-odf-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-pixbuf-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-poppler-thumbnailer.so
%{_libdir}/tumbler-1/tumblerd
%{_datadir}/icons/hicolor/*/*/org.xfce*%{name}*
%{_userunitdir}/tumblerd.service

%files extras
%{_libdir}/tumbler-1/plugins/tumbler-ffmpeg-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-gepub-thumbnailer.so
%{_libdir}/tumbler-1/plugins/tumbler-gst-thumbnailer.so
%{?fedora:%{_libdir}/tumbler-1/plugins/tumbler-raw-thumbnailer.so}

%files devel
%{_libdir}/libtumbler-*.so
%{_libdir}/pkgconfig/%{name}-1.pc

%doc %{_datadir}/gtk-doc/

%dir %{_includedir}/%{name}-1
%{_includedir}/%{name}-1/tumbler

%changelog
%autochangelog
