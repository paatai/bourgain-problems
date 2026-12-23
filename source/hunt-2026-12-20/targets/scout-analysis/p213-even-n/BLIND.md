<!-- Blind reconstruction for P213, even n. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-74fc2f81-b852-5ae3-ba3b-de78147df7ca) that saw only
the statement, not our proof; final message of 12:33 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# Singular elements of matrix spaces: decision of (a)–(e)

**Started:** `Tue Dec 22 12:24:29 PM UTC 2026`
**Finished:** `Tue Dec 22 12:32:04 PM UTC 2026` (taken when all proofs and checks were complete, just before writing out this text)

I worked only from the task text. I did not open the repository, search the web, start other agents, or commit or push anything.

**Result.** (a), (b), (c) and (e) are true as stated. (d) is true for every even \(n\ge 4\) but false for \(n=2\).

## 0. Conventions

- \(\operatorname{corank}A=\dim\ker A=\dim\ker A^T\).
- "det changes sign on \(V\)" means that det takes a positive and a negative value on \(V\).
- I write \(x,y\) for \(\xi,\eta\).
- (N) is also used for subspaces of \(\mathbb R^{k\times k}\), \(k\ge 1\), with \(x,y\in\mathbb R^k\).
- For \(x'\in\mathbb R^k\), \((0,x')\in\mathbb R^n\) is \(x'\) preceded by \(n-k\) zeros.
- \(O(t^j)\) always means a polynomial in \(t\) divisible by \(t^j\).

## 1. Three lemmas

**Lemma 1.** Let \(W\subset\mathbb R^{k\times k}\) be a linear subspace and let \(A\in W\) have maximal rank among the elements of \(W\). Then \(y^TBx=0\) for all \(B\in W\), \(x\in\ker A\), \(y\in\ker A^T\).

*Proof.* Let \(r=\operatorname{rank}A\). If \(r=k\), both kernels are \(0\). Let \(r<k\) and choose invertible \(P,Q\) with \(PAQ=\operatorname{diag}(I_r,0)\). Let \(B\in W\), \(M=PBQ=(m_{ab})\), and \(i,j>r\). Consider the minor of \(P(A+tB)Q=PAQ+tM\) with rows \(1,\dots,r,i\) and columns \(1,\dots,r,j\). Its last row is divisible by \(t\), so it equals
\[
t\cdot\det\begin{pmatrix} I_r+tM' & t\,u\\ v^T & m_{ij}\end{pmatrix}=t\,(m_{ij}+O(t)),
\]
where \(M',u,v\) consist of entries of \(M\). Since \(A+tB\in W\) has rank \(\le r\) for every real \(t\), this polynomial vanishes identically, so \(m_{ij}=0\).

Now \(\ker A\) is spanned by the \(Qe_j\) (\(j>r\)), \(\ker A^T\) by the \(P^Te_i\) (\(i>r\)), and \((P^Te_i)^TB(Qe_j)=m_{ij}=0\). Bilinearity gives the claim. ∎

**Lemma 2.** Let \(k\ge1\) and let \(W\subset\mathbb R^{k\times k}\) satisfy (N). Then \(W\) contains an invertible matrix, and \(\dim W\ge k\).

*Proof.* Let \(A\in W\) have maximal rank. If \(A\) were singular, there would be nonzero \(x\in\ker A\), \(y\in\ker A^T\), and Lemma 1 would give \(y^TBx=0\) for all \(B\in W\), contradicting (N).

For the dimension, fix \(x\ne0\). The linear map \(W\to\mathbb R^k\), \(B\mapsto Bx\), is onto, since a nonzero \(y\) orthogonal to its image would contradict (N). ∎

**Lemma 3.** Let \(A\in\mathbb R^{n\times n}\) have corank \(k\ge1\).
(i) If \(k\ge2\), then \(\det(A+tB)=O(t^2)\) for every \(B\).
(ii) If \(V\) satisfies (N) and \(A\in V\), there are \(B\in V\) and a real \(c\neq0\) with \(\det(A+tB)=c\,t^k+O(t^{k+1})\). In particular, if \(k\) is odd, det changes sign on \(V\).

*Proof.* Choose invertible \(P,Q\) with \(PAQ=\operatorname{diag}(I_{n-k},0)\). (For \(k=n\) this is \(0\), and the blocks with index 1 below are absent.) Write \(PBQ=\begin{pmatrix}B_{11}&B_{12}\\B_{21}&B_{22}\end{pmatrix}\) with \(B_{22}\in\mathbb R^{k\times k}\). Taking a factor \(t\) out of each of the last \(k\) rows,
\[
\det P\,\det Q\,\det(A+tB)=t^k\det\begin{pmatrix}I+tB_{11}&tB_{12}\\B_{21}&B_{22}\end{pmatrix}=t^k\,(\det B_{22}+O(t)).\tag{1}
\]
This gives (i).

Let \(V\) satisfy (N) and put \(W=\{B_{22}:B\in V\}\), a linear subspace of \(\mathbb R^{k\times k}\). \(W\) satisfies (N): for nonzero \(x',y'\in\mathbb R^k\) put \(x=Q(0,x')\) and \(y=P^T(0,y')\). These are nonzero, and \(y^TBx=(0,y')^TPBQ(0,x')=y'^TB_{22}x'\), which is nonzero for some \(B\in V\).

By Lemma 2 there is \(B\in V\) with \(\det B_{22}\neq0\). Insert it in (1), with \(c=\det B_{22}/(\det P\det Q)\). For odd \(k\), \(ct^k+O(t^{k+1})\) has opposite signs for small \(t>0\) and small \(t<0\). ∎

## 2. Degenerate cases

If \(V\) satisfies (N), then by Lemma 2 \(\dim V\ge n\ge2\) and det is not identically zero on \(V\). So \(V=0\), \(\dim V=1\) and \(\det\equiv0\) on \(V\) are all excluded by (N), and (b), (c), (e) hold vacuously there.

For (a): if \(V=0\) or \(\det\equiv0\) on \(V\), det has no nonzero value. If \(V=\mathbb RA\), then \(\det(tA)=t^n\det A\) has constant sign for even \(n\). So the hypothesis of (a) fails in all three cases.

If \(V=0\) or \(\det\equiv0\) on \(V\), then \(\Sigma_V=V\), so \(V\) is spanned by its singular elements. A line \(\mathbb RA\) with \(\det A\ne0\) is not. In (d) the clause "det not identically zero" is automatic from (N).

## 3. Part (a): true

Let \(n\) be even and suppose \(\Sigma_V\) does not span \(V\). I show that det does not change sign on \(V\).

There is a linear form \(l\neq0\) on \(V\) with \(\Sigma_V\subset H:=\ker l\). The sets \(V^{+}=\{l>0\}\) and \(V^-=\{l<0\}\) are convex and det has no zero on them. By the intermediate value theorem on segments, det has constant sign on each. Since \(V^-=-V^+\) and \(\det(-A)=(-1)^n\det A=\det A\), it is the same sign \(\varepsilon\in\{1,-1\}\) on both.

If \(A\in H\) and \(C\in V^+\), then \(A+tC\in V^+\) for \(t>0\), so \(\varepsilon\det A=\lim_{t\to0+}\varepsilon\det(A+tC)\ge0\). Hence \(\varepsilon\det\ge0\) on \(V\). ∎

## 4. Part (b): true

Let \(A\in V\) have odd corank \(k\). By Lemma 3(ii) det changes sign on \(V\). By (a) \(V\) is spanned by its singular elements. ∎

## 5. Part (c): true

Let \(V\) satisfy (N) and not be spanned by its singular elements. By (a) det does not change sign on \(V\). By (b) \(V\) contains no matrix of odd corank. A singular element has corank \(\ge1\), so its corank is even and at least \(2\). ∎

## 6. Part (d): false for \(n=2\), true for every even \(n\ge4\)

**\(n=2\) (counterexample).** Let \(V\subset\mathbb R^{2\times2}\) satisfy (N) and let det not change sign on \(V\). Let \(A\in\Sigma_V\). If \(A\) had corank \(1\), det would change sign on \(V\) by Lemma 3(ii). So \(A\) has corank \(2\), i.e. \(A=0\). Thus \(\Sigma_V=\{0\}\), while \(V\neq0\) by (N). So no such \(V\) is spanned by its singular elements.

Such \(V\) exist: \(\left\{\begin{pmatrix}a&-b\\b&a\end{pmatrix}\right\}\), with \(\det=a^2+b^2\). (This is \(V_2\) below for \(n=2\).) Hence for \(n=2\) the condition does decide the question (always "not spanned"), and the first half of (d) fails.

**Even \(n=2m\ge4\): a \(V\) that is spanned.** Let \(V_1=\left\{\begin{pmatrix}X&-Y\\Y&X\end{pmatrix}:X,Y\in\mathbb R^{m\times m}\right\}\), i.e. the complex matrices \(Z=X+iY\) acting on \(\mathbb C^m=\mathbb R^{2m}\), \((u,v)\leftrightarrow u+iv\).

- *Sign.* With \(T=\begin{pmatrix}I&iI\\0&I\end{pmatrix}\) one gets \(T\begin{pmatrix}X&-Y\\Y&X\end{pmatrix}T^{-1}=\begin{pmatrix}Z&0\\Y&\bar Z\end{pmatrix}\). So the determinant is \(|\det Z|^2\ge0\), with value \(1\) at \(Z=I\).
- *(N).* Let nonzero \(x,y\in\mathbb R^{2m}\) correspond to \(z,w\in\mathbb C^m\). The real scalar product of \(y\) with the vector corresponding to \(Zz\) is \(\operatorname{Re}(w^*Zz)\). For \(Z=wz^*\) it is \(|w|^2|z|^2>0\).
- *Spanned.* Over \(\mathbb R\), \(V_1\) is spanned by the elements belonging to \(Z=E_{jk}\) and \(Z=iE_{jk}\). These have complex rank \(1<m\), so \(\det Z=0\) and they are singular.

**Every even \(n\ge2\): a \(V\) that is not spanned.** Let \(V_2=\{sI+S:s\in\mathbb R,\ S^T=-S\}\).

- If \((sI+S)x=0\) with \(x\ne0\), then \(0=x^T(sI+S)x=s|x|^2\), so \(s=0\). So \(\Sigma_{V_2}\) lies in the proper subspace of skew-symmetric matrices, and \(V_2\) is not spanned by its singular elements. By (a), det does not change sign on \(V_2\).
- *(N).* If \(y=\lambda x\) with \(\lambda\neq0\), then \(y^TIx=\lambda|x|^2\ne0\). If \(x,y\) are linearly independent, \(S=yx^T-xy^T\) is skew-symmetric and \(y^TSx=|x|^2|y|^2-(x^Ty)^2>0\) by Cauchy–Schwarz.

So (d) holds for each even \(n\ge4\) and fails for \(n=2\).

## 7. Part (e): true

Let \(n\ge3\) be odd, and let \(V\) satisfy (N) and not be spanned by its singular elements. By the quoted fact \(H:=\Sigma_V\) is a linear hyperplane of \(V\). Let \(l\) be a linear form on \(V\) with kernel \(H\), and fix \(C\in V\) with \(l(C)=1\), so \(V=H\oplus\mathbb RC\).

**Step 1 (factorisation).** Take linear coordinates \((s,u)\), \(u\in\mathbb R^{d-1}\), \(d=\dim V\), on \(V\) with \(s=l\). Then det on \(V\) is a polynomial \(p(s,u)\), homogeneous of degree \(n\), with \(p(0,u)=0\) for all \(u\). So every monomial of \(p\) contains \(s\), and \(p=s\,g\) with a polynomial \(g\), homogeneous of degree \(n-1\). Here \(g\neq0\), since \(\Sigma_V\ne V\). So \(\det|_V=l\,g\).

**Step 2 (\(g\) does not change sign).** On \(V\setminus H\) we have \(\det\neq0\), so \(g\ne0\). The half-spaces \(\{l>0\}\), \(\{l<0\}\) are convex, so \(g\) has constant sign on each. As \(n-1\) is even, \(g(-A)=g(A)\), so it is the same sign \(\varepsilon\). By continuity \(\varepsilon g\ge0\) on \(V\).

**Step 3 (\(\Sigma_V\) contains rank \(n-1\)).** Let \(A\) have maximal rank among the elements of the linear space \(H\), and let \(k=\operatorname{corank}A\ge1\). Lemma 1 with \(W=H\) gives
\[
y^TBx=0\quad\text{for all }B\in H,\ x\in\ker A,\ y\in\ker A^T.\tag{2}
\]
Suppose \(k\ge2\). Take a nonzero \(x\in\ker A\). The linear form \(y\mapsto y^TCx\) on the \(k\)-dimensional space \(\ker A^T\) has a nonzero zero \(y\). With (2), \(y^TBx=0\) for all \(B\in H\oplus\mathbb RC=V\), contradicting (N). So \(k=1\) and \(\operatorname{rank}A=n-1\).

**Step 4 (\(g\) is not identically zero on \(\Sigma_V\)).** Let \(A\in H\) have rank \(n-1\). By Lemma 3(ii) with \(k=1\) there are \(B\in V\), \(c\ne0\) with \(\det(A+tB)=ct+O(t^2)\). On the other hand
\[
\det(A+tB)=l(A+tB)\,g(A+tB)=t\,l(B)\,g(A)+O(t^2).
\]
So \(l(B)g(A)=c\neq0\), hence \(g(A)\ne0\). ∎

*Remark.* For \(A\in\Sigma_V\): \(g(A)\ne0\) if and only if \(\operatorname{rank}A=n-1\). Indeed, if \(\operatorname{corank}A\ge2\), Lemma 3(i) with \(B=C\) gives \(t\,g(A)+O(t^2)=O(t^2)\), so \(g(A)=0\).

## 8. Attacks on my own proofs

1. **Do the proofs prove too much?** (N) must be used.
   - \(V=\left\{\begin{pmatrix}a&b\\0&a\end{pmatrix}\right\}\) has \(\det=a^2\), contains \(E_{12}\) of corank \(1\), and is not spanned (\(\Sigma_V=\mathbb RE_{12}\)). So (b) and (c) are false without (N). Here (N) fails for \(x=e_1,y=e_2\), which span \(\ker E_{12}\) and \(\ker E_{12}^T\), exactly where Lemma 3 uses it.
   - For (e), upper triangular \(3\times3\) matrices with constant diagonal \(a\) have \(\det=a^3\), \(l=a\), \(g=a^2\). This \(g\) vanishes on \(\Sigma_V\) although \(E_{12}+E_{23}\) has rank \(2\). (N) fails for \(x=e_1,y=e_3\), and Step 4 breaks there.
   - For \(\{aI+bE_{12}\}\subset\mathbb R^{3\times3}\), \(\Sigma_V\) has only ranks \(\le1\). (N) fails, and Step 3 breaks.
2. **Parity in (a).** Even \(n\) enters only through \(\det(-A)=\det A\). For odd \(n\) (a) is false: on \(V_2\), \(\det(\pm I)=\pm1\), but \(\Sigma_{V_2}\) lies in the skew-symmetric matrices.
3. **Is Lemma 2 too strong?** Obvious candidates against it are spaces consisting of singular matrices only.
   - For skew-symmetric matrices of odd order, \(x^TSx=0\), so (N) fails with \(y=x\).
   - For spaces with a common \(p\times q\) zero block, \(p+q>k\), (N) fails on the block.
   - An independent second proof: let \(E=\{(B,x)\in W\times S^{k-1}:Bx=0\}\). As \(B\mapsto Bx\) is onto \(\mathbb R^k\) for each \(x\), \(0\) is a regular value of \((B,x)\mapsto Bx\). So \(E\) is a manifold of dimension \(\dim W+(k-1)-k=\dim W-1\). The singular elements of \(W\) are its image under the smooth projection to \(W\), which has measure zero. So \(W\) contains invertible matrices.
4. **Lemma 1 needs a linear space.** In Lemma 3 it is applied (through Lemma 2) to \(W=\{B_{22}\}\), which is linear as a linear image of \(V\). In (e) it is applied to \(\Sigma_V\), which is linear only because of the quoted fact.
5. **The case \(k=n\) (\(A=0\))** is allowed in Lemma 3; (1) then reads \(\det P\det Q\det(tB)=t^n\det(PBQ)\). For even \(n\) the corank of \(0\) is even, consistent with (c).
6. **Signs.** \(c\) in Lemma 3 may be negative, since \(\det P,\det Q\) can have any sign. Only \(c\neq0\) and the parity of \(k\) are used. In (e), \(l\) is unique up to a factor and \(g\) changes by the inverse factor, which affects none of the claims.
7. **Points on the hyperplane.** In (a) and (e) the sign on \(H\) comes from continuity, so only as \(\ge0\). No more is claimed.
8. **Is (e) vacuous?** No. \(V_2\) with odd \(n\) satisfies its hypotheses: \(\det(sI+S)=s\prod_j(s^2+\mu_j^2)\), where \(0\) and \(\pm i\mu_j\) are the eigenvalues of \(S\). Here \(l=s\) and \(g=\prod_j(s^2+\mu_j^2)\).
9. **Reading of (d).** If (d) is read only as "no such criterion works for all even \(n\) simultaneously", \(n=4\) proves it. But the setting fixes an arbitrary even \(n\ge2\), so I judge the literal claim for every even \(n\), and that fails at \(n=2\).

## 9. Computer experiments (not used in the proofs)

- **Exact rational arithmetic:** this confirmed Lemma 1 (463 values) and formula (1) (60 random cases, \(n\le6\)). It also confirmed (e) on \(PV_2Q\) for \(n=3,5\) and on an 8-dimensional octonionic space for \(n=7\): \(g\) had one sign, and \(g(A)\ne0\) exactly at rank \(n-1\).
- **Floating point:** (a) held on all 99 random sign-changing spaces tested (\(n=2,4,6\)). (b) held for \((n,k)=(4,1),(4,3),(6,1),(6,3),(6,5)\).
- **One anomaly, resolved:** an \(n=2\) entry first seemed to contradict section 6. The cause was slow convergence of my minimiser for (N). An exact criterion on 200,000 random 2-dimensional \(V\) gave no exception.

## 10. Verdicts

- **(a): RECONSTRUCTED**
- **(b): RECONSTRUCTED**
- **(c): RECONSTRUCTED**
- **(d): STATEMENT FALSE.** Counterexample \(n=2\): every \(V\subset\mathbb R^{2\times2}\) with (N) on which det does not change sign has \(\Sigma_V=\{0\}\neq V\), so none is spanned by its singular elements. A small correction repairs it: replace "even \(n\)" by "even \(n\ge4\)". The corrected statement is completely proved in section 6. The half "there are such \(V\) that are not spanned" holds for every even \(n\ge2\).
- **(e): RECONSTRUCTED** (using the fact that was allowed without proof)
