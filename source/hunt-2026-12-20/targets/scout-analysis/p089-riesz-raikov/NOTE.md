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
  read this only as quoted in the next two items.) [Corrected in Section 5, C1 and C2.]
- P. Erdős, Compositio Math. 16 (1964) 52–65, pp. 57–58 (Numdam, read): the same statement; the
  guess that a power of log log log n suffices; the question for the sequence [a^k].
- N. Matsuyama, *On the strong law of large numbers*, Tôhoku Math. J. 18 (1966) 259–269 (J-STAGE,
  statements read): exponent c > 1/2 in ‖f − s_n f‖_2 = O((log log n)^{−c}) suffices.
- B. S. Ho, arXiv:2604.18535v2 (unrefereed, written with help of an AI model; introduction read):
  for general lacunary integer sequences c = 1/2 is not sufficient, so the guess of Erdős is false
  for them. This does not concern exact geometric sequences.

These theorems are stated for integer sequences. For real sequences the sheet already has
Kac–Salem–Zygmund. S. Izumi, Tôhoku Math. J. 3 (1951) 89–103, says in a footnote on p. 90 that his
theorems "hold for real n_k with trivial modification of proof". [This paragraph is misleading; see
Section 5, C2, C3 and C5.]

*Added 12:20 UTC (second search, after the report of 11:37 UTC).*
- S. Takahashi, *On the distribution of values of the type Σf(q^k t)*, Tôhoku Math. J. 14 (1962)
  233–243 (J-STAGE; pp. 233–234 read): q > 1 real, a central limit theorem for f(q^k t) under
  ‖f − s_n f‖_2 = O((log n)^{−(1+ε)}). No statement on convergence a.e. under a weaker condition.
- K. Fukuyama, survey of 2012 (Kobe; text read): "Although Bourgain gave the proof when θ is an
  algebraic number, transcendental case is still open."
- K. Fukuyama, Colloq. Math. 90 (2001), pp. 295–296: seen only as a search extract; there the
  condition of Erdős is quoted in a setting with real λ_k. Not used and not cited in CONSTRUCTOR.md.
  [Now read and to be cited; see Section 5, C4.]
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

## 5. Answers to the audit (22 December 2026, 13:00 UTC)

`AUDIT.md` (12:49 UTC, sha256 3240e335…47f1): VALID WITH MINOR FIXES. **I accept all nine fixes of its
Section 7, with the new texts given there.** They change no theorem and no proof. The frozen
`CONSTRUCTOR.md` (sha256 650a52c0…b3fd) is unchanged. I can enter the fixes, with marks and a last section
"Corrections after the audit", as soon as the coordinator releases the file.

### 5.1 The main point: the baseline was wrong

I wrote that for real sequences only a power of log n was known. That is wrong. Conditions with log log
were known for real lacunary sequences:

- *Erdős 1949*, Theorem 2 (scan, pp. 51–52, read; condition (4), ∫(f − φ_n(f))² = O((log log n)^{−2−ε})).
  The sequence is "an arbitrary sequence satisfying n_{k+1}/n_k > c > 1"; the proof is a sketch for integers.
- *Izumi 1951*, Theorem 1 (p. 90, read): (∫|f(x+t) − f(x)|² dx)^{1/2} = O((log log 1/t)^{−2−ε}) implies that
  Σ f(n_k x)/k converges a.e.; footnote 1 extends the theorems of the paper to real n_k. I had read the
  footnote before the report, but did not notice that Theorem 1 is a log log condition.
- *Fukuyama 2001*, p. 295 (read): "Erdős [2] relaxed the condition to ‖f − s(n,f)‖_2 = O((log log n)^{−1−ε})",
  for real λ_k with λ_{k+1}/λ_k ≥ q > 1. *Fukuyama 2000*, RIMS Kôkyûroku 1127, p. 70 (read): names
  Kac–Salem–Zygmund, Erdős and Izumi for θ that is not an integer.

So the gain of Theorem 1 is from log log|k| to (log log log|k|)², and only for exact geometric sequences.
Theorem 2 has a better comparison than I said: for every f ∈ L² the earlier bound was o((log N)^{1/2+ε})
(Erdős 1949, (7), p. 52, read).

### 5.2 The nine fixes

| Fix | Answer | What I checked myself |
|---|---|---|
| 1 baseline (Section 0) | accepted | the sources in 5.1; the derivation in `AUDIT.md`, 6.2 (Lemma 5 with K = κ_j = exp(2^{j/2}), κ_j^{1/2} = κ_{j−2}, then (11), (17)): correct |
| 2 credit (Section 0) | accepted | Gaposhkin 1977: Theorem 4A (p. 303), Corollaries 4 and 5 (p. 305) |
| 3 Erdős 1949 (Section 5, item 2) | accepted | scan, pp. 51–52. In the guess on p. 52 the exponent of log log log n is hard to read in the scan; do not quote a number |
| 4 Izumi, Fukuyama (item 3) | accepted | as in 5.1 |
| 5 numbering in Ho's version 3 (item 4) | accepted | arXiv:2604.18535v3: Theorem 1.1, Theorem 1.2, Section 8 |
| 6 stationary sequences and contractions (new item 7) | accepted | Gaposhkin 1977, also Theorem 7 (p. 316); Lifshits–Weber 2000, Theorem 1 and Corollary 2 (p. 76), Corollary 3 (p. 77), Theorem 15 (p. 94); Talagrand 1996, Theorem 1.3 (p. 782). Jones–Ostrovskii–Rosenblatt 1996 only as quoted by Lifshits–Weber, p. 77: write "quoted from" |
| 7 novelty (Section 5, last paragraph) | accepted | |
| 8 quantifier (Section 6, first item) | accepted; my sentence said more than is proved | |
| 9 sanity check (Section 7) | accepted | |

*Optional items.* (i) 20 → 9 in Lemma 3: not needed, I would leave 20. (ii) Erdős's bound next to Theorem 2: yes.
(iii) that G_{rs} ≥ 0 is not needed: yes, as a remark. (iv) `check_lemma.out` is ignored by git: a copy with the name
`check_lemma.txt` is now in the folder; the text should name this file.

One addition that I propose for fix 6: with (13), Theorem 15 of Lifshits–Weber (‖B_m − B_n‖² ≤ μ(1/m,1/n] for m ≥ n and
∫ log²(1/u)μ(du) < ∞ imply that B_n converges a.e.) gives the a.e. convergence of the dyadic averages directly. The proof in
`CONSTRUCTOR.md` does not use it. So what is new is Lemma 3 for this sequence, and Lemma 6, not the passage from (13) to a.e. convergence.

### 5.3 Corrections to this note (`AUDIT.md`, Section 8)

- C1. A free scan of Erdős 1949 is at users.renyi.hu/~p_erdos/1949-09.pdf (found by the auditor; read there).
- C2. "These theorems are stated for integer sequences" (Section 2) is not exact for Erdős 1949, see 5.1.
- C3. Izumi's Theorem 1 is a log log condition, and the footnote extends it to real n_k, see 5.1.
- C4. Fukuyama 2001, p. 295, is now read at the source and must be cited; also Fukuyama 2000, p. 70.
- C5. "For real sequences the sheet already has Kac–Salem–Zygmund" is not enough. I support the sentence that the auditor
  proposes for "Evidence" on the sheet (`AUDIT.md`, Section 8, last paragraph), whatever happens with our own result.
- C6. Ho: cite version 3 of 23 October 2026. Add Gaposhkin 1977 and the other items of fix 6. Version 3 was "revised following
  referee comments", so "unrefereed" is replaced by "preprint".
- C7 (13:27 UTC). Section 1, second item: my records show only a search-engine extract of the page erdosproblems.com/996. The
  extract mentions the question for ⌊a^k⌋ in a remark and does not say whether it is open; the date 21 December 2026 is that of the
  search engine. The site shows an access check, so I did not open it again. The claim in `CONSTRUCTOR.md` (Section 5, last
  paragraph) that the pages 995 and 996 were read "with their comments" cannot be confirmed and is withdrawn in
  `CONSTRUCTOR-corrected.md` ([fix 10]). The question for [a^k] itself is cited from Erdős 1964, p. 58, which I have read.

### 5.4 Public sentence

I agree with the accepted sentence and with the list of sentences that are not accepted in `AUDIT.md`, Section 9.

### 5.5 Files (13:27 UTC)

- `CONSTRUCTOR-corrected.md`: the text with the nine fixes of the audit and [fix 10], listed in its Section 8. No theorem and no proof
  was changed. `CONSTRUCTOR.md` stays as the audited version.
- `SHEET-TEXT.md`: texts for the sheet and the status files, compiled in a copy of the sheet.
