%bcond_with 32bit

Name:           libmicrohttpd
Version:        1.0.1
Release:        1%{?dist}
Summary:        Library for creating a lightweight HTTP server
Summary(ru):    Библиотека для создания легковесного HTTP-сервера
License:        LGPL-2.1-or-later
URL:            https://www.gnu.org/software/libmicrohttpd/
Source0:        https://ftp.gnu.org/gnu/libmicrohttpd/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gnutls-devel
BuildRequires:  libtool

Requires:       gnutls

%description
libmicrohttpd is a small C library that makes it easy to run an HTTP server as part of
another application. It provides a simple API to handle HTTP requests and responses and
supports HTTPS when built against GnuTLS.

%description -l ru
libmicrohttpd — небольшая библиотека на C, позволяющая встроить HTTP-сервер в другое
приложение. Она предоставляет простой API для обработки HTTP-запросов и ответов и
поддерживает HTTPS при сборке с использованием GnuTLS.

%package devel
Summary:        Development files for libmicrohttpd
Summary(ru):    Файлы для разработки для libmicrohttpd
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files, pkg-config metadata, documentation and
development libraries required to build software using %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы, метаданные pkg-config, документацию
и библиотеки разработки, необходимые для сборки программ, использующих %{name}.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q

%build
autoreconf -fi

mkdir -pv build64
pushd build64
# CVE-2025-59777 / CVE-2025-62689 affect only experimental libmicrohttpd_ws.so
# built with --enable-experimental. Do not enable experimental WebSocket library
# in stable NICE.OS builds.
%configure64 --disable-static --with-gnutls --enable-https=yes
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static --with-gnutls --enable-https=yes
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

rm -f %{buildroot}%{_libdir}/*.la \
      %{buildroot}%{_infodir}/dir \
      %{buildroot}%{_bindir}/demo

%ldconfig_scriptlets

%files
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/libmicrohttpd.so.*

%files -n %{name}-devel
%defattr(-,root,root)
%{_includedir}/microhttpd.h
%{_libdir}/libmicrohttpd.so
%{_libdir}/pkgconfig/libmicrohttpd.pc
%{_datadir}/info/libmicrohttpd-tutorial.info.gz
%{_datadir}/info/libmicrohttpd.info.gz
%{_datadir}/info/libmicrohttpd_performance_data.png.gz
%{_mandir}/man3/libmicrohttpd.3.gz

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.2-1
- UPDATE to 1.0.2
* Mon Mar 31 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 1.0.1-1
- Первая сборка для libmicrohttpd