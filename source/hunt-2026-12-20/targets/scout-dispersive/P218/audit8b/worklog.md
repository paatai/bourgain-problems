# Work log of the audit of Theorem G (Section 13). Times from `date -u`; only things that were really done.

- 18:24 UTC: order received. sha256 of the frozen text checked: b6e47cfe694f9b576061706f602b064f6f790ddfbae33267fc4add6f1255ca95, 159 lines.
- 18:25-18:27 UTC: `AUDIT7.md` closed (Theorem F).
- 18:27-18:34 UTC: Section 13 read completely, line by line, together with Sections 2, 11, 12, Lemma 5', Prop. 15 and Section 15 (constants). First reading: no error found. Formulas (13.2), (13.3), Lemma 36, 23', 37, (13.6), Prop. 38, Lemma 39, Prop. 40, 41 recomputed by hand. One missing sentence: with the new norm (divided differences in ONE tau_n, Lipschitz in ONE V_x) the functions are no longer Lipschitz on Pi, so the measurability of Pi and of the set E in Lemma 36(d) needs a word (they are continuous, as uniform limits).
- 18:34 `paramsG.py`: 48 conditions on the exponents (13.2 - 13.9), exact fractions, p = 1..12: all hold; no circle in the order of the constants.
- 18:36-18:37 `torusG.py`: complete tori for p = 2, 3 (5 sites, two rings, shell pair with and without resonance), p-th divided differences of all frequencies in all actions: agree with (13.5); the error is of the size I_old^p for f = t^p (factor 4 for p = 2, 8 for p = 3 when the actions are halved) and linear in the actions if f contains also t^{p+1}.
- 18:39 UTC: Bourgain and Wang 2008, p. 1-6, read again (equation, range of p, theorem, sketch).
- 18:40 `torusG2.py`: strong hierarchy of the actions, all second differences for p = 2, tiny new actions, direct integration, 60 random potentials for p = 2 and 3. All as claimed.
- 18:42 `torusG3.py`: chains with V_2 - V_3 at most 1e-3 (second alternative of Prop. 40). A first run stopped at a potential where the iteration for the torus diverged; the second run counts these cases (9 of 40 for p = 1, 1 for p = 2, 0 for p = 3).
- 18:42-18:43 `lemmasG.py`: Lemma 36 (a)-(d), Lemma 23', Lemma 37, (13.6). The first run showed a ratio 50 for Lemma 36(d), p = 1: this was my grid (step 5e-6) against delta = 1e-8; with exact roots the ratio is <= 1/3.
- 18:43-18:46 second reading of 13.1 - 13.9 with a list of possible errors: no error found. The number rho_{q-1} in (13.5) is needed for q >= 1 only, since S^(0) is empty.
- 18:47 `rotG.py`: Prop. 38(e) after the rotation for p = 1, 2, 3, with the monomials of A_1, A_2 taken out before; the numbers for p = 1 agree with `audit7b/kamF.py`. As claimed; the counterfactual (inactive monomials removed too) gives an error 7e-3.
- 18:48 Section 12 read once more line by line with p >= 2 in mind ("what is not mentioned is unchanged"): nothing is missing in the list of changes.
- 18:48 `sizesG.py`: orders of magnitude of L_0 and of the largest action for p = 1, 2, 3.
- 18:49 two web searches: Pyartli 1969, Xu-You-Qiu 1997 (Lemma 36(d)); full tori for the random equation with |u|^{2p}u: nothing earlier or parallel; Geng-Sun-Wang 2026 (abstract).
- 18:51-18:53 `AUDIT8.md` written (first verdict): VALID WITH MINOR FIXES.
