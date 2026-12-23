#!/usr/bin/env python3
"""Builds one patch for version 2 of paper 2: the fixes of auditor B (v2-fixes-B.diff) and those of auditor C.
Every old text must occur exactly once. The author's files are only read. Output: v2-with-B-and-C.tex, v2-fixes-BC.diff.
Usage: python3 p2c_fixes_v2.py [folder for the patched .tex file; default /tmp/p178c/fix]"""
import difflib, hashlib, os, shutil, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "paper2-v2-frozen-6a34d45a.tex")
diffB = os.path.join(here, "..", "B", "paper", "v2-fixes-B.diff")
out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/p178c/fix"
os.makedirs(out, exist_ok=True)
raw = open(src, "rb").read()
assert hashlib.sha256(raw).hexdigest().startswith("6a34d45abceb8813")

work = os.path.join(out, "v2.tex")
if os.path.exists(work):
    os.remove(work)
shutil.copyfile(src, work)  # without the read-only mode of the frozen file
print("v2-fixes-B.diff used here: sha256", hashlib.sha256(open(diffB, "rb").read()).hexdigest())
subprocess.run(["patch", "-s", work, diffB], check=True)
t = open(work, encoding="utf-8").read()

R = r"""
@@W1 (8.3) needs |u|=1 on the boundary
Lemma~\ref{lem:decay}, the inequalities \eqref{eq:modjac} and the results in Section~\ref{subsec:monotone} hold for all solutions with $|u|\le1$.
--
Lemma~\ref{lem:decay} and the results in Section~\ref{subsec:monotone} hold for all solutions with $|u|\le1$. The inequalities \eqref{eq:modjac} hold for all solutions $u\in H^1(G;\R^2)$ with $|u|\le1$ in $G$ and $|u|=1$ on $\partial G$.
@@W4 such g exist
This is false if $\Lambda(g)>0$.
--
This is false if $\Lambda(g)>0$, and for every $G$ there are such $g$. (For $N=2$ take a map whose degrees have a nonzero sum. For $N\ge3$ take a map that has degree one on small circles around a small $(N-3)$-dimensional sphere in $\partial G$.)
@@W5 claims without proof
 One can also prove the estimate of weak type directly, without the maximal function. Then one uses \eqref{eq:reverse} to show that, for most of the scales $r$ between $\rho_b$ and $1$, the points of high density force a certain amount of energy at distances of order $r$ from them, and one adds these amounts.
--

@@W6 the only possible limit
So $\frac12\Lambda(g)$ is the only possible limit of the potential energy.
--
So if $\int_GV_\eps(u_\eps)$ converges as $\eps\to0$, then the limit is $\frac12\Lambda(g)$.
@@W8 the integral of the Jacobian for N=2
Then $\int_GU_{x_1}\wedge U_{x_2}\,dx=\pi D$ for all $U\in H^1_g(G;\R^2)$, and so
--
Then $\int_GU_{x_1}\wedge U_{x_2}\,dx=\pi D$ for all $U\in H^1_g(G;\R^2)$; for smooth maps this is Stokes' theorem, and the general case follows by approximation, because $C^\infty(\partial G;S^1)$ is dense in $H^{1/2}(\partial G;S^1)$ for $N=2$. So
@@after the sentence on Stern (fix W8 of B) the word "they" would mean the wrong author
Up to the boundary they obtained a bound of
--
Up to the boundary Bethuel, Orlandi and Smets obtained a bound of
@@fix W8 of B: (A.15) of Stern bounds the gradient of |u|^2, compared with the text of the article
states the bounds of $V_\eps(u)$, $|\nabla|u||^2$ and $(1-|u|^2)|\nabla u|^2$ in $L^1$ explicitly
--
states the bounds of $V_\eps(u)$, $|\nabla|u|^2|^2$ and $(1-|u|^2)|\nabla u|^2$ in $L^1$ explicitly
@@W9 credit: the interior version of Theorem 2 (a) for the potential
If $e_\eps(g)$ stays bounded as $\eps\to0$, then the strong convergence in Theorem~\ref{thm:2}(d) is classical and easy
--
In the interior, for $N\ge3$ and for all solutions with energy $O(\log(1/\eps))$, Pigati and Stern proved that, for a subsequence, the limit of the measures $V_\eps(u_\eps)\,dx$ is bounded by a constant times the concentrated part of the limit of the measures $e_\eps(u_\eps)\,dx/\log(1/\eps)$ \cite[Theorem~1.1]{PS23}. For the potential this is an interior version of Theorem~\ref{thm:2}(a); the constant there may depend on the sequence. If $e_\eps(g)$ stays bounded as $\eps\to0$, then the strong convergence in Theorem~\ref{thm:2}(d) is classical and easy
@@Modica: gradient bound, not growth
By a theorem of Modica \cite{Mod85} the energy of such a solution in $B_R$ is at least $cR^{N-1}$.
--
By a gradient bound of Modica \cite{Mod85} and Pohozaev's identity the energy of such a solution in $B_R$ is at least $cR^{N-1}$.
"""
for block in R.split("\n@@")[1:]:
    name, body = block.split("\n", 1)
    old, new = body.split("\n--\n")
    new = new.rstrip("\n")
    n = t.count(old)
    print(f"{n}  {name}")
    assert n == 1
    t = t.replace(old, new)

final = os.path.join(out, "v2-with-B-and-C.tex")
open(final, "w", encoding="utf-8").write(t)
a = raw.decode("utf-8").splitlines(keepends=True)
b = t.splitlines(keepends=True)
d = list(difflib.unified_diff(a, b, "v2.tex", "v2-with-B-and-C.tex", n=0))
open(os.path.join(here, "v2-fixes-BC.diff"), "w", encoding="utf-8").writelines(d)
print("changed hunks:", sum(x.startswith("@@") for x in d), " sha256 of the patched file:", hashlib.sha256(t.encode()).hexdigest())
