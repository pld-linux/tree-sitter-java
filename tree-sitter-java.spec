#
# Conditional build:
%bcond_without	python3	# Python 3.x binding
%bcond_without	tests	# Python binding load test

Summary:	Java grammar for tree-sitter
Summary(pl.UTF-8):	Gramatyka języka Java dla tree-sittera
Name:		tree-sitter-java
Version:	0.23.5
Release:	1
License:	MIT
Group:		Libraries
#Source0Download: https://github.com/tree-sitter/tree-sitter-java/releases
Source0:	https://github.com/tree-sitter/tree-sitter-java/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	6da5a5a42c155f7c06af6c314c565c78
URL:		https://github.com/tree-sitter/tree-sitter-java
# c11
BuildRequires:	gcc >= 6:4.7
%if %{with python3}
BuildRequires:	python3-devel >= 1:3.9
BuildRequires:	python3-setuptools >= 1:42
BuildRequires:	python3-wheel
%if %{with tests}
BuildRequires:	python3-tree-sitter >= 0.22
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		soname_ver	14.0

%description
Java grammar for tree-sitter.

%description -l pl.UTF-8
Gramatyka języka Java dla tree-sittera.

%package devel
Summary:	Header files for tree-sitter-java
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki tree-sitter-java
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
Header files for tree-sitter-java.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki tree-sitter-java.

%package static
Summary:	Static tree-sitter-java library
Summary(pl.UTF-8):	Statyczna biblioteka tree-sitter-java
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static tree-sitter-java library.

%description static -l pl.UTF-8
Statyczna biblioteka tree-sitter-java.

%package -n neovim-parser-java
Summary:	Java parser for Neovim
Summary(pl.UTF-8):	Analizator składni języka Java dla Neovima
Group:		Applications/Editors
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description -n neovim-parser-java
Java parser for Neovim.

%description -n neovim-parser-java -l pl.UTF-8
Analizator składni języka Java dla Neovima.

%package -n python3-tree-sitter-java
Summary:	Java parser for Python
Summary(pl.UTF-8):	Analizator składni języka Java dla Pythona
Group:		Libraries/Python
Requires:	python3-tree-sitter >= 0.22

%description -n python3-tree-sitter-java
Java parser for Python.

%description -n python3-tree-sitter-java -l pl.UTF-8
Analizator składni języka Java dla Pythona.

%prep
%setup -q

%build
%{__make} \
	PREFIX="%{_prefix}" \
	INCLUDEDIR="%{_includedir}" \
	LIBDIR="%{_libdir}" \
	PCLIBDIR="%{_pkgconfigdir}" \
	CC="%{__cc}" \
	CFLAGS="%{rpmcppflags} %{rpmcflags}" \
	LDFLAGS="%{rpmldflags}"

%if %{with python3}
%py3_build

%if %{with tests}
PYTHONPATH=$(readlink -f build-3/lib.*) \
%{__python3} -m unittest discover -s bindings/python/tests
%endif
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/nvim/parser

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	PREFIX="%{_prefix}" \
	INCLUDEDIR="%{_includedir}" \
	LIBDIR="%{_libdir}" \
	PCLIBDIR="%{_pkgconfigdir}"

%{__ln_s} -f libtree-sitter-java.so.%{soname_ver} $RPM_BUILD_ROOT%{_libdir}/libtree-sitter-java.so

%{__ln_s} ../../libtree-sitter-java.so.%{soname_ver} $RPM_BUILD_ROOT%{_libdir}/nvim/parser/java.so

# redundant symlink
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libtree-sitter-java.so.14

%if %{with python3}
%py3_install

%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/tree_sitter_java/*.c
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{_libdir}/libtree-sitter-java.so.%{soname_ver}

%files devel
%defattr(644,root,root,755)
%{_libdir}/libtree-sitter-java.so
%{_includedir}/tree_sitter/tree-sitter-java.h
%{_pkgconfigdir}/tree-sitter-java.pc

%files static
%defattr(644,root,root,755)
%{_libdir}/libtree-sitter-java.a

%files -n neovim-parser-java
%defattr(644,root,root,755)
%{_libdir}/nvim/parser/java.so

%if %{with python3}
%files -n python3-tree-sitter-java
%defattr(644,root,root,755)
%dir %{py3_sitedir}/tree_sitter_java
%{py3_sitedir}/tree_sitter_java/_binding.abi3.so
%{py3_sitedir}/tree_sitter_java/__init__.py
%{py3_sitedir}/tree_sitter_java/__init__.pyi
%{py3_sitedir}/tree_sitter_java/py.typed
%{py3_sitedir}/tree_sitter_java/__pycache__
%{py3_sitedir}/tree_sitter_java/queries
%{py3_sitedir}/tree_sitter_java-%{version}-py*.egg-info
%endif
