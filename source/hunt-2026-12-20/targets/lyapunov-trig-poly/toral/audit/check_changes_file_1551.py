"""Auditor: every tex block that CHANGES-AFTER-d47ed5e1.md quotes for F1, F2, F4 is looked up in the 15:51 version (new) and in the 14:40 version (old).
White space is normalised. Printed: block number, first words, found in new / found in old."""
import re
n = lambda s: re.sub(r"\s+", " ", s).strip()
new, old = (n(open("audit/refs/" + f, encoding="utf8").read()) for f in ("combined_1551.tex", "combined_1440.tex"))
ch = open("audit/refs/CHANGES-AFTER-d47ed5e1_1551.md", encoding="utf8").read()
sec = None; k = 0
for m in re.finditer(r"^(#+ .*)$|^((?:Old|New|Alt|Neu|old|new)[^\n]*)$|((?:^    .*\n?)+|^```[a-z]*\n(?:.*\n)*?```)", ch, re.M):
    if m.group(1): sec = m.group(1); print(sec[:110]); continue
    if m.group(2): print("   ", m.group(2)[:100]); continue
    b = m.group(3); b = re.sub(r"^```[a-z]*\n|```$", "", b); b = n(b)
    if len(b) < 15: continue
    k += 1; print("     %2d  in new: %-5s in old: %-5s  %s ..." % (k, b in new, b in old, b[:80]))
