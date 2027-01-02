Name: v2ray-domain-list-community
Version: 20270102015221
Release: 1%{?dist}
Summary: A list of domains to be used as geosites for routing purpose in Project V
License: MIT
URL: https://github.com/v2fly/domain-list-community
Source0: %{url}/archive/refs/tags/%{version}.tar.gz
BuildRequires: golang
BuildRequires: git
BuildArch: noarch

%description
%{summary}

%prep
%autosetup -n domain-list-community-%{version}

ARCH=$(uname -m)
if [ "$ARCH" == "x86_64" ]; then
    ARCH="amd64"
elif [ "$ARCH" == "aarch64" ]; then
    ARCH="arm64"
fi
LATEST_GO_VERSION="$(curl --silent https://go.dev/VERSION?m=text | head -n 1)";
LATEST_GO_DOWNLOAD_URL="https://go.dev/dl/${LATEST_GO_VERSION}.linux-${ARCH}.tar.gz"
cd $HOME
curl -OJ -L --progress-bar $LATEST_GO_DOWNLOAD_URL
tar -xf ${LATEST_GO_VERSION}.linux-${ARCH}.tar.gz

%build
export GOROOT="$HOME/go"
export GOPATH="$HOME/go/packages"
export PATH="$GOROOT/bin:$GOPATH/bin:$PATH"
go run main.go

%install
install -Dm 644 dlc.dat %{buildroot}%{_datadir}/v2ray/geosite.dat
install -Dm 644 LICENSE %{buildroot}%{_datadir}/licenses/%{name}/LICENSE

%files
%license LICENSE
%{_datadir}/v2ray/geosite.dat

%changelog
* Sat Jan 02 2027 zhullyb <zhullyb@outlook.com> - 20270102015221-1
- new version

* Fri Jan 01 2027 zhullyb <zhullyb@outlook.com> - 20270101043415-1
- new version

* Thu Dec 31 2026 zhullyb <zhullyb@outlook.com> - 20261231020451-1
- new version

* Wed Dec 30 2026 zhullyb <zhullyb@outlook.com> - 20261230035147-1
- new version

* Tue Dec 29 2026 zhullyb <zhullyb@outlook.com> - 20261229052720-1
- new version

* Sat Dec 26 2026 zhullyb <zhullyb@outlook.com> - 20261225104325-1
- new version

* Fri Dec 25 2026 zhullyb <zhullyb@outlook.com> - 20261224144619-1
- new version

* Thu Dec 24 2026 zhullyb <zhullyb@outlook.com> - 20261223125516-1
- new version

* Tue Dec 22 2026 zhullyb <zhullyb@outlook.com> - 20261221094014-1
- new version

* Mon Dec 21 2026 zhullyb <zhullyb@outlook.com> - 20261220104844-1
- new version

* Sun Dec 20 2026 zhullyb <zhullyb@outlook.com> - 20261219053929-1
- new version

* Fri Dec 18 2026 zhullyb <zhullyb@outlook.com> - 20261217204955-1
- new version

* Thu Dec 17 2026 zhullyb <zhullyb@outlook.com> - 20261216140025-1
- new version

* Tue Dec 15 2026 zhullyb <zhullyb@outlook.com> - 20261215090911-1
- new version

* Mon Dec 14 2026 zhullyb <zhullyb@outlook.com> - 20261214113756-1
- new version

* Sat Dec 12 2026 zhullyb <zhullyb@outlook.com> - 20261212083538-1
- new version

* Thu Dec 10 2026 zhullyb <zhullyb@outlook.com> - 20261210040053-1
- new version

* Tue Dec 08 2026 zhullyb <zhullyb@outlook.com> - 20261208070826-1
- new version

* Sat Dec 05 2026 zhullyb <zhullyb@outlook.com> - 20261205032744-1
- new version

* Thu Dec 03 2026 zhullyb <zhullyb@outlook.com> - 20261203122625-1
- new version

* Wed Dec 02 2026 zhullyb <zhullyb@outlook.com> - 20261202092231-1
- new version

* Tue Dec 01 2026 zhullyb <zhullyb@outlook.com> - 20261201001928-1
- new version

* Mon Nov 30 2026 zhullyb <zhullyb@outlook.com> - 20261130013709-1
- new version

* Sun Nov 29 2026 zhullyb <zhullyb@outlook.com> - 20261129021924-1
- new version

* Sat Nov 28 2026 zhullyb <zhullyb@outlook.com> - 20261127135030-1
- new version

* Fri Nov 27 2026 zhullyb <zhullyb@outlook.com> - 20261127013500-1
- new version

* Thu Nov 26 2026 zhullyb <zhullyb@outlook.com> - 20261125093047-1
- new version

* Wed Nov 25 2026 zhullyb <zhullyb@outlook.com> - 20261125062049-1
- new version

* Tue Nov 24 2026 zhullyb <zhullyb@outlook.com> - 20261123144211-1
- new version

* Mon Nov 23 2026 zhullyb <zhullyb@outlook.com> - 20261122062944-1
- new version

* Sun Nov 22 2026 zhullyb <zhullyb@outlook.com> - 20261121130529-1
- new version

* Sat Nov 21 2026 zhullyb <zhullyb@outlook.com> - 20261120151928-1
- new version

* Fri Nov 20 2026 zhullyb <zhullyb@outlook.com> - 20261118141523-1
- new version

* Wed Nov 18 2026 zhullyb <zhullyb@outlook.com> - 20261118003829-1
- new version

* Tue Nov 17 2026 zhullyb <zhullyb@outlook.com> - 20261116043813-1
- new version

* Mon Nov 16 2026 zhullyb <zhullyb@outlook.com> - 20261116002619-1
- new version

* Sun Nov 15 2026 zhullyb <zhullyb@outlook.com> - 20261115005626-1
- new version

* Fri Nov 13 2026 zhullyb <zhullyb@outlook.com> - 20261112220449-1
- new version

* Tue Nov 10 2026 zhullyb <zhullyb@outlook.com> - 20261110034535-1
- new version

* Sun Nov 08 2026 zhullyb <zhullyb@outlook.com> - 20261108011013-1
- new version

* Sat Nov 07 2026 zhullyb <zhullyb@outlook.com> - 20261106131544-1
- new version

* Fri Nov 06 2026 zhullyb <zhullyb@outlook.com> - 20261106004946-1
- new version

* Thu Nov 05 2026 zhullyb <zhullyb@outlook.com> - 20261104112839-1
- new version

* Wed Nov 04 2026 zhullyb <zhullyb@outlook.com> - 20261103223032-1
- new version

* Tue Nov 03 2026 zhullyb <zhullyb@outlook.com> - 20261102203016-1
- new version

* Mon Nov 02 2026 zhullyb <zhullyb@outlook.com> - 20261101074624-1
- new version

* Sat Oct 31 2026 zhullyb <zhullyb@outlook.com> - 20261030132534-1
- new version

* Thu Oct 29 2026 zhullyb <zhullyb@outlook.com> - 20261028111806-1
- new version

* Wed Oct 28 2026 zhullyb <zhullyb@outlook.com> - 20261027070632-1
- new version

* Tue Oct 27 2026 zhullyb <zhullyb@outlook.com> - 20261026102707-1
- new version

* Sun Oct 25 2026 zhullyb <zhullyb@outlook.com> - 20261025014458-1
- new version

* Sat Oct 24 2026 zhullyb <zhullyb@outlook.com> - 20261024005255-1
- new version

* Fri Oct 23 2026 zhullyb <zhullyb@outlook.com> - 20261022042620-1
- new version

* Wed Oct 21 2026 zhullyb <zhullyb@outlook.com> - 20261021011254-1
- new version

* Tue Oct 20 2026 zhullyb <zhullyb@outlook.com> - 20261020022354-1
- new version

* Mon Oct 19 2026 zhullyb <zhullyb@outlook.com> - 20261018123756-1
- new version

* Sun Oct 18 2026 zhullyb <zhullyb@outlook.com> - 20261018000539-1
- new version

* Fri Oct 16 2026 zhullyb <zhullyb@outlook.com> - 20261015074526-1
- new version

* Sat Oct 10 2026 zhullyb <zhullyb@outlook.com> - 20261009101206-1
- new version

* Fri Oct 09 2026 zhullyb <zhullyb@outlook.com> - 20261008093058-1
- new version

* Thu Oct 08 2026 zhullyb <zhullyb@outlook.com> - 20261007072548-1
- new version

* Mon Oct 05 2026 zhullyb <zhullyb@outlook.com> - 20261004053124-1
- new version

* Sat Oct 03 2026 zhullyb <zhullyb@outlook.com> - 20261002050024-1
- new version

* Wed Sep 30 2026 zhullyb <zhullyb@outlook.com> - 20260929143633-1
- new version

* Sat Sep 26 2026 zhullyb <zhullyb@outlook.com> - 20260925234224-1
- new version

* Fri Sep 25 2026 zhullyb <zhullyb@outlook.com> - 20260925013933-1
- new version

* Wed Sep 23 2026 zhullyb <zhullyb@outlook.com> - 20260922112956-1
- new version

* Tue Sep 22 2026 zhullyb <zhullyb@outlook.com> - 20260922023940-1
- new version

* Mon Sep 21 2026 zhullyb <zhullyb@outlook.com> - 20260920133716-1
- new version

* Tue Sep 15 2026 zhullyb <zhullyb@outlook.com> - 20260914091725-1
- new version

* Wed Sep 09 2026 zhullyb <zhullyb@outlook.com> - 20260908094002-1
- new version

* Mon Sep 07 2026 zhullyb <zhullyb@outlook.com> - 20260906035830-1
- new version

* Fri Sep 04 2026 zhullyb <zhullyb@outlook.com> - 20260904020013-1
- new version

* Tue Sep 01 2026 zhullyb <zhullyb@outlook.com> - 20260831141734-1
- new version

* Mon Aug 31 2026 zhullyb <zhullyb@outlook.com> - 20260830143421-1
- new version

* Fri Aug 28 2026 zhullyb <zhullyb@outlook.com> - 20260827152101-1
- new version

* Thu Aug 27 2026 zhullyb <zhullyb@outlook.com> - 20260826065759-1
- new version

* Wed Aug 26 2026 zhullyb <zhullyb@outlook.com> - 20260825144803-1
- new version

* Tue Aug 25 2026 zhullyb <zhullyb@outlook.com> - 20260824014107-1
- new version

* Thu Aug 20 2026 zhullyb <zhullyb@outlook.com> - 20260819144818-1
- new version

* Wed Aug 19 2026 zhullyb <zhullyb@outlook.com> - 20260818030538-1
- new version

* Mon Aug 17 2026 zhullyb <zhullyb@outlook.com> - 20260816111744-1
- new version

* Sun Aug 16 2026 zhullyb <zhullyb@outlook.com> - 20260815024016-1
- new version

* Sat Aug 15 2026 zhullyb <zhullyb@outlook.com> - 20260814022505-1
- new version

* Fri Aug 14 2026 zhullyb <zhullyb@outlook.com> - 20260813115850-1
- new version

* Thu Aug 13 2026 zhullyb <zhullyb@outlook.com> - 20260812055957-1
- new version

* Wed Aug 12 2026 zhullyb <zhullyb@outlook.com> - 20260811100354-1
- new version

* Sat Aug 08 2026 zhullyb <zhullyb@outlook.com> - 20260807145230-1
- new version

* Thu Aug 06 2026 zhullyb <zhullyb@outlook.com> - 20260805184445-1
- new version

* Wed Aug 05 2026 zhullyb <zhullyb@outlook.com> - 20260804102240-1
- new version

* Sun Aug 02 2026 zhullyb <zhullyb@outlook.com> - 20260801163240-1
- new version

* Sat Aug 01 2026 zhullyb <zhullyb@outlook.com> - 20260731062338-1
- new version

* Fri Jul 31 2026 zhullyb <zhullyb@outlook.com> - 20260730152417-1
- new version

* Thu Jul 30 2026 zhullyb <zhullyb@outlook.com> - 20260729030225-1
- new version

* Wed Jul 29 2026 zhullyb <zhullyb@outlook.com> - 20260728104113-1
- new version

* Tue Jul 28 2026 zhullyb <zhullyb@outlook.com> - 20260727084448-1
- new version

* Mon Jul 27 2026 zhullyb <zhullyb@outlook.com> - 20260726062913-1
- new version

* Sat Jul 25 2026 zhullyb <zhullyb@outlook.com> - 20260724024523-1
- new version

* Wed Jul 22 2026 zhullyb <zhullyb@outlook.com> - 20260721145917-1
- new version

* Tue Jul 21 2026 zhullyb <zhullyb@outlook.com> - 20260720105811-1
- new version

* Sat Jul 18 2026 zhullyb <zhullyb@outlook.com> - 20260717032527-1
- new version

* Fri Jul 17 2026 zhullyb <zhullyb@outlook.com> - 20260717012451-1
- new version

* Thu Jul 16 2026 zhullyb <zhullyb@outlook.com> - 20260715085145-1
- new version

* Wed Jul 15 2026 zhullyb <zhullyb@outlook.com> - 20260714071254-1
- new version

* Tue Jul 14 2026 zhullyb <zhullyb@outlook.com> - 20260713142323-1
- new version

* Mon Jul 13 2026 zhullyb <zhullyb@outlook.com> - 20260712115932-1
- new version

* Sun Jul 12 2026 zhullyb <zhullyb@outlook.com> - 20260711103457-1
- new version

* Sat Jul 11 2026 zhullyb <zhullyb@outlook.com> - 20260710151336-1
- new version

* Fri Jul 10 2026 zhullyb <zhullyb@outlook.com> - 20260709042137-1
- new version

* Thu Jul 09 2026 zhullyb <zhullyb@outlook.com> - 20260708153044-1
- new version

* Wed Jul 08 2026 zhullyb <zhullyb@outlook.com> - 20260707064352-1
- new version

* Tue Jul 07 2026 zhullyb <zhullyb@outlook.com> - 20260706034657-1
- new version

* Mon Jul 06 2026 zhullyb <zhullyb@outlook.com> - 20260705030346-1
- new version

* Sun Jul 05 2026 zhullyb <zhullyb@outlook.com> - 20260704034046-1
- new version

* Sat Jul 04 2026 zhullyb <zhullyb@outlook.com> - 20260702133809-1
- new version

* Thu Jul 02 2026 zhullyb <zhullyb@outlook.com> - 20260701035519-1
- new version

* Mon Jun 29 2026 zhullyb <zhullyb@outlook.com> - 20260628154711-1
- new version

* Sun Jun 28 2026 zhullyb <zhullyb@outlook.com> - 20260627134952-1
- new version

* Fri Jun 26 2026 zhullyb <zhullyb@outlook.com> - 20260625041655-1
- new version

* Wed Jun 24 2026 zhullyb <zhullyb@outlook.com> - 20260623060549-1
- new version

* Mon Jun 22 2026 zhullyb <zhullyb@outlook.com> - 20260621074522-1
- new version

* Sun Jun 21 2026 zhullyb <zhullyb@outlook.com> - 20260620045413-1
- new version

* Sat Jun 20 2026 zhullyb <zhullyb@outlook.com> - 20260620002456-1
- new version

* Fri Jun 19 2026 zhullyb <zhullyb@outlook.com> - 20260618031303-1
- new version

* Thu Jun 18 2026 zhullyb <zhullyb@outlook.com> - 20260617095849-1
- new version

* Wed Jun 17 2026 zhullyb <zhullyb@outlook.com> - 20260616073835-1
- new version

* Mon Jun 15 2026 zhullyb <zhullyb@outlook.com> - 20260614143513-1
- new version

* Sun Jun 14 2026 zhullyb <zhullyb@outlook.com> - 20260613160425-1
- new version

* Sat Jun 13 2026 zhullyb <zhullyb@outlook.com> - 20260612151339-1
- new version

* Fri Jun 12 2026 zhullyb <zhullyb@outlook.com> - 20260611150933-1
- new version

* Thu Jun 11 2026 zhullyb <zhullyb@outlook.com> - 20260611003902-1
- new version

* Wed Jun 10 2026 zhullyb <zhullyb@outlook.com> - 20260609115341-1
- new version

* Tue Jun 09 2026 zhullyb <zhullyb@outlook.com> - 20260609022440-1
- new version

* Mon Jun 08 2026 zhullyb <zhullyb@outlook.com> - 20260607144641-1
- new version

* Sun Jun 07 2026 zhullyb <zhullyb@outlook.com> - 20260606150543-1
- new version

* Sat Jun 06 2026 zhullyb <zhullyb@outlook.com> - 20260605102713-1
- new version

* Fri Jun 05 2026 zhullyb <zhullyb@outlook.com> - 20260604104630-1
- new version

* Thu Jun 04 2026 zhullyb <zhullyb@outlook.com> - 20260603121550-1
- new version

* Wed Jun 03 2026 zhullyb <zhullyb@outlook.com> - 20260602145358-1
- new version

* Tue Jun 02 2026 zhullyb <zhullyb@outlook.com> - 20260601085329-1
- new version

* Mon Jun 01 2026 zhullyb <zhullyb@outlook.com> - 20260531105624-1
- new version

* Sun May 31 2026 zhullyb <zhullyb@outlook.com> - 20260530034608-1
- new version

* Sat May 30 2026 zhullyb <zhullyb@outlook.com> - 20260529155319-1
- new version

* Fri May 29 2026 zhullyb <zhullyb@outlook.com> - 20260529001745-1
- new version

* Thu May 28 2026 zhullyb <zhullyb@outlook.com> - 20260527110433-1
- new version

* Wed May 27 2026 zhullyb <zhullyb@outlook.com> - 20260526143121-1
- new version

* Tue May 26 2026 zhullyb <zhullyb@outlook.com> - 20260525120551-1
- new version

* Sat May 23 2026 zhullyb <zhullyb@outlook.com> - 20260522120028-1
- new version

* Thu May 21 2026 zhullyb <zhullyb@outlook.com> - 20260520170255-1
- new version

* Wed May 20 2026 zhullyb <zhullyb@outlook.com> - 20260519154239-1
- new version

* Tue May 19 2026 zhullyb <zhullyb@outlook.com> - 20260518025449-1
- new version

* Sun May 17 2026 zhullyb <zhullyb@outlook.com> - 20260516132422-1
- new version

* Sat May 16 2026 zhullyb <zhullyb@outlook.com> - 20260515141659-1
- new version

* Thu May 14 2026 zhullyb <zhullyb@outlook.com> - 20260514020130-1
- new version

* Wed May 13 2026 zhullyb <zhullyb@outlook.com> - 20260512150306-1
- new version

* Mon May 11 2026 zhullyb <zhullyb@outlook.com> - 20260510103350-1
- new version

* Sun May 10 2026 zhullyb <zhullyb@outlook.com> - 20260510004032-1
- new version

* Fri May 08 2026 zhullyb <zhullyb@outlook.com> - 20260508015402-1
- new version

* Thu May 07 2026 zhullyb <zhullyb@outlook.com> - 20260506123139-1
- new version

* Wed May 06 2026 zhullyb <zhullyb@outlook.com> - 20260505033347-1
- new version

* Tue May 05 2026 zhullyb <zhullyb@outlook.com> - 20260504112825-1
- new version

* Mon May 04 2026 zhullyb <zhullyb@outlook.com> - 20260503074947-1
- new version

* Thu Apr 30 2026 zhullyb <zhullyb@outlook.com> - 20260429071553-1
- new version

* Wed Apr 29 2026 zhullyb <zhullyb@outlook.com> - 20260428063148-1
- new version

* Tue Apr 28 2026 zhullyb <zhullyb@outlook.com> - 20260427233617-1
- new version

* Sat Apr 25 2026 zhullyb <zhullyb@outlook.com> - 20260424125239-1
- new version

* Fri Apr 24 2026 zhullyb <zhullyb@outlook.com> - 20260423124024-1
- new version

* Thu Apr 23 2026 zhullyb <zhullyb@outlook.com> - 20260422102602-1
- new version

* Wed Apr 22 2026 zhullyb <zhullyb@outlook.com> - 20260421061245-1
- new version

* Tue Apr 21 2026 zhullyb <zhullyb@outlook.com> - 20260420151111-1
- new version

* Mon Apr 20 2026 zhullyb <zhullyb@outlook.com> - 20260420014318-1
- new version

* Sun Apr 19 2026 zhullyb <zhullyb@outlook.com> - 20260418094517-1
- new version

* Sat Apr 18 2026 zhullyb <zhullyb@outlook.com> - 20260417103656-1
- new version

* Fri Apr 17 2026 zhullyb <zhullyb@outlook.com> - 20260417012021-1
- new version

* Thu Apr 16 2026 zhullyb <zhullyb@outlook.com> - 20260415042911-1
- new version

* Wed Apr 15 2026 zhullyb <zhullyb@outlook.com> - 20260414142103-1
- new version

* Tue Apr 14 2026 zhullyb <zhullyb@outlook.com> - 20260414013320-1
- new version

* Mon Apr 13 2026 zhullyb <zhullyb@outlook.com> - 20260412150845-1
- new version

* Fri Apr 10 2026 zhullyb <zhullyb@outlook.com> - 20260409151144-1
- new version

* Wed Apr 08 2026 zhullyb <zhullyb@outlook.com> - 20260407141224-1
- new version

* Tue Apr 07 2026 zhullyb <zhullyb@outlook.com> - 20260406143728-1
- new version

* Sun Apr 05 2026 zhullyb <zhullyb@outlook.com> - 20260404050103-1
- new version

* Sat Apr 04 2026 zhullyb <zhullyb@outlook.com> - 20260403151304-1
- new version

* Wed Apr 01 2026 zhullyb <zhullyb@outlook.com> - 20260331044442-1
- new version

* Tue Mar 31 2026 zhullyb <zhullyb@outlook.com> - 20260330021310-1
- new version

* Fri Mar 27 2026 zhullyb <zhullyb@outlook.com> - 20260326050832-1
- new version

* Thu Mar 26 2026 zhullyb <zhullyb@outlook.com> - 20260325132429-1
- new version

* Wed Mar 25 2026 zhullyb <zhullyb@outlook.com> - 20260324091222-1
- new version

* Tue Mar 24 2026 zhullyb <zhullyb@outlook.com> - 20260323135539-1
- new version

* Mon Mar 23 2026 zhullyb <zhullyb@outlook.com> - 20260322074401-1
- new version

* Sat Mar 21 2026 zhullyb <zhullyb@outlook.com> - 20260320052542-1
- new version

* Fri Mar 20 2026 zhullyb <zhullyb@outlook.com> - 20260319101312-1
- new version

* Thu Mar 19 2026 zhullyb <zhullyb@outlook.com> - 20260318113000-1
- new version

* Wed Mar 18 2026 zhullyb <zhullyb@outlook.com> - 20260317160200-1
- new version

* Tue Mar 17 2026 zhullyb <zhullyb@outlook.com> - 20260316110547-1
- new version

* Mon Mar 16 2026 zhullyb <zhullyb@outlook.com> - 20260315135612-1
- new version

* Sat Mar 14 2026 zhullyb <zhullyb@outlook.com> - 20260313135254-1
- new version

* Fri Mar 13 2026 zhullyb <zhullyb@outlook.com> - 20260312071513-1
- new version

* Thu Mar 12 2026 zhullyb <zhullyb@outlook.com> - 20260311134628-1
- new version

* Tue Mar 10 2026 zhullyb <zhullyb@outlook.com> - 20260309055128-1
- new version

* Mon Mar 09 2026 zhullyb <zhullyb@outlook.com> - 20260308151317-1
- new version

* Sun Mar 08 2026 zhullyb <zhullyb@outlook.com> - 20260307133324-1
- new version

* Fri Mar 06 2026 zhullyb <zhullyb@outlook.com> - 20260305070605-1
- new version

* Thu Mar 05 2026 zhullyb <zhullyb@outlook.com> - 20260304154603-1
- new version

* Wed Mar 04 2026 zhullyb <zhullyb@outlook.com> - 20260303101921-1
- new version

* Tue Mar 03 2026 zhullyb <zhullyb@outlook.com> - 20260302154739-1
- new version

* Sat Feb 28 2026 zhullyb <zhullyb@outlook.com> - 20260227093604-1
- new version

* Thu Feb 26 2026 zhullyb <zhullyb@outlook.com> - 20260225061824-1
- new version

* Wed Feb 25 2026 zhullyb <zhullyb@outlook.com> - 20260224084600-1
- new version

* Sat Feb 21 2026 zhullyb <zhullyb@outlook.com> - 20260220102217-1
- new version

* Fri Feb 20 2026 zhullyb <zhullyb@outlook.com> - 20260219092429-1
- new version

* Wed Feb 18 2026 zhullyb <zhullyb@outlook.com> - 20260217131649-1
- new version

* Mon Feb 16 2026 zhullyb <zhullyb@outlook.com> - 20260215063908-1
- new version

* Sat Feb 14 2026 zhullyb <zhullyb@outlook.com> - 20260214010038-1
- new version

* Wed Feb 11 2026 zhullyb <zhullyb@outlook.com> - 20260210190702-1
- new version

* Tue Feb 10 2026 zhullyb <zhullyb@outlook.com> - 20260209120154-1
- new version

* Mon Feb 09 2026 zhullyb <zhullyb@outlook.com> - 20260208092911-1
- new version

* Sun Feb 08 2026 zhullyb <zhullyb@outlook.com> - 20260207154604-1
- new version

* Sat Feb 07 2026 zhullyb <zhullyb@outlook.com> - 20260206152618-1
- new version

* Fri Feb 06 2026 zhullyb <zhullyb@outlook.com> - 20260205133226-1
- new version

* Thu Feb 05 2026 zhullyb <zhullyb@outlook.com> - 20260204070323-1
- new version

* Wed Feb 04 2026 zhullyb <zhullyb@outlook.com> - 20260203145437-1
- new version

* Tue Feb 03 2026 zhullyb <zhullyb@outlook.com> - 20260202153154-1
- new version

* Mon Feb 02 2026 zhullyb <zhullyb@outlook.com> - 20260201133610-1
- new version

* Sun Feb 01 2026 zhullyb <zhullyb@outlook.com> - 20260131100437-1
- new version

* Sat Jan 31 2026 zhullyb <zhullyb@outlook.com> - 20260130112058-1
- new version

* Fri Jan 30 2026 zhullyb <zhullyb@outlook.com> - 20260129053508-1
- new version

* Thu Jan 29 2026 zhullyb <zhullyb@outlook.com> - 20260128094410-1
- new version

* Wed Jan 28 2026 zhullyb <zhullyb@outlook.com> - 20260127085306-1
- new version

* Sun Jan 25 2026 zhullyb <zhullyb@outlook.com> - 20260124151154-1
- new version

* Sat Jan 24 2026 zhullyb <zhullyb@outlook.com> - 20260123065726-1
- new version

* Fri Jan 23 2026 zhullyb <zhullyb@outlook.com> - 20260122141558-1
- new version

* Thu Jan 22 2026 zhullyb <zhullyb@outlook.com> - 20260121014422-1
- new version

* Wed Jan 21 2026 zhullyb <zhullyb@outlook.com> - 20260120133643-1
- new version

* Tue Jan 20 2026 zhullyb <zhullyb@outlook.com> - 20260119054648-1
- new version

* Sun Jan 18 2026 zhullyb <zhullyb@outlook.com> - 20260117053629-1
- new version

* Sat Jan 17 2026 zhullyb <zhullyb@outlook.com> - 20260116174239-1
- new version

* Fri Jan 16 2026 zhullyb <zhullyb@outlook.com> - 20260115051358-1
- new version

* Thu Jan 15 2026 zhullyb <zhullyb@outlook.com> - 20260114095327-1
- new version

* Wed Jan 14 2026 zhullyb <zhullyb@outlook.com> - 20260113123549-1
- new version

* Tue Jan 13 2026 zhullyb <zhullyb@outlook.com> - 20260112053243-1
- new version

* Mon Jan 12 2026 zhullyb <zhullyb@outlook.com> - 20260111140131-1
- new version

* Sun Jan 11 2026 zhullyb <zhullyb@outlook.com> - 20260110143056-1
- new version

* Sat Jan 10 2026 zhullyb <zhullyb@outlook.com> - 20260109015452-1
- new version

* Fri Jan 09 2026 zhullyb <zhullyb@outlook.com> - 20260108150753-1
- new version

* Thu Jan 08 2026 zhullyb <zhullyb@outlook.com> - 20260107071356-1
- new version

* Wed Jan 07 2026 zhullyb <zhullyb@outlook.com> - 20260106080719-1
- new version

* Tue Jan 06 2026 zhullyb <zhullyb@outlook.com> - 20260105102553-1
- new version

* Sun Jan 04 2026 zhullyb <zhullyb@outlook.com> - 20260103044301-1
- new version

* Sat Jan 03 2026 zhullyb <zhullyb@outlook.com> - 20260102111739-1
- new version

* Fri Jan 02 2026 zhullyb <zhullyb@outlook.com> - 20260101144540-1
- new version

* Thu Jan 01 2026 zhullyb <zhullyb@outlook.com> - 20251231122054-1
- new version

* Wed Dec 31 2025 zhullyb <zhullyb@outlook.com> - 20251230092642-1
- new version

* Tue Dec 30 2025 zhullyb <zhullyb@outlook.com> - 20251229125847-1
- new version

* Mon Dec 29 2025 zhullyb <zhullyb@outlook.com> - 20251228162640-1
- new version

* Sun Dec 28 2025 zhullyb <zhullyb@outlook.com> - 20251227135815-1
- new version

* Sat Dec 27 2025 zhullyb <zhullyb@outlook.com> - 20251226120620-1
- new version

* Wed Dec 24 2025 zhullyb <zhullyb@outlook.com> - 20251223103233-1
- new version

* Mon Dec 22 2025 zhullyb <zhullyb@outlook.com> - 20251222003838-1
- new version

* Sun Dec 21 2025 zhullyb <zhullyb@outlook.com> - 20251220225755-1
- new version

* Sat Dec 20 2025 zhullyb <zhullyb@outlook.com> - 20251219140209-1
- new version

* Fri Dec 19 2025 zhullyb <zhullyb@outlook.com> - 20251218102359-1
- new version

* Thu Dec 18 2025 zhullyb <zhullyb@outlook.com> - 20251217043531-1
- new version

* Wed Dec 17 2025 zhullyb <zhullyb@outlook.com> - 20251216173542-1
- new version

* Tue Dec 16 2025 zhullyb <zhullyb@outlook.com> - 20251215144059-1
- new version

* Sun Dec 14 2025 zhullyb <zhullyb@outlook.com> - 20251213093556-1
- new version

* Sat Dec 13 2025 zhullyb <zhullyb@outlook.com> - 20251212112114-1
- new version

* Fri Dec 12 2025 zhullyb <zhullyb@outlook.com> - 20251211154921-1
- new version

* Thu Dec 11 2025 zhullyb <zhullyb@outlook.com> - 20251210154442-1
- new version

* Wed Dec 10 2025 zhullyb <zhullyb@outlook.com> - 20251209063354-1
- new version

* Tue Dec 09 2025 zhullyb <zhullyb@outlook.com> - 20251208040409-1
- new version

* Mon Dec 08 2025 zhullyb <zhullyb@outlook.com> - 20251207105427-1
- new version

* Sat Dec 06 2025 zhullyb <zhullyb@outlook.com> - 20251205081953-1
- new version

* Fri Dec 05 2025 zhullyb <zhullyb@outlook.com> - 20251204062603-1
- new version

* Thu Dec 04 2025 zhullyb <zhullyb@outlook.com> - 20251203130751-1
- new version

* Wed Dec 03 2025 zhullyb <zhullyb@outlook.com> - 20251202060244-1
- new version

* Tue Dec 02 2025 zhullyb <zhullyb@outlook.com> - 20251201150926-1
- new version

* Mon Dec 01 2025 zhullyb <zhullyb@outlook.com> - 20251130074021-1
- new version

* Sun Nov 30 2025 zhullyb <zhullyb@outlook.com> - 20251129160841-1
- new version

* Sat Nov 29 2025 zhullyb <zhullyb@outlook.com> - 20251128085330-1
- new version

* Fri Nov 28 2025 zhullyb <zhullyb@outlook.com> - 20251127164540-1
- new version

* Thu Nov 27 2025 zhullyb <zhullyb@outlook.com> - 20251126134923-1
- new version

* Wed Nov 26 2025 zhullyb <zhullyb@outlook.com> - 20251125142217-1
- new version

* Tue Nov 25 2025 zhullyb <zhullyb@outlook.com> - 20251124114549-1
- new version

* Mon Nov 24 2025 zhullyb <zhullyb@outlook.com> - 20251123125944-1
- new version

* Sun Nov 23 2025 zhullyb <zhullyb@outlook.com> - 20251122135507-1
- new version

* Sat Nov 22 2025 zhullyb <zhullyb@outlook.com> - 20251121020256-1
- new version

* Fri Nov 21 2025 zhullyb <zhullyb@outlook.com> - 20251120132211-1
- new version

* Thu Nov 20 2025 zhullyb <zhullyb@outlook.com> - 20251119044456-1
- new version

* Sun Nov 16 2025 zhullyb <zhullyb@outlook.com> - 20251115145809-1
- new version

* Sat Nov 15 2025 zhullyb <zhullyb@outlook.com> - 20251114093154-1
- new version

* Fri Nov 14 2025 zhullyb <zhullyb@outlook.com> - 20251113062524-1
- new version

* Thu Nov 13 2025 zhullyb <zhullyb@outlook.com> - 20251112145348-1
- new version

* Wed Nov 12 2025 zhullyb <zhullyb@outlook.com> - 20251111115905-1
- new version

* Tue Nov 11 2025 zhullyb <zhullyb@outlook.com> - 20251110104019-1
- new version

* Mon Nov 10 2025 zhullyb <zhullyb@outlook.com> - 20251109074743-1
- new version

* Sun Nov 09 2025 zhullyb <zhullyb@outlook.com> - 20251108093039-1
- new version

* Sat Nov 08 2025 zhullyb <zhullyb@outlook.com> - 20251107100533-1
- new version

* Fri Nov 07 2025 zhullyb <zhullyb@outlook.com> - 20251106163204-1
- new version

* Thu Nov 06 2025 zhullyb <zhullyb@outlook.com> - 20251105132907-1
- new version

* Sun Nov 02 2025 zhullyb <zhullyb@outlook.com> - 20251101070148-1
- new version

* Sat Nov 01 2025 zhullyb <zhullyb@outlook.com> - 20251031084822-1
- new version

* Wed Oct 29 2025 zhullyb <zhullyb@outlook.com> - 20251028154325-1
- new version

* Tue Oct 28 2025 zhullyb <zhullyb@outlook.com> - 20251027071824-1
- new version

* Mon Oct 27 2025 zhullyb <zhullyb@outlook.com> - 20251026234004-1
- new version

* Sat Oct 25 2025 zhullyb <zhullyb@outlook.com> - 20251024063204-1
- new version

* Fri Oct 24 2025 zhullyb <zhullyb@outlook.com> - 20251023074437-1
- new version

* Thu Oct 23 2025 zhullyb <zhullyb@outlook.com> - 20251022135551-1
- new version

* Wed Oct 22 2025 zhullyb <zhullyb@outlook.com> - 20251021112448-1
- new version

* Tue Oct 21 2025 zhullyb <zhullyb@outlook.com> - 20251020145026-1
- new version

* Mon Oct 20 2025 zhullyb <zhullyb@outlook.com> - 20251019045243-1
- new version

* Sun Oct 19 2025 zhullyb <zhullyb@outlook.com> - 20251018085207-1
- new version

* Sat Oct 18 2025 zhullyb <zhullyb@outlook.com> - 20251017164316-1
- new version

* Fri Oct 17 2025 zhullyb <zhullyb@outlook.com> - 20251016234701-1
- new version

* Wed Sep 17 2025 zhullyb <zhullyb@outlook.com> - 20250916122507-1
- new version

* Sun Sep 07 2025 zhullyb <zhullyb@outlook.com> - 20250906011216-1
- new version

* Sat Aug 30 2025 zhullyb <zhullyb@outlook.com> - 20250829121920-1
- new version

* Wed Aug 27 2025 zhullyb <zhullyb@outlook.com> - 20250826221916-1
- new version

* Tue Aug 26 2025 zhullyb <zhullyb@outlook.com> - 20250825084009-1
- new version

* Fri Aug 22 2025 zhullyb <zhullyb@outlook.com> - 20250821174337-1
- new version

* Thu Aug 21 2025 zhullyb <zhullyb@outlook.com> - 20250820044243-1
- new version

* Thu Aug 14 2025 zhullyb <zhullyb@outlook.com> - 20250814002625-1
- new version

* Sat Jun 28 2025 zhullyb <zhullyb@outlook.com> - 20250627153051-1
- new version

* Thu Jun 26 2025 zhullyb <zhullyb@outlook.com> - 20250625164437-1
- new version

* Mon Jun 09 2025 zhullyb <zhullyb@outlook.com> - 20250608120644-1
- new version

* Fri Jun 06 2025 zhullyb <zhullyb@outlook.com> - 20250605152911-1
- new version

* Thu Jun 05 2025 zhullyb <zhullyb@outlook.com> - 20250604055844-1
- new version

* Tue Jun 03 2025 zhullyb <zhullyb@outlook.com> - 20250602083629-1
- new version

* Sun Jun 01 2025 zhullyb <zhullyb@outlook.com> - 20250531092551-1
- new version

* Thu May 29 2025 zhullyb <zhullyb@outlook.com> - 20250528105809-1
- new version

* Wed May 28 2025 zhullyb <zhullyb@outlook.com> - 20250527033106-1
- new version

* Tue May 27 2025 zhullyb <zhullyb@outlook.com> - 20250526120112-1
- new version

* Mon May 26 2025 zhullyb <zhullyb@outlook.com> - 20250525174731-1
- new version

* Sat May 24 2025 zhullyb <zhullyb@outlook.com> - 20250523165307-1
- new version

* Fri May 23 2025 zhullyb <zhullyb@outlook.com> - 20250522191816-1
- new version

* Thu May 22 2025 zhullyb <zhullyb@outlook.com> - 20250521095120-1
- new version

* Wed May 21 2025 zhullyb <zhullyb@outlook.com> - 20250520025700-1
- new version

* Tue May 20 2025 zhullyb <zhullyb@outlook.com> - 20250519095148-1
- new version

* Mon May 19 2025 zhullyb <zhullyb@outlook.com> - 20250519004248-1
- new version

* Thu May 08 2025 zhullyb <zhullyb@outlook.com> - 20250508005311-1
- new version

* Thu May 01 2025 zhullyb <zhullyb@outlook.com> - 20250430053132-1
- new version

* Mon Apr 28 2025 zhullyb <zhullyb@outlook.com> - 20250428010409-1
- new version

* Wed Apr 23 2025 zhullyb <zhullyb@outlook.com> - 20250422055726-1
- new version

* Tue Apr 22 2025 zhullyb <zhullyb@outlook.com> - 20250421090332-1
- new version

* Sun Apr 20 2025 zhullyb <zhullyb@outlook.com> - 20250419203945-1
- new version

* Thu Apr 17 2025 zhullyb <zhullyb@outlook.com> - 20250416191447-1
- new version

* Wed Apr 16 2025 zhullyb <zhullyb@outlook.com> - 20250415151718-1
- new version

* Tue Apr 15 2025 zhullyb <zhullyb@outlook.com> - 20250414034825-1
- new version

* Tue Apr 08 2025 zhullyb <zhullyb@outlook.com> - 20250407044718-1
- new version

* Sun Apr 06 2025 zhullyb <zhullyb@outlook.com> - 20250405160157-1
- new version

* Wed Apr 02 2025 zhullyb <zhullyb@outlook.com> - 20250401022534-1
- new version

* Sun Mar 30 2025 zhullyb <zhullyb@outlook.com> - 20250329145339-1
- new version

* Sat Mar 29 2025 zhullyb <zhullyb@outlook.com> - 20250328032133-1
- new version

* Fri Mar 28 2025 zhullyb <zhullyb@outlook.com> - 20250327125346-1
- new version

* Thu Mar 27 2025 zhullyb <zhullyb@outlook.com> - 20250326132209-1
- new version

* Tue Mar 18 2025 zhullyb <zhullyb@outlook.com> - 20250317014824-1
- new version

* Thu Mar 13 2025 zhullyb <zhullyb@outlook.com> - 20250312064659-1
- new version

* Sat Mar 08 2025 zhullyb <zhullyb@outlook.com> - 20250307074130-1
- new version

* Thu Mar 06 2025 zhullyb <zhullyb@outlook.com> - 20250305033558-1
- new version

* Mon Mar 03 2025 zhullyb <zhullyb@outlook.com> - 20250302153845-1
- new version

* Fri Feb 28 2025 zhullyb <zhullyb@outlook.com> - 20250227085631-1
- new version

* Thu Feb 27 2025 zhullyb <zhullyb@outlook.com> - 20250226161858-1
- new version

* Mon Feb 24 2025 zhullyb <zhullyb@outlook.com> - 20250223232811-1
- new version

* Sat Feb 22 2025 zhullyb <zhullyb@outlook.com> - 20250221152129-1
- new version

* Thu Feb 20 2025 zhullyb <zhullyb@outlook.com> - 20250219031756-1
- new version

* Mon Feb 17 2025 zhullyb <zhullyb@outlook.com> - 20250216152937-1
- new version

* Sun Feb 16 2025 zhullyb <zhullyb@outlook.com> - 20250215051417-1
- new version

* Sat Feb 15 2025 zhullyb <zhullyb@outlook.com> - 20250214013716-1
- new version

* Thu Feb 13 2025 zhullyb <zhullyb@outlook.com> - 20250212030559-1
- new version

* Mon Feb 10 2025 zhullyb <zhullyb@outlook.com> - 20250209081110-1
- new version

* Sat Feb 08 2025 zhullyb <zhullyb@outlook.com> - 20250207120917-1
- new version

* Fri Feb 07 2025 zhullyb <zhullyb@outlook.com> - 20250206143205-1
- new version

* Sat Jan 25 2025 zhullyb <zhullyb@outlook.com> - 20250124154827-1
- new version

* Sun Dec 22 2024 zhullyb <zhullyb@outlook.com> - 20241221105938-1
- new version

* Tue Dec 10 2024 zhullyb <zhullyb@outlook.com> - 20241210004721-1
- new version

* Wed Nov 13 2024 zhullyb <zhullyb@outlook.com> - 20241112092643-1
- new version

* Tue Nov 12 2024 zhullyb <zhullyb@outlook.com> - 20241111125054-1
- new version

* Tue Nov 05 2024 zhullyb <zhullyb@outlook.com> - 20241104071109-1
- new version

* Sun Oct 20 2024 zhullyb <zhullyb@outlook.com> - 20241013063848-1
- new version

* Sat Oct 19 2024 zhullyb <zhullyb@outlook.com> - null-1
- new version

* Mon Oct 14 2024 zhullyb <zhullyb@outlook.com> - 20241013063848-1
- new version

* Tue Oct 08 2024 zhullyb <zhullyb@outlook.com> - 20241007202930-1
- new version

* Sat Sep 21 2024 zhullyb <zhullyb@outlook.com> - 20240920063125-1
- new version

* Sun Sep 15 2024 zhullyb <zhullyb@outlook.com> - 20240914091803-1
- new version

* Sun Sep 08 2024 zhullyb <zhullyb@outlook.com> - 20240907043125-1
- new version

* Fri Sep 06 2024 zhullyb <zhullyb@outlook.com> - 20240905162746-1
- new version

* Wed Sep 04 2024 zhullyb <zhullyb@outlook.com> - 20240903080831-1
- new version

* Sun Sep 01 2024 zhullyb <zhullyb@outlook.com> - 20240831202649-1
- new version

* Fri Aug 30 2024 zhullyb <zhullyb@outlook.com> - 20240829063032-1
- new version

* Tue Aug 27 2024 zhullyb <zhullyb@outlook.com> - 20240826041130-1
- new version

* Sat Aug 24 2024 zhullyb <zhullyb@outlook.com> - 20240823035651-1
- new version

* Sun Aug 18 2024 zhullyb <zhullyb@outlook.com> - 20240817092737-1
- new version

* Thu Aug 15 2024 zhullyb <zhullyb@outlook.com> - 20240814034058-1
- new version

* Sun Aug 11 2024 zhullyb <zhullyb@outlook.com> - 20240810010807-1
- new version

* Fri Aug 09 2024 zhullyb <zhullyb@outlook.com> - 20240808133326-1
- new version

* Thu Aug 08 2024 zhullyb <zhullyb@outlook.com> - 20240807074444-1
- new version

* Sat Jul 27 2024 zhullyb <zhullyb@outlook.com> - 20240726161926-1
- new version

* Sun Jul 21 2024 zhullyb <zhullyb@outlook.com> - 20240720181558-1
- new version

* Sun Jul 14 2024 zhullyb <zhullyb@outlook.com> - 20240713050854-1
- new version

* Thu Jul 11 2024 zhullyb <zhullyb@outlook.com> - 20240710044910-1
- new version

* Wed Jul 10 2024 zhullyb <zhullyb@outlook.com> - 20240709143535-1
- new version

* Tue Jul 09 2024 zhullyb <zhullyb@outlook.com> - 20240708041141-1
- new version

* Mon Jul 08 2024 zhullyb <zhullyb@outlook.com> - 20240707162925-1
- new version

* Tue Jun 25 2024 zhullyb <zhullyb@outlook.com> - 20240624143214-1
- new version

* Sat Jun 22 2024 zhullyb <zhullyb@outlook.com> - 20240621160143-1
- new version

* Sat Jun 15 2024 zhullyb <zhullyb@outlook.com> - 20240614093027-1
- new version

* Thu Jun 13 2024 zhullyb <zhullyb@outlook.com> - 20240612095513-1
- new version

* Wed Jun 05 2024 zhullyb <zhullyb@outlook.com> - 20240604215500-1
- new version

* Thu May 09 2024 zhullyb <zhullyb@outlook.com> - 20240508170917-1
- new version

* Mon May 06 2024 zhullyb <zhullyb@outlook.com> - 20240505132300-1
- new version

* Sun May 05 2024 zhullyb <zhullyb@outlook.com> - 20240504141043-1
- new version

* Sat Apr 27 2024 zhullyb <zhullyb@outlook.com> - 20240426060244-1
- new version

* Fri Dec 01 2023 zhullyb <zhullyb@outlook.com> - 20231128180936-1
- new version

* Sun Mar 19 2023 zhullyb <zhullyb@outlook.com> - 20230318081709-1
- First Version

