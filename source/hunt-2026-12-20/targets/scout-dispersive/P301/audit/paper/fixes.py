# Exact old and new wording of the fixes proposed in AUDIT.md, Section 11.
# Tests them on a copy in the current directory. The paper itself is not changed.
import subprocess, hashlib, json, sys
src = "/agent/repos/bourgain-problems/papers/p301-schroedinger-observability-rough-potentials.tex"
F = []
def fix(name, old, new): F.append((name, old, new))

# ---------- required ----------
fix("1", r"New, as far as we know, is the way in which the smoothness of $V$ is used: we truncate $V$ at a small power of the frequency of the data. For this we need an induction hypothesis that is uniform also in the potential. (For $d=2$ compare \cite[Proposition~5.1]{BBZ13}.)",
 r"The way in which we use the smoothness of $V$ is close to the proof of \cite[Theorem~8.1]{BGSZ26}. There the frequencies of an eigenfunction lie on a sphere of radius $\rho$, and a density is truncated at a small power of $\rho$; the smooth part is treated by clusters and an induction on the dimension, and the rest by the decoupling theorem of \cite{BD15}, whose loss $\rho^\eps$ is compensated by the smoothness of the density. As far as we know, this argument has not been used before for a rough potential in an observability estimate. It needs an induction hypothesis that is uniform also in the potential. (For $d=2$ compare the remark on continuous potentials in the introduction of \cite{BZ12}, and \cite[Proposition~5.1]{BBZ13}.)")
fix("2", r"The class contains indicator functions of closed sets that belong neither to the class of potentials of Anantharaman and Maci\`a (2014) nor to the algebra of Burq and Zhu (2025).",
 r"For $d\ge3$ our class of potentials contains indicator functions of closed sets that belong neither to the class of Anantharaman and Maci\`a (2014) nor to the algebra of Burq and Zhu (2025).")
fix("3a", r"the proof of case~(ii) there was shortened later.",
 r"the proof of case~(ii) there was shortened later, and the second agent accepted the shorter proof too.")
fix("3b", r"Of this proof the second agent checked only Lemmas~\ref{lem:glue}, \ref{lem:ucp} and~\ref{lem:invisible}; it also confirmed the uniformity of the constant by a different compactness argument. The first agent read the whole proof and found no gap, and an AI agent checked every step again when this paper was written.",
 r"The first agent read the whole proof and found no gap, and an AI agent checked every step again when this paper was written. Then the second agent checked the first complete version of the paper line by line, including this proof. It found no error in the proofs and asked for corrections of wording and credit, which are made here. Earlier it had confirmed the uniformity of the constant by a different compactness argument.")
fix("4", r"let $\Om'\subset(-\pi,\pi)\times\T^d$ be measurable, $|\Om'|>0$.",
 r"let $\Om'\subset(-3,3)\times\T^d$ be measurable, $|\Om'|>0$.")
fix("5a", r"that contains all locally Riemann integrable functions of $(t,x)$ and all bounded measurable functions",
 r"that contains all bounded locally Riemann integrable functions of $(t,x)$ and all bounded measurable functions")
fix("5b", r"prove observability for real $V\in\cA$.",
 r"prove observability for all real potentials $V=V(x)$ that belong to $\cA$ as functions of $(t,x)$.")

# ---------- optional (6-8 credit, 9-12 clarity) ----------
fix("6", r"For $d\ge4$ it is new as far as we know, and the case of all bounded potentials stays open.",
 r"For $d\ge4$ it is new as far as we know, although it can also be deduced from a trace inequality of Burq, Germain, Sorella and Zhu (2026) and an unrefereed criterion of Burq and Zhu (2025). The case of all bounded potentials stays open.")
fix("7", "For $d\\ge4$ our set $E$ has finite perimeter.\n\\end{theorem}\n\nThe last theorem is conditional.",
 "For $d\\ge4$ our set $E$ has finite perimeter.\n\\end{theorem}\n\nFor $V=1_E$ itself the estimate \\eqref{eq:obs} also follows from the more general criterion \\cite[Theorem~1.8]{BZ25} alone, see the remark at the end of Section~\\ref{sec:example}.\n\nThe last theorem is conditional.")
fix("8", r"proved \eqref{eq:obs} for $d=2$ and $V\in C^\infty(\T^2)$ and conjectured it for bounded $V$.",
 r"proved \eqref{eq:obs} for $d=2$ and $V\in C^\infty(\T^2)$, remarked that the method extends to continuous $V$, and conjectured the estimate for bounded $V$.")
fix("9", r"In this section $\T^{1+d}=\T_t\times\T^d$ with $\T_t=\R/2\pi\Z$.",
 r"In this section $\T^{1+d}=\T_t\times\T^d$ with $\T_t=\R/2\pi\Z$. From here on $b$ is an exponent and $\theta,\theta_1,\theta_2$ are numbers in $[0,1]$; the functions $b$ and $\theta$ of Section~\ref{sec:prep} do not occur any more.")
fix("10", r"This proves \eqref{eq:nf2}.",
 r"This proves \eqref{eq:nf2} for these $f$, and by density for all $f$.")
fix("11", r"(By \eqref{eq:schur} the operator $(1+H_0)S(1+H_0)^{-1}$ is bounded, so $S$ preserves the domain of $H_0$.)",
 r"(Since $1+|P_\La n|^2\le2(1+|n-n'|^2)(1+|P_\La n'|^2)$, the operator $(1+H_0)S(1+H_0)^{-1}$ is bounded by \eqref{eq:schur}, and so $S$ preserves the domain of $H_0$.)")
fix("12", r"If $V$ is not bounded, then $-\Delta+V$ is defined as a form sum.",
 r"If $V$ is not bounded, then $-\Delta+V$ is defined as a form sum. (For $d\ge2$ or $r\ge2$ this is the closure of $-\Delta+V$ on $C^\infty(\T^d)$, the operator in \cite{BZ25}.)")

s = open(src).read()
print("sha256 of the paper:", hashlib.sha256(s.encode()).hexdigest())
def build(name, names):
    t = s
    for n, o, w in F:
        if n in names: t = t.replace(o, w)
    open(name + ".tex", "w").write(t)
    for i in range(3):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", name + ".tex"], stdout=subprocess.DEVNULL)
    log = open(name + ".log", errors="replace").read()
    bad = [l for l in log.splitlines() if "Warning" in l or "Overfull" in l or "Underfull" in l or "undefined" in l or l.startswith("!")]
    print(name, "messages:", bad, [l for l in log.splitlines() if "Output written" in l])
for n, o, w in F:
    c = s.count(o); print(f"fix {n}: the old text occurs {c} time(s)"); assert c == 1
req = {"1", "2", "3a", "3b", "4", "5a", "5b"}
build("required", req)
build("all", {n for n, _, _ in F})
json.dump(F, open("fixes.json", "w"), indent=1)
