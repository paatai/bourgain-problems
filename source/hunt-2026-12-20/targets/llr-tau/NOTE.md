# NOTE: P217, Long-Lubotzky-Reid conjecture (llr-tau)

22 December 2026, constructor worker (AI). The full write-up is CONSTRUCTOR.md (Section 13 replaces a part of Section 7). Status:
SOLVED-CLAIM. AUDIT-C.md (Theorem C): valid with minor fixes; the fixes are made. AUDIT-AB.md (Theorems A and B): valid (B is conditional);
the changes in the text are in CONSTRUCTOR.md, Section 14. AUDIT-PAPER.md (the whole paper): Theorem 1 valid, Theorem 2 valid with minor fixes; the
fixes are made. BLIND.md: Theorem A reconstructed; Theorem B reconstructed, conditional on the preprint of Becker and Breuillard. There is no blind
reconstruction of the proof of Theorem C, and no human has checked it.

- Final version of the paper: papers/p217-long-lubotzky-reid-property-tau.tex and .pdf (28 pages). Changes since the version that was audited: next/CHANGES.md.
- Texts for the sheet, project_status.yaml, the README and the list of results: SHEET-TEXT.md.
- A gap in a quoted proof (Salehi Golsefidy-Varjú, Proposition 17), its repair, and ways around it: CONSTRUCTOR.md, Section 15, and
  next/DIRECT-ESCAPE.md (not audited).

## Statement attacked

Long-Lubotzky-Reid, J. Topol. 1 (2008), Section 4.2: "Let Γ be a finitely generated subgroup of GL(n,C) whose Zariski closure is
semi-simple. Then Γ has a co-final (nested) family L = {N_i} of finite index normal subgroups, for which Γ has Property τ with
respect to L."

Known before: Γ over a number field (Bourgain-Gamburd 2008/2009 for Γ in SL_d(Z); Salehi Golsefidy-Varjú 2012; Salehi Golsefidy,
Super-approximation I). Open part: Γ with transcendental entries, outside of the classes in CONSTRUCTOR.md, Section 12, item 2
(see also Section 14, item 1).

## Why this is not constant-chasing

The question is whether a family exists at all. No numerical constant is improved or computed.

## Plan

1. Take one specialization φ_j: A → F_{p_j} of the coefficient ring for each prime, chosen so that the j-th element of Γ survives.
2. Let N_j be the intersection of the first j kernels. Then N_j is nested and has trivial intersection.
3. Let the primes grow so fast that the gap of the product is controlled by the gaps of the factors (multiplicity argument).
4. What remains is a uniform gap for one good φ at infinitely many primes:
   - Theorem A (n = 2): Breuillard-Gamburd 2010.
   - Theorem B (all n): Becker-Breuillard, arXiv:2608.00755v1, unrefereed.
   - Theorem C (all n): most φ are good; proved from refereed inputs. The main step is due to Avni-Gelander, arXiv:2510.03492.

## Obstacles, and how they are met

- One fixed specialization to a number field loses the elements in its kernel. Hence a new φ_j for each prime.
- Property τ can fail for intersections (CONSTRUCTOR.md, Section 14, item 3). Hence the very sparse sequence of primes (Lemma 2).
- The closure may be non-connected or not simply connected. Hence the kernels are taken on Γ, and the finite groups are
  𝒢(F_p)^+ (Section 5, Lemma 3).
- For Γ with transcendental entries, a given φ: A → F_p can kill short non-trivial words. Hence a count over all φ, which shows that
  most φ do not (Section 7, Step 2).

## What to check first

Lemma 7 (Lemma 11 of the paper), and the two parts that are new since 22 December, 10:04 UTC: the criterion (CONSTRUCTOR.md, 13.4;
Proposition 15 of the paper) with (F6), and the gap over the number field (13.6; Claim 2 in Step 1 of the paper). They replace Corollary 6
and Proposition 8 of Salehi Golsefidy-Varjú. The published proofs of these two results use a theorem of Varjú whose proof has an
acknowledged error.
