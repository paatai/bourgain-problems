# One list of all changes for Section 14 and the passages on it, from both auditors (AUDIT.md, 13.6 and 13.8; AUDIT-SPARSE.md, III.6).
# E1-E5, S1-S3: fifth agent. R1, R2, O1-O4: seventh agent. P: the writer's own change of 20:36 UTC.
# Usage: python3 s14_merged.py paper IN.tex OUT.tex      or      python3 s14_merged.py sheet IN.tex OUT.tex
# Every OLD text must occur exactly once (P may already be made). The script writes only OUT.
import io, sys
from s14_fixes import FIXES

E = {n: (o, w) for n, o, w in FIXES["paper"]}
S = {n: (o, w) for n, o, w in FIXES["sheet"]}

PAPER = [
("P", r"""are smaller than a number that depends on these data and on $j_i$.""",
      r"""are smaller than a positive number that depends on these data and on $j_i$."""),
("E1",) + E["E1"],
("E2",) + E["E2"],
("R1", E["E3"][0],
r"""Here $\delta'$ is a little smaller than $\delta_i$. On $E_{j_{i-1}}$ the function $\chi$ is a sum of bumps, one in each gap of generation $j_i$, and away from $E_{j_{i-1}}$ it is equal to $\delta'$. So this factor is close to $1$ away from $E_{j_{i-1}}$. On $E_{j_{i-1}}$, outside the gaps of generation $j_i$, it is real and at most $1/\cosh(\delta'M)$ in absolute value, also in the gaps of the small steps."""),
("E4",) + E["E4"],
("R2", r"""In each pair one agent also saw one sentence of hint; of the other two, one saw only the remark that Jensen's inequality and harmonic measure alone do not seem to be enough.""",
r"""In each pair one agent also saw one sentence of hint. For $E\in U$ this hint named the main ideas of the first agent's proof: the comparison of the maxima $m_{i-1}$ and $m_i$, the gain because $\Phi$ is almost real above the arcs, and the recursion for $\log(1/m_i)$. Of the other two agents, one saw only the remark that Jensen's inequality and harmonic measure alone do not seem to be enough."""),
("O1", r"""are small. We show that in this case only the sequence $(\delta_i)$ decides whether $E\in U$.""",
r"""are small. We show that only the sequence $(\delta_i)$ decides whether $E\in U$ if the large steps are far enough apart and the numbers $\eps_j$ in the small steps are small enough."""),
("O2", r"""By Proposition~\ref{prop:rec}(a) this solution is unbounded for large $T$.""",
r"""By Proposition~\ref{prop:rec}(a) this solution is unbounded for large $T$. Here $\sum_i\delta_i^2<\infty$, so this example is not covered by Theorem~\ref{thm:cantor}(a)."""),
("O3", r"""So we may assume that $h'\ge h/2$, and""",
r"""For fixed $n$ the function $\tilde\chi_0$ is uniformly continuous. So we may assume that $h'\ge h/2$, and"""),
("O4", r"""\cite{DS38}""", r"""\cite[Theorem~2]{DS38}"""),
("E5a",) + E["E5a"],
("E5b", E["E5b"][0],
r"""The fifth and the seventh agent then read Section~\ref{sec:sparse} and the new passages on it in the abstract and in the introduction line by line, independently of each other. They compared the proofs with the two proofs that they had checked before, also checked the arguments that are not in these two proofs, and found no error in the proofs. The fifth agent found one wrong sentence, in Remark~\ref{rem:sparse}(iv), which is corrected here."""),
]
SHEET = [
("S1", S["S1"][0],
r"""both agents then read the section of the paper, where the proofs are shorter and in part different, line by line, and found no error in the proofs."""),
("S2",) + S["S2"],
("S3", r"""These four agents saw only the statements and some earlier facts, two of them also one sentence of hint, and one a remark on methods that do not seem to be enough. The proofs in the paper are based on two of these later proofs, one of which gives a criterion for all sequences \((\delta_i)\); the recursion is a simpler form of it.""",
r"""These four agents saw only the statements and some earlier facts, two of them also one sentence of hint (for \(E\in U\) it names the main ideas of the first proof), and one a remark on methods that do not seem to be enough. The proofs in the paper are based on two of these later proofs, for \(E\in U\) on one with the hint and for \(E\notin U\) on one without a hint; the second one gives a criterion for all sequences \((\delta_i)\), and the recursion is a simpler form of it."""),
]

if __name__ == "__main__":
    kind, src, dst = sys.argv[1:4]
    s = io.open(src, encoding="utf-8").read()
    for name, old, new in (PAPER if kind == "paper" else SHEET):
        n = s.count(old)
        if name == "P" and n == 0 and s.count(new) == 1:
            print(name, "already made"); continue
        print(name, "OLD occurs", n, "time(s)")
        if n != 1:
            sys.exit("STOP: " + name)
        s = s.replace(old, new)
    io.open(dst, "w", encoding="utf-8").write(s)
