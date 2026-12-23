# Replacement texts of AUDIT-PAPER-BULK.md for the version e64cec7e (copy v3/). Applies them to a copy, checks that every OLD text occurs exactly once,
# writes fixed/p185-fixed.tex and fixes_e64c.md (OLD/NEW blocks for the report). The paper itself is not touched.
import hashlib, sys, os
src='v3/p185-lyapunov-exponent-skew-shift-bulk.tex'
t=open(src,encoding='utf8').read(); assert hashlib.sha256(t.encode()).hexdigest().startswith('e64cec7e')
F=[]
def fix(name,status,why,old,new): F.append((name,status,why,old,new))

fix('R1','required (announced by you)','For rational $\\alpha$ the statement is false: for $\\alpha=0$ and $0<\\lambda<2$ we have $L(0)=0$, because $E=0$ is in the spectrum of the almost Mathieu operator \\cite[Section~1]{HLS}.',
r"""It is open whether its Lyapunov exponent $L(E)$ is positive for all $\lambda>0$ and all energies $E$.""",
r"""For irrational $\alpha$ it is open whether its Lyapunov exponent $L(E)$ is positive for all $\lambda>0$ and all energies $E$.""")

fix('R2','required','The printed sentence contradicts the companion paper P192 of the same day, which proves that one item of the list, "no gaps", is false for almost every $\\alpha$ and arbitrarily small $\\lambda$. It also says more than the sources: Bo02a p. 38 has "for almost all $\\omega$, say", Bo04 "typically", Bo05 Diophantine $\\omega$ and almost every $x$; only HLS has all irrational frequencies, and only for $L>0$.',
r"""It is expected that $H$ behaves like a Schr\"odinger operator with a random potential for every $\lambda\ne0$ and irrational $\alpha$. In particular $L(E)$ should be positive for all $\lambda>0$ and all $E$; see \cite[p.~80]{Bo04}, \cite[p.~114]{Bo05} and \cite[Conjecture~1.1]{HLS}.""",
r"""It is expected that for typical $\alpha$ and every $\lambda\ne0$ the operator $H$ behaves in many respects like a Schr\"odinger operator with a random potential; see \cite[p.~38]{Bo02a}, \cite[p.~80]{Bo04} and \cite[p.~114]{Bo05}. In particular $L(E)$ should be positive for all $\lambda>0$ and all $E$. This is in the list of expected properties in \cite[p.~114]{Bo05}, for Diophantine $\alpha$, and it is \cite[Conjecture~1.1]{HLS}, for irrational $\alpha$. (Another item of this list, that the spectrum has no gaps, is false as stated: for almost every $\alpha$ there are arbitrarily small $\lambda>0$ for which there is a gap near $-2$ \cite{SG}.)""")

fix('R3','required','The list before this sentence contains \\cite{Bo04}, a paper with theorems, and only the abstracts of \\cite{Th} and \\cite{BrF} were read.',
r"""These papers contain no theorem. So the value""",
r"""As far as we have seen, \cite{GF}, \cite{BrF} and \cite{Th} contain no rigorous proof. So the value""")

fix('R4','required','Theorem 1.2 of the preprint is the known result that is closest to Theorem 1, and it is not mentioned.',
r"""for all $E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]$ outside of a set of measure at most $\tau$. His proof gives""",
r"""for all $E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]$ outside of a set of measure at most $\tau$. If $\alpha$ also satisfies a Diophantine condition, then this set can be chosen as a finite union of intervals \cite[Theorem~1.2]{Kr10}; he remarks that he cannot ensure that there is spectrum outside of it. His proof gives""")
fix('R4b','required (goes with R4)','Conclusion from R4.',
r"""So positivity for \emph{most} energies and special frequencies is not new.""",
r"""So positivity for \emph{most} energies and special frequencies is not new, and neither is positivity outside of finitely many intervals of energies.""")
fix('R4c','required (goes with R4; the writer has to read the last page of the file first)','Theorem 1.2 is in the introduction, the remark is at the end of Section 5.',
r"""We read the introduction and Section~3, in a copy of the \TeX{} file""",
r"""We read the introduction and Sections~3 and~5, in a copy of the \TeX{} file""")

fix('R5','required','The two pages of \\cite{Bo02a} that were read state Theorem 2 but say nothing about the upper edge. (It is probably true: part II of the paper, p. 222, says "near the edge of Spec $H$, again using the method described above".) Only what was read may be cited.',
r"""Bourgain \cite{Bo02a} and Wang \cite{Wa26} treat energies near the upper edge of the spectrum for every $\lambda>0$ and special sets of frequencies. (We read""",
r"""Bourgain \cite[Theorem~2]{Bo02a} proved that for every $\lambda>0$ there is a set of frequencies of positive measure for which the operator with the potential $\lambda\cos(2\pi\frac{n(n-1)}2\alpha)$ has some point spectrum whose closure has positive measure. Wang \cite[Theorem~1.1]{Wa26} states, for every $\lambda>0$ and a set of frequencies of positive measure, a positive lower bound for $L(E)$ on a short interval with the upper end $2+\lambda$, outside of a small exceptional set; he writes that this extends results of \cite{Bo02a}. (We read""")

fix('R6','required','With R4 in mind the sentence says too much about positivity and too little about what is really new (the value, the explicit intervals, the density of states).',
r"""the proof that $L$ is positive, with the predicted value, at every energy of a non-empty part of the spectrum inside $(-2,2)$ at small coupling, in the regime $\alpha-\frac pq\asymp\frac{\lambda^2}q$ for every fraction $\frac pq$; and the proof of Theorem~\ref{thm:mean}, with intervals of the length $\lambda^2$ up to logarithms and an upper bound at every energy.""",
r"""the proof that $L$ has the predicted value, up to a relative error of $34A^{-5/2}$, at every energy in $[-2,2]$ outside of $2q+1$ explicit intervals, in the regime $|\alpha-\frac pq|\asymp\frac{\lambda^2}q$ for every fraction $\frac pq$, where for irrational $\alpha$ and small $\lambda$ these energies carry a positive part of the density of states; and the proof of Theorem~\ref{thm:mean}, with intervals of the length $\lambda^2$ up to logarithms and an upper bound at every energy. (Positivity alone, outside of finitely many intervals that are not explicit, is stated in \cite[Theorem~1.2]{Kr10} for small Diophantine $\alpha$.)""")

fix('R7','required','A reader who compares Table 1 with the two bounds quoted above it sees that for $A=70$ they are exceeded. The text has to say it.',
r"""Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. We expect two reasons. First, a deviation of the size $s^{-1/2}$, which oscillates with $\eps$, remains for $\eps\to0$, see \eqref{eq:next}. Second, $\eps$ is not small enough. For example,""",
r"""Some of the deviations of $\ell L$ from $\frac{s^2}4$ are larger than the standard error. For $A=70$ two of the quotients ($1.0009$ and $0.9989$) are outside of the first bound, and five of the twelve deviations are larger than the second one. We expect two reasons. First, a deviation of the size $s^{-1/2}$, which oscillates with $\eps$, remains for $\eps\to0$, see \eqref{eq:next}; it is always smaller than the second bound. Second, $\eps$ is not small enough. In the case with the quotient $0.9989$ a second program gave $752.93\ (0.13)$, $753.77\ (0.05)$ and $753.71\ (0.12)$ for $\eps=10^{-8}$, $10^{-9}$ and $10^{-10}$; the predicted value is $753.74$. For the quotient $1.0009$ it gave $612.47\ (0.05)$ for the same $\eps=10^{-8}$, so there the deviation seems to be statistical. Also,""")

fix('R8','required (after this audit)','The facts have changed.',
r"""They were checked in a further hostile audit by another AI agent, which found them valid. The same agent""",
r"""They were checked in a further hostile audit by another AI agent, which found them valid with minor corrections. The same agent""")
fix('R8b','required (after this audit)','I read the complete paper; for Sections 4 and 5 the verdict is the one of `AUDIT-6-sharper.md`, so the text says "no error" and not "valid".',
r"""The proofs of Corollaries~\ref{cor:main} and~\ref{cor:dos} were checked by another AI agent in a further hostile audit, which found them valid. This other agent also found that the set $\cG$ of Corollary~\ref{cor:main} has measure $0$.""",
r"""Another AI agent read the complete paper in a further hostile audit. It found no error in the proofs, and its corrections of the text are included. It also found that the set $\cG$ of Corollary~\ref{cor:main} has measure $0$, and it tested \eqref{eq:next} numerically.""")

fix('S1','recommended','The computations concern $0<m<2q$; at $\\pm2$ the number $L_*$ is not defined.',
r"""Computations indicate that the formula fails at the points $2\cos\frac{\pi m}{2q}$, see""",
r"""Computations indicate that the formula fails at the points $2\cos\frac{\pi m}{2q}$ with $0<m<2q$, see""")
fix('S2','recommended; this corrects my own text K1','An arbitrary lower bound for $\\eps_0$ does not help: if $\\sum_qq\\,\\eps_0(q)<\\infty$, then by Borel--Cantelli almost every $\\alpha$ satisfies $|\\alpha-\\frac pq|\\le\\eps_0(q)$ only finitely often.',
r"""For almost every $\alpha$ one would need Theorem~\ref{thm:main} with a lower bound for $\eps_0$ in terms of $q$, which we do not have in this paper.""",
r"""For almost every $\alpha$ one would need Theorem~\ref{thm:main} with numbers $\eps_0(q)$ for which $\sum_qq\,\eps_0(q)$ diverges, roughly $\eps_0(q)\ge q^{-2}$. We do not have this in this paper.""")
fix('S3','recommended','Another method could avoid the uniform version.',
r"""For this one needs a version of Theorem~\ref{thm:main} that is uniform in $q$,""",
r"""For this it would be enough to have a version of Theorem~\ref{thm:main} that is uniform in $q$,""")
fix('S4','recommended (announced by you)','Outside of $[-2,2]$ the paper \\cite{LE} has lower bounds for almost every $\\alpha$ and arbitrarily small couplings.',
r"""For almost every fixed $\alpha$ and all small couplings we have no lower bound for $L$ at single energies. We have""",
r"""For almost every fixed $\alpha$ and all small couplings we have no lower bound for $L$ at single energies in $(-2,2)$. We have""")
fix('S5','recommended (announced by you)','Same reason as S4; $E=\\pm2$ is not covered by \\cite{LE}.',
r"""In the cases (i) to (iii) we have no lower bound for $L$ at single energies, and""",
r"""In the cases (i) to (iii) we have no lower bound for $L$ at single energies in $[-2,2]$, and""")
fix('S6','recommended (Section 1.4, not my part)','"$(1+o(1))$ up to a bounded factor" is a contradiction in terms.',
r"""Its solution operator has the norm $e^{s^2/8}(1+o(1))$ up to a bounded factor, where""",
r"""The norm of its solution operator is $e^{s^2/8}$ up to a bounded factor, where""")
fix('S7','optional','The sense is explained only at the end of the remark.',
r"""The power $A^{-5/2}$ is optimal, see Remark~\ref{rem:next}.""",
r"""For fixed $\frac pq$ and $\kappa$ the power $A^{-5/2}$ cannot be improved, see the end of Remark~\ref{rem:next}.""")
fix('S8','needed for R2','New entry of the bibliography.',
r"""\bibitem[Th88]{Th}""",
r"""\bibitem[SG]{SG} \emph{Spectral gaps of the skew-shift Schr\"odinger operator at small coupling}, curated by Paata Ivanisvili, 22 December 2026. Unrefereed and generated with an AI system; file \texttt{papers/p192-skew-shift-spectral-gaps.pdf} in the repository that contains this paper.

\bibitem[Th88]{Th}""")

if __name__=='__main__':
    ln=lambda s: t[:t.index(s)].count('\n')+1
    out=t; md=[]
    for n,st,why,o,w in F:
        assert t.count(o)==1,(n,t.count(o)); assert out.count(o)==1,(n,'overlap'); out=out.replace(o,w)
        md.append('**%s (l. %d), %s.** %s\n\nOLD:\n\n```latex\n%s\n```\n\nNEW:\n\n```latex\n%s\n```\n'%(n,ln(o),st,why,o,w))
    os.makedirs('fixed',exist_ok=True); open('fixed/p185-fixed.tex','w',encoding='utf8').write(out); open('fixes_e64c.md','w',encoding='utf8').write('\n'.join(md))
    print(len(F),'fixes applied; lines:',', '.join('%s l.%d'%(n,ln(o)) for n,_,_,o,_ in F))
