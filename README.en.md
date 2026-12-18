<div align="center">

<a href="https://linuxcli.ir"><img src="images/cover.webp" alt="Cover of the Persian translation of The Linux Command Line" width="220"></a>

# The Linux Command Line — Persian (Farsi) Translation

**A complete, free guide to the Linux command line, the Bash shell and shell scripting, in Persian**

[![License: CC BY-NC-ND 3.0](https://img.shields.io/badge/license-CC%20BY--NC--ND%203.0-lightgrey.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/linux-command-line/tlcl-persian?label=release)](https://github.com/linux-command-line/tlcl-persian/releases/latest)
[![Build PDF](https://github.com/linux-command-line/tlcl-persian/actions/workflows/build.yml/badge.svg)](https://github.com/linux-command-line/tlcl-persian/actions/workflows/build.yml)
[![Website](https://img.shields.io/badge/website-linuxcli.ir-0b6e4f.svg)](https://linuxcli.ir)

[Read online](https://linuxcommandline.ir) · [Download PDF](https://github.com/linux-command-line/tlcl-persian/releases/latest/download/tlcl-persian-1st-edition.pdf) · [Chapters](docs/outline.md) · [Build from source](docs/BUILDING.md) · [Report a problem](https://github.com/linux-command-line/tlcl-persian/issues/new/choose) · [فارسی](README.md)

</div>

## About

*The Linux Command Line* by William E. Shotts, Jr. teaches Linux from the first command to complete shell scripts. This repository holds the **LaTeX source of its Persian translation** by Mohammad Mehdinejad, made with the author's written permission and based on the sixth internet edition (24.11, 1 November 2024).

The book has 36 chapters in four parts: *Learning the Shell*, *Configuration and the Environment*, *Common Tasks and Essential Tools*, and *Writing Shell Scripts*. It covers navigation, files and directories, redirection, permissions, processes, the environment, the vi editor, the prompt, package management, storage media, networking, searching for files, archiving and backup, regular expressions, text processing, formatting and printing, compiling programs, and scripting with `if`, `case`, `while`, `until`, `for`, positional parameters, strings, numbers and arrays.

## Get the book

| File | Format | Size | Download |
|---|---|---:|---|
| `tlcl-persian-1st-edition.pdf` | A4, 697 pages | about 5 MB | [latest](https://github.com/linux-command-line/tlcl-persian/releases/latest/download/tlcl-persian-1st-edition.pdf) · [v1.0.0](https://github.com/linux-command-line/tlcl-persian/releases/download/v1.0.0/tlcl-persian-1st-edition.pdf) |

Also available to read online at [linuxcommandline.ir](https://linuxcommandline.ir). The full chapter list with English titles is in [docs/outline.md](docs/outline.md).

## Build the PDF from source

You need TeX Live with XeLaTeX and the `xepersian` package, plus `latexmk`. On Ubuntu or Debian:

```bash
sudo apt install texlive-xetex texlive-lang-arabic texlive-lang-other \
                 texlive-latex-extra texlive-fonts-recommended texlive-science latexmk

git clone https://github.com/linux-command-line/tlcl-persian.git
cd tlcl-persian
make            # writes build/tlcl-persian-1st-edition.pdf
make check      # validates the source layout; needs only Python 3.8+
```

See [docs/BUILDING.md](docs/BUILDING.md) for details and troubleshooting. Note that the PDF in Releases was typeset with a different tool than this LaTeX source, so page numbers and line breaks can differ; the text is the same.

## Repository layout

```text
main.tex          entry point: order of parts and chapters
preamble/         packages, fonts, page layout, macros, PDF metadata
frontmatter/      title page, copyright, prefaces
parts/            the four part titles
chapters/         chapter-01.tex ... chapter-36.tex
images/           figures and cover
fonts/            Vazirmatn and Liberation fonts with their licenses
docs/             outline, build guide, typesetting conventions
tools/check.py    source validation and statistics (no TeX required)
```

## Contributing

Found a typo or a translation error? [Open an issue](https://github.com/linux-command-line/tlcl-persian/issues/new/choose). Because the book is licensed *NoDerivatives*, this repository is for **correcting this translation**, not for making separate versions. See [CONTRIBUTING.md](CONTRIBUTING.md) (in Persian) and [docs/TYPESETTING.md](docs/TYPESETTING.md) for the source conventions.

## License and citation

Released under [CC BY-NC-ND 3.0](https://creativecommons.org/licenses/by-nc-nd/3.0/) with the author's permission. Original © William E. Shotts, Jr.; Persian translation © Mohammad Mehdinejad. You may share the unmodified translation non-commercially with attribution; you may not sell it or publish modified versions. Ask the translator before anything beyond that. Fonts in `fonts/` are under the SIL Open Font License ([details](fonts/README.md)). GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff).

Original book: [linuxcommand.org/tlcl.php](https://linuxcommand.org/tlcl.php) · Translator: [mohammadmehdinejad.ir](https://mohammadmehdinejad.ir)
