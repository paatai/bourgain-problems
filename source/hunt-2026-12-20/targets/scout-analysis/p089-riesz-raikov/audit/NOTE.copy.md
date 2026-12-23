# P089, note: openness check, corrections to the sheet, ideas for the full question

22 December 2026, 11:40 UTC.

## 1. Openness

- Bergelson and Son, arXiv:2612.21300v1 (14 December 2026, unrefereed), Remark 5.2, quoted on the
  sheet: the question for non-algebraic θ is open.
- erdosproblems.com/996 (page edited 21 December 2026, read today) lists the related question of
  Erdős for [a^k], a > 1 real, without an answer.
- I found no paper that answers the question for some transcendental θ.

## 2. Literature that is missing on the sheet

- P. Erdős, *On the strong law of large numbers*, Trans. AMS 67 (1949) 51–56: the condition
  ‖f − s_n f‖_2² = O((log log n)^{−2−ε}) suffices. (The AMS page is behind an access check, so I
  read this only as quoted in the next two items.)
- P. Erdős, Compositio Math. 16 (1964) 52–65, pp. 57–58 (Numdam, read): the same statement; the
  guess that a power of log log log n suffices; the question for the sequence [a^k].
- N. Matsuyama, *On the strong law of large numbers*, Tôhoku Math. J. 18 (1966) 259–269 (J-STAGE,
  statements read): exponent c > 1/2 in ‖f − s_n f‖_2 = O((log log n)^{−c}) suffices.
- B. S. Ho, arXiv:2604.18535v2 (unrefereed, written with help of an AI model; introduction read):
  for general lacunary integer sequences c = 1/2 is not sufficient, so the guess of Erdős is false
  for them. This does not concern exact geometric sequences.

These theorems are stated for integer sequences. For real sequences the sheet already has
Kac–Salem–Zygmund. S. Izumi, Tôhoku Math. J. 3 (1951) 89–103, says in a footnote on p. 90 that his
theorems "hold for real n_k with trivial modification of proof".

*Added 12:20 UTC (second search, after the report of 11:37 UTC).*
- S. Takahashi, *On the distribution of values of the type Σf(q^k t)*, Tôhoku Math. J. 14 (1962)
  233–243 (J-STAGE; pp. 233–234 read): q > 1 real, a central limit theorem for f(q^k t) under
  ‖f − s_n f‖_2 = O((log n)^{−(1+ε)}). No statement on convergence a.e. under a weaker condition.
- K. Fukuyama, survey of 2012 (Kobe; text read): "Although Bourgain gave the proof when θ is an
  algebraic number, transcendental case is still open."
- K. Fukuyama, Colloq. Math. 90 (2001), pp. 295–296: seen only as a search extract; there the
  condition of Erdős is quoted in a setting with real λ_k. Not used and not cited in CONSTRUCTOR.md.
- No earlier condition with log log log for θ^n was found.

*Change of the text after the report.* CONSTRUCTOR.md was reported at 11:37 UTC. At 11:55 UTC I
changed two sentences on the literature (Section 0, "What is new", and Section 5, item 3): the
theorems of Erdős and Matsuyama are stated for integer sequences. No theorem and no proof was
changed. The copy in `audit/` is the version of 11:55 (sha256 650a52c0…). From now on corrections
are collected here and not made in the file, until the audit is finished.

## 3. Short form of the result

Every real θ > 1: convergence a.e. if Σ|f̂(k)|²(1 + log⁺log⁺log⁺|k|)² < ∞ (Theorem 1), and
A_N f = o(log log N) a.e. for all f ∈ L² (Theorem 2). The new tool is Lemma 3:
‖A_N f − A_{RN} f‖² ≤ 20(‖A_N f‖² − ‖A_{RN} f‖²) for f̂ ≥ 0.

## 4. Ideas for all f ∈ L²

(a) *Roots of integers.* Let C(θ) be the best constant in ‖sup_N|A_N f|‖_w ≤ C(θ)‖f‖_2 (f ∈ L²(T)).
Claim: C(a^{1/r}) ≤ C log log(r + 16) for all integers a ≥ 2, r ≥ 1, with C absolute. Proof: for
N = Qr, A_N f(x) = r^{−1} Σ_{s=1}^{r} Q^{−1} Σ_{q<Q} f(a^q θ^s x), so sup_Q|A_{Qr}f| ≤ r^{−1}Σ_s (M_a f)(θ^s x),
where M_a is the ergodic maximal function of y ↦ ay mod 1 (1-periodic, ‖M_a f‖_2 ≤ C‖f‖_2). Lemma 1
gives ‖(M_a f)(θ^s ·)‖_w ≤ 1.05‖M_a f‖_2. For N ≥ r use positivity, |A_N f| ≤ 2A_{r⌈N/r⌉}|f|; for
N < r use Theorem 2. (Not in CONSTRUCTOR.md; a remark only.)

*Lower semicontinuity.* For fixed M and a fixed trigonometric polynomial f,
θ ↦ ‖max_{N≤M}|A_N f|‖_w is continuous, so C(θ) is lower semicontinuous. Hence a bound
C(a^{1/r}) ≤ c for all a^{1/r} in an interval I would give C(θ) ≤ c for every θ ∈ I. With the claim
above, the only obstacle is the short averages N < r for θ = a^{1/r}.

(b) *What has to be controlled.* For f̂ ≥ 0, a long range of j on which ‖A_{2^j}f‖ is almost
constant. There A_{2^j}f and A_{2^{j'}}f are close to each other in L² by Lemma 3, but the maximal
function may be large as in Menshov's example.
