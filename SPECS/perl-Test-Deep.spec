Name:           perl-Test-Deep
Version:        1.204
Release:        1%{?dist}
Summary:        Perl module for deep comparisons in tests
Summary(ru):    Модуль Perl для глубоких сравнений в тестах
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Test::Deep
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Test-Deep-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
Test::Deep provides a set of functions for deep comparison of Perl data
structures in test suites. It can compare nested arrays, hashes, and objects,
and supports flexible comparison operators useful for complex assertions.

%description -l ru
Test::Deep — модуль для «глубокого» сравнения структур данных Perl в тестах. Он
умеет сравнивать вложенные массивы, хеши и объекты, а также предоставляет набор
специализированных сравнителей, полезных для сложных проверок.

%prep
%setup -q -n Test-Deep-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files  -f %{name}.files
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.204-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
