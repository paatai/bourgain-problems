# Mechanical check of the quotations in CONSTRUCTOR.md against the texts in refs/ (pdftotext / OCR output, not committed).
# Every passage between straight double quotes with at least MINW words is split at "..." and at "[...]"; each piece is reduced to
# lower-case ASCII letters and digits and searched in every text reduced in the same way. Formulas are not checked: pieces are cut at
# non-ASCII symbols and at the characters ^ _ { } | < > = / *, and only runs of at least MINRUN words are searched.
# Result: OK (all runs found in one text), PART (some runs), MISS (none). PART and MISS have to be checked by eye.
# Known: Theorem C of Nori is PART because the OCR of the 1987 scan garbles symbols (compared with the page images by eye, 22 Dec 2026);
# "except for some zero-density set ..." is MISS because a page header of arXiv:2608.00755 falls into the sentence; Theorem 8.1 of
# arXiv:1309.1975 (Section 13) is PART because of the inserted word [is]. Two passages in Section 13 are MISS because they are not
# quotations from a source: a sentence of our own paper (13.1, item 4) and the replacement text for a paragraph (end of 13.6).
# usage: python3 quotecheck.py > quotecheck.out     (run inside scripts/)
import glob, os, re, unicodedata

MINW, MINRUN = 7, 4
here = os.path.dirname(os.path.abspath(__file__))


def squash(t):
    t = unicodedata.normalize("NFKD", t)
    t = re.sub(r"-\s*\n\s*", "", t)
    return re.sub(r"[^a-z0-9]", "", t.lower())


texts = {}
for f in sorted(glob.glob(os.path.join(here, "..", "refs", "*.txt")) + glob.glob(os.path.join(here, "..", "refs", "src_cm", "*.tex"))):
    t = open(f, encoding="utf8", errors="replace").read()
    if f.endswith(".tex"):
        t = t.replace("\\fq", "F_q").replace("\\A", "A")
    texts[os.path.splitext(os.path.basename(f))[0]] = squash(t)

texts["Nori_OCR"] = squash("\n".join(open(f, encoding="utf8", errors="replace").read()
                                       for f in sorted(glob.glob(os.path.join(here, "..", "refs", "nori_pages", "*.txt")))))

src = open(os.path.join(here, "..", "CONSTRUCTOR.md"), encoding="utf8").read()
src = re.sub(r"(?m)^\s*> ?", "", src)
marks = [m.start() for m in re.finditer('"', src)]
assert len(marks) % 2 == 0, "odd number of quotation marks"
quotes = [(src[:a].count("\n") + 1, src[a + 1 : b]) for a, b in zip(marks[::2], marks[1::2])]
tot = {"OK": 0, "PART": 0, "MISS": 0}
for line, q in quotes:
    if len(q.split()) < MINW:
        continue
    runs = []
    for piece in re.split(r"\.\.\.|\[\.\.\.\]", q):
        for run in re.split(r"[^\x00-\x7f]|[\^_{}|<>=/*]", unicodedata.normalize("NFKC", piece).replace("ł", "l")):
            words = run.split()
            if len(words) > 2:
                words = words[1:-1] if len(words) > MINRUN + 2 else words
            if len(words) >= MINRUN:
                runs.append(squash(" ".join(words)))
    if not runs:
        continue
    best, name = max((sum(r in t for r in runs), n) for n, t in texts.items())
    st = "OK" if best == len(runs) else ("PART" if best else "MISS")
    tot[st] += 1
    print("%-4s %2d/%-2d %-18s line~%-4d %s" % (st, best, len(runs), name, line, " ".join(q.split())[:90]))
    if st != "OK":
        for r in runs:
            if r not in texts[name]:
                print("        not found:", r[:110])
print(tot)
