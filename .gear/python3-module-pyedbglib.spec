# python3-module-pyedbglib.spec - Python EDBG protocol library for Microchip debuggers,
# packaged for ALT Linux p11 (AltLinux).
#
# NOTE (ASCII header): rpmbuild in ALT checks the beginning of a spec file
# and refuses it ("does not appear to be a specfile") when it contains
# non-ASCII bytes. This English header is therefore kept longer than 1 KiB
# and all detailed comments in Russian follow below it. Do not shorten it
# and do not put Russian text above the line of dashes.
#
# Package summary: pyedbglib is a low level Python library from Microchip
# that talks to Microchip/Atmel debuggers and programmers (MPLAB PICkit
# 4, MPLAB Snap, nEDBG, EDBG, Atmel-ICE, JTAGICE3) over USB HID using
# the EDBG/CMSIS-DAP protocols. It is the transport layer of pymcuprog.
#
# Upstream: https://github.com/microchip-pic-avr-tools/pyedbglib (MIT).
# The gear repo is a clone of upstream; branch afalina starts at the
# upstream tag and adds only .gear/, README-AFALINA.md and
# update-sources.sh. The tar rule packs the upstream tag.
#
# Build: ~/aflinux/git/RPM/build-gear.sh python3-module-pyedbglib (hasher p11).
# Update: ./update-sources.sh [-c] (merges the newest upstream tag, sets
# Version and Release, adds a changelog entry, tags the commit).
# Maintainer notes: README-AFALINA.md in this repository.
# -------------------------------------------------------------------------
# Пакет python3-module-pyedbglib: библиотека Microchip для обмена с
# отладчиками и программаторами (PICkit 4, Snap, nEDBG, Atmel-ICE) по USB
# HID. Нужна pymcuprog (пакет python3-module-pymcuprog).
# HID через системный модуль hid (python3-module-cython-hidapi), порт
# через pyserial: зависимости rpm находит сама по import.
# Требование cython из метаданных upstream ошибочно (нужен только для
# сборки hidapi), в зависимости не попадает.

%define pypi_name pyedbglib

Name: python3-module-%pypi_name
Version: 2.24.2.18
Release: alt1
Summary: Python EDBG protocol library for Microchip debuggers
License: MIT
Group: Development/Python3
Url: https://github.com/microchip-pic-avr-tools/pyedbglib
Packager: antioff <nobody@altlinux.org>
BuildArch: noarch

Source0: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel


%description
pyedbglib is a low level Python library from Microchip that talks to Microchip/Atmel debuggers and programmers (MPLAB PICkit 4, MPLAB Snap, nEDBG, EDBG, Atmel-ICE, JTAGICE3) over USB HID using the EDBG/CMSIS-DAP protocols. It is the transport layer of pymcuprog.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc LICENSE.txt README.md CHANGELOG.md

%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%pypi_name-%version.dist-info/

%changelog
* Sun Dec 20 2026 antioff <nobody@altlinux.org> 2.24.2.18-alt1
- Initial build for p11 (AltLinux) from upstream tag 2.24.2.18.
