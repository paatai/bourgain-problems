# AUDIT-PAPER2-C: "Ginzburg–Landau minimizers with H^{1/2} boundary data in all dimensions" (paper 2)

Auditor C, 22 December 2026. Same AI model as the author, so common errors are possible. No human has checked this report.

**Object.** Version 2: `/home/ubuntu/work/build/p181ext/versions/v2.tex`, sha256 6a34d45abceb8813ba96755e8462e452f80d38a13155613c7afbeb819dbcfda9, 1055 lines, 25 pages. Frozen copy: `audit/C/paper2-v2-frozen-6a34d45a.tex`. All line numbers belong to this file.
Before that I read version 1 (sha256 96436e8d…, copy `audit/C/paper2-frozen-96436e8d.tex`). By `diff`, the Sections 2 (except l. 194), 3, 4, 5 and 6.1–6.3 (except l. 613) are the same in both versions.

**Not read before my own verdict (written and sent 20:12 UTC):** AUDIT-EXT-A.md, the BLIND files, and AUDIT-EXT-B.md except its Section 11.3, which I read by order of the coordinator (Part E). After the verdict I read these files; what I took from them is only in Part H. No verdict changed.
**Seen before this task:** at 18:55 UTC, during the audit of P178, I printed the first 60 lines of the first text of the extension (`CONSTRUCTOR.md`: the statements, and the proof of Proposition 1, which is Proposition 3.6 in the paper). I did not open that file again.

**Status.** Parts A–H: version 2, final, 22 December 2026, 20:22 UTC. Part I: version 3 (the diff v2 → v3), final, 20:46 UTC: **VALID**, one sentence about a source must be changed (l. 134).

## Result

| Part | Verdict |
|---|---|
| Theorem 1, Theorem 2 (all parts), as printed | **VALID** |
| Section 2 (tools and quotations) | VALID |
| Section 3 (boundary) | VALID |
| Sections 4, 5 (energy in a ball, potential) | VALID; two sentences of Remark 5.3 are not proved (W5) |
| Section 6 with the new Lemma 6.4 | VALID |
| Section 7 with the new (7.3) | VALID |
| Section 8 with the new Section 8.4 (two lower bounds) | VALID |
| Section 9 (remarks) | one false sentence (W1), one sentence that is too general (W2), one question that is not open for N = 2 (W3) |
| Abstract, introduction | correct, except W2 (l. 119) and three imprecise sentences that auditor B found (l. 58, 128, 132; Part H); one credit is missing (W9) |

**Overall: VALID WITH MINOR FIXES.** I found no error in a proof. The fixes W1–W3 concern remarks, not theorems.

**Three most serious issues**
1. W3 (l. 973, 980): "We do not know whether ∫V_ε(u_ε) itself converges" is stated for all N. For N = 2 it converges to π|D|/2. This follows in five lines from a theorem that the paper already quotes. A reader who knows the planar case will see this at once. (Auditor B found the same independently.)
2. W1 (l. 976): the inequalities (8.3) do not hold "for all solutions with |u| ≤ 1"; they need |u| = 1 on ∂G. Counterexample below.
3. W2 (l. 119, 958): "If ∂G is not simply connected, then Λ(g) cannot be replaced by a multiple of L_G(g)" is false for a shell between two spheres.

## A. Section 6.1–6.3 (final, sent 19:49): VALID

I recomputed every step. Elementary parts are also in `audit/C/p2c_sec6.py`, output `p2c_sec6_out.txt`.

### Lemma 6.1 (l. 604–653): correct

| Line | Statement | Result |
|---|---|---|
| 602 | "version of [BBO01, Theorem 3]. We could quote their theorem." | True. BBO01, Theorem 3, (III.12), for all solutions in B_1 and δ < 1/8: E(0,δ) ≤ K [ p^{1/3} E(0,1) + p^{2/3} + δ^N E(0,1) ] with p = ∫(1-abs(u)²)²/ε². This is stronger than Lemma 6.1 (p^{2/3} in place of P^{1/3}). For δ ≥ 1/8 the statement is trivial. |
| 613 | P = 0; abs(∇u) ≤ C/ε in B_{3/2} | Correct (my wording of v1 is adopted). |
| 616–619 | 1 ≤ f ≤ 1+4β, abs(f') ≤ 12, (6.1), ω | Correct. (1-t)/t ≤ 4β for t ≥ 1-2β ≥ 1/2; abs(f') ≤ (2/β)4β+4 = 12; f²-1 ≤ 8β+16β² ≤ 12β; abs(∇ŭ) ≤ 14 abs(∇u); ω = 0 also on {abs(u) = 1-β}, because f is smooth; ζ ≥ 2β-β² ≥ β and ε^{-2} ≤ 4β^{-2}V on {abs(u) < 1-β}. |
| 621–629 | Poincaré's formula, bound of b | Correct. ∂_n j̆_l = ∂_l j̆_n - ω_{ln} gives j̆ = ∇φ+b (also tested exactly for polynomial fields). dy = (1-t)^{-N}dz and abs(x-y) = abs(x-z)/(1-t) give the exponent N+1, and ∫ s^{-N-1}ds over s ≥ abs(x-z)/2 gives abs(x-z)^{-N}. |
| 630–637 | (6.2) | Correct. The composition integral converges because 2(N-1) > N, that is N ≥ 3. (2.9) is applied in B_1(z) ⊂ B_2; outside of B_1(z) the kernel is ≤ 1 and P ≤ 𝓔. |
| 639–646 | Step 3 | Correct. β² = P^{1/3}/16, β^{-4}P = 256 P^{1/3}. div j = 0 gives Δφ = div F; the norms of ∇φ_1 and F; mean value property gives δ^N. |
| 648–652 | Step 4 | Correct. abs({ζ > β'}) ≤ 4ε²P/β'², P/β'² = P^{1/3} for β' = P^{1/3}. |

The lemma uses only that u is a solution with abs(u) ≤ 1.

### Proposition 6.2 (l. 657–680): correct

- N = 2: the constant part, correct.
- N ≥ 3: B_{2r}(x) ⊂ B_{3/4}, 2r ≤ 1/16 ≤ 1/5, so (4.6) can be used; 𝓔 = 2^{N-2}Θ(x,2r) ≤ Ci²; ε̃ = 2^{-i} ≤ 1/2; the case P > 1 is trivial.
- δ = δ_1 i^{-1/2}, δr ≥ ε: Theorem 2.1(a) gives Θ(x,δr) ≥ ½η_0(log 2) i. Lemma 6.1 gives Θ(x,δr) ≤ C(δ²+δ^{2-N}P^{1/3})i² = Cδ_1² i + Cδ_1^{2-N} i^{1+N/2}P^{1/3}, because (N-2)/2+2 = 1+N/2. Hence P ≥ c i^{-3N/2}.
- Order of the choices: C (depends on N only), then δ_1, then i_0. No circle.

### Lemma 6.3 (l. 684–705): correct

(2.8) with radius K_0ε and (4.6) at 2K_0ε ≤ 1/16; bad set ≤ CK_0^{-2}log²(2K_0) abs(B); Poincaré's inequality in L¹ for a function that vanishes on half of the ball; ζ ≥ 1-abs(u) ≥ ½σ_0 where ∇f ≠ 0; Cauchy–Schwarz gives ε^{2N-2}/ε^N = ε^{N-2}. Correct for all N ≥ 2.

## B. New places of version 2 (coordinator's list (a)–(f)): all VALID

### (a) Lemma 6.4, lower bound of the Jacobian near Σ (l. 709–729): VALID

| Line | Step | Result |
|---|---|---|
| 717 | Negation with K_1 = n, c_4 = 1/n; ε_n ≤ 1/(32n) | Correct. y_n ∈ B_{11/16} and 8nε_n ≤ 1/4, so B_{8nε_n}(y_n) ⊂ B_{15/16}, and w_n is defined in B_{8n}. |
| 717 | ∫_{B_n} abs(Jw_n) < 1/n | Correct. By scaling ∫ abs(Ju) over B_{nε}(y) is ε^{N-2} times the integral of abs(Jw). |
| 717 | Is (4.6) really available for w_n, uniformly in n? | **Yes.** (4.6) is used at x = y_n ∈ B_{3/4}, t = Rε_n with C_4 ≤ R ≤ n, so t ≤ 1/32 ≤ 1/5. Its constant depends only on N, and the only condition is t ≥ C_4ε. So E_1(w_n;B_R) ≤ CR^{N-2}log²R for C_4 ≤ R ≤ n, and this passes to the limit. |
| 717 | N = 2 | **Yes.** I went through Lemmas 4.1 and 4.3 again with N = 2 (circles, r^{N-2} = 1). In l. 498 𝒜 ≤ ‖u‖ ‖∇_τ u‖ on the circle; in l. 455–457 the argument on rays and the case abs(b) < 5/8 give ε∫V_ε(f) ≥ cr/ε ≥ c. Lemma 2.2 has no condition on N. Nothing uses N ≥ 3. |
| 717 | Compactness | Correct. abs(w_n) ≤ 1 and abs(∇w_n) ≤ C, so all derivatives are bounded locally; C²_loc convergence; Jw = 0 because ∫_{B_R} abs(Jw) = lim ∫_{B_R} abs(Jw_n) = 0. |
| 722 | j = w∧∇w is constant, then 0 | Correct. ∂_l j_n - ∂_n j_l = 2 ∂_l w∧∂_n w = 0 and div j = w∧Δw = 0, so Δj_n = 0. Liouville. abs(j) ≤ abs(∇w), and R^{N-2}log²R = o(R^N). |
| 722 | w = (f,0) after a rotation | Correct. w ≢ 0 because E_1(0;B_R) = abs(B_R)/4 is not O(R^{N-2}log²R). ϱ²∇φ = 0 in a ball without zeros. -Δw_2 = (1-abs(w)²)w_2 with a bounded coefficient; w_2 = 0 in a ball, so everywhere (unique continuation, or because w is real analytic). |
| 725 | [Mod85, Theorem II] | Quoted correctly. I read the introduction with Theorem II in a text extract of the article (found by a web search; I have no copy): for F ∈ C², F ≥ 0 and a bounded entire solution u ∈ C³ of Δu = F'(u) one has abs(Du)² ≤ 2F(u). Here F(s) = (1-s²)²/4. So ½abs(∇f)² ≤ V_1 and e_1 ≤ 2V_1. |
| 725–728 | Growth | Correct. The identity behind (2.7) is R∫_{∂B_R}e_1 = R∫_{∂B_R} abs(∂_ν w)² + ∫_{B_R}((N-2)e_1+2V_1), and with 2V_1 ≥ e_1 this is ≥ (N-1)E_1. So R^{1-N}E_1 is nondecreasing and positive at R = 1. R^{N-1} against R^{N-2}log²R is a contradiction, for N = 2 too (R against log²R). Test with the kink tanh(x_1/√2): `p2c_v2.py`, part (5). |

The lemma uses minimality only through (4.6). That is necessary: the kink is a solution with abs(Ju) = 0 and u = 0 on a hyperplane.

### (b) Theorem 7.1 with μ(u) (l. 738–741, 771–778): VALID

- i_2 depends only on N and λ, and 2^{i_2} ≥ max(K_0,K_1), 2^{i_2}ε ≤ 1/32. A maximal family of disjoint balls B_{2^{i_2}ε}(x_l), x_l ∈ Σ∩B_{9/16}: every y ∈ B_{1/2} with D(y) < 2^{i_2}ε has a point x ∈ Σ∩B_{17/32}, so the balls with three times the radius cover. The smaller balls B_{K_0ε}(x_l), B_{K_1ε}(x_l) are disjoint and lie in B_{19/32} ⊂ B_{5/8}; x_l ∈ B_{11/16} and K_1ε ≤ 1/32, so Lemma 6.4 can be used.
- (7.5): L ε^{N-2} ≤ C∫μ(u) for both μ. The constant depends on i_2 only through C_λ.
- (8.5) by scaling: abs(Ju) has the factor R^{2-N}, like V (l. 194). λ·33^N = ½, and ∫_G V < ∞, so the term can be absorbed. C depends only on N.

### (c) Section 8.4, two lower bounds: VALID

**Lemma 8.3 (l. 892–905): correct, and C = C(N).** Lemma 2.2 with δ ≡ 1 (Lipschitz with constant 1), t in place of ε, κ = min(1/8,t) = t. On S¹ we have abs(ξ-a) > 3/4 > t, so π_a^t is the identity there, and it is Lipschitz on the closed disc; so π_a^t(U) has the trace g. (2.12) gives min(t^{-2},1) = 1 for the last term, that is C abs(G). The mean over a is at least e_t(g). Division by log(1/t), t → 0. The first and the third term disappear because U is fixed. This is a short and elegant argument; I found no gap. (I had found the same argument while I read Section 11.3 of audit B, before I saw version 2.)
Test for U(z) = z in the disc: the mean energy grows like 3.191·log(1/t), and Λ(g) = π = 3.1416 (`p2c_v2.py`, part (2)).

**Proposition 8.4, N ≥ 3 (l. 917–921): correct.** I compared with the text of [ABO05]: (2.5) is the coarea formula; Proposition 5.3 gives that all M_y(U), also for different U with the same trace, are cobordant in the closure of G (change of the value: (5.2); change of the map: through a common regular value); Corollary 5.6 gives the limit β_2‖M‖ with β_2 = π for the minimizers. So Λ(g) = πm(g) and ∫ abs(JU) ≥ ∫_{abs(y)<1} ‖M_y(U)‖dy ≥ πm(g).

**Proposition 8.4, N = 2 (l. 923): correct, also for multiply connected domains.**
- ∫_G U_{x_1}∧U_{x_2} = πD: for smooth U this is Stokes' formula, ½∫_{∂G}g∧∂_τg = πD. For g ∈ H^{1/2} it follows by density of smooth S¹-valued maps in H^{1/2} on closed curves and the continuity of both sides. Exact test on an annulus with different degrees: `p2c_v2.py`, part (3).
- [MRV21, Theorem 7.3] holds for bounded Lipschitz domains and nonlinearities with (1.4); (1-abs(z)²)²/4 satisfies it. The introduction of that paper says explicitly that Ω is not assumed to be simply connected.
- In Definition 3.3 a topological resolution of g is, for S¹, a family of maps S¹ → S¹ with Σd_i = D, and λ = 2πabs(d). So the factor is inf πΣd_i² = πabs(D).
- **Warning.** After Definition 3.3 the printed text of [MRV21] says "if deg(g) = d then E^{sg}(g) = π|d|²" (I looked at the page). This is a misprint: by their own definition and the next words ("a minimal topological resolution is given by |d| maps of degree 1") it is π|d|. The paper is right to use the definition. A footnote may help a reader who compares: `(In the example after Definition~3.3 of \cite{MRV21} the exponent $2$ in $\pi|d|^2$ is a misprint.)`

**The direct proof for N = 3 (l. 926–930): correct.** abs(H) = 2abs(JU); Φ is 1-Lipschitz for d_G and has the trace φ.

### (d) Proof of Theorem 2 (c), (d) (l. 932–944): VALID for all N ≥ 2, all G, and along one sequence

- (8.8): on {abs(u_ε) < ½} we have ζ > 3/4, so Λ(g) ≤ (4/3)C∫ζ abs(∇u_ε)² ≤ C Q_ε + o(1). Here o(1) belongs to the whole family ε → 0, so one sequence ε_n → 0 with Q_{ε_n} → 0 is enough for Λ(g) = 0.
- c depends only on N and α, C only on G and α. ∫ abs(Ju_ε) ≥ Λ(g) for every ε is (8.7).
- (iii) ⇒ (i): abs(u_ε) → 1 in H¹ gives ∫ abs(∇abs(u_ε))² → 0. (iv) for one α is enough, because (8.8) holds for this α. Then (i) gives (iv) for all α.
- (i) ⇒ (iii): (1-abs(u))² ≤ ζ² = 4ε²V.

### (e) Section 9.4 (l. 960–973): the formulas are VALID; the last sentence should be changed (W3, W6)

- e_t(g) ≤ e_s(g)+(s²/t²-1)v(s): correct. For t > s it gives monotonicity, for t < s the local Lipschitz bound. With t ↑ s and t ↓ s the derivative at a point of differentiability is -2v(s)/s. In particular v(s) does not depend on the choice of the minimizer for almost every s. (9.1): correct.
- (9.2): correct. (9.1) gives more: also liminf e_ε(g)/log(1/ε) ≥ 2 liminf v.
- Mean values over (0,S) and (S,(1+θ)S): correct with the existence of the limit in Proposition 8.4.
- Numerical test of (9.1) with radial minimizers: `p2c_v2.py`, part (1); relative error below 2·10^{-6}.

### (f) Theorems 1 and 2 as printed, introduction, abstract

- Theorem 1 is what Section 8.2 proves. Theorem 2 is what Sections 8.3–8.5 prove. The dependence of the constants is stated correctly in (a), (b), (c).
- Abstract: every sentence is proved. (For p > 2 the constant depends on G and p; the abstract does not say this. Optional.)
- L. 122, planar case. I compared with scans or texts: [Bre94, p. 229–230] (starshaped domains; Struwe [19], [20] "was later able to remove the starshapedness assumption"), [Bre94, p. 234] ("this was proved in" BBH; "We had made some conjectures which have been solved by P. Mironescu and M. Comte"; Theorem 7 with (23), (25)), [MRV21, Theorem 7.3(iii), Proposition 6.2 and its credits]. All correct. That the bounds of [MRV21] are not uniform in g is a correct statement about the method: the energy of an S¹-valued extension to a collar is not controlled by ‖g‖ (Möbius maps of the disc: ‖g‖ is constant, and the energy in a collar of fixed width is not bounded).
- L. 124–132: [BOS05, Theorem 1.1, Proposition 1.3, (3.11), (3.12), Corollary 1.4], [ABO05, Corollary 5.6 and Remark (iv)], [BBM04, (6.11), Theorem 9, p. 1–2] are quoted correctly. The estimate [BBO01, Proposition 1, (10)] is quoted correctly, but not its hypothesis: the data there are smooth approximations g_ε, with abs(g_ε) = 1 only at distance ≥ ε from the singular set ((H2.1), (H2.2)). I had overlooked this; auditor B found it (his W6), and I have compared it with the source.
- L. 60: the problems are OP 1 and OP 4, the first and the last of the list of [BBM04, Section 10]. Correct.
- Novelty (l. 134): "Theorem 2 for N ≥ 3" is new "apart from the interior estimates that were mentioned above". One such interior estimate is not mentioned: [PS23, Theorem 1.1], see W9. A short web search (six queries, 20:15–20:18 UTC) gave nothing else that contains Theorem 1 for N ≥ 4 or Theorem 2 (b), (c), (d) for N ≥ 3; the results are in Part G, 5.
- I did not open [CM95, CM96, Mir94, Hon97, Str93, Str94, San98, ST08, BBBO01, BOS03, BOS04, BB07]; the paper says which of them the author has seen only in part. Of [LP24] I saw the arXiv version 2111.14717v2: (3.2) is the bound of the potential, as quoted.

## C. Sections 2–5: VALID

| Line | Statement | Result |
|---|---|---|
| 172–182 | (i)–(iii) | Correct, standard. |
| 194 | scaling of the integrals (new: abs(Ju)) | Correct. |
| 198–203 | (2.4), (2.5) | Correct: test (2.2) with η²ζ, divide by 2; abs(u)²ζ² ≥ ½ζ² = 2ε²V. |
| 211–225 | (2.7), (2.8), (2.9) | Correct. ΣT_ii = (N-2)e+2V. In (2.9) the factor 1-abs(x-y)^{N-2} ≥ ½ for abs(x-y) ≤ ½ needs N ≥ 3, as stated. |
| 227–238 | Theorem 2.1 | Quoted correctly, for **all solutions** and all N ≥ 2: (a) is [BOS05, Theorem 2.7] = [BBO01, Theorem 2]; (b) is [BOS05, Proposition 2.3 and Theorem A.2], with dist(x,∂A) > √ε and Θ ≤ (r/ε)^{γ_0}. The remarks in the footnote on (A.21), (A.23), (A.29) are correct; [PS23, footnotes 2 and 3] confirm the first. |
| 244–267 | Lemma 2.2 | Correct. ∫ abs(W-a)^{-2}da over κ < abs(W-a) < 2 is 2πlog(2/κ); the core has measure πκ²; κ²/δ² and κ²/ε² are ≤ C min(ε^{-2},δ^{-2}). |
| 270, 272 | maximal theorem, covering | Correct. |
| 287–306 | Proposition 3.1 = [GL1, (4.28)] in all dimensions | Correct. I read the whole proof in GL1 (Sections 4.1–4.6 of the current file `v-install-3.tex`) with this question. v_0 enters only through admissibility and Y. The estimates are pointwise in y and one-dimensional in z, or take place in the disc of the target. No step uses that ∂G has dimension 2, is connected or is simply connected. Every larger C_* is allowed. The numbers (4.28), Lemma 2.3, Lemma 4.4, Section 8.1 of GL1 are right in that file. |
| 310–336 | Lemmas 3.2, 3.3 | Correct. |
| 346–395 | Proposition 3.4 | Correct. I recomputed the constants: log(2+t) ≤ 2max(1,log t); 1+1/(γ-1) = γ/(γ-1); Z(s_1) ≥ 2C_1X(s_*); the part with E is ≤ C_2E√ε. |
| 400–421 | Theorem 3.5, Proposition 3.6 | Correct. γ = 100/99 > 1 is what makes the energy in {d < Aε} tend to 0. |
| 433–458 | Lemma 4.1 | Correct for all N ≥ 2 (see (a)). |
| 460–486 | Lemma 4.2, (4.4) | Correct. q > 1 is used at s = 1/M; ε/t·Θ is the second term. |
| 489–505 | Lemma 4.3 | Correct for all N ≥ 2. (4.6) is used only for t ≥ C_4ε with C_4 large, so log(t/ε) ≥ log 2.  |
| 513–522 | Theorem 5.1, easy case | Correct: 2^{N-2}c_1 = η_0/4; ζ ≤ Cε²k; no use of [BOS05, Theorem 1.1]. |
| 530–564 | Proposition 5.2 | Correct. (i) εk²/(kt_i²) ≤ Cε^{3/4}k; (ii) ∫A_i² ≥ ct_i^{2-N}m_i, ∫A_iA_l ≤ C2^{i-l}∫A_i², Q ≤ C∫A_*²; (iii) J+1 ≥ ck. |
| 566–591 | Theorem 5.1, main case | Correct. The telescoping sum has n ≥ ck terms and is ≤ ν(x,ρ_b)/η_1; e^s-1 ≤ Cs because s ≤ C. |
| 594 | Remark 5.3 | First part (log(2+Cν) can be summed) correct. The last two sentences are claims without proof: W5. |

## D. Sections 7, 8.1–8.3 and 9: VALID, except the wording points

| Line | Statement | Result |
|---|---|---|
| 746–748 | (7.4) | Correct: Θ(y,2^iε) ≤ Ci² and Theorem 2.1(b) give V ≤ Ci⁴2^{-4i}ε^{-2}, ζ ≤ Ci²2^{-2i}, abs(∇u) ≤ Ci/(2^iε). |
| 757–760 | (7.5), the measure of Y_i | Correct. |
| 762–769 | sums i^{3N/2+2α+2}2^{-2αi} and i^{3N/2+p}2^{-(p-2)i}; the far part | Correct (`p2c_sec6.py`). |
| 781–787 | Remark 7.2 | Correct. [BOS05, (3.11)] is for all solutions and p ≥ 4, with these balls, and the conjecture is quoted correctly. The plane wave is a solution: abs(u)² = 1-ε²M², V = ε²M⁴/4. |
| 797–808 | covering | Correct: 21/19, 33^N, 2+3t ≤ t³ for t ≥ 2. |
| 812–843 | Proposition 8.1 | Correct. First inequality of (8.3): 4∫abs(u)²abs(∇abs(u))² ≤ 2∫ζabs(∇u)², plus ∫ζabs(∇abs(u))². Second: a²+abs(u)² = 1+τ ≥ 1. Both use ζ ∈ H¹_0(G). |
| 849–855 | Remark 8.2 | Correct. |
| 857–887 | Theorem 2 (a), (b) | Correct. |
| 948 | ranges of α, p | Correct; "This is false if Λ(g) > 0" does not say that such g exist: W4. The orders for a straight vortex are correct. |
| 951–955 | weak L² | Correct; [BBM04, Remark 9.3] says this. |
| 958 | torus | The example is correct. The first sentence is too general: W2. |
| 973 | the potential for N = 2 | W3, W6. |
| 976 | minimality | (8.3) is false for general solutions: W1. The example tanh is correct. |

## E. Section 11.3 of AUDIT-EXT-B.md (Jacobian as fourth quantity): VALID

I read it as a hostile reader before I saw version 2. The proof is the one that is now Lemma 6.4; all points in table (a) apply. Points that the coordinator named:
- compactness of the blow-up: correct, uniform bounds of w and ∇w;
- (4.6) on large balls: only for C_4 ≤ R ≤ n, which is enough;
- bounded harmonic j: constant, and then 0 by the energy bound;
- N = 2: correct;
- points near the boundary: not needed. The lemma is interior (y ∈ B_{11/16} of the unit ball). In G the balls 𝓑_i lie in {d > ε}, and the layer {d < Aε} contributes o(1) by Proposition 3.6;
- passage to (8.5): correct.

One sentence there was too strong: that (c) holds with Λ(g) without [ABO05]. The lower limit was not proved there. In v2 this is repaired by Lemma 8.3.

Optional: a proof of the last step without Modica, Pohozaev and unique continuation. If j = 0, then abs(∇w) = abs(∇abs(w)) almost everywhere on {w ≠ 0}. So for large R Theorem 5.1, (7.1) with α = 1 and (2.4) give E_1(w;B_R) ≤ (C/log R)E_1(w;B_{4R}) + small terms. Three iterations give E_1(w;B_R) = o(R^{N-2}log R) and contradict Theorem 2.1(a). The proof in the paper is shorter; I would keep it.

## F. Exact texts

**W1 (l. 976), false as stated.**
Counterexample: u = (tanh(x_1/(√2ε)),0) in a ball in which u > 0.6. Then ζ < 0.64 and abs(∇abs(u)) = abs(∇u), so (3/2)∫ζabs(∇u)² < 0.96∫abs(∇abs(u))².
OLD:
```
Lemma~\ref{lem:decay}, the inequalities \eqref{eq:modjac} and the results in Section~\ref{subsec:monotone} hold for all solutions with $|u|\le1$.
```
NEW:
```
Lemma~\ref{lem:decay} and the results in Section~\ref{subsec:monotone} hold for all solutions with $|u|\le1$. The inequalities \eqref{eq:modjac} hold for all solutions $u\in H^1(G;\R^2)$ with $|u|\le1$ in $G$ and $|u|=1$ on $\partial G$.
```

**W2 (l. 119 and l. 958), too general.**
Let G = {1 < abs(x) < 2} ⊂ R³. Its boundary is not connected, hence not simply connected. But every closed one-dimensional current in the closure of G is a boundary (H_1 = 0), so by [ABO05, Corollary 5.6] Λ(g) = πL_G(g) for all g. The same is true whenever all components of ∂G are spheres.
OLD (l. 119):
```
If $N=3$ and $\partial G$ is not simply connected, then $\Lambda(g)$ cannot be replaced by a multiple of $L_G(g)$; see Section~\ref{subsec:torus}.
```
NEW:
```
If $N=3$ and $\partial G$ is not simply connected, then in general $\Lambda(g)$ cannot be replaced by a multiple of $L_G(g)$; see Section~\ref{subsec:torus}.
```
OLD (l. 958):
```
If $\partial G\subset\R^3$ is not simply connected, then one cannot replace $\Lambda(g)$
```
NEW:
```
If $\partial G\subset\R^3$ is not simply connected, then in general one cannot replace $\Lambda(g)$
```

**W3 (l. 973 and l. 980): for N = 2 the potential converges.**
Proof. Put τ = ε^{-2} and e(τ) = e_ε(g). This is the infimum over u of the affine functions τ ↦ ½∫abs(∇u)²+(τ/4)∫(1-abs(u)²)², hence concave, and the first inequality of Section 9.4 says e((1+θ)τ) ≤ e(τ)+θv(ε) for θ > -1. By [MRV21, Theorem 7.3(vi)] e_ε(g)-πabs(D)log(1/ε) has a limit as ε → 0 (every sequence has a subsequence with the limit W_min, which does not depend on the sequence). So e((1+θ)τ)-e(τ) → (π/2)abs(D)log(1+θ) for fixed θ. For θ > 0 this gives liminf v ≥ (π/2)abs(D)log(1+θ)/θ, for -1 < θ < 0 it gives limsup v ≤ (π/2)abs(D)log(1+θ)/θ. Now θ → 0. ∎
Numerical test in the disc, degree one: v(ε) = 1.5687, 1.5705, 1.5707 for ε = 0.05, 0.02, 0.01, and π/2 = 1.5708.
For smooth g this is certainly known (I think that it is in [BBH94], but I could not open the book; [BBH94] uses the theorem of Brezis, Merle and Rivière, Arch. Rational Mech. Anal. 126 (1994), 35–58, that ∫(1-abs(u)²)² = 2πd² for solutions in the plane).
OLD (l. 973, last sentence):
```
We do not know whether $\int_GV_\eps(u_\eps)$ itself converges.
```
NEW:
```
For $N=2$ the potential energy itself converges to $\frac12\Lambda(g)=\frac\pi2|D|$. To see this, let $\theta>-1$ and $\eps'=(1+\theta)^{-1/2}\eps$. The inequality above with $s=\eps$ and $t=\eps'$ is $e_{\eps'}(g)-e_\eps(g)\le\theta\,v(\eps)$. By \cite[Theorem~7.3(vi)]{MRV21} $e_\eps(g)-\pi|D|\log\frac1\eps$ converges as $\eps\to0$, so the left side converges to $\frac\pi2|D|\log(1+\theta)$. We divide by $\theta$. For $\theta>0$ we get a lower bound for $\liminf v(\eps)$ and for $\theta<0$ an upper bound for $\limsup v(\eps)$, and both tend to $\frac\pi2|D|$ as $\theta\to0$. For $N\ge3$ the same argument shows that $\int_GV_\eps(u_\eps)$ converges if and only if $e_{\lambda\eps}(g)-e_\eps(g)$ converges as $\eps\to0$ for every $\lambda\in(0,1)$; we do not know whether this is true.
```
OLD (l. 980):
```
\item Do the integrals $\int_GV_\eps(u_\eps)$, $\int_G|\nabla|u_\eps||^2$ and $\int_G|Ju_\eps|$ converge as $\eps\to0$ for fixed $g$? For the first one see \eqref{eq:LambdaV}.
```
NEW:
```
\item Let $N\ge3$ and let $g$ be fixed. Do the integrals $\int_GV_\eps(u_\eps)$, $\int_G|\nabla|u_\eps||^2$ and $\int_G|Ju_\eps|$ converge as $\eps\to0$? For the first one see Section~\ref{subsec:mean}.
```
(Auditor B proposes a shorter text with the same argument, with t = (1±h)s. I checked it; it is correct, and it is the one in the common patch, Part H.)
(For N = 2 the other two integrals should converge as well, by the classification of the local minimizers in the plane [Mironescu 1996]. I did not write a proof, so I would not claim it.)

**W4 (l. 948), one missing half sentence.**
OLD: `This is false if $\Lambda(g)>0$.`
NEW: `This is false if $\Lambda(g)>0$, and for every $G$ there are such $g$. (For $N=2$ take a map whose degrees have a nonzero sum. For $N\ge3$ take a map that has degree one on small circles around a small $(N-3)$-dimensional sphere in $\partial G$.)`
Reason for N ≥ 3: near one point of ∂G the current M_y(U) has the small sphere as boundary, so its mass is positive, and Λ(g) = πm(g) > 0. (For N = 3 the sphere consists of two points, with degrees 1 and -1.)

**W5 (l. 594), claims without proof.**
OLD: `One can also prove the estimate of weak type directly, without the maximal function. Then one uses \eqref{eq:reverse} to show that, for most of the scales $r$ between $\rho_b$ and $1$, the points of high density force a certain amount of energy at distances of order $r$ from them, and one adds these amounts.`
NEW: delete, or begin with `It seems that one can also prove` and end with `We do not give the details.`

**W6 (l. 973).**
OLD: `So $\frac12\Lambda(g)$ is the only possible limit of the potential energy.`
NEW: `So if $\int_GV_\eps(u_\eps)$ converges as $\eps\to0$, then the limit is $\frac12\Lambda(g)$.`

**W7 (l. 117).** The lemma assumes that U is smooth in G.
OLD: `holds for every single map $U$ with $|U|\le1$ and with the boundary values $g$`
NEW: `holds for every single map $U$ that is smooth in $G$, with $|U|\le1$ and with the boundary values $g$`

**W8 (l. 923), one missing reason.**
OLD: `Then $\int_GU_{x_1}\wedge U_{x_2}\,dx=\pi D$ for all $U\in H^1_g(G;\R^2)$, and so`
NEW: `Then $\int_GU_{x_1}\wedge U_{x_2}\,dx=\pi D$ for all $U\in H^1_g(G;\R^2)$; for smooth maps this is Stokes' theorem, and the general case follows by approximation, because $C^\infty(\partial G;S^1)$ is dense in $H^{1/2}(\partial G;S^1)$ for $N=2$. So`

**W9 (l. 132), one missing credit.** I found this only at 20:17 UTC, after my verdict.
[PS23, Theorem 1.1]: for solutions on a manifold without boundary, n ≥ 3, with energy O(log(1/ε)) on compact sets, a subsequence of the measures V_ε(u_ε)dx converges to a measure ≤ C(K)abs(V), where abs(V) is the concentrated part of the limit of e_ε(u_ε)dx/(π log(1/ε)). Their constant may depend on the sequence (Section 2.1: "different constants which do not depend on ε, but possibly on our sequence of solutions"; in the proof it depends on the bound of the energy). This is Theorem 2(a) for the potential in the interior. It is already in the bibliography, but it is cited only for the misprint in [BOS05]. Together with [BOS05, Proposition 1.3] it also bounds abs(∇abs(u))² in the interior. New in Theorem 2(a) remain: a constant that does not depend on g, the estimate up to the boundary, the Jacobian, the weights α < 1 and the powers p < 4.
OLD: `If $e_\eps(g)$ stays bounded as $\eps\to0$, then the strong convergence`
NEW: `In the interior, for $N\ge3$ and for all solutions with energy $O(\log(1/\eps))$, Pigati and Stern proved that, for a subsequence, the limit of the measures $V_\eps(u_\eps)\,dx$ is bounded by a constant times the concentrated part of the limit of the measures $e_\eps(u_\eps)\,dx/\log(1/\eps)$ \cite[Theorem~1.1]{PS23}. For the potential this is an interior version of Theorem~\ref{thm:2}(a); the constant there may depend on the sequence. If $e_\eps(g)$ stays bounded as $\eps\to0$, then the strong convergence`

**Optional.**
- L. 153. OLD: `By a theorem of Modica \cite{Mod85} the energy of such a solution in $B_R$ is at least $cR^{N-1}$.` NEW: `By a gradient bound of Modica \cite{Mod85} and Pohozaev's identity the energy of such a solution in $B_R$ is at least $cR^{N-1}$.` ([Mod85] contains the gradient bound, not the growth.)
- L. 128. [BOS05, Corollary 1.4] prints the weight abs(1+log d)^{-1}, which is infinite for d = 1/e. Their proof gives (1+abs(log d))^{-1}. I would write the second form. (Paper 1 has the printed form, too: `v-install-3b.tex`, l. 160.)
- L. 32 (text on the provenance) still contains the place holder "[Sentences on the two audits of this paper: to be inserted.]". It must be replaced or deleted before the paper is installed.

## G. Answers required by the protocol

1. **Claim as stated.** Theorem 1: for all N ≥ 2, all smooth bounded G ⊂ R^N, all g ∈ H^{1/2}(∂G;S¹), all ε ∈ (0,1) and all minimizers, the integrals of V_ε, abs(∇abs(u_ε))², abs(Ju_ε), (1-abs(u_ε)²)^α abs(∇u_ε)² (α > 0) are at most C(1+‖g‖²), and the integral of abs(∇u_ε)^p over {d > ε} (p > 2) is at most Cε^{2-p}(1+‖g‖²). Theorem 2: for fixed g these quantities are comparable to Λ(g) and to each other in the limit.
2. **Does it answer the question?** The Open Problems 1 and 4 of [BBM04] are the case N = 3 and are answered in paper 1. Paper 2 is an extension. The open problems ask for bounds "as ε → 0" with a constant that may depend on g; Theorem 1 gives more. No hypothesis was added (∂G need not be connected).
3. **Step-by-step check.** Parts A–E: no GAP, no ERROR in a proof.
4. **Computations.** `audit/C/p2c_sec6.py` (exponents, Poincaré's formula, constants) and `audit/C/p2c_v2.py` (derivative of the minimal energy, Lemma 8.3 for U(z) = z, ∫det = πD, counterexample W1, Modica's equality and growth for the kink, (8.3) and (8.7) for the radial minimizer). Outputs: `p2c_sec6_out.txt`, `p2c_v2_out.txt`. All assertions passed. These are tests, not proofs.
5. **Literature.** Opened and compared by me, as far as they are quoted: BBM04, BBO01, BOS05, ABO05, MRV21, PS23 (TeX source), Bre94 (p. 229–234), HKL88 (Lemma A.1), GL1 (current file). Only in part: Mod85 (introduction, text extract), Brezis–Merle–Rivière 1994 (Theorem 1 and the remarks after it), Stern 2021 (appendix, (A.14), (A.15), text extract), LP24 ((3.2)). Not opened: see B(f).
   Short web search for Theorem 1 and Theorem 2, 20:15–20:18 UTC, six queries. Nearest results: [PS23, Theorem 1.1] (W9); Canevari–Fu–Wang, arXiv:2606.27691, Theorem C (N = 3, potential up to the boundary, but finite fundamental group, so not S¹, strongly convex domains, finitely many singular points; it is cited in paper 1); arXiv:2605.04442 (N ≥ 3, finite fundamental group, no such bound in the main theorem); arXiv:2606.04615 (limits that are smooth harmonic maps); arXiv:2611.37912 (pinned model without vortices, other boundary conditions). This search has a limited depth; it is not a proof of novelty.
6. **Verdict.** VALID WITH MINOR FIXES (W1–W9).

## H. After my verdict: comparison with the other reports

**Auditor B (AUDIT-EXT-B.md, Section 11).** Same verdict for every theorem, lemma and proposition. B and I found the following points independently of each other: the limit of the potential for N = 2 (B: W1, here W3); the shell as a counterexample to l. 119 and 958 (B: W4, here W2); "smooth in G" (B: W3, here W7); the weight in l. 128 (B: W5); the misprint in the example after Definition 3.3 of [MRV21].

| Only in B's report | My check |
|---|---|
| W2, l. 58: for N = 2 the curve ∂G has no subsets of codimension two | Right. |
| W6, l. 128: hypothesis of [BBO01, Proposition 1] | Right, compared with (H2.1), (H2.2). |
| W7, l. 132: g may jump where "near a point" ends | Right. |
| W8: credit to Stern for closed manifolds | Right, with two corrections. (A.15) bounds abs(∇abs(u)²)², not abs(∇abs(u))² (I compared a text extract of the published article). This implies the bound of abs(∇abs(u))², but the sentence says "explicitly". And after this insertion the next sentence "Up to the boundary they obtained …" refers to the wrong author: write `Up to the boundary Bethuel, Orlandi and Smets obtained`. |
| W10: the limit in (1.6) exists for N = 2, too | Right. |

Only in my report: W1 (false sentence in Section 9.5), W4, W5, W6, W8, W9, and the remark on [Mod85] in l. 153.

**One patch for all points.** `audit/C/v2-fixes-BC.diff` contains the fixes of B (`audit/B/paper/v2-fixes-B.diff`, with the two corrections in the table) and mine: W1–W9 and the remark on l. 153. For W3 it uses B's shorter text; for W5 it deletes the two sentences. It was made by `audit/C/p2c_fixes_v2.py`, which checks that every old text occurs exactly once. The patched file has 25 pages and compiles without undefined references and without overfull boxes. Apply it to a copy of v2.tex with `patch copy.tex v2-fixes-BC.diff`; the result has the sha256 fa0b781a49eb6d629af28a24c63157316f7c62bbd0bb81e18e6349e3294bc667. It does not change the place holder in l. 32.

**Auditor A (AUDIT-EXT-A.md).** The object was the first text, not the paper. All statements VALID. Nothing contradicts my results.

**Text on the provenance (l. 32).** I compared every sentence with the headers and the verdict lines of AUDIT-EXT-A.md, AUDIT-EXT-B.md, BLIND-N.md, BLIND-B2.md, BLIND-LIM.md, P181/BLIND-B-1.md, P181/BLIND-C-2.md, P178/BLIND-D-1.md and with ADDENDA.md. All sentences agree with these files, also those about hints and about the facts that were given. I did not audit the blind proofs themselves.
A possible text for the place holder: `The present paper was then read line by line by two AI referees, one of whom had also been a referee of the first text. They found no error in the proofs. A few sentences in the introduction and in Section~\ref{sec:remarks} were corrected, and the convergence of the potential for $N=2$ in Section~\ref{subsec:mean} was added.` (This is true only after the fixes have been made. One should not write that the other referee had never seen the first text; see the head of this report.)

## I. Version 3: the diff v2 → v3

**Object.** `/home/ubuntu/work/build/p181ext/versions/v3.tex`, sha256 f96714eba66bf5887ea7d23875ca803d7da8558561d069b453c146b17ea36873, 1069 lines, 26 pages. Frozen copy: `audit/C/paper2-v3-frozen-f96714eb.tex`. Line numbers in this part belong to version 3.
**How I compared.** I read all 24 hunks of the diff v2 → v3. I also applied the common patch `v2-fixes-BC.diff` to v2 and compared the result with v3. The remaining 17 hunks are the text that no auditor had seen; everything else is exactly the common patch.
**Not read before this verdict:** the findings of auditor B on version 3. One exception: when I looked up Section 11.3 of AUDIT-EXT-B.md for the attribution of Lemma 6.4, the search also showed one line of B's answer on the provenance ("4. … TRUE"). My answer on this sentence had been fixed before.

**Verdict: VALID.** I found no error in the mathematics of the diff. One sentence about a source must be changed (l. 134). One change is optional (l. 981).

### I.1 The new places

| Line | Content | Result |
|---|---|---|
| 786 | plane waves with M² = log(1/ε), also with CE in place of 1 | Correct. V = ε²k²/4 and E = O(k). The left side of (7.6) is about abs(B_{3/4})k^{p/2}. The right side with CE is C_p(ε^{4-p}k²abs(B_{4/5})/4 + CE) = O(k) for p < 4, and p/2 > 1. The condition 0 < M < 1/ε holds. The conjecture is quoted correctly ([BOS05], p. 331, after (3.11)). No change needed: a fixed large M already gives both statements, since M^p beats M². |
| 923 | "For smooth g this is Stokes' theorem, … by approximation" | Correct. For N = 2, C^∞(∂G;S¹) is dense in H^{1/2}(∂G;S¹). If g_n → g, add the harmonic extension of g_n − g to U; then both sides converge. The misprint after Definition 3.3 is really in arXiv:2008.13512v2. |
| 975–979 | (9.3), and the limit for N = 2 | Correct; see I.2. |
| 975 | credit to Lefter and Rădulescu | Correct; see I.3. |
| 981 | "if and only if", for every N | Correct; see I.2. |
| 984 | (8.3) for all solutions with abs(u) ≤ 1 in G and abs(u) = 1 on ∂G | Correct. The proof uses only that 1 − abs(u)² is in H¹₀ ∩ L^∞, and the weak equation. |
| 948 | Λ(g) > 0 for a map of degree one around a small (N−3)-sphere | Correct. Half-spheres in the normal 3-spaces, the coarea formula, and Theorem 2(a). These g are in H^{1/2}, because abs(∇g) ≤ C/dist. |
| 153, 728 | the monotonicity formula of Modica | The attribution is correct. Villegas, arXiv:2003.04400, Theorem 2.2, quotes [Mod89] with exactly this formula and with the lower bound c₀R^{N−1} for R ≥ 1. [Mod85, Theorem II] is still cited in l. 725. |
| 128 | Stern; Bethuel, Orlandi and Smets; Bethuel, Brezis and Orlandi | Correct. The bound is for abs(∇abs(u)²)², as in Stern (A.15). The weight (1+abs(log d))^{−1} is not larger than the printed one, so the statement follows from [BOS05, Corollary 1.4]. |
| 132 | Pigati and Stern; the example with exp(2πi r^{−α}) | Correct. g is continuous at r = 1 (g = 1 there). |
| 58, 122, 134 (first part), 960, 988, 32 (last addition), 46, bibliography | wording, credits, new entries [LR96], [Mod89] | Correct, except the end of l. 134; see I.4. |

### I.2 Section 9.4 (l. 973–981), every step

1. [MRV21, Theorem 7.3(vi)]: every sequence ε_n → 0 has a subsequence along which e_ε(g) − E_sg(g)log(1/ε) converges, and the limit is the number W_min of (7.19). This number depends only on G and g. The theorem is for g in H^{1/2} and for bounded planar Lipschitz domains; they need not be simply connected. The energies are normalized in the same way. For S¹ the factor E_sg(g) is the infimum of πΣd_i², so it is π abs(D) = Λ(g). Hence the whole family converges, and (9.3) follows for every fixed λ > 0.
2. e_{λε}(g) − e_ε(g) ≤ (λ^{−2} − 1)v(ε) is the first inequality of the section with s = ε and t = λε; this is allowed if ε and λε are in (0,1).
3. λ < 1: the factor λ^{−2} − 1 is positive, so liminf v ≥ Λ(g)log(1/λ)/(λ^{−2} − 1). λ > 1: the factor is negative, so limsup v ≤ the same expression. For λ → 1 it tends to Λ(g)/2 from both sides.
4. "If and only if", for every N. If (9.3) holds for all λ, use step 3. If v converges, then the limit is Λ(g)/2 by (9.2), and (9.1) gives e_{λε} − e_ε = 2∫_{λε}^{ε} v(t)dt/t → Λ(g)log(1/λ). If λ > 1, the integral has the opposite sign, and the result is the same.
5. That the question remains for N ≥ 3 is not an oversight: (9.1), (9.2) and the concavity of the minimal energy as a function of ε^{−2} do not exclude oscillations of v (`p2c_v3.py`, item 3).

Remark for l. 981 (optional change). "For N ≥ 3 we do not know whether this is true" means: for every g. For some g it is true:
- if Λ(g) = 0, by Theorem 2(d);
- for N = 3, G = B_1 and g(x) = x'/abs(x') with x' = (x_1,x_2). Let ρ(z) = (1−z²)^{1/2}, and let I(δ) = π log(1/δ) + γ + o(1) be the minimal energy in the unit disc for the data e^{iθ}. Slices give e_ε(g) ≥ ∫ I(ε/ρ(z))dz. For the upper bound take a map w in the plane with w = x'/abs(x') for abs(x') ≥ R and with E_1(w;B_R) ≤ π log R + γ + η, and use w(x'/ε) outside of two balls of radius 4Rε around the poles; in these balls an extension with energy C(R)ε exists. So e_ε(g) = 2π log(1/ε) + 2γ + π∫log ρ dz + o(1). This is (9.3), and v(ε) → π = Λ(g)/2.

### I.3 The credit in l. 975

I downloaded [LR96] from numdam.org and read the setting (p. 172), Theorem 1 (p. 174) and Theorem 2 with its proof (p. 178–180) in the page images. Setting: G smooth, bounded, simply connected, star-shaped; g smooth with degree d > 0. Theorem 2 (p. 179): (1/(4ε_n²))(1−abs(u_{ε_n})²)² w → (π/2)Σδ_{a_j} weakly* in C(\overline G)'. The test function 1 gives the total mass πd/2 = Λ(g)/2. On p. 178 the authors write that they generalize a result of [BBH94]. The theorem is stated for the sequence of Theorem 1 there. For star-shaped G and w = 1 every sequence has such a subsequence: this is how [MRV21] describe the result of [BBH94] (after their Theorem 7.3). For d < 0 take the complex conjugate, and for d = 0 the energies are bounded. So "For smooth g and star-shaped G this is known" is right. The bibliographic data are right.

### I.4 Exact texts

**Required, l. 134.** CHANGES-v2-v3.md says that the original of [Mod89] was not accessible and that the formula was compared with Villegas, arXiv:2003.04400, Theorem 2.2. But l. 134 says that the author has seen the abstract or the first page of [Mod89]. The true source must be named. (There is a public abstract, but it does not contain the formula. So the new text is better also if the author has seen the abstract.) [LR96] is added because l. 975 quotes [BBH94] after it.

OLD: `We quote \cite{BBH94} after \cite{Bre94,Mir94}, \cite{Str93,Str94} after \cite{Bre94,GL1}, and \cite{San98} after \cite{MRV21}. We have seen only the abstracts or the first pages of \cite{BBBO01,BOS04,CM95,CM96,Mir94,Mod85,Mod89}.`

NEW: `We quote \cite{BBH94} after \cite{Bre94,LR96,Mir94}, \cite{Mod89} after S.~Villegas, arXiv:2003.04400, Theorem~2.2, \cite{Str93,Str94} after \cite{Bre94,GL1}, and \cite{San98} after \cite{MRV21}. We have seen only the abstracts or the first pages of \cite{BBBO01,BOS04,CM95,CM96,Mir94,Mod85}.`

The formula itself is proved in the paper (l. 724–728), so no proof depends on this source.

**Optional, l. 981.**

OLD: `For $N\ge3$ we do not know whether this is true.`

NEW: `For $N\ge3$ we do not know whether this is true for every $g$.`

The required change is in `audit/C/v3-fixes-C.diff`. With both changes and with the planned text in l. 32 the paper has 26 pages, no overfull boxes and no undefined references (`p2c_fixes_v3.py`, output `p2c_fixes_v3_out.txt`).

### I.5 The planned sentences of the provenance (l. 32): are they true for me?

1. "The second version of this paper was read completely by two AI referees who were asked to find errors; one of them had also read the first text." **True.** I read all of version 2. (Sections 2–6.3 I had read in version 1; they are the same except l. 194 and 613.) The referee who had read the first text is B. I had printed the first 60 lines of the first text (head of this report); the sentence does not deny this.
2. "They found no error in the proofs." **True.**
3. "They corrected two statements in Section 9, one of which was also in the introduction, and proposed changes of the wording and of the credits." **True.** The two statements are my W1 (Section 9.5) and W2 (Section 9.3 and l. 119 of version 2; also found by B).
4. "Lemma 6.4 for N ≠ 3 was proposed by one of them and checked by the other." **True.** It is Section 11.3 of B's report; I checked it before I saw version 2 (Part E).
5. "Both then compared the third version with the second one." **True for me** with this part.

The sentence that is already in l. 32, "The proof that the potential energy converges for N = 2 … is due to the two AI referees of this paper, who found it independently of each other", is also **true for me**: I found W3 before I read B's Section 11 (except 11.3).
"All these agents use the same AI model": I cannot check this.

### I.6 Computations

`audit/C/p2c_v3.py`, output `p2c_v3_out.txt`; all assertions passed. These are tests, not proofs.
(1) The quotient of the two sides of (7.6) with CE, for the plane waves with M² = k, grows like k^{p/2−1} for p = 2.2, 3, 3.8 and N = 2, 3, 4; for p = 4 and 5 it is bounded.
(2) For the radial minimizers in the disc, (9.3) and both bounds for v(ε) hold with Λ = π; v(0.005) = 1.57078, and π/2 = 1.57080.
(3) An increasing concave function that satisfies (9.1) and (9.2), while v oscillates.
(4) (8.3) for solutions that are not minimizers: f(r)e^{inθ} with n = 2, 3, and a real solution with an interface in an annulus.
(5) The two forms of the weight in [BOS05, Corollary 1.4].

### I.7 After my verdict: comparison with auditor B

I sent the verdict at 20:47 UTC and then read Section 15 of AUDIT-EXT-B.md (sections 15.1–15.5) and `audit/B/paper/fixes_v3.py`. Nothing in I.1–I.6 was changed after that, except the number of the section in I.5, item 3.
B has the same verdict (valid, no error) and asks for the same single change in l. 134. The two new texts say the same; only the order of the parts is different, so either of them can be used. The optional change in l. 981 is only in my report. B's answers on the provenance agree with mine.
