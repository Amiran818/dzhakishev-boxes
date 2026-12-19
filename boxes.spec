Name: boxes
Version: 2.3.2
Release: alt1

Summary: Command line filter to draw and remove ASCII art boxes around text
License: GPL-3.0-only
Group: Text tools
Url: https://boxes.thomasjensen.com/

Source: %name-%version.tar

BuildRequires: flex bison
BuildRequires: libunistring-devel libpcre2-devel libncurses-devel

%description
boxes is a text filter which can draw various ASCII art boxes around
its input text and remove them again.

%prep
%setup

%build
%make_build

%install

%files

%changelog
* Sat Dec 19 2026 Amir Dzhakishev <dzhakishev@altlinux.org> 2.3.2-alt1
- Initial build for ALT Linux.
