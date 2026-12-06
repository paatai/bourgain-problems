# sidon-union: DEEP STATUS

Target paper: J. Bourgain, M. Lewko, "Sidonicity and variants of Kaczmarz's problem",
Ann. Inst. Fourier (Grenoble) 67 (2017), no. 3, 1321-1352, DOI 10.5802/aif.3111, arXiv:1504.05290 (v3).
Role: DEEP STATUS worker (BOURGAIN72). Written 2026-12-05, 12:18-13:30 PT. Prior check: catalog/status_early.md, entries E2-*.
Full texts used (in /agent/work, not committed): arXiv TeX `arxiv/txt/1504.05290v3.txt`; published PDF
`sidon_union/aif3111.{pdf,txt}`; Pisier `status_early/{1602.02430,1704.02969,1607.01053}.txt`, `status_early/pisier_rafa2018.txt`;
Lewko `status_early/2606.06669.txt`; Talagrand 2021 `sidon_union/talagrand_ulb2.txt`; Astashkin 2017 (Russian original)
`sidon_union/astashkin2017_rus.txt`; Sales thesis 2023 `sidon_union/sales_thesis_2023_pisier_type_problems.txt`.

Tags used below: [LIT] = proved in the cited literature; [WORKER-CLAIM] = my own argument, elementary, NOT yet audited
(protocol: nothing is PROVED until audit + blind reconstruction); [HEURISTIC]; [CONJECTURE].

---------------------------------------------------------------------------------------------------------------------

## 0. Bottom line

| ID | BL label (published number) | Status in literature (Dec 2026) | Worker remark |
|---|---|---|---|
| E2-Decomp | pro:Decomp (Problem 10.4) | STILL OPEN | Counterexample via Pisier's route within 40 h: unlikely (rough guess <= 10%). Finite target in Sec. 7. |
| E2-StrongElton | pro:StrongElton (Problem 10.5) | STILL OPEN | A positive answer implies a positive answer to 10.4, so a 10.4 counterexample refutes 10.5 too. 10.5 is the "easier to refute" of the two. |
| E2-Ave | pro:Ave (Problem 10.3) | STILL OPEN in literature (no published answer found) | **[WORKER-CLAIM] The literal statement is FALSE**, by an elementary independent-copies argument (Sec. 6.1). The reverse of (1.5) needs a constant >= c sqrt(log n). AUDIT FIRST. An l1-level variant (V1, Sec. 6.1) survives and is open. |
| E2-proportion | pro:proportion (Problem 10.1) | STILL OPEN | [WORKER-CLAIM] Any admissible gamma must satisfy gamma(eps) <= eps/(1-eps) + o(1) (Pisier's walk). |
| E2-2f | pro:2f (Problem 10.2) | SOLVED | Pisier, MRL 24 (2017), Thm 1.1 (two-fold); 3- and 4-fold via Pisier's Remark 1.17. Explicit constant: Talagrand 2021, Thm 19.4.4. |
| E2-NoteRS | "Note added": does Rademacher-Sidon imply 2- or 3-fold tensor Sidon? | STILL OPEN | Pisier MRL Remark 2.8; survey Remark 10.5; RAFA 2018 slides. No later progress found. |
| context | Pisier's conjecture for characters; Bourgain's (Z/4Z)^I question | (Z/4Z)^I and all bounded torsion: SOLVED by Lewko, arXiv:2606.06669 (Jun 2026 preprint). Gamma = Z: STILL OPEN. | Lewko 2026 does not address general OS. |

---------------------------------------------------------------------------------------------------------------------

## 1. Source and verbatim statements

Location: Section 10 ("Some related problems"), arXiv v3 TeX lines 604-626. Published version: Sec. 10, pp. 1348-1349.
Problems 10.1-10.5 = pro:proportion, pro:2f, pro:Ave, pro:Decomp, pro:StrongElton. I checked the published PDF text
(aif3111.txt lines 1700-1746): wording identical up to typesetting; inequality \eqref{eq:radMaj} is numbered (1.5) and
thm:RadMajor is Theorem 1.9.

- pro:proportion (Problem 10.1): "Does there exists a constant $\gamma := \gamma(M,C,\epsilon)$ such that for any OS of size $n$, uniformly bounded by $M$, and satisfying the $\psi_2(C)$ condition, there exists a subset $A \subseteq [n]$ with $|A| \geq (1-\epsilon) n$ such that $$|| \sum_{j \in A} a_j \phi_j ||_{L^{\infty}} \geq \gamma \sum_{j \in A}|a_j|?$$"
- pro:2f (Problem 10.2): "Is the two, three, or four-fold tensor of a uniformly bounded $\psi_2(C)$ orthonormal system Sidon?"
- pro:Ave (Problem 10.3): "Are all orthonormal $\psi_2(C)$ averages equivalent? In other words, if $\phi_1,\phi_2,\ldots,\phi_n$ are uniformly bounded, orthonormal and $\psi_2(C)$ can the inequality \eqref{eq:radMaj} be reversed?"
- pro:Decomp (Problem 10.4): "Is a uniformly bounded $\psi_2(C)$ OS a finite union of Sidon systems?"
- pro:StrongElton (Problem 10.5): "Let $x_1,x_2,\ldots,x_n$ be a set of unit vectors in a Banach space $X$. Assume that $$ \gamma \sum_{i=1}^{n}|\lambda_i| \leq \int \left|\left| \sum_{i=1}^{n} \lambda_i r_i(\omega) x_i \right|\right|d\omega $$ for all scalar sequences $\{\lambda_i\}$ and $\gamma>0$. Does there exists a $M:=M(\gamma)$ and $\beta:=\beta(\gamma)>0$ such that $\{1,2,\ldots,n\}$ may be partitioned into $M$ sets $\{A_j\}_{j=1}^M$ such that $$\beta \sum_{i \in A_j}|\lambda_i| \leq \left|\left| \sum_{i\in A_j} \lambda_i x_i \right|\right|?$$"
- Note added (line 626): "\textbf{Note added:} G. Pisier has recently proven that the two-fold tensor of a $\psi_2(C)$ orthonormal system is Sidon providing an affirmative solution to Problem \ref{pro:2f}. See \cite{PisierNew}. In addition, Pisier has shown that that weaker hypothesis of Rademacher-Sidonicty implies that the four-fold tensor is Sidon. This raises the problem of deciding if Rademacher-Sidonicty implies that the three or two-fold tensor is Sidon. This would follow from an affirmative answer to Problem \ref{pro:Ave}."
- eq:radMaj = (1.5), from thm:RadMajor (lines 126-131): "Let $\phi_1,\phi_2,\ldots,\phi_n$ be a $\psi_2(C)$ system, uniformly bounded by $M$ and let $x_1,x_2,\ldots,x_n$ be vectors in a normed space $X$. Then \begin{equation}\label{eq:radMaj} \int || \sum_{j=1}^{n} \phi_j(\omega) x_j || d\omega \lesssim C M \int || \sum_{j=1}^{n} r_j(\omega) x_j || d\omega. \end{equation}"

---------------------------------------------------------------------------------------------------------------------

## 2. Exact definitions and normalizations

Let $(\Omega,\mu)$ be a probability space. An OS is $(\phi_j)\subset L^2(\mu)$ orthonormal, complex-valued unless stated
otherwise. Uniformly bounded by $M$ means $\|\phi_j\|_\infty\le M$. All sups below are essential sups.

- **Sidon** (BL eq:Sidon, lines 50-53): "A uniformly bounded OS is said to be Sidon with constant $\gamma$ if for all complex numbers $\{a_j\}$ one has $\sup_{x \in \Omega}| \sum_{j\in \mathbb{N}} a_j \phi_j(x)| \geq \gamma \sum_{j\in \mathbb{N}} |a_j|.$" Pisier's convention (JFAA eq. (1)) is $\sum|x_n|\le C\|\sum x_n\phi_n\|_\infty$; the smallest $C$ is "the Sidon constant" ($C=1/\gamma$). For a set $B$ of indices write $\gamma(B)=\inf_{a\neq0,\ \mathrm{supp}\,a\subseteq B}\|\sum a_j\phi_j\|_\infty/|a|_1$. Note $B'\subseteq B\Rightarrow\gamma(B')\ge\gamma(B)$ (hereditary). For real-valued systems the real-coefficient and complex-coefficient constants differ by at most a factor 2.
- **Rademacher-Sidon** (BL eq:RandSidon): $\int\sup_x|\sum_j r_j(\omega)a_j\phi_j(x)|\,d\omega\ge\tilde\gamma\sum|a_j|$. Pisier calls the Gaussian version **randomly Sidon**: $\sum|x_n|\le C\,\mathbb E\|\sum g_nx_n\phi_n\|_\infty$. For uniformly bounded systems the two are equivalent. Rademacher implies Gaussian by the contraction principle. Gaussian implies Rademacher by BL Prop. prop:main applied to the Gaussian $\psi_2$ system with $X=L^\infty$, $x_j=\phi_j/M$.
- **$\psi_2(C)$** (BL lines 73-76): $\|\sum_ja_j\phi_j\|_{\psi_2}\le C(\sum|a_j|^2)^{1/2}$ with $\psi_2(x)=e^{|x|^2}-1$. Up to constants this is equivalent to Rudin's $\|\sum a_j\phi_j\|_p\le C'\sqrt p\,|a|_2$. Pisier's "$\beta$-subgaussian", $\int e^{|\sum x_n\phi_n|^2/\beta^2}\le e$ for $|x|_2\le1$, is the same notion up to constants.
- **$\otimes^k$-Sidon** (Pisier JFAA lines 39-40): "(ϕn ) is called ⊗k -Sidon if the system (ϕn (t1 )ϕn (t2 ) · · · ϕn (tk )) is Sidon in L2 (T k , m × · · · × m)."
- **Domination** (Pisier JFAA Def. 7): $(f_n)$ is $c$-dominated by $(\psi_n)$ if there is $u:L^1(m')\to L^1(m'')$ with $\|u\|\le c$ and $u(\psi_n)=f_n$. By Lévy's criterion (JFAA (11)), this holds iff $\|\sum f_nx_n\|_{L^1(B)}\le c\|\sum\psi_nx_n\|_{L^1(B)}$ for every Banach space $B$. So (1.5) says $(\phi_n)$ is $O(CM)$-dominated by $(r_n)$, and Problem 10.3 asks whether $(r_n)$ is $c(C,M)$-dominated by $(\phi_n)$.

---------------------------------------------------------------------------------------------------------------------

## 3. Status entries (protocol format)

### E2-Decomp  pro:Decomp / Problem 10.4 (finite union of Sidon systems)  -- STATUS: STILL OPEN
- Evidence: no proof or counterexample in any source found (Sec. 10). Known partial results:
  - [LIT] BL Thm thm:proportional gives a Sidon subset of size $\ge\alpha(C,M)n$ with constant $\gamma(C,M)$. Iterating on the remainder gives a union of $O_{C,M}(\log n)$ Sidon pieces with constant $\gamma(C,M)$ (folklore greedy; also noted in status_early).
  - [LIT] Every known non-Sidon bounded $\psi_2$ OS (BL thm:CE; Pisier JFAA Thm 1 and Cor. 5) is a union of 2 Sidon systems; see Sec. 5.4 for the explicit splits.
- What remains: the full problem. Pisier also restricts it to bounded martingale differences (Sec. 5). Finite quantitative form in Sec. 7.
- Searches done: Sec. 10 (citations of BL, Pisier MRL/JFAA/survey in two databases; 35 arXiv API queries; 13 MathOverflow queries; 12 web searches; all 14 BL citers checked by title/abstract, full text where relevant).
- Most recent source confirming openness:
  - Pisier, J. Fourier Anal. Appl. 25 (2019) 995-1007 (arXiv:1704.02969), lines 219-226: "They ask whether any such system is actually the union of k(β, C) Sidon sequences with Sidon constant at most f (β, C). Is this true for uniformly bounded martingale diﬀerence sequences normalized in L2 ?"
  - Pisier, RAFA 2018 slides (Oct 2018), lines 348-349: "Open Question: Are subGaussian systems finite unions of Sidon systems ?"
  - D. Li, H. Queffélec, Introduction to Banach Spaces: Analysis and Probability, Vol. 2 (2018), App. C, p. 309 (quoted in status_early): "Among the many interesting open questions raised by Bourgain and Lewko in [2], we should mention this one: is any sub-Gaussian uniformly bounded orthonormal system the union of finitely many Sidon systems?"
  - None of the 2019-2026 citers addresses it, including Lewko 2026, who cites BL only for a Gaussian comparison argument.

### E2-StrongElton  pro:StrongElton / Problem 10.5 (partition into M(gamma) l1-pieces)  -- STATUS: STILL OPEN
- Evidence: no literature beyond BL. [LIT] Elton-Pajor (BL thm:EP) gives one $\ell_1$-subset of proportional size when $\lambda\equiv1$. Under the stronger all-$\lambda$ hypothesis of 10.5, iterating gives $O_\gamma(\log n)$ pieces.
- [WORKER-CLAIM, elementary; also in status_early] 10.5 (positive) implies 10.4 (positive). Apply 10.5 in $X=L^\infty$ to $x_j=\phi_j/\|\phi_j\|_\infty$, using BL thm:RS, which gives the hypothesis with $\gamma=\tilde\gamma(C)/M$. Equivalently, any counterexample to 10.4 is one to 10.5.
- What remains: everything. Reformulations: Sec. 6.6-6.7.
- Searches done: Sec. 10, including "Elton Pajor partition", "decomposition Sauer-Shelah", "l1 analogue of paving/Feichtinger", and MathOverflow.
- Most recent source confirming openness: the BL paper itself (2017). The closely related question MathOverflow 220321 (asked by M. Lewko, 2015-10-07, "Is there a decomposition strengthening of the Sauer-Shelah Lemma?") was unanswered when checked. It says: "This has some (at least superficial) similarities with Weaver's formulation of Kadison-Singer or the Rado-Horn Theorem." Sec. 6.6 gives a negative answer to that exact (non-robust) question; it does not touch 10.5.

### E2-Ave  pro:Ave / Problem 10.3 (reverse of (1.5))  -- STATUS: STILL OPEN (literature); WORKER CLAIMS A NEGATIVE ANSWER
- Evidence (literature):
  - [LIT] The forward inequality (1.5) holds: BL Thm 1.9, via Preston, Talagrand's majorizing measures and Bednorz-Latała. For bounded martingale differences it holds with constant 1 (Pisier JFAA Lemma 10). A distributional form is Astashkin, Izv. Math. 81:6 (2017), Thm 4.
  - Astashkin (same paper, Prop. 1) shows a system majorizing the Rademacher system in distribution for which the vector-valued reverse fails in $\ell_\infty$. His system is $g_k=2g\,r_{2i-1}r_{2j}$, with $g$ a single standard Gaussian: unbounded and not $\psi_2$, so it is not a counterexample to 10.3. His Thm 5 proves a reverse inequality only in $q$-concave Banach lattices, under scalar distributional majorization $\{r_n\}\prec\{g_n\}$. [WORKER-CLAIM] For uniformly bounded systems that hypothesis already forces Sidonicity (Sec. 6.8), so Thm 5 says nothing about non-Sidon systems.
- [WORKER-CLAIM] Negative answer to the literal statement (Sec. 6.1). If (1.5) could be reversed with $K(C,M)$, then every uniformly bounded $\psi_2$ OS would be Sidon with constant $\ge 1/K(C_0C,M)$. That contradicts BL's own Theorem thm:CE and Pisier's JFAA Theorem 1. Explicit example: a bounded $\{-1,0,1\}$-valued martingale-difference system of size $n$, subgaussian with an absolute constant, whose reverse constant is $\ge c\sqrt{\log n}$.
- What remains: (i) audit of Sec. 6.1; (ii) the optimal growth of the reverse constant $K_n$; (iii) the $\ell_1$-level variant V1 (Sec. 6.1), which is probably closer to what the Note's application needs. RS implies $\otimes^2$/$\otimes^3$ (E2-NoteRS) stays open.
- Searches done: Sec. 10, including all citers of BL and Pisier JFAA; Astashkin 2017 full text read; "dominated by" checked in Pisier's papers. No statement of "$(r_n)$ dominated by $(\phi_n)$ implies Sidon" found.
- Most recent source confirming openness: BL Note added (2017) treats it as open ("This would follow from an affirmative answer to Problem \ref{pro:Ave}."). No later source discusses it.

### E2-proportion  pro:proportion / Problem 10.1 ((1-eps)-proportional Sidon subset)  -- STATUS: STILL OPEN
- Evidence:
  - [LIT] Only the small-proportion version is known: BL thm:proportional, $|S|\ge\alpha(C,M)n$.
  - [LIT, tangential] For characters every $\psi_2$ set is Sidon (Pisier 1978), so 10.1 is trivial there. Hare-Yang (arXiv:1808.03128, 2018) study proportional Sidon constants near 1 in torsion-free groups.
  - [WORKER-CLAIM, elementary] $\gamma(M,C,\epsilon)\le \frac{\epsilon}{1-\epsilon}(1+o(1))$ is forced (Sec. 6.2). So $\gamma\to0$ as $\epsilon\to0$, consistent with the guess $\gamma(\epsilon)\asymp\epsilon$.
- What remains: existence of any $\gamma(\epsilon)>0$ for some fixed $\epsilon<1-\alpha(C,M)$.
- Searches done: Sec. 10.
- Most recent source confirming openness: BL (2017). Recorded as open in status_early. No later mention found.

### E2-2f  pro:2f / Problem 10.2 (2-, 3-, 4-fold tensors)  -- STATUS: SOLVED
- Evidence: [LIT] Pisier, "On uniformly bounded orthonormal Sidon systems", Math. Res. Lett. 24 (2017) 893-932, arXiv:1602.02430, Thm 1.1 (lines 133-141): "Let (ϕn ) be an orthonormal system satisfying (0.1) and moreover such that (1.1) kϕn k∞ ≤ C ′ for any n ≥ 1. Then there is a constant α = α(C, C ′ ) such that ∀a ∈ ℓ1 (1.2) $\sum|a_n| ≤ α \sup_{(t1,t2)∈T×T} |\sum a_n ϕn (t1 )ϕn (t2 )|$." (Displayed formula transcribed from the text-extracted PDF.)
  - 3- and 4-fold follow: Pisier MRL Remark 1.17 ("In particular, for a uniformly bounded othonormal system, ⊗k -Sidon implies ⊗k+1 -Sidon.").
  - Explicit mixed version: Talagrand, Upper and Lower Bounds for Stochastic Processes, 2nd ed. (2021), Thm 19.4.4: for two OS bounded by $A$ and $\psi_2$ with constant $B$, $\sum_n|\alpha_n|\le LA^2(A+B)^4\|\sum_n\alpha_n\varphi_{1,n}\otimes\varphi_{2,n}\|_\infty$ (19.149).
  - BL's Note added confirms the solution.
- Searches done / most recent source: as above; nothing to attack.

### E2-NoteRS  "Note added": does Rademacher-Sidon imply 2- or 3-fold tensor Sidon?  -- STATUS: STILL OPEN
- Evidence:
  - [LIT] Pisier MRL Thm 2.7 (lines 649-652): "(ψn ) is randomly Sidon iff it is ⊗4 -Sidon and this holds iff it is ⊗k -Sidon for some (or all) k ≥ 4. In particular, this is valid when (ψn ) is a uniformly bounded orthonormal system."
  - [LIT] Pisier JFAA Thm 15: the union of two orthogonal Sidon systems is $\otimes^4$-Sidon. Cor. 5: such a union need not be Sidon.
  - [LIT] Pisier JFAA Lemma 14 gives a sufficient condition for $\otimes^2$: there is a biorthogonal sequence dominated by the Steinhaus sequence.
- What remains: $k=2,3$.
- Most recent sources confirming openness:
  - Pisier MRL Remark 2.8: "We do not know whether, in the situation of Theorem 2.7, ⊗4 -Sidon already implies ⊗2 -Sidon. By [5], it does not imply Sidon."
  - Pisier survey arXiv:1607.01053 Remark 10.5: "Here, the cases k = 2 and k = 3 remain open."
  - Pisier JFAA intro: "While we cannot decide this for k = 2 or k = 3".
  - Pisier RAFA 2018 slides, line 474: "Open question: What about k = 2 or k = 3 ?"
  - No later source found.

### (context) Pisier's conjecture for characters / Bourgain's (Z/4Z)^I question  -- STATUS: SOLVED for bounded torsion; STILL OPEN for Z
- Evidence: [LIT, preprint] M. Lewko, arXiv:2606.06669 (4 Jun 2026).
  - Thm 1.2 (lines 77-78): "Let G be a compact abelian group whose dual group Γ = G b has bounded torsion. Then a set Λ ⊆ Γ \ {0} is Sidon if and only if Λ is a finite union of quasi-independent sets."
  - For $(\mathbb Z/p^s\mathbb Z)^n$ the number of pieces is at most $\lceil s\log_2 p/\delta\rceil$ (Thm 1.3, proof). The proof uses Rado-Horn.
  - Lines 73-76: "The special case (Z/4Z)I was raised as an open problem in Bourgain's 1985 paper [3] and his 2001 survey [4]. Our main result answers this question."
  - Lines 94-95: "The analogous problem with Γ = Z is perhaps the most well-known open problem in the subject and is not addressed by our arguments."
  - This also settles Pisier survey Remark 7.3 ("(i) ⇔ (iii) is still an open problem even for p = 4"), modulo refereeing.
- Ramsey side: [LIT] M. T. Sales, "On Pisier type problems", PhD thesis, Emory University 2023 (joint work with Nešetřil, Reiher, Rödl). "Density does not imply finite union" holds for:
  - B_h-sets (Thm 1.1.5: there is X not a finite union of B_h-sets, yet every finite Y contains a B_h-subset of size $\ge\epsilon|Y|$);
  - k-uniform hypergraph independence for every $\mu<(k-1)/k$ (Thms 2.1.2-2.1.3, shift hypergraphs, infinite chromatic number, with the $\mu$-fractional property);
  - the one-sided "h-free" version of Pisier's problem (Thm 3.2.1).
  - Thesis, Introduction (text line 153): "However, the converse implication is still a open problem." This refers to Pisier's original free sets.

---------------------------------------------------------------------------------------------------------------------

## 4. State of the art (exact results)

### 4.0 Ten-line summary
1. Bounded $\psi_2(C)$ systems ($\|\phi_j\|_2=1$, no orthogonality needed) are Rademacher-Sidon (BL thm:RS). They contain Sidon subsets of size $\alpha(C,M)n$ (BL thm:proportional, via Elton-Pajor).
2. They need not be Sidon. BL thm:CE: constant $\lesssim(\log n)^{-1/2}$ (Rudin-Shapiro/Walsh plus Spencer). Pisier JFAA Thm 1: a martingale example with Sidon constant $\ge\delta_\epsilon\sqrt n$, the worst possible order.
3. Tensors: $\psi_2$ implies $\otimes^5$ (BL) and $\otimes^2$ (Pisier MRL Thm 1.1; explicit $LA^2(A+B)^4$ in Talagrand Thm 19.4.4); $\otimes^k$ implies $\otimes^{k+1}$.
4. Randomly Sidon $\Leftrightarrow\otimes^4\Leftrightarrow\otimes^k$ ($k\ge4$) for bounded biorthogonal systems (Pisier MRL Thm 2.7). $\otimes^4\Rightarrow\otimes^2$ is unknown. The union of two orthogonal Sidon systems is $\otimes^4$-Sidon but need not be Sidon (Pisier JFAA Thm 15, Cor. 5).
5. Comparison: $\mathbb E\|\sum\phi_jx_j\|\lesssim CM\,\mathbb E\|\sum r_jx_j\|$ for all normed $X$ (BL Thm 1.9, via Bednorz-Latała). For bounded martingale differences the constant is 1 (Pisier Lemma 10).
6. Decomposition: only $O(\log n)$ Sidon pieces are known in general (greedy). Every known non-Sidon example splits into 2 Sidon pieces.
7. Characters: Sidon $\Leftrightarrow$ proportional quasi-independence (Pisier 1983). Sidon $\Leftrightarrow$ finite union of quasi-independent sets for bounded torsion (Lewko 2026), which answers Bourgain's (Z/4Z)^I question. Open for Z.
8. Ramsey analogues: "proportional good subsets $\Rightarrow$ finite union of good sets" fails for hypergraph independence, B_h-sets and h-free sets (Sales-Nešetřil-Reiher-Rödl 2023). Kneser graphs give the graph case (classical).
9. 2019-Dec 2026: no paper makes progress on 10.1, 10.4, 10.5 or on "RS implies $\otimes^2/\otimes^3$" (all 14 citers of BL in two databases checked).
10. [WORKER-CLAIM, unaudited] Problem 10.3 as literally stated is false: the independent-copies argument with thm:CE or Pisier Thm 1 forces a reverse constant $\ge c\sqrt{\log n}$ (Sec. 6.1).

### 4.1 Positive results for uniformly bounded $\psi_2$ systems [LIT]
- BL thm:RS (lines 91-96): $\|\phi_j\|_2=1$ and $\psi_2(C)$ imply Rademacher-Sidon with $\tilde\gamma(C)$. "In fact, orthogonality beyond the $\psi_2$ condition, is not required." The engine is Prop. prop:main: $\psi_2$-averages at the $\ell_1$-level imply Rademacher averages at the $\ell_1$-level, with $\gamma(C,\beta)\gtrsim\beta(C\min(M,\sqrt{\log(1/\beta)}))^{-1}$ when the system is bounded by $M$ (Thm 1.9).
- BL thm:proportional (lines 112-116): $\|\phi_j\|_2=1$, $\|\phi_j\|_\infty\le M$, $\psi_2(C)$ imply that there is $S$ with $|S|\ge\alpha(C,M)n$ and $\gamma(S)\ge\gamma(C,M)$.
- BL thm:tensor: bounded $\psi_2$ OS imply $\otimes^5$-Sidon. BL remark (line 405): the same argument with 4 factors fails ("would not be sufficient to conclude the proof").
- BL thm:tensorImplies: if the $k$-fold tensor is Rademacher-Sidon, so is the system.
- Pisier MRL Thm 1.1 ($\otimes^2$), Remark 1.17 ($\otimes^k\Rightarrow\otimes^{k+1}$), Thm 2.7, Remark 2.8 (all quoted in Sec. 3).
- Talagrand 2021 Thm 19.4.4 (mixed two-fold, explicit constant; attributed to [89], Pisier). Footnote 21 (Sec. 19.4), for characters: "It is known that Γsi ≤ LΓsg (1 + log Γsg ) but that it is not true that Γsi ≤ LΓsg ; see [88]." (Text-extracted from the PDF; the superscript exponent was lost in extraction, so check the PDF before reusing this quote.)

### 4.2 Negative results and examples [LIT]
- BL thm:CE (lines 77-80): real OS $\phi_0,\dots,\phi_n$ with $\|\phi_j\|_\infty\le7$, $\psi_2(C)$ with universal $C$, and $\|\sum a_j\phi_j\|_\infty\lesssim(\log n)^{-1/2}\sum|a_j|$ for some $a$. Construction (Sec. 9, lines 537-602):
  - $\phi_i=(r_i-\sqrt{\log n/n}\,\sigma_iW_i)/\sqrt{\Psi(1+\log n/n)}$ for $i\ge1$, where $\sum\sigma_iW_i$ is a Walsh Rudin-Shapiro polynomial ($\le6\sqrt n$);
  - $\phi_0=(\frac{\sqrt{\log n}}{n}\sum r_i+\frac1{\sqrt n}\sum\sigma_iW_i)/\sqrt{\Psi(1+\log n/n)}$, on $(\Omega,\Psi\,d\mu)$ with $\Psi=(1+\frac{\log n}{n})^{-1}(1+\frac{\log n}{n^2}(\sum r_i)^2)$;
  - flat vector: $a_0=-1/\sqrt{\log n}$, $a_i=1/n$.
- Pisier JFAA Thm 1 (lines 67-83): "Fix ε > 0. There is a uniformly bounded real valued orthonormal system (ϕn ) with kϕn k∞ ≤ 1 + ε for all n that is subgaussian [...] but (ϕn ) is not a Sidon system." Here $\mathbb E e^{\sum x_n\phi_n}\le e^{(1+\epsilon)^2\sum x_n^2/2}$ and $C_n\ge\delta_\epsilon\sqrt n$. "In addition, (ϕn ) is a martingale difference sequence." Construction in Sec. 5.2.
- Pisier JFAA Cor. 5 (lines 176-183): "There are two orthonormal martingale difference sequences (ϕ+ n ) and (ϕ− n ) with orthogonal linear spans such that each has the same distribution as the Rademacher functions [...] but their union is not a Sidon system." Its constant grows like $\sqrt n$, so Drury's union theorem fails for general OS.
- Pisier JFAA also has a matrix-valued example with constant of order $n$ (not needed here).

### 4.3 Comparison / domination [LIT]
- Pisier JFAA Lemma 10 (lines 354-358): for real martingale differences with $|d_n|\le1$ there is $u$ with $\|u\|=1$, $u(\varepsilon_n)=d_n$. So bounded martingale differences are 1-dominated by Rademacher.
- Pisier JFAA Remark 8: for subgaussian sequences, domination by Gaussians is "essentially due to Talagrand"; for bounded ones, domination by $(\varepsilon_n)$ follows from Bednorz-Latała. Quote: "It would be interesting to have a direct simple proof of this fact."
- Astashkin, Izv. Math. 81:6 (2017) 1063-1079 (Russian: Izv. RAN 81:6, 5-22; DOI 10.4213/im8468).
  - Thm 4: domination by Rademacher in distribution, with vector values. He states that it is "по сути дела эквивалентен" (essentially equivalent) to BL Thm 1.9.
  - Prop. 1: an unbounded counterexample for the reverse direction in $\ell_\infty$.
  - Thm 5: the reverse holds in $q$-concave lattices.
  - Lemma 1: for the decoupled chaos $\{r_{2i-1}r_{2j}\}_{i,j\le n}$, at least $2^{n^2-1}$ sign patterns $\theta$ have $\|\sum\theta_kf_k\|_\infty\le2n^{3/2}$. This "high-entropy flatness" is relevant to Sec. 6.4, but the chaos is not $\psi_2$.

### 4.4 Character setting and combinatorics [LIT]
- Pisier 1983: Sidon iff proportional quasi-independence. Bourgain 1985: another proof and a strengthening. Malliavin-Malliavin: prime exponent. Bourgain: squarefree exponent. Lewko 2026: bounded torsion.
- Erdős-Nešetřil-Rödl, "On Pisier type problems and results (combinatorial applications to number theory)", in Mathematics of Ramsey Theory (1990); "A remark on Pisier type theorems" (1996). Pisier survey (lines 1330-1332) reports that they "considered generalizations of the problem for graphs or hypergraphs, but the problem remains open."
- Sales 2023 thesis: results listed in Sec. 3 (context).

---------------------------------------------------------------------------------------------------------------------

## 5. Pisier's proposed counterexample route

### 5.1 Quote (Pisier JFAA 2019, arXiv:1704.02969 v5, lines 219-226; ligatures as extracted)
"Problem : In [2] Bourgain and Lewko show that any n-tuple forming a β-subgaussian orthonormal system uniformly bounded
by a constant C contains a subset of cardinality ≥ θn with θ = θ(β, C) > 0 that is Sidon with Sidon constant at most
f (β, C). They ask whether any such system is actually the union of k(β, C) Sidon sequences with Sidon constant at most
f (β, C). Is this true for uniformly bounded martingale diﬀerence sequences normalized in L2 ?
Although for the example appearing in the proof of Theorem 1 the answer is aﬃrmative (consider e.g. a partition into
odd and even k’s), we believe that a more involved one with values in {−1, 0, 1} as in (4) but with a more subtle choice
of the predictable sets An−1 , should yield a counterexample."

### 5.2 The construction being modified (Pisier JFAA lines 84-136) [LIT]
- $\varepsilon_n$ are i.i.d. signs and $\mathcal A_n=\sigma(\varepsilon_1..\varepsilon_n)$. Set $S_n=S_{n-1}+\varepsilon_n1_{A_{n-1}}$, $A_n=\{|S_n|\le a_n\}$, $a_n=c_\epsilon\sqrt n$, and $f_n=\varepsilon_n1_{A_{n-1}}$ (eq. (4)).
- $f_n$ is a martingale difference with $\|f_n\|_\infty\le1$ and $\|f_n\|_2^2\ge\delta$.
- "(5) ∀n kSn k∞ ≤ 1 + an−1", so the Sidon constant of $\{f_1..f_n\}$ is $\ge n/(1+a_{n-1})$.
- Azuma (6) gives subgaussianity; the normalized system is $\phi_n=f_n/\|f_n\|_2$.

### 5.3 Steering-game reformulation [WORKER-CLAIM, elementary]
General $\{-1,0,1\}$ template: $\Omega=\{\pm1\}^n$, predictable $A_{k-1}\in\sigma(\varepsilon_1..\varepsilon_{k-1})$ with $A_0=\Omega$
and $P(A_{k-1})\ge\delta$, and $f_k=\varepsilon_k1_{A_{k-1}}$, $\phi_k=f_k/\|f_k\|_2$. Then:
1. $(\phi_k)$ is orthonormal, $\|\phi_k\|_\infty\le\delta^{-1/2}$, and $\mathbb E e^{t\sum x_k\phi_k}\le e^{t^2|x|_2^2/(2\delta)}$ (Azuma), so it is $\psi_2$ with constant $O(\delta^{-1/2})$.
2. It is Rademacher-Sidon with constant $\ge\delta$ for real coefficients ($\ge\delta/2$ complex). Proof: for signs $\eta$ take $\varepsilon=\eta\odot\mathrm{sgn}(a)$, which is uniformly distributed. Then $\sum_k\eta_ka_kf_k(\varepsilon)=\sum_k|a_k|1_{A_{k-1}}(\varepsilon)$, whose expectation is $\ge\delta|a|_1$.
3. For a set $B$ and real $a$ supported on $B$, $\|\sum_{k\in B}a_kf_k\|_\infty=V(B,a):=\max_{\varepsilon}|\sum_{k\in B}a_k\varepsilon_k1_{A_{k-1}}(\varepsilon)|$. This is a deterministic game: a player picks all signs. At times in $B$ the sign is "spent" collecting $\pm|a_k|$ and moves the state. At times outside $B$ the sign is a free steering move. The goal is to stay inside the predictable sets at the heavy times of $B$. $V(B,a)$ is computable exactly by dynamic programming on the binary tree; $\gamma(B)$ is computable by one LP per sign pattern on $B$ (Sec. 9, idea 2c).
4. Pisier's question becomes: are there predictable families such that for every $M$-colouring of the times, some colour class $B$ and some $a$ on $B$ have $V(B,a)<\beta|a|_1$, with $\beta\to0$ as $n\to\infty$ for fixed $M$? (Sec. 7.)

### 5.4 Why every known example splits into two Sidon pieces [WORKER-CLAIM, elementary]
- Pisier's walk ($c\ge1$). Take $B$ = even times. At time $2m-1$ play $-\mathrm{sgn}(a_{2m})$; at time $2m$ play $\mathrm{sgn}(a_{2m})$. Then $S_{2m}=0$ and $S_{2m-1}=\pm1$, so every $A_{k-1}$ holds and $V(B,a)=|a|_1$: Sidon constant 1, and $\ge1$ after normalization. Odd times work the same way.
- Pisier Cor. 5: each family is distributed like Rademacher, hence Sidon with constant 1.
- BL thm:CE. Caution: the obvious split "$\{\phi_0\}$ plus the rest" is WRONG (it was stated so in my earlier notes). The weight $\Psi$ already makes $\{\phi_1..\phi_n\}$ non-Sidon: with $a_i=1/n$, $\|\sum_{i\ge1}a_i\phi_i\|_\infty\lesssim(\log n)^{-1/2}$, since large $|\sum r_i|$ is damped by $\Psi^{-1/2}$. A correct split is $B_1=\{\phi_0\}\cup H$ and $B_2=H^c$, where $H$ is any half of $[n]$. On $B_2$, put $r_i=\mathrm{sgn}(a_i)$ for $i\in B_2$ and choose $r_i$ on $H$ so that $|\sum_{i\le n}r_i|\le1$. Then $\Psi(1+\log n/n)\le1+\log n/n^2$ and $|\sum_{B_2}a_i\phi_i|\ge(1-o(1))|a|_1$. $B_1$ works the same way, using $H^c$ to rebalance and a point $t$ where the Rudin-Shapiro term has modulus $\ge1$ with the right sign. Both constants are absolute.
- Common mechanism: in all known examples the failure of Sidonicity is driven by ONE global observable ($S_n$, $\sum r_i$, or the $B$-walk). The complement of any half can steer it. A counterexample must create many observables that no $M$-colouring can steer simultaneously.

---------------------------------------------------------------------------------------------------------------------

## 6. Worker's observations (obstructions, relations, one new negative answer)

### 6.1 Problem 10.3 (literal) is false [WORKER-CLAIM, elementary, MUST BE AUDITED]
**Proposition A.** Let $\Phi=(\phi_1..\phi_L)$ be a real OS on $(\Omega,\mu)$, bounded by $M$, $\psi_2(C)$, with Sidon constant
$\kappa(\Phi):=\sup_{a\ne0}|a|_1/\|\sum a_k\phi_k\|_\infty$ (real coefficients). For $m\ge1$ let
$\Phi^{(m)}=(\rho_R\,\phi_k(\omega_R))_{R\le m,\,k\le L}$ on $\{\pm1\}^m\times\Omega^m$ (product measure, $\rho_R$ i.i.d. signs). Then:
1. $\Phi^{(m)}$ is an OS bounded by $M$ and is $\psi_2(C_0C)$ with $C_0$ universal. Blocks are orthogonal because of $\rho_R$; the $\psi_2$ bound holds because $\|\sum_R Y_R\|_{\psi_2}^2\lesssim\sum_R\|Y_R\|_{\psi_2}^2$ for independent mean-zero $Y_R$.
2. Suppose $\mathbb E\|\sum_j r_jx_j\|\le K\,\mathbb E\|\sum_j\Phi^{(m)}_jx_j\|$ for all $x_j\in\ell_\infty^m$. Then $K\ge(1-(1-2^{-L})^m)\,\kappa(\Phi)$.

Proof of 2. Take $x_{R,k}=a_ke_R$ with $a$ extremal for $\kappa$.
- Right side: $\mathbb E\max_R|\sum_ka_k\phi_k(\omega_R)|\le\|\sum a_k\phi_k\|_\infty=|a|_1/\kappa$.
- Left side: $\mathbb E\max_R|\sum_ka_kr_{R,k}|\ge|a|_1\,P(\exists R:\ r_{R,\cdot}=\mathrm{sgn}\,a)=|a|_1(1-(1-2^{-L})^m)$. ∎

**Corollary (negative answer to Problem 10.3 as stated).** If (1.5) could be reversed with $K(C,M)$ for all bounded $\psi_2(C)$ OS, then letting $m\to\infty$ every bounded $\psi_2(C)$ OS would be Sidon with constant $\ge1/K(C_0C,M)$. This contradicts BL thm:CE and Pisier JFAA Thm 1.

**Explicit self-contained example (only Azuma needed).** Take $L\ge1$, $m=2^L$, $\theta=\sqrt{2\ln4}$ and $\Omega=\{\pm1\}^{m\times L}$. In each block $R$ run a stopped walk: $A^R_{k-1}=\{|S^R_{k-1}|\le\theta\sqrt L\}$, $f_{R,k}=\varepsilon_{R,k}1_{A^R_{k-1}}$, $S^R_k=S^R_{k-1}+f_{R,k}$.
- By Azuma, $P(A^R_{k-1})\ge1-2e^{-\theta^2/2}=1/2$. So $\phi_{R,k}=f_{R,k}/\|f_{R,k}\|_2$ is an orthonormal martingale-difference system with $\|\phi\|_\infty\le\sqrt2$, subgaussian with an absolute constant.
- Take $x_{R,k}=\|f_{R,k}\|_2e_R\in\ell_\infty^m$ (norms in $[2^{-1/2},1]$).
- Then $\|\sum\phi_{R,k}x_{R,k}\|_\infty=\max_R|S^R_L|\le\theta\sqrt L+1$ pointwise (induction as in Pisier's (5)).
- But $\mathbb E\|\sum r_{R,k}x_{R,k}\|_\infty\ge(1-e^{-1})L/\sqrt2$.
- With $n=mL=L2^L$, the reverse constant is $\ge c\sqrt L\ge c'\sqrt{\log n}$.

Remarks.
- (a) The example lies inside Pisier's own class ($\{-1,0,1\}$-valued martingale differences).
- (b) General principle: a reverse comparison that holds uniformly over a class closed under independent products forces every member of the class to be Sidon.
- (c) What survives: the reverse at the $\ell_1$-level, i.e. a converse of BL Prop. prop:main. **V1:** for $\|x_j\|\le1$, $\mathbb E\|\sum\lambda_jr_jx_j\|\ge\beta|\lambda|_1$ implies $\mathbb E\|\sum\lambda_j\phi_jx_j\|\ge\gamma(\beta,C,M)|\lambda|_1$? The product example is not at the $\ell_1$-level (ratio $\sim1/m$), so it does not refute V1. V1 with $x_j=\phi_j/M$ and thm:RS yields $\mathbb E_\omega\sup_y|\sum\lambda_j\phi_j(\omega)\phi_j(y)|\gtrsim|\lambda|_1$, hence Pisier's $\otimes^2$ theorem. So V1 is a nontrivial strengthening. It is the natural repaired form of 10.3; status: open as far as found.
- (d) Optimal growth of $K_n$ (best reverse constant over bounded $\psi_2$ OS of size $n$) is unknown: $K_n\gtrsim\sqrt{\log n}$ by the example; no matching upper bound is known to me.
- (e) Literature check: Pisier's survey Prop. 4.6 states the Lévy-type criterion with $\ell_\infty^N$ (the tool used here), but I found no statement of the reverse implication or of this example. Novelty still needs a final check (Sec. 9, idea 1).
- (f) [NUMERICAL sanity check, exact enumeration of one block over all $2^L$ paths] Script `/agent/work/sidon_union/check_ave_example.py` (not in repo). For $L=6,10,14$: $\min_kP(A_{k-1})\ge0.88$; Gram matrix exactly diagonal; $\max|S_L|\le\theta\sqrt L+1$ (5, 6, 7 versus 5.08, 6.27, 7.23); $\|\phi\|_\infty\le1.07$. The Rademacher side needs no computation (all-plus block with probability $2^{-L}$, $m=2^L$ blocks).

### 6.2 Problem 10.1 forces gamma(eps) <= eps/(1-eps) [WORKER-CLAIM, elementary]
In Pisier's walk, for any $A$ with $|A|\ge(1-\epsilon)n$:
$\|\sum_{k\in A}f_k\|_\infty\le\|S_n\|_\infty+|A^c|\le1+c_\epsilon\sqrt n+\epsilon n$. With coefficients $\|f_k\|_2\in[(1+\epsilon')^{-1},1]$ this gives $\gamma(A)\le(1+\epsilon')\frac{\epsilon n+O(\sqrt n)}{(1-\epsilon)n}$. Cor. 5 gives the same order.

### 6.3 Obstruction: stopping designs cannot beat the Lovász Local Lemma [WORKER-CLAIM for the colouring part; the rest CONJECTURE]
Natural multi-walk generalization of (4): take a hypergraph $H$ on the times, with edges of size $L$ and maximum degree $D$. Set $A_{k-1}=\bigcap_{R\ni k}\{|S^R_{k-1}|\le\theta\sqrt L\}$, where $S^R$ is the walk along $R$.
- Then $\|\sum_{k\in R}f_k\|_\infty\le\theta\sqrt L+1$ for every edge $R$, so each edge is flat at level $\approx\theta/\sqrt L$.
- $P(A_{k-1})\ge1-2De^{-\theta^2/2}\ge1/2$ for $\theta=\sqrt{2\ln(4D)}$. So flatness $\to0$ needs $L\gg\log D$.
- But then the LLL condition $e(LD+1)M^{1-L}<1$ (and its robust form: no class holds more than $(1-\theta')L$ points of any edge) holds for every $M\ge2$. So a random-like 2-colouring avoids every "witnessed" flat configuration.
- Example: walks along all $L$-term arithmetic progressions in $[n]$ ($D\approx n$) cannot be forced by van der Waerden. Forcing needs $n\ge W(L;M)\ge M^{(1-o(1))L}$, while flatness needs $\log n\ll L$, i.e. $\beta^2\gtrsim\log M>1$.
- Whether the classes are actually Sidon requires an offline prefix-discrepancy steering argument: free signs must cancel adversarial forced signs along all walks simultaneously. [CONJECTURE: yes when $L\ge D\,\mathrm{polylog}(n)$; open otherwise.]

### 6.4 Entropy heuristic [HEURISTIC]
- A random $M$-colouring kills all $\beta$-flat configurations whose local entropy is $<(\log M)\cdot$size (union bound / LLL).
- Under $\psi_2$, stopping-type flatness costs $\log D\lesssim\beta^2L$.
- So a counterexample needs flat configurations that are simultaneously robust (they survive inside every colour class) and high-entropy (exponentially many, strongly overlapping), with $\psi_2$ maintained by correlation rather than a union bound.
  - Pisier's walk is robust but low-entropy.
  - BL's Rudin-Shapiro flatness is algebraic but hinges on a single special element $\phi_0$.
  - Astashkin's chaos lemma (half of all sign patterns flat) is high-entropy but not $\psi_2$.
- [CONJECTURE] Local entropy bounds on flat configurations of bounded $\psi_2$ OS would imply a positive answer to 10.4.

### 6.5 Structural constraints on any counterexample [WORKER-CLAIM, elementary]
- (i) If the joint law of $(\phi_j)$ is invariant under individual sign changes, Rademacher-Sidon equals Sidon, so the system is Sidon by thm:RS. The same holds for 10.5: if $K=\mathrm{absconv}$ of the rows is unconditional, the hypothesis gives $\gamma$-$\ell_1$ for the whole set. So counterexamples must be sign-sensitive, with specific flat sign patterns, as in stopped walks or Rudin-Shapiro.
- (ii) For "independence-system bodies" $K=\mathrm{absconv}\{\chi_I: I\in\mathcal I\}$ ($\mathcal I$ hereditary), both the hypothesis of 10.5 and goodness of a class are controlled by fractional chromatic numbers, so $M=1$ works. Kneser-type combinatorics cannot be imported naively.
- (iii) [HEURISTIC] Block blow-ups of Kneser graphs (each vertex a block of $L$ functions; flatness needed for every pair of disjoint vertices once a class holds $\ge L/M$ of each block) require "every large sub-union of two blocks is flat". That is a strong failure of 10.1-type statements. So this route is conditional on 10.1 failing badly.

### 6.6 Exact / isometric analogues are false: robustness is essential [WORKER-CLAIM, elementary; novelty unchecked beyond MathOverflow]
- Setup: $G=KG(3k,k)$, the Kneser graph with $\chi=k+2$ (Lovász) and $\chi_f=3$. Let $S=\{x\in\{\pm1\}^V:\{x=-1\}\text{ independent in }G\}$, $N=|V|=\binom{3k}{k}$.
- Then $|P_A(S)|=\#\{\text{independent sets of }G[A]\}\ge2^{\alpha(G[A])}\ge2^{|A|/3}$ for all $A$. Moreover $B$ is shattered iff $B$ is independent.
- So partitioning into shattered sets needs $\ge k+2\approx\ln N/\ln(27/4)$ pieces. This answers MathOverflow 220321 (Lewko) negatively with $c=1/4$, and $\Theta(\log N)$ is sharp (greedy Sauer-Shelah).
- Isometric version of 10.5: in $X=\ell_\infty(S)$ with $x_i$ the coordinate maps, every set is $\frac13$-$\ell_1$ (using $\chi_f=3$, so the hypothesis holds with $\gamma=1/3$). A set is isometrically $\ell_1$ iff $G[B]$ has no two disjoint edges. Hence $\beta=1$ needs $\ge(k+2)/3$ pieces.
- But with $\beta=1/3$, $M=1$ already works. So this is NOT a counterexample to 10.5.
- Combined with Sales-Nešetřil-Reiher-Rödl (hypergraphs, B_h-sets): a proof of 10.4/10.5 cannot use only "hereditary family plus proportional density". It must use analytic robustness (constants may degrade, convexity, sign-sensitivity).

### 6.7 Reformulations of 10.5 (real case) [WORKER-CLAIM, elementary unless marked]
- WLOG $X=\ell_\infty^N$; let $K=\mathrm{absconv}(\text{rows})\subseteq[-1,1]^n$. Hypothesis: $\mathbb E\,h_K(\lambda\odot r)\ge\gamma|\lambda|_1$ for all $\lambda$. A class $A$ is good iff $P_AK\supseteq\beta B_\infty^A$.
- This is an $\ell_1$-analogue of Kadison-Singer / Feichtinger / Bourgain-Tzafriri paving. Elton-Pajor plays the role of restricted invertibility, and 10.5 is the "paving" upgrade.
- Slab templates $K=\{t\in[-1,1]^n:|\langle c,t\rangle|\le\eta L\ \forall c\in\mathcal C\}$:
  - The hypothesis holds with $\gamma=1/2$ if $|\mathcal C|\le e^{\eta^2L/2}/4$.
  - Trivially $K\supseteq\eta B_\infty$.
  - By LP duality, $h_K(a)=\min\{|u|_1+\eta L\sum|\mu_c|: a=u+\sum\mu_cc\}$.
  - Single slab normals and $\pm1$-combinations of boundedly many normals are killed by union bounds over random colourings. General real combinations need a net argument that I did not complete. [HEURISTIC: union-bound slab templates are 2-decomposable.]

### 6.8 Astashkin's Thm 5 cannot address 10.3 for non-Sidon systems [WORKER-CLAIM, elementary]
If $\phi$ is bounded and $\{r_n\}\prec\{\phi_n\}$ in Astashkin's sense ($P(|\sum a r|>z)\le C\,P(|\sum a\phi|>z/C)$), take $z<|a|_1$. The left side is $\ge2^{1-n}>0$, so $\|\sum a\phi\|_\infty\ge|a|_1/C$, i.e. $\phi$ is Sidon.

---------------------------------------------------------------------------------------------------------------------

## 7. Concrete finite statements to prove

Notation: for a finite system $\Phi$ let $S_M(\Phi)=\max_{[n]=B_1\sqcup\dots\sqcup B_M}\min_j\gamma(B_j)$, with $\gamma(\emptyset)=\infty$.

**(F-Decomp)** To refute 10.4: find $C,M_0$ such that for every $M$ and every $\beta>0$ there is a finite real OS $\Phi$, bounded by $M_0$ and $\psi_2(C)$, with $S_M(\Phi)<\beta$. Equivalently, there are $\Phi_n$ with $S_M(\Phi_n)\to0$ for each fixed $M$.
- [WORKER-CLAIM] Finite and infinite versions are equivalent.
  - Infinite to finite: if every finite subsystem had an $M$-partition into $\beta$-Sidon pieces, then König's lemma gives one for the whole system, because Sidon is hereditary and finitary.
  - Finite to infinite: take independent copies with block signs $\rho_m$ as in Prop. A. Then $\|\sum_m\rho_mX_m\|_\infty=\sum_m\|X_m\|_\infty$, so pieces of the union inherit the worst block constant, and $S_M\le S_{M'}$ for $M\le M'$.
- Weaker first milestone: $S_2(\Phi_n)\to0$ (not a union of two Sidon systems). It is already beyond all known examples, and LLL (Sec. 6.3) shows it is equally hard in spirit.

**(F-Pisier)** Martingale version (Pisier's question): find $\delta>0$ such that for all $M,\beta$ there are $n$ and predictable $A_{k-1}\in\sigma(\varepsilon_{<k})$ with $P(A_{k-1})\ge\delta$, $A_0=\Omega$, such that every partition $[n]=B_1\sqcup\dots\sqcup B_M$ has a class $B_j$ and a real $a\ne0$ on $B_j$ with $\max_\varepsilon|\sum_{k\in B_j}a_k\varepsilon_k1_{A_{k-1}}(\varepsilon)|<\beta|a|_1$. Such a family is automatically bounded, $\psi_2$ and Rademacher-Sidon (Sec. 5.3), so it refutes 10.4 and 10.5 at once.

**(F-StrongElton)** To refute 10.5 alone: find $\gamma>0$ such that for all $M,\beta$ there are $n$, $N$ and $K=\mathrm{absconv}(\text{rows})\subseteq[-1,1]^n$ (unit columns) with $\mathbb E\,h_K(\lambda\odot r)\ge\gamma|\lambda|_1$ for all $\lambda$, such that every $M$-partition has a class $A$ with $P_AK\not\supseteq\beta B_\infty^A$. Here there is no orthonormality or $\psi_2$ constraint, and $K$ must be sign-sensitive (Sec. 6.5).

**(F-10.1)** To refute 10.1: find $\epsilon\in(0,1)$ and $\Phi_n$ (bounded, $\psi_2$) such that every $A$ with $|A|\ge(1-\epsilon)n$ has $\gamma(A)\to0$. By Sec. 6.3-6.4, stopping designs give at best $\gamma\gtrsim\sqrt\epsilon$ upper bounds, so a new mechanism is needed.

---------------------------------------------------------------------------------------------------------------------

## 8. Feasibility assessment (about 40 h)

- Counterexample to 10.4 via Pisier's route: unlikely (rough guess <= 10%). Every natural design (single stopped walk, laminar or dyadic stopping, interval or AP stopping, bounded-degree stopping hypergraphs) either splits into 2 pieces by steering or is defeated by LLL-type colourings (Sec. 5.4, 6.3). A counterexample needs a new mechanism: high-entropy, robust, sign-sensitive flat configurations with $\psi_2$ kept by correlation.
- Counterexample to 10.5 only: somewhat more plausible (rough guess 10-15%), since there is no orthonormality or $\psi_2$ constraint, but no candidate body yet. Unconditional bodies, independence bodies and naive slab bodies are excluded (Sec. 6.5, 6.7).
- Positive solution of 10.4 or 10.5: < 5%. It looks like an $\ell_1$-paving theorem (Marcus-Spielman-Srivastava-type difficulty), and combinatorial analogues of the needed "density implies finite union" step are false (Sec. 6.6).
- 10.3 (literal): essentially done (Sec. 6.1); needs audit, novelty check and write-up. High feasibility.
- RS implies $\otimes^2/\otimes^3$, and 10.1: no concrete attack found; low.

---------------------------------------------------------------------------------------------------------------------

## 9. Top 3 feasible new-result ideas (ranked)

1. **Negative answer to Problem 10.3, plus the repaired question V1.**
   - Audit Prop. A and the explicit example (Sec. 6.1).
   - Final novelty check: Pisier's survey Sec. 4 and later papers, Astashkin's 2020 book chapter "The Comparison of Systems of Random Variables", Talagrand 2021 Ch. 19.
   - Write the half-page note.
   - Then attack: (a) the optimal growth of $K_n$ (is $\sqrt{\log n}$ sharp?); (b) V1, the $\ell_1$-level converse of BL Prop. prop:main, which implies Pisier's $\otimes^2$ theorem and is the plausible intended content of 10.3.
   - Feasibility: high for the negative answer, moderate for (a).
2. **"Anatomy of a counterexample" for 10.4 / Pisier's route.** Prove decomposability, which shows Pisier's "more subtle choice" must be high-entropy and multi-walk:
   - (a) bounded-degree stopping-hypergraph martingale systems are 2-decomposable when $L\ge D\,\mathrm{polylog}(n)$ (LLL plus offline prefix-discrepancy steering);
   - (b) one-walk Markov predictable sets ($A_{k-1}=\{S_{k-1}\in G_{k-1}\}$) are $M(\delta)$-decomposable, conjecturally with residue classes mod 3;
   - (c) evidence only: exact DP/LP computation of $S_2$ for adversarially optimized small systems ($n\le12$-$16$), searching for a system that is not 2-decomposable with good constants.
   - Feasibility: moderate. Value: delimits the route and guides the coordinator.
3. **Exact versions are false (Sec. 6.6).**
   - Kneser-graph negative answer to Lewko's MathOverflow 220321, with $\Theta(\log n)$ shattered pieces necessary and sufficient, and failure of the isometric version of 10.5.
   - Together with Sales-Nešetřil-Reiher-Rödl this gives a clean barrier: any positive solution must exploit robustness.
   - Feasibility: high (few hours). Value: low-moderate (not a Bourgain problem itself, but posed by Lewko in this circle).

Backups:
- (i) prove 10.1 for martingale systems that have "free steering" times;
- (ii) design space for 10.5 counterexamples: sign-sensitive bodies built from many overlapping Rudin-Shapiro patterns ("multi-$\phi_0$" versions of BL thm:CE);
- (iii) two-parameter stopped chaos $r_ir'_j1_{A_{ij}}$, combining Astashkin-type high-entropy flatness with stopping to restore $\psi_2$.

---------------------------------------------------------------------------------------------------------------------

## 10. Search log (all read-only)

**Citation databases** (cited-by lists, Dec 2026):
- Semantic Scholar API: arXiv:1504.05290, DOI 10.5802/aif.3111, arXiv:1602.02430, DOI 10.4310/MRL.2017.V24.N3.A13, arXiv:1704.02969, DOI 10.1007/s00041-018-9604-8, arXiv:1607.01053. Two requests were rate-limited; I used the saved lists from status_early.
- OpenAlex: W765552506 (BL, 14 citers), W2255398969 (Pisier MRL, 13), W2606681303 (Pisier JFAA, 0).

Citers of BL, union of both databases:
- Lewko arXiv:2606.06669 (2026);
- Kashin, Math. Notes 116:6 (2024) 1306-1311, DOI 10.1134/S0001434624110361 (lower bound $\mathbb E\sup|\sum g_k\phi_k|\ge c\sqrt{n\log n}$ for any ONS; not about 10.x);
- Limonova-Malykhin-Temlyakov arXiv:2402.00848 (2024);
- Bakas (2017, 2018, 2020);
- Pisier: MRL 2017; JFAA 2019; survey arXiv:1607.01053; arXiv:1607.05674; Monatsh. 2018, arXiv:1705.08680;
- Breuillard-Pisier arXiv:1703.07892;
- Astashkin, Izv. Math. 2017 (DOI 10.1070/IM8468) and 2020 book chapters (DOI 10.1007/978-3-030-47890-2_7 and the "Bernoulli processes" chapter);
- Talagrand 2021 (Ch. 19).

None resolves 10.1, 10.3, 10.4, 10.5 or NoteRS.

**arXiv API** (35 queries, sorted by date; results in /agent/work/sidon_union/arxiv_search_log{,2}.txt). Total hits in parentheses.
- Sidon and orthonormal systems:
  - abs:Sidon AND abs:orthonormal (6)
  - abs:"Sidon system" (3)
  - abs:"Sidon systems" (3)
  - abs:"Sidon" AND abs:"orthogonal system" (1)
  - abs:"uniformly bounded orthonormal" (11)
  - abs:"bounded orthonormal system" AND abs:Sidon (3)
- Subgaussian, Rademacher and tensor variants:
  - abs:subgaussian AND abs:Sidon (3)
  - abs:"sub-Gaussian" AND abs:Sidon (0)
  - abs:"randomly Sidon" (2)
  - abs:Rademacher AND abs:Sidon (6)
  - abs:tensor AND abs:Sidon (6)
  - abs:Sidon AND abs:martingale (1)
  - abs:"martingale difference" AND abs:"Sidon" (1)
  - abs:"subgaussian" AND abs:"orthonormal system" (2)
  - abs:"sub-Gaussian" AND abs:"orthonormal system" (4, irrelevant)
- Kaczmarz and Elton-Pajor:
  - abs:Kaczmarz AND abs:Sidon (1)
  - abs:"Kaczmarz" AND abs:"orthonormal" (3)
  - abs:Elton AND abs:Pajor (0)
  - abs:"Elton" AND abs:"l_1" AND abs:Rademacher (0)
- Unions, decompositions and quasi-independence:
  - abs:"union of Sidon" (2)
  - abs:Sidon AND abs:"finite union" (4)
  - abs:"quasi-independent" AND abs:Sidon (4)
  - abs:"dissociate" AND abs:"Sidon" AND abs:"finite union" (0)
  - abs:Sidon AND abs:Bourgain AND abs:Lewko (2)
  - Rado-Horn (1)
- Ramsey / Pisier-type:
  - abs:"Pisier type" (1, irrelevant)
  - abs:Pisier AND abs:Ramsey AND abs:Sidon (0)
  - abs:"Sidon sets" AND abs:Ramsey (4: 2611.41715, 2502.09830, 2409.04809, 2111.08076; additive-combinatorics Sidon sets, tangential)
  - abs:"Sauer-Shelah" AND abs:partition (1, irrelevant)
- Miscellaneous:
  - sign-embedding (15, irrelevant)
  - abs:"Scottish book" AND abs:orthogonal (0)
  - Lambda(p)+orthonormal+Sidon (0)
  - psi_2+orthonormal (0)
  - Sidon+"Banach space"+l_1 (2)
  - l_1^n+Rademacher+subset (0)

Recent items read and found not relevant:
- Kazakova arXiv:2605.01572, 2604.27181 (character chaos subsystems);
- Malykhin arXiv:2609.37790 (Kolmogorov widths of bounded ONS);
- Lewko arXiv:2609.18491 (Kolmogorov rearrangement / Garsia; not about Sidon).

**MathOverflow** (site search API; 13 queries): "Sidon orthonormal", "Sidon system", "Sidon subgaussian", "Kaczmarz Sidon", "randomly Sidon", "Elton Pajor", "Sidon union martingale", "quasi-independent Sidon", "Sidon set finite union", "Sidon sets Pisier", "Rider randomly Sidon", "Rado-Horn", "sign embedding l1". Only relevant hit: question 220321 (Lewko, 2015), unanswered.

**Web searches** (12):
- BL finite union;
- randomly Sidon / two-fold tensor 2023-2026;
- Talagrand book Sidon section;
- Astashkin 2017 abstract;
- Astashkin book;
- Kashin 2024;
- MathOverflow Sidon;
- Elton-Pajor partition;
- Kaczmarz Problem 130;
- partition into shattered sets / Sauer-Shelah decomposition;
- $\ell_1$ analogue of Feichtinger/paving;
- "Pisier type problems" Ramsey (found the Sales 2023 thesis and an abstract of a talk by Sales on "Pisier type problems").

**Direct full-text reads:**
- published AIF PDF (Problems 10.1-10.5);
- Astashkin 2017, Russian original (mathnet.ru);
- Talagrand 2021 Sec. 19.4;
- Pisier slides (IAS May 2016; IISc DMHA; ISI Bangalore OTOA 2016; RAFA 2018);
- Pisier MRL/JFAA/survey;
- Lewko 2606.06669;
- Sales thesis.

---------------------------------------------------------------------------------------------------------------------

## 11. Key references
- [BL] J. Bourgain, M. Lewko, Ann. Inst. Fourier 67 (2017) 1321-1352, DOI 10.5802/aif.3111, arXiv:1504.05290.
- [P-MRL] G. Pisier, On uniformly bounded orthonormal Sidon systems, Math. Res. Lett. 24 (2017) 893-932, arXiv:1602.02430.
- [P-JFAA] G. Pisier, A note on Sidon sets in bounded orthonormal systems, J. Fourier Anal. Appl. 25 (2019) 995-1007, arXiv:1704.02969.
- [P-survey] G. Pisier, Subgaussian sequences in probability and Fourier analysis, arXiv:1607.01053.
- [P-RAFA] G. Pisier, slides "Sidon sets in uniformly bounded orthonormal systems", RAFA 2018 (Oct 2018).
- [LQ] D. Li, H. Queffélec, Introduction to Banach Spaces: Analysis and Probability, Vol. 2 (2018), Appendix C.
- [T] M. Talagrand, Upper and Lower Bounds for Stochastic Processes, 2nd ed. (2021), Sec. 19.4.
- [A] S. V. Astashkin, On the comparison of systems of random variables with the Rademacher sequence, Izv. Math. 81:6 (2017) 1063-1079, DOI 10.1070/IM8468.
- [L26] M. Lewko, The Sidon decomposition problem in abelian groups of bounded torsion, arXiv:2606.06669 (2026).
- [S] M. T. Sales, On Pisier type problems, PhD thesis, Emory University (2023).
- [ENR] P. Erdős, J. Nešetřil, V. Rödl, On Pisier type problems and results, in Mathematics of Ramsey Theory, Algorithms Combin. 5 (1990).
- [MO] MathOverflow question 220321 (M. Lewko, 2015), "Is there a decomposition strengthening of the Sauer-Shelah Lemma?"
