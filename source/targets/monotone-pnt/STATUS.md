# monotone-pnt: deep status (asymptotic prime number theorem for monotone Boolean functions)

Written 2026-12-05 12:10 PT by the deep-status worker (role: prompts/DEEP_STATUS.md).
Catalog ID: AX1-084 (catalog/arxiv_part1.md). Source: J. Bourgain, "Monotone Boolean functions capture their primes",
arXiv:1211.6760 (v1 only, 28 Nov 2012); J. Anal. Math. 124 (2014) 297-307 (issue Oct 2014, online 13 Nov 2014),
doi:10.1007/s11854-014-0033-6, Zbl 1370.11113. Local TeX: /agent/work/arxiv/txt/1211.6760v1.txt. Journal pp. 297-298
read from the publisher's free two-page preview (rendered and checked by eye; saved under /agent/work/monotone-pnt/).

## 0. Verdict

**STILL OPEN in the literature, but the sharp lower bound is already published, and a short argument that seems to
close the problem passes a desk check.**

1. **The sharp lower bound is NOT open.** arXiv v1 proves only half of the expected count (Section 2). The journal
   version states the sharp constant: (1.1) reads $\sum_{0<x<2^n}\Lambda(x)f(x) > 2(1-o(1))2^n\mathbb E[f]$, "what
   would follow if $\Lambda$ and $f$ were statistically decorrelated". Step (i) of the cataloger's sketch (Hoeffding)
   is correct, but its conclusion is already in print.
2. **The asymptotic formula (matching upper bound) is open in the literature.** Bourgain poses it as an open problem in
   the journal version (p. 298, quoted in 1b). No later paper proves or disproves it (Section 4). A 2026 online
   open-problem catalogue still lists it as open. However, it credits the journal paper with only the arXiv v1
   constant, so its "sharp constant" item is out of date (1e).
3. **The cataloger's steps (ii)-(iii) are PLAUSIBLE.** I found no flaw after a line-by-line check (Section 6). The matching
   upper bound follows from Bourgain's own inputs (his Proposition 2, a pair sieve, Bshouty-Tamon) by dualising his
   shadow trick. One can use the reflection $x\mapsto 2^n-x$ on odd $x$, or equivalently an "up-shadow" of $\Lambda$.
   Together with the published lower bound this would give, for every monotone $f$ supported on odd numbers,
   $$\sum_{0<x<2^n}\Lambda(x)f(x)=2\,|f^{-1}(1)|+O\big(2^n n^{-1/28}\log n\big)$$
   (Section 6.5), which answers Bourgain's open problem. This is NOT PROVED under PROTOCOL: it needs a hostile audit
   and a blind reconstruction. Floating-point checks of the exact identities and inequalities at n = 18 and n = 22 are
   consistent (NUMERICAL, Section 7).
4. **Recommendation:** make this an attack target now. The expected cost is a short NOTE.md plus an audit, with no new
   arithmetic input. Main risks: everything rests on Bourgain's Proposition 2, whose proof in the paper is only sketched
   (exactly as in his own theorem), and a "folklore" risk, for which no trace was found.

## 1. Source statements (verbatim)

### 1a. arXiv v1 (TeX, /agent/work/arxiv/txt/1211.6760v1.txt)

- Theorem (Section 1, label Theorem0):
  "\begin{theorem}\label{Theorem0} Let $f$ be a monotone Boolean function on \hfill\break $\{0, 1\}^n \cap [x_0=1]$
  and assume $\mathbb E[f]> c>0$, with $c$ some constant taken independent of $n$.\begin{footnote} {A more precise
  quantitative version appears in (3.19) below.}\end{footnote} Denote $\Lambda$ the Von Mangold function. Then
  \be\label{1.1} \sum_{0< x<2^n} \Lambda(x) f(x)> \big(1-o(1)\big)2^n \mathbb E[f]. \ee \end{theorem}"
- Section 1, after the theorem: "This answers an issue brought forward by G.~Kalai as part of a collection of problems
  related to circuit complexity, digital aspects and the Fourier-Walsh spectrum of the Moebius and Von Mangoldt
  functions. See also \cite{Gr}."
- Last paragraph of Section 1: "As pointed out earlier, \eqref{1.1} does not provide an asymptotic formula and it may be
  unreasonable to expect one in this generality."
- Normalization (2.3): "f(x) =\sum_S \hat f(S) w_S(x) \ \text { where } \ \hat f(S) =2^{-n}\sum_{x\in\{0, 1\}^n} f(x)
  w_S(x)." Here $w_S=\prod_{j\in S}\varepsilon_j$ and $\varepsilon_j=1-2x_j$ (2.2).
- Proposition 1 (Bshouty-Tamon), (1.3): "Let $f$ be a monotone Boolean function on $\{0, 1\}^n$. Then for $K>1$, we have
  a tail estimate \be \label{1.3} \sum_{|S|>K\sqrt n} |\hat f(S)|^2\lesssim K^{-1} \ee"
- Proposition 2, (2.4): "Let $n_0< n^{4/7} (\log n)^{-2}$. Then for $n$ large enough \be\label{2.4} \sum_{|S|\leq n_0,
  S\not= \phi, \{0\}} |\hat\Lambda(S)|^2 < e^{-n^{3/7}}. \ee"
- The shadow (1.4)-(1.5): "\tilde\Lambda =\sum_{x\in \{0,1\}^n} \Lambda(x) \sum_{j|x_j=1} \delta_{x\backslash \{j\}}"
  and "\langle \tilde\Lambda, f\rangle =\sum_x \Lambda(x) \sum_{j|x_j=1} f(x\backslash \{ j\}) \leq \sum_x \Lambda(x)
  \Big(\sum x_j\Big)f(x)."
- Where the factor is lost, (3.2): "From \eqref{1.5}, implied by monotonicity, \be\label{3.2} \langle \tilde\Lambda,
  f\rangle \leq n\langle \Lambda, f\rangle. \ee"
- Pair sieve (3.4): "Using a simple upper bound sieve (cf. \cite{I-K}, Th. 6.7), one has for $j\not= k$ \be\label {3.4}
  \sum_{x<2N} \Lambda(x) \Lambda (x+2^k-2^j)\lesssim N \ee"
- End of proof, (3.18)-(3.19): "\langle f, \tilde\Lambda\rangle > \big(n-O(1)\big)\mathbb E[f]+O(\sqrt n)+O(K^{-\frac 12}
  n). \eqno{(3.18)}" ... "From (3.16), \eqref{3.2} $$ \langle f, \Lambda\rangle \geq \mathbb E[f]+O(n^{-\frac 1{28}}\log
  n). \eqno{(3.19)} $$ This gives \eqref{1.1}, with in fact $n^{-\frac 1{28}} \log n$ in place of $o(1)$."
  ((3.16) is $K<n^{1/14}(\log n)^{-2}$.)

### 1b. Journal version, J. Anal. Math. 124 (2014), pp. 297-298 (publisher preview; checked by eye on the rendered page)

- p. 297, Theorem 1: "Let $f$ be a monotone Boolean function on $\{0,1\}^n \cap [x_0 = 1]$ and assume $\mathbb E[f] > c
  > 0$, where $c$ is some constant independent of $n$.¹ Let $\Lambda$ denote the von Mangoldt function. Then
  (1.1) $\sum_{0<x<2^n} \Lambda(x) f(x) > 2\big(1 - o(1)\big)2^n\mathbb E[f]$."
  Footnote 1: "A more precise quantitative version appears in (3.19) below."
- p. 297: "This answers an issue brought forward by G. Kalai as part of a collection of problems related to circuit
  complexity, digital aspects, and the Fourier-Walsh spectrum of the Moebius and von Mangoldt functions; see also [Gr].
  Note that the lower bound (1.1) is what would follow if $\Lambda$ and $f$ were statistically decorrelated."
- p. 297: "In the special case when $f$ is the majority function, stronger statements may be obtained, and there is
  decorrelation from $\Lambda$. More specifically, the majority function obeys a prime number theorem as a consequence
  of a central limit theorem for the digits of the prime numbers; see, in particular, [B-K] and [D-M-R]."
- **p. 298, last paragraph of Section 1 (the open problem): "As pointed out earlier, (1.1) is only a lower bound and
  does not provide an asymptotic formula. It is, in fact, not obvious that one should expect an asymptotic formula in
  this generality, and we leave this as an interesting open problem."**
- p. 298, (1.5) is unchanged ("$\le \sum_x\Lambda(x)(\sum x_j)f(x)$"). The journal reference list (publisher page and zbMATH)
  adds Bassily-Katai (Acta Math. Hungar. 68 (1995) 353-361), Drmota-Mauduit-Rivat (Compos. Math. 145 (2009) 271-292)
  and Karpovsky (1976), and drops the majority preprint arXiv:1211.3430 (never published). The digit-CLT references
  suggest that the factor 2 comes from the concentration of the binary digit sum of primes. Pages 299-307 were not
  accessible, so the journal proof of the constant 2 was not seen. Section 6.2 gives an independent proof of it.

### 1c. Kalai (the question's owner)

- The question reached Bourgain privately: arXiv bibliography "[Ka] G.~Kalai, \emph{Private communications}".
- MathOverflow q/97288, G. Kalai, 18 May 2012, "Primes with more ones than zeroes in their Binary expansion": "Bourgain
  proved the Mobius randomness of $A$ and this seems closely related to this question. But I am not sure about the
  exact connection. (In fact Bourgain proved Mobius randomness for every $A$ described by a balanced monotone Boolean
  function of the binary digits.)" (The answers point to Drmota-Mauduit-Rivat 2009 for thresholds
  $n/2+\alpha\sqrt n$, and to Naslund for lower bounds with thresholds $\alpha n$, $\alpha<0.7375$.)
- Kalai's blog, 21 Feb 2011 ("The AC0 Prime Number Conjecture"), April 2011 update: "Jean also showed that under GRH
  $\sum_{m=1}^X\mu(m)W_S(m) \le X^{1-(c/(\log\log X)^2)}.$ In other words, $\hat \mu(S) \le X^{-(c/\log \log X)^2}.$
  This result suffices to show under GRH the “monotone prime number conjecture.”" (This is the Mobius version.)
- Kalai's blog, 15 Dec 2024 ("Peter Sarnak is Coming to Town ..."): "Theorem (Bourgain): Möbius Randomness for monotone
  Boolean functions: The correlation between the Möbius function and any function $f$ so that $f$ can be described by
  a monotone Boolean function in terms of its binary digits, tends to zero." Also: "However, in more general cases, the
  precise connections between statements about the Möbius function and assertions about primes can be subtle."
  Kalai's posts do NOT list the von Mangoldt asymptotic for monotone $f$ as an open problem (checked: 2011, 2024, and
  the 24 Nov 2026 post).

### 1d. Normalization (needed for any statement)

$N=2^n$. The paper's $\mathbb E$ and $\langle g,h\rangle=2^{-n}\sum_{x<N}g(x)h(x)$ are normalized on the FULL cube, with
$f$ extended by 0 to even $x$; this extension is still monotone. Write $\mu=\mathbb E[f]=2^{-n}|f^{-1}(1)|\le 1/2$.
Heuristically, and by the PNT for $f=1_{\rm odd}$, the expected value is $\sum\Lambda f\approx 2|f^{-1}(1)|=2^{n+1}\mu$,
i.e. $\langle\Lambda,f\rangle\approx 2\mu$ $(=\mathbb E_{\rm odd}[f])$. So arXiv (1.1)/(3.19) give HALF the expected
count. Journal (1.1) gives the expected count as a lower bound. For a general monotone $f$ on $\{0,1\}^n$, use $f\cdot
x_0$ (also monotone): the expected count is $\#\{p<2^n: f(p)=1\}\sim 2|f^{-1}(1)\cap 2\mathbb N{+}1|/(n\log 2)$, which
equals $|f^{-1}(1)|/(n\log 2)$ when $f$ does not depend on $x_0$.

### 1e. Online open-problem list

An online open-problem catalogue, entry "Asymptotic prime number theorem for monotone Boolean functions: sharp constant
and de-correlation between the von Mangoldt function and monotone binary digit sets", entry id
math-auth-8763221e7de223470faa. The full URL and a saved copy of the page are in /agent/work/monotone-pnt/catalogue.html
(not committed). Retrieved 5 Dec 2026; the page footer says "© 2026". The live page failed to load its statement ("The
statement could not be loaded"; a direct fetch returned HTTP 503) and its source repository needs a login. The quotes below come from search-engine extraction of that page, re-checked on
5 Dec 2026. Extraction artifacts (doubled symbols after each formula) are removed; the LaTeX is as extracted.
- Status sentence: "No published work resolves either direction; all known follow-ups treat only symmetric,
  digit-restricted, automatic, or Moebius-function analogues."
- What it says Bourgain proved: "Bourgain (2014) proved in this normalization only the lower bound
  $\sum_{0<x<2^n}\Lambda(x)f(x)>(\tfrac12-o(1))\,2^n\mathbb{E}[f]$". Here its $\mathbb{E}[f]$ is the mean over the odd
  integers below $2^n$. Elsewhere it writes "Bourgain (J. Anal. Math. 124 (2014), 297-307) proved that ..." and gives
  the constant $1$ in the full-cube normalization.
- Its two items: "(i) Parity-corrected prime number theorem: prove or disprove that
  $\sum_{0<x<2^n}\Lambda(x)f(x)=(1+o(1))\,2^n\,\mathbb{E}[f]$" and "(ii) De-correlation / matching upper bound: prove or
  disprove that $\sum_{0<x<2^n}\Lambda(x)f(x)\le(1+o(1))\,2^n\mathbb{E}[f]$".

Assessment: the catalogue cites the journal version but reproduces the arXiv v1 constant. The journal's Theorem 1 is
exactly the sharp lower bound, $\ge(1-o(1))2^n\mathbb E_{\rm odd}[f]$. Given that, items (i) and (ii) are equivalent,
and what is actually open is the upper bound (ii). The entry's framing that "the constant in Bourgain's lower bound can
be doubled" is out of date.

## 2. Where Bourgain loses the factor 2 (arXiv v1)

Exactly at (3.2), i.e. (1.5) followed by $\sum_j x_j\le n$. (3.18) gives $\langle\tilde\Lambda,f\rangle\approx n\mu$, and
on the support of $\Lambda$ the digit sum is $n/2+O(\sqrt{n\log n})$ except on a negligible set. So the truth is
$\langle\tilde\Lambda,f\rangle\lesssim(\frac n2+o(n))\langle\Lambda,f\rangle$, and using $n$ instead of $n/2$ loses
exactly a factor 2. Everything else in Section 3 is consistent with the sharp constant (see Section 6.3: the main
terms add up to $(n-1)\mu$).

## 3. State of the art (exact results)

- **Lower bound, sharp constant:** Bourgain, J. Anal. Math. 124 (2014), Theorem 1: $\sum_{0<x<2^n}\Lambda f >
  2(1-o(1))2^n\mathbb E[f]$ for monotone $f$ on $[x_0=1]$ with $\mathbb E f>c$. arXiv v1 has the error
  $O(n^{-1/28}\log n)$ (additive, normalized) with constant 1. The journal's (3.19) was not seen.
- **Upper bound / asymptotic for general monotone $f$:** nothing in the literature; explicitly open (1b).
- **Mobius analogue (solved):** Bourgain, "On the Fourier-Walsh spectrum of the Moebius function", Israel J. Math. 197
  (2013) 215-235: $\mu$ is asymptotically orthogonal to every monotone $f$ (as cited by Kalai 2024 and by
  Mauduit-Rivat, JEMS 17 (2015) 2595-2642). For $\mu$ the direct $L^2$ argument works because $\|\mu\|_2\le 1$. For
  $\Lambda$ it fails because $\|\Lambda\|_2\asymp\sqrt n$, which is why Bourgain introduces the shadow $\tilde\Lambda$.
- **Special monotone families with a full PNT:**
  (a) Digit-sum thresholds near $n/2$, including majority: central limit theorem for digits of primes
  (Bassily-Katai 1995) and the local limit theorem of Drmota-Mauduit-Rivat, Compos. Math. 145 (2009) (count of primes
  with digit sum $k$, uniform near $n/2$); also Bourgain, arXiv:1211.3430 (unpublished), with error $O(n^{-c}N)$.
  Digit sum $\ge\alpha n$ with $1/2<\alpha<0.7375$: only a lower bound for the count, $\gg x^{2(1-\alpha)}e^{-c(\log
  x)^{1/2+\epsilon}}$ with $x=2^n$ (E. Naslund's answer on MO q/97288, 2012, citing his arXiv note).
  (b) "Digits equal to 1 on a set $A$" (a subcube, monotone, density $2^{-|A|}$): asymptotic for $|A|<cn$ (Bourgain,
  "Prescribing the binary digits of primes, II", Israel J. Math. 206 (2015) 165-182, arXiv:1307.0398, relative error
  $n^{-A}$). Earlier $|A|<c(n/\log n)^{4/7}$ (Bourgain, Israel J. Math. 194 (2013) 935-955), and Harman-Katai, Acta
  Arith. 133 (2008) 171-184.
  (c) Intervals $[a,2^n)$ (monotone): the classical PNT.
- **Neighbouring digital PNTs, not this problem:** AC$^0$ functions vs $\mu$ (Green, CPC 21 (2012) 942-951); for
  $\Lambda$ this also follows from Prop. 2 plus Linial-Mansour-Nisan (my aside; I did not check where it is stated);
  Rudin-Shapiro and degree-$d$ digit patterns (Mauduit-Rivat 2015); two bases (Drmota-Mauduit-Rivat, Duke 2020);
  missing digits (Maynard, Invent. Math. 217 (2019) 127-218; IMRN 2022); a positive proportion of preassigned digits in
  large bases (Swaenepoel, Proc. LMS 121 (2020) 83-151); A. Pozdnyakov, "On (not) learning the Möbius function",
  arXiv:2604.23427 (25 Apr 2026), which cites Bourgain's Mobius-monotone theorem.
- **Methods:** Fourier-Walsh analysis; Bshouty-Tamon tail $\sum_{|S|>m}\hat f(S)^2\le I(f)/(4m)$ with
  $I(f)=\sum_j{\rm Inf}_j f\le\sqrt n$ for monotone $f$; Bourgain's Prop. 2 (circle method, Gallagher-Iwaniec
  zero-free region for 2-power conductors, zero density; it breaks the $\sqrt n$ barrier, up to level
  $n^{4/7-\varepsilon}$); the "flattening" shadow $\tilde\Lambda$ with $\|\tilde\Lambda\|_2\asymp\|\tilde\Lambda\|_1$;
  an upper-bound sieve for prime pairs with difference $2^k-2^j$.

## 4. Literature search record (2012 to 5 Dec 2026)

- Semantic Scholar, citations of arXiv:1211.6760: 7 records. These are Drmota-Mauduit-Rivat "Prime numbers in two bases"
  (Duke 2020), Mauduit-Rivat "Prime numbers along Rudin-Shapiro sequences" (JEMS 2015), Bourgain "Prescribing the
  binary digits of primes, II" (3 records), and two unrelated Boolean-function papers.
- OpenAlex `cites:W2161171711` (journal version): 3. These are Mauduit-Rivat 2015, Bourgain Prescribing II, and
  Drmota-Mauduit-Rivat 2020. OpenAlex keyword search "monotone Boolean primes Bourgain": nothing new. Crossref: DOI
  confirmed. zbMATH Open API: Zbl 1370.11113, review text unavailable.
- How the citing papers use it: Mauduit-Rivat (JEMS 2015) say "(see [5] for a lower bound for the number of primes
  captured by these functions)". Prescribing II cites it as background only. Drmota-Mauduit-Rivat 2020 is background.
  None addresses the asymptotic.
- arXiv API (title/abstract): abs:"monotone Boolean" AND abs:prime*; all:"monotone Boolean" AND all:"von Mangoldt";
  all:monotone AND all:"binary digits" AND all:primes; abs:"Fourier-Walsh" AND abs:primes; abs:Walsh AND
  abs:"von Mangoldt"; abs:"Boolean function" AND abs:"prime number theorem"; abs:"binary digits" AND abs:primes AND
  abs:Boolean. Nothing relevant beyond 1211.6760 (hits were circuit-complexity papers and one unrelated
  short-interval paper).
- Web searches: "Monotone Boolean functions capture their primes"; Kalai + monotone + prime number theorem; "monotone
  prime number conjecture"; primes "monotone Boolean" asymptotic formula / upper bound; Bshouty Tamon + von Mangoldt;
  2024-2026 digital PNT for Boolean functions; Mauduit-Rivat Rudin-Shapiro + Bourgain monotone. Also read: Kalai's
  posts of 21 Feb 2011, 15 Dec 2024 and 24 Nov 2026; MathOverflow q/97288 and q/57543 (via the API); Rivat's survey
  slides "Digital properties of prime numbers" (2016); arXiv:2604.23427 (2026).
- Not accessible: the cited-by list of the main commercial scholarly search engine (open citation graphs were used
  instead), the journal's pp. 299-307, and the MathSciNet review.
- **Conclusion:** no proof or disproof of the asymptotic, and no improvement of Bourgain's monotone result, through
  Dec 2026.

## 5. Precise open statement (after correcting the normalization)

For monotone $f:\{0,1\}^n\to\{0,1\}$ supported on $[x_0=1]$, with $\mu=2^{-n}|f^{-1}(1)|$:
is $\langle\Lambda,f\rangle=2\mu+o(1)$ uniformly, i.e. $\sum_{x<2^n}\Lambda(x)f(x)=2|f^{-1}(1)|+o(2^n)$? The lower half,
$\ge 2\mu-o(1)$, is published (journal Theorem 1). The upper half, $\le 2\mu+o(1)$, is what Bourgain leaves open.

## 6. Referee check of the cataloger's sketch

Notation: $|x|=\sum_j x_j$. Shadows of a function $g$ on the cube:
$Dg(y)=\sum_{j:\,y_j=0}g(y+2^j)$ (Bourgain's $\tilde\Lambda=D\Lambda$, (1.4)), and the up-shadow
$Ug(y)=\sum_{j:\,y_j=1}g(y-2^j)$ (new name). Take $f$ monotone, supported on $[x_0=1]$, with mean $\mu$.

### 6.1 Inputs (all used by Bourgain himself, or elementary)
(A) Prop. 2 (quoted in 1a). (B) PNT: $\hat\Lambda(\emptyset)=1+O(e^{-c\sqrt n})$ and $\hat\Lambda(\{0\})=-\hat\Lambda(\emptyset)+
O(n2^{-n})$. (C) Pair sieve: $\|D\Lambda\|_2,\|U\Lambda\|_2\ll n$ in normalized $L^2$. Both reduce, after the substitution
$z=y\pm2^j$, to $\sum_{j,k}\sum_z\Lambda(z)\Lambda(z+2^k-2^j)\ll n^2N$. (D) Bshouty-Tamon:
$\sum_{|S|>m}\hat f(S)^2\le I(f)/(4m)\le\sqrt n/(4m)$, and $\sum_{j\ge1}|\hat f(\{j\})|=\frac12\sum_{j\ge1}{\rm
Inf}_jf\le\sqrt n/2$. (E) Hoeffding: $\#\{x<N:|x|>n/2+t\}\le Ne^{-2t^2/n}$, together with $\Lambda\le n\log 2$.

### 6.2 Step (i), sharp lower bound: CORRECT (but already in the journal version)
From (1.5), split at $t=\sqrt{n\log n}$: $\langle D\Lambda,f\rangle\le(\frac n2+t)\langle\Lambda,f\rangle+n\cdot n\log2\cdot
e^{-2t^2/n}=(\frac n2+t)\langle\Lambda,f\rangle+\log 2$. With (3.18) this gives $\langle\Lambda,f\rangle\ge2\mu-
O(n^{-1/28}\log n)$. No arithmetic input is needed for the exceptional set: the crude bound $\Lambda\le n\log2$
suffices. The cataloger's claim is right, but the conclusion is Bourgain's journal Theorem 1.

### 6.3 The level-<=2 bookkeeping (checked by hand and numerically)
Exact Walsh identities, valid for any function $g$ in place of $\Lambda$:
$\widehat{D\Lambda}(S)=(\frac n2-|S|)\hat\Lambda(S)+\frac12\sum_{j\in S}\hat\Lambda(S\setminus j)-\frac12\sum_{j\notin
S}\hat\Lambda(S\cup j)$. This is Bourgain's (3.8), where "$=\tilde\Lambda(S)$" is a typo for "$\hat\Lambda(S)$".
$\widehat{U\Lambda}(S)=(\frac n2-|S|)\hat\Lambda(S)-\frac12\sum_{j\in S}\hat\Lambda(S\setminus j)+\frac12\sum_{j\notin
S}\hat\Lambda(S\cup j)$.
With (A) and (B), up to $O(ne^{-n^{3/7}/2})$, the values of $(\widehat{D\Lambda},\widehat{U\Lambda})$ are:
$S=\emptyset$: $(\frac{n+1}2,\frac{n-1}2)$; $S=\{0\}$: $(-\frac{n-3}2,-\frac{n-1}2)$; $S=\{j\}$, $j\ge1$: $(\frac12,-\frac12)$;
$S=\{0,j\}$: $(-\frac12,\frac12)$. Every other $S$ with $|S|\le n_0-1$ has $\ell^2$ mass $\le n^2e^{-n^{3/7}}$ (as in
(3.15)). Using $\hat f(\{0\})=-\mu$ and $\hat f(\{0,j\})=-\hat f(\{j\})$ (because ${\rm supp}f\subset[x_0=1]$), and
splitting at $m=K\sqrt n$ with $K=n^{1/14}(\log n)^{-2}$ via (C) and (D):
$$\langle D\Lambda,f\rangle=(n-1)\mu+\sum_{j\ge1}\hat f(\{j\})+O(K^{-1/2}n),\qquad
\langle U\Lambda,f\rangle=(n-1)\mu-\sum_{j\ge1}\hat f(\{j\})+O(K^{-1/2}n).$$
The first line is Bourgain's (3.17)-(3.18). Note that Bourgain's (3.9) value $\frac{n-1}2$ should be $\frac{n+1}2$;
this is harmless, since it only strengthens his inequality.

### 6.4 Steps (ii)-(iii), matching upper bound: PLAUSIBLE, no flaw found
- The critical new step is the reverse comparison, which is exact and uses only monotonicity and $\Lambda\ge0$:
  $\langle U\Lambda,f\rangle=2^{-n}\sum_x\Lambda(x)\sum_{j:x_j=0}f(x+2^j)\ge2^{-n}\sum_x\Lambda(x)(n-|x|)f(x)$.
  Split as in 6.2: $(\frac n2-t)\langle\Lambda,f\rangle\le\langle U\Lambda,f\rangle+\frac{\log 2}{2}$. Therefore
  $\langle\Lambda,f\rangle\le\frac{(n-1)\mu+\sqrt n/2+O(K^{-1/2}n)}{n/2-\sqrt{n\log n}}+O(\frac1n)=2\mu+O(n^{-1/28}\log n)$.
- **The reflection $x\mapsto2^n-x$ (cataloger's (ii)) preserves everything the proof uses.** For odd $x$ it fixes $x_0=1$
  and complements digits $1..n-1$, so it swaps up-sets and down-sets of the odd subcube. Set $\Lambda'(y)=\Lambda(2^n-y)$.
  Then $\hat{\Lambda'}(S)=(-1)^{|S\setminus\{0\}|}\hat\Lambda(S)+O(n2^{-n})$ (the error comes only from $x=2^k$), so
  Prop. 2 transfers. The pair-sieve input is identical: substitute $z=2^n-y-2^k$ to get the same differences
  $2^k-2^j$. The parity structure is the same ($\hat{\Lambda'}(\{0\})\approx-1$), and the test function $(1_{\rm
  odd}-f)\circ\phi$ is monotone and supported on $[x_0=1]$. In fact $D(\Lambda')\circ\phi=U\Lambda$ on odd numbers,
  apart from $j=0$ terms supported on $y-1\in\{2^k\}$. So the reflection route and the up-shadow route are the same
  computation. The cataloger's (iii) then reads $\langle\Lambda,f\rangle=\langle\Lambda,1_{\rm odd}\rangle-
  \langle\Lambda',(1_{\rm odd}-f)\circ\phi\rangle\le1-2(\frac12-\mu)+O(n^{-1/28}\log n)$.
- **The full complement $x\mapsto2^n-1-x$ does NOT work verbatim.** It sends odd to even. The image of $1_{\rm odd}-f$ is
  supported on $[x_0=0]$, and its zero-extension is not monotone in direction 0, which breaks (1.3) on the full cube
  and the parity step in (3.17) (it needs ${\rm supp}\subset[x_0=1]$ and $\hat\Lambda(\{0\})\approx-1$). It can be
  repaired by passing to the $(n-1)$-cube of digits $1..n-1$, where it becomes the map above.

### 6.5 Resulting candidate theorem (CONJECTURE until audited)
For every monotone $f:\{0,1\}^n\to\{0,1\}$ and $n$ large,
$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2\,\#\{x<2^n\ \text{odd}: f(x)=1\}\Big|\ll2^n\Big(\sqrt{I(f)}\,n^{-2/7}\log n+
\mu\sqrt{\tfrac{\log n}{n}}+\tfrac{I(f)}n+\tfrac1n\Big)\ll2^nn^{-1/28}\log n,$$
where $I(f)\le\sqrt n$ is the total influence. There is no density hypothesis, and the bound is uniform in $f$. The
$I(f)$ form uses $\sum_{|S|>m}\hat f^2\le I(f)/(4m)$ with $m\approx n^{4/7}(\log n)^{-2}$. With the level-1 inequality
$\sum_j\hat f(\{j\})^2\ll\mu^2\log(e/\mu)$, so that $I(f)\ll\mu\sqrt{n\log(e/\mu)}$, the ratio tends to 1 as soon as
$\mu\ge n^{-1/14}(\log n)^C$ (Bourgain's form needs $\mu>c$). Counting primes instead: $\#\{p<2^n:f(p)=1\}=
\frac{1+O(\log n/n)}{n\log2}\sum\Lambda f+O(2^n/n^2)$.

### 6.6 Small issues in the arXiv text (none affects the argument)
(3.8) typo ($\tilde\Lambda(S)$ for $\hat\Lambda(S)$). (3.9) sign slip ($\frac{n-1}2$ should be $\frac{n+1}2$). (3.4) as
stated, uniformly "$\lesssim N$" for all $j\ne k$, ignores the singular series $\mathfrak S(2^k-2^j)$. That series is
unbounded: it is $\gg\log\log n$ when $k-j$ is divisible by every integer up to $c\log n$, because then $2^{k-j}-1$ is
divisible by every odd prime up to $c\log n$. (3.5) still holds: $\mathfrak S$ depends only on the odd part
$2^{k-j}-1$, and a Romanoff-type lemma ($\sum_{d\ {\rm odd,\ squarefree}}\prod_{p|d}\frac1{p-2}\cdot\frac1{{\rm
ord}_d2}<\infty$) gives $\sum_{m\le n}\mathfrak S(2^m-1)\ll n$, hence $\sum_{j\ne k}\mathfrak S(2^k-2^j)\ll n^2$.
In (3.17), $\sum_{j\ge1}\mathbb E[\varepsilon_jf]=-\frac12\sum{\rm
Inf}_jf\in[-\frac{\sqrt n}2,0]$ is fine. The bibliography labels [B1]/[B2] are swapped relative to the text. The
standing caveat: Prop. 2 is only sketched ("Some adjustments of this rather tedious argument ..."); any new result
inherits this dependence, exactly as Bourgain's theorem does.

### 6.7 Assessment
- (i) CORRECT, not new.
- (ii) CORRECT for $x\mapsto2^n-x$. For $x\mapsto2^n-1-x$ it needs the $(n-1)$-cube reduction.
- (iii) PLAUSIBLE: complete as far as I can see.
- The load-bearing checks for the auditor are: the reverse comparison in 6.4; the $U\Lambda$ Walsh identity and the
  level-<=2 table in 6.3; $\|U\Lambda\|_2\ll n$ in (C); and the use of Prop. 2 up to level $K\sqrt n+1\le n_0$.

## 7. Numerical sanity check (NUMERICAL; evidence only, not part of any proof)

Script: /agent/work/monotone-pnt/check_shadows.py (floating point, exact $\Lambda$ by sieve, fast Walsh transform). It is
not committed; copy it if needed.
- n = 18 and 22: the Walsh identities for $D\Lambda$ and $U\Lambda$ hold to $7\cdot10^{-15}$.
- $\widehat{D\Lambda}(\emptyset)=11.5012$ vs $\frac{n+1}2=11.5$, and $\widehat{U\Lambda}(\emptyset)=10.4995$ vs
  $\frac{n-1}2=10.5$ (n = 22).
- $\|D\Lambda\|_2/n=0.92$ and $\|U\Lambda\|_2/n=0.90$.
- On 11 monotone test functions (digit-sum thresholds, an interval, weighted threshold, tribes, low-bit DNF, random
  monotone 5-DNF, partial majority), both comparison inequalities hold. $\langle D\Lambda,f\rangle$ and
  $\langle U\Lambda,f\rangle$ match $(n-1)\mu\pm\sum_{j\ge1}\hat f(\{j\})$ to within 1-2%.
- $\langle\Lambda,f\rangle/(2\mu)\in[0.9998,1.0119]$ at n = 22; the largest deviation is for the sparsest threshold,
  $\mu=0.047$. This confirms the factor-2 normalization.

## 8. What would be new, and the top 3 feasible ideas (roughly 40 h)

1. **Two-sided PNT for all monotone $f$ (answers Bourgain's 2014 open problem).** Write the argument of Sections
   6.2-6.5 as NOTE.md with every input stated precisely: Prop. 2 as a black box with its exact hypotheses; the pair
   sieve with Romanoff averaging; Bshouty-Tamon with explicit constants. Then run the hostile audit and the blind
   reconstruction. Include the refined error in terms of $I(f)$ and the density range $\mu\ge n^{-1/14}(\log n)^C$.
   Feasibility: very high, hours. Novelty: high relative to the literature (explicitly open, no trace found). It is
   short, so state it as a note/corollary of Bourgain's method.
2. **Free extensions of 1, same audit.**
   (a) Unate functions (increasing in some digits, decreasing in others): mix up- and down-moves per coordinate. The
   comparison factor becomes a Hamming weight of $x\oplus$ a fixed mask, still concentrated by Hoeffding. Pair
   differences become $\pm2^j\pm2^k$, and the sieve is fine. Walsh magnitudes are unchanged.
   (b) Functions with alternation number $k$: by Markov's theorem, $f=m_1-m_2+m_3-\dots$ with nested monotone $m_i$,
   so linearity gives the PNT with error $O(kn^{-1/28}\log n)$. Hence the PNT holds for circuits with at most
   $(\frac1{28}-\varepsilon)\log_2n$ negation gates.
   Both are cheap and new if 1 is new.
3. **Better exponent or wider density range (harder).** The error $n^{-1/28}$ is forced by $K\le n^{1/14}$, i.e. by the
   range $n_0<n^{4/7}$ of Prop. 2, together with the polynomial Bshouty-Tamon tail. In Bourgain's Section 2 the
   $n^{4/7}$ comes from the Gallagher-Iwaniec zero-free region. The other constraint, $n_0\log n\ll\log B\ll
   n/\sqrt{n_0}$, allows $n_0$ up to $(n/\log n)^{2/3}$. Importing the major-arc treatment of Prescribing II, which
   removes the zero-free-region constraint, could give error $n^{-1/12+o(1)}$. This is heavy analytic number theory on
   top of a sketched proposition: low-to-moderate feasibility. Averaging Prescribing II's subcube asymptotics does not
   help, because its relative error is only $n^{-A}$.

Not recommended for 72 h: sparse monotone families of density $2^{-cn}$ (this contains the prescribed-digits problem);
base-$q$ analogues (they need a base-$q$ Prop. 2 beyond the $\sqrt n$ barrier); general low-influence non-monotone $f$
(the shadow trick needs monotonicity in each coordinate).

## 9. Entry for OPEN_STATUS.md (protocol format)

```
### AX1-084  Asymptotic PNT for monotone Boolean functions  -- STATUS: STILL OPEN (lower half solved; see note)
- Evidence: Bourgain, J. Anal. Math. 124 (2014) 297-307 (doi:10.1007/s11854-014-0033-6), Theorem 1: sum_{x<2^n}
  Lambda(x) f(x) > 2(1-o(1)) 2^n E[f] for monotone f on [x_0=1] with E f > c (full-cube mean; this is the expected
  count; arXiv:1211.6760v1 has only half). The asymptotic (matching upper bound) is stated as open there (p. 298).
- What remains: the upper bound sum Lambda f <= (2+o(1)) 2^n E[f]. A short dual-shadow argument (up-shadow, or the
  reflection x -> 2^n - x on odd x) seems to give it with error O(2^n n^{-1/28} log n), using only Bourgain's inputs.
  PLAUSIBLE, unaudited: targets/monotone-pnt/STATUS.md Section 6.
- Searches done: Semantic Scholar + OpenAlex citations (3 citing papers, all background), arXiv API keyword queries,
  web searches, Kalai blog 2011/2024/2026, MathOverflow q/97288 and q/57543, zbMATH, journal preview pp. 297-298.
- Most recent source confirming openness: an online open-problem catalogue (retrieved 5 Dec 2026, page footer (c) 2026;
  entry id math-auth-8763221e7de223470faa; saved copy with URL in /agent/work/monotone-pnt/catalogue.html):
  "No published work resolves either direction; all known follow-ups treat only symmetric, digit-restricted,
  automatic, or Moebius-function analogues." (It wrongly credits
  the journal version with only the arXiv v1 constant, so its "sharp constant" item is out of date.) Primary source:
  Bourgain 2014 journal version, p. 298: "we leave this as an interesting open problem."
```
