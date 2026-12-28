%global xone_version 0.6.2
%global xpadneo_version 0.10.6
%global xpad_noone_version 0^20261218gitcce7da6

Name:           xpad-kmod-common
Version:        1.0
Release:        3%{?dist}
Summary:        Common files for the xpadneo, xone and xpad-noone Xbox controller drivers
License:        GPL-3.0-or-later AND GPL-2.0-or-later
URL:            https://atar-axis.github.io/xpadneo
BuildArch:      noarch

Source0:        https://github.com/atar-axis/xpadneo/archive/v%{xpadneo_version}.tar.gz#/xpadneo-%{xpadneo_version}.tar.gz
Source1:        https://github.com/dlundqvist/xone/archive/v%{xone_version}.tar.gz#/xone-%{xone_version}.tar.gz

# Windows driver and firmware files (xone, install/firmware.sh):
Source2:        https://catalog.s.download.windowsupdate.com/d/msdownload/update/driver/drvs/2017/03/2ea9591b-f751-442c-80ce-8f4692cdc67b_6b555a3a288153cf04aec6e03cba360afe2fce34.cab
Source3:        https://catalog.s.download.windowsupdate.com/c/msdownload/update/driver/drvs/2017/07/1cd6a87c-623f-4407-a52d-c31be49e925c_e19f60808bdcbfbd3c3df6be3e71ffc52e43261e.cab
Source4:        https://catalog.s.download.windowsupdate.com/c/msdownload/update/driver/drvs/2017/06/1dbd7cb4-53bc-4857-a5b0-5955c8acaf71_9081931e7d664429a93ffda0db41b7545b7ac257.cab
Source5:        https://catalog.s.download.windowsupdate.com/d/msdownload/update/driver/drvs/2017/08/aeff215c-3bc4-4d36-a3ea-e14bfa8fa9d2_e58550c4f74a27e51e5cb6868b10ff633fa77164.cab

BuildRequires:  p7zip-plugins
# UDev rule location (_udevrulesdir) and systemd macros:
BuildRequires:  systemd-rpm-macros

Requires:       wireless-regdb
Requires:       xone-kmod = %{xone_version}
Requires:       xpadneo-kmod = %{xpadneo_version}
Requires:       xpad-noone-kmod = %{xpad_noone_version}
Provides:       xone-kmod-common = %{xone_version}
Provides:       xpadneo-kmod-common = %{xpadneo_version}
Provides:       xpad-noone-kmod-common = %{xpad_noone_version}
Obsoletes:      xone-kmod-common < 0.6.0-2
Obsoletes:      xpadneo-kmod-common < 0.10.5-2

%description
Common files for the Xbox controller kernel drivers:

- xpadneo: Xbox Wireless controllers over Bluetooth.
- xone: Xbox One and Xbox Series X|S accessories, wired or with the dongle.
- xpad-noone: original Xbox and Xbox 360 controllers.

%prep
%autosetup -p1 -n xpadneo-%{xpadneo_version} -a 1
mv xone-%{xone_version}/LICENSE LICENSE.xone
mv xone-%{xone_version}/README.md README.xone.md

# Firmware:
7z e %{SOURCE2} FW_ACC_00U.bin
mv FW_ACC_00U.bin xone_dongle_02e6.bin
7z e %{SOURCE3} FW_ACC_00U.bin
mv FW_ACC_00U.bin xone_dongle_02fe.bin
7z e %{SOURCE4} FW_ACC_CL.bin
mv FW_ACC_CL.bin xone_dongle_02f9.bin
7z e %{SOURCE5} FW_ACC_BR.bin
mv FW_ACC_BR.bin xone_dongle_091e.bin

%install
mkdir -p %{buildroot}%{_udevrulesdir}
mkdir -p %{buildroot}%{_prefix}/lib/firmware/
mkdir -p %{buildroot}%{_prefix}/lib/modprobe.d/

# Aliases:
install -p -m 0644 hid-xpadneo/etc-modprobe.d/xpadneo.conf %{buildroot}%{_prefix}/lib/modprobe.d/

# Blacklist mt76x2u:
install -p -m 0644 xone-%{xone_version}/install/modprobe.conf %{buildroot}%{_prefix}/lib/modprobe.d/xone.conf
# Replaced by xpad-noone, which supports the same devices:
echo 'blacklist xpad' >> %{buildroot}%{_prefix}/lib/modprobe.d/xone.conf

# UDev rules:
install -p -m 0644 hid-xpadneo/etc-udev-rules.d/*.rules %{buildroot}%{_udevrulesdir}/

# Firmware:
install -p -m 0644 xone_dongle*.bin %{buildroot}%{_prefix}/lib/firmware/

%files
%license LICENSE.md LICENSES LICENSE.xone
%doc docs/*.md NEWS.md CONTRIBUTING.md README.xone.md
%{_prefix}/lib/modprobe.d/xone.conf
%{_prefix}/lib/modprobe.d/xpadneo.conf
%{_prefix}/lib/firmware/xone_dongle_02e6.bin
%{_prefix}/lib/firmware/xone_dongle_02fe.bin
%{_prefix}/lib/firmware/xone_dongle_02f9.bin
%{_prefix}/lib/firmware/xone_dongle_091e.bin
%{_udevrulesdir}/60-xpadneo.rules
%{_udevrulesdir}/70-xpadneo-disable-hidraw.rules

%changelog
* Mon Dec 28 2026 Simone Caronni <negativo17@gmail.com> - 1.0-3
- Update xone to 0.6.2.
- Keep xpad blacklisted, xone no longer does it.

* Fri Dec 25 2026 Simone Caronni <negativo17@gmail.com> - 1.0-2
- Update xone to 0.6.1 and xpadneo to 0.10.6.

* Thu Dec 24 2026 Simone Caronni <negativo17@gmail.com> - 1.0-1
- Common package for xpadneo, xone and xpad-noone, replaces xpadneo-kmod-common
  and xone-kmod-common.
- Blacklist xpad.

* Thu Nov 02 2017 Simone Caronni <negativo17@gmail.com> - 4.14-1
- Update to 4.14 to match latest module snapshot.

* Thu Nov 02 2017 Simone Caronni <negativo17@gmail.com> - 4.11-2
- Update to 4.14 to match latest module snapshot.

* Sat Apr 15 2017 Simone Caronni <negativo17@gmail.com> - 4.11-1
- Update to latest snapshot from the official kernel repository.

* Sat Nov 14 2015 Simone Caronni <negativo17@gmail.com> - 4.1-1
- Update to version from 4.1 branch (SteamOS 2.x).

* Wed Jul 08 2015 Simone Caronni <negativo17@gmail.com> - 0.2-1
- Rebase to brewmaster 3.18 kernel.
- Drop integrated patches.

* Wed Oct 01 2014 Simone Caronni <negativo17@gmail.com> - 0.1-2
- Use directly SteamOS kernel source, remove patches:
  https://github.com/ValveSoftware/steamos_kernel/commits/alchemist-3.10/drivers/input/joystick/xpad.c

* Thu May 29 2014 Simone Caronni <negativo17@gmail.com> - 0.1-1
- First build.
