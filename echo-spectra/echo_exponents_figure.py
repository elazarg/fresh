"""Rebuild the proxy exponent figure with Python 3 and pdfLaTeX (TikZ)."""

from math import exp, log, log1p
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


def log_denominators(stop):
    """Return log(q_0), ..., log(q_stop) without forming the denominators."""
    terms = [0.0, log(2)]
    for index in range(1, stop):
        dominant = log(2) + (index + 1) * terms[-1]
        terms.append(dominant + log1p(exp(terms[-2] - dominant)))
    return terms


def interval_commands(stop):
    logs = log_denominators(stop + 1)
    commands = []
    for index in range(1, stop + 1):
        current, following = logs[index : index + 2]
        scale = current + following
        if index % 2:
            # q_n is even and 1/q_{n+1}² <= M <= 2/q_{n+1}².
            color = "even"
            lower, upper = 2 * following - log(2), 2 * following
        else:
            # q_n is odd and 1/(4q_n²) <= M <= 2/q_n².
            color = "odd"
            lower, upper = 2 * current - log(2), 2 * current + log(4)
        commands.append(
            rf"\band{{{color}}}{{{index}}}{{{lower / scale:.9f}}}{{{upper / scale:.9f}}}"
        )
    return "\n".join(commands)


TEMPLATE = r"""
\documentclass[tikz,border=5pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath}
\definecolor{even}{HTML}{14638B}
\definecolor{odd}{HTML}{A63D21}
\definecolor{ink}{HTML}{212931}
\definecolor{guide}{HTML}{A9B2B9}
\newcommand{\band}[4]{
    \draw[#1,line width=1.25pt,line cap=round] (#2,#3) -- (#2,#4);
    \draw[#1,line width=1.1pt,line cap=round]
        ([xshift=-2pt]#2,#3) -- ([xshift=2pt]#2,#3)
        ([xshift=-2pt]#2,#4) -- ([xshift=2pt]#2,#4);
}
\begin{document}
\begin{tikzpicture}[x=.238in,y=.84in,text=ink]
\node[anchor=west,inner sep=0pt,font=\large\bfseries] at (.5,2.54)
    {Subsequences approaching exponents 0 and 2};
\node[anchor=west,inner sep=0pt,font=\small] at (.5,2.33)
    {Proved bounds on the arithmetic proxy at selected response times};
\foreach \level in {0,.5,1,1.5,2} {
    \draw[guide,very thin] (.5,\level) -- (18.5,\level);
    \node[anchor=east,font=\small] at (.45,\level)
        {\pgfmathprintnumber{\level}};
}
\draw[ink,line width=.45pt] (.5,2.12) -- (.5,0) -- (18.5,0);
\foreach \index in {1,3,6,9,12,15,18} {
    \draw[ink,line width=.45pt] (\index,0) -- (\index,-.038);
    \node[anchor=north,font=\small] at (\index,-.048) {\index};
}
\node[rotate=90,font=\small] at (-1.45,1.06)
    {Proxy exponent \(\log M_a(\varepsilon_n)/\log\varepsilon_n\)};
\node[font=\small] at (9.5,-.31)
    {Convergent index \(n\) at \(\varepsilon_n=(q_n q_{n+1})^{-1}\)};
BANDS
\node[text=even,anchor=west,font=\small\bfseries] at (10.2,1.38)
    {Even denominator \(q_n\)};
\node[text=odd,anchor=west,font=\small\bfseries] at (10.2,.36)
    {Odd denominator \(q_n\)};
\node[anchor=west,align=left,inner sep=0pt,font=\footnotesize] at (.5,-.56)
    {Each mark spans a proved interval. The fixed delay has digits \(A_{n+1}=2q_n^n\).};
\end{tikzpicture}
\end{document}
"""


def main():
    output = Path(__file__).with_suffix(".pdf").resolve()
    with TemporaryDirectory() as temp:
        source = Path(temp) / "figure.tex"
        source.write_text(TEMPLATE.replace("BANDS", interval_commands(18)), encoding="utf-8")
        process = subprocess.run(
            ["pdflatex", "-halt-on-error", "-interaction=nonstopmode", source.name],
            cwd=temp,
            env={**os.environ, "SOURCE_DATE_EPOCH": "0"},
            capture_output=True,
            text=True,
        )
        if process.returncode:
            raise SystemExit(process.stdout + process.stderr)
        shutil.copyfile(source.with_suffix(".pdf"), output)


if __name__ == "__main__":
    main()
