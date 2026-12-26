<!-- ky-reader:start -->
<p><a href="https://puvkid.github.io/PUVKID/?lang=en#project=AstryxThemeEngine"><img alt="PUVKID" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/logo.svg" width="38" /></a></p>
<h1 id="project-title">Astryx Theme Engine</h1>

<!-- portfolio-doc-nav:start -->

[한국어](../README.md) · [English](README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=AstryxThemeEngine&view=doc)

**Reading levels** · [1 Beginner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [2 Explorer](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [3 Practitioner](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [4 Advanced](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [5 Expert](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)

<!-- portfolio-doc-nav:end -->
<p>Manage shared interface colors and design tokens in Rust.</p>
<p><a href="https://puvkid.github.io/PUVKID/?lang=en#project=AstryxThemeEngine">Open portfolio ↗</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=AstryxThemeEngine&amp;view=rounds">Revisions</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=AstryxThemeEngine&amp;view=docs">Documents</a> &nbsp;·&nbsp; <a href="../README.md">한국어</a> &nbsp;·&nbsp; <a href="README.md">English</a></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/AstryxThemeEngine-dark.svg" /><img alt="HEX color inputs → Transform colors in Rust → Shared design tokens → Export UI resources" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/AstryxThemeEngine-light.svg" width="540" /></picture></p>
<p>HEX color inputs → Transform colors in Rust → Shared design tokens → Export UI resources</p>
<p><strong>Reading level</strong> &nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md">1 Beginner</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md">2 Explorer</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md">3 Practitioner</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md">4 Advanced</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md">5 Expert</a></p>
<!-- ky-reader:end -->

<div align="center">

<a name="astryx-theme-engine-1"></a>

A Rust generator that preserves project colors across four UI theme formats

![Palette-to-output flow](../assets/소개.svg)

[한국어](../README.md) · [Code](../src/main.rs) · [Revision 1](1차/상세.md) · [All revisions](docs/전체차수.md)

</div>

| Reading level | Starting point |
| :--- | :--- |
| **[LEVEL 1 - Beginner](docs/읽기안내/레벨1.md)** | First introduction to theme output |
| **[LEVEL 2 - Explorer](docs/읽기안내/레벨2.md)** | Connections between inputs and outputs |
| **[LEVEL 3 - Practitioner](docs/읽기안내/레벨3.md)** | Build and application integration |
| **[LEVEL 4 - Advanced](docs/읽기안내/레벨4.md)** | Parser, color math and extension boundaries |
| **[LEVEL 5 - Expert](docs/읽기안내/레벨5.md)** | Reproduction and evidence review |

## Functions

| Output | Contents | Consumer |
| :---: | :--- | :--- |
| **CSS** | Color, font, spacing, radius tokens and mode selectors | Existing web styles, after the official theme where used |
| **QSS** | Qt controls, tables, menus, dialogs and interaction states | Qt application stylesheet |
| **JSON** | Mode and six resolved colors, plus fixed values for control height 44, radii 10 and 16, spacing 4, and font weight 700 | A platform-specific theme adapter |
| **Android XML** | Six named color resources | Android build resources |

Choose an output format and light or dark mode. All six color inputs are optional, and each omitted color uses the default for the chosen mode. RGB values are preserved and written as uppercase HEX.

Light CSS declares tokens at :root and at the explicit light selectors. Dark CSS declares them at the explicit dark selectors. The application sets the matching dark attribute, since the generated CSS has no system color preference query. QSS writes the selected mode’s colors into the Qt rules, so the application selects which stylesheet to use. Applications implement switching and preference persistence.

## Revisions

| Revision | Change | Material |
| :---: | :--- | :--- |
| **Revision 1** | Rust theme generation, strict input rejection and pinned official packages | [Folder](1차/) · [Details](1차/상세.md) · [Comparison guide](1차/전체비교.md) |

Only revision 1 exists. There is no separate final delivery. As the first public version, all files are additions rather than changes from an earlier commit.

## Build and call

Prepare Rust stable with the MSVC toolchain, Visual Studio C++ build tools and a Windows SDK.

Run in a developer PowerShell that already provides the compiler, linker and SDK. Cargo.toml uses edition 2024; the checked compiler was Rust 1.100.0.

The Rust program has no external crate dependencies. The public script resolves cargo from the current shell instead of a machine-specific directory.

```powershell
./빌드.ps1 -Mode release
./빌드.ps1 -Mode test
python -B -X utf8 ./검사.py
./target/release/astryx-theme.exe --format css --mode light --accent '#4168D6'
```

Run these commands at the repository root. The default path in `검사.py` is for the Windows executable. The public Rust source was also built and its command-line output checked separately under WSL Linux. The Windows build script was verified separately in a prepared MSVC and Windows SDK environment. Neither Rust CLI check covers UI integration or application behavior on individual platforms. When redirecting stdout, explicitly use UTF-8 in the calling shell. Optional `npm ci --ignore-scripts` reproduces the official Astryx packages; it is not required for the Rust build.

## Evidence and limits

| Evidence | Checked scope | Interpretation |
| :--- | :--- | :--- |
| **Six Rust unit tests** | Colors, arguments, four formats and two modes, luminance, blending | Existing same-source evidence is reused |
| **Actual CLI: eight valid, five rejected** | four formats and two modes, palette preservation, UTF-8, invalid input | Existing execution evidence is reused |
| **Independent direct checks** | Four formats, six colors, seven QSS state selectors, two extra rejected inputs | Actual calls by a separate reviewer |
| **Official Astryx npm CLI doctor** | Ten passes, two warnings, zero failures | This separate npm configuration check flagged web CSS and ThemeProvider integration. It did not test runtime UI behavior. |

This program does not draw an application screen and is not the official Astryx React component library.

Each application must consume the generated output or invoke the executable at startup/theme change, then connect the result to its real interface.

Direct React component use and CSS/Qt/native adapters are different forms of integration.

Font-family tokens request NanumGothic variants; this repository does not bundle a font file.

Font installation/bundling and licensing belong to the consumer.

Theme-choice persistence, accessible names, navigation, reduced motion and responsive layout also belong to each application.

The QSS input/button minimum height is42px plus borders, while JSON carries the common control value44.

This is not a fixed44px rule for every widget.

The program performs no networking, authentication, training, ordering or user-file writes.

Saving stdout to a file is the caller's action. **Performance improvement has not been measured.** Engine checks do not establish every consumer application's full functionality, device behavior, installer or deployment status.

The derived accent text color is written to a CSS token and used for selected text in the QSS input controls that take the accent selection background. JSON and Android XML omit this color and the derived interaction colors. Check contrast in the consuming application.

## Sources and rights

Official sources are [meta/astryx](https://github.com/meta/astryx) and its [core guide](https://github.com/meta/astryx/blob/main/packages/core/README.md). The npm lock pins core/theme-neutral/CLI 0.7.17, React/ReactDOM 19.2.0 and StyleX 0.19.0. The [upstream MIT notice](../vendor/Astryx-MIT-LICENSE.txt) is preserved without assigning a new license to the project's own Rust code. No separate license for that code is declared. There is no paper manuscript. [Change log](docs/변경기록.md) and the full comparison record the public additions.

## Public build verification status

The current public Rust source was built and checked offline under WSL Linux with Rust 1.85.1. All six unit tests, eight valid CLI output cases and five invalid argument cases passed. These results cover the Linux command-line tool. The Windows build script has the separate MSVC evidence below.

At the first attempt, the public path-independent script did not finish release within 300 seconds; only that command was terminated, and its test branch was not reached.

That failure is retained.

On 2026-11-26, both release and test branches of the same public script exited 0 in a prepared MSVC/Windows SDK developer environment with process-local concurrency limits; all six unit tests passed.

The newly built release executable also passed all eight valid-output and five invalid-input CLI checks.

The earlier delay remains unexplained. This is not evidence of a speed improvement or validation of arbitrary Windows environments.
