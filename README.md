<!-- ky-reader:start -->
<p><a href="https://puvkid.github.io/PUVKID/?lang=ko#project=AstryxThemeEngine"><img alt="PUVKID" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/logo.svg" width="38" /></a></p>
<h1 id="project-title">Astryx 테마 엔진</h1>

<!-- portfolio-doc-nav:start -->

[한국어](README.md) · [English](en/README.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=AstryxThemeEngine&view=doc)

**읽기 수준** · [1 입문](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [2 초급](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [3 중급](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [4 고급](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [5 전문가](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)

<!-- portfolio-doc-nav:end -->
<p>화면에서 함께 쓰는 색상과 스타일 값을 Rust로 관리합니다.</p>
<p><a href="https://puvkid.github.io/PUVKID/?lang=ko#project=AstryxThemeEngine">포트폴리오에서 보기 ↗</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=AstryxThemeEngine&amp;view=rounds">전체 차수</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=AstryxThemeEngine&amp;view=docs">문서</a> &nbsp;·&nbsp; <a href="README.md">한국어</a> &nbsp;·&nbsp; <a href="en/README.md">English</a></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/AstryxThemeEngine-dark.svg" /><img alt="HEX 색상 입력 → Rust로 색상 변환 → 공통 디자인 토큰 → 웹·앱 리소스 출력" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/AstryxThemeEngine-light.svg" width="540" /></picture></p>
<p>HEX 색상 입력 → Rust로 색상 변환 → 공통 디자인 토큰 → 웹·앱 리소스 출력</p>
<p><strong>읽기 수준</strong> &nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md">1 입문</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md">2 초급</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md">3 중급</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md">4 고급</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md">5 전문가</a></p>
<!-- ky-reader:end -->

<div align="center">

<a name="astryx-공통-테마-엔진"></a>

## 입력부터 출력까지

프로젝트 색상을 보존하며 네 가지 화면용 테마를 생성하는 Rust 도구

![입력 팔레트에서 네 가지 출력으로 이어지는 처리 흐름](assets/소개.svg)

[English](en/README.md) · [코드](src/main.rs) · [1차 설명](1차/상세.md) · [전체 차수](docs/전체차수.md)

</div>

| 읽기 수준 | 출발점 |
| :--- | :--- |
| **[레벨 1 · 입문](docs/읽기안내/레벨1.md)** | 테마와 출력 파일을 처음 접하는 분 |
| **[레벨 2 · 초급](docs/읽기안내/레벨2.md)** | 입력과 출력의 연결을 살펴보는 분 |
| **[레벨 3 · 중급](docs/읽기안내/레벨3.md)** | 직접 빌드하고 앱에 연결하는 분 |
| **[레벨 4 · 고급](docs/읽기안내/레벨4.md)** | 파싱·색상 계산·출력을 확장하는 분 |
| **[레벨 5 · 전문가](docs/읽기안내/레벨5.md)** | 재현 조건과 검증 범위를 검토하는 분 |

## 실제 기능

| 출력 | 담는 내용 | 연결할 곳 |
| :---: | :--- | :--- |
| **CSS** | 색상·글꼴·간격·모서리 변수와 모드 선택자 | 웹 화면의 기존 스타일 또는 공식 Astryx 테마 뒤 |
| **QSS** | Qt 위젯 스타일과 hover·focus·pressed·selected·disabled 상태 | Qt 앱의 스타일시트 |
| **JSON** | 모드와 적용할 색상 6개, 고정 수치(컨트롤 높이 44, 반경 10·16, 간격 4, 글꼴 굵기 700) | 플랫폼별 테마 변환 코드 |
| **Android XML** | 6개 이름 있는 색상 리소스 | Android 빌드 리소스 |

출력 형식과 라이트·다크 모드를 지정합니다. 여섯 색상은 필요한 것만 바꿀 수 있고, 생략한 색상에는 해당 모드의 기본값을 씁니다. 지정한 RGB 값은 유지되고 HEX는 대문자로 출력됩니다. 라이트 CSS는 :root와 라이트 모드 선택자에, 다크 CSS는 다크 모드 선택자에 변수를 선언합니다. 앱이 어두운 화면을 표시할 요소에 다크 속성을 설정해야 하며, 생성 CSS에는 운영체제 모드를 감지하는 미디어 쿼리가 없습니다. QSS는 지정한 모드의 색을 위젯 규칙에 직접 기록하므로 앱이 사용할 스타일시트를 선택합니다. 앱이 테마 전환과 선택 저장을 맡습니다.

## 차수

| 차수 | 핵심 변경 | 자료 |
| :---: | :--- | :--- |
| **1차** | Rust 테마 생성·입력 거부·공식 패키지 버전 고정 | [폴더](1차/) · [상세](1차/상세.md) · [전체 비교](1차/전체비교.md) |

확인된 차수는 1차뿐이며 별도의 최종 납품본은 없습니다. 최초 공개이므로 이전 커밋과의 비교 대신 공개 파일의 전체 추가 내용을 연결합니다.

## 빌드와 호출

Windows에서 Rust stable의 MSVC 도구 체인, Visual Studio C++ 빌드 도구와 Windows SDK를 준비합니다. `Cargo.toml`은 edition 2024이며 검증한 Rust는 1.100.0입니다. Rust 외부 크레이트 의존성은 없습니다. 공개 스크립트는 특정 컴퓨터 경로를 요구하지 않도록 cargo를 현재 개발자 PowerShell에서 찾습니다.

```powershell
./빌드.ps1 -Mode release
./빌드.ps1 -Mode test
python -B -X utf8 ./검사.py
./target/release/astryx-theme.exe --format css --mode light --accent '#4168D6'
```

`검사.py`의 기본 실행 경로는 Windows용입니다. 공개 Rust 소스의 빌드와 명령줄 출력은 WSL Linux에서도 별도로 확인했습니다. Windows 빌드 스크립트는 준비된 MSVC·Windows SDK 환경에서 별도로 검증했습니다. 이 Rust CLI 검사로는 각 앱의 화면 연동이나 플랫폼별 UI 동작을 확인할 수 없습니다. 출력 리다이렉션을 쓸 때는 호출 셸의 UTF-8 저장 설정을 확인합니다. `npm ci --ignore-scripts`는 공식 Astryx 패키지 재현용 선택 단계이며 Rust 빌드에는 필요하지 않습니다.

## 검증과 한계

| 근거 | 확인 범위 | 해석 |
| :--- | :--- | :--- |
| **Rust 단위검사 6개** | 색상 파싱·인수·4개 형식·2개 모드·명도·혼합 | 기존 같은 소스 검사 재사용 |
| **실제 CLI 정상 8개·거부 5개** | 4개 형식·2개 모드, 팔레트·UTF-8·잘못된 입력 | 기존 실행 근거 재사용 |
| **독립 확인** | 4형식·6색, QSS 상태7선택자, 추가 거부2 | 구현자와 다른 검토자의 실제 호출 |
| **공식 Astryx npm CLI의 doctor** | 통과 10개·경고 2개·실패 0개 | 별도 npm 설정 진단에서 웹 CSS와 ThemeProvider 연결을 경고로 표시했습니다. 실제 UI 동작은 검사하지 않았습니다. |

이 도구는 화면을 직접 그리는 앱이나 공식 Astryx React 컴포넌트 라이브러리가 아닙니다. 각 앱이 생성물을 읽거나 기동·테마 전환 때 실행 파일을 호출하고 그 결과를 실제 화면에 연결해야 합니다.

공식 React 컴포넌트를 쓰는 앱과 CSS·Qt·네이티브로 연동하는 앱은 구분해야 합니다.

기본 글꼴 이름은 NanumGothic 계열이며 실제 글꼴 파일을 이 저장소에 포함하지 않습니다. 설치·번들링과 라이선스 확인은 호출 앱의 책임입니다. 테마 선택 저장, 접근성 이름, 화면 탐색, 모션 축소, 반응형 배치는 호출 앱이 구현합니다.

QSS 입력·버튼의 최소 높이42px에 테두리가 더해지며 JSON의 공통 컨트롤 수치는44입니다. 모든 위젯이 고정44px이라는 의미가 아닙니다.

도구 자체에는 네트워크·인증·학습·주문·사용자 파일 쓰기가 없습니다. 셸에서 출력을 파일로 저장하는 것은 호출자가 하는 작업입니다. **성능 개선은 실측하지 않았습니다.** 공통 엔진 검사로 개별 앱 전체 기능·실기기·설치·배포의 정상 여부를 보증하지 않습니다.

강조색 위 글자색은 CSS 변수와 QSS의 한 줄 입력 계열 선택 텍스트에 쓰입니다. JSON과 Android XML은 이 파생 글자색이나 상호작용 상태 색을 내보내지 않습니다. 앱에 적용한 뒤 대비를 확인합니다.

## 출처와 권리

공식 자료는 [meta/astryx](https://github.com/meta/astryx)와 [core 안내](https://github.com/meta/astryx/blob/main/packages/core/README.md)입니다. `package-lock.json`은 core/theme-neutral/CLI 0.7.17, React/ReactDOM 19.2.0, StyleX 0.19.0을 고정합니다. 공식 코드의 [MIT 고지](vendor/Astryx-MIT-LICENSE.txt)를 보존했습니다. 이 고지는 자체 Rust 코드에 새 라이선스를 부여한다는 뜻이 아닙니다. 자체 코드에는 별도 라이선스를 선언하지 않았습니다.

논문 원고가 없는 소프트웨어 도구입니다. 공개 파일 목록·사소한 차이는 [변경 기록](docs/변경기록.md)과 전체 비교에서 확인할 수 있습니다.

## 공개 빌드 재현 확인 상태

현재 공개 Rust 소스를 WSL Linux에서 Rust 1.85.1로 오프라인 빌드·검사했습니다. 단위 검사 6개와 CLI 정상 출력 8개·오류 입력 5개가 통과했습니다. 이 결과는 Linux 명령줄에 해당합니다. Windows 빌드 스크립트는 아래의 별도 MSVC 검증 기록을 참고하세요.

공개 빌드 스크립트의 최초 release 시도는 300초 안에 완료되지 않아 해당 명령만 종료했고 당시 test 분기는 도달하지 않았습니다.

이 실패 기록은 보존합니다. 2026-11-26 지원되는 MSVC·Windows SDK 개발자 환경에서 프로세스 작업 수를 제한한 후 같은 공개 스크립트의 release와 test 두 분기를 실제 호출해 모두 종료 코드 0, 단위검사 6개 통과를 확인했습니다.

지연 원인은 미확정이며 속도 개선으로 해석하지 않습니다. 다른 Windows 환경의 준비 상태까지 검증한 것은 아닙니다.
