#!/usr/bin/env python3
"""Fixes of the section "Final paper" of AUDIT.md (P128), as exact replacements.

Applies them to COPIES of the paper and of SHEET-TEXT.md in an output folder; the originals are only read.
Every old string must occur exactly once.

usage: final_paper_fixes.py OUTDIR [full|minimal]
  full     fix 1 with the converse in Theorem 4(a) (recommended)
  minimal  fix 1 only in the list "What stays open" and in the sentence after Theorem 4
"""
import difflib
import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TEX = HERE.parents[5] / "papers" / "p128-null-sets-uniqueness-harmonic-functions.tex"
SHEET = HERE.parent / "SHEET-TEXT.md"
SHA = {
    TEX: "6ff48ad1040cb5d47af0a7629bfa7a98c1cb065d9525ed42b88d79fa87c790e2",
    SHEET: "aadb9bbd78cd3fb60df9bbfb0be58f28ae3d36983485a49cbf8e60be73b6ccb4",
}

NEW_SUBSECTION = r"""\subsection{Proof of the second half of (a)}\label{ss:cantornotS}

Let $\sum_j\eps_j^2<\infty$. We show that $E\notin S_3$. As in the proof of (b), distances between points of the initial arc are measured along this arc, and $C$ denotes constants that depend only on $L_0$.

Suppose that $E\in S_3$. As in Section~\ref{ss:notS} there is $C_0$ such that every $f\in C(E)$ with $|f|\le1$ is $\Ree\Phi|_E$ for some $\Phi\in\J_E$ with $\|\Phi\|\le C_0$. Let $k$ be so large that $\eps_j\le1/8$ for $j>k$, let $n\ge1$, and let $I$ be an arc of generation $k$. For $x\in E\cap I$ and $j>k$ let the \emph{letter of $x$ in step $j$} be $\mathsf L$ or $\mathsf R$ if $I_j(x)$ is the left or the right one of the two arcs of generation $j$ in $I_{j-1}(x)$. Let $b\in E\cap I$ be the point with the letters $\mathsf{LRLR}\dots$, and let $b^*\in E\cap I$ be the point which has the same first $2n$ letters and then the letters $\mathsf{RLRL}\dots$. Then $0<|b-b^*|\le L_{k+2n}\le4^{-n}L_k$. We claim that for $x\in\{b,b^*\}$
\begin{equation}\label{eq:letters}
\dist(x,\ell_j(x))\ge\tfrac1{24}L_{j-1}\ \text{ for all }j>k\quad\text{and}\quad\dist(x,\partial I)\ge\tfrac1{24}L_k .
\end{equation}
No letter of $x$ occurs three times in a row. Let the letter of $x$ in step $j$ be $\mathsf L$; the other case is symmetric. Let $i\in\{1,2,3\}$ be the smallest number for which the letter in step $j+i$ is $\mathsf L$. Then the right end point of $I_{j+i-1}(x)$ is the left end point of $\ell_j(x)$, and $x$ is in the left one of the two arcs of generation $j+i$ in $I_{j+i-1}(x)$. So
\[
\dist(x,\ell_j(x))\ge L_{j+i-1}-L_{j+i}\ge\tfrac12L_{j+i-1}\ge\tfrac12\big(\tfrac7{16}\big)^3L_{j-1}\ge\tfrac1{24}L_{j-1}.
\]
The second estimate in \eqref{eq:letters} is proved in the same way.

As in Step~2 of the proof of (b), \eqref{eq:letters} implies $\int_{E_k}\dist(\theta,E)\sin^{-2}((x-\theta)/2)\,d\theta\le C\eta_k$ for $x\in\{b,b^*\}$. Let $\Phi\in\J_E$, $\|\Phi\|\le C_0$, $\Ree\Phi(b)=1$ and $\Ree\Phi(b^*)=0$. We apply Lemma~\ref{lem:balanced} to $b$ and to $b^*$, where $G_1$ is the union of the gaps in $E_k$, and get
\[
1=\Ree\Phi(b)-\Ree\Phi(b^*)\le\frac{C_0}{2\pi}\int_{\T\setminus E_k}|\kappa_b-\kappa_{b^*}|\,d\theta+CC_0\eta_k .
\]
By \eqref{eq:letters} the points between $b$ and $b^*$ have distance at least $L_k/24$ from $\T\setminus E_k$. So, as in Section~\ref{ss:notS}, the last integral is at most $24\pi^2|b-b^*|/L_k\le24\pi^2\,4^{-n}$. We let first $n\to\infty$ and then $k\to\infty$ and get a contradiction. Hence $E\notin S_3$. \qed

"""

BC_HEADING = r"\subsection{Beurling--Carleson sets and examples}\label{ss:BC}"

# (number of the fix, old, new)
TEX_FULL = [
    ("1a", r"(4)~For symmetric Cantor sets we give a condition that implies $E\in S_3$ and a condition that implies $E\in U$.",
     r"(4)~A symmetric Cantor set of length zero, for which step $j$ removes the middle parts of relative length $\eps_j$, is in $S_3$ if and only if $\sum_j\eps_j^2=\infty$; we also give a condition which implies that it is in $U$."),
    ("1b", r"\item[(a)] If $\sum_j\eps_j^2=\infty$, then $E\in S_3$.",
     r"\item[(a)] $E\in S_3$ if and only if $\sum_j\eps_j^2=\infty$."),
    ("1c", r"The remaining cases are not decided by Theorem~\ref{thm:cantor}. An example is $\eps_j=1/(j+1)$, where",
     r"If $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, then $E\notin S_3$, but Theorem~\ref{thm:cantor} does not decide whether $E\in U$. An example is $\eps_j=1/(j+1)$, where"),
    ("1d", r"In the opposite direction he gave a condition for $E\notin S_3$ \cite[Lemma~18, p.~119]{Vy95a}.",
     r"In the opposite direction he gave a condition for $E\notin S_3$ \cite[Lemma~18, p.~119]{Vy95a}; the sets of Theorem~\ref{thm:cantor} with $\sum_j\eps_j^2<\infty$ satisfy it."),
    ("1e", r"As far as we know, Theorems~\ref{thm:finite}--\ref{thm:cantor} are new.",
     r"As far as we know, Theorems~\ref{thm:finite}--\ref{thm:cantor} are new. (That $\sum_j\eps_j^2<\infty$ implies $E\notin S_3$ in Theorem~\ref{thm:cantor}(a) also follows from \cite[Lemma~18]{Vy95a}.)"),
    ("1f", r"\item symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$.",
     r"\item for symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, whether $E\in U$ (they are not in $S_3$ by Theorem~\ref{thm:cantor}(a))."),
    ("1g", r"\subsection{Notation and proof of (a)}",
     r"\subsection{Notation and proof of the first half of (a)}"),
    ("1h", r"So $E_*=\emptyset$, and $E\in S_3$ by Theorem~\ref{thm:finite}. This proves (a).",
     r"So $E_*=\emptyset$, and $E\in S_3$ by Theorem~\ref{thm:finite}. This is the first half of (a); the second half is proved in Section~\ref{ss:cantornotS}."),
    ("1i", BC_HEADING, NEW_SUBSECTION + BC_HEADING),
    ("5a", r"A third AI agent, which saw only the statements, proved",
     r"A third AI agent, which saw only the statements of the earlier version, proved"),
    ("5b", r"The line-by-line check does not cover these passages in their present form. In other places only signs, constants and the wording were changed.",
     r"In other places only signs, constants and the wording were changed. The second agent then read the complete new paper line by line and found no error in the proofs. The small changes that it asked for, mostly in Section~\ref{sec:corr}, are included here. It also added the second half of Theorem~\ref{thm:cantor}(a): the earlier versions contained only the implication from $\sum_j\eps_j^2=\infty$ to $E\in S_3$. The proof in Section~\ref{ss:cantornotS} was checked by the agent that wrote the paper, but not by the third agent."),
]

TEX_MINIMAL = [
    ("1c'", r"The remaining cases are not decided by Theorem~\ref{thm:cantor}. An example is $\eps_j=1/(j+1)$, where",
     r"If $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, then $E\notin S_3$ by \cite[Lemma~18, p.~119]{Vy95a} (applied to infinitely many points of $E$ that never lie three times in a row on the same side of the removed gaps), but Theorem~\ref{thm:cantor} does not decide whether $E\in U$. An example is $\eps_j=1/(j+1)$, where"),
    ("1f'", r"\item symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$.",
     r"\item for symmetric Cantor sets with $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$, whether $E\in U$ (if $\sum_j\eps_j^2<\infty$, then $E\notin S_3$ by \cite[Lemma~18, p.~119]{Vy95a})."),
    ("5b'", r"The line-by-line check does not cover these passages in their present form. In other places only signs, constants and the wording were changed.",
     r"In other places only signs, constants and the wording were changed. The second agent then read the complete new paper line by line and found no error in the proofs. The small changes that it asked for are included here."),
]

TEX_COMMON = [
    ("2a", r"We also correct a proposition and an example in the literature and say what remains true.",
     r"We also correct a proposition and two examples in the literature and say what remains true."),
    ("2b", r"a proposition and an example in \cite{Vy95a} are not correct as printed;",
     r"a proposition and two examples in \cite{Vy95a} are not correct as printed;"),
    ("3", r"These are the sets in \cite[(3.1)--(3.4), p.~101]{Vy95a}.",
     r"The sets in \cite[(3.1)--(3.4), p.~101]{Vy95a} are of this form; there the midpoint of $\beta_{n+1}$ and $\beta_n$ also belongs to the sequence."),
    ("4a", r"(the angular limit of the conjugate Poisson integral) has the constant value $\gamma$ on $E$.",
     r"(the angular limit of the conjugate Poisson integral) has the constant value $\gamma$ on $E$. We have to show that $\nu=0$. By \cite[Lemma~10, p.~104]{Vy95a} $\nu$ has no atoms on $E$, so $|\nu|(E)=0$."),
    ("4b", r"For (3) one then proceeds as in Remark~\ref{rem:twosided}.",
     r"For (3) one then proceeds as in Remark~\ref{rem:twosided}, but one approximates $P_\alpha$ uniformly on $[\delta,2\pi-\delta]$ and not only in $L^1$, by linear combinations of the functions $\kappa_{b_k}$ in which the sum of the coefficients is close to $0$ (because of the term $2\pi\gamma$). The same argument shows that this is possible."),
    ("6a", r"In particular we cannot decide",
     r"In particular we cannot decide in general"),
    ("6b", r"\item in general, sets for which $E''$ is infinite or contains bilateral limit points;",
     r"\item sets for which $E''$ is infinite or contains bilateral limit points;"),
]

SHEET_COMMON = [
    ("S1", r"the corollary on logarithmic potentials), which are deduced there from this Proposition, remain true, with points on both sides of the limit point.",
     r"the corollary on logarithmic potentials, which contains the statement quoted above), which are deduced there from this Proposition, remain true, with points on both sides of the limit point."),
    ("S2", r"is not affected. The Russian original was read, not the English translation.",
     r"is not affected. A proof that these sets are not in \(U\), and the ideas of the proofs of what remains true, are in Section~9 of the paper named under ``Our progress''. The Russian original was read, not the English translation."),
    ("S3", r"if \(b_k\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\)",
     r"if \(b_k\in(0,2\pi)\) decreases strictly to \(0\) and \(\sum_kb_k^{1/2}=\infty\)"),
]

SHEET_FIX1 = [
    ("S4", r"If \(\sum_j\varepsilon_j^2=\infty\), then \(E\in S_3\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). The remaining cases are not decided, except for Beurling--Carleson sets, which are not in \(U\).",
     r"Then \(E\in S_3\) if and only if \(\sum_j\varepsilon_j^2=\infty\). If \(\sum_j\varepsilon_j^2<\infty\) and \(\limsup_kP_k\log(1/\eta_k)=\infty\), then \(E\in U\). If \(\sum_j\varepsilon_j^2<\infty\) and this upper limit is finite, the theorem does not decide whether \(E\in U\); if \(\sum_kP_k<\infty\), then \(E\) is a Beurling--Carleson set and hence not in \(U\)."),
    ("S5", r"As far as we know, (1)--(4) are new.\par}",
     r"As far as we know, (1)--(4) are new. (In (4), that \(\sum_j\varepsilon_j^2<\infty\) implies \(E\notin S_3\) also follows from Lemma~18, p.~119, of Vymenets. This implication was added after the blind reconstruction.)\par}"),
    ("S6", r"symmetric Cantor sets between the two conditions of (4).\par}",
     r"whether a symmetric Cantor set of length zero is in \(U\) if \(\sum_j\varepsilon_j^2<\infty\), \(\sum_kP_k=\infty\) and \(\limsup_kP_k\log(1/\eta_k)<\infty\).\par}"),
    ("S7", r"one condition for S_3 and one for U for symmetric Cantor sets;",
     r"a symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite, and there is a condition for such a set to be in U;"),
    ("S8", r"(4) For symmetric Cantor sets of length zero there is one condition for S_3 and one for U, with a gap between them.",
     r"(4) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite (if the sum is finite, this also follows from a lemma of Vymenets); there is also a condition for such a set to be in U, but it does not decide all cases."),
    ("S9", r"(19 pages, 2026, \texttt{papers/",
     r"(20 pages, 2026, \texttt{papers/"),
]


def apply(path, fixes, out):
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == SHA[path], f"{path.name}: unexpected version {sha}"
    text = raw.decode("utf-8")
    for num, old, new in fixes:
        assert text.count(old) == 1, f"fix {num}: old string occurs {text.count(old)} times"
        text = text.replace(old, new)
    out.write_text(text, encoding="utf-8")
    diff = "".join(difflib.unified_diff(raw.decode("utf-8").splitlines(True), text.splitlines(True), path.name, path.name + " (fixed)", n=0))
    return diff


def main():
    outdir = pathlib.Path(sys.argv[1])
    mode = sys.argv[2] if len(sys.argv) > 2 else "full"
    outdir.mkdir(parents=True, exist_ok=True)
    tex_fixes = TEX_COMMON + (TEX_FULL if mode == "full" else TEX_MINIMAL)
    d1 = apply(TEX, tex_fixes, outdir / "paper.tex")
    d2 = apply(SHEET, SHEET_COMMON + SHEET_FIX1, outdir / "SHEET-TEXT.md")
    (outdir / "fixes.diff").write_text(d1 + d2, encoding="utf-8")
    print(mode, "ok:", len(tex_fixes), "replacements in the paper,", len(SHEET_COMMON + SHEET_FIX1), "in SHEET-TEXT.md")


if __name__ == "__main__":
    main()
