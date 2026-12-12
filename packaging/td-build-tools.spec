Name: td-build-tools
Version: 0.5.0
Release: 1
Summary: Metapackage for build tools
License: GPL-3.0-or-later
URL: https://www.nntb.no/~dreibh/build-tools/
Source: https://www.nntb.no/~dreibh/build-tools/download/%{name}-%{version}.tar.xz

BuildRequires: cmake
BuildRequires: gcc
BuildRequires: gcc-c++

BuildArch: noarch
Requires: td-build-tool = %{version}-%{release}
Requires: td-manpage-tools = %{version}-%{release}
Requires: td-source-tools = %{version}-%{release}
Requires: td-version-bump = %{version}-%{release}
Recommends: td-system-tools-basic

%description
This package is a metapackage for the build tools.


%prep
%setup -q

%build
%cmake -DCMAKE_INSTALL_PREFIX=/usr
%cmake_build

%install
%cmake_install

# ====== Apply shebang fix for scripts ======================================
for directory in %{_bindir} ; do
   find "%{buildroot}/$directory" -type f -exec sed -i \
      -e '1s|^#!/usr/bin/env bash|#!/usr/bin/bash|' \
      -e '1s|^#!/usr/bin/env python3|#!/usr/bin/python3|' \
      -e '1s|^#!/usr/bin/env Rscript|#!/usr/bin/Rscript|' \
      {} +
done
# ===========================================================================

%files


%package -n td-build-tool
Summary: Build Tool and PPA/COPR upload helper
BuildArch: noarch
Requires: bash
Requires: diffutils
Requires: findutils
Requires: gnupg2
Requires: mock
Requires: python3 >= 3.9
Requires: python3-distro
Requires: rpm
Requires: rpm-build
Requires: rpmlint
Requires: tar
Requires: util-linux
Recommends: copr-cli
Recommends: distro-info
Recommends: dput-ng
Recommends: rpm-sign
Provides: %{name}-build-tool = %{version}-%{release}
Obsoletes: %{name}-build-tool < %{version}-%{release}

%description -n td-build-tool
Build Tool helps creating and maintaining package builds for
Debian/Ubuntu, Fedora, FreeBSD and other systems:
 * Build-Tool creates source tarballs, generates source packages
   (Debian/Ubuntu, Fedora, etc.), and builds binary packages in clean
   chroots (including cross-architecture builds).
 * Make-PPA builds and uploads source packages to Ubuntu Launchpad
   PPAs, Debian Mentors, and Fedora COPR repositories.

%files -n td-build-tool
%{_bindir}/build-tool
%{_bindir}/make-ppa
%{_datadir}/bash-completion/completions/build-tool
%{_datadir}/bash-completion/completions/make-ppa
%dir %attr(0755, root, root) %{_datadir}/build-tools/
%{_datadir}/build-tools/pbuilderrc
%{_mandir}/man1/build-tool.1*
%{_mandir}/man1/make-ppa.1*


%package -n td-version-bump
Summary: Version Bump
BuildArch: noarch
Requires: git
Requires: gnupg2
Requires: python3 >= 3.12
Recommends: distro-info
Recommends: td-build-tool = %{version}-%{release}
Provides: %{name}-version-bump = %{version}-%{release}
Obsoletes: %{name}-version-bump < %{version}-%{release}

%description -n td-version-bump
Version Bump is a tool to help creating versioned packages
with Git and Build Tool.

%files -n td-version-bump
%{_bindir}/version-bump
%{_datadir}/bash-completion/completions/version-bump
%{_mandir}/man1/version-bump.1*


%package -n td-manpage-tools
Summary: Tools for manpage file processing
BuildArch: noarch
Requires: (man-db or man or groff-base or groff or mandoc)
Requires: bash
Requires: coreutils
Requires: diffutils
Requires: gawk
Requires: python3 >= 3.12
Requires: td-print-utf8
Requires: td-text-block
Requires: util-linux
Recommends: make
Recommends: td-build-tool = %{version}-%{release}
Provides: %{name}-manpage-tools = %{version}-%{release}

%description -n td-manpage-tools
This package contains tools for the processing of manpage files:
 * Check-Manpage checks a manpage for valid syntax and correct
   rendering.
 * Options-from-Manpage extracts program options from a manpage.
   It can then generate a usage() function for several programming
   languages.
 * Update-Manpage-Date updates the .Dd document date macro in
   mdoc manpage files.
 * Update-Usage-from-Manpage uses Options-from-Manpage to generate
   and insert a usage() function into the corresponding source file.

%files -n td-manpage-tools
%{_bindir}/check-manpage
%{_bindir}/options-from-manpage
%{_bindir}/update-manpage-date
%{_bindir}/update-usage-from-manpage
%{_datadir}/bash-completion/completions/check-manpage
%{_datadir}/bash-completion/completions/options-from-manpage
%{_datadir}/bash-completion/completions/update-manpage-date
%{_datadir}/bash-completion/completions/update-usage-from-manpage
%{_mandir}/man1/check-manpage.1*
%{_mandir}/man1/options-from-manpage.1*
%{_mandir}/man1/update-manpage-date.1*
%{_mandir}/man1/update-usage-from-manpage.1*


%package -n td-source-tools
Summary: Tools for source file processing
BuildArch: noarch
Requires: bash
Requires: coreutils
Requires: figlet
Requires: findutils
Requires: gawk
Requires: td-print-utf8
Requires: util-linux
Recommends: ShellCheck
Recommends: cmakelang
Recommends: python3
Recommends: python3-mypy
Recommends: td-build-tool = %{version}-%{release}
Provides: %{name}-source-tools = %{version}-%{release}

%description -n td-source-tools
This package contains tools for the processing and checking of source files:
 * Run-CMake-Lint discovers and validates CMakeLists.txt files with
   CMake-Lint.
 * Run-MyPy discovers and type-checks Python scripts in strict MyPy mode.
 * Run-ShellCheck discovers and validates shell scripts with ShellCheck.
 * ShebangFix adjusts the shebang line of scripts for
   compatibility with different operating systems.

%files -n td-source-tools
%{_bindir}/run-cmake-lint
%{_bindir}/run-mypy
%{_bindir}/run-shellcheck
%{_bindir}/shebangfix
%{_datadir}/bash-completion/completions/run-cmake-lint
%{_datadir}/bash-completion/completions/run-mypy
%{_datadir}/bash-completion/completions/run-shellcheck
%{_datadir}/bash-completion/completions/shebangfix
%{_mandir}/man1/run-cmake-lint.1*
%{_mandir}/man1/run-mypy.1*
%{_mandir}/man1/run-shellcheck.1*
%{_mandir}/man1/shebangfix.1*


%changelog
* Sat Dec 12 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.5.0-1
- New upstream release.
* Mon Aug 31 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.4.5-1
- New upstream release.
* Fri Jul 31 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.4.4-1
- New upstream release.
* Fri Jun 12 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.4.3-1
- New upstream release.
* Thu May 28 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.4.2-1
- New upstream release.
* Sat Apr 25 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.4.1-1
- New upstream release.
* Sun Apr 19 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.4.0-1
- New upstream release.
* Mon Feb 09 2026 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.3.2-1
- New upstream release.
* Tue Dec 09 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.3.1-1
- New upstream release.
* Mon Dec 08 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.3.0-1
- New upstream release.
* Fri Nov 28 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.2.0-1
- New upstream release.
* Wed Nov 26 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.1.4-1
- New upstream release.
* Sun Sep 21 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.1.3-1
- New upstream release.
* Wed Jul 09 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.1.2
- New upstream release.
* Tue Apr 01 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.1.1
- New upstream release.
* Thu Feb 27 2025 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.1.0
- New upstream release.
* Fri Dec 13 2024 Thomas Dreibholz <thomas.dreibholz@gmail.com> - 0.0.0
- New upstream release.
* Thu Nov 21 2024 Thomas Dreibholz <dreibh@simula.no> - 0.0.0~alpha4
- Created RPM package.
