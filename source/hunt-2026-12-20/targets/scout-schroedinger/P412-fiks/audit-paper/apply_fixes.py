"""Applies the required fixes F1-F9 of AUDIT-PAPER.md to a COPY of the paper and stops if an old text does not occur exactly once.

    python3 apply_fixes.py ../../../../../../papers/p412-two-interacting-quasiperiodic-particles.tex paper-with-fixes.tex
"""
import hashlib
import sys

READ = "fd8037fddff8a159b397fb374a4f3ac02867e61a94ae48b4dcd9b2f59d0fd7f0"

FIXES = [
# F1: credit for the argument of Theorem 2(b), Section 1.4
("F1", r"We found no earlier proof of delocalization for two quasi-periodic particles with a real interaction.",
r"An argument of the same kind for two particles with a real interaction is in a recent preprint of De Roeck, Hannani, Lerose and Vandenbosch \cite[Theorem~2.3 and Lemma~8.1]{DHLV26}. Their particles are in a linear potential and start at the same site. The moments of order $p>1$ are unbounded in time, although the spectrum is pure point. The proof uses a bounded solution on a line, the conservation of the pairing with it, the decay of the time averages and the Cauchy--Schwarz inequality, as in Section~\ref{subsec:growth} below. After the reflection $x_2\mapsto-x_2$ the two particles are in opposite potentials. That the energy of the bounded solution is not an eigenvalue is checked there directly, for an interaction that is weak compared with the slope of the potential. The general Lemma~7.1 of \cite{DHLV26}, which is used there for another purpose, also shows for fixed $\theta_1$ that $u$ is an eigenvalue of $H$ for at most countably many $u$. A rate as in (c) does not appear there. We found no earlier proof of delocalization for two quasi-periodic particles with a real interaction."),
("F1", r"\bibitem[DO12]{DO12}",
r"""\bibitem[DHLV26]{DHLV26} W.~De Roeck, A.~Hannani, A.~Lerose and N.~Vandenbosch, \emph{Stark localization of interacting particles}, arXiv:2602.23352v2, 15 December 2026. Theorem~2.3 is not in the first version of 26 February 2026.

\bibitem[DO12]{DO12}"""),
# F2: sources of Eliasson's theorem for cocycles, Section 3.4
("F2", r"Eliasson proved this theorem for differential equations \cite[Theorem~A]{Eli92}. We use the version for cocycles that is stated in \cite[Theorem~2.7]{AK06} and in \cite[Theorem~11]{Pui06}, where $A$ can be close to an arbitrary constant matrix. Both papers say that Eliasson's proof carries over to cocycles; a different route that does not rely on this is described in Remark~\ref{rem:routes}.",
r"Eliasson proved a theorem of this kind for the Schr\"odinger equation in continuous time \cite[Theorem~A]{Eli92}. The version for cocycles is stated in \cite[Theorem~2.7]{AK06}, \cite[Theorem~11]{Pui06} and \cite[Theorem~A.1]{AJ10}, where $A$ can be close to an arbitrary constant matrix. These papers do not write out the proof for cocycles; according to \cite[Appendix~A]{AJ10} this was done in the thesis of S.~Hadj Amor. A published proof for cocycles, by embedding them into linear differential equations, is \cite[Theorem~1.4]{YZ13}. It contains Theorem~\ref{thm:eliasson}, because the number $\limsup_nq_n^{-1}\log q_{n+1}$ in part~(2) there, with the denominators $q_n$ of the convergents of $\omega$, is zero if $\omega$ is Diophantine. A different route is described in Remark~\ref{rem:routes}."),
("F2", r"\bibitem[AK06]{AK06}",
r"""\bibitem[AJ10]{AJ10} A.~Avila and S.~Jitomirskaya, \emph{Almost localization and almost reducibility}, J. Eur. Math. Soc. \textbf{12} (2010), no.~1, 93--131; arXiv:0805.1761.

\bibitem[AK06]{AK06}"""),
("F2", r"\end{thebibliography}",
r"""\bibitem[YZ13]{YZ13} J.~You and Q.~Zhou, \emph{Embedding of analytic quasi-periodic cocycles into analytic quasi-periodic linear systems and its applications}, Comm. Math. Phys. \textbf{323} (2013), no.~3, 975--1005; arXiv:1202.2911.

\end{thebibliography}"""),
# F3: the constants depend on L(a)
("F3", r"It does not depend on $\theta$, because $\omega$ is irrational. Clearly",
r"It depends on $\omega$, but not on $\theta$, because $\omega$ is irrational. Clearly"),
("F3", r"There is a constant $c>0$, which depends only on $a$, $r_0$, $u$, $\gamma$ and $\tau$, with",
r"There is a constant $c>0$, which depends only on $a$, $r_0$, $u$, $L(a)$, $\gamma$ and $\tau$, with"),
("F3", r"denote positive constants that depend only on $a$, $r_0$, $u$, $\gamma$ and $\tau$, and",
r"denote positive constants that depend only on $a$, $r_0$, $u$, $L(a)$, $\gamma$ and $\tau$, and"),
("F3", r"We fix $c_2$ and $c_3$, depending only on $a$, $r_0$, $u$, $\gamma$ and $\tau$, so small",
r"We fix $c_2$ and $c_3$, depending only on $a$, $r_0$, $u$, $L(a)$, $\gamma$ and $\tau$, so small"),
# F4: the manuscript of Bourgain, Jitomirskaya and Kachkovskiy
("F4", r"We know of no published proof, and we have not seen the manuscript.",
r"We know of no published proof, and we have not seen the manuscript. A curriculum vitae of Jitomirskaya\footnote{\url{https://www.math.uci.edu/~szhitomi/wvita.pdf}, file of September 2022, item~106; seen on 22 December 2026.} lists a manuscript of the three authors with the title \emph{Localization and delocalization for interacting quasiperiodic particles at large energies} under ``Preprints in the final stages of preparation. Available upon request''."),
# F5: zeta_1 <= nu_0/4 has to be kept
("F5", r"with small constants $c_2,c_3\in(0,1)$.",
r"with small constants $c_2\in(0,\nu_0/4]$ and $c_3\in(0,1)$."),
# F6: (R1) needs eta <= 1/2
("F6", r"By (R1), and because $\vphi$ and $\vphi'$ are in $(0,\frac14)$,",
r"If the last bound is at most $\frac12$, then (R1) applies, and because $\vphi$ and $\vphi'$ are in $(0,\frac14)$ we obtain the next estimate. Otherwise it is trivial, because $|\vphi-\vphi'|<\frac14$."),
# F7: wrong arXiv number
("F7", r"arXiv:math-ph/0204005", r"arXiv:math-ph/0405024"),
# F8: provenance
("F8", r"All these changes were checked again during the writing, but they were not audited separately.",
r"All these changes were checked again during the writing. After that another AI worker audited the whole note, first of all these changes. It found the proofs correct up to minor points, which have been repaired (22 December 2026)."),
# F9: the AMS abstract is accessible
("F9", r"\url{https://www.ams.org/amsmtgs/2248_abstracts/1137-47-103.pdf}. The file was not accessible to us; we read its text in a search result.",
r"\url{https://www.ams.org/amsmtgs/2248_abstracts/1137-47-103.pdf}. Printed in Abstracts of Papers Presented to the American Mathematical Society \textbf{39} (2018), no.~2, p.~735. We read an archived copy of the file."),
]

if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    raw = open(src, "rb").read()
    print("sha256 of the source is", "the one that was audited" if hashlib.sha256(raw).hexdigest() == READ else "NOT the one that was audited")
    s = raw.decode("utf8")
    for name, old, new in FIXES:
        n = s.count(old)
        if n != 1:
            sys.exit(f"{name}: old text occurs {n} times: {old[:80]}")
        s = s.replace(old, new)
    open(dst, "w", encoding="utf8").write(s)
    print(len(FIXES), "replacements made")
