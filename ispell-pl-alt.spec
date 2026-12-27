Summary:	SJP.pl Polish dictionary for ispell
Summary(pl.UTF-8):	Słownik polski SJP.pl dla ispella
Name:		ispell-pl-alt
Version:	20261204
Release:	1
License:	GPL v2 or LGPL v2.1 or MPL v1.1 or Apache v2.0 or CC-BY v4.0
Group:		Applications/Text
Source0:	https://sjp.pl/sl/ort/sjp-ispell-pl-%{version}-src.tar.bz2
# Source0-md5:	dd393f4da8cac5c43a2bc8530b3460a2
URL:		https://sjp.pl/sl/ort/
BuildRequires:	ispell >= 3.2.06
Requires:	ispell >= 3.2.06
Obsoletes:	ispell-polish
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

# disable debug data
%global debug_package %{nil}

%description
SJP.pl (formerly called "alternative") Polish dictionary for ispell,
done for gaming purposes initially, at the moment contains 2.9 million
words and has one of the best grammatic rules.

%description -l pl.UTF-8
Słownik polski SJP.pl (dawniej znany jako "alternatywny") dla programu
ispell, na początku tworzony do gier ortograficznych, z czasem
przerodził się w jeden z największych (2,9 mln. słów), najlepiej
ubogaconych (m.in. w zasady gramatyczne) oraz najszybciej rozwijanych
słowników.

%prep
%setup -q -n sjp-ispell-pl-%{version}

%build
./build A *

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/ispell

install polish.aff $RPM_BUILD_ROOT%{_libdir}/ispell/polish-alt.aff
install polish.hash $RPM_BUILD_ROOT%{_libdir}/ispell/polish-alt.hash

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README
%{_libdir}/ispell/polish-alt.*
