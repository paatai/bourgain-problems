# NOTE: random-wave-count (P318; related P307)

22 December 2026. AI-generated working note, not refereed.

## 1. Statement that is attacked

f = random plane wave (RPW): centred stationary Gaussian field on R^2 with covariance J_0(|x-y|), so Delta f = -f.
c_LS = density of the closed components (loops) of the nodal set {f=0}. In terms of N/n (number of nodal domains over number of the
eigenvalue) the random model gives N/n -> 4 pi c_LS.

Bourgain, arXiv:1308.4422, introduction: "From a rigorous point of view, it is not unreasonable to expect further improvements related to the
application of the Faber-Krahn inequality for random models". So the wish is: a rigorous upper bound for 4 pi c_LS below the known one.

Known in the refereed literature: 4 pi c_LS <= 1/(sqrt2 pi) = 0.2251 (Swerling 1962; statement for a class of fields, with a sketch of the proof: Beliaev--McAuley--Muirhead
(BMM), arXiv:1807.10209, Proposition 1.15; complete proofs here: CONSTRUCTOR.md, Theorem 1(a) with phi = 0, and CHANGES.md, Proposition 0). Simulations: 0.0589. Prediction of Bogomolny--Schmit: 0.0624.
Known in an unrefereed working paper of 15 December 2026 (L. Eriksson, see the table; found by the auditor, missed by my search): 0.02628 < 4 pi c_LS < 0.18856.

Target here: a principle that gives (i) an exact variational formula for c_LS, (ii) strict inequality in the total-curvature bound for the
whole class of fields, (iii) an explicit certified number below 0.2251.

## 2. Openness check (Step A), 11:22-11:30 and 11:42-11:50 UTC

Read at the cited places:

| Source | What it says |
|---|---|
| Bourgain 1308.4422, introduction | sentence quoted above; mentions Krishnapur's work "within the Bogomolny-Schmit prediction by a factor" 3.604 (0.0624 x 3.604 = 0.2249, so this is the bound 0.2251), and Nastasescu's numerics |
| Bourgain 1303.2881, introduction | "Better upper bounds on sigma may be obtained by evaluation of certain geometric parameters using Kac-Rice type arguments. It was shown in particular in [K] that sigma <= 1/(sqrt2 pi) = 0.225... by computation of the expected number of horizontal tangencies to the nodal set. The same bound may be gotten from its expected total curvature (cf. [Ber])." So the case phi = 0 of our inequality is explicitly there. [Ber] = Berry, J. Phys. A 35 (2002) 3025--3038 |
| BMM 1807.10209, Prop. 1.15, Remark 1.16 and the text after Remark 1.18 | flip-point bound; "Although the bounds in the previous two corollaries can be proven by local methods (i.e. without using our analysis of saddle points) there is no scope for improving these estimates using the same methods. However it may be possible to get tighter bounds on c_LS and c_ES through Theorem 1.9 and a better characterisation of p_s-." |
| Nazarov--Sodin 0706.2409, introduction | says that Swerling's method "is based on estimates of the integral curvature of the level line". So total curvature is Swerling's own idea |
| Nazarov--Sodin 1507.02017, 1.1.3 | "huge discrepancy between the lower bounds ... and the upper bounds obtained by computing the mean number of special points in the nodal domains or in the zero set (cf. Nastasescu's undergraduate thesis)". No better upper bound |
| Beliaev, Probab. Surveys 20 (2023), arXiv:2207.13448, section 4.1 | real value approximately 0.0589; no better upper bound |
| Ingremeau--Rivera 1803.02228, Theorem 1.1 | lower bound 1.39e-4 |
| de Courcy-Ireland--Eswarathasan 2005.07179, (1.3) | c_LS <= 1/(2 pi sqrt3) = 0.0919 by all critical points, that is N/n <= 1.155; correct, but weak; not used |
| Kurlberg--Wigman 1707.00766, sections 2.4, 2.5, 3.1 | flips used only for uniform upper bounds; Question 2.3 asks whether c_NS depends on finitely many Fourier coefficients of the spectral measure |
| Rudnick--Wigman 1802.09603, 1.3 | Swerling's computation called non-rigorous; expected number of flips for arithmetic random waves |
| Sartori 2208.04208 | the constant printed there is misprinted; not used |
| McAuley's thesis | same upper bound as BMM |
| L. Eriksson, AIRR.SCIENCE ARR-2026-5EYKERMBNP98WVZJ v1, 15 December 2026 (unrefereed, AI-assisted), Theorem 1 and Section 4 | 0.02628 < lim N/n < 0.18856; same device (exact derivative along the nodal line). Found by the auditor, read by me at 12:40 UTC |

Citing lists (OpenAlex, titles only): BMM 18 works, Swerling 54, Ingremeau--Rivera 8. No title announces a better upper bound for the number of
components. The list for Nazarov--Sodin 2009 is incomplete (the second page returned an error).
Web searches for "calibration", "null Lagrangian", "exact term", "coboundary", "cancellation of flip points" together with "nodal domains",
"number of level set components": nothing relevant found.

Result: this search missed L. Eriksson, AIRR.SCIENCE ARR-2026-5EYKERMBNP98WVZJ (15 December 2026, unrefereed), who proves 4 pi c_LS < 0.18856 for the random plane wave by an argument of the
calibration type. No refereed bound below 0.2251 was found.

Not read: Swerling's paper of 1962 itself, Malevich's paper, Krishnapur's note, Nastasescu's thesis, the 2026 Springer chapter
"Related Works" (10.1007/978-3-032-29144-8_8).

## 3. Why this is not only a numerical constant

* The inequality comes from a duality: the density of loops is the mean "rate of turning" of the nodal line, that is the ergodic average of the
  curvature k along the nodal line. The total-curvature bound estimates the mean of |k| before averaging. Every exact term phi' may be added.
  With all phi the bound is an equality. So there is a hierarchy of one-point Gaussian integrals that starts with Swerling's bound and ends at c_LS.
* BMM say that there is no scope for improvement by the same methods; an added exact term is a different local method.
* It answers what a constraint of Faber--Krahn type adds (nothing, for the length of the loops; see CONSTRUCTOR.md).

## 4. Plan

1. Theorem 1: inequality for every admissible phi; exactness by the windows phi_T.
2. Theorem 2: strict inequality for every level and every C^2 field with nondegenerate Hessian.
3. Theorem 3(a): phi depending on f_{tau tau}/g and f_{tau tau tau}/g; two-dimensional certificate in ball arithmetic.
4. Theorem 3(b): phi depending on the full 3-jet; four-dimensional certificate.

## 5. Obstacles

* Every explicit phi stays far above 0.0589: the bound with a function of the N-jet decreases slowly in N (numerics: 0.1915 for functions of
  (f_{tau tau}, f_{tau tau tau})/g, about 0.166 for the 3-jet). Reaching 0.0624 by certificates is out of reach here.
* The dimension of the one-point integral grows by 2 with every further derivative.

## 6. Corrections after the audit, 22 December 2026

- **F5 (a)**, end of Section 2. Old: "Result: as far as we know, no rigorous bound below 0.2251 and no argument of the calibration type for c_LS is in the literature." This was wrong; the new text names
  Eriksson's working paper (Theorem 1: 0.02628 < lim N/n < 0.18856; Section 4: an exact derivative along the nodal line is added to the curvature). A line on it was added to the table in Section 2 and
  to "Known" in Section 1.
- **F5 (b)**, Section 3. Old: "It contradicts the feeling expressed in BMM that local methods have no scope for improvement." Replaced by the neutral sentence that stands there now.
- F1 to F4 and F6 concern CONSTRUCTOR.md; see Section 14 there.
- The plan in Section 4, item (iii) of Section 1 ("an explicit certified number below 0.2251") and items 3 and 4 were written before Eriksson's paper was known to me.
