import re
D='/tmp/p047paper2/'
sec=open(D+'sec-strips.tex',encoding='utf8').read()
def reps(a,b,n=1):
    global sec
    assert sec.count(a)==n,(sec.count(a),a[:100])
    sec=sec.replace(a,b)
s=open('/tmp/p047v12/p047-cotype-dual-bidisc-algebra.tex',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# macros
rep(r'''\newcommand{\cR}{\mathcal{R}}''',r'''\newcommand{\cP}{\mathcal{P}}
\newcommand{\cR}{\mathcal{R}}''')
rep(r'''\newcommand{\cS}{\mathcal{S}}''',r'''\newcommand{\cS}{\mathcal{S}}
\newcommand{\cT}{\mathcal{T}}
\newcommand{\cV}{\mathcal{V}}''')
rep(r'''\newcommand{\cI}{\mathcal{I}}''',r'''\newcommand{\cD}{\mathcal{D}}
\newcommand{\cI}{\mathcal{I}}''')
# abstract
rep(r'''and for $1<p<\infty$ we prove the analogous inequality for the twofold Riesz projection in $L^p(\T^2)$ without any restriction. The proofs were generated''',
r'''and for $1<p<\infty$ we prove the analogous inequality for the twofold Riesz projection in $L^p(\T^2)$ without any restriction. For functionals $f_j$ that are represented by functions which vanish outside the strip $|x-y|<\delta$, or outside $|x+y|<\delta$, and are bounded by $K\|f_j\|/\delta$, the cotype $2$ inequality holds with the constant $C(1+\log K)$, which does not depend on $\delta$. The proofs were generated''')
# introduction, 1.4
rep(r'''We do not know whether the logarithm is needed.
''',r'''We do not know whether the logarithm is needed. In Section~\ref{sec:strips} we show that in our estimates only those scales of $x$ contribute to it on which the density of $y$ for given $x$ changes with $x$, and that for functionals carried by a strip of width $\delta$ around the diagonal, or around the graph of an inner function or of its complex conjugate, the constant does not depend on $\delta$ (Corollary~\ref{cor:strips}).
''')
# 1.5, comparison with Bourgain's Proposition 9, and novelty
rep(r'''In Theorem~\ref{thm:dominated} the densities may depend on $j$, the constant does not depend on $n$, and $K^\kappa$ is replaced by $1+\log K$.''',
r'''In Theorem~\ref{thm:dominated} the densities may depend on $j$, the constant does not depend on $n$, and $K^\kappa$ is replaced by $1+\log K$. For the functionals in Corollary~\ref{cor:strips} the inequality of Bourgain gives only the constant $C_\kappa(K/\delta)^\kappa$.''')
rep(r'''As far as we know, Theorems~\ref{thm:main}--\ref{thm:Lp} and their corollaries are new.''',
r'''As far as we know, Theorems~\ref{thm:main}--\ref{thm:Lp} and their corollaries are new. We did not find Theorem~\ref{thm:local} and Corollary~\ref{cor:strips} in these sources either.''')
# obstacles
rep(r'''and Theorem~\ref{thm:dominated} gives only the constant $C_r(1+\log(1/\delta))$.
''',r'''and Theorem~\ref{thm:dominated} gives only the constant $C_r(1+\log(1/\delta))$. In this example the loss comes only from the fixed weight: by Corollary~\ref{cor:strips} the inequality holds with a constant that does not depend on $\delta$.
''')
# provenance
rep(r'''The proofs have not been independently reconstructed; one attempt''',r'''Section~\ref{sec:strips} was added later. It was audited separately, and there is no independent reconstruction of it. The other proofs have not been independently reconstructed either; one attempt''')
# new section
rep(r'''\section{Where the method stops}\label{sec:obstacles}''',sec.rstrip()+'\n\n'+r'''\section{Where the method stops}\label{sec:obstacles}''')
open(D+'p047-cotype-dual-bidisc-algebra.tex','w',encoding='utf8').write(s)
