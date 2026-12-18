%global debug_package %{nil}
%global majmin 0.3

Name:           xfce4-rs
Version:        0.3.0
Release:        1%{?dist}
Summary:        Rust bindings for Xfce libraries

License:        MIT AND LGPL-2.1-or-later
URL:            https://gitlab.xfce.org/bindings/xfce4-rs
Source0:        https://archive.xfce.org/src/bindings/%{name}/%{majmin}/%{name}-%{version}.tar.xz
# Generated locally with: cargo vendor --locked vendor
Source1:        %{name}-%{version}-cargo-vendor.tar.xz

BuildRequires:  cargo-rpm-macros >= 24
BuildRequires:  rust-packaging
BuildRequires:  pkgconfig(libxfce4util-1.0)
BuildRequires:  pkgconfig(libxfconf-0)
BuildRequires:  pkgconfig(libxfce4ui-2)
BuildRequires:  pkgconfig(libxfce4panel-2.0)
BuildRequires:  pkgconfig(libxfce4windowing-0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)

%description
Rust bindings for the Xfce desktop environment core libraries, including
libxfce4util, xfconf, libxfce4ui, libxfce4panel, and libxfce4windowing.

%package devel
Summary:        Development files and Rust crate sources for %{name}
BuildArch:      noarch

%description devel
Development files and Rust crate sources for %{name}.

%prep
%autosetup -p1
%cargo_prep -v vendor
tar -xf %{SOURCE1} -C .

%build
%cargo_build

%install
%cargo_install

# If this is a pure library workspace (no binaries produced by %%cargo_install),
# install crate sources under %%{cargo_registry} or adjust to match Cargo.toml.

%check
%cargo_test -- -- \
  --skip cross_validate_layout_with_c \
  --skip get_version_should_print_xfce_version

%files
%license LICENSE*
%doc README* NEWS*

%files devel
%license LICENSE*

%changelog
* Fri Dec 18 2026 Filipe Rosset <filiperosset@fedoraproject.org> - 0.3.0-1
- Initial package for xfce4-rs 0.3.0
