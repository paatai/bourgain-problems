# sidon-ave: LOCKED NOTE (coordinator, 2026-12-05 12:55 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
J. Bourgain, M. Lewko, "Sidonicity and variants of Kaczmarz's problem", Ann. Inst. Fourier 67 (2017), arXiv:1504.05290
(TeX: /agent/work/arxiv/txt/1504.05290v3.txt). Theorem thm:RadMajor (eq:radMaj, (1.5) in the deep-status file):
for a psi_2(C) system phi_1..phi_n uniformly bounded by M and vectors x_1..x_n in a normed space X,
  int || sum_j phi_j(w) x_j || dw  <~  C M  int || sum_j r_j(w) x_j || dw.
Problem pro:Ave (Problem 10.3, verbatim): "Are all orthonormal $\psi_2(C)$ averages equivalent? In other words, if
$\phi_1,\phi_2,\ldots,\phi_n$ are uniformly bounded, orthonormal and $\psi_2(C)$ can the inequality \eqref{eq:radMaj}
be reversed?"  Note added (same paper): Pisier proved the 2-fold tensor of a psi_2 OS is Sidon; "This raises the
problem of deciding if Rademacher-Sidonicty implies that the three or two-fold tensor is Sidon. This would follow from
an affirmative answer to Problem \ref{pro:Ave}."
Definitions (from BL): psi_2(C): ||sum a_j phi_j||_{psi_2} <= C (sum |a_j|^2)^{1/2}; Sidon: ||sum a_j phi_j||_inf >=
gamma sum |a_j|; Rademacher-Sidon: int ||sum r_j(w) a_j phi_j||_inf dw >= gamma sum |a_j|. thm:CE: there are real OS
(n+1 elements, bounded by 7, psi_2(C) universal) with ||sum a_j phi_j||_inf <~ (log n)^{-1/2} sum |a_j| for some a.
Openness: targets/sidon-union/STATUS.md (no later work on 10.3; Pisier, Talagrand 2021, Astashkin 2017 to be checked
for novelty of a negative answer).

## 2. Target claims (CLAIM until audited)
C1 (negative answer to the literal Problem 10.3): there is no K(C, M) such that int||sum r_j x_j|| <= K int||sum phi_j
   x_j|| for all bounded orthonormal psi_2(C) systems and all x_j in all normed spaces. Quantitatively: there exist
   orthonormal systems bounded by sqrt2 (or an absolute constant), psi_2 with an absolute constant, of size n, whose
   best reverse constant is >= c sqrt(log n). Mechanism proposed by the deep-status worker (STATUS.md Sec. 6.1):
   independent copies with independent signs, vectors in l_inf^m; uniform reverse domination would force every
   bounded psi_2 system to be Sidon, contradicting thm:CE; explicit version with stopped walks.
C2 (sharpness): is the reverse constant always O_{C,M}(sqrt(log n))? (upper bound via psi_2 / Dudley / contraction?)
C3 (the meaningful weaker form V1, "l1-level converse"): formulate precisely what survives and whether it is open; it
   would imply Pisier's 2-fold theorem. Do not claim it unless proved.

## 3. Forbidden / false routes
- Do not confuse orthonormal systems on a probability space with characters (for characters many statements are true).
- The scalar case X = R cannot give a counterexample (both sides ~ ||x||_2 up to constants by Khintchine/psi_2 and
  orthonormality? check); vector-valued X is essential.

## 4. Claim ledger
- C1: CLAIM (unaudited argument + exact enumeration L = 6, 10, 14 by the deep-status worker).
