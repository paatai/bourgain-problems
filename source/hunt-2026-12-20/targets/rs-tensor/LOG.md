# LOG — P372 (rs-tensor)

Times are UTC (PT = UTC − 8). Scratch downloads (arXiv sources, PDFs, search
scripts) are kept outside the repository in `/home/ubuntu/work/rs-tensor/`;
nothing there is part of a claim.

## 2026-12-21

**03:19** Read `ATTACK_PROTOCOL.md`, the hunt README/STATE/LOG, the sheets
P368–P372, and the earlier status file
`/home/ubuntu/work/bourgain72/targets/sidon-union/STATUS.md` (read-only).
Created this folder.

**03:20–03:35** Fetched arXiv sources: 1602.02430 (Pisier, MRL; v6 TeX),
1704.02969 (Pisier, JFAA), 1607.01053 (Pisier survey), 1504.05290
(Bourgain–Lewko), 1705.08680 and 1706.03844 (Pisier 2017, checked for any
mention of ⊗³: none). Read:

* MRL §1 (Thm 1.1, Def 1.6, Thm 1.10, Cor 1.11, Cor 1.12, Remark 1.13,
  Remark 1.17), §2 (Prop 2.1, Prop 2.3, Remarks 2.4–2.6, Thm 2.7, Remark 2.8),
  §5 (Prop 5.2, Prop 5.4, Prop 5.5, Thm 5.7).
* JFAA intro (the sentence "While we cannot decide this for k = 2 or k = 3"),
  Remarks 12–13, Lemma 14 (Riesz-product decomposition on T^N × T^N), Thm 15.
* Survey Remark 10.5 ("Here, the cases k = 2 and k = 3 remain open").
* BL, section "Tensor-Sidon implies Rademacher-Sidon" (Slepian argument).

Where the k ≥ 4 argument breaks for k = 2, 3 (my reading): Cor 1.12 needs two
factors, each carrying a dominated system; RS gives only a dominated system
with the correct *diagonal* pairing ∫v(z_n)ψ_n = 1, and Remark 2.5 upgrades
this to a dominated *biorthogonal* system only for ψ⊗ψ (the extra factor φ_n(s)
kills the off-diagonal terms). Pisier therefore uses ψ⊗ψ in both factors.

**03:35** Observation (k = 3): Remark 1.13 says the second factor needs only
the diagonal. So take factor 1 = ψ⊗ψ with the dominated biorthogonal system
(φ_n ⊗ v(z_n)) of Remark 2.5, and factor 2 = ψ with the dominated diagonal
system v(z_n). The tensor (ψ⊗ψ)⊗ψ = ψ⊗ψ⊗ψ is then Sidon ("2 + 1" instead of
"2 + 2"). Decided to write a self-contained proof (Z_4-valued multipliers,
finite-dimensional Hahn–Banach, Riesz product on Z_4^N × Z_4^N, explicit
pairing) so that no lifting or Gaussian domination theory is needed.
Checked each step by hand; the final constant is 8 C'³ α⁴ (α the RS constant,
C' = sup‖ψ_n‖_∞, ‖φ_n‖_∞ ≤ 1).

**03:35–03:50** Openness check.

* arXiv API (script in scratch dir) repeatedly rate-limited (HTTP 429);
  left running in background.
* OpenAlex: works citing Pisier MRL (13), Pisier JFAA (1: Popov,
  arXiv:2612.07735, unrelated statistics) and Bourgain–Lewko (14): none treats
  ⊗² or ⊗³ for RS systems.
* Web search: Pisier's talk slides (Euler Institute June 2016, IAS) list "Open
  question: What about k = 2 or k = 3?"; no later work found claiming either
  case. The survey (2016) and JFAA (2017/2019) both still say open.
* Conclusion: the k = 2 and k = 3 cases are open in the literature as far as I
  can find; no source contains the "2 + 1" combination.

**03:50** Wrote NOTE.md. Next: CONSTRUCTOR.md for k = 3, then a small
exact-arithmetic sanity check of the Riesz-product lemma, then k = 2.
