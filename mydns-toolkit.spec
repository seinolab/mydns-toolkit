Name:           mydns-toolkit
Version:        1.2
Release:        1%{?dist}
Summary:        Toolkit scripts and systemd units for MyDNS

License:        MIT
BuildArch:      noarch
Source0:        %{name}-%{version}.tar.gz

%description
Toolkit scripts for MyDNS and systemd units for periodic IP notifications.

%prep
%setup -q

%build
# Nothing to build

%install
mkdir -p %{buildroot}/usr/libexec/mydns-toolkit
cp delete.sh notify.sh regist.sh %{buildroot}/usr/libexec/mydns-toolkit/
chmod 0755 %{buildroot}/usr/libexec/mydns-toolkit/*.sh

mkdir -p %{buildroot}/usr/lib/systemd/system
cp mydns-notify-ip.service mydns-notify-ip.timer %{buildroot}/usr/lib/systemd/system/

%files
/usr/libexec/mydns-toolkit/delete.sh
/usr/libexec/mydns-toolkit/notify.sh
/usr/libexec/mydns-toolkit/regist.sh
/usr/lib/systemd/system/mydns-notify-ip.service
/usr/lib/systemd/system/mydns-notify-ip.timer

%changelog
* Thu Jun 26 2025 Takahiro Seino - 1.0-1
- Initial RPM release

* Sun Dec 13 2026 Takahiro Seino - 1.1-1
- Add GitHub Actions workflow for RPM builds

* Sat Dec 19 2026 Takahiro Seino - 1.2-1
- Set the log severity in notify.sh based on the HTTP response
  status: notice for 2xx, err for 4xx and 5xx, and warning otherwise.
  Log DNS registration and deletion results at notice level.
