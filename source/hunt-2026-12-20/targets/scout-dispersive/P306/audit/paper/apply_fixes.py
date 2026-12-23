# AI-generated helper for AUDIT-PAPER.md (P306).
# Applies the required fixes F1 to F8 (and with --optional also O1 to O11) of the report to a COPY of the paper.
# It stops if an old text does not occur exactly once.
# usage: python3 -B apply_fixes.py <input.tex> <output.tex> [--optional]
import re
import sys

REQUIRED = [
    ("F1",
     r"and the poles are not too close to each other.",
     r"and no pole is too close to another pole or to the antipode of another pole."),
    ("F2a",
     r"; the lower bound is due to Ingremeau. Our examples",
     r"; for domains in $\R^d$ and flat tori the lower bound is due to Ingremeau. Our examples"),
    ("F2b",
     r"The lower bound is due to Ingremeau, who also has",
     r"For domains in $\R^d$ and flat tori the lower bound is due to Ingremeau, who also has"),
    ("F2c",
     r"for domains in $\R^d$ \cite[Corollary~6]{In21}.",
     r"for domains in $\R^d$ and flat tori \cite[Corollary~6]{In21}."),
    ("F2d",
     r"domain in $\R^d$, RWM assumed &",
     r"domain or $\T^d$, RWM assumed &"),
    ("F3",
     r"If $N(l)\to\infty$ slowly enough, then (S1), (S2) and (E) hold for the first $N(l)$ points and equal weights.",
     r"If $N(l)\to\infty$ slowly enough, then (S1), (S2) and (E) hold for the first $N(l)$ points and equal weights. "
     r"For example, let $\alpha_i$ be the square root of the $i$-th prime number, and let the first coordinate $u_1(x)$ be the measure of the ball around the north pole that has $x$ on its boundary. "
     r"This is a Lipschitz function on $S^d$ with $u_1(-x)=1-u_1(x)$, and the distance from $m\sqrt2$ to the nearest integer is at least $c/m$ for all $m\ge1$. "
     r"So $\rho_l\ge c/N(l)$ as in the proof of Corollary~\ref{cor:explicit}, and every sequence $N(l)\to\infty$ with $\log N(l)=o(\log l)$ is allowed."),
    ("F4",
     r"and the upper bound in Theorem~\ref{thm:nodal}, except in the case mentioned above.",
     r"and the upper bound in Theorem~\ref{thm:nodal}, except for $d=2$ under the assumption on the length of the nodal set and for the special functions mentioned above."),
    ("F5",
     r"For spherical harmonics of odd degree the last equation holds by symmetry.",
     r"For a spherical harmonic $H$ of odd degree we have $\int H\,d\mu^s=0$ by symmetry."),
    ("F6",
     r"arXiv:1810.05601v2, 2022. Preprint, not refereed.",
     r"J. Topol. Anal., to appear; arXiv:1810.05601v2, 2022."),
    ("F7",
     r"arXiv:2305.14906v2, 18 October 2026. Preprint, not refereed.",
     r"arXiv:2305.14906v2, 18 October 2026. Preprint."),
]

F8 = (r"An earlier version, in which Theorem~\ref{thm:main} had the additional assumption $\max_jc_j^2\to0$ and Theorem~\ref{thm:nodal} was proved for round spheres only, "
      r"was audited by a second AI agent. A third AI agent, which saw only the statements, wrote its own proofs of the two theorems and of Corollary~\ref{cor:explicit} (December 2026). "
      r"The stronger statements of the present paper go back to remarks of the second agent, and Section~\ref{sec:nodal} follows its sketch. "
      r"The same agent also audited the present paper (result: valid with minor fixes, which are included here). For the new parts this audit is not independent.")

OPTIONAL = [
    ("O1", r"$\T^2$, explicit & RWM &", r"$\T^2$, deterministic & RWM &"),
    ("O2", r"$S^{n-1}$, zonal sums, $n\to\infty$, $l$ fixed &",
     r"$S^{n-1}$, zonal sums, odd $l$, $n\to\infty$ &"),
    ("O3", r"under an additional assumption (Section~\ref{subsec:known}).",
     r"under an additional assumption (Section~\ref{subsec:known}). On $S^2$ this assumption holds, because $S^2$ is real analytic."),
    ("O4a", r"which goes back to Berry,", r"which goes back to Berry \cite{Be77},"),
    ("O4b", r"\bibitem[BK17]{BK17}",
     "\\bibitem[Be77]{Be77} M.~V.~Berry, \\emph{Regular and irregular semiclassical wavefunctions}, J. Phys. A \\textbf{10} (1977), no.~12, 2083--2091.\n\n"
     r"\bibitem[BK17]{BK17}"),
    ("O5a", r"which is known on real analytic surfaces.", r"which is known on real analytic surfaces \cite{DF88}."),
    ("O5b", r"\bibitem[EGP25]{EGP25}",
     "\\bibitem[DF88]{DF88} H.~Donnelly and C.~Fefferman, \\emph{Nodal sets of eigenfunctions on Riemannian manifolds}, Invent. Math. \\textbf{93} (1988), no.~1, 161--183.\n\n"
     r"\bibitem[EGP25]{EGP25}"),
    ("O6a", r"For most $f\in\cH_l$ on $S^d$ the values are",
     r"Sartori \cite{Sa24} proved that the mean of $\cN(f)/l^2$ tends to the same constant if the coefficients of $f$ in an orthonormal basis of $\cH_l$ are independent with a common law of mean $0$ and finite variance. "
     r"For most $f\in\cH_l$ on $S^d$ the values are"),
    ("O6b", r"\bibitem[Sz75]{Sz}",
     "\\bibitem[Sa24]{Sa24} A.~Sartori, \\emph{On the universality of the Nazarov--Sodin constant}, Electron. J. Probab. \\textbf{29} (2024), 1--21; arXiv:2208.04208.\n\n"
     r"\bibitem[Sz75]{Sz}"),
    ("O7", r"satisfies $\Delta u+\lambda^2u\ge0$ in the weak sense.",
     r"satisfies $\Delta u+\lambda^2u\ge0$ in the weak sense, by Green's formula on $\{x\in\Omega:|f(x)|>\eps\}$ for regular values $\eps\to0$ of $|f|$."),
    ("O8", r"This proves Theorem~\ref{thm:nodal}.\qed",
     r"This proves Theorem~\ref{thm:nodal}. The proof uses \eqref{eq:RWM} only for $k=2$ and $w=1$.\qed"),
    ("O9", r"with an absolute constant $C_0$ for every trigonometric polynomial",
     r"with an absolute constant $C_0$ (for example $4\pi$) for every trigonometric polynomial"),
    ("O10", r"and this does not change the notion of the RWM.",
     r"and this does not change the notion of the RWM (argue as in the proof of Lemma~\ref{lem:tight}(iii))."),
    ("O11", r"``do not expect a straight continuity result'' for nodal domains. Ingremeau proved",
     r"``do not expect a straight continuity result'' for nodal domains, but they note, with reference to the first version of \cite{In21}, that such convergence gives lower bounds for their number. Ingremeau proved"),
]

src, dst = sys.argv[1:3]
tex = open(src, encoding="utf-8").read()
for name, old, new in REQUIRED + (OPTIONAL if "--optional" in sys.argv else []):
    n = tex.count(old)
    if n != 1:
        sys.exit("%s: old text occurs %d times" % (name, n))
    tex = tex.replace(old, new)
    print(name, "ok")
block = re.compile(r"(?m)^% TODO \(waiting for the coordinator\).*\n(?:^%.*\n)*")
if len(block.findall(tex)) != 1:
    sys.exit("F8: comment block not found exactly once")
tex = block.sub(lambda m: F8 + "\n", tex)
print("F8 ok")
open(dst, "w", encoding="utf-8").write(tex)
