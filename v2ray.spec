%global debug_package %{nil}

Name: v2ray
Version: 5.57.2
Release: 1%{?dist}
Summary: A platform for building proxies to bypass network restrictions
License: MIT
URL: https://github.com/v2fly/v2ray-core
Source0: https://github.com/v2fly/v2ray-core/archive/refs/tags/v%{version}.tar.gz
Obsoletes: v2ray-core <= 5.3.0

# Dependencies
Requires: glibc
Requires: v2ray-domain-list-community
Requires: v2ray-geoip

# Build dependencies
BuildRequires: golang
BuildRequires: git
BuildRequires: systemd

%description
V2Ray is a platform for building proxies to bypass network restrictions.

%prep
%autosetup -n %name-core-%{version}
sed -i 's|/usr/local/bin|/usr/bin|;s|/usr/local/etc|/etc|' release/config/systemd/system/*.service

LATEST_GO_VERSION="$(curl --silent https://go.dev/VERSION?m=text | head -n 1)";
%ifarch x86_64
    ARCH="amd64"
%endif
%ifarch aarch64
    ARCH="arm64"
%endif
LATEST_GO_DOWNLOAD_URL="https://go.dev/dl/${LATEST_GO_VERSION}.linux-${ARCH}.tar.gz";
cd $HOME
curl -OJ -L --progress-bar $LATEST_GO_DOWNLOAD_URL
tar -xf ${LATEST_GO_VERSION}.linux-${ARCH}.tar.gz

%build
export GOROOT="$HOME/go"
export GOPATH="$HOME/go/packages"
export PATH="$GOROOT/bin:$GOPATH/bin:$PATH"

export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external"
export CGO_LDFLAGS="${LDFLAGS}"
export CGO_CFLAGS="${CFLAGS}"
export CGO_CPPFLAGS="${CPPFLAGS}"
go env -w GO111MODULE=on
go build -o v2ray ./main

#check
#go test -p 1 -tags json -v -timeout 30m ./...

%install
install -Dm644 release/config/systemd/system/v2ray.service -t %{buildroot}%{_unitdir}/
install -Dm644 release/config/systemd/system/v2ray@.service -t %{buildroot}%{_unitdir}/
install -Dm644 release/config/*.json -t %{buildroot}%{_sysconfdir}/v2ray/
install -Dm755 v2ray -t %{buildroot}%{_bindir}/

%files
%license LICENSE
%config(noreplace) /etc/v2ray/*.json
%{_unitdir}/v2ray.service
%{_unitdir}/v2ray@.service
%{_bindir}/v2ray

%changelog
* Wed Dec 02 2026 zhullyb <zhullyb@outlook.com> - 5.57.2-1
- new version

* Thu Nov 26 2026 zhullyb <zhullyb@outlook.com> - 5.57.0-1
- new version

* Mon Nov 02 2026 zhullyb <zhullyb@outlook.com> - 5.56.0-1
- new version

* Wed Oct 21 2026 zhullyb <zhullyb@outlook.com> - 5.55.0-1
- new version

* Wed Sep 23 2026 zhullyb <zhullyb@outlook.com> - 5.54.2-1
- new version

* Tue Sep 22 2026 zhullyb <zhullyb@outlook.com> - 5.54.1-1
- new version

* Mon Sep 21 2026 zhullyb <zhullyb@outlook.com> - 5.54.0-1
- new version

* Mon Aug 03 2026 zhullyb <zhullyb@outlook.com> - 5.53.0-1
- new version

* Wed Jul 08 2026 zhullyb <zhullyb@outlook.com> - 5.52.0-1
- new version

* Tue May 19 2026 zhullyb <zhullyb@outlook.com> - 5.51.2-1
- new version

* Mon May 18 2026 zhullyb <zhullyb@outlook.com> - 5.51.0-1
- new version

* Mon Apr 13 2026 zhullyb <zhullyb@outlook.com> - 5.49.0-1
- new version

* Fri Mar 27 2026 zhullyb <zhullyb@outlook.com> - 5.48.0-1
- new version

* Tue Mar 10 2026 zhullyb <zhullyb@outlook.com> - 5.47.0-1
- new version

* Sat Feb 21 2026 zhullyb <zhullyb@outlook.com> - 5.46.0-1
- new version

* Mon Feb 16 2026 zhullyb <zhullyb@outlook.com> - 5.45.1-1
- new version

* Fri Jan 16 2026 zhullyb <zhullyb@outlook.com> - 5.44.1-1
- new version

* Thu Jan 15 2026 zhullyb <zhullyb@outlook.com> - 5.44.0-1
- new version

* Sun Jan 04 2026 zhullyb <zhullyb@outlook.com> - 5.43.0-1
- new version

* Sun Nov 23 2025 zhullyb <zhullyb@outlook.com> - 5.42.0-1
- new version

* Thu Oct 16 2025 zhullyb <zhullyb@outlook.com> - 5.41.0-1
- new version

* Sat Oct 04 2025 zhullyb <zhullyb@outlook.com> - 5.40.0-1
- new version

* Sun Sep 14 2025 zhullyb <zhullyb@outlook.com> - 5.39.0-1
- new version

* Sun Jul 27 2025 zhullyb <zhullyb@outlook.com> - 5.38.0-1
- new version

* Sun Jul 06 2025 zhullyb <zhullyb@outlook.com> - 5.37.0-1
- new version

* Fri Jul 04 2025 zhullyb <zhullyb@outlook.com> - 5.36.0-1
- new version

* Tue Jul 01 2025 zhullyb <zhullyb@outlook.com> - 5.35.0-1
- new version

* Fri Jun 27 2025 zhullyb <zhullyb@outlook.com> - 5.34.0-1
- new version

* Tue May 27 2025 zhullyb <zhullyb@outlook.com> - 5.33.0-1
- new version

* Sun May 18 2025 zhullyb <zhullyb@outlook.com> - 5.32.0-1
- new version

* Tue Apr 29 2025 zhullyb <zhullyb@outlook.com> - 5.31.0-1
- new version

* Mon Apr 07 2025 zhullyb <zhullyb@outlook.com> - 5.30.0-1
- new version

* Mon Mar 24 2025 zhullyb <zhullyb@outlook.com> - 5.29.3-1
- new version

* Fri Feb 28 2025 zhullyb <zhullyb@outlook.com> - 5.29.2-1
- new version

* Thu Feb 20 2025 zhullyb <zhullyb@outlook.com> - 5.29.1-1
- new version

* Mon Feb 17 2025 zhullyb <zhullyb@outlook.com> - 5.29.0-1
- new version

* Mon Feb 10 2025 zhullyb <zhullyb@outlook.com> - 5.28.0-1
- new version

* Fri Feb 07 2025 zhullyb <zhullyb@outlook.com> - 5.27.0-1
- new version

* Mon Jan 27 2025 zhullyb <zhullyb@outlook.com> - 5.26.0-1
- new version

* Wed Jan 22 2025 zhullyb <zhullyb@outlook.com> - 5.25.1-1
- new version

* Sun Jan 19 2025 zhullyb <zhullyb@outlook.com> - 5.25.0-1
- new version

* Thu Jan 09 2025 zhullyb <zhullyb@outlook.com> - 5.24.0-1
- new version

* Tue Dec 10 2024 zhullyb <zhullyb@outlook.com> - 5.23.0-1
- new version

* Mon Oct 28 2024 zhullyb <zhullyb@outlook.com> - 5.22.0-1
- new version

* Mon Oct 14 2024 zhullyb <zhullyb@outlook.com> - 5.21.0-1
- new version

* Wed Oct 02 2024 zhullyb <zhullyb@outlook.com> - 5.20.0-1
- new version

* Mon Sep 16 2024 zhullyb <zhullyb@outlook.com> - 5.19.0-1
- new version

* Mon Sep 09 2024 zhullyb <zhullyb@outlook.com> - 5.18.0-1
- new version

* Sun Aug 25 2024 zhullyb <zhullyb@outlook.com> - 5.17.1-1
- new version

* Sat Aug 24 2024 zhullyb <zhullyb@outlook.com> - 5.17.0-1
- new version

* Fri Aug 09 2024 zhullyb <zhullyb@outlook.com> - 5.16.1-1
- new version

* Thu Aug 08 2024 zhullyb <zhullyb@outlook.com> - null-1
- new version

* Fri Jun 07 2024 zhullyb <zhullyb@outlook.com> - 5.16.1-1
- new version

* Thu Jun 06 2024 zhullyb <zhullyb@outlook.com> - null-1
- new version

* Fri May 03 2024 zhullyb <zhullyb@outlook.com> - 5.16.1-1
- new version

* Sun Apr 28 2024 zhullyb <zhullyb@outlook.com> - 5.15.3-1
- new version

* Wed Nov 15 2023 zhullyb <zhullyb@outlook.com> - 5.10.1-1
- new version

* Thu Mar 30 2023 zhullyb <zhullyb@outlook.com> - 5.4.1-2
- mark /etc/v2ray/*.json as noreplace, thanks to github@liusen373 .

* Mon Mar 20 2023 zhullyb <zhullyb@outlook.com> - 5.4.1-1
- new version

* Sun Mar 19 2023 zhullyb <zhullyb@outlook.com> - 5.3.0-1
- First Version

