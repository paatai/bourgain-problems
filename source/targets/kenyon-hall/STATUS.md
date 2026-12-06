# kenyon-hall: deep status (Kenyon's "Hall's theorem for rationals" question, recorded by Bourgain)

Written 2026-12-05 12:40 PT by the deep-status worker (role: prompts/DEEP_STATUS.md).
Catalog ID: PL-035 (catalog/problem_lists.md). Scripts: targets/kenyon-hall/code/. Raw outputs and downloaded
texts: /agent/work/kenyon/ (not committed). Tags: PROVED (unaudited) = short argument written out here and checked
by me only; NUMERICAL = computation, evidence only; HEURISTIC; CLAIM = my reading of someone else's proof.

## 0. Verdict: STILL OPEN (every formulation)

- **Formulation (a)** (integers, fixed denominator): is there an absolute C such that for b/q in a suitable
  interval, b = b_1 + ... + b_k with k <= C, b_i positive integers, and every b_i/q with partial quotients <= C?
  **Open.** Nothing in the literature gives a bounded number of summands with bounded partial quotients, for
  any infinite family of q. That includes primes, the "almost all q" sense, and the 2026 Zaremba papers.
- **Formulation (b)** (rationals, free denominators): is every rational in a suitable interval a sum of two
  (or at most C) rationals with partial quotients <= C? **Open.** An independent formulation with C = 4 and
  two summands (integer parts free) is the conjecture of S. Lucas, ANZIAM J. 45(E) (2004) C921-C934. It is
  still a conjecture and has no follow-up: one citing paper, which is unrelated.
- **What changed since Bourgain (2012/2014).** The precondition Bourgain flags in MSRI 61 ("if we require
  moreover that (b, q) = 1, Zaremba's conjecture ought to be proven first") is now claimed by two unrefereed
  preprints:
  - Shkredov, arXiv:2603.14116 (v1 14 Mar 2026, v2 24 Jun 2026): Zaremba for all large primes, all large
    squarefree q and a class Z of positive density, with a large absolute constant and counts
    q^{2w_M-1-o(1)}.
  - Zhang, arXiv:2605.02518 (v1 4 May 2026, v2 8 May 2026): "Zaremba's conjecture holds", for all q, with
    "a large but an absolute bound". The proof runs inside Shkredov's framework.

  Both concern single numerators, and neither mentions sums, Kenyon or Hall. The search-engine summaries that
  say otherwise are wrong; I read both main theorems (Section 4.2).
- **Most recent source stating openness.** Kenyon's question itself: Bourgain, MSRI Publ. 61 (2014), p. 19:
  "While we are not able to contribute directly to this question, the methods from [Bourgain and Kontorovich
  2011] permit to show the following." This is the last explicit statement I found.
  For the closely related task of writing a fixed rational as a sum of two fractions with small
  partial-quotient weight: M. Ghodsi, arXiv:2607.10084 (11 Jul 2026), final remarks: "the task of writing the
  fixed rational \(h/c\) as a sum of two fractions of small partial-quotient weight is itself a question about
  fractions with bounded partial quotients, in the circle of Zaremba's conjecture".
  Chan-Kontorovich-Pak, arXiv:2505.19168 (2025) §4.1, mention that they had first intended to use "a finite
  version of the Hančl–Turek result" (a Hall-type theorem), which "turned out to be unnecessary". None of these
  answers the question.
- **New small facts established here** (Section 5), all PROVED (unaudited) or NUMERICAL:
  1. Archimedean constraints. In reading (a) with summands b_i < q, the literal window [q/4, 3q/4] is
     impossible when A <= 7, for all large q.
  2. A counting lower bound for almost all q: with partial quotients <= 2 at least 16 summands are needed, and
     with <= 3 at least 3.
  3. A Korobov-regime analogue that holds now. For large primes q, every b in [q/4, 3q/4] is b_1 + b_2 with
     max partial quotient of b_i/q < 10 log q. Proof: Aistleitner-Borda-Hauke Thm 3 plus pigeonhole.
  4. A transfer lemma: (a) for almost all q with a power-saving exceptional set implies (b) for all rationals.
  5. Formulation (b) with two summands fails for C = 3. Proof: Diviš's theorem plus a closure argument, and
     explicit certificates in exact arithmetic: 23/37 (standard expansion), 45/73 (semigroup convention).
- **Numerics (q <= 2.6e5).** The windows tested are the middle half of each k-fold range.
  - Bound 5: two summands cover the window for all sampled primes q >= 1.6e4.
  - Bound 4: three summands cover it for all 96 sampled primes.
  - Bound 3: four summands cover it for 59/60 sampled primes q >= 8000. Three summands leave 0.1-0.4%
    exceptions at q ~ 1e5-2.6e5.
  - Bound 2: hopeless in range.
  - Lucas's conjecture: every rational with denominator <= 40 has >= 1166 representations.

Entry for OPEN_STATUS.md (protocol format):

```
### PL-035  Kenyon's question: Hall's theorem for rationals (Bourgain CRAS 2012 / MSRI 61 2014)  -- STATUS: STILL OPEN
- Evidence: no paper proves either formulation. Closest results: Bourgain CRAS 350 (2012) Prop 1 (signed sums
  of fractions with arbitrary denominators, total partial-quotient sum <= C log q); Zaremba for all q claimed
  by unrefereed preprints (Shkredov arXiv:2603.14116, Zhang arXiv:2605.02518), single numerators only;
  Bourgain-Kontorovich (Annals 2014), Huang (GAFA 2015), Bourgain CRAS Props 2-3' (almost all q, numerators
  in residue classes), all single numerators. Variant (b) with C = 4 and two summands = Lucas's conjecture
  (ANZIAM J. 45(E), 2004), open.
- What remains: everything; even "(a) for almost all q" and "(a) for primes with partial quotients O(1) and
  O(1) summands" are open.
- Searches done: see targets/kenyon-hall/STATUS.md Section 3 (arXiv API: 24 keyword queries, 5 title queries,
  18 id lookups; Semantic Scholar citations of the CRAS note (10), Moshchevitin-Shkredov 1911.07487 (21),
  Shkredov 2603.14116 (6), Zhang 2605.02518 (0), Lucas 2004 (1, unrelated); web searches incl. MathOverflow;
  surveys of Moshchevitin 2012 and Kontorovich 2013).
- Most recent source confirming openness: Bourgain, MSRI Publ. 61 (2014) p. 19, "While we are not able to
  contribute directly to this question"; related two-fraction question called open-in-spirit by Ghodsi,
  arXiv:2607.10084 (2026).
```

## 1. Exact statements (verbatim, with location)

### 1.1 C. R. Acad. Sci. Paris, Ser. I 350 (2012) 727-730 (arXiv:1208.3402), Section 1 "Some background"

Source of text: arXiv TeX (/agent/work/arxiv/txt/1208.3402v1.txt = /agent/work/kenyon/1208.3402v1.txt,
lines 118-143). Only the layout command \hfill\break was dropped from the TeX quoted below.

> "It was shown by M.~Hall \cite{H} that every number in the interval $]\sqrt 2-1, 4\sqrt 2-4[$ is the sum of
> two continued fractions whose partial quotients do not exceed four (see \cite{H}, Th. 3.1)."

> "Recently, R.~Kenyon brought to the author's attention the problem of obtaining a result in the flavor of
> Hall's theorem for the rational numbers. There are several possible formulations. One could ask for instance
> if there is an absolute constant $C$ such that given $\frac bq\in\mathbb Q_+\cap I$, $I$ a suitable
> interval, there is a representation of $b$ as a sum of at most $C$ positive integers $b_i$ such that each of
> the fractions $\frac {b_i}q$ has its partial quotients bounded by $C$. To be mentioned here is the (still
> unsolved) conjecture of Zaremba, according to which for all $q\in\mathbb Z_+$, there is some $(b, q)=1$ such
> that $\frac bq$ has partial quotients bounded by five (or some absolute constant). Alternatively, one can ask
> if any element in $\mathbb Q_+\cap I$ is sum of two (or at most $C$) rationals with partial quotients
> bounded by $C$. While we will leave these questions unanswered here, our aim is to prove the following
> property in a similar spirit."

Proposition 1 (same source, lines 132-141, exact TeX):

```
{\bf Proposition 1.}
{\it There is an absolute constant $C$ such that any rational $\frac bq\in]0, 1[, (b, q)=1$, admits a representation as a finite sum
\begin{equation}\label{1.1}
\frac bq =\sum_\alpha \pm \frac {b_\alpha}{q_\alpha} \qquad (b_\alpha, q_\alpha)=1
\end{equation}
such that
\begin{equation}\label{1.2}
\sum_\alpha\sum_i a_i\Big(\frac {b_\alpha}{q_\alpha}\Big) \leq C\log q
\end{equation}
where $\{a_i(x)\}$ denotes the sequence of partial quotients of $x\in ]0, 1[$.}
```

Then: "As R.~Kenyon points out, a statement of this kind may be viewed as a measure of complexity of rationals of
given height." Acknowledgement: "The author is grateful to R.~Kenyon for bringing these questions to his
attention." (The abridged French version, lines 104-108, states the proposition without the signs ±.)

### 1.2 J. Bourgain, "Some Diophantine applications of the theory of group expansion", in *Thin groups and superstrong approximation*, MSRI Publ. 61 (2014), p. 19

Source of text: pdf text (/agent/work/kenyon/msri61_bourgain.txt, lines 1212-1251). The pdf extraction garbles
mathematical symbols ("b=q 2 Q \I" for b/q ∈ Q ∩ I, ".b; q/ D 1" for (b, q) = 1, "N 1 c" for N^{1−c}). Those
symbols are restored below; the words are verbatim.

The paragraph opens, right after the major-arc discussion of Zaremba (p. 19):

> "It turns out that the error in (5-12) may be further reduced to N^{1−c} for some c > 0. This stronger
> statement has some additional interest in the context of some questions proposed to the author by R. Kenyon
> (private communication) and related to extensions of Hall's theorem on sums of continued fractions."

So Bourgain himself ties a power-saving exceptional set to Kenyon's questions; compare the transfer lemma in
Section 5.4. It continues:

> "A natural problem would be to obtain a result of the flavor of Hall's theorem for the rational numbers.
> There are several possible formulations. One could ask for instance if there is an absolute constant C such
> that given b/q ∈ Q ∩ I, I a suitable interval, there is a representation of b as a sum of at most C
> positive integers b_i such that each of the fractions b_i/q has its partial quotients bounded by C. Of
> course, if we require moreover that (b, q) = 1, Zaremba's conjecture ought to be proven first. While we are
> not able to contribute directly to this question, the methods from [Bourgain and Kontorovich 2011] permit to
> show the following."

It is followed by Theorem 23 [Bourgain 2012], which is CRAS Prop. 1 (with the signs ±).

### 1.3 Hypotheses and normalizations (what must be fixed before any attack)

- Notation. R_A = rationals in (0,1) with all partial quotients <= A. Z_{q,A} = {1 <= b < q : b/q in R_A}.
  For composite q this allows non-reduced b/q; formulation (a) does not ask for (b_i, q) = 1.
- **Convention.** In the standard expansion (last partial quotient >= 2), "partial quotients <= A" is
  *strict*. In the semigroup convention of Bourgain-Kontorovich (matrices [[0,1],[1,a]], a <= A) the last
  partial quotient may also be A+1. Lucas's F'(m) also allows this. The difference matters for small A (e.g.
  23/37 = [0;1,1,1,1,1,4] = [0;1,1,1,1,1,3,1]); it is irrelevant for "some absolute C".
- **Integer parts.** In (a), positive integers b_i with b_i/q of bounded type. If b_i < q is required
  ("strict reading"), Archimedean constraints apply (Section 5.1). If b_i/q may have integer part (counted as
  a_0 <= C or free), the problem reduces to covering residues: b ≡ sum of z_i mod q with z_i in Z_{q,A}, plus
  a choice of integer parts ("mod-q reading"). In (b), Lucas's version (integer parts free) is the "mod 1"
  version.
- **"I a suitable interval"**: the interval may be chosen. In the strict reading it must avoid 0 and lie
  where the k-fold sums of C_A (the Cantor set of bounded type) cover (Section 5.1).
- **Single constant.** Bourgain uses one C for both the number of summands and the partial quotients.
- Note: the MSRI wording says b/q ∈ Q ∩ I; the CRAS wording says Q_+ ∩ I. Only CRAS states variant (b).

### 1.4 Lucas's independent formulation of (b) (ANZIAM J. 45(E) (2004) C921-C934, "On using bounded continued fractions to represent reals")

Source: journal pdf text (/agent/work/kenyon/anziam932.txt, lines 333-336 and 396-397). In the extraction,
"F 0 (m)" is the rendering of F′(m).

> "Let us define the set of finite bounded continued fractions F 0 (m) as the set {[b0 ; b1 , b2 , . . . , bn ]
> : n ∈ N, b0 ∈ Z, bi ∈ N and 1 ≤ bi ≤ m for 1 ≤ i ≤ n} . Can every rational x/y (x, y ∈ N) be represented as
> a sum of two elements from F 0 (4)?"

> "This behavior is typical of every example considered, and we conjecture that not only does Q = F 0 (4)+F 0
> (4) , but that the number of representations of each rational is infinite."

Lucas's examples include "4/17 + 2/3 = [0; 4, 4] + [0; 1, 2]" for 46/51 and "13/12 = 1/3 + 3/4 = [0; 3] + [0;
1, 3]". His Table 2 shows that the cumulative number of representations of 46/51 grows roughly linearly in the
common-denominator multiple n (297 at n = 100). He does not cite Bourgain or Kenyon; the paper predates them.
Semantic Scholar (DOI 10.21914/anziamj.v45i0.932, queried today) lists one citing paper: Lakner, Petek, Škapin
Rugelj, "Different bases in investigation of ∛2" (2011), which is unrelated.

## 2. Why each nearby result does not answer the question

| Paper | What it proves | Why not Kenyon |
|---|---|---|
| Bourgain CRAS 2012, Prop 1 | b/q = signed sum of fractions with *different* denominators, total partial-quotient sum <= C log q | unbounded number of summands, different denominators |
| Bourgain CRAS 2012, Props 2, 3, 3' | for q outside a set of size N^{1-c}: a numerator b with b/q in R_A, even with b ≡ β mod d (d < N^c) | single numerators |
| Bourgain-Kontorovich, Annals 180 (2014) | Zaremba (A = 50) for density-one q | single numerators |
| Huang, GAFA 25 (2015); Frolenkov-Kan; Kan | A = 5 density one; A = 4 positive density | single numerators |
| Magee-Oh-Winter (Crelle 2019); Bourgain-Kontorovich-Magee | uniform congruence counting for Zaremba semigroups | counting tool |
| Moshchevitin-Murphy-Shkredov, Israel J. Math. 238 (2020) | upper bound p^{2w_M-1+ε(1-w_M)} for #Z_{p,M}, M >= M_0(ε) | upper bound only, large M |
| Moshchevitin-Murphy-Shkredov, arXiv:2212.14646 (2022) | a numerator with partial quotients O(log p/log log p), p prime | single numerators |
| Aistleitner-Borda-Hauke, arXiv:2210.14095 (2022) | fixed-N tail bound for the maximal partial quotient (Thm 3) | single numerators; but yields Section 5.3 |
| Shkredov, arXiv:2603.14116 (2026) | Zaremba for q in class Z (large primes, large squarefree, ...), counts | single numerators |
| Zhang, arXiv:2605.02518 (2026) | "Zaremba's conjecture holds" | single numerators |
| Moshchevitin-Shkredov 2021 (modular Zaremba); Lyamkin 2022; Kan 2023-2026 | denominators or continuants in residue classes | not about sums of numerators |
| Lucas 2004 | conjecture + algorithm + numerics for (b), C = 4 | conjecture only |
| Aldenhoven, MSc thesis (Radboud, 2012), Thm 5.3.2: "Every rational number is representable as the sum of two periodic (irreducible) con tinued fractions of RCF4." | rationals as sums of two quadratic irrationals of bounded type | summands irrational |
| Bosma-Brouwers arXiv:2503.15097; Gayfulin-Nesharim arXiv:2511.11832, 2507.04521; Shulga arXiv:2411.17379 | Hall-type theorems for nearest-integer CFs (NICF_5 + NICF_5 = R), Laurent series, diverging and large partial quotients (Cusick's conjecture) | real / function-field analogues, not rationals |
| Chan-Kontorovich-Pak 2025; Chan-Heilman-Panova 2026; Ghodsi 2026 | use Bourgain Prop 1 / Zaremba as tools | mention the circle of questions only |

## 3. Searches done (every query I can reconstruct)

The first part of this session's log was compacted. arXiv queries are reconstructed exactly from saved logs.
Web queries made before the compaction are listed by topic; their exact wording is not recoverable.

- **arXiv API** (export.arxiv.org/api/query, sorted by submission date, up to 200 hits each; script
  code/arxiv_search.py; logs /agent/work/kenyon/arxivq*.log):
  - batch 1: `abs:Kenyon AND abs:"partial quotients"` (0); `abs:"Hall" AND abs:"partial quotients" AND
    abs:rational` (0); `abs:"sum of two" AND abs:"partial quotients"` (3); `abs:"sums of continued fractions"`
    (2); `abs:"Zaremba" AND abs:"sumset"` (0); `abs:"Zaremba" AND abs:"sum"` (3); `abs:"bounded partial
    quotients" AND abs:"sum of"` (6); `ti:"Hall" AND ti:"continued fractions"` (1); `abs:"Hall's theorem" AND
    abs:"continued fraction"` (0).
  - batch 2: `ti:Zaremba` (25); `abs:Zaremba AND abs:conjecture AND abs:"continued fraction"` (28);
    `abs:"partial quotients" AND abs:"sumset"` (0); `abs:"partial quotients" AND abs:"additive"` (8);
    `abs:"continued fraction" AND abs:"Cantor sets" AND abs:"sum"` (5); `abs:"bounded partial quotients" AND
    abs:rationals` (8); `abs:"bounded partial quotients" AND abs:"fixed denominator"` (0); `abs:"Bourgain" AND
    abs:"partial quotients"` (7).
  - batch 3: `abs:Hall AND abs:Zaremba` (1, irrelevant); `abs:"sum of two continued fractions"` (1: Shulga
    2411.17379, sums S(k)+S(k) of *large*-quotient sets); `abs:"sums of two continued fractions"` (same);
    `abs:"finite continued fractions" AND abs:sum AND abs:bounded` (0); `abs:"Zaremba" AND abs:"numerators"`
    (12, physics noise plus Cohen 1608.08690); `abs:"continued fraction" AND abs:"bounded partial quotients" AND
    abs:"denominator q" AND abs:sum` (0); `abs:"Cantor set" AND abs:"partial quotients" AND abs:"arithmetic
    sum"` (1, irrelevant).
  - batch 4-5 (title lookups): `ti:"Popular products"` (1808.05845), `ti:"modular form of Zaremba"`
    (1911.07487), `ti:"Independent sets and continued fractions"` (2604.19094), `ti:"Effective resistance in
    planar graphs"` (2505.19168); later `ti:overlap AND ti:linear AND ti:extension AND ti:ratios` (Ghodsi
    2607.10084, published 2026-07-11).
  - id_list lookups (abstracts read): 2605.02518, 2401.01860, 2511.11832, 2507.04521, 2411.17379, 2503.15097,
    2512.11357, 1911.07487, 2212.14646, 2310.09801, 2604.19094, 2505.19168, 2310.11279; 2611.40197,
    2611.13459, 2610.16530, 2108.00545; 2603.14116. Full sources downloaded: 1208.3402, 2603.14116, 2605.02518,
    1808.05845, 2604.19094, 2607.10084; pdf texts of 2505.19168, 1202.4539, 1208.5460, MSRI 61 chapter, Lucas
    2004. HTML full texts via web fetch: arXiv:2210.14095 (ABH), Astels Trans. AMS 2000, Aldenhoven thesis.
- **Semantic Scholar citation API**:
  - citations of arXiv:1208.3402 (CRAS note): 10 papers. These are Chan-Heilman-Panova 2026, Chan-Kontorovich-
    Pak 2025, Sarkar 2021, Magee-Oh-Winter 2016/2019, Magee-Oh-Winter 2014, Bourgain-Kontorovich 2011,
    Oberwolfach report 2020, Bourgain-Kontorovich-Magee 2016, and Bourgain 2013 (= the MSRI chapter). None
    answers the question.
  - citations of 1911.07487 (Moshchevitin-Shkredov): 21, all single-numerator/modular Zaremba or tools.
  - citations of 2603.14116 (Shkredov): 6. These are Zhang 2026, Chan-Heilman-Panova 2026, Chaudhary-Khandelwal
    2026, McKemmie 2026, Kadyrov-Kazin-Orynbassar 2026, J. Lee 2025. None is about sums.
  - citations of Lucas 2004 (DOI:10.21914/anziamj.v45i0.932): 1 (Lakner-Petek-Škapin Rugelj 2011), unrelated.
  - citations of 2605.02518 (Zhang): 0 in the one successful call; two other attempts were rate-limited.
  - citations of DOI:10.1134/S0001434625602771 (Kan, "Around Zaremba's Conjecture", Math. Notes 2025): 0.
  - citations of 2212.14646 (MMS 2022): rate-limited (HTTP 429) on both attempts. Covered instead by the
    1911.07487 citation list (which contains it and its successors), the arXiv queries and web search.
- **Web search** (general engine, read-only). The exact wording is not recoverable: the pre-compaction log is
  not accessible. The queries below are approximate, listed by topic.
  - Bourgain + Kenyon + partial quotients + sums of rationals (several variants). Results: only the CRAS note,
    the MSRI chapter and their citing papers.
  - Lucas + bounded continued fractions + sum of two rationals + conjecture, with follow-ups. Results: Lucas's
    paper only.
  - 2026 preprints on sums of Zaremba numerators with a fixed denominator (Shkredov, Zhang, Hall's theorem for
    rationals, Kenyon). The engine's own summaries claimed that Zhang answers the question and that Lucas's
    conjecture is proved; both claims are false on reading the papers.
  - MathOverflow: rational number as a sum of two fractions with bounded partial quotients and the same
    denominator. Results: one unrelated MathOverflow question (389168), Lucas's paper and Aldenhoven's thesis.
  - Zaremba numerators + "sum of two" + fixed denominator + every residue + additive basis. Nothing relevant.
- **Full texts / main theorems read**:
  - CRAS note (TeX, whole) and MSRI 61 chapter (Section 5).
  - Shkredov 2603.14116 (TeX: cor:Zaremba, class Z, theorems t:main, t:Larcher, t:main_new, t:Zaremba,
    Problem pr:correct_a, Appendix).
  - Zhang 2605.02518 (TeX: introduction, theorem `main`, theorem `count`).
  - MMS 1808.05845 (TeX, Section 2), ABH 2210.14095 (Thms 1-5), Lucas 2004 (whole).
  - Chan-Kontorovich-Pak 2505.19168 (§1, §4), Chan-Heilman-Panova 2604.19094 (grep of TeX), Ghodsi 2607.10084
    (final remarks, TeX).
  - Astels, Trans. AMS 352 (2000) 133-170 (intro). Aldenhoven 2012 thesis (Thm 5.3.2).
  - Moshchevitin survey arXiv:1202.4539 (Section 5: no mention of Kenyon or sums). Kontorovich, Bull. AMS 2013
    survey arXiv:1208.5460 (grep: no Kenyon, Hall or sums).

## 4. State of the art (exact best results)

### 4.1 Real numbers (Hall-type sums of Cantor sets)

- Hall 1947 (Annals 48, Th. 3.1), as quoted by Bourgain: the interval ]√2−1, 4√2−4[ is the set of sums of two
  continued fractions with partial quotients <= 4 (so C_4 + C_4 = [2m_4, 2M_4] with m_4 = (√2−1)/2,
  M_4 = 2(√2−1)). Equivalently F(4) + F(4) = R, where F(m) = {[t; a_1, a_2, ...] : t ∈ Z, a_i <= m}.
- Lucas 2004 (anziam932.txt lines 161-167; in the extraction "6=" is the rendering of "≠"):
  "Later, Divis̆ [5] and Cusick [4] independently showed that F (3) + F (3) 6= R and 3F (2) 6= R , while 3F (3)
  = R and 4F (2) = R . Hlavka [8] showed that F (4) + F (3) = R , F (4) + F (2) + F (2) = R , F (3) + F (3) + F
  (2) = R , F (7) + F (2) = R but F (4) + F (2) 6= R and F (3) + F (2) + F (2) 6= R . In a more recent sequence
  of papers, Astels [1, 2, 3] essentially completed this line of research and showed that F (5) ± F (2) = R ,
  F (3) ± F (4) = R , F (3) − F (3) = R , F (3) ± F (2) ± F (2) = R , and F (B0 ) + F (B0 ) = R , where B0 is
  the set of positive odd integers."
- Astels, Trans. AMS 352 (2000) 133-170, introduction (web text): Hlavka's equation "holds for (m, n) equal to
  (2, 7) or (3, 4) , but does not hold for (m, n) equal to (2, 4)", "the only cases of interest left are (m, n)
  = (2, 5) and (m, n) = (2, 6)", and "we show that in both cases Hlavka's conjecture is false". So F(m) + F(n)
  = R exactly when m, n >= 2 and m + n >= 7.
- Differences behave better: F(3) − F(3) = R (Astels, per Lucas) although F(3) + F(3) ≠ R. Signs matter for
  small bounds; Bourgain's Prop 1 allows signs.
- Astels's Theorem 1.2: thickness τ(B_1)τ(B_2) >= 1 implies ±F(B_1) ± F(B_2) = R; otherwise a Hausdorff
  dimension lower bound.

### 4.2 Single numerators for a fixed denominator (Zaremba side)

- Korobov 1960: for prime q some a has M(a) << log q. Shkredov: "Korobov \cite{Korobov_Zaremba} ... proved in
  1960 that for any prime $q$ there is $a$, ... $1\le a<q$ such that $M(a) \ll \log q$" (TeX comments
  omitted), and "The same result takes place for composite $q$, see \cite{Ruk}."
- Aistleitner-Borda-Hauke, arXiv:2210.14095, Theorem 3, verbatim: "Let $C>0$ be arbitrary. For all $N\geq 3$
  and $0<t\leq(\log N)^{C}$, we have $\frac{1}{\varphi(N)}\left|\left\{a\in\mathbb{Z}_{N}^{*}\,:\,M\left(\frac{a}{N}\right)\geq
  t\log N\right\}\right|\leq\frac{12}{\pi^{2}t}+O\left(\frac{(\log\log N)^{3}}{t\log N}\right)$". Corollary 4:
  some a/N has M(a/N) <= (12/π²) log N + O((log log N)^3).
- Moshchevitin-Murphy-Shkredov, arXiv:2212.14646: for large primes p some a/p has partial quotients
  O(log p/ log log p).
- Shkredov, arXiv:2603.14116 (v2), from the TeX:
  - Corollary: "There is an absolute constant $\mathcal{M}\ge 2$ such that for any prime (or square--free)
    number $p$ there exists $a$, $(a,p)=1$ such that ... $c_j \le \mathcal{M}$".
  - Main theorem: "There is an absolute constant $\mathcal{M}$ such that for all $M \ge \mathcal{M}$ and any
    $q \in \mathcal{Z}$ there are at least $q^{2w_M-1-o(1)}$ positive integers $a$, $(a,q)=1$ with ...
    $c_j \le 100 M$" (label t:Zaremba; displays flattened). Here w_M = dim of E_M.
  - Class Z: q = p_1^{α_1}...p_s^{α_s} with all p_j sufficiently large; or q squarefree and sufficiently large;
    or q = p^n with n sufficiently large. Shkredov: "the set $\mathcal{Z}$ has positive density (at least
    $6/\pi^2$, but not density equal to one ...)".
  - Theorem with M >= C sqrt(log q) (label t:main_new, C > 1 absolute): at least q^{2w_M−1−o(1)} numerators a,
    (a, q) = 1, with M(a) <= M + 2.
  - Appendix: "We claim that for sufficiently large $q=p$ one can take $\mathcal{M} = 2^{2000}$" (display
    flattened).
- Zhang, arXiv:2605.02518 (v2): "In this paper we prove \begin{theorem}\label{main} Zaremba's conjecture holds.
  \end{theorem}" and "Our method can only produce a large but an absolute bound." Existence only, and
  unrefereed.
- Special q (Moshchevitin's survey arXiv:1202.4539, verbatim): "Niederreiter [117] proved that Zaremba's
  conjecture is true for q = 2α , 3α , α ∈ Z+ with k = 4, and for q = 5α with k = 5." (extraction of 2^α, 3^α,
  5^α).
- Size of Z_{q,A}:
  - Hensley: #{reduced u/v in R_M, v <= Q} ≍_M Q^{2w_M} (as quoted in MMS 2020).
  - Moshchevitin 2007: #Z_M(p) <<_M p^{w_M} (as quoted in MMS 2020). The same bound holds for every q by a
    1/q-separation argument.
  - MMS 2020, Theorem 7: "Given positive $\varepsilon$ there exists $M_0 = M_0(\varepsilon)$ such that for all
    $ M\ge M_0$ one has $|Z_M(p)|\ll_M p^{2w_M -1 +\varepsilon (1-w_M)}$." This needs large M and says nothing
    for A <= 5.

### 4.3 Almost all denominators (circle method on thin semigroups)

- Bourgain-Kontorovich (Annals 2014): A = 50, density one, exceptional set < N^{1−c/log log N}.
- Bourgain CRAS Prop 2: power saving N^{1−c_1}.
- Bourgain CRAS Prop 3 (verbatim core): "for all $q\in\mathbb Z_+\backslash E_{N; d, \beta}, \, q<N$, there is
  $b\in\mathbb Z_+, b< q, (b, q)=1$ satisfying $\frac bq\in\mathcal R_A$ and $b\equiv \beta \ (\text{mod\,} d)$"
  (equation environments flattened). Here d < N^c, (β, d) = 1 and |E_{N;d,β}| < N^{1−c}. Prop 3' makes the exceptional set uniform in (d, β).
- Huang (GAFA 2015): A = 5 density one. Kan: A = 4 positive density.

### 4.4 Sums with different denominators

Bourgain's Prop 1 is the only result on sums. CLAIM (my reading of its proof, unaudited): the proof writes
b/q = b_0/(qP) + b_1/P_{I_1} + ... + b''/q'' with all but the last term in R_A and q'' < sqrt(q). It iterates
O(log log q) times, and stops at bounded denominators, whose partial quotients are automatically bounded. So
it gives about log log q summands with partial quotients <= A' absolute. The sums are signed, which is harmless
mod 1 up to raising the bound by one: 1 − [0;a_1,a_2,...] = [0;1,a_1−1,a_2,...] if a_1 >= 2, and
[0;a_2+1,a_3,...] if a_1 = 1. Bourgain does not state this. Each stage shrinks the
denominator only by a fixed power (q -> q^θ), so the method inherently gives about log log q summands.

### 4.5 Known limits / counterexamples before this note

- Real analogue: two summands need m + n >= 7.
- Nothing else for rationals: no counterexample to (b) with C = 3 was recorded (Section 5.5 supplies one).

## 5. New observations from this status check

### 5.1 Archimedean constraints (PROVED, unaudited; elementary)

Let m_A = [0; A,1,A,1,...] and M_A = [0; 1,A,1,A,...] be the extreme points of C_A.
1. Every element of R_A (standard expansion) lies in (m_A, M_A). The CF ordering argument is checked by brute
   force over all words of length <= 10. So a sum of exactly j elements of Z_{q,A} lies in (j m_A q, j M_A q).
   Values: A=2: (0.3660, 0.7321); A=3: (0.2638, 0.7913); A=4: (0.2071, 0.8284); A=5: (0.1708, 0.8541);
   A=6: (0.1455, 0.8730); A=7: (0.1268, 0.8875); A=8: (0.1124, 0.8990); A=10: (0.0916, 0.9161).
2. Consequence for the literal window [q/4, 3q/4] in the strict reading. Integers in [q/4, min(2m_A, 3/4) q)
   can only be single summands. Also #Z_{q,A} << q^{δ_A} = o(q): the points b/q are 1/q-separated and lie
   within O(1/q^2) of C_A. So for A <= 7 (2m_7 = 0.2536 > 1/4) the window fails for all large q, for every
   number of summands. For A >= 8, two summands can reach q/4. Numerics in 6.3.
3. Lower and upper bounds on the number of summands come from the interval: j ∈ (α/M_A, β/m_A) for
   b ∈ [αq, βq].

### 5.2 Counting lower bound for almost all q (PROVED, unaudited; uses only Hensley's Q^{2δ} count)

Let δ_A = dim E_A. By Hensley, sum_{q<=Q} #Z_{q,A} ≍ Q^{2δ_A} (also with non-reduced numerators, by partial
summation). So for every ε > 0, all q <= Q outside a set of size O(Q^{1−ε}) satisfy #Z_{q,A} <= q^{2δ_A−1+ε}.
For such q, sums of at most k elements take at most 2 q^{k(2δ_A−1+ε)} values. If k(2δ_A − 1) < 1 they cannot
cover any interval of length >> q, nor all residues mod q.

Hence for almost all q: **partial quotients <= 2 need >= 16 summands** (1/(2δ_2−1) = 15.98); <= 3 need >= 3
(2.43); <= 4 or 5 need >= 2. Dimensions were computed by Chebyshev collocation of the transfer operator
(code/hausdorff_dim.py; N = 40 and 60 agree to 1e-14):
δ_2 = 0.531280506277205 (matches the literature value 0.5312805062772051...), δ_3 = 0.705660908028738,
δ_4 = 0.788945557483155, δ_5 = 0.836829443681210, δ_8 = 0.904552689531531, δ_10 = 0.925737591146765.
For *every* q only #Z <<_A q^{δ_A} is known for small A, which gives nothing beyond k >= 2.
**Corollary.** In Bourgain's single-constant form, C = 2 is impossible for almost all q.

### 5.3 Korobov-regime version of Kenyon (a) (PROVED, unaudited; from ABH Thm 3)

Let q be prime and Bad_t = {1 <= a < q : M(a/q) >= t log q}. ABH Thm 3 gives
#Bad_t <= (12/(π² t) + o(1))(q − 1).
- (i) For b ∈ [q/4, 3q/4] there are b − 1 >= q/4 − 1 splittings b = b_1 + b_2, and at most 2 #Bad_t of them
  are bad. With t = 10: 2·12/(10π²) = 0.2432 < 1/4. So **for all primes q >= q_0, every b ∈ [q/4, 3q/4] is a
  sum of two positive integers b_i with max partial quotient of b_i/q below 10 log q**. Any t > 96/π² ≈ 9.73
  works.
- (ii) For t > 12/π² the good set has density ρ_t = 1 − 12/(π² t) − o(1). By Cauchy-Davenport, **every residue
  mod q is a sum of exactly k elements with partial quotients < t log q, for k >= ⌈1/ρ_t⌉ + 1**.

These are trivial corollaries, not found stated anywhere. They mark the frontier of "density + pigeonhole /
Cauchy-Davenport" methods. Bounded k forces a positive-density set of summands, which by the heuristic count
#{M(a/q) <= T} ≈ q^{1 − 12/(π² T)} requires T ≍ log q.

**Variant with Shkredov's theorem** (PROVED modulo the unrefereed theorem): for large primes p and M >= the
absolute constant, every residue mod p is a sum of at most p^{2(1−w_M)+o(1)} = p^{12/(π² M)+O(log M/M²)+o(1)}
numerators with partial quotients <= 100M. The number of summands is still a power of p.

### 5.4 Transfer lemma: almost-all (a) implies (b) (PROVED, unaudited; Bourgain's own trick from the proof of Prop 1)

Suppose there are A, k, c > 0 and E_N ⊂ [1, N] with #E_N < N^{1−c} such that for every Q <= N outside E_N, every
integer in [αQ, βQ] is a sum of at most k elements of Z_{Q,A}. Then every rational x = b/q ∈ [α, β] is a sum of
at most k rationals in R_A.

Proof: take N with 3q < N^c. The multiples Q = qw ∈ [N/2, N] number at least N/(2q) − 1 > N^{1−c}, so one of
them is not in E_N. Then bw = xQ ∈ [αQ, βQ] is a sum of u_i ∈ Z_{Q,A}, and x = Σ u_i/Q.

Conversely, (b) for x = b/q holds iff bw lies in the k-fold sumset of Z_{qw,A} for some w. So the "almost
all q" version of (a), with power saving, is the natural single target for both formulations.

### 5.5 Formulation (b) with two summands fails for C = 3 (PROVED, unaudited)

- **Abstract argument.** Let T = R_3 ∪ C_3 ∪ {0} (closure of R_3 together with 0). This is compact, and the
  same holds in the semigroup convention. By Diviš, F(3) + F(3) ≠ R. Since F(3) + F(3) = C_3 + C_3 + Z is
  closed, its complement contains an open interval G.
  K = T + T + Z is closed. K ∩ G is contained in a countable union of translates r + T (r ∈ R_3 ∪ {0}), plus
  the countable set R_3 + R_3; each translate of C_3 has measure zero because dim C_3 < 1. So K ∩ G is a closed
  null set, G \ K is a nonempty open set, and it contains infinitely many rationals. None of these is
  congruent mod 1 to y, or to y + z, with y, z rationals with partial quotients <= 3. Hence (b) with two
  summands and C = 3 fails on every interval I meeting (G \ K) + Z, for example every I of length >= 1.
  The same argument works for A = 2 (F(2) + F(4) ≠ R, by Hlavka).
- **Explicit certificates** (computer-assisted, exact rational arithmetic, code/two_summand_obstruction.py).
  T ⊂ S_N ∪ R_{<=N} ∪ {0}, where S_N is the union of the 3^N level-N cylinders. Each cylinder uses rational
  tail bounds that contain the true tail range:
  - strict: [0.2637, 0.7913] ⊃ (m_3, M_3);
  - semigroup: [1/4, 4/5], attained by [0;4] and [0;1,4].

  x is certified when it avoids S_N + S_N + Z, (R_{<=N} ∪ {0}) + S_N + Z and the finite set
  (R_{<=N} ∪ {0}) + (R_{<=N} ∪ {0}) + Z. Results:
  - A = 3, strict: **23/37** (N = 6), and 23/37, 26/43, 37/60 (N = 8, all q <= 60).
  - A = 3, semigroup (Lucas's convention): **45/73** (N = 6, q <= 80).
  - A = 2, strict, N = 8, q <= 30: 106 fractions, e.g. 4/7, 5/9, 7/10.

  All the A = 3 examples lie near 0.60-0.62 mod 1.
- **Scope.** This obstruction is specific to *sums*. Astels's F(3) − F(3) = R (4.1) suggests that signed
  two-term representations with bound 3 may well exist for all rationals. Formulation (b) with three summands
  and bound 3 is not touched either (3F(3) = R).

### 5.6 What is not new

(5.1)-(5.4) are elementary; (5.5) is an easy consequence of Diviš's theorem. They calibrate the problem but are
not a solution of any formulation. None of them should be presented as more than lemmas.

## 6. Numerics (NUMERICAL; scripts in code/, outputs in /agent/work/kenyon/num/)

Strict convention throughout unless stated. Sumsets are computed with boolean FFT convolutions, so values stay
<= #Z and rounding is safe. Code was validated against brute force for q <= 1001 (CF sets, sumsets, mod-q
covering numbers).

A wrap-around bug in kenyon_numerics.py was found and fixed during write-up. The FFT length was 2L although Z
has elements up to q − 1 > L when the window ends below q. It could only create false coverage, and only for
windows with β < 1. Table 6.3 was recomputed with the fixed code; the fixed function matches brute force on
the affected q. The other tables (β > 1) and trend.py/profile.py (L > q) were never affected.

### 6.1 Primes q <= 5000, A = 2..5 (code/kenyon_numerics.py, window b ∈ [q, 1.5q], <= 6 summands)

Medians are over primes in [4000, 5000] unless stated.

| A | median #Z (q≈4000-5000) | median #Z / q^{2δ−1} per bin | least K with all b ∈ [q,1.5q] sums of <= K | least k covering all residues mod q |
|---|---|---|---|---|
| 2 | 1 (empty for 36% of all 667 primes, 31-41% per bin; semigroup convention 29.5%; max #Z = 13) | 0.59-0.73 | none (> 6) for all q >= 500 | <= 300 for only 27-59% of primes per bin; median 18-54 among those |
| 3 | 44 | 1.34-1.55 | > 6 for 118/119 (edge effect, see 6.2) | 4 for 104/119 (3: 8, 5: 7) |
| 4 | 181 | 1.36-1.42 | 3 for all primes >= 500 (2 for 12 of 93 below 500) | 3 for all primes >= 500 |
| 5 | 394 | 1.35-1.37 | 2 for 118/119 (120/120 in [3000,4000)) | 2 for 118/119 |

The 2-fold exceptional fraction for A = 4 in [q, 1.5q] falls from 7.8% (q < 500) to 3.7% (q ≈ 4500).

### 6.2 Coverage profile (code/profile.py, q = 4999)

- A = 3 (#Z = 33): 4-fold sums cover all of [1.8q, 2.4q] and 99.6-99.8% of [2.4q, 2.7q]; sums of <= 5 elements
  cover all of [1.7q, 3.5q]. In [q, 1.5q] sums of <= 5 elements cover only 34% (bin [1.0,1.1)) rising to 93%
  (bin [1.4,1.5)): there only 2- and 3-fold sums are available, and they are sparse. This explains "K > 6" in
  6.1.
- A = 4: 3-fold sums cover [0.7q, 2.4q]; 2-fold sums cover 98-99% of [0.9q, 1.2q].
- A = 5: 2-fold sums cover [0.4q, 1.6q]; 3-fold sums cover [0.6q, 2.5q].
- The missing fraction for 2-fold sums matches the Poisson model exp(−r_2/2) (r_2 = mean number of ordered
  representations): for A = 4 at x ∈ [1.0, 1.1], observed 0.8% vs predicted 0.65%. Mod q: 4.8% vs 3.3%.

### 6.3 Literal window [q/4, 3q/4], primes <= 5000 (A = 6, 7, 8, 10, 12, <= 4 summands)

- A = 6, 7: impossible for every prime >= 500, as 5.1 predicts. Finite values occur only for q < 500 (A = 6:
  11 of 93 primes; A = 7: 23 of 93), where [q/4, 2m_A q) contains few integers.
- A = 8: every b ∈ [q/4, 3q/4] is a sum of <= 2 elements, for all primes in [3000, 5000] and 260/262 in
  [1000, 3000).
- A = 10, 12: <= 2 summands for all primes >= 500.

So in Bourgain's single-constant form with this window, C = 8 works numerically.

### 6.4 Trend to q ≈ 2.6e5 (code/trend.py; 12 random primes per octave from 1e3 to 2.56e5)

W_{A,k} = middle half of the k-fold range. "Miss" = fraction of b ∈ qW (or of residues mod q) not a sum of
exactly k elements.

| A,k | W_{A,k} | median miss, q≈1.5e3 → 1.9e5 | full coverage |
|---|---|---|---|
| 3,2 | [0.791,1.319] | 0.70 → 0.88 (grows: 2-fold sums are o(q)) | never |
| 3,3 | [1.187,1.978] | 6.1% → 0.35% (mod q: 3.9% → 0.14%) | 5 of 48 sampled primes below 1.6e4, none above |
| 3,4 | [1.583,2.638] | 0 | 59/60 sampled primes >= 8000 (mod q: 60/60); 28/36 below 8000 |
| 4,2 | [0.725,1.346] | 3.0% → 0.47% (mod q 3.7% → 0.63%; Poisson 3.0% → 0.15%) | never |
| 4,3 | [1.087,2.019] | 0 | all 96 sampled primes (integers and mod q) |
| 5,2 | [0.683,1.367] | 0 | all sampled q >= 1.6e4; 94/96 overall (mod q 95/96) |
| 5,3 / 5,4 | ... | 0 | all |

### 6.5 Composite q (all q ∈ [100, 3000])

- A = 4, window [1.09q, 2.01q]: <= 3 summands for all 2901 q. Mod q: <= 2 for 770 q, <= 3 for all.
- A = 5, window [0.69q, 1.36q]: <= 2 for 2861/2901, <= 3 for all.

No arithmetic family stood out.

### 6.6 Formulation (b) / Lucas (code/lucas_variant.py; mod 1; one summand's denominator enumerated exhaustively up to V)

- A = 4, V = 3000: all 489 reduced b/q ∈ (0,1) with q <= 40 are represented, with >= 1166 representations
  (median 3100). 46/51 has 2205 and 13/12 has 7214.
- A = 3, V = 1e4: 488/489 represented. 23/37 has none, and is proved impossible (5.5). 8/13, 18/29, 21/34 have
  only the trivial representation (they lie in R_3); 13/21 and 19/31 have 2. All lie near 0.62.
- A = 2, V = 3e5: 161/277 (q <= 30) represented; 106 of the 116 others are proved impossible.

### 6.7 Summary of trends

Behaviour follows the count heuristic E[#representations] ≈ c q^{k(2δ_A−1)−1} times the local density of the
k-fold sum measure, with Poisson fluctuations:
- (A,k) = (5,2), (4,3), (3,4): exponents 0.35, 0.73, 0.65. Full coverage of interior windows already at
  q ~ 1e4.
- (4,2), (3,3): exponents 0.16, 0.23. The exceptional fraction decays slowly and is still 0.1-0.5% at
  q ~ 2e5. Extrapolation suggests full coverage only at astronomically large q (or never near low-density
  points).
- (3,2), (2,k <= 15): exponent < 0. Fails, as proved for almost all q (5.2).

## 7. Heuristics (HEURISTIC)

- (a): k summands with partial quotients <= A should cover every compact subinterval of the interior of the
  k-fold Archimedean range, for all large q, iff k(2δ_A − 1) > 1 and the k-fold sum of C_A covers that
  interval. The minimal single constant in Bourgain's form is predicted to be **C = 3** (A = 3, k = 3,
  exponent 0.234). Numerically C = 4 works on [1.09q, 2.02q] for q <= 2.6e5, while C = 3 still has 0.1-0.4%
  exceptions.
- (b): pairs with common denominator Q <= V number about V^{4δ_A − 2} per target, which diverges as soon as
  δ_A > 1/2. So two summands suffice heuristically wherever the Archimedean set (R_A ∪ C_A) + (R_A ∪ C_A)
  permits. A = 4 (Hall: no gaps) is predicted to work, which is Lucas's conjecture. A = 3 provably fails with
  two summands (5.5); with three summands it is heuristically fine (3F(3) = R).
- Local obstructions: none expected for A >= 2 (no congruence obstruction for the semigroup with 1, 2).

## 8. Feasibility of the suggested tools (answers to the posed questions)

Setting: q prime, Z = Z_{q,A} with #Z >= q^{1−η}. Shkredov/Zhang regime: A = 100M, η ≈ 12/(π² M).

- **Cauchy-Davenport / Kneser**: gives only #kZ >= min(q, k#Z − k + 1), i.e. k ≈ q^η summands. Freiman-type
  small-doubling dichotomies give at best k = q^{O(η)}. Unbounded. Section 5.3 shows exactly what density
  methods reach: bounded k needs partial quotients ≍ log q.
- **Sum-product / Bourgain-Glibichuk-Konyagin**: needs multiplicative structure (subgroups, product sets).
  Z is approximately invariant under b -> ±b^{−1} mod q (CF reversal) and b -> q − b (up to the first two
  partial quotients). But size plus inversion-invariance is *not* enough. Counterexample: B = {x : x ∈ [−L, L]
  and x^{−1} ∈ [−L, L] mod q}, L = q^{1−η'}, η' < 1/4. Weil's bound gives #B ≈ 4q^{1−2η'}; B = B^{−1} = −B; and
  kB ⊂ [−kL, kL], so covering needs k >= q^{η'}/2. No product-set structure inside Z_{q,A} is known
  (Moshchevitin's representation Z ≈ Λ ∩ ±Λ^{−1} is an intersection, not a product), so Glibichuk's
  "8AB = F_p" does not apply.
- **Fourier**: the right tool. If sup_{ξ≠0} |Ẑ(ξ)| <= #Z q^{−τ}, then kZ = Z/qZ for every k > 2 + η/τ (L²-L∞).
  In Shkredov's regime η is tiny, so any fixed τ > η gives k = 3. The integer version additionally needs the
  low frequencies: the distribution of Z/q in [0,1] at scales >= q^{−c} (Gibbs-measure statistics) and
  positivity of the k-fold sum density (a Hall-type fact). **No nontrivial bound on Ẑ_{q,A}(ξ) for fixed q is
  known** (none found). The direct route combines Moshchevitin's representation Z ≈ Λ ∩ Λ^{−1} (Λ a union of
  many short intervals) with Weil's bound for incomplete Kloosterman sums. It loses a factor of roughly
  (number of intervals)² q^{1/2+o(1)} and is trivial in the relevant ranges. This is my rough check
  (HEURISTIC), not a theorem.
- **Bourgain's iteration** (Prop 3'): bounded partial quotients but about log log q summands, with different
  denominators. Getting O(1) would need numerators in residue classes modulo d as large as Q^{1−ε}.

## 9. What a genuinely new result would look like; top 3 feasible ideas

Genuinely new (none known), in decreasing value:
- (a) for primes with O(1) summands and O(1) partial quotients;
- (a) for almost all q, which gives (b) for all rationals via 5.4;
- Lucas's conjecture;
- (a) with partial quotients o(log q) and O(1) summands.

1. **Almost-all-q (a) with power saving, hence (b) via 5.4.** Target: there are A, k (k = 2 or 3), c > 0 such
   that for all q <= N outside N^{1−c} exceptions, every b ∈ [αq, βq] is a sum of <= k elements of Z_{q,A}.
   - Corollary (5.4): every rational in [α, β] is a sum of <= k rationals with partial quotients <= A. This
     answers Kenyon's variant (b) for some C.
   - Combine:
     - the Bourgain-Kontorovich circle method (Annals 2014);
     - Bourgain CRAS Props 2, 3, 3' (power-saving exceptional sets, numerators in progressions);
     - Huang 2015 / Frolenkov-Kan / Kan (sharper minor arcs);
     - Bourgain-Gamburd-Sarnak expansion and Magee-Oh-Winter uniform congruence transfer-operator gaps
       (major arcs).
   - New ingredient: a shared-denominator two-numerator count (pairs γ_1, γ_2 in the semigroup with
     q(γ_1) = q(γ_2) = q, p(γ_1) + p(γ_2) = b). Uniformity over b would come from an averaged additive-energy
     bound Σ_q E_m(Z_q) ≈ Σ_q (#Z_q)^{2m}/q, i.e. Fourier uniformity of Z_q for almost all q. Simplest first
     step: the L² version (almost all q, almost all b), which may follow from Bourgain-Kontorovich-type
     bilinear minor-arc bounds.
   - Feasibility in ~40 h: write the reduction, singular series and main term, and isolate the exact
     minor-arc estimate needed. A full proof is an expert multi-month project.
2. **Korobov/MMS regime with bounded number of summands.**
   - Done here (5.3): partial quotients <= 10 log q with 2 summands on [q/4, 3q/4]; t log q (t > 12/π²) with
     k(t) summands mod q.
   - Next (new): partial quotients <= C log q / log log q with O(1) summands for every prime. Heuristically
     #Z = q (log q)^{−12/(π² C)+o(1)}, so only a polylogarithmic Fourier saving is needed: k = 3 works once
     sup_{ξ≠0} |Ẑ(ξ)| < #Z²/q. For the Shkredov range C sqrt(log q) the needed saving is exp(c sqrt(log q)).
     A near-sharp lower count is also needed, with no q^{o(1)} loss. ABH remark that it is unclear whether a
     fixed-denominator analogue of Hensley's theorem holds.
   - Combine: ABH 2022 (sieve plus discrepancy method, Thms 3 and 5), MMS 2022 and Shkredov 2026 (t:main,
     t:main_new: structured numerator sets), the L²-L∞ Fourier lemma, and Cauchy-Davenport/Kneser.
   - Feasibility: the Fourier part for low frequencies is plausible (the distribution of Z/q tends to Lebesgue
     as T -> ∞). High frequencies are the risk.
3. **Fixed prime q, bounded covering via Fourier uniformity of Shkredov-Zhang numerator sets.** Show
   sup_{ξ≠0} |Σ_{b∈Z'} e(bξ/q)| <= #Z' q^{−τ} for the large structured subsets Z' ⊂ Z_{q,100M} built in
   Shkredov 2026 (q ∈ Z) or Zhang 2026. Then k = 3 summands mod q, and the integer version via low-frequency
   analysis.
   - Combine: Moshchevitin 2007 (Λ ∩ Λ^{−1} representation), Helfgott/Bourgain-Gamburd/BGS growth in
     SL_2(Z/qZ) (as used by Shkredov and Zhang), and Fourier decay of Gibbs/Patterson-Sullivan measures on
     bounded-type Cantor sets (Jordan-Sahlsten 2016; Bourgain-Dyatlov 2017) for low frequencies.
     Sum-product estimates in F_p (Bourgain-Glibichuk-Konyagin) apply if a product-like piece can be
     isolated inside Z'.
   - Feasibility: hard, speculative; best attempted after reading Shkredov's and Zhang's proofs in detail.

Also cheap and publishable as a remark (already done here, needs audit): 5.5 (C = 3 fails for (b) with two
summands, explicit 23/37 and 45/73) together with the numerics supporting Lucas's conjecture (6.6).

## 10. Files

- code/arxiv_search.py: arXiv API keyword search (queries in Section 3).
- code/kenyon_numerics.py: Z_{q,A}, integer-window and mod-q covering numbers (tables 6.1, 6.3, 6.5).
- code/summarize.py: binned summaries of kenyon_numerics output.
- code/profile.py: coverage profile along b/q, Poisson comparison (6.2).
- code/trend.py: exceptional-set trends to q ≈ 2.6e5 (6.4).
- code/hausdorff_dim.py: δ_A by transfer-operator collocation; m_A, M_A (5.1, 5.2).
- code/lucas_variant.py: formulation (b) / Lucas counts (6.6).
- code/two_summand_obstruction.py: exact certificates for 5.5 (`python3 two_summand_obstruction.py 3 8 60`,
  `... 3 6 80 semi`, `... 2 8 30`).
- Outputs: /agent/work/kenyon/num/*.tsv, *.txt.
