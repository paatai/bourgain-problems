# AUDIT.md, Sections 7.4 and 7.5: exact old and new wording.
# The script only checks that every old string occurs exactly once in the frozen copies. It writes nothing.
import os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','paper-1520','')
if not os.path.exists(B): B='/agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/bidisc-cotype/audit/paper-1520/'
tex=open(B+'p047-cotype-dual-bidisc-algebra.tex',encoding='utf-8').read()
sheet=open(B+'SHEET-TEXT.md',encoding='utf-8').read()
F={}
F['Correction 1']=(tex,
r"For example, suppose that $f_j$ is represented by a function $F_j$ with $|F_j(x,y)|\le\|f_j\|\,\delta^{-1}\one_{\{|x-y|<\delta\}}$. Then $f_j$ is $(r,\delta^{-1})$-dominated,",
r"For example, let $0<\delta<1$ and suppose that $f_j$ is represented by a function $F_j$ with $|F_j(x,y)|\le C\|f_j\|\,\delta^{-1}\one_{\{|x-y|<\delta\}}$. Then $f_j$ is $(r,C\delta^{-1})$-dominated,")
F['Correction 2']=(tex,
r"be as in the last proof, with $d$ in place of $k$.",
r"be as in the proof of Corollary~\ref{cor:rank}, with $d$ in place of $k$.")
F['Correction 3']=(tex,
r"These cutoff functions are constructed in Lemma~\ref{lem:cutoff} for an arbitrary weight.",
r"Lemma~\ref{lem:cutoff} gives such functions for a majorant of any weight.")
F['Correction 4']=(tex,
r"are Problem~1 in \cite[Section~6]{Bo84b}; see also \cite[p.~177]{DG85}.",
r"are Problem~1 in \cite[Section~6]{Bo84b}; for cotype $2$ see also \cite[p.~177]{DG85}.")
F['Correction 5']=(tex,
r"Bourgain gave other proofs in \cite[Section~6]{Bo84b} and \cite[Section~2]{Bo85}.",
r"Bourgain gave another proof in \cite[Section~6]{Bo84b}; see also \cite[Section~2]{Bo85}.")
F['Correction 6']=(sheet,
r"Bourgain gives another proof in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems), and an extension (Proposition~7, p.~284,",
r"Bourgain presents this theorem in the paper of this sheet (Section~2, Corollary~4, pp.~282--283: the \(\ell^1\)-multipliers of \(A(D^2)\) are the square summable systems; the inequality on which the proof is based is derived in Section~4), and he gives an extension (Proposition~7, p.~284,")
F['Suggestion 1']=(tex,
r"This would imply that $A(\D^2)^*$ has cotype $2$, and it is open.",
r"This would imply that $A(\D^2)^*$ has cotype $2$. By duality it is equivalent to Grothendieck's theorem for $A(\D^2)$; see \cite[pp.~65--66]{Ki95}. It is open.")
F['Suggestion 2']=(tex,
r"We do not use this and omit the proof.",
r"We do not use this and omit the proof. The inequality also follows from Theorem~\ref{thm:dominated}, because $a_j\otimes b_j$ is then $(2,K)$-dominated.")
F['Suggestion 3']=(tex,
r"correspond to the part of his proof that is due to Bourgain \cite[pp.~177--180]{DG85}.",
r"correspond to the part of his proof that goes back to Bourgain \cite[pp.~177--180]{DG85}; the first claim in \eqref{eq:slices} is due to Kislyakov \cite[p.~148]{Ki87}.")
F['Suggestion 4']=(tex,
r"functions that are analytic in the disc and in the bidisc}",
r"functions that are analytic in the disc and bidisc}")
F['Suggestion 5']=(tex,
r"line by line, in an earlier version of this text, and found no gap.",
r"line by line, in an earlier version of this text, found no gap, and compared the statements and proofs of the paper with that version.")
F['Suggestion 6']=(sheet,
r"The question on cotype 2 corresponds to \(p=1\).",
r"The analogous statement for \(p=1\) would imply that \(A(D^2)^*\) has cotype 2; it is open.")
F['Suggestion 7']=(sheet,
r"with respect to the signs and \(y\), with a constant of order \(1/(1-q)\). This half of the scheme is due to Bourgain.",
r"with respect to the signs and \(y\). This half of the scheme is due to Bourgain; the paper shows that the constant is of order \(1/(1-q)\).")
if __name__=='__main__':
    for k,(t,o,n) in F.items(): print('%-13s %-6s occurrences of the old wording: %d'%(k,'tex' if t is tex else 'sheet',t.count(o)))
