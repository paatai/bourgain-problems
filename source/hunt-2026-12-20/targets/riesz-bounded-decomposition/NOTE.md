# P168: what is attacked, and the result

**Question (Bourgain and Brezis, J. Amer. Math. Soc. 16 (2003), pp. 395-396).** For which spaces \(X\), \(W^{1,d}\subset X\subset\mathrm{BMO}\), is every \(F\in X\) a sum \(\sum R_jY_j\) with \(Y_j\in L^\infty\) (weak form), or with \(Y_j\in L^\infty\cap X\) if the Riesz transforms are bounded on \(X\) (strong form)?

**What does not count as a solution.** By duality the largest space for the weak form is the dual of \(\dot W^{1,1}\) (Liu and Xiao). This is a reformulation: it does not say for a given \(X\) whether \(X\) is contained in it. The same holds for the test on sets of finite perimeter (Theorem A of `CONSTRUCTOR.md`), which is known in substance.

**Verdict: PARTIAL-CLAIM.** The question is decided for families of spaces, not for a general \(X\).

1. For the critical Besov and Triebel-Lizorkin spaces with Morrey norms \(B^s_{p,q}\), \(F^s_{p,q}\) (\(1\le p<\infty\), \(1\le q\le\infty\)) that contain \(W^{1,d}\): strong form if and only if \(s>1/p\); weak form if and only if \(s>1/p\), or \(X=B^{1/p}_{p,1}\), or \(X=F^1_{1,q}\). Example: \(Q_\alpha(\mathbb R^d)\) has both forms if and only if \(\alpha>1/2\).
2. The strong form does not follow from the weak form, also for spaces that are invariant under the Riesz transforms: \(B^{1/p}_{p,1}\), \(1<p<\infty\), and \(F^1_{1,q}\), \(2\le q\le\infty\).
3. \(\dot W^1E\), \(E\) rearrangement-invariant with Boyd indices in \((0,1)\): strong form if and only if \(E\subset L^{d,\infty}\).

**Where the difficulty was.** At \(s=1/p\) the first plan was to prove the strong form; the gain and the loss of the construction are then equal. This led to the obstruction: a density on a hyperplane that varies slowly at every scale and still concentrates on small sets.

**What stays open.** A condition on a general \(X\), for both forms. The strong form for \(p=1\), \(s>1\), except for \(F^d_{1,q}\) and \(B^d_{1,1}\), which are contained in \(L^\infty\) (all these spaces are outside the range of the question), and for \(\dot W^1E\) if a Boyd index is \(0\) or \(1\).

**State of the checks (22 December 2026).** `AUDIT.md`: valid with minor fixes (novelty, credit, wording), all entered. `BLIND.md`: an independent proof of the statements on \(B^s_{p,q}\) and of the existence of an invariant space with the weak and without the strong form. The statements on \(F^s_{p,q}\), on \(\dot W^1E\), on the torus, and the negative strong form of \(B^{1/p}_{p,1}\) for \(p>d\) passed the audit only. No human has checked the proofs.

**Files.** `CONSTRUCTOR.md` (all proofs, more examples, Theorem G on logarithmic smoothness, which is not in the paper), `SHEET-TEXT.md` (texts for the sheet and the lists), `LOG.md`, `check_walk.py` with output (sanity check, not part of a proof), `refs/` (sources). Paper: `papers/p168-bounded-riesz-decompositions.tex`.
