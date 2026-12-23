# BLIND.md

Statement copied on 2026-12-22, 06:12:33 UTC, before any work on it. Write-up finished on 2026-12-22, 06:35:03 UTC.

## Statement to decide (copied word for word)

Definitions. Let X be a real Banach space, x_1, ..., x_n unit vectors in X, r_1, ..., r_n independent uniform random signs and E the expectation. For 0 < gamma < 1 say that (x_i) satisfies RS(gamma) if
   E || sum_{i=1}^n a_i r_i x_i || >= gamma * sum_{i=1}^n |a_i|     for all real a_1, ..., a_n.
For beta > 0 say that a subset A of {1, ..., n} is beta-good if || sum_{i in A} a_i x_i || >= beta * sum_{i in A} |a_i| for all real (a_i)_{i in A}.

STATEMENT TO DECIDE (it may be true or false; find out which): "For every gamma in (0, 1), every integer M >= 1 and every beta > 0 there are a number N, a number n, and unit vectors x_1, ..., x_n in the real space l_infinity^N (R^N with the max norm) such that (x_i) satisfies RS(gamma), but there is no partition of {1, ..., n} into at most M sets each of which is beta-good."

## Answer

The statement is **true**, for every \(\gamma\in(0,1)\), every integer \(M\ge 1\) and every \(\beta>0\). With

\[
L=\Big\lceil \frac{M}{\beta(1-\gamma)}\Big\rceil ,\qquad d=\Big\lfloor \frac{ML}{\beta}\Big\rfloor+1 ,
\]

the construction below gives \(n=1+M+\dots+M^{d-1}\) such vectors in \(\ell_\infty^N\) with \(N=2^n\). The proof uses only the union bound, Kolmogorov's maximal inequality (a short proof is included) and the pigeonhole principle.

**Idea.** Index the vectors by the nodes of the \(M\)-ary tree with \(d\) levels, and read "go from \(s\) to its \(c\)-th child" as the announcement "\(s\) has colour \(c\)". Every node then carries announced colours for all nodes above it, and for every colouring of the tree there is one branch along which all announcements are true. The coordinates are the sign vectors \(\rho\) on the tree, and \(x_s(\rho)=\rho(s)\), except that \(x_s(\rho)\) is set to 0 if somewhere above \(s\) the signs, summed over one of the announced colour classes, have reached \(\pm L\). For a fixed node this is a rare event, and that gives RS(\(\gamma\)). Along every branch it keeps the sum of the vectors over each announced colour class at most \(L\) in norm. On the branch with true announcements this is a bound for an actual colour class, which is therefore not \(\beta\)-good.

## 1. The construction

Fix integers \(M,d,L\ge 1\) and write \([M]=\{1,\dots,M\}\).

- \(I\) is the set of all words of length \(0,1,\dots,d-1\) over the alphabet \([M]\), including the empty word \(\emptyset\). Put \(n=|I|=1+M+\dots+M^{d-1}\). The vectors are indexed by \(I\) instead of \(\{1,\dots,n\}\) (fix any bijection). For \(s\in I\) let \(|s|\) be its length, \(s_h\) its \(h\)-th letter, and \(s|_i=(s_1,\dots,s_i)\), \(0\le i\le |s|\), its prefix of length \(i\).
- \(\Omega=\{-1,1\}^I\) and \(N=|\Omega|=2^n\). The coordinates of \(\ell_\infty^N\) are indexed by \(\Omega\).
- For \(\rho\in\Omega\), \(s\in I\), \(c\in[M]\) and \(0\le i\le|s|\) let \(\displaystyle S_c(s,i;\rho)=\sum_{1\le h\le i,\ s_h=c}\rho\big(s|_{h-1}\big)\).
- \(g_s(\rho)=1\) if \(|S_c(s,i;\rho)|\le L-1\) for all \(c\in[M]\) and all \(0\le i\le |s|\); otherwise \(g_s(\rho)=0\).
- \(x_s=(x_s(\rho))_{\rho\in\Omega}\in\ell_\infty^N\) with \(x_s(\rho)=\rho(s)\,g_s(\rho)\in\{-1,0,1\}\).

Two immediate facts:

**(F1)** If \(t\) is a prefix of \(s\), then \(S_c(t,i;\rho)=S_c(s,i;\rho)\) for \(0\le i\le|t|\), because both sides involve only the letters \(s_1,\dots,s_i\) and the nodes \(s|_0,\dots,s|_{i-1}\). Hence \(g_s(\rho)=1\) implies \(g_t(\rho)=1\).

**(F2)** \(g_\emptyset(\rho)=1\) for all \(\rho\), since the only condition is \(|S_c(\emptyset,0;\rho)|=0\le L-1\).

## 2. Unit vectors and RS

**Kolmogorov's maximal inequality.** Let \(\xi_1,\dots,\xi_k\) be independent, square integrable, with mean 0, and \(S_i=\xi_1+\dots+\xi_i\). Then \(P(\max_{1\le i\le k}|S_i|\ge L)\le E S_k^2/L^2\) for \(L>0\). *Proof.* Let \(B_i\) be the event that \(i\) is the first index with \(|S_i|\ge L\). Since \(S_i1_{B_i}\) and \(S_k-S_i\) are independent and the latter has mean 0, \(E S_k^2\ge\sum_iE[S_k^2 1_{B_i}]\ge\sum_i E[(S_i^2+2S_i(S_k-S_i))1_{B_i}]=\sum_iE[S_i^21_{B_i}]\ge L^2P(\bigcup_i B_i)\). ∎

**Lemma 1.** Let \(\rho\) be uniformly distributed on \(\Omega\). For every \(s\in I\),
\[
P(g_s(\rho)=0)\le \frac{|s|}{L^2}\le\frac{d-1}{L^2}.
\]

*Proof.* Let \(k=|s|\), fix \(c\in[M]\) and let \(m_c\) be the number of \(h\le k\) with \(s_h=c\). The nodes \(s|_0,\dots,s|_{k-1}\) are distinct (they have different lengths), so the variables \(\xi_h=1_{\{s_h=c\}}\,\rho(s|_{h-1})\), \(1\le h\le k\), are independent with mean 0, and their partial sums are the numbers \(S_c(s,i;\rho)\). The variance of the full sum is \(m_c\). By Kolmogorov's inequality \(P(\max_{i\le k}|S_c(s,i;\rho)|\ge L)\le m_c/L^2\). The numbers \(S_c(s,i;\rho)\) are integers, so "not \(\le L-1\)" is the same as "\(\ge L\)" for their absolute values. The union bound over \(c\) and \(\sum_c m_c=k\) give the claim. ∎

**Lemma 2.** For all real \((a_s)_{s\in I}\),
\[
E\Big\|\sum_{s\in I}a_sr_sx_s\Big\|\ \ge\ \sum_{s\in I}|a_s|\,P(g_s=1)\ \ge\ \Big(1-\frac{d-1}{L^2}\Big)\sum_{s\in I}|a_s| .
\]

*Proof.* Let \(\sigma_s=1\) if \(a_s\ge0\) and \(\sigma_s=-1\) if \(a_s<0\). For \(r\in\Omega\) let \(\sigma r=(\sigma_sr_s)_{s\in I}\in\Omega\). The coordinate with index \(\rho=\sigma r\) of the vector \(\sum_sa_sr_sx_s\) equals
\[
\sum_s a_sr_s\,\sigma_sr_s\,g_s(\sigma r)=\sum_s|a_s|\,g_s(\sigma r),
\]
so \(\|\sum_sa_sr_sx_s\|\ge\sum_s|a_s|g_s(\sigma r)\) for every \(r\). If \(r\) is uniform on \(\Omega\), so is \(\sigma r\). Take expectations and use Lemma 1. ∎

**Unit vectors.** \(|x_s(\rho)|\le1\) always. If \((d-1)/L^2<1\), then \(P(g_s=1)>0\) by Lemma 1, so \(|x_s(\rho)|=1\) for some \(\rho\), and \(\|x_s\|=1\).

## 3. Sums along a branch

**Lemma 3.** Let \(w=(w_1,\dots,w_d)\in[M]^d\) and let \(u_j=(w_1,\dots,w_{j-1})\), \(1\le j\le d\); so \(u_1=\emptyset\), \(|u_j|=j-1\) and \(u_j\in I\). For \(c\in[M]\) let \(J_c=\{j:\ w_j=c\}\). Then
\[
\Big\|\sum_{j\in J_c}x_{u_j}\Big\|\le L .
\]

*Proof.* Fix \(c\) and a coordinate \(\rho\in\Omega\), and put \(T(i)=\sum_{j\in J_c,\ j\le i}\rho(u_j)\) for \(0\le i\le d\). If \(1\le j\le d\) and \(0\le i\le j-1\), then the first \(i\) letters of \(u_j\) are \(w_1,\dots,w_i\), and \(u_j|_{h-1}=u_h\) for \(h\le i\). Hence
\[
S_c(u_j,i;\rho)=\sum_{h\le i,\ w_h=c}\rho(u_h)=T(i)\qquad(0\le i\le j-1). \tag{1}
\]
By (F1) and (F2) the set of all \(j\in\{1,\dots,d\}\) with \(g_{u_j}(\rho)=1\) is an initial segment \(\{1,\dots,\tau\}\) with \(\tau=\tau(\rho)\ge1\). Therefore
\[
\sum_{j\in J_c}x_{u_j}(\rho)=\sum_{j\in J_c,\ j\le\tau}\rho(u_j)=T(\tau).
\]
Since \(g_{u_\tau}(\rho)=1\), (1) with \(j=\tau\), \(i=\tau-1\) gives \(|T(\tau-1)|\le L-1\). Finally \(|T(\tau)-T(\tau-1)|\le1\), so \(|T(\tau)|\le L\). This holds for every coordinate \(\rho\). ∎

## 4. No good partition

**Lemma 4.** Suppose \(L<\beta d/M\). Then \(I\) has no partition into at most \(M\) sets each of which is \(\beta\)-good.

*Proof.* Let a partition of \(I\) into at most \(M\) sets be given; after adding empty sets write it as \(I=A_1\cup\dots\cup A_M\). For \(s\in I\) let \(\chi(s)\) be the index \(c\) with \(s\in A_c\). Define \(w_1,\dots,w_d\in[M]\) recursively by
\[
w_j=\chi\big((w_1,\dots,w_{j-1})\big),\qquad j=1,\dots,d .
\]
This is possible because \((w_1,\dots,w_{j-1})\) has length \(j-1\le d-1\) and so belongs to \(I\). In the notation of Lemma 3 this says \(\chi(u_j)=w_j\) for all \(j\), that is, \(u_j\in A_c\) for every \(j\in J_c\). The sets \(J_1,\dots,J_M\) partition \(\{1,\dots,d\}\), so \(|J_c|\ge d/M\) for some \(c\). The nodes \(u_j\) are distinct because their lengths are distinct. Put \(a_s=1\) if \(s\in\{u_j:j\in J_c\}\) and \(a_s=0\) for all other \(s\in A_c\). By Lemma 3
\[
\Big\|\sum_{s\in A_c}a_sx_s\Big\|\le L<\frac{\beta d}{M}\le\beta|J_c|=\beta\sum_{s\in A_c}|a_s| ,
\]
so \(A_c\) is not \(\beta\)-good. ∎

## 5. Conclusion

**Theorem.** Let \(0<\gamma<1\), let \(M\ge1\) be an integer and \(\beta>0\). Let \(L=\lceil M/(\beta(1-\gamma))\rceil\) and \(d=\lfloor ML/\beta\rfloor+1\). Then the \(x_s\), \(s\in I\), are unit vectors in the real space \(\ell_\infty^N\), they satisfy RS(\(\gamma\)), and there is no partition of the index set into at most \(M\) sets each of which is \(\beta\)-good. So the statement is true.

*Proof.* Since \(d-1\le ML/\beta\) and \(L\ge M/(\beta(1-\gamma))\),
\[
\frac{d-1}{L^2}\le\frac{M}{\beta L}\le1-\gamma<1 .
\]
So the \(x_s\) are unit vectors, and Lemma 2 gives RS(\(\gamma\)). Since \(d>ML/\beta\), we have \(L<\beta d/M\), and Lemma 4 applies. ∎

Example: for \(\gamma=\beta=1/2\) and \(M=2\) one gets \(L=8\), \(d=33\).

Because \(\gamma<1\), \(M\) and \(\beta\) are arbitrary here, for no \(\gamma<1\) are there \(M\) and \(\beta>0\) depending only on \(\gamma\) as asked in the background question.

**Remarks (not used in the proof).**

1. *The range of \(\gamma\) is best possible.* RS(1) would force \(\|\sum a_ir_ix_i\|=\sum|a_i|\) for every choice of signs, because the norm never exceeds \(\sum|a_i|\); then the whole index set is 1-good.
2. *No conflict with Elton's theorem.* Let \(A\subset I\) be a set in which no word is a proper prefix of another one, for example a level of the tree. Given \((a_s)_{s\in A}\), average the coordinates of \(\sum_{s\in A}a_sx_s\) over all \(\rho\) with \(\rho(s)=\operatorname{sgn}a_s\) on \(A\). For \(s\in A\), \(g_s\) depends only on signs at proper prefixes of \(s\), which are not in \(A\), so the average is \(\sum_{s\in A}|a_s|P(g_s=1)\ge\gamma\sum_{s\in A}|a_s|\), and the norm is at least the average. So every level is \(\gamma\)-good: \(I\) splits into \(d\) sets that are \(\gamma\)-good, but not into \(M\) sets that are \(\beta\)-good. Elton's theorem gives a good subset of proportional size, and for \(M\ge2\) the last level is one, since it contains more than half of the vectors. What fails is a bound on the number of pieces.
3. *Exact probabilities.* \(P(g_s=1)=\prod_c p_L(m_c)\), where \(m_c\) is the number of letters \(c\) in \(s\) and \(p_L(m)\) is the probability that a simple random walk stays in \([-(L-1),L-1]\) for \(m\) steps. This is what the program below uses for large parameters.

## 6. Computer check (exact arithmetic)

The program is listed at the end of this section, followed by its complete output. It was run with Python 3.12, numpy 2.5.5, scipy 1.18.1, python-sat 1.9.dev27 and gcc, and takes about 4 minutes on 8 cores. The letters are \(0,\dots,M-1\) in the program.

1. *Lemmas 1 and 3 by full enumeration.* For five parameter triples \((M,d,L)\): \(P(g_s=1)\) for every \(s\in I\), by running through all signs at the proper prefixes of \(s\), and the norm of every branch sum with \(|J_c|\ge\lceil d/M\rceil\), by running through all \(w\) and all signs on the branch.
2. *The RS inequality by linear programming.* For a vector \(a\ge0\) with integer entries the program computes \(E\|\sum a_sr_sx_s\|\) exactly from the explicit matrix \((x_s(\rho))\), going through all \(r\) and all \(\rho\). (The sign \(\rho(s)\) of a last-level node influences no \(g_t\), so such a node contributes \(|a_s|g_s(\rho)\) to the maximum over \(\rho(s)\). This reduction is tested against the unreduced definition on 30 random integer vectors \(a\) with signs.) If \(\rho^*(r)\) is a maximising coordinate for \(r\) and \(k_s=E[r_sx_s(\rho^*(r))]\), then \(E\|\sum a'_sr_sx_s\|\ge\sum k_s|a'_s|\) for **all** real \(a'\), by the substitution \(r\to\sigma r\) of Lemma 2. The definition is invariant under permutations of the letters, so the permuted copies of each \(k\) are used too. The LP combines finitely many such vectors \(k\) with weights \(\lambda\ge0\), \(\sum\lambda=1\). The number \(\min_s\sum\lambda k_s\), computed in rational arithmetic, is a rigorous lower bound for the best RS constant of the system, and the value at one rational \(a\) is an upper bound. Lemmas 1 and 2 are not used here.
3. *All partitions for \(M=2\), \(d=5\), \(L=2\) (31 vectors).* From the explicit matrix it is checked that each of the 32 branch sets with \(|J_c|\ge3\) has a sum of norm \(\le2\). Then all \(2^{31}\) partitions into at most two classes are enumerated, and every one has a class containing one of these sets.
4. *Larger trees.* A SAT solver confirms that no colouring with \(M\) colours avoids a one-coloured branch set with \(|J_c|\ge\lceil d/M\rceil\). As a control, with \(M+1\) colours such colourings exist.
5. *The parameters of the theorem*, also for \(\gamma=0.9\) and \(\gamma=0.99\): exact value of \(\max_sP(g_s=0)\), compared with \(1-\gamma\), and the inequality \(L<\beta d/M\).

What this shows for concrete small systems:

| \(M\) | \(d\) | \(L\) | vectors | RS(\(\gamma\)) holds with | no partition into at most \(M\) \(\beta\)-good sets for |
|---|---|---|---|---|---|
| 1 | 9 | 3 | 9 | \(\gamma=0.83035\) (LP) | \(\beta>1/3\) |
| 2 | 5 | 2 | 31 | \(\gamma=0.56965\) (LP) | \(\beta>2/3\) |
| 2 | 7 | 3 | 127 | \(\gamma=9/16\) (Lemma 2, exact probabilities) | \(\beta>3/4\) |
| 2 | 9 | 3 | 511 | \(\gamma=27/64\) (Lemma 2, exact probabilities) | \(\beta>3/5\) |
| 3 | 7 | 2 | 1093 | \(\gamma=1/8\) (Lemma 2, exact probabilities) | \(\beta>2/3\) |

Program:

```python
# python3 with numpy, scipy, python-sat, and gcc.  Every verified quantity is an integer or a Fraction.
# Floats occur only in the LP solver (to guess multipliers that are then checked exactly) and as integers < 2^53.
import itertools, random, subprocess
from fractions import Fraction as Fr
from math import ceil, floor, prod
import numpy as np
from scipy.optimize import linprog
from pysat.solvers import Cadical153

def signs(k): return itertools.product((1, -1), repeat=k)

def words(M, d):                                   # the index set I, ordered by length (letters 0..M-1)
    return [w for k in range(d) for w in itertools.product(range(M), repeat=k)]

def g(s, rho, L):                                  # g_s(rho); rho is a function word -> +-1
    S = {}
    for h in range(1, len(s) + 1):
        c = s[h - 1]
        S[c] = S.get(c, 0) + rho(s[:h - 1])
        if abs(S[c]) > L - 1: return 0
    return 1

def branch_sets(M, d):                             # all (w, J_c) with J_c = {j : w_j = c}; u_j = w[:j-1]
    for w in itertools.product(range(M), repeat=d):
        for c in range(M): yield w, [j for j in range(1, d + 1) if w[j - 1] == c]

# ---- 1. all s: P(g_s=1); all w, c with |J_c| >= ceil(d/M): the norm of the branch sum (full enumeration)
print("1.  M d L | n | min P(g_s=1) | max norm of a branch sum, |J_c| >= q=ceil(d/M) | that norm / q")
for M, d, L in [(1, 9, 3), (2, 5, 2), (2, 7, 3), (2, 9, 3), (3, 7, 2)]:
    q, I, low = -(-d // M), words(M, d), 1
    for s in I:
        P = Fr(sum(g(s, lambda t: e[len(t)], L) for e in signs(len(s))), 2 ** len(s))
        assert P > 0 and 1 - P <= Fr(len(s), L * L)              # unit vector; Lemma 1
        low = min(low, P)
    top = max(abs(sum(e[j - 1] * g(w[:j - 1], lambda t: e[len(t)], L) for j in J))
              for w, J in branch_sets(M, d) if len(J) >= q for e in signs(d))
    assert top <= L                                              # Lemma 3
    print("   ", M, d, L, "|", len(I), "|", low, "|", top, "|", Fr(top, q), flush=True)

# ---- 2. min of E||sum a_s r_s x_s|| over sum|a_s|=1: LP with cutting planes, exact rational bounds
def matrix(M, d, L):                               # rows = signs at the m inner nodes (length < d-1)
    I = words(M, d); m = sum(len(s) < d - 1 for s in I); pos = {s: k for k, s in enumerate(I)}
    R = np.array(list(signs(m)))
    G = np.array([[g(s, lambda t: r[pos[t]], L) for s in I] for r in R])
    return I, pos, m, R, G                         # column s is R*G if s is inner, (free sign)*G if s is a leaf

def mean_norm(a, m, R, G):                         # integers a>=0: 2^m E||sum a_s r_s x_s|| and 2^m * cut
    X, leaf = (R * G[:, :m]).astype(float), (G[:, m:] @ a[m:]).astype(float)
    tot, cut = 0, np.zeros(len(a), dtype=np.int64)
    for i in range(0, len(R), 512):
        r = R[i:i + 512]; V = (r * a[:m]) @ X.T + leaf; j = V.argmax(1)
        tot += int(V.max(1).sum()); cut[:m] += (r * R[j] * G[j, :m]).sum(0); cut[m:] += G[j, m:].sum(0)
    return tot, cut

def rs_constant(M, d, L, tol):
    I, pos, m, R, G = matrix(M, d, L); n = len(I)
    perms = [[pos[tuple(p[c] for c in s)] for s in I] for p in itertools.permutations(range(M))]
    a, cuts, ub, best = np.full(n, 1000), [], Fr(2), None
    while True:
        tot, cut = mean_norm(a, m, R, G); val = Fr(tot, 2 ** m * int(a.sum()))
        if val < ub: ub, best = val, a / a.sum()
        cuts += [cut[p] for p in perms]; K = len(cuts)           # E||sum a r x|| >= sum cut_s|a_s| / 2^m, all a
        lp = linprog(np.r_[np.zeros(n), 1], A_ub=np.c_[np.array(cuts) / 2 ** m, -np.ones(K)], b_ub=np.zeros(K),
                     A_eq=[np.r_[np.ones(n), 0]], b_eq=[1], bounds=[(0, None)] * n + [(None, None)])
        if float(ub) - lp.fun < tol: break
        x = sum(np.maximum(lp.x[:n], 0)[p] for p in perms) / len(perms)
        a = np.rint((x + best * (K // len(perms) % 2)) * 2 ** 22).astype(np.int64)
    lam = [Fr(round(max(-y, 0) * 10 ** 9), 10 ** 9) for y in lp.ineqlin.marginals]
    lb = min(sum(l * int(c[s]) for l, c in zip(lam, cuts) if l) for s in range(n)) / sum(lam) / 2 ** m
    return lb, ub                                                # exact: lb <= best RS constant <= ub

def unreduced(a, M, d, L):                         # E||sum a_s r_s x_s|| over all 2^n signs and all 2^n rows
    I = words(M, d); pos = {s: k for k, s in enumerate(I)}; E = np.array(list(signs(len(I))))
    X = np.array([[e[pos[s]] * g(s, lambda t: e[pos[t]], L) for s in I] for e in E])
    return Fr(int(np.abs((E * a) @ X.T).max(1).sum()), len(E))

random.seed(0)
for M, d, L in [(1, 6, 2), (1, 7, 3), (2, 3, 2)]:
    I, pos, m, R, G = matrix(M, d, L)
    for _ in range(10):
        a = np.array([random.randint(-9, 9) for s in I])
        assert unreduced(a, M, d, L) == Fr(mean_norm(abs(a), m, R, G)[0], 2 ** m)
print("2.  M d L | interval containing the best RS constant (exact bounds, rounded outwards)")
for M, d, L in [(1, 5, 2), (1, 9, 3), (2, 3, 2), (2, 4, 2), (2, 5, 2)]:
    lb, ub = rs_constant(M, d, L, 2e-4)
    print("   ", M, d, L, "| [%.5f, %.5f]" % (floor(lb * 10 ** 5) / 10 ** 5, ceil(ub * 10 ** 5) / 10 ** 5), flush=True)

# ---- 3. M=2, d=5, L=2 (31 vectors): all 2^31 partitions into at most two classes
I, pos, m, R, G = matrix(2, 5, 2)
masks = set()
for w, J in branch_sets(2, 5):
    if len(J) >= 3:
        k = [pos[w[:j - 1]] for j in J]; inner = [i for i in k if i < m]; leaf = [i for i in k if i >= m]
        assert (abs((R[:, inner] * G[:, inner]).sum(1)) + G[:, leaf].sum(1)).max() <= 2     # norm of the sum <= 2
        masks.add(sum(1 << i for i in k))
open("b.c", "w").write(r'''#include <stdio.h>
int main(void){int n,k; unsigned long b[999],bad=0; scanf("%d %d",&n,&k); for(int i=0;i<k;i++) scanf("%lu",b+i);
#pragma omp parallel for reduction(+:bad)
for(unsigned long A=0;A<(1UL<<n);A++){int hit=0; for(int i=0;i<k&&!hit;i++) hit=!(b[i]&A)||!(b[i]&~A); bad+=!hit;}
printf("%lu partitions, %lu of them without a class containing a listed set",1UL<<n,bad);}''')
subprocess.check_call("gcc -O3 -fopenmp -w b.c -o b", shell=True)
print("3. ", len(masks), "listed sets;", subprocess.run("./b", input=" ".join(map(str, [len(I), len(masks), *masks])),
      text=True, capture_output=True).stdout, flush=True)

# ---- 4. SAT: is there a colouring with no class containing a branch set {u_j : j in J_c}, |J_c| >= ceil(d/M)?
def colourable(M, d, colours):
    I = words(M, d); v = {(s, e): i * colours + e + 1 for i, s in enumerate(I) for e in range(colours)}
    sat = Cadical153()
    for s in I: sat.add_clause([v[s, e] for e in range(colours)])
    for w, J in branch_sets(M, d):
        if len(J) >= -(-d // M):
            for e in range(colours): sat.add_clause([-v[w[:j - 1], e] for j in J])
    return sat.solve()
for M, d in [(2, 5), (2, 7), (2, 9), (3, 7), (3, 10), (4, 9)]:
    print("4.  M d", M, d, "| n =", len(words(M, d)), "| exists with M colours:", colourable(M, d, M),
          "| with M+1 colours:", colourable(M, d, M + 1), flush=True)

# ---- 5. the parameters of the theorem: exact max_s P(g_s=0) (P depends only on the letter counts of s)
def counts(L, k):                                  # number of +-1 walks of length 0..k that stay in [-(L-1), L-1]
    cur, out = {0: 1}, [1]
    for _ in range(k):
        new = {}
        for x, y in cur.items():
            for z in (x - 1, x + 1):
                if abs(z) < L: new[z] = new.get(z, 0) + y
        cur = new; out.append(sum(cur.values()))
    return out
def splits(t, M): return [(t,)] if M == 1 else [(i,) + r for i in range(t + 1) for r in splits(t - i, M - 1)]
print("5.  gamma M beta | L d | max P(g_s=0) | <= 1-gamma | L < beta d/M")
for gam, M, bet in [("1/2", 1, "1/2"), ("1/2", 2, "1/2"), ("9/10", 2, "1/2"), ("99/100", 2, "1/2"),
                    ("1/2", 3, "1/3"), ("9/10", 2, "1/10")]:
    gam, bet = Fr(gam), Fr(bet); L = ceil(M / (bet * (1 - gam))); d = floor(M * L / bet) + 1; cnt = counts(L, d - 1)
    fail = 1 - Fr(min(prod(cnt[i] for i in t) for t in splits(d - 1, M)), 2 ** (d - 1))
    print("   ", gam, M, bet, "|", L, d, "| %.3g" % fail, "|", fail <= 1 - gam, "|", L < bet * d / M, flush=True)
```

Output:

```text
1.  M d L | n | min P(g_s=1) | max norm of a branch sum, |J_c| >= q=ceil(d/M) | that norm / q
    1 9 3 | 9 | 27/64 | 3 | 1/3
    2 5 2 | 31 | 1/4 | 2 | 2/3
    2 7 3 | 127 | 9/16 | 3 | 3/4
    2 9 3 | 511 | 27/64 | 3 | 3/5
    3 7 2 | 1093 | 1/8 | 2 | 2/3
2.  M d L | interval containing the best RS constant (exact bounds, rounded outwards)
    1 5 2 | [0.66666, 0.66667]
    1 9 3 | [0.83035, 0.83036]
    2 3 2 | [0.74999, 0.75000]
    2 4 2 | [0.66666, 0.66667]
    2 5 2 | [0.56965, 0.56985]
3.  32 listed sets; 2147483648 partitions, 0 of them without a class containing a listed set
4.  M d 2 5 | n = 31 | exists with M colours: False | with M+1 colours: True
4.  M d 2 7 | n = 127 | exists with M colours: False | with M+1 colours: True
4.  M d 2 9 | n = 511 | exists with M colours: False | with M+1 colours: True
4.  M d 3 7 | n = 1093 | exists with M colours: False | with M+1 colours: True
4.  M d 3 10 | n = 29524 | exists with M colours: False | with M+1 colours: True
4.  M d 4 9 | n = 87381 | exists with M colours: False | with M+1 colours: True
5.  gamma M beta | L d | max P(g_s=0) | <= 1-gamma | L < beta d/M
    1/2 1 1/2 | 4 9 | 0.359 | True | True
    1/2 2 1/2 | 8 33 | 0.325 | True | True
    9/10 2 1/2 | 40 161 | 0.00308 | True | True
    99/100 2 1/2 | 400 1601 | 1.85e-23 | True | True
    1/2 3 1/3 | 18 163 | 0.317 | True | True
    9/10 2 1/10 | 200 4001 | 0.00313 | True | True
```

## 7. Second reading as a hostile referee

- *Is RS proved for the given \(\gamma\), not only for small \(\gamma\)?* Yes. The loss is \((d-1)/L^2\le1-\gamma\), and \(\gamma\) enters only through the choice of \(L\).
- *May the coordinate in Lemma 2 depend on \(r\) and on \(a\)?* Yes. The norm is a maximum over all coordinates, and \(\sigma r\) is one of them. The signs of \(a\) are absorbed by \(\sigma\), so all real \(a\) are covered.
- *Is there a hidden dependence in Lemma 1?* The word \(s\) is fixed there, so its letters are constants. Only the signs at the distinct nodes \(s|_0,\dots,s|_{k-1}\) are random. If \(m_c=0\), then \(S_c\equiv0\) and the bound \(0\) is correct because \(L\ge1\).
- *Does the adversary know the system when he chooses the partition?* He may. Lemma 3 holds for every \(w\) and every \(\rho\), and Lemma 4 finds \(w\) after the partition is given.
- *Off-by-one errors.* The node \(u_\tau\) is the last one with \(g=1\), and \(g_{u_\tau}\) controls the sums only up to step \(\tau-1\), since a node does not know its own colour. So the sum can reach \(L\) but not exceed it. This is why the threshold in the definition is \(L-1\) and the bound in Lemma 3 is \(L\). The recursion in Lemma 4 uses only words of length at most \(d-1\).
- *Strictness and degenerate cases.* \(L<\beta d/M\) is strict because \(\lfloor x\rfloor+1>x\). No assumption \(\beta\le1\) is needed: for large \(\beta\) one may get \(d=1\), \(I=\{\emptyset\}\), one unit vector, and all lemmas remain valid. Empty classes and fewer than \(M\) classes are covered. For \(M=1\) the tree is a single path of \(d\) nodes.
- *Finite dimension.* \(n\) and \(N=2^n\) are finite.
- *Correction made in this pass.* My first choice of parameters, \(d=\lfloor(1-\gamma)L^2\rfloor\) with \(L\ge2M/(\beta(1-\gamma))\), was justified only for \(\beta\le1\) and needed an extra reduction. The present choice works for all \(\beta>0\).

No gap was found.

The repository, git and web searches were not used. The only downloads were Python packages (numpy, scipy, python-sat) and the apt package index.

## Verdict

VERDICT: RECONSTRUCTED

(The statement is true for every \(\gamma\in(0,1)\), every \(M\ge1\) and every \(\beta>0\), with a complete proof.)