s=open('/tmp/p047v11/p047-cotype-dual-bidisc-algebra.tex',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# abstract
rep(r'''with arbitrary $b_m\in L^1(\T)$ (Bourgain, 1984 and 1985). The proof follows''',
r'''with arbitrary $b_m\in L^1(\T)$ (Bourgain, 1984 and 1985). With an additional factor $C_\kappa n^\kappa$, where $n$ is the number of tensors and $\kappa>0$ is arbitrary, it follows from an inequality of Bourgain (1985). The proof follows''')
# after Corollary 1.1
rep(r'''With the maximum over all signs in place of the mean, this was known for special families of elementary tensors; see Section~\ref{subsec:known}.''',
r'''With the maximum over all signs in place of the mean, this was known for special families of elementary tensors. With an additional factor $C_\kappa n^\kappa$ for $n$ tensors, $\kappa>0$, it follows from an inequality of Bourgain \cite[Proposition~9]{Bo85}. See Section~\ref{subsec:known}.''')
# Section 1.5
rep(r'''In Corollary~\ref{cor:elementary} there is no condition on $a_j$ and $b_j$.
''',r'''In Corollary~\ref{cor:elementary} there is no condition on $a_j$ and $b_j$.

\emph{Product densities.} Let $f_j$ be represented by $F_j$, and let $|F_j(x,y)|\le K\|f_j\|\,u(x)V(y)$ with probability densities $u$ and $V$ that do not depend on $j$. For such functionals an inequality of Bourgain for product measures \cite[Proposition~9]{Bo85} implies
\[
\Bigl(\sum_j\|f_j\|^2\Bigr)^{1/2}\le C_\kappa K^\kappa\,\E\Bigl\|\sum_j\eps_jf_j\Bigr\|_{A(\D^2)^*}\qquad\text{for every }\kappa>0 .
\]
This is not stated in \cite{Bo85}, so we give the argument. We may assume that $u,V\ge\frac12$. By the proposition there are outer functions $\phi_1(x)$ and $\phi_2(y)$ such that $\Phi=\phi_1\otimes\phi_2$ satisfies $|\Phi|\ge u\otimes V$ and $\iint|\Phi|\le C$, and there is a linear operator $Q$ with the following property. For bounded $\alpha$ the functions $\Phi\alpha$ and $\Phi\,Q\alpha$ represent the same functional $f$, and
\[
\|\Phi\,Q\alpha\|_1\le C_\theta\,\|f\|_*^\theta\Bigl(\iint|\alpha|^2|\Phi|\Bigr)^{(1-\theta)/2}\qquad(0<\theta<1) .
\]
We use this for $\alpha=\sum_j\eps_jF_j/\Phi$ and take the mean over $\eps$. Let $\Lambda=(\sum_j\|f_j\|^2)^{1/2}$ and $M=\E\|\sum_j\eps_jf_j\|$. Then the inequalities of Khinchin, Minkowski and H\"older give $\Lambda\le C_\theta M^\theta(K\Lambda)^{1-\theta}$, which is the claim with $\kappa=(1-\theta)/\theta$. If the densities $u_j$ and $V_j$ depend on $j$, then $u_j\otimes V_j\le n^2\,u\otimes V$ for the mean values $u=\frac1n\sum_ju_j$ and $V=\frac1n\sum_jV_j$, and the constant becomes $C_\kappa(nK)^\kappa$. So for $n$ elementary tensors the inequality of Corollary~\ref{cor:elementary} with an additional factor $C_\kappa n^\kappa$ follows from Bourgain's inequality, and for $n$ functionals of rank at most $k$ we get the constant $C_\kappa(nk)^\kappa$. For elementary tensors this gives the cotype $q$ inequality for every $q>2$, and Corollary~\ref{cor:elementary} is the case $q=2$. In Theorem~\ref{thm:dominated} the densities may depend on $j$, the constant does not depend on $n$, and $K^\kappa$ is replaced by $1+\log K$.
''')
open('/tmp/p047v12/p047-cotype-dual-bidisc-algebra.tex','w',encoding='utf8').write(s)
