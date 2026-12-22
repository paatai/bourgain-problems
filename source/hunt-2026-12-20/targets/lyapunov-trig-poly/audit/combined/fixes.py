#!/usr/bin/env python3
"""P334, combined version: the wording changes proposed in AUDIT.md, "Combined version".

Checks that every old wording occurs exactly once in the audited copies and
writes changed copies to a temporary folder (default /tmp/p334fix), where they
can be compiled. The originals are not touched.

    python3 fixes.py [output folder] [classes, default required,recommended,optional]

The GATE mark in the Provenance is not touched.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = ("combined-0ca9d6c5.tex",
         "0ca9d6c50b7cce7f0d35890d5a6d5edd70ec21aaf31d8030ac9c9c486195a849")
SHEET = ("SHEET-TEXT-51043d5d.md",
         "51043d5de3d802041a4c56d3de6284fe178d3677d94d481d8ed1959e88c531ac")

# (label, class, list of (old, new))
PAPER_FIXES = [
    ("R1 Section 1.4, Herman's range", "required", [(
        r"By Herman's bound $L_\lambda(E)\ge\log|\lambda c_{k_u}|$ (Lemma~\ref{lem:herman}) these two values are the end of the range of Herman's method. So below that range positivity always holds. At the two exceptional couplings it can fail (Theorem~\ref{thm:toral}), and it can hold (Corollary~\ref{cor:cosine}).",
        r"Herman's method gives $L_\lambda(E)\ge\log|\lambda c_{k_u}|$ and $L_\lambda(E)\ge\log|\lambda c_{k_s}|$ (Lemma~\ref{lem:herman}), so it covers the couplings with $|\lambda|\max(|c_{k_u}|,|c_{k_s}|)>1$. Below this range positivity always holds. A zero is possible only if $|c_{k_u}|=|c_{k_s}|$, and then the two exceptional values are the end of the range. At these values positivity can fail (Theorem~\ref{thm:toral}), and it can hold (Corollary~\ref{cor:cosine}).",
    )]),
    ("R2 Section 1.7, Theorem 3, the equation", "required", [(
        r"then gives an equation of the form \eqref{eq:criterion} with a constant $c$ in place of $\eps$, and comparing the extreme frequencies on both sides one finds",
        r"then gives an equation $(E-\lambda f(x))\,U(x)=c^{-1}U(Ax)+c\,U(A^{-1}x)$ with a real constant $c\ne0$, which for $c=\eps$ is \eqref{eq:criterion}, and comparing the extreme frequencies on both sides one finds",
    )]),
    ("R3 Scope, first sentence", "required", [(
        r"All three theorems are about trigonometric polynomials $f$.",
        r"All three theorems are about non-constant real trigonometric polynomials $f$.",
    )]),
    ("R4 Abstract, credit", "required", [(
        r"The lower bounds for the exponent are uniform in the energy, but not explicit.",
        r"The lower bounds for the exponent are uniform in the energy, but not explicit. Avila, Damanik and Zhang (2023) had proved in both models, for all $\lambda\ne0$, that the exponent is positive outside a discrete set of energies.",
    )]),
    ("S1 Section 14.2, discriminant", "recommended", [
        (r"Let $\delta=\beta^2-4\alpha\gamma$. Since $\det S=1$, we have $\delta\circ A=h^2\delta$. If $\delta\ne0$, let",
         r"Let $\mathfrak d=\beta^2-4\alpha\gamma$. Since $\det S=1$, we have $\mathfrak d\circ A=h^2\mathfrak d$. If $\mathfrak d\ne0$, let"),
        (r"and $\delta=\delta_0\,e(k^*\cdot x)$ with $k^*\in\Z^2$. In all cases $\delta$ has a square root in $\cL$.",
         r"and $\mathfrak d=\mathfrak d_0\,e(k^*\cdot x)$ with $k^*\in\Z^2$. In all cases $\mathfrak d$ has a square root in $\cL$."),
        (r"R_\pm=\frac{-\beta\pm\sqrt\delta}{2\alpha}\in\cK",
         r"R_\pm=\frac{-\beta\pm\sqrt{\mathfrak d}}{2\alpha}\in\cK"),
    ]),
    ("S2 Section 6.2, a_n", "recommended", [(
        r"such that $L(a_n)\to0$ for $a_n=E_n-f_n$.",
        r"such that $L(a_n)\to0$ for the functions $a_n=E_n-f_n$ (from here on $a_n$ is not a Fourier coefficient).",
    )]),
    ("S3 Section 2.1, almost every", "recommended", [(
        r"refer to the measure of $X$, or to Lebesgue measure on $\R$, $\R^2$ or $\C$.",
        r"refer to the measure of $X$, to the measure $\beta$ on the space $\Omega$ defined below, or to Lebesgue measure on $\R$, $\R^2$ or $\C$.",
    )]),
    ("S4 Section 1.1, operators on Z", "recommended", [
        (r"be discrete Schr\"odinger operators on $\Z$.",
         r"be discrete Schr\"odinger operators."),
        (r"The matrix $A$ is hyperbolic if and only if $|\tr A|\ge3$.",
         r"The matrix $A$ is hyperbolic if and only if $|\tr A|\ge3$. In \eqref{eq:model1} the potential is defined for $j\ge0$, and $H_x$ is an operator on the half-line; in \eqref{eq:model2} it is an operator on $\Z$."),
    ]),
    ("S5 Section 1.7, Theorem 2, sign", "recommended", [(
        r"They come from trigonometric polynomials $U$ with $U(Ax)+U(A^{-1}x)=(E-\lambda f(x))\,U(x)$, such as $U=\cos\theta_0-\cos\theta_1$; see Remark~\ref{rem:noanalogue}.",
        r"They come from trigonometric polynomials $U$ that satisfy \eqref{eq:criterion}: then $Z(x)=\eps\,U(x)/U(A^{-1}x)$ is a solution. An example is $U=\cos\theta_0-\cos\theta_1$; see Remark~\ref{rem:noanalogue}.",
    )]),
    ("S6 Section 1.3, more general functions", "recommended", [(
        r"\item \emph{More general functions $f$.} See Remarks~\ref{rem:entire} and~\ref{rem:checks} for what the proofs give for entire functions.",
        r"\item \emph{More general functions $f$.} The theorems say nothing about functions that are not trigonometric polynomials. In both models there are entire functions $f$ with a zero of the exponent (Section~\ref{subsec:examples}), and we have no criterion. See Remarks~\ref{rem:entire} and~\ref{rem:checks} for what the proofs give for entire functions.",
    )]),
    ("S7 Section 1.5, what Bjerkloev states", "recommended", [(
        r"Bjerkl\"ov \cite[Section~1]{Bj20} observed the following. Let",
        r"Bjerkl\"ov \cite[Section~1]{Bj20} observed the following for the maps $x\mapsto Kx$. Let",
    )]),
    ("S8 Provenance, change of notation", "recommended", [(
        r"For the present paper the notation was changed, so that it fits both models; the proofs in Sections~\ref{sec:algebra}--\ref{sec:toral} are otherwise the same.",
        r"For the present paper the notation was changed, so that it fits both models, some standard facts were moved to Section~\ref{subsec:common}, and Remark~\ref{rem:border} was shortened; the proofs in Sections~\ref{sec:algebra}--\ref{sec:toral} are otherwise the same. The auditor compared the two texts token by token and confirms this.",
    )]),
    ("O1 Abstract, pair of sections", "optional", [(
        r"In the proofs, a zero of the exponent gives an invariant section of the projective cocycle.",
        r"In the proofs, a zero of the exponent gives an invariant section (or an invariant pair of sections) of the projective cocycle.",
    )]),
    ("O2 Scope and 1.5, dependence on the degree", "optional", [
        (r"The lower bounds are not explicit, and for $x\mapsto Kx$ they cannot be uniform in the degree of $f$.",
         r"The lower bounds are not explicit, and they cannot be uniform in the degree of $f$."),
        (r"so their exponents at the energy $E=0$ tend to $0$.",
         r"so their exponents at the energy $E=0$ tend to $0$. The same argument works in the model \eqref{eq:model2}, with $\vphi(x)=\cos2\pi x_1$."),
    ]),
    ("O3 Section 1.5, real-analytic functions", "optional", [(
        r"So for real-analytic functions $f$ the statement of Theorem~\ref{thm:main} is false.",
        r"So for general real-analytic functions $f$ the statement of Theorem~\ref{thm:main} is false.",
    )]),
    ("O4 Section 1.7, plan", "optional", [(
        r"These three parts can be read independently of each other.",
        r"These three parts can be read independently of each other; only Remarks~\ref{rem:noanalogue} and~\ref{rem:border} compare them.",
    )]),
]

SHEET_FIXES = [
    ("T1 sheet, Example of a zero, last sentence", "required", [(
        r"In general, the two exceptional couplings are the end of Herman's range: for \(|\lambda|>1/|c_{k_u}|\) positivity at every energy follows from Herman's method, and Theorem~3 adds the range \(0<|\lambda|<1/|c_{k_u}|\), where it was known only in the cases listed below.",
        r"In general, a zero is possible only at the end of Herman's range. Let \(k_s\) be defined like \(k_u\), with an eigenvector for the contracting eigenvalue. Herman's method gives positivity at every energy for \(|\lambda|>1/|c_{k_u}|\) and for \(|\lambda|>1/|c_{k_s}|\). Theorem~3 adds all \(\lambda\ne0\) below both numbers, where positivity was known only in the cases listed below.",
    )]),
    ("T2 README, status cell", "required", [(
        r"For real-analytic f positivity at every energy is false in both models (Bjerklov).",
        r"For general real-analytic f positivity at every energy is false in both models (Bjerklov).",
    )]),
    ("T3 sheet, What remains", "recommended", [(
        r"for the model \(x\mapsto Kx\) at every coupling, and for hyperbolic toral automorphisms at every coupling with the exception of at most two values.",
        r"for the model \(x\mapsto Kx\) at every coupling \(\lambda\ne0\), and for hyperbolic toral automorphisms at every coupling \(\lambda\ne0\) with the exception of at most two values.",
    )]),
    ("T4 README, title cell", "recommended", [(
        r"over x -> Kx (every coupling) and over hyperbolic toral automorphisms (every coupling with at most two exceptions, where a zero can occur; examples over every such map)",
        r"over x -> Kx (every nonzero coupling) and over hyperbolic toral automorphisms (every nonzero coupling with at most two exceptions, where a zero can occur; examples over every such map)",
    )]),
    ("T5 sheet, last paragraph, name of the paper", "recommended", [(
        r"The proofs are recorded in the project's files.",
        r"The proofs are written up in the paper ``The Lyapunov exponent for trigonometric polynomials over expanding circle maps and toral automorphisms'' (34 pages, 2026, \texttt{papers/}\allowbreak\texttt{p334-lyapunov-exponent-}\allowbreak\texttt{trigonometric-polynomials.pdf} in the repository).",
    )]),
    ("T6 sheet, first paragraph", "recommended", [(
        r"For trigonometric polynomials \(f\), the class of functions that the source names, the exponent is positive",
        r"For non-constant real trigonometric polynomials \(f\), the class of functions that the source names, the exponent is positive",
    )]),
    ("T7 sheet, dependence on the degree", "optional", [(
        r"The proofs use no computer and give no explicit constant; in the first model no lower bound can be uniform in the degree of \(f\).",
        r"The proofs use no computer and give no explicit constant; no lower bound can be uniform in the degree of \(f\).",
    )]),
]


def load(name, sha):
    data = open(os.path.join(HERE, name), "rb").read()
    assert hashlib.sha256(data).hexdigest() == sha, name + ": other version"
    return data.decode("utf-8")


def apply(text, fixes, classes):
    for label, cls, pairs in fixes:
        if cls not in classes:
            continue
        counts = [text.count(old) for old, _ in pairs]
        ok = all(c == 1 for c in counts)
        print(f"{cls:12s} {label:48s} occurrences {counts} {'OK' if ok else 'PROBLEM'}")
        assert ok
        for old, new in pairs:
            text = text.replace(old, new)
    return text


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/p334fix"
    classes = (sys.argv[2] if len(sys.argv) > 2 else "required,recommended,optional").split(",")
    os.makedirs(out, exist_ok=True)
    paper = load(*PAPER)
    print("GATE marks in the paper:", paper.count("[GATE"))
    paper = apply(paper, PAPER_FIXES, classes)
    print("sha256 of the changed paper:", hashlib.sha256(paper.encode("utf-8")).hexdigest())
    with open(os.path.join(out, "paper-with-fixes.tex"), "w", encoding="utf-8") as fh:
        fh.write(paper)
    sheet = load(*SHEET)
    sheet = apply(sheet, SHEET_FIXES, classes)
    print("sha256 of the changed SHEET-TEXT.md:", hashlib.sha256(sheet.encode("utf-8")).hexdigest())
    with open(os.path.join(out, "sheet-with-fixes.md"), "w", encoding="utf-8") as fh:
        fh.write(sheet)


if __name__ == "__main__":
    main()
