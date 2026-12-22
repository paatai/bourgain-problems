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
