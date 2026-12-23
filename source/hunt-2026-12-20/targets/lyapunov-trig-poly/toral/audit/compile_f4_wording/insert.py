"""Auditor: puts the proposed wordings into a COPY of the 15:51 version, to see that they compile. The writer's file is not touched."""
s = open("../refs/combined_1551.tex", encoding="utf8").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60]); s = s.replace(old, new)
# F4, recommended
rep(r"with a lemma on functions that are analytic along the leaves of both foliations. ",
    r"with a lemma on functions that are analytic along the leaves of both foliations. If both foliations are analytic, as they are for a toral automorphism, such a lemma is already in the paper of de la Llave, Marco and Moriy\'on \cite{LMM86}, who also proved the smooth case; see \cite[Section~2]{Lla97}. ")
rep(r"(Of \cite{Lla97} we have seen only the abstract and the first pages. ",
    r"(Of \cite{Lla97} we have seen only the abstract and the first pages, and we know \cite{LMM86} only through \cite{Lla97}. ")
i = s.index(r"\bibitem[Lla97]{Lla97}"); j = s.index(r"\bibitem", i + 5)
s = s[:j] + r"""\bibitem[LMM86]{LMM86} R.~de la Llave, J.~M.~Marco and R.~Moriy\'on, \emph{Canonical perturbation theory of Anosov systems and regularity results for the Livsic cohomology equation}, Ann. of Math. (2) \textbf{123} (1986), no.~3, 537--611.

""" + s[j:]
# F4, optional
rep(r"which goes back to Liv\v{s}ic. ", r"which goes back to Liv\v{s}ic. If $g$ is smooth and preserves a volume, then a measurable solution $\Phi$ is equal a.e.\ to a continuous one \cite[Theorem~0.1]{Wil13}. ")
# F1, optional
rep(r"$b(\nu)$ is the only zero $w$ of the integral", r"$b(\nu)$ is the only zero $w$ with $|w|<1$ of the integral")
open("test.tex", "w", encoding="utf8").write(s)
