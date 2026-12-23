# OLD/NEW texts for the paper (version ef7205b3) and for the sheet (version of 20:32 UTC), see AUDIT.md, 13.6.
# Usage: python3 s14_fixes.py paper IN.tex OUT.tex      or      python3 s14_fixes.py sheet IN.tex OUT.tex
# Every OLD text must occur exactly once. The script writes only OUT.
import io, sys

FIXES = {
"paper": [
("E1", r"""(iv) If $\beta>1$, we do not know whether the sets in Corollary~\ref{cor:sparseU} are in $U$, because the bounds in Theorem~\ref{thm:sparse}(b) are not explicit.""",
r"""(iv) Now let $\beta>1$ in Corollary~\ref{cor:sparseU}. If $k_i=i^3$ and $\beta>3$, then $P_k$ is comparable to $i^{-\beta}$ for $i^3\le k<(i+1)^3$, so $\sum_kP_k<\infty$, and $E\notin U$ by Carleson's theorem. If $k_i=2^i$, or if $k_i=i^3$ and $1<\beta\le3$, then $\sum_kP_k=\infty$, and we do not know whether $E\in U$, because the bounds in Theorem~\ref{thm:sparse}(b) are not explicit."""),
("E2", r"""So $E\in U$ if $\beta\le1$, and $E\notin U$ if $\beta>1$.""",
r"""So for such sets we have $E\in U$ if $\beta\le1$, and $E\notin U$ if $\beta>1$."""),
("E3", r"""Here $\chi$ is a sum of bumps, one in each gap of generation $j_i$, and $\delta'$ is a little smaller than $\delta_i$. This factor is close to $1$ away from $E_{j_{i-1}}$. On $E_{j_{i-1}}$ it is real and small outside the gaps of generation $j_i$, also in the gaps of the small steps.""",
r"""Here $\delta'$ is a little smaller than $\delta_i$. On $E_{j_{i-1}}$ the function $\chi$ is a sum of bumps, one in each gap of generation $j_i$, and away from $E_{j_{i-1}}$ it is equal to $\delta'$. So the factor is close to $1$ away from $E_{j_{i-1}}$. On $E_{j_{i-1}}$ outside the gaps of generation $j_i$, and so also in the gaps of the small steps, it is real and at most $1/\cosh(\delta'M)$ in absolute value."""),
("E4", r"""We make all choices in this construction and in the proof of the lemma by a fixed rule.""",
r"""We make all choices in this construction and in the proof of the lemma by a fixed rule. (For example, $T$ is the smallest positive integer for which the solution of \eqref{eq:Srec} is unbounded; there is one, because the solutions increase with $T$.)"""),
("E5a", "\\newcommand{\\gate}[1]{\\textbf{[\\,#1\\,]}}\n", ""),
("E5b", r"""\gate{Open: the fifth and the seventh agent compare Section~\ref{sec:sparse} in its present wording with the proofs that they have checked.}""",
r"""The fifth agent then read Section~\ref{sec:sparse} and the new passages on it in the abstract and in the introduction line by line; it found no error in the proofs, including the arguments that are not in the two proofs it had checked before, and one wrong sentence, in Remark~\ref{rem:sparse}(iv), which is corrected here."""),
],
"sheet": [
("S1", r"""the section of the paper, where the proofs are shorter, has not been compared with them yet.""",
r"""one of these two agents then read the section of the paper, where the proofs are shorter and in part different, line by line, and found no error in the proofs."""),
("S2", r"""that is not decided by (5), by (6) or by Theorem~7 and the section on sparse sequences of the paper named there, for example""",
r"""that is not decided by (5), (6) or (7), or by Theorem~7 or Section~14 of the paper named there, for example"""),
]}

if __name__ == "__main__":
    kind, src, dst = sys.argv[1:4]
    s = io.open(src, encoding="utf-8").read()
    for name, old, new in FIXES[kind]:
        n = s.count(old)
        print(name, "OLD occurs", n, "time(s)")
        if n != 1:
            sys.exit("STOP: " + name)
        s = s.replace(old, new)
    io.open(dst, "w", encoding="utf-8").write(s)
