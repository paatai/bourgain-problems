# Texts N1 to N3 for the final version 11d84809...: every OLD text must occur exactly once. Writes final-with-N1-N3.tex for a test build.
s = open("working-copy-2121.tex").read()
F = [
(r"""It is expected that $L(E)>0$ for all $\lambda>0$, all irrational $\alpha$ and all $E$; see \cite[p.~80]{Bo04}, \cite[p.~114]{Bo05} and \cite[Conjecture~1.1]{HLS}.""",
 r"""It is expected that $L(E)>0$ for all $\lambda>0$, all irrational $\alpha$ and all $E$ \cite[Conjecture~1.1]{HLS}; see also \cite[p.~114]{Bo05}, for Diophantine $\alpha$, and \cite[p.~80]{Bo04}, on localization for typical $\alpha$."""),
(r"""These papers contain no theorem.""", r"""As far as we have seen, these papers contain no rigorous proof."""),
(r"""Kr\"uger has a quantitative version \cite{Kr10}. In \cite{Kr11} he treats""",
 r"""Kr\"uger has a quantitative version \cite{Kr10}. If $\alpha$ is also Diophantine, then his exceptional set can be chosen as a finite union of intervals, which are not explicit \cite[Theorem~1.2]{Kr10}. In \cite{Kr11} he treats"""),
(r"""This is the closest relative of \cite[Theorem~1]{LB} and of Theorem~\ref{thm:main} that we know.""",
 r"""For frequencies near fractions $\frac pq\ne0$ this is the closest relative of \cite[Theorem~1]{LB} and of Theorem~\ref{thm:main} that we know."""),
]
for o, n in F:
    assert s.count(o) == 1, o
    s = s.replace(o, n)
open("final-with-N1-N3.tex", "w").write(s); print("4 texts, each OLD occurs once")
