# P305, reader B: report on arXiv:2605.28781, Theorem 6.2

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of two independent reports on Theorem 6.2 of the preprint "The sum-product conjecture is false for real numbers" (T. F. Bloom, W. Sawin, C. Schildkraut, D. Zhelezov). The summary is in [P305.md](../P305.md). No human has checked it. sha256 of the original report: 1d39aa08794ae29f93c9b071611458fb6e03818ccd69c2c4be55ffb14ed95d07.*

31 December 2026. Independent reading; the report of the other reader was not consulted.

## 1. Question as stated

J. Bourgain, *On toral eigenfunctions and the random wave model*, arXiv:1303.2881v1, Section 4 (TeX source read).
After (4.7), \(a_1g_1+\cdots+a_\ell g_\ell=1\) "with \(g_1,\dots,g_\ell\) taken in a multiplicative group \(G\) over \(\mathbb C\)
of \(\mathbb Q\)-rank \(r\)", and the bound \(\exp(c(\ell)(r+1))\) of Evertse, Schlickewei and Schmidt, Remark 1 says:

> "It has been suggested that the true upper bound for the number of non-degenerate solutions of (4.7) may be subexponential
> in the rank, possibly bounded by \(\exp(c(\ell)r^{\beta(\ell)})\) for some \(\beta(\ell)<1\) (4.11). If this were true,
> \(I(\gamma,B)\) would hold with any \(\gamma>\frac13\), for all sufficiently large \(E\)."

Quantifiers: for **every** \(\ell\) there should be \(c(\ell)\) and \(\beta(\ell)<1\) such that the bound holds for **all** groups
\(G\subset\mathbb C^\times\) and all coefficients. Reasons: (4.7) has no restriction on \(\ell\) or \(G\); \(c,\beta\) are functions of
\(\ell\); and \(I(\gamma,B)\) concerns all relations of length \(2<\ell\le B\), with \(B\to\infty\) in Proposition 1. The likely origin is the
introduction of Evertse–Schlickewei–Schmidt (Ann. of Math. 155 (2002)): "It has been conjectured that the correct order of magnitude
in \(r\) should be of the shape \(\exp(c(n)(r/\log r)^{n/(n+1)})\) or even \(\exp(c(n)r^{n/(n+1)})\)", for the maximum over all groups of
rank \(r\) in characteristic 0. (Read \(r\ge1\): for \(r=0\) sixth roots of unity already violate the literal (4.11).)

## 2. Source and theorem (verbatim)

T. F. Bloom, W. Sawin, C. Schildkraut, D. Zhelezov, *The sum-product conjecture is false for real numbers*, arXiv:2605.28781v1,
27 May 2026, Section 6:

> **Theorem 6.2.** There is an absolute constant \(C>0\) such that the following holds. Let \(k\ge C\) be any integer. There exist
> infinitely many \(d\ge2\) and multiplicative groups \(\Gamma\le\mathbb R^\times\) of rank \(\le d\) such that there are at least
> \(\exp((C^{-1}k\log k)d)\) many non-degenerate solutions to (6.1).

Here (6.1) is \(x_1+\cdots+x_k=1\), \(x_i\in\Gamma\); non-degenerate means \(\sum_{i\in I}x_i\ne0\) for every non-empty \(I\).

## 3. Match

- Same objects: \(\Gamma\le\mathbb R^\times\le\mathbb C^\times\), same rank, same non-degeneracy; all coefficients are 1, a special case of
  (4.7). For any other fixed non-zero coefficients replace \(\Gamma\) by \(\langle\Gamma,a_1,\dots,a_k\rangle\) and \(x_i\) by \(x_i/a_i\): same
  number of solutions, rank at most \(d+k\).
- Theorem 6.2 refutes (4.11) for each single \(\ell\ge C\), for every \(\beta(\ell)<1\) and every \(c(\ell)\). It even excludes every bound
  \(\exp(o(r))\). So the suggestion as quoted (for all \(\ell\)) is false.
- **Not covered:** (a) \(2\le\ell<C\), in particular \(\ell=2,3\); (b) \(G\subset\mathbb Q^\times\), or \(G\) in number fields of bounded degree.
  The examples live in fields of degree \(d\to\infty\) comparable with the rank; the authors stress this themselves after Theorem 6.1.
- **Bourgain's application needs only case (b).** In Lemma 5 one divides \(\xi_1+\cdots+\xi_\ell=0\) by \(-\xi_\ell\) and gets \(\ell-1\)
  variables in a subgroup of \(\mathbb Q(i)^\times\) of rank at most \(2r\), \(r\) the number of primes dividing \(E\). Since
  \(|\mathcal E_E|=4\prod(e_\alpha+1)\ge2^{r+2}\), a bound \(\exp(o(r))\) in \(\mathbb Q(i)^\times\) for every number of variables would already give
  \(I(\gamma,B)\), \(\gamma>\frac13\). This consequence is neither proved nor refuted by Theorem 6.2.
- One sentence for a careful entry: *the suggested bound is false for every sufficiently large number \(\ell\) of variables (groups in
  number fields of growing degree); it is open for small \(\ell\) and for groups in a fixed number field, the case used by Bourgain.*

## 4. Inputs and their status

Martinet's towers (Theorem 3.2; class field theory and Golod–Shafarevich), Hecke's formula for \(\zeta_K\), Dirichlet's unit theorem,
Hensley's bound for central sections of a cube. All classical and unconditional; no conjecture, no unpublished input.

## 5. Proof check

Notation: \(M\ge1\) with \(\Delta_K\le M^d\); \(A_+\) = set of units \(u\) of \(K\) with \(|\log|\sigma_i(u)||\le Y\) for all \(i\) and \(\sigma_1(u)>0\).

1. **Fields (Theorem 3.2). OK.** Seen in an open source: Hajir–Maire–Ramakrishna, arXiv:1901.04354, §3.3.3, an infinite totally real tower
   with root discriminant \(<857.567\) (their table: Martinet 1978, 1058.565). Independent check: \(k=\mathbb Q(\sqrt D)\),
   \(D=5\cdot13\cdot17\cdot29\cdot37\cdot41\cdot53\). The field \(\mathbb Q(\sqrt5,\sqrt{13},\dots,\sqrt{53})\) is totally real and unramified over \(k\)
   with group \((\mathbb Z/2)^6\), so the 2-class group of \(k\) has rank \(\delta\ge6\). If the maximal everywhere unramified 2-extension of \(k\)
   were finite, its group would have more than \(\delta^2/4\) relations (Golod–Shafarevich) and at most \(\delta+2\) (Shafarevich),
   but \(\delta^2/4\ge\delta+2\) for \(\delta\ge6\). So there are layers of all degrees \(2^m\), totally real, with root discriminant \(\sqrt D<50759\).
2. **Regulator (Lemma 3.1). OK.** Hecke's integral representation gives, for \(s>1\),
   \(2^{d-1}h_KR_K/(s(s-1))\le(\Delta_K^{1/2}\pi^{-d/2})^s\Gamma(s/2)^d\zeta_K(s)\) (the residue at 1 is \(2^{d-1}h_KR_K\), the remaining integral is
   positive). With \(s=2\), \(\zeta_K(2)\le(\pi^2/6)^d\): \(R_K\le4(\pi/12)^d\Delta_K\), and \(4(\pi/12)^2<0.28\), so \(R_K\le\Delta_K\) for \(d\ge2\).
3. **Unit lattice. OK.** Rank \(d-1\) in \(H=\{\sum x_i=0\}\), kernel \(\pm1\), covolume \(\sqrt d\,R_K\) (all \(d\) maximal minors are \(\pm R_K\)).
4. **Section of the cube, lower bound in (3.1). OK**, with a short proof: the \((d-1)\)-volume of \(H\cap[-\frac12,\frac12]^d\) is \(f(0)\), where
   \(f\) is the density of \(d^{-1/2}\sum U_i\), \(U_i\) uniform on \([-\frac12,\frac12]\). \(f\) is even and log-concave, so \(f(0)=\max f\); the variance is
   \(\frac1{12}\), and a density bounded by \(m\) has variance at least \(\frac1{12m^2}\). Hence \(f(0)\ge1\).
5. **Units in a box from below (Lemma 3.5). OK.** Averaging over translates gives a translate of \(\{x\in H:\|x\|_\infty\le Y/2\}\) with at least
   \(Y^{d-1}/(\sqrt d\,R_K)\) lattice points; their differences with one of them lie in the box of size \(Y\).
6. **Positive units. OK.** \(u\mapsto-u\) exchanges the two halves, so \(|A_+|\ge Y^{d-1}d^{-1/2}M^{-d}\).
7. **Sumset. OK.** Elements of \(kA_+\) are algebraic integers with all conjugates at most \(ke^Y\) in absolute value. Two different ones
   differ by at least 1 in some conjugate (norm \(\ge1\)), so \(|kA_+|\le(2ke^Y+1)^d\le(3ke^Y)^d\).
8. **Pigeonhole. OK.** Some \(x\in kA_+\) has at least \(|A_+|^k/|kA_+|\) ordered representations \(x=a_1+\cdots+a_k\); different ones give
   different \((a_i/x)_i\). Passing to unordered solutions costs at most a factor \(k!\).
9. **Rank. OK.** \(\Gamma=\langle\mathcal O_K^\times,x\rangle\) has rank \(d-1\) or \(d\).
10. **Non-degeneracy. OK.** \(x>0\) and all \(a_i/x>0\), so no subsum vanishes.
11. **Choice \(Y=k\), constants. OK.** The number \(N\) of solutions satisfies
    \(\log N\ge dk\,[\log k-\log M-1-\tfrac{\log 3k}{k}]-k\log k-\tfrac k2\log d\). For \(k\ge45M^2\) and \(d\ge5\) this is at least
    \(\tfrac14(k\log k)d\), so \(C=\max(4,45M^2)\) is admissible. For exponential growth alone less is enough: with \(M=857.567\) and the sharper
    bound in step 2 the coefficient of \(d\) is positive for every \(k\ge618\) (not optimized).
12. **Comparison with (4.11). OK.** If (4.11) held for \(\ell=k\), then \(\tfrac1C(k\log k)\,d\le c(k)\max(1,d^{\beta(k)})\) for infinitely many \(d\),
    which is false. That the rank may be smaller than \(d\) is harmless: it only strengthens the example, and here it is at least \(d-1\).
    Reader's addition: with the degrees \(2^m\) of step 1, and rational primes adjoined to reach rank exactly \(r\), the bound
    \(\exp(c_kr)\), \(c_k>0\), holds for **all** large \(r\), not only along a sequence.

No GAP and no ERROR. Slips that do not touch Theorem 6.2:
- Theorem 1.5 (introduction) claims \((Ck)^{kd}\) solutions with \(C>1\). The proof gives \((ck)^{kd}\) with a small \(c<1\); it should probably read
  \((k/C)^{kd}\). Cite Theorem 6.2, not Theorem 1.5.
- The value 857.57 in Section 5 is attributed to another paper of the same three authors; it is in arXiv:1901.04354, §3.3.3.
- Lemma 3.4 and the upper bound in Lemma 3.5 are not needed for Theorem 6.2. Theorem 6.3 is not needed either and was not checked.

*Small test (proves nothing).* \(\mathbb Q(\cos\frac{2\pi}7)\), \(d=3\), \(Y=3\), sums computed exactly: \(|A_+|=49\), \(|4A_+|=13100\), and some \(x\) has 5236 ordered
representations as a sum of four elements, against the guaranteed \(49^4/13100\approx440\).

## 6. Source status

- **Versions.** arXiv listing on 31 December 2026: only v1; no journal reference, erratum or withdrawal. A web search found no dispute. It is an
  unrefereed preprint of four human authors who take responsibility for a complete written proof.
- **AI use, in the authors' words:** "GPT-5.5 Pro was used as a sounding board in the early stages of the development of this proof, but the final
  proof, including all the main ideas, was almost entirely human-generated (the exception being the suggestion of Lemma 3.4 [...]). Everything in
  this paper was written by the authors."
- **Formal check of ingredients.** The Lean project `mathlib-initiative/sum_product` proves Theorem 1.1 with Theorem 3.2 as an explicit hypothesis;
  by its README it contains Lemma 3.1, (3.1) and the two lattice point counts (steps 2, 4, 5, 7). Section 6 is not formalized. Its review is
  "self-assessed; agent-audited". Not rebuilt here.
- **Claim for \(\ell\ge4\)** (GitHub `spiderduckpig/four-term-unit-equations`, 16 December 2026; statement read, not rebuilt). The Lean theorem says that
  for all \(n\ge4\) and \(r\ge2^{631}\) there is a finitely generated group \(\Gamma\subset(\overline{\mathbb Q}^\times)^n\) of rank exactly \(r\) containing more
  than \(2^{r/2^{308}}\) solutions of \(x_1+\cdots+x_n=1\) without vanishing subsums; the coordinates generate a group of rank at most \(nr\), so this would
  refute (4.11) for every \(\ell\ge4\) and leave only \(\ell=2,3\). The only recorded check is a successful automatic run (build, comparison of
  statements, axiom audit) started by the author; the project calls itself "self-assessed", claims no independent human review, and has no entry
  in the Palomar registry.
- **Claim for bounded degree** (D. Goel, Hexagon 2612.01634v1, 13 December 2026, Theorem 1.1; authorship "mixed", human understanding "some"): at most
  \(C(n,d,\varepsilon)\exp(\varepsilon r)\) solutions if \([K:\mathbb Q]\le d\). It is conditional on an unrefereed "effective truncated Vojta inequality". If
  correct, it would give the consequence Bourgain wanted, but not the power saving (4.11). Not checked here.

## 7. Verdict

**CONFIRMED-SOLVED, in the negative**, for the suggestion as quoted (all \(\ell\), all groups over \(\mathbb C\)). Theorem 6.2 is correct; its proof is
complete and was checked in full, with no gap. The entry must say that the refutation is for \(\ell\ge C\) only, and that small \(\ell\) and groups in
a fixed number field remain open.

## 8. Suggested catalog text

*Solution column.* No, for every sufficiently large number of variables: T. F. Bloom, W. Sawin, C. Schildkraut, D. Zhelezov, arXiv:2605.28781v1
(27 May 2026), Theorem 6.2 (claimed, preprint; proof checked by this project). Open for few variables and for groups in a fixed number field.

*Previous results (LaTeX).*

```latex
Bloom, Sawin, Schildkraut and Zhelezov (arXiv:2605.28781v1, 27 May 2026, Theorem 6.2) proved that there is an absolute constant $C$ such
that for every $\ell\ge C$ there are groups $G\subset\mathbb{R}^{\times}$ of arbitrarily large rank $r$ for which $g_1+\cdots+g_\ell=1$ has at
least $\exp(C^{-1}(\ell\log\ell)\,r)$ non-degenerate solutions. Hence (4.11) fails for every $\ell\ge C$, whatever $\beta(\ell)<1$ is, and the
linear dependence on $r$ in the bound of Evertse, Schlickewei and Schmidt is optimal for these $\ell$. The groups lie in totally real number
fields whose degree grows with $r$. The question remains open for small $\ell$, in particular $\ell=2,3$, and for groups in $\mathbb{Q}^{\times}$ or
in number fields of bounded degree; Bourgain's application uses only subgroups of $\mathbb{Q}(i)^{\times}$ and is not affected.
```
