# Changes in the paper P128 if Theorem E and Theorem D are confirmed

Written 22 December 2026, 17:45 UTC. Paper: `papers/p128-null-sets-uniqueness-harmonic-functions.tex`,
sha256 `ca6efcbc...2da9` (state of 17:41 UTC; only read, not changed).
The changes that belong to Theorem C (class S_3) are listed separately in `p128-s3/paper-draft/PAPER-CHANGES.md`.
Both lists can be used together; places that occur in both are marked with (S_3).

**State of the checks (17:45 UTC).** The frozen texts `../THEOREM-E.md` and `../CONSTRUCTOR.md` were read by the
coordinator. The hostile audit (bc-490c768f) and the blind reconstruction are running. Nothing of this
should go into the paper before the audit has confirmed it. The LaTeX text itself was compared step by step with
the frozen texts only by me.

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

1. **Abstract, (4).** Now: "we also give a condition which implies that it is in $U$, but for $U$ some cases stay open."
   New: "if $\eps_j=O(1/j)$ and $\limsup_kk\prod_{j\le k}(1-\eps_j)=\infty$, then it is in $U$. So for
   $\eps_j=\beta/(j+1)$ it is in $U$ if $\beta<1$ and not in $U$ if $\beta>1$; the case $\beta=1$ stays open."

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

9. **Provenance.** Add a paragraph; the parts in square brackets depend on the checks:
   "\emph{The second theorem on symmetric Cantor sets.} Theorem~\ref{thm:cantorU}, Corollary~\ref{cor:threshold} and
   Section~\ref{sec:cantorU} are due to the agent that found the other results, and were added last. [An agent that had no part in finding them
   checked the proofs line by line and found no error.] [Another agent, which saw only the statement and a hint in one
   sentence, proved it on its own.]" Nothing may be said here that has not happened. The sentence "The paper is
   unrefereed, and no human has checked it." stays.

10. **Sheet P128** (`problems/p128-.../problem.tex`): item (4) of "Our progress" (now: "If sum eps_j^2 < infinity and
    limsup P_k log(1/eta_k) = infinity, then E in U"), the sentence in "What remains" on Cantor sets, and the "State of the
    checks". The status stays *partial*. In the yaml files: `problems.yaml` (our_progress) and `recorded_results.yaml`.

## What stays open for symmetric Cantor sets (exact)

- S_3: nothing (Theorem `thm:cantor`(a)).
- U, general: E is in S_3 (hence not in U) if sum eps_j^2 = infinity; E is not in U if sum P_k < infinity; E is in U under
  (a) or (b) of Theorem `thm:cantorU`. Everything else is open.
- U, with eps_j = O(1/j): open exactly if **k P_k is bounded and sum P_k = infinity**. Example: eps_j = 1/(j+1), P_k = 1/(k+1).

## Note: if k P_k is bounded, neither condition can hold (proof; it is Remark `rem:Ucarl` of the new section)

Let sum eps_j^2 < infinity and n P_n <= C for all n. Let (a_j) be any sequence as in (a), tau_k = sum_{j>k} a_j^2,
m_k = min(a_k, tau_k). For large k and k < n <= k + 1/m_k the sum of the eps_j over k < j <= n is at most 1 (trivial if m_k = a_k,
by Cauchy-Schwarz if m_k = tau_k). As log(1 - eps) >= -2 eps for 0 <= eps <= 1/2, P_k <= e^2 P_n. Take
n = k + floor(1/m_k) >= 1/m_k: P_k <= e^2 C/n <= e^2 C m_k <= e^2 C h_k. So P_k/h_k is bounded, and (a) does not apply.
With eps-bar_k = sup_{j>k} eps_j and eta_k in place of a_k and tau_k: P_k <= e^2 C min(eps-bar_k, eta_k), so
P_k (eta_k + eps-bar_k)^{-1/2} -> 0, and (b) does not apply.
