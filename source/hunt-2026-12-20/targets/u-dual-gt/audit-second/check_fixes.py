"""Checks the proposed changes of AUDIT-SECOND.md: every old text must occur exactly once in the frozen paper;
a changed copy is compiled in /tmp. The paper itself is not touched. (Second auditor, an AI agent.)"""
import subprocess, sys, hashlib, re, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('/tmp/p032/fix',exist_ok=True)
src=open('paper-frozen.tex',encoding='utf-8').read()
print('sha256',hashlib.sha256(src.encode()).hexdigest())
R=[]  # required (sources)
R.append(('F1a',
r"Lecture Notes in Math. \textbf{1043}, Springer, 1984, 5--7.",
r"Lecture Notes in Math. \textbf{1043}, Springer, 1984, 5--7. Read by us only in text extracts of a scan."))
R.append(('F1b',
r"We searched for an earlier answer and found none, but two texts were not accessible to us in full. One is \cite{LR07}.",
r"We searched for an earlier answer and found none, but three texts were not accessible to us in full. The first is \cite{Bo84b}, of which we read only extracts. The second is \cite{LR07}."))
R.append(('F1c',
r"The other is the new edition of \cite{Bo84b} in the problem book of 1994 (Lecture Notes in Math.\ \textbf{1573}, Problem~1.2, p.~6), which may contain comments.",
r"The third is the new edition of \cite{Bo84b} in the problem book of 1994 (Lecture Notes in Math.\ \textbf{1573}, Problem~1.2, p.~6), which may contain comments. The editor of that chapter, Kislyakov, left out two problems of the edition of 1984 because they had been solved ``almost completely'' (p.~2), but he kept this one."))
R.append(('F2',
r"and by related ideas Bourgain showed that $U^*$ is weakly sequentially complete and that every reflexive subspace of $U^*$ embeds in some $L^p$ with $1<p<\infty$. He also proved that $U$ is not isomorphic to $A$ \cite[pp.~947--948]{Bo83}.",
r"and by related ideas Bourgain showed in a note of 1982 (C.~R. Acad.\ Sci.\ Paris S\'er.~I \textbf{295}, 623--625) that $U^*$ is weakly sequentially complete and that every reflexive subspace of $U^*$ embeds in some $L^p$ with $1<p<\infty$. He also proved that $U$ is not isomorphic to $A$. We quote these results from \cite[pp.~947--948]{Bo83}."))
O=[]  # optional
O.append(('O1a',
r"""\item[(iii)] There is an operator $U\to L^1(0,1)$ that is not $2$-summing.
\end{enumerate}""",
r"""\item[(iii)] There is an operator $U\to L^1(0,1)$ that is not $2$-summing.
\item[(iv)] There is an absolute constant $c>0$ such that for every $n$ there is a projection $P$ of $U$ onto an $n$-dimensional subspace $E$ with $\norm P\le C$ and the following properties. If $E$ is a subspace of a space $C(K)$, then every projection of $C(K)$ onto $E$ has norm at least $cn^{1/2}$. If $E$ has a subspace whose Banach--Mazur distance to $\ell^\infty_m$ is at most $2$, then $m\le c^{-1}$.
\end{enumerate}"""))
O.append(('O1b',
r"Statements (ii) and (iii) are equivalent by a duality theorem \cite[Theorem~3.2.1, p.~57]{Ki91}, but we give direct proofs.",
r"Statements (ii) and (iii) are equivalent by a duality theorem \cite[Theorem~3.2.1, p.~57]{Ki91}, but we give direct proofs. Part (iv) shows that two theorems of Bourgain do not extend from $A$ to $U$: if $P$ is a projection of $A$ onto an $n$-dimensional subspace $E$, $n\ge2$, then $E$ is complemented in every space $C(K)\supset E$ by a projection of norm at most $C'\norm P\log n$ \cite[Corollary~2.6]{Bo84}, and $E$ has a subspace whose distance to $\ell^\infty_m$ is at most $2$, where $m\ge\delta n$ and $\delta>0$ depends only on $\norm P$ \cite[Theorem~5.1]{Bo84}."))
O.append(('O1c',
r"""gives $n^{1/2}\le K\norm Q\norm J\le KC$ for all $n$, a contradiction.
\end{proof}""",
r"""gives $n^{1/2}\le K\norm Q\norm J\le KC$ for all $n$, a contradiction.

(iv) Let $E=J(\ell^1_n)$ and $P=JQ$. Let $R$ be a projection of $C(K)\supset E$ onto $E$. Then $QRJ$ is the identity of $\ell^1_n$, and its $2$-summing norm is $n^{1/2}$. By Grothendieck's theorem the operator $QR\colon C(K)\to\ell^1_n$ satisfies $\pi_2(QR)\le K\norm{QR}$ with an absolute constant $K$. So $n^{1/2}\le K\norm Q\norm R\norm J\le KC\norm R$. If the distance of a subspace $F$ of $E$ to $\ell^\infty_m$ is at most $2$, then the distance of $Q(F)\subset\ell^1_n$ to $\ell^\infty_m$ is at most $2C$. Since $\ell^1$ has cotype~$2$, it follows as in the proof of (i) that $m^{1/2}\le K'C$ with an absolute constant $K'$.
\end{proof}"""))
O.append(('O2',
r"Another AI agent, acting as a hostile auditor, derived every step of both versions again and found no error in the proofs.",
r"Another AI agent, acting as a hostile auditor, derived every step of both versions again and found no error in the proofs. A second auditor, also an AI agent, checked every step of the final version without having seen the first report, tested the result against the known theorems on $U$ and with small numerical examples, and found no error either."))
O.append(('O3',
r"Our proof gives $\norm J\le16$ and $\norm Q\le40$, with explicit formulas for $J$ and $Q$.",
r"Our proof gives $\norm J\le16$ and $\norm Q\le40$, so $C=640$, with explicit formulas for $J$ and $Q$."))
O.append(('O4',
r"Let $F\colon\ell^\infty_n\to\ell^2_n$ be the operator $(Fx)_k=\frac1n\sum_{l=1}^nx_le(-kl/n)$. Then $\norm{Fx}_2=n^{-1/2}\norm x_2\le\norm x_\infty$, and $\norm{Fe_l}_2=n^{-1/2}$.",
r"Let $F\colon\ell^\infty_n\to\ell^2_n$ be the operator $Fx=n^{-1/2}x$. Then $\norm{Fx}_2=n^{-1/2}\norm x_2\le\norm x_\infty$, and $\norm{Fe_l}_2=n^{-1/2}$."))
ok=True; new=src
for name,a,b in R+O:
    c=src.count(a); print(name,'occurrences of the old text:',c); ok&=(c==1); new=new.replace(a,b)
json.dump({n:[a,b] for n,a,b in R+O},open('fixes.json','w'),indent=1,ensure_ascii=False)
open('/tmp/p032/fix/changed.tex','w',encoding='utf-8').write(new)
only=src
for name,a,b in R: only=only.replace(a,b)
open('/tmp/p032/fix/required.tex','w',encoding='utf-8').write(only)
for f in ('changed','required'):
    for i in range(3): p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',f+'.tex'],cwd='/tmp/p032/fix',capture_output=True,text=True)
    log=open(f'/tmp/p032/fix/{f}.log',encoding='latin-1').read()
    print(f,'exit',p.returncode,re.findall(r'Output written on .*?\((\d+) pages',log),'warnings:',len(re.findall(r'Warning',log)),'overfull:',re.findall(r'Overfull \\hbox \(([\d.]+)pt',log))
sys.exit(0 if ok else 1)
