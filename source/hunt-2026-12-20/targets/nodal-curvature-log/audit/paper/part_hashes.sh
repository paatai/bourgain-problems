#!/bin/bash
# AI-generated.  Usage: part_hashes.sh FILE.tex
# sha256 of the two parts of the paper that the verdict of AUDIT.md covers:
#   STATEMENTS = from "\subsection{Results}" up to the line before "\subsection{What was known}"
#   PROOFS     = from "\section{Charts, scaling" up to the line before "\section*{Provenance}"
f="$1"
echo "STATEMENTS $(awk '/^\\subsection\{Results\}/{p=1} /^\\subsection\{What was known\}/{p=0} p' "$f" | sha256sum | cut -d' ' -f1)"
echo "PROOFS     $(awk '/^\\section\{Charts, scaling/{p=1} /^\\section\*\{Provenance\}/{p=0} p' "$f" | sha256sum | cut -d' ' -f1)"
awk '/^\\subsection\{Results\}/{p=1} /^\\subsection\{What was known\}/{p=0} p{n++} END{print "lines in STATEMENTS:", n}' "$f"
awk '/^\\section\{Charts, scaling/{p=1} /^\\section\*\{Provenance\}/{p=0} p{n++} END{print "lines in PROOFS:", n}' "$f"
