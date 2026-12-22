"""Second audit of P141: apply fix F1 and the optional suggestions O1, O2, O3 to a COPY of the paper.

usage: python3 fixes_on_copy.py IN.tex OUT.tex F1 F1b | F1 O3 | F1 O2 O3 | F1 O1 O2 O3 O3b     (IN is only read)
F1b: sentence for the Provenance if F1 is applied without O3.  O3b: additional sentence in O3 if O1 is applied too.
Every old text must occur exactly once.
"""
import sys

FIX = {}

FIX["F1"] = [(
    r"We could not find a copy and cite it from \cite{VB85}.",
    r"We could not find a copy. The title is taken from the references of \cite{Po90}; "
    r"\cite{VB85} cites the thesis without a title, as preprint CPT-85/P.1775, in preparation.",
)]

FIX["F1b"] = [(
    r"in the abstract, in Theorem~\ref{thm:levels} and in this section.",
    r"in the abstract, in Theorem~\ref{thm:levels} and in this section. The entry \cite{Vi85} was corrected later.",
)]

FIX["O1"] = [
    (
        r"are those of \cite{Po90}. Specific to the present problem are",
        r"are those of \cite{Po90}. Part (a) of Theorem~\ref{thm:main} is routine, since $V*u$ is smooth; "
        r"for the local equation on $\T$ the Gibbs measure was constructed in \cite{LRS88}, and its invariance "
        r"was proved in \cite{Bo94}. Specific to the present problem are",
    ),
    (
        r"\bibitem[Bo96]{Bo96}",
        r"\bibitem[Bo94]{Bo94} J.~Bourgain, \emph{Periodic nonlinear Schr\"odinger equation and invariant measures}, "
        r"Comm. Math. Phys. \textbf{166} (1994), no.~1, 1--26." "\n\n"
        r"\bibitem[Bo96]{Bo96}",
    ),
    (
        r"\bibitem[MV97]{MV97}",
        r"\bibitem[LRS88]{LRS88} J.~L.~Lebowitz, H.~A.~Rose and E.~R.~Speer, \emph{Statistical mechanics of the "
        r"nonlinear Schr\"odinger equation}, J. Stat. Phys. \textbf{50} (1988), no.~3--4, 657--687." "\n\n"
        r"\bibitem[MV97]{MV97}",
    ),
]

FIX["O2"] = [(
    r"for five choices of $(d,\gamma,c_V,\eta,m)$",
    r"for the five choices $(1,3,1,\frac1{10},0)$, $(1,4,1,\frac1{10},100)$, $(2,4,1,\frac1{100},2)$, "
    r"$(3,6,\frac12,\frac1{10},0)$, $(1,\frac52,1,\frac1{10},1)$ of $(d,\gamma,c_V,\eta,m)$",
)]

FIX["O3"] = [(
    r"\emph{Changes after the audit.}",
    r"\emph{Second audit.} A fourth AI agent, which had no part in the earlier work on this problem, checked this "
    r"paper line by line before it had read the notes or the first audit, and found no error in the mathematics. It also read the blind "
    r"reconstruction and found no error in it. Its only correction concerns the entry \cite{Vi85} of the "
    r"bibliography." "\n\n"
    r"\emph{Changes after the first audit.}",
)]

FIX["O3b"] = [(
    r"\cite{Vi85} of the bibliography." "\n\n" r"\emph{Changes",
    r"\cite{Vi85} of the bibliography. The credit for part (a) of Theorem~\ref{thm:main} was added on its suggestion." "\n\n"
    r"\emph{Changes",
)]


def main():
    src, dst = sys.argv[1], sys.argv[2]
    which = sys.argv[3:]
    assert src != dst
    text = open(src, encoding="utf-8").read()
    for name in which:
        for old, new in FIX[name]:
            assert text.count(old) == 1, (name, text.count(old), old)
            text = text.replace(old, new)
    open(dst, "w", encoding="utf-8").write(text)
    print("applied", " ".join(which))


main()
