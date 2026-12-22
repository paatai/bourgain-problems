# A geometric form of the condition inf D_E > 0 (auditor's remark, with proof)

Notation of PART2.md: ϰ(t) = 1/(2 sin²(t/2)), f_x(θ) = dist(θ,E)ϰ(|x − θ|), D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}. For x ∈ E_* and R > 0 let t_R(x) = ∫_{|θ−x|<R} f_x dθ ("amount of gaps that x sees at distances < R"; up to constants the sum of |W|²/dist(x,W)² over the Whitney arcs W at distance < R).

**Remark (E_* is not needed).** If x ≠ y are in E and x ∉ E_*, then D_E(x,y) = ∞. Indeed, let r = |x − y|/2. For |θ − x| ≥ r the function f_x is at most π/(2 sin²(r/2)), so its integral over {|θ − x| < r} is infinite; there |θ − y| ≥ r, so f_y is bounded. Hence inf{D_E(x,y): x ≠ y in E} = inf{D_E(x,y): x ≠ y in E_*} = Δ(E). In the same way t_R(x) = ∞ for x ∈ E∖E_* and all R > 0, so (G) below may be required for all x ≠ y in E.

**Proposition.** Let E be a closed null set. Then inf{D_E(x,y): x ≠ y in E_*} > 0 if and only if there are A < ∞ and c > 0 such that

  t_{A|x−y|}(x) + t_{A|x−y|}(y) ≥ c for all x ≠ y in E_*.  (G)

*Proof.* Let d = |x − y|.

(a) Let A ≥ 2. For |θ − x| ≥ Ad both |x − θ| and |y − θ| are ≥ |θ − x|/2 and differ by at most d, so |ϰ(|x − θ|) − ϰ(|y − θ|)| ≤ C d|θ − x|^{−3}. As dist(θ,E) ≤ |θ − x|, this part of D_E(x,y) is at most 2C∫_{Ad}^∞ d r^{−2} dr = 2C/A. For |θ − x| < Ad use |f_x − f_y| ≤ f_x + f_y. So D_E(x,y) ≤ t_{Ad}(x) + t_{(A+1)d}(y) + 2C/A. If D_E ≥ δ for all pairs, take A = 2 + 4C/δ and get (G) with A + 1 and c = δ/2.

(b) Let |θ − x| < Ad and m = (x + y)/2 (one of the two midpoints; the other one is m + π). From sin²((y − θ)/2) − sin²((x − θ)/2) = sin((y − x)/2) sin(m − θ) and |y − θ| ≤ (A + 1)d we get

  |ϰ(|x − θ|) − ϰ(|y − θ|)| = ϰ(|x − θ|)·sin(d/2)|sin(θ − m)|/sin²((y − θ)/2) ≥ c ϰ(|x − θ|)·dist(θ,{m, m + π})/((A + 1)²d).

Let 0 < η ≤ ¼. The θ with dist(θ,{m, m + π}) ≥ ηd contribute at most C(A + 1)²η^{−1}D_E(x,y) to t_{Ad}(x). For the others |θ − x| ≥ d/4, so f_x ≤ |θ − x|ϰ(|θ − x|) ≤ 2π²/d, and they contribute at most 8π²η. Hence t_{Ad}(x) ≤ C(A + 1)²η^{−1}D_E(x,y) + 8π²η, and the same for y. If D_E(x_n,y_n) → 0, take η = min(¼, D_E(x_n,y_n)^{1/2}); so t_{Ad}(x_n) + t_{Ad}(y_n) → 0 for every A, and (G) fails. ∎

**Consequences (with Theorem C).**

1. *E ∈ S_3 if and only if |E| = 0 and (G) holds for some A, c:* of two different points of E_* at least one sees a fixed amount of gaps within a distance comparable to their mutual distance.
2. *S_3 is invariant under bi-Lipschitz homeomorphisms φ of T.* If φ is K-bi-Lipschitz, then null sets go to null sets, dist(φ(θ),φ(E)) ≍ dist(θ,E), |φ(x) − φ(θ)| ≍ |x − θ| and dφ(θ) ≍ dθ with constants that depend on K. So φ(E)_* = φ(E_*), and t for φ(E) at φ(x) with radius R is between c(K)t_{R/K}(x) and C(K)t_{KR}(x). Hence (G) for E gives (G) for φ(E) with other constants.

Consistency: S_3 is invariant under disc automorphisms by its definition. D_E itself is not invariant under them (the weight |φ'(θ)|/|φ'(x)| appears, and M_E is not bounded on E_*), but (G) is. So there is no contradiction to Theorem C.
