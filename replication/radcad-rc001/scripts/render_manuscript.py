from __future__ import annotations

import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = ROOT / "docs/submission_package/Manuscript_RC001.md"
LATEX = ROOT / "docs/submission_package/Manuscript_RC001.tex"
PLACEHOLDER = "RC001FIGUREPLACEHOLDER"


def convert(markdown: str, *, shift: int = 0) -> str:
    command = [
        "pandoc",
        "--from=markdown+pipe_tables+implicit_figures",
        "--to=latex",
        "--wrap=none",
    ]
    if shift:
        command.append(f"--shift-heading-level-by={shift}")
    result = subprocess.run(
        command,
        input=markdown,
        text=True,
        check=True,
        capture_output=True,
    )
    return result.stdout.strip()


def figure_tex(caption: str, path: str) -> str:
    caption_tex = convert(caption).rstrip()
    return (
        "\\begin{figure}[htbp]\\centering\n"
        + "\\includegraphics[width=\\linewidth]{" + path + "}\n"
        + "\\caption{" + caption_tex + "}\n"
        + "\\end{figure}"
    )


def main() -> None:
    source = MARKDOWN.read_text(encoding="utf-8")
    title_match = re.match(r"#\s+(.+?)\s*\n", source)
    if not title_match:
        raise ValueError("Manuscript Markdown must start with a title heading")
    title = title_match.group(1)
    abstract_start = source.index("## Abstract")
    intro_start = source.index("## Introduction")
    refs_start = source.index("## References")
    abstract_block = source[abstract_start + len("## Abstract"):intro_start]
    abstract = abstract_block.split("**Keywords:**", 1)[0].strip()
    keywords = re.search(r"\*\*Keywords:\*\*\s*(.+)", abstract_block)
    if not keywords:
        raise ValueError("Could not find keywords after the abstract")
    body = source[intro_start:refs_start]
    references = source[refs_start + len("## References"):].strip()

    figures: list[str] = []
    for index, match in enumerate(
        re.finditer(r"!\[(.*?)\]\((.*?)\)", body, flags=re.DOTALL)
    ):
        caption, path = match.group(1), match.group(2).split()[0]
        token = f"{PLACEHOLDER}{index}"
        figures.append(figure_tex(caption, path))
        body = body.replace(match.group(0), token, 1)
    if not figures:
        raise ValueError("Could not locate any figure in the manuscript")

    body_tex = convert(body, shift=-1)
    for index, tex in enumerate(figures):
        body_tex = body_tex.replace(f"{PLACEHOLDER}{index}", tex)

    # Tables inherit the manuscript's double spacing; set them single-spaced.
    body_tex = body_tex.replace(
        "\\begin{longtable}", "\\begin{singlespace}\\small\\begin{longtable}"
    ).replace("\\end{longtable}", "\\end{longtable}\\end{singlespace}")

    for number in (1, 2, 3, 4):
        body_tex = body_tex.replace(
            f"\\textbf{{Table {number}.",
            f"\\Needspace{{6\\baselineskip}}\n\\textbf{{Table {number}.",
        )
    body_tex = body_tex.replace(
        "\\section{Conclusion}", "\\Needspace{18\\baselineskip}\n\\section{Conclusion}"
    )
    body_tex = body_tex.replace(
        "\\textbf{AI use:}", "\\Needspace{8\\baselineskip}\n\\textbf{AI use:}"
    )
    references_tex = convert(references)

    preamble = r"""% Initial-submission PDF for the Artificial Life manuscript candidate.
% Generated from Manuscript_RC001.md by scripts/render_manuscript.py.
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}
\usepackage{microtype}
\usepackage{setspace}
\usepackage{hanging}
\doublespacing
\usepackage{amsmath,amssymb}
\usepackage{longtable,booktabs,array,calc}
\newcounter{none}
\usepackage{graphicx}
\usepackage{xurl}
\usepackage{hyperref}
\usepackage{needspace}
\hypersetup{hidelinks}
\setcounter{secnumdepth}{0}
\emergencystretch=3em
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
"""
    title_author = (
        "\\title{" + title + "}\n"
        "\\author{Shehzad Ahmed\\\\\n"
        "\\small Department of Finance, Independent University, Bangladesh (IUB)\\\\\n"
        "\\small Plot 16, Block B, Aftabuddin Ahmed Road, Bashundhara Residential Area, Dhaka 1245, Bangladesh\\\\\n"
        "\\small Corresponding author: \\href{mailto:shehzad0002@gmail.com}{shehzad0002@gmail.com}\\quad "
        "ORCID: \\href{https://orcid.org/0009-0007-3538-6811}{0009-0007-3538-6811}}\n"
        "\\date{}\n"
    )
    document = (
        preamble
        + title_author
        + "\\begin{document}\n\\maketitle\n"
        + "\\begin{abstract}\n\\begin{singlespace}\\small\n"
        + convert(abstract)
        + "\n\\end{singlespace}\\end{abstract}\n"
        + "\\noindent\\textbf{Keywords:} "
        + convert(keywords.group(1))
        + "\n\\newpage\n"
        + body_tex
        + "\n\\section{References}\n\\begingroup\n"
        + "\\interlinepenalty=10000\\relax\n\\begin{hangparas}{0.5in}{1}\n"
        + references_tex
        + "\n\\end{hangparas}\n\\endgroup\n\\end{document}\n"
    )
    LATEX.write_text(document, encoding="utf-8")
    print(f"Wrote {LATEX} ({len(figures)} figures)")


if __name__ == "__main__":
    main()
