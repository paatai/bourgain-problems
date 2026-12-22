#!/usr/bin/env python3
"""Test of the correction texts K1-K5 of AUDIT-PART2.md, Section 9.5: apply_corrections.py IN.tex OUT.tex [none|hint] [K4]
Works on a copy; every old text must occur exactly once. 'none': no reconstruction finished; 'hint': the one with the hint is finished.
With 'K4' the restricted sentence on the fourth agent is used."""
import re, sys
src, dst = sys.argv[1:3]
case = sys.argv[3] if len(sys.argv) > 3 else 'none'
t = open(src, encoding='utf-8').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:80])
    t = t.replace(old, new)
rep(r'\gate{Open: the second agent has not yet read Sections~\ref{sec:suff} and~\ref{sec:geom} and the new passages in their present wording.}',
    r'The second agent also read Sections~\ref{sec:suff} and~\ref{sec:geom}, the new parts of Section~\ref{sec:necessary}, the second half of Example~\ref{ex:neither} and the new passages on $S_3$ in the abstract and in the introduction in their present wording, line by line, and found no error.')
new = {'none': r'Theorem~\ref{thm:necessary}(a) was not reconstructed by another agent from its statement.',
       'hint': r'Another agent, which had not seen this proof, proved the sufficiency in Theorem~\ref{thm:necessary}(a) again. It saw the statement, the statements of Lemmas~\ref{lem:reform} and~\ref{lem:positive}, Proposition~\ref{prop:lower} and Corollary~\ref{cor:only}, and one sentence of hint, which names the duality argument, the randomly shifted dyadic arcs and the compactness argument for a single Whitney arc.'}[case]
olds = [r'\gate{Open: two reconstructions of Theorem~\ref{thm:necessary}(a) by other agents, which saw only the statement, are running.}',
        r'\gate{Open: another agent, which saw the statement and one sentence of hint, works on a reconstruction of Theorem~\ref{thm:necessary}(a).}']
found = [o for o in olds if o in t]
assert len(found) == 1
rep(found[0], new)
rep('the changes that it asked for concern only the presentation, and they are made here.',
    'the changes that it asked for concern the presentation and one remark, which is left out here, and they are made.')
if 'K4' in sys.argv:
    rep(r'The fourth agent checked the proof in Section~\ref{sec:suff}, Corollary~\ref{cor:geom} and the second proof line by line',
        r'The fourth agent checked Lemmas~\ref{lem:kW}--\ref{lem:cut}, Corollary~\ref{cor:geom} and the second proof line by line')
rep(r'$|P_n|\ge w/2A$', r'$|P_n|\ge w/(2A)$')
rep(r'the uniqueness statement at the end of Lemma~\ref{lem:compact}', r'the uniqueness statement in the proof of Lemma~\ref{lem:compact}')
rep(r'let $W\subset\T$ be an open arc with $|W|\le\pi/2$, let $\sigma$',
    r'let $W\subset\T$ be an open arc with $|W|\le\pi/2$ (we use the notation $d(Q,W)$ and $\mathcal Q_{\mathrm{near}}(W)$ for all such arcs), let $\sigma$')
left = t.count(r'\gate{')
if left == 0:                       # delete the macro, as build.py does for the final version
    t, n = re.subn(r'(?m)^.*\\newcommand\{\\gate\}.*\n', '', t); assert n == 1
open(dst, 'w', encoding='utf-8').write(t)
print(dst, case, 'gates left:', left)
