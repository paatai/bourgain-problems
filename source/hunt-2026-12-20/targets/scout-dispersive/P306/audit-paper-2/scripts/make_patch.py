"""Applies the proposed fixes F1-F5 (and O1, O2 with the argument 'opt') to a copy of the frozen file; every old text must occur exactly once."""
import sys
src=open('frozen-1/p306-random-wave-model-zonal-sums.tex').read()
F=[
('F1',r'''for domains in $\R^d$ and flat tori the lower bound is due to Ingremeau. Our examples''',
 r'''for domains in $\R^d$ and flat tori the lower bound is due to Ingremeau, who also proved the upper bound for $d=2$ under an assumption on the length of the nodal set. Our examples'''),
('F2a',r'''Han \cite[Theorem~1.1]{Ha26} obtained''',
 r'''Enciso, Peralta-Salas and Torres de Lizaur \cite[Proposition~5.1]{EPT21} construct spherical harmonics that are close to given solutions of the Helmholtz equation near finitely many given points, on the scale $1/l$; they use sums of zonal harmonics with poles at distances of order $1/l$ from these points. Han \cite[Theorem~1.1]{Ha26} obtained'''),
('F2b',r'''\bibitem[Ga23]{Ga23}''',
 r'''\bibitem[EPT21]{EPT21} A.~Enciso, D.~Peralta-Salas and F.~Torres~de~Lizaur, \emph{High-energy eigenfunctions of the Laplacian on the torus and the sphere with nodal sets of complicated topology}, Springer Proc. Math. Stat. \textbf{346} (2021), 245--261; arXiv:1810.09277.

\bibitem[Ga23]{Ga23}'''),
('F3a',r'''Let $u=|f|$ on $\Omega$ and $u=0$ on $M\setminus\Omega$. The function $u$ is continuous and satisfies''',
 r'''For $d\ge3$ a stronger statement is \cite[Theorem~1.6 and Remark~4.3]{GM18}. Here is a short proof of \eqref{eq:volume}. Let $u=|f|$ on $\Omega$ and $u=0$ on $M\setminus\Omega$. The function $u$ is Lipschitz continuous and satisfies'''),
('F3b',r'''\bibitem[GR26]{GR26}''',
 r'''\bibitem[GM18]{GM18} B.~Georgiev and M.~Mukherjee, \emph{Nodal geometry, heat diffusion and Brownian motion}, Anal. PDE \textbf{11} (2018), no.~1, 133--148; arXiv:1602.07110.

\bibitem[GR26]{GR26}'''),
('F5a',r'''A third AI agent, which saw only the statements, wrote''',
 r'''A third AI agent, which saw only the statements of that version, wrote'''),
('F5b',r'''For the new parts this audit is not independent.''',
 r'''For the new parts this audit is not independent. A fourth AI agent, which saw only the statements of the present version and was allowed to use the theorem of Nazarov and Sodin, wrote its own proofs of Theorems~\ref{thm:main} and~\ref{thm:nodal} and of Corollary~\ref{cor:explicit}, including the new parts. A fifth AI agent, which had no part in the earlier work, derived all steps of the present paper before it saw the other proofs and reports, and then audited the complete paper and the proofs of the fourth agent (result: valid; its small additions to the credits are included here).'''),
]
OPT=[
('O1',r"""become equidistributed. We also show""",r"""become equidistributed. It is also equivalent to the asymptotic normality of the value at a random point. We also show"""),
('O2a',r"""The second method also works for spherical harmonics, which are restrictions of polynomials.""",r"""The second method also works for spherical harmonics, which are restrictions of polynomials. On every closed manifold at most $C(r\lambda)^d+C\lambda^{d-1}$ nodal domains of an eigenfunction meet a given ball of radius $r$, by a theorem of Chanillo, Logunov, Malinnikova and Mangoubi \cite{CLMM24}; for $r=R/\lambda$ this is too weak here."""),
('O2b',r"""\bibitem[CMR18]{CMR18}""",r"""\bibitem[CLMM24]{CLMM24} S.~Chanillo, A.~Logunov, E.~Malinnikova and D.~Mangoubi, \emph{Local version of Courant's nodal domain theorem}, J. Differential Geom. \textbf{126} (2024), no.~1, 49--63; arXiv:2008.00677.

\bibitem[CMR18]{CMR18}"""),
('O3',r"""The third agent's proof of Theorem~\ref{thm:nodal}, which the second agent has read, takes another route; it is written for spheres, but it works on every closed manifold with \eqref{eq:volume} in place of its volume bound.""",r"""The proofs of Theorem~\ref{thm:nodal} by the third and by the fourth agent take another route: $\cN(f)$ is the integral over $x\in M$ of $1/|\Omega(x)|$, where $\Omega(x)$ is the nodal domain that contains $x$, and almost surely $F$ has no unbounded nodal domain of finite volume."""),
]
if len(sys.argv)>1: F+=OPT
for n,a,b in F:
    c=src.count(a); print(n,'occurrences of the old text:',c)
    assert c==1
    src=src.replace(a,b)
open('build/patch/patched.tex','w').write(src)
