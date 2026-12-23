# Changes in the paper P128 for Theorems E and D (class U, symmetric Cantor sets)

Written 22 December 2026, 17:45 UTC; revised 18:15 UTC after the audit. Paper:
`papers/p128-null-sets-uniqueness-harmonic-functions.tex`, sha256 `ca6efcbc...2da9` (only read, not changed).
The changes that belong to Theorem C (class S_3) are listed separately in `p128-s3/paper-draft/PAPER-CHANGES.md`.
Both lists can be used together; places that occur in both are marked with (S_3).

**State of the checks (18:15 UTC).** `../AUDIT.md` (18:12 UTC, final): Theorem E and Theorem D with their corollaries are VALID WITH
MINOR FIXES; no gap and no error. The blind reconstruction of Theorem E is running (final 21:30 UTC). The auditor has checked
the frozen texts `../THEOREM-E.md` and `../CONSTRUCTOR.md`, not the LaTeX text. The LaTeX text was compared step by step with them only by me.
Not in the frozen texts, hence not audited: the second half of Remark `rem:Ucarl` (if kP_k is bounded, then neither (a) nor (b) applies;
the auditor notes the same fact in Section 6.4 of his report).

**The fixes of the audit are entered:** F1 = paragraph "Numbering" in Section `ss:convU`, with the example; F2 = "eps-bar_k <= 1/400" at the beginning of
Section `ss:Upartb`; F3 = (i) the estimate `eq:Ukap` is stated for all w, (ii) Section `ss:Uorder` "The order of the constants" with (K1)-(K8) and the sentence
that K_0 (= N_0 in THEOREM-E.md) depends only on gamma (= kappa), (iii) "the finitely many other eps_j are arbitrary". The part beta > 1 is
credited to Carleson in the corollary, in the paragraph after it and in the abstract.

## New text

- `intro-theorem.tex`: Theorem `thm:cantorU`, Corollary `cor:threshold`, one paragraph.
  Place: before "The last theorem is about $S_3$. For a null set $E$ and $x,y\in E_*$ let".
- `section-cantor-U.tex` (= part1 ... part5): the proof. Place: before
  `\section{A necessary condition for ...}\label{sec:necessary}`.
- Test: `python3 build_test.py` compiles a copy in /tmp: 33 pages, no undefined or double labels, no overfull boxes.

**Main statement** is part (a) (Theorem E) with the corollary. **Part (b) (Theorem D) is kept because it adds a class
of sets:** if eps_j = 1/(4i) for j = 4^i and eps_j = 2^{-j} for all other j, then (b) applies
(P_k (eta_k + sup_{j>k} eps_j)^{-1/2} >= c i^{1/4} for k = 4^i), but every non-increasing majorant (a_j) has
sum a_j^2 = infinity, so (a) does not apply; and P_k log(1/eta_k) -> 0, so the old Theorem `thm:cantor`(b) does
not apply. Its proof is also the simplest form of the method and comes first in the section. If space matters, (b) can be left out; then
leave out Section `ss:Upartb` and the last two sentences of the paragraph in `intro-theorem.tex`, but keep the
old Theorem `thm:cantor`(b).

## Sentences that have to change

1. **Abstract, (4).** Now: "is in $S_3$ if and only if $\sum_j\eps_j^2=\infty$; we also give a condition which implies that it is in $U$,
   but for $U$ some cases stay open."
   New (second and third sentence in the words accepted in AUDIT.md, Section 6.3): "is in $S_3$ if and only if $\sum_j\eps_j^2=\infty$. If
   $\eps_j=\beta/(j+1)$ for all large $j$, we prove that it is in $U$ if $\beta<1$. If $\beta>1$, then it is not in $U$ by a theorem of Carleson. We do not
   decide the case $\beta=1$."

2. **Paragraph after Theorem `thm:cantor`.** Now: "If $\sum_j\eps_j^2<\infty$, $\sum_kP_k=\infty$ and
   $\limsup_kP_k\log(1/\eta_k)<\infty$, then $E\notin S_3$, but Theorem~\ref{thm:cantor} does not decide whether $E\in U$.
   An example is $\eps_j=1/(j+1)$, where $P_k=1/(k+1)$ and $\eta_k$ is comparable to $1/k$."
   New: "The next theorem is a much stronger form of (b)." (The example eps_j = 1/(j+1) is now in the paragraph
   after Corollary `cor:threshold`. The old sentence stays true, but it no longer describes what is open.)

3. **Section `ss:new`, first sentence.** Now: "As far as we know, Theorems~\ref{thm:finite}--\ref{thm:cantor} and
   part (b) of Theorem~\ref{thm:necessary} are new."
   New: "As far as we know, Theorems~\ref{thm:finite}--\ref{thm:cantorU} and part (b) of Theorem~\ref{thm:necessary}
   are new." (S_3: this sentence changes there, too.)

4. **Section `ss:new`, third bullet of the open cases.** Now: "symmetric Cantor sets with $\sum_j\eps_j^2<\infty$,
   $\sum_kP_k=\infty$ and $\limsup_kP_k\log(1/\eta_k)<\infty$ (they are not in $S_3$ by Theorem~\ref{thm:cantor}(a))."
   New: "symmetric Cantor sets with $\sum_j\eps_j^2<\infty$ and $\sum_kP_k=\infty$ that satisfy neither condition of
   Theorem~\ref{thm:cantorU} (they are not in $S_3$ by Theorem~\ref{thm:cantor}(a)). If $\eps_j=O(1/j)$, these are
   exactly the sets for which $kP_k$ is bounded and $\sum_kP_k=\infty$, for example $\eps_j=1/(j+1)$."
   (The first sentence is about the conditions with *any* admissible sequence (a_j) in (a). For eps_j = O(1/j) the
   last sentence is proved: if kP_k is unbounded, Corollary `cor:threshold`(a) applies; if kP_k <= C, then neither
   condition can hold, for any admissible sequence (a_j); see the note at the end of this file.)

5. **"Idea of the proofs", end of the third paragraph.** Now: "For the Cantor sets they show that the part of $\Phi$
   that comes from the gaps of the first $k$ steps is very small on most of the set that remains after $k$ steps, and
   then Jensen's inequality gives $\Phi=0$."
   Add: "For Theorem~\ref{thm:cantorU} we use this estimate a second time: the field of a small gap is a contour
   integral of the part of $\Phi$ that comes from the gaps of the same and of earlier steps, over a circle on which this part is
   already known to be small. So the fields of the small gaps are much smaller than their size alone would give, and this improves
   the estimate on the remaining set. It closes with an exponentially small bound."

6. **Section `ss:BC`.** The remark "This agrees with Theorem~\ref{thm:cantor}(b): ..." stays correct. The same remark
   for Theorem `thm:cantorU`(a) is Remark `rem:Ucarl` in the new section.

7. **Example `ex:U`** stays correct. Theorem `thm:cantor`(b) stays correct; it is contained in `thm:cantorU`(b). I recommend to
   keep it with its proof, because this proof is audited and reconstructed, and it is short.

8. **Section title** "Symmetric Cantor sets: proof of Theorem~\ref{thm:cantor}": no change needed.

9. **Provenance.** Add a paragraph; the sentence in square brackets only if the blind reconstruction is successful:
   "\emph{The second theorem on symmetric Cantor sets.} Theorem~\ref{thm:cantorU}, Corollary~\ref{cor:threshold} and
   Section~\ref{sec:cantorU} are due to the agent that found the other results, and were added last. Another agent, which had no part in finding them,
   checked the proofs line by line and found no error; it asked for small changes in the text, which are included here. [A further agent, which saw only the
   statement of Theorem~\ref{thm:cantorU}(a) and a hint in one sentence, proved it on its own.]" The auditor's status line is: "one hostile audit by a second AI agent;
   no blind reconstruction; not checked by a human expert". The sentence "The paper is unrefereed, and no human has checked it." stays.

10. **Sheet P128** (`problems/p128-.../problem.tex`), sentences accepted by the auditor (AUDIT.md, Section 6.3):
    - "Our progress", new item (6): "Let E be a symmetric Cantor set of length zero as in (4). If eps_j = O(1/j) and limsup_k kP_k = infinity, then E in U.
      In particular, suppose that beta = lim j eps_j exists in [0,infinity]. Then E in U if beta < 1, and E not in U if beta > 1; the second part is a theorem of Carleson.
      The case beta = 1 is not decided, for example eps_j = 1/(j+1). Also E in U if sum_j eps_j^2 < infinity and limsup_k P_k(eta_k + sup_{j>k} eps_j)^{-1/2} = infinity;
      this contains the sufficient condition in (4)."
    - "What remains", instead of the present clause on symmetric Cantor sets: "for a symmetric Cantor set of length zero with sum_j eps_j^2 < infinity and
      sum_k P_k = infinity to which none of the sufficient conditions in (4) and (6) applies, for example eps_j = 1/(j+1), whether E in U."
    - The status stays *partial* (half disk). In the yaml files: `problems.yaml` (our_progress) and `recorded_results.yaml`.
    - Not allowed (same section): "we describe U", "a complete classification of symmetric Cantor sets", "in U if and only if it is not a Beurling-Carleson set" (false),
      "the case beta = 1 is settled", "threshold" without "the case beta = 1 is open".

## What stays open for symmetric Cantor sets (exact)

- S_3: nothing (Theorem `thm:cantor`(a)).
- U, general: E is in S_3 (hence not in U) if sum eps_j^2 = infinity; E is not in U if sum P_k < infinity; E is in U under
  (a) or (b) of Theorem `thm:cantorU`. Everything else is open.
- U, with eps_j = O(1/j): open exactly if **k P_k is bounded and sum P_k = infinity**. Example: eps_j = 1/(j+1), P_k = 1/(k+1).
  For eps_j = 1/j + gamma/(j log j) (large j) we have P_k ~ c/(k (log k)^gamma): E in U for gamma < 0, E not in U for gamma > 1 (Carleson),
  open for 0 <= gamma <= 1 (AUDIT.md, Section 6.4).

## Note: if k P_k is bounded, neither condition can hold (proof; it is Remark `rem:Ucarl` of the new section)

Let sum eps_j^2 < infinity and n P_n <= C for all n. Let (a_j) be any sequence as in (a), tau_k = sum_{j>k} a_j^2,
m_k = min(a_k, tau_k). For large k and k < n <= k + 1/m_k the sum of the eps_j over k < j <= n is at most 1 (trivial if m_k = a_k,
by Cauchy-Schwarz if m_k = tau_k). As log(1 - eps) >= -2 eps for 0 <= eps <= 1/2, P_k <= e^2 P_n. Take
n = k + floor(1/m_k) >= 1/m_k: P_k <= e^2 C/n <= e^2 C m_k <= e^2 C h_k. So P_k/h_k is bounded, and (a) does not apply.
With eps-bar_k = sup_{j>k} eps_j and eta_k in place of a_k and tau_k: P_k <= e^2 C min(eps-bar_k, eta_k), so
P_k (eta_k + eps-bar_k)^{-1/2} -> 0, and (b) does not apply.
