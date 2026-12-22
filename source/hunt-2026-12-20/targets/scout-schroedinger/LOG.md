# LOG (scout-schroedinger)

- 2026-12-22, 06:35-07:50 UTC: read the instructions, ATTACK_PROTOCOL.md, EXTENSION.md, all pool sheets and the
  pool entries of lit/X2.md, L01, L02, L03, L04, L13. Ideas for each problem. Numerics for P192
  (scripts in `P192-skewshift-interval/`): no common gap found.
- 07:50 UTC: arXiv sources 1811.09692, 1807.00233, 1012.5217, 1307.6867, 1101.2148, 1308.4905, 1305.0176 fetched to `refs/`.
- 07:52 UTC: read the introduction and Section 2 of 1811.09692 (Bourgain-Kachkovskiy). Their Remark 2.4(5) notes the
  bounded solution (-1)^{n_1} delta at U = 0, E = 0 and says that "some stronger versions of localization can break
  down at zero energy". Numerical sanity check `P412-fiks/dyn_check.py`: conserved quantity exact, second moment grows for u = 1,
  phase difference 1/2; no growth for u = 0 or phase difference 0.37.
- 07:55 UTC: TRIAGE.md written.
- 08:05 UTC: literature search for P412/P413 (web): no public version of [BJK]; eta pairing with spin disorder in Yu-Luo-Clark (PRB 2018). Read Jitomirskaya-Krueger (arXiv:1208.2674).
  `P412-fiks/CONSTRUCTOR.md` written (Theorems 1, 2, Corollaries 3, 4), reread, reported to the coordinator.
- 08:20 UTC: read the complete proof of Avila-Fayad-Krikorian (arXiv:1001.2878, Sections 3-5). Their threshold does not depend on the frequency, so the theorem can be applied to the m-step iterate (frequency m omega).
- 08:23 UTC: R2 written (P412-fiks/CONSTRUCTOR-2-ac.md): absolutely continuous spectrum near E = u for |u| > 4 + 4 lambda and an open set of phase differences around 1/2. Lemmas 1-3 checked numerically (cocycle_check.py).
  Corrections made while rereading the first draft: (i) Section 10 (ballistic lower bound) rewritten, the first version compared quantities of different homogeneity; (ii) a remark claimed that the leading-order criterion
  lambda|u||sin pi s| = 1 agrees with the numbers at u = 12: it does not (the bands survive up to about 1.4); it becomes accurate only for large u (band_measure_u.py); (iii) the band sums are lower bounds, not total lengths.
- 08:24-08:37 UTC: P185. Read Avila, Acta 2015 (Theorems 5, 6), Han-Lemm-Schlag, Damanik-Fillman-Zhang Cor. 1.4, Kielstra-Lemm.
  The literature search produced an apparent contradiction: Krueger, arXiv:1206.1362, claims a lower bound that is uniform in omega for a potential with my symmetry. Resolved: that proof replaces the non-selfadjoint matrix -L* - M by its
  real part (its (2.4) has complex diagonal entries), and the statement is false for r = 2, g <= 1, small omega (rigorous argument, plus multiprecision numbers at the golden mean).
  My own double precision test did not decay at omega = p/q. Cause: rounding errors near y = 1/2 (one sample); 16000-bit arithmetic gives decay. Recorded in the file.
- 08:38 UTC: R3 written and reported (P185-skewshift-lyapunov/CONSTRUCTOR.md). The sheet of P185 cites 1206.1362 as evidence: told the coordinator.
- 08:45 UTC. P311 dropped: the soft bound that comes out is exactly (0.13) of arXiv:1307.6867; the question needs more (see ATTEMPTS.md).
- 09:05 UTC. P284: complete proof that the IDS of the continuum Anderson model (any non-degenerate law of bounded support, Bernoulli allowed) and of the repulsive Poisson model is log-Hoelder continuous in every dimension, at all energies. File P284-ids-high-dimension/CONSTRUCTOR.md. Literature search done (arXiv API, web, sources read). Hostile reread done once. Reported to the coordinator.
- Next: generic / almost every potential in d >= 4 (P284, second file).
- 09:13 UTC. Coordinator: CONSTRUCTOR.md (P284, first result) is frozen; audit, blind reconstruction and paper started.
- 09:17 UTC. P284, second result: P284-ids-high-dimension/CONSTRUCTOR-2-sampling.md. For every ergodic R^d-system the IDS is continuous for almost every (hence for generic) sampling function, in every dimension; generic frequencies for all Hoelder functions.
  While rederiving the proof I saw that unique continuation is not needed: two orthonormal states with conj(phi)psi = 0 and |phi| = |psi| are already a contradiction. Hostile reread done. Reported.
- Next: P311 / P263, then P192.
- 10:36 UTC. Fixes of the three audits (P185, P284 first and second result) entered as dated sections "Corrections after the audit" with marks in the texts; proofs unchanged. Sources opened for this: Han-Schlag arXiv:2309.03423 (Theorem 1.7), Bourgain-Jitomirskaya math-ph/0110040 (Corollary 2), Simon Ann. of Math. 141 (1995), Han-Yang arXiv:1712.01782, Dietlein-Elgart arXiv:1712.03925, Klopp arXiv:0904.2891, Avron-Simon 1983 p. 377, Rojas-Molina-Veselic arXiv:1210.5623, Klein arXiv:1209.4863, Hundertmark et al. math-ph/0412078, Klein-Tsang arXiv:1408.7111.
- P192: search for a sampling function f with a common gap at rational alpha (P192-skewshift-interval/), running.
