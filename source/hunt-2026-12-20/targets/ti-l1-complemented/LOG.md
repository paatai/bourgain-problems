# LOG: P010 (Bourgain 1981, Problem 5), target slug ti-l1-complemented

All times UTC, Monday 21 December 2026.

- 03:18 Read ATTACK_PROTOCOL.md and the sheet problems/p010-*/problem.tex; read the P019 sheet.
- 03:19 Fetched Bourgain, Compositio Math. 43 (1981) 133-144 from numdam (refs/bourgain1981.pdf, text extract
  refs/bourgain1981.txt). Problem 5 is on p. 142 (section 3, item 4), verbatim: "Let G be an uncountable compact
  abelian group and E a translation invariant subspace of L^1(G), such that E is isomorphic to L^1(G). Must E be
  complemented?" Problem 6 (Pisier) follows: E = span of Walsh functions w_S with |S| >= 2 in L^1 of the Cantor group;
  (a) is E an L1-space? (b) is E isomorphic to L^1(G)? Bourgain adds that E has the Dunford-Pettis property.
  "Uncountable" refers to G itself, not to the dual group. An infinite compact Hausdorff group has no isolated
  points, hence is uncountable (Baire), so "uncountable" is the same as "infinite"; the dual group is not mentioned.
- 03:20 Fetched Kalton-Pelczynski, arXiv:math/9610211 (refs/kp1996.pdf, refs/kp1996.txt). Read section 0 (they
  restate Problem 5), Prop. 2.1 (Lindenstrauss lifting), Prop. 2.2 (kernel of a surjection of L^1(mu), mu finite,
  onto a space containing c_0 is uncomplemented in its bidual), section 5 (Cor. 5.1: for S infinite Sidon,
  L^1_{Gamma\S} is uncomplemented in its bidual, not an L1-space; Thm 5.1: it has the Dunford-Pettis property;
  final remark: open whether every X in L^1 with L^1/X = c_0 has DPP).
- 03:21 Read (read-only) an outside scope note on P010 (refs/scope-clarifications.md). Checked its mathematical
  claims: (1) complex scalars are the standard reading; (2) complex statement for G implies real statement for G
  (complexify E; real part of a complex projection is a real projection onto E) -- correct; (3) the real statement
  for G x T implies the complex statement for G via F -> Re(e^{i theta} F) (a real isometry up to the factor 2/pi
  onto a translation-invariant real subspace of real L^1(G x T)); a real projection P gives a real projection
  J^{-1} P J of complex L^1(G) onto E, and (Q(F) - i Q(iF))/2 is then a complex projection onto E -- correct;
  (4) complemented iff Lambda in the coset ring (Rosenthal averaging + Cohen) -- correct, I re-derive it in NOTE.md.
  The Kislyakov (Ann. Inst. Fourier 38 (1988) p. 157) citation in that note belongs to its P046 section, not P010.

## Openness check (03:22-03:52, interleaved with the first attack entries below; times there are approximate)
- WebSearch: "translation invariant subspace of L^1(G) isomorphic to L^1 uncomplemented Bourgain problem";
  "L^1_Lambda isomorphic to L^1 coset ring ... Riesz set"; "translation invariant ... isomorphic to L1 not
  complemented ... coset ring"; MathOverflow variants; works citing Kalton-Pelczynski. Found only:
  Bourgain 1981; Kalton-Pelczynski 1997; W.B. Johnson, "Extensions of c_0", Positivity 1 (1997), arXiv:math/9612209
  (fetched, refs/johnson1997.*: if X is a subspace of L (L embeds in a lattice without uniform l^n_infty) and L/X
  contains l^n_infty uniformly, then X fails GL-l.u.st.); Daugavet-property papers (arXiv:1307.3629, 1309.4567)
  which are unrelated to Problem 5; Defant-Galicer-Mansilla-Mastylo-Muro arXiv:2302.00233 (sup-norm Boolean cube
  spaces; unrelated); Suarez de la Fuente arXiv:2501.12715 (GT subspaces of l_1 via quadratic forms; unrelated).
- Fetched and read: Lust-Piquard, Sem. Maurey-Schwartz 1977-78 exp. 26 (refs/lustpiquard1978.*): Thm 1.1
  L^1_Lambda has the RNP iff L^1_Lambda = M_Lambda (Lambda a Riesz set). Pisier, Compositio 37 (1978) 3-19
  (refs/pisier1978.*), section 3 (GL-property and Lambda(2) sets for L^p_F, p > 2; Lemma 3.2 uses an averaged
  Pietsch measure, the same averaging idea I use below).
- arXiv API full-text queries hit HTTP 301/429; abstracts checked by id only.
- Verdict of the check: no paper settling Problem 5 found; Kalton-Pelczynski 1997 is still the latest explicit
  discussion. Problem treated as OPEN.

## Attack
- 03:50 Reduction recalled: L^1_Lambda complemented iff 1_Lambda in B(Gamma) iff Lambda in coset ring R(Gamma).
  Known obstructions to L^1_Lambda = L^1: (a) RNP (Lambda Riesz, Lust-Piquard); (b) L^1/L^1_Lambda contains c_0
  (KP Prop 2.2); (c) L^1/L^1_Lambda contains l^n_infty uniformly (KP Thm 3.1/Cor 4.x: not GT; Johnson: no GL-lust);
  (d) Lindenstrauss lifting: if L^1_Lambda is complemented in its bidual and L^1/L^1_Lambda is an L1-space then
  L^1_Lambda is complemented; so a counterexample needs a non-L1 quotient of finite cotype.
- ~03:40 (approx.; this entry was first stamped "04:00" by mistake) Radial sets in the Cantor group Lambda_D = {w_S : |S| in D}. Exchangeable (permutation-invariant) measures
  are mixtures of Riesz products, mu^(S) = int eps^{|S|} dnu(eps). Muntz-Szasz decides when one level can be split
  off by a convolution: possible iff the parity class of that level is Muntz-sparse (sum 1/k < infty) in the
  relevant set. Consequences: if D' = N_0\D is Muntz-sparse in a parity class containing d >= 1, the quotient
  contains a complemented c_0 (KP applies); if D is Muntz-sparse in a parity class containing d >= 1, L^1_Lambda
  contains a complemented l^2. The case D = 3N_0 (|S| = 0 mod 3) is not reached: all invariant splittings fail
  (Muntz density in both parities), checked also for block-exchangeable measures.
- ~03:48 (approx.; first stamped "04:20" by mistake) New idea, works: GT + translation invariance + point-mass bound. If L^1_Lambda is GT with constant K, then
  for every finite subgroup F of Gamma, |Lambda cap F| <= K^2 theta_F, where theta_F = sup ||f||_inf/||f||_1 over
  f in span(Lambda cap F) (Nikolskii constant). Proof: u = identity of E_F = span(Lambda cap F) (L^1 norm) into L^2
  has ||u|| <= theta_F^{1/2} and pi_2(u) >= |Lambda cap F|^{1/2} (translates of the Dirichlet kernel); E_F is
  1-complemented in L^1_Lambda by the conditional expectation onto G/F^perp. Dual formula: theta_F =
  min{||Phi||_inf : Phi^ = 1 on Lambda cap F}, so theta_F <= (1 - |Lambda cap F|/|F|)^{-1} max_{x != 0} |D(x)| with
  D the Dirichlet kernel of Lambda cap F. Examples: |S| = 0 mod 3 gives theta_N <= C (sqrt 3)^N while
  |Lambda_N| ~ 2^N/3, so L^1_Lambda is not GT, hence not an L1-space and not isomorphic to L^1.
- 03:52 Tried to read Kwapien-Pelczynski, Math. Nachr. 94 (1980) 303-340 (doi 10.1002/mana.19800940118): Wiley page
  behind a Cloudflare wall; zbMATH 0435.43002 has keywords only (absolutely summing operators, translation invariant
  spaces, Sidon sets, Lambda(2)-sets), no review text. NOT read, not cited for content. Possible overlap with the
  criterion above must be checked by the auditor.
- 03:57 Search for descriptions of that paper found Lefevre-Li, "Some remarks on quasi-Cohen sets", Colloq. Math. 89
  (2001) 169-178 (fetched from impan.pl: refs/lefevre-li-2001.pdf, .txt; also a web text copy). Read sections 1-4.
  Their Theorem 2.1, (iii) => (i), applied to the factorization C_Lambda -> L^2_Lambda -> L^1_Lambda, gives at once:
  if L^1_Lambda is a GT space then Lambda is quasi-Cohen (there is mu in M_Lambda with |mu^| >= 1 on Lambda).
  The 03:48 point-mass criterion is a consequence of this (project mu onto a finite subgroup F and evaluate at 0).
  So that criterion is NOT new; from now on it is attributed to Lefevre-Li (and, via them, to the quasi-Cohen
  theory of Kwapien-Pelczynski 1980, Th. 2.1-2.2, which I have not read). Lefevre-Li assume G metrizable; I write a
  self-contained proof that needs no metrizability and replaces their Remark 1.4 (Pisier's book, Prop. 6.2, not
  read) by a direct computation with characters.
- 04:00 Consequence worth recording: Problem 5 has a positive answer for every Lambda that is not quasi-Cohen, so
  the open part of Problem 5 is about quasi-Cohen, non-Cohen sets. Kalton-Pelczynski handled the standard ones
  (complements of infinite Sidon sets).
- 04:05 Radial sets revisited with quasi-Cohen in hand. For radial Lambda_D, quasi-Cohen forces an exchangeable
  measure, hence (signed de Finetti, proved at finite level via hypergeometric vs binomial) a moment sequence
  g(k) = int eps^k dnu with g = 0 on D' and g >= 1 on D. Muntz (dense direction) kills every parity class in which D'
  is Muntz-dense and D has a level >= 2 (even) or >= 1 (odd). In the opposite case (D' Muntz-sparse in a parity
  class and some d' >= 1 in D') a Riesz-product argument gives c_0 inside L^1/L^1_Lambda, and Kalton-Pelczynski
  (Thm 3.1 + Cor 4.4) give "not GT". The two cases cover everything except 8 sets D, which are exactly the radial
  sets in the coset ring. Result: for radial Lambda, L^1_Lambda is GT iff complemented iff Lambda in R(Gamma).
  This closes the gap noted at ~03:40 (D = 3N_0 and the "long run" sets D = union [4^m, 2*4^m] are now covered).
