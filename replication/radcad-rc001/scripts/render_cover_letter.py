from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = ROOT / "docs/submission_package/Cover_Letter_Artificial_Life.md"
LATEX = ROOT / "docs/submission_package/Cover_Letter_Artificial_Life.tex"


def main() -> None:
    source = MARKDOWN.read_text(encoding="utf-8")
    body = subprocess.run(
        ["pandoc", "--from=markdown", "--to=latex", "--wrap=none"],
        input=source,
        text=True,
        check=True,
        capture_output=True,
    ).stdout.strip()
    document = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}
\usepackage{microtype}
\usepackage{setspace}
\setstretch{1.03}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.55em}
\usepackage{xurl}
\usepackage{hyperref}
\hypersetup{hidelinks}
\pagestyle{empty}
\emergencystretch=2em
\begin{document}
""" + body + "\n\\end{document}\n"
    LATEX.write_text(document, encoding="utf-8")
    print(f"Wrote {LATEX}")


if __name__ == "__main__":
    main()
