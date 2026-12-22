#!/usr/bin/env python3
"""Proposed changes of version 3 of paper 2 (auditor C, 22 December 2026).

usage: p2c_fixes_v3.py v3.tex outdir
Writes outdir/v3-C.tex (required change), outdir/v3-C-all.tex (also the optional change and the planned
text on the audits at the marked place) and v3-fixes-C.diff next to this script. Every old text must occur once.
"""
import difflib
import hashlib
import pathlib
import subprocess
import sys

SHA = "f96714eba66bf5887ea7d23875ca803d7da8558561d069b453c146b17ea36873"

REQUIRED = [(
    r"We quote \cite{BBH94} after \cite{Bre94,Mir94}, \cite{Str93,Str94} after \cite{Bre94,GL1}, and \cite{San98} "
    r"after \cite{MRV21}. We have seen only the abstracts or the first pages of "
    r"\cite{BBBO01,BOS04,CM95,CM96,Mir94,Mod85,Mod89}.",
    r"We quote \cite{BBH94} after \cite{Bre94,LR96,Mir94}, \cite{Mod89} after S.~Villegas, arXiv:2003.04400, "
    r"Theorem~2.2, \cite{Str93,Str94} after \cite{Bre94,GL1}, and \cite{San98} after \cite{MRV21}. We have seen only "
    r"the abstracts or the first pages of \cite{BBBO01,BOS04,CM95,CM96,Mir94,Mod85}.",
)]

OPTIONAL = [(
    r"For $N\ge3$ we do not know whether this is true.",
    r"For $N\ge3$ we do not know whether this is true for every $g$.",
)]

PLANNED = [(
    r"\textbf{[Sentences on the two audits of this paper: to be inserted.]}",
    r"The second version of this paper was read completely by two AI referees who were asked to find errors; one of "
    r"them had also read the first text. They found no error in the proofs. They corrected two statements in "
    r"Section~\ref{sec:remarks}, one of which was also in the introduction, and proposed changes of the wording and "
    r"of the credits. Lemma~\ref{lem:coreJ} for $N\ne3$ was proposed by one of them and checked by the other. Both "
    r"then compared the third version with the second one.",
)]


def apply(text, changes):
    for old, new in changes:
        assert text.count(old) == 1, (text.count(old), old[:60])
        text = text.replace(old, new)
    return text


def compile_tex(path):
    for _ in range(3):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", path.name], cwd=path.parent,
                           stdout=subprocess.DEVNULL)
        assert r.returncode == 0
    log = path.with_suffix(".log").read_text(errors="replace")
    info = subprocess.run(["pdfinfo", str(path.with_suffix(".pdf"))], capture_output=True, text=True).stdout
    pages = [line.split()[1] for line in info.splitlines() if line.startswith("Pages")][0]
    print(f"{path.name}: {pages} pages, overfull boxes {log.count('Overfull')}, undefined {log.count('undefined')}, "
          f"sha256 {hashlib.sha256(path.read_bytes()).hexdigest()}")


src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == SHA
v3 = raw.decode()
out.mkdir(parents=True, exist_ok=True)
one = apply(v3, REQUIRED)
two = apply(one, OPTIONAL + PLANNED)
(out / "v3-C.tex").write_text(one)
(out / "v3-C-all.tex").write_text(two)
diff = "".join(difflib.unified_diff(v3.splitlines(True), one.splitlines(True), "v3.tex", "v3.tex", n=1))
(pathlib.Path(__file__).parent / "v3-fixes-C.diff").write_text(diff)
compile_tex(out / "v3-C.tex")
compile_tex(out / "v3-C-all.tex")
