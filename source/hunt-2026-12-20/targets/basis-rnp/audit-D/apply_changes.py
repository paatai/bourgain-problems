# Applies the changes of wording of AUDIT-D.md, Section 10, to a copy of the paper (never to the paper itself).
# usage: python3 apply_changes.py IN.tex OUT.tex [numbers, for example 1 2 4 5 M 3 6 7]
import sys
C={}
C['1']=[(r"We use only the completeness of $K$ and Proposition~\ref{prop:local}.",
 r"We use only Proposition~\ref{prop:local}, the completeness of $K$ and $\diam K\le1$.")]
C['2']=[(r"Averages of $q$ successive moves are flat, and they are again moves, because $K$ is convex.",
 r"Averages of $q$ moves that are made at the same point and chosen one after the other are flat, and they are again moves, because $K$ is convex.")]
C['3']=[(r"The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}).",
 r"The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}); the latter can be avoided, see Remark~\ref{rem:elementary}.")]
C['4']=[(r"The proof of Theorem~\ref{thm:cpcp} was audited by one of them, first in an older form with other constants and then as it is printed here. The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form.",
 r"The same two auditors checked the proof of Theorem~\ref{thm:cpcp}. One of them read it first in an older form with other constants and then as it is printed here. The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form. The other one read only the printed form, and knew that the first audit of this proof had been positive, but not its details.")]
C['5']=[(r"Another one proved Theorem~\ref{thm:cpcp} with this hint:",
 r"Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint:"),
 (r"Together these proofs give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}.",
 r"Already the two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}."),
 (r"They are not printed here, and they were not audited; only the AI workers who coordinated and wrote this paper have read them.",
 r"The three proofs are not printed here. One of the two auditors has read them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them."),
 (r"Two more attempts have not led to a proof so far: one for Theorem~\ref{thm:cpcp} without a hint, and one for Theorem~\ref{thm:main} with this hint:",
 r"One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint:")]
C['6']=[(r"Two AI workers who had not seen our proofs found different ones (see ``Provenance'').",
 r"Three AI workers who had not seen our proofs found different ones (see ``Provenance'')."),
 (r"no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter.",
 r"no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter. The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint. To the average of $N$ moves along a branch $l$ of a finite tree it adds $\frac1Ne_l$, where the vectors $e_l$ form a basis of a copy of $\ell_1^n$ that is chosen after the tree. It replaces Section~\ref{sec:uniform} by another argument with ranks, which leads to points near which averages of arbitrarily small norm occur; there the moves themselves can be used, and they have a uniform size.")]
REM=r"""
\begin{remark}\label{rem:elementary}
The theorem of Rosenthal and of Bourgain, Fremlin and Talagrand can be avoided in the proof of Theorem~\ref{thm:cpcp}. Instead of Step~C it is enough to show: \emph{if $X$ has type $p$ for some $p>1$, then \textup{(II$_\theta$)} holds for every $\theta\in(0,\kappa/2]$.} Then Lemma~\ref{lem:pisier} applies in Case~2 as before. By \eqref{eq:wclosure} there is an ultrafilter $\mathcal U$ on $D_x$ that converges weakly to $0$. We say \emph{for most $u$} if the set of these $u$ belongs to $\mathcal U$. For a weak$^*$ compact set $B\subset B_{X^*}$ and $n\ge0$ let $I_n(B)$ be the statement: for most $u_1$, for most $u_2$, \dots, for most $u_n$ there is $f\in B$ with $f(u_i)\ge\theta$ for all $i\le n$. If $I_n(B\cup B')$ holds, then $I_n(B)$ or $I_n(B')$ holds, because $\mathcal U$ is an ultrafilter.

(a) \emph{If $I_n(B)$ holds, then $I_n(\{f\in B:f(w)\le\theta/2\})$ holds for most $w$.} Otherwise the set $W$ of all $w$ for which it fails belongs to $\mathcal U$. By induction on $m$ the statement $I_n(\{f\in B:f(w_i)\ge\theta/2\text{ for all }i\le m\})$ holds for all $w_1,\dots,w_m\in W$. In particular these sets are not empty. So by compactness there is $f\in B$ with $f(w)\ge\theta/2$ for all $w\in W$. This is impossible, because $\mathcal U$ converges weakly to $0$.

(b) \emph{If $I_n(B_{X^*})$ holds for all $n$, then $X$ does not have type $p$ for any $p>1$.} We claim that for every $n$ there are $v_1,\dots,v_n\in D_x$ such that for every $\sigma\subset\{1,\dots,n\}$ there is $f_\sigma\in B_{X^*}$ with $f_\sigma(v_i)\ge\theta$ for $i\in\sigma$ and $f_\sigma(v_i)\le\theta/2$ for $i\notin\sigma$. To see this, choose the vectors one after the other, for finitely many sets $B$ at the same time, and replace every $B$ by the two sets $\{f\in B:f(v_i)\ge\theta\}$ and $\{f\in B:f(v_i)\le\theta/2\}$; by (a) this is possible. If $\tau$ is the complement of $\sigma=\{i:a_i\ge0\}$, then $2\|\sum_ia_iv_i\|\ge(f_\sigma-f_\tau)(\sum_ia_iv_i)\ge\frac\theta2\sum_i|a_i|$ for all real $a_i$. Since $\|v_i\|\le1$, this contradicts type $p>1$ for large $n$.

(c) \emph{If $I_q(B_{X^*})$ fails for some $q$, then \textup{(II$_\theta$)} holds.} Let $\Ga,k,r$ be given, and put $R=2kq$. We choose $v_1,\dots,v_R\in D_x$ and the vectors $\hat v_t$ one after the other as in Step~A; this needs only that finitely many functionals are small at $v_t$, which is true for most $v_t$. In addition we require for all $t_1<\dots<t_j\le t$ with $j\le q$: for most $u_{j+1}$, \dots, for most $u_q$ there is no $f\in B_{X^*}$ that is at least $\theta$ at all the vectors $v_{t_1},\dots,v_{t_j},u_{j+1},\dots,u_q$. For $t=0$ this is the assumption, and if it holds for $t-1$, then it holds for $t$ for most $v_t$. So in the end no $f\in B_{X^*}$ is at least $\theta$ at $q$ of the vectors $v_1,\dots,v_R$. As at the end of Step~B, $(v_1,\dots,v_R)$ is $(k,\theta)$-null.
\end{remark}
"""
A=r"So for the PCP the missing piece is an analogue of Proposition~\ref{prop:local} for sets that are not convex."+"\n"+r"\end{remark}"+"\n"
C['7']=[(A,A+REM)]
M=r"This auditor also wrote a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 with Mathlib, with the definitions of Section~\ref{subsec:def} and without any unproved hypothesis. It follows Sections~\ref{sec:local}--\ref{sec:proof2}, with small changes: the quoted theorem of Rosenthal and of Bourgain, Fremlin and Talagrand and Pisier's theorem are replaced by elementary arguments, and the ranks and K\"onig's lemma by an induction. Theorem~\ref{thm:main} has not been formalized."
C['M']=[(C['4'][0][1],C['4'][0][1]+" "+M)]
if __name__=='__main__':
    s=open(sys.argv[1],encoding='utf-8').read()
    for k in (sys.argv[3:] or ['1','2','4','5']):
        for o,n in C[k]:
            assert s.count(o)==1,(k,s.count(o),o[:60])
            s=s.replace(o,n)
    open(sys.argv[2],'w',encoding='utf-8').write(s)
    print('applied',sys.argv[3:] or ['1','2','4','5'])
