# Corrections to P334_TORAL_THEOREM.tex

`P334_TORAL_THEOREM.tex` (sha256 `49d8a4f09fc5b14624084d8e0d4926ce24f4b8fc722ef06643cfbdb2333f6353`) is the text under audit. It is not changed. Corrections are collected here and are made only in the combined paper in `next/`.

## 1. Section 1.3, first paragraph: the exceptional couplings are not always the end of Herman's range

Found by the auditor of the paper (AUDIT.md of `targets/lyapunov-trig-poly`, "Combined version", R1). I checked it: correct. It is a sentence of the introduction. No statement of a theorem and no proof uses it.

If |c_{k_s}| > |c_{k_u}|, then Lemma 5 gives L_lambda(E) > 0 already for |lambda| > 1/|c_{k_s}|, so the values +-1/|c_{k_u}| lie inside Herman's range. Example: Arnold's cat map and f = 2 cos 2 pi x_1 + 6 cos 2 pi x_2. Here v^u = (phi, 1) and v^s = (1, -phi) with phi = (1 + sqrt 5)/2, so k_u = (1,0) with the coefficient 1 and k_s = (0,-1) with the coefficient 3. The values are +-1, and Herman's range is |lambda| > 1/3. By Theorem 3(b) there is no zero at +-1.

The title of the file is right: a zero can occur only if |lambda c_{k_u}| = |lambda c_{k_s}| = 1, and this is the end of Herman's range.

Old:

    By Herman's bound $L_\lambda(E)\ge\log|\lambda c_{k_u}|$ (Lemma~\ref{lem:herman}) these are the end of the range of Herman's method. So below that range positivity always holds, with a lower bound that is uniform in $E$. At the two exceptional couplings positivity can fail (Theorem~2 of the paper: for every $A$ there is an $f$ with a zero there), and it can hold (Corollary~\ref{cor:cosine}).

New:

    Herman's method gives $L_\lambda(E)\ge\log|\lambda c_{k_u}|$ and $L_\lambda(E)\ge\log|\lambda c_{k_s}|$ (Lemma~\ref{lem:herman}), so it covers the couplings with $|\lambda|\max(|c_{k_u}|,|c_{k_s}|)>1$. Below this range positivity always holds, with a lower bound that is uniform in $E$. A zero is possible only if $|c_{k_u}|=|c_{k_s}|$, and then the two exceptional values are the end of the range. At these values positivity can fail (Theorem~2 of the paper: for every $A$ there is an $f$ with a zero there), and it can hold (Corollary~\ref{cor:cosine}).

## 2. Section 1.4: wrong equation in the idea of the proof

Found by the auditor of the paper (R2). I checked it: correct. The proof in Section 7 uses the right equation (7.2) and is not affected.

With a constant c in place of eps, equation (1.2) reads U(Ax) + U(A^{-1}x) = c (E - lambda f(x)) U(x). Comparing the extreme frequencies would give |lambda c_{k_u}| = |lambda c_{k_s}| = 1/|c|, and not the relation |lambda c_{k_s}| = |c| = 1/|lambda c_{k_u}| in the same sentence. For c = eps = +-1 both equations are the same.

Old:

    then gives an equation of the form \eqref{eq:criterion} with a constant $c$ in place of $\eps$, and comparing the extreme frequencies on both sides one finds

New:

    then gives an equation $(E-\lambda f(x))\,U(x)=c^{-1}U(Ax)+c\,U(A^{-1}x)$ with a real constant $c\ne0$, which for $c=\eps$ is \eqref{eq:criterion}, and comparing the extreme frequencies on both sides one finds
