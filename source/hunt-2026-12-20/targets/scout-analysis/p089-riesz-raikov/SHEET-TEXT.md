# P089: texts for the sheet and the status files (22 December 2026)

Written by the constructor (AI) after the final audit (AUDIT.md: VALID WITH MINOR FIXES). Proposal only: no sheet and no status file was changed.
The wording follows AUDIT.md, Sections 6 to 9. The blind reconstruction (due 21:30 UTC) is not finished: every place that depends on it has two
versions, **[A]** if the result is RECONSTRUCTED, **[B]** if there is no positive result. If the blind covers only a part of the statements, use [B] and name the part.

The LaTeX blocks use only macros that the sheet already defines. They were compiled in a copy of the sheet. The lines for the YAML files are ASCII and were read back
with a YAML parser.

The proof with all fixes of the audit is in `CONSTRUCTOR-corrected.md` in this folder. `CONSTRUCTOR.md` is the audited version (frozen).

## (a) Section "Our progress" for `problems/p089-riesz-raikov-e-theorem-non-algebraic-theta/problem.tex`

It replaces the section "Our progress" (now: "No progress yet.").

Label line, version [A]:

```latex
\textbf{Label: partial progress, verified (passed hostile audit and blind reconstruction).}
```

Label line, version [B]:

```latex
\textbf{Label: partial progress, passed hostile audit; no independent reconstruction.}
```

The section, with label [A]:

```latex
\section{Our progress}
\textbf{Label: partial progress, verified (passed hostile audit and blind reconstruction).}

For every real \(\theta>1\), algebraic or not, the averages \(\frac1N\sum_{n\le N}f(\theta^nx)\) converge almost everywhere to \(\int_0^1f\) for every 1-periodic \(f\in L^2\) with \(\sum_k|\hat f(k)|^2(1+\log^+\log^+\log^+|k|)^2<\infty\), and for every \(f\in L^2\) they are \(o(\log\log N)\) almost everywhere. Bourgain's question, whether they converge for all \(f\in L^2\) when \(\theta\) is transcendental, remains open.

\emph{Notation.} Here \(f\) is 1-periodic, \(\|f\|_2^2=\int_0^1|f|^2\,dx<\infty\), \(\hat f(k)\) are the Fourier coefficients of \(f\), \(s_nf\) is the \(n\)-th partial sum of its Fourier series, \(A_Nf(x)=\frac1N\sum_{n=1}^Nf(\theta^nx)\), \(\log^+t=\max(\log t,0)\) and \(\log^+0=0\). By \(\|\cdot\|_w\) we denote the norm of \(L^2(\R,e^{-\pi x^2}dx)\).

\emph{Theorem 1.} Let \(\theta>1\) be any real number and let
\[
\|f\|_*^2:=\sum_{k\in\Z}|\hat f(k)|^2\bigl(1+\log^+\log^+\log^+|k|\bigr)^2<\infty .
\]
Then \(A_Nf(x)\to\int_0^1f\) for almost every \(x\in\R\), and \(\bigl\|\sup_{N\ge1}|A_Nf|\bigr\|_w\le C_\theta\|f\|_*\). In particular the averages converge almost everywhere if \(\|f-s_nf\|_2=O((\log\log\log n)^{-c})\) for some \(c>1\).

\emph{Theorem 2.} There is an absolute constant \(C\) such that \(\bigl\|\max_{1\le N\le M}|A_Nf|\bigr\|_w\le C\,\log\log M\,\|f\|_2\) for every real \(\theta>1\), every \(f\in L^2\) and every \(M\ge16\). Moreover, \(A_Nf(x)=o(\log\log N)\) as \(N\to\infty\) for almost every \(x\in\R\).

\emph{Idea of the proof.} Suppose first that \(\hat f(k)\ge0\) for all \(k\). In \(L^2(\R,e^{-\pi x^2}dx)\) the correlation of \(f(\theta^nx)\) and \(f(\theta^mx)\) is \(\sum_{k,l}\hat f(k)\hat f(l)\exp(-\pi(k\theta^n-l\theta^m)^2)\). It does not increase if \(n\) and \(m\) are replaced by \(n+t\) and \(m+t\). Only here the exact form of the sequence \(\theta^n\) is used. It follows that
\[
\|A_Nf-A_{RN}f\|_w^2\le20\bigl(\|A_Nf\|_w^2-\|A_{RN}f\|_w^2\bigr)\qquad\text{for all integers }N,R\ge1 .
\]
Together with the argument of Rademacher and Menshov this controls the maximum of \(|A_{2^j}f|\) over blocks of \(j\), and the condition on \(\hat f\) controls how fast \(\|A_Nf\|_w\) decreases. For general \(f\) one uses \(|A_Nf|\le A_N|f|\) and the fact that the condition on the Fourier coefficients passes from \(f\) to \(|f|\).

\emph{What was known, and what is new as far as we know.} Earlier conditions for real \(\theta\) had a power of \(\log n\) (Kac, Salem and Zygmund 1948) or of \(\log\log n\) (Erd\H{o}s 1949, Izumi 1951) in place of \(\log\log\log n\), see ``Evidence''. They hold for all lacunary sequences; our lemmas give for all of them the condition \(\sum_k|\hat f(k)|^2\log^+\log^+|k|<\infty\). So the gain of Theorem~1 is from \(\log\log|k|\) to \((\log\log\log|k|)^2\), and only for exact geometric sequences. For general lacunary sequences of integers no power of \(\log\log\log n\) is sufficient (B.~S.~Ho 2026, preprint, see ``Evidence''). For all \(f\in L^2\) the earlier bound was \(o((\log N)^{1/2+\varepsilon})\) (stated by Erd\H{o}s 1949). For weakly stationary sequences theorems of the type of Theorems~1 and~2 are classical and best possible (V.~F.~Gaposhkin, Theory Probab. Appl. 22 (1978), 286--310, Theorem~4A and Corollaries~4 and~5), but the sequence \(f(\theta^nx)\) is not stationary. New, as far as we know, are the inequality above for this sequence, the passage of the condition from \(f\) to \(|f|\), and so Theorems~1 and~2 for transcendental \(\theta\). We searched the literature for an earlier version and found none, but the search cannot be complete.

\emph{What this does not give.} The question is not decided for any transcendental \(\theta\). For algebraic \(\theta\) Bourgain's theorem gives more. For transcendental \(\theta\) we do not know whether any condition on \(f\in L^2\) is necessary. For bounded functions, for example indicator functions of measurable sets, we have nothing better than Theorem~1. The proof does not work for the integer parts \([\theta^n]\).

{\sloppy The proof is in the file \texttt{CONSTRUCTOR-corrected.md} in the folder \texttt{source/hunt-2026-12-20/}\allowbreak\texttt{targets/scout-analysis/}\allowbreak\texttt{p089-riesz-raikov} of the repository \url{https://github.com/paatai/bourgain-problems}. It was generated by an AI system (Grok Bot using Grok Build). Another AI agent checked it in a hostile audit and found no gap; the audit corrected the comparison with the literature. A third AI agent, which saw only the statements, found a complete proof of its own. The text is not refereed, and no human has checked it.\par}
```

For version [B] replace the label line, and replace the sentence "A third AI agent, which saw only the statements, found a complete proof of its own." by:

```latex
There is no independent reconstruction.
```

## (b) Additions to "Evidence"

**1.** New paragraph directly after the first paragraph of "Evidence" (the one on Kac, Salem and Zygmund). These sources are missing on the sheet, and this addition does not depend
on our own result. I read every statement in it at the place cited. I did not check the proofs of these papers.

```latex
\emph{Added on 22~December 2026: weaker conditions, with \(\log\log n\) in place of \(\log n\).}
\begin{itemize}
\item\sloppy P.~Erd\H{o}s, "On the strong law of large numbers", Trans. Amer. Math. Soc. 67 (1949) 51--56, Theorem~2: if \(\int_0^1f=0\), \(n_{k+1}/n_k>c>1\) and \(\int_0^1|f-s_n|^2\,dx=O((\log\log n)^{-2-\varepsilon})\) for some \(\varepsilon>0\), then \(\frac1N\sum_{k\le N}f(n_kx)\to0\) almost everywhere. The proof is a sketch for integers \(n_k\). K.~Fukuyama, Colloq. Math. 90 (2001), p.~295, quotes the theorem for real numbers. Erd\H{o}s also states, without proof (p.~52), that for every \(f\in L^2\) with \(\int_0^1f=0\) the averages are \(o((\log N)^{1/2+\varepsilon})\) almost everywhere.
\item\sloppy S.~Izumi, "Notes on Fourier analysis (XVI): On the strong law of large numbers and gap series", T\^ohoku Math. J. 3 (1951) 89--103, Theorem~1 (p.~90): if \(\int_0^1f=0\) and \(\bigl(\int_0^1|f(x+t)-f(x)|^2\,dx\bigr)^{1/2}=O\bigl((\log\log\frac1t)^{-2-\varepsilon}\bigr)\) as \(t\to0\), then even the series \(\sum_k\frac1kf(n_kx)\) converges almost everywhere for every sequence of integers with \(n_{k+1}/n_k\ge q>1\). By footnote~1 the theorems of the paper hold for real \(n_k\) "with trivial modification of proof".
\item\sloppy For lacunary sequences of integers \(\|f-s_nf\|_2=O((\log\log n)^{-\alpha})\) with \(\alpha>\frac12\) is sufficient: N.~Matsuyama, "On the strong law of large numbers", T\^ohoku Math. J. 18 (1966) 259--269, Corollary on p.~260. For \(\alpha=\frac12\) it is not sufficient according to B.~S.~Ho, "Counterexamples for lacunary dilates via dyadic spike blocks", arXiv:2604.18535v3 (23~October 2026; preprint, revised after a referee report; the author states that he used AI tools), Theorem~1.1. The proof was not checked here. Ho's sequences are \(n_j=2^{m_j}\) with long gaps, so his theorem says nothing about \(f(\theta^nx)\).
\item\sloppy A related question: P.~Erd\H{o}s, "Problems and results on diophantine approximations", Compositio Math. 16 (1964) 52--65, p.~58, asks whether the averages of \(f([a^k]x)\), with the integer parts \([a^k]\) of the powers of a real number \(a>1\), converge almost everywhere for all \(f\in L^2\).
\end{itemize}
```

**2.** "Pointer in the status table". Old: `Kac--Salem--Zygmund, TAMS 63 (1948); Lootgieter, Ann. Inst. Fourier 57 (2007); Bergelson--Son arXiv:2612.21300 (2026).` New:

```latex
Pointer in the status table: Kac--Salem--Zygmund, TAMS 63 (1948); Erd\H{o}s, TAMS 67 (1949); Izumi, T\^ohoku Math. J. 3 (1951); Lootgieter, Ann. Inst. Fourier 57 (2007); Bergelson--Son arXiv:2612.21300 (2026).
```

**3.** Optional, "Restatement". The present line under "Question" is only the title of the entry. Proposal:

```latex
\begin{question}
Let \(\theta>1\) be a transcendental number. Is it true that \(\frac1N\sum_{n=1}^Nf(\theta^nx)\to\int_0^1f\) for almost every \(x\in\R\) and every 1-periodic \(f\) with \(\int_0^1|f|^2\,dx<\infty\)?
\end{question}
```

The literature verdict PARTIALLY SOLVED stays.

## (c) New "What remains"

```latex
\paragraph{What remains}
Bourgain's actual question: is algebraicity needed, i.e. does a.e. convergence hold for all \(f\in L^2\) for every (or some explicit) transcendental \(\theta\), or is there a transcendental \(\theta\) and an \(f\in L^2\) with divergence? Undecided. As far as we know there is no transcendental \(\theta\) for which convergence for all \(f\in L^2\) is known, and none for which it is known to fail. The convergence holds for every \(\theta>1\) if \(f\) satisfies one of the weak conditions of Kac, Salem and Zygmund, of Erd\H{o}s, or of Izumi, or the still weaker condition of Theorem~1 in ``Our progress''. So in a counterexample \(f\) must violate all of them. Bourgain's companion theorem (a.e. convergence of \(f*\mu_j\) for all \(f\in L^\infty\) iff \(\theta\) is algebraic, same paper) suggests that algebraicity may matter.
```

If our result is not recorded, use the same text without "or the still weaker condition of Theorem 1 in ``Our progress''".

## (d) Status files

**`project_status.yaml`**, one line in the list `partial:`.

Version [A]:

```yaml
  P089: 'for every real theta > 1, algebraic or not, the averages (1/N) sum_(n<=N) f(theta^n x) converge almost everywhere to the integral of f for all 1-periodic f in L^2 with sum_k abs(hat f(k))^2 (1 + log+ log+ log+ abs(k))^2 < infinity, and for every f in L^2 they are o(log log N) almost everywhere; earlier conditions for real theta had a power of log n (Kac, Salem and Zygmund 1948) or of log log n (Erdos 1949, Izumi 1951) in place of log log log n; the question of Bourgain, all f in L^2 for transcendental theta, remains open; 22 December 2026, passed hostile audit and blind reconstruction'
```

Version [B]: the same line with the end `passed hostile audit, no independent reconstruction`.

**`problems.yaml`**, field `our_progress` of P089, in single quotes (the text contains a colon). The same text is for the dictionary `OUR` in `scripts/target_pages.py`, if P089 gets an entry there.

Version [A]:

```text
partial progress, verified (passed hostile audit and blind reconstruction): for every real theta > 1, algebraic or not, the averages converge almost everywhere for all f in L^2 with a very weak condition on the Fourier coefficients (a triple logarithm), and for every f in L^2 they are o(log log N) almost everywhere; earlier conditions for real theta had a power of log n (1948) or of log log n (1949, 1951); the question for all f in L^2 and transcendental theta stays open
```

Version [B]: `partial progress, passed hostile audit (no independent reconstruction): ...` with the same continuation.

**`recorded_results.yaml`**. The date is the time of the last gate in Pacific time; please fill it in.

```yaml
P089:
  date: '2026-12-22 13:30'
  title: 'Riesz-Raikov averages for every real theta > 1: almost everywhere convergence under a triple-logarithmic condition on the Fourier coefficients, and the bound o(log log N) for all f in L^2'
  keywords: [Riesz-Raikov averages, almost everywhere convergence, lacunary dilates, strong law of large numbers, maximal inequalities, monotone correlations]
```

## (e) Sentences that should not be used (AUDIT.md, Section 9)

- "The question is solved" or "nearly solved"; "Bourgain's restriction to algebraic theta is not needed"; "evidence for a positive answer".
- "The Riesz-Raikov theorem holds for every real theta > 1" without the condition on f.
- "The first convergence result for transcendental theta" or "for all real theta". Earlier: Kac-Salem-Zygmund, Erdos, Izumi; for almost every theta Rio and Fukuyama.
- "The condition is improved from log n to log log log n." The step is from log log n to log log log n.
- "A conjecture of Erdos is proved", "Erdos problem 996 is solved", or anything about the sequence [a^k].
- "The condition is optimal" or "sharp"; "the maximal function is bounded on L^2".
- "Convergence holds for all bounded f" or "for all measurable sets".
- "A new criterion for the strong law of large numbers." The criterion is Gaposhkin's; new is the class of sequences.
- About Ho's paper: "unrefereed" is not exact. Version 3 thanks an anonymous referee and says "revised following referee comments"; no journal is named.
