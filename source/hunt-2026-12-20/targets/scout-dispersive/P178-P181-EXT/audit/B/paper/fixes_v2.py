# Auditor B, paper 2, version 2 (sha256 6a34d45a...): exact old/new texts of the fixes W1-W8.
# Every old text must occur exactly once in the frozen file. Output: patched copy for a test build, and a diff.
import hashlib, difflib, sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, 'frozen-v2-6a34d45a.tex')
s = open(src, encoding='utf-8').read()
print('sha256', hashlib.sha256(s.encode()).hexdigest())
F = []
F.append(('W1a (end of Section 9.4)',
r"We do not know whether $\int_GV_\eps(u_\eps)$ itself converges.",
r"If $N=2$, then $\int_GV_\eps(u_\eps)$ itself converges to $\frac12\Lambda(g)$. Indeed, by \cite[Theorem~7.3(vi)]{MRV21} the difference $e_\eps(g)-\Lambda(g)\log(1/\eps)$ converges as $\eps\to0$. We use the first inequality of this section with $t=(1+h)s$ and with $t=(1-h)s$, and let first $s\to0$ and then $h\to0$. For $N\ge3$ we do not know whether $\int_GV_\eps(u_\eps)$ converges."))
F.append(('W1b (Section 9.6, question 1)',
r"\item Do the integrals $\int_GV_\eps(u_\eps)$, $\int_G|\nabla|u_\eps||^2$ and $\int_G|Ju_\eps|$ converge as $\eps\to0$ for fixed $g$? For the first one see \eqref{eq:LambdaV}.",
r"\item Let $N\ge3$. Do the integrals $\int_GV_\eps(u_\eps)$, $\int_G|\nabla|u_\eps||^2$ and $\int_G|Ju_\eps|$ converge as $\eps\to0$ for fixed $g$? For the first one see Section~\ref{subsec:mean}."))
F.append(('W2 (Section 1.1)',
r"The map $g$ may have singularities of codimension two in $\partial G$. Then $u_\eps$ has vortices,",
r"If $N\ge3$, the map $g$ may have singularities of codimension two in $\partial G$; if $N=2$, the degree of $g$ may be different from $0$. Then $u_\eps$ has vortices,"))
F.append(('W3 (after Theorem 2)',
r"holds for every single map $U$ with $|U|\le1$ and with the boundary values $g$ (Lemma~\ref{lem:lower})",
r"holds for every single map $U$ that is smooth in $G$, satisfies $|U|\le1$ and has the boundary values $g$ (Lemma~\ref{lem:lower})"))
F.append(('W4a (Section 1.2, last sentence)',
r"If $N=3$ and $\partial G$ is not simply connected, then $\Lambda(g)$ cannot be replaced by a multiple of $L_G(g)$;",
r"If $N=3$ and $\partial G$ is not simply connected, then in general $\Lambda(g)$ cannot be replaced by a multiple of $L_G(g)$;"))
F.append(('W4b (Section 9.3)',
r"If $\partial G\subset\R^3$ is not simply connected, then one cannot replace $\Lambda(g)$",
r"If $\partial G\subset\R^3$ is not simply connected, then in general one cannot replace $\Lambda(g)$"))
F.append(('W5 (Section 1.3, weight of BOS05, Cor. 1.4)',
r"with the additional weight $|1+\log d(x)|^{-1}$",
r"with the additional weight $(1+|\log d(x)|)^{-1}$"))
F.append(('W6 (Section 1.3, hypothesis of BBO01)',
r"For data that are smooth outside of a smooth $(N-3)$-dimensional subset of $\partial G$, Bethuel, Brezis and Orlandi",
r"For boundary data $g_\eps$ that are smooth approximations, at the scale $\eps$, of a map with a smooth $(N-3)$-dimensional singular set in $\partial G$, Bethuel, Brezis and Orlandi"))
F.append(('W7 (Section 1.3, example)',
r"is $g=\exp(2\pi ir^{-\alpha})$ near a point of $\partial G$ and $g=1$ elsewhere, where $r$ is the distance to the point, $\partial G$ is flat near the point and $\frac12\le\alpha<1$.",
r"is $g=\exp(2\pi ir^{-\alpha})$ for $r<1$ and $g=1$ elsewhere, where $r$ is the distance to a point of $\partial G$, $\partial G$ is flat for $r\le1$ and $\frac12\le\alpha<1$."))
F.append(('W8a (Section 1.3, The interior: Stern)',
r"(On the powers $p<4$ there is a conjecture in \cite{BOS05}; see Remark~\ref{rem:Lp}.)",
r"(On the powers $p<4$ there is a conjecture in \cite{BOS05}; see Remark~\ref{rem:Lp}.) On closed manifolds, where there is no boundary, Stern \cite[(A.14) and (A.15)]{Ste21} states the bounds of $V_\eps(u)$, $|\nabla|u||^2$ and $(1-|u|^2)|\nabla u|^2$ in $L^1$ explicitly, for all solutions with energy $O(\log(1/\eps))$."))
F.append(('W8b (bibliography)',
r"\bibitem[Str93]{Str93}",
r"""\bibitem[Ste21]{Ste21} D.~Stern, \emph{Existence and limiting behavior of min-max solutions of the Ginzburg--Landau equations on compact manifolds}, J. Differential Geom. \textbf{118} (2021), no.~2, 335--371.

\bibitem[Str93]{Str93}"""))
F.append(('W10 (Section 1.2, optional)',
r"For all $N\ge3$ the limit exists, and it is $\pi$ times the smallest mass of certain $(N-2)$-dimensional currents that are determined by $g$ \cite[Corollary~5.6]{ABO05}.",
r"For all $N\ge3$ the limit exists, and it is $\pi$ times the smallest mass of certain $(N-2)$-dimensional currents that are determined by $g$ \cite[Corollary~5.6]{ABO05}. For $N=2$ the limit exists, too; see Proposition~\ref{prop:ABO}."))
t = s; ok = True
for name, old, new in F:
    n = s.count(old)
    print(n, name)
    if n != 1: ok = False
    t = t.replace(old, new)
print('all old texts found exactly once:', ok)
out = sys.argv[1] if len(sys.argv) > 1 else '/home/ubuntu/work/auditB/tex2/gl2v2fix.tex'
open(out, 'w', encoding='utf-8').write(t)
d = difflib.unified_diff(s.splitlines(True), t.splitlines(True), 'v2.tex', 'v2-with-W1-W8-W10.tex', n=0)
open(os.path.join(here, 'v2-fixes-B.diff'), 'w', encoding='utf-8').write(''.join(d))
