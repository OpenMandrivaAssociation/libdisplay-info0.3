%ifarch %{x86_64}
# Used by mesa >= 25.3
%bcond_without compat32
%endif

%define major 3
%define libname %mklibname display-info0.3
%define devname %mklibname display-info0.3 -d

Name: libdisplay-info0.3
Version: 0.3.0
Release: 1
Source0: https://gitlab.freedesktop.org/emersion/libdisplay-info/-/archive/%{version}/libdisplay-info-%{version}.tar.bz2
Summary: Compat version of EDID and DisplayID library
URL: https://emersion.pages.freedesktop.org/libdisplay-info/
License: MIT
Group: System/Libraries
BuildSystem: meson
BuildRequires: pkgconfig(hwdata)
%if %{with compat32}
BuildRequires:	cross-i686-openmandriva-linux-gnu-clang
%endif

%description
Compat version of EDID and DisplayID library.

Goals:

* Provide a set of high-level, easy-to-use, opinionated functions as well
  as low-level functions to access detailed information.
* Simplicity and correctness over performance and resource usage.
* Well-tested and fuzzed.

%package -n %{libname}
Summary: EDID and DisplayID library
Group: System/Libraries

%description -n %{libname}
EDID and DisplayID library.

Goals:

* Provide a set of high-level, easy-to-use, opinionated functions as well
  as low-level functions to access detailed information.
* Simplicity and correctness over performance and resource usage.
* Well-tested and fuzzed.

%package -n %{devname}
Summary: Development files for %{name}
Group: Development/C
Requires: %{libname} = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

%prep -a
%autosetup -n libdisplay-info-0.3.0

%files
%{_bindir}/*
%if %{with compat32}
%{_prefix}/lib/*.so.*
%endif

%files -n %{libname}
%{_libdir}/*.so.0*
%{_libdir}/*.so.%{major}*

%files -n %{devname}
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*
%if %{with compat32}
%{_prefix}/lib/pkgconfig/*
%{_prefix}/lib/*.so
%endif

