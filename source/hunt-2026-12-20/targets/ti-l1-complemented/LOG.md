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
