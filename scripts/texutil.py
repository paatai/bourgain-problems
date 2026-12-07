"""Turn catalog prose (Markdown mixed with LaTeX and Unicode) into pdflatex."""

from __future__ import annotations

import re
import unicodedata

# Explicit symbols. Value is the math-mode command (no dollars).
MATH_CHARS = {
    "±": r"\pm",
    "×": r"\times",
    "·": r"\cdot",
    "°": r"^{\circ}",
    "¹": r"^{1}",
    "²": r"^{2}",
    "³": r"^{3}",
    "⁴": r"^{4}",
    "⁺": r"^{+}",
    "⁻": r"^{-}",
    "ⁿ": r"^{n}",
    "₀": r"_{0}",
    "₁": r"_{1}",
    "₂": r"_{2}",
    "₊": r"_{+}",
    "½": r"\tfrac{1}{2}",
    "Γ": r"\Gamma",
    "Δ": r"\Delta",
    "Θ": r"\Theta",
    "Λ": r"\Lambda",
    "Π": r"\Pi",
    "Σ": r"\Sigma",
    "Φ": r"\Phi",
    "Ψ": r"\Psi",
    "Ω": r"\Omega",
    "α": r"\alpha",
    "β": r"\beta",
    "γ": r"\gamma",
    "δ": r"\delta",
    "ε": r"\varepsilon",
    "ζ": r"\zeta",
    "η": r"\eta",
    "θ": r"\theta",
    "κ": r"\kappa",
    "λ": r"\lambda",
    "μ": r"\mu",
    "ν": r"\nu",
    "ξ": r"\xi",
    "π": r"\pi",
    "ρ": r"\rho",
    "σ": r"\sigma",
    "τ": r"\tau",
    "υ": r"\upsilon",
    "φ": r"\varphi",
    "χ": r"\chi",
    "ψ": r"\psi",
    "ω": r"\omega",
    "ϕ": r"\phi",
    "ϵ": r"\epsilon",
    "ɛ": r"\varepsilon",
    "ℂ": r"\mathbb{C}",
    "ℓ": r"\ell",
    "ℕ": r"\mathbb{N}",
    "ℚ": r"\mathbb{Q}",
    "ℜ": r"\Re",
    "ℝ": r"\mathbb{R}",
    "ℤ": r"\mathbb{Z}",
    "ℱ": r"\mathcal{F}",
    "ℙ": r"\mathbb{P}",
    "𝔼": r"\mathbb{E}",
    "ℍ": r"\mathbb{H}",
    "↑": r"\uparrow",
    "→": r"\to",
    "↛": r"\nrightarrow",
    "↓": r"\downarrow",
    "↘": r"\searrow",
    "↦": r"\mapsto",
    "↪": r"\hookrightarrow",
    "⇒": r"\Rightarrow",
    "⇔": r"\Leftrightarrow",
    "↔": r"\leftrightarrow",
    "←": r"\leftarrow",
    "∀": r"\forall",
    "∂": r"\partial",
    "∆": r"\Delta",
    "∇": r"\nabla",
    "∈": r"\in",
    "∉": r"\notin",
    "∏": r"\prod",
    "∑": r"\sum",
    "−": r"-",
    "∖": r"\setminus",
    "∗": r"\ast",
    "∘": r"\circ",
    "√": r"\sqrt{}",
    "∞": r"\infty",
    "∥": r"\parallel",
    "‖": r"\Vert",
    "∧": r"\wedge",
    "∨": r"\vee",
    "∩": r"\cap",
    "∪": r"\cup",
    "∫": r"\int",
    "∼": r"\sim",
    "≅": r"\cong",
    "≇": r"\ncong",
    "∤": r"\nmid",
    "⨍": r"\int",
    "ˆ": r"\hat{}",
    "≈": r"\approx",
    "≍": r"\asymp",
    "≠": r"\neq",
    "≡": r"\equiv",
    "≤": r"\le",
    "≥": r"\ge",
    "≦": r"\leqq",
    "≧": r"\geqq",
    "≪": r"\ll",
    "≫": r"\gg",
    "≲": r"\lesssim",
    "≳": r"\gtrsim",
    "⩽": r"\leqslant",
    "⩾": r"\geqslant",
    "⊂": r"\subset",
    "⊆": r"\subseteq",
    "⊃": r"\supset",
    "⊇": r"\supseteq",
    "⊕": r"\oplus",
    "⊗": r"\otimes",
    "⋯": r"\cdots",
    "…": r"\ldots",
    "⌈": r"\lceil",
    "⌉": r"\rceil",
    "⌊": r"\lfloor",
    "⌋": r"\rfloor",
    "⟨": r"\langle",
    "⟩": r"\rangle",
    "∣": r"\mid",
    "⊥": r"\perp",
    "∅": r"\emptyset",
    "′": r"'",
    "″": r"''",
    "¬": r"\neg",
    "∃": r"\exists",
    "⊤": r"\top",
    "⊥": r"\perp",
}

TEXT_CHARS = {
    "§": r"\S{}",
    "©": r"\textcopyright{}",
    "«": "``",
    "»": "''",
    "–": "--",
    "—": "---",
    "‘": "`",
    "’": "'",
    "“": "``",
    "”": "''",
    "„": "``",
    "‖": r"$\Vert$",
    "∥": r"$\parallel$",
    "†": r"\dag{}",
    "‡": r"\ddag{}",
    "•": r"\textbullet{}",
    "ﬁ": "fi",
    "ﬂ": "fl",
    "ﬀ": "ff",
    "ﬃ": "ffi",
    "ﬄ": "ffl",
    "ø": r"{\o}",
    "Ø": r"{\O}",
    "ł": r"{\l}",
    "Ł": r"{\L}",
    "ħ": r"$\hbar{}$",
    "ı": r"{\i}",
    "ȷ": r"{\j}",
    "æ": r"\ae{}",
    "Æ": r"\AE{}",
    "œ": r"\oe{}",
    "Œ": r"\OE{}",
    "ß": r"\ss{}",
    "ð": r"{\dh}",
    "Ð": r"{\DH}",
    "þ": r"{\th}",
    "Þ": r"{\TH}",
    "ŋ": r"{\ng}",
    "\u00a0": "~",
    "\u2009": " ",
    "\u200a": " ",
    "\u200b": "",
    "\u2060": "",
    "\ufeff": "",
}

ACCENT = {
    "0301": "'",
    "0300": "`",
    "0302": "^",
    "0303": "~",
    "0308": '"',
    "0327": "c",
    "0304": "=",
    "0306": "u",
    "0307": ".",
    "030A": "r",
    "030B": "H",
    "0328": "k",
    "030C": "v",
    "0326": "textcomma",
}

GREEK_WORD = {
    "ALPHA": (r"\alpha", r"\Alpha"),
    "BETA": (r"\beta", r"\Beta"),
    "GAMMA": (r"\gamma", r"\Gamma"),
    "DELTA": (r"\delta", r"\Delta"),
    "EPSILON": (r"\varepsilon", r"\Epsilon"),
    "ZETA": (r"\zeta", r"\Zeta"),
    "ETA": (r"\eta", r"\Eta"),
    "THETA": (r"\theta", r"\Theta"),
    "IOTA": (r"\iota", r"\Iota"),
    "KAPPA": (r"\kappa", r"\Kappa"),
    "LAMDA": (r"\lambda", r"\Lambda"),
    "LAMBDA": (r"\lambda", r"\Lambda"),
    "MU": (r"\mu", r"\Mu"),
    "NU": (r"\nu", r"\Nu"),
    "XI": (r"\xi", r"\Xi"),
    "OMICRON": ("o", "O"),
    "PI": (r"\pi", r"\Pi"),
    "RHO": (r"\rho", r"\Rho"),
    "SIGMA": (r"\sigma", r"\Sigma"),
    "TAU": (r"\tau", r"\Tau"),
    "UPSILON": (r"\upsilon", r"\Upsilon"),
    "PHI": (r"\varphi", r"\Phi"),
    "CHI": (r"\chi", r"\Chi"),
    "PSI": (r"\psi", r"\Psi"),
    "OMEGA": (r"\omega", r"\Omega"),
}


def _accent_letter(ch: str) -> str | None:
    decomp = unicodedata.decomposition(ch)
    if not decomp or decomp.startswith("<"):
        return None
    parts = decomp.split()
    if len(parts) != 2:
        return None
    base = chr(int(parts[0], 16))
    acc = ACCENT.get(parts[1])
    if acc is None or not base.isalpha():
        return None
    if acc == "textcomma":
        return r"\textcommabelow{" + base + "}"
    if acc in {"c", "u", "v", "H", "k", "r"}:
        return "{\\" + acc + "{" + base + "}}"
    return "{\\" + acc + "{" + base + "}}"


def _math_from_name(ch: str) -> str | None:
    name = unicodedata.name(ch, "")
    if not name:
        return None
    if name.startswith("MATHEMATICAL") or name.startswith("LATIN SMALL LIGATURE"):
        folded = unicodedata.normalize("NFKD", ch)
        if folded != ch and len(folded) == 1:
            return _char_math(folded)
        if folded != ch and folded.isascii():
            # italic latin letters: just the letter, already destined for math mode
            return folded
    m = re.search(r"(SMALL|CAPITAL) LETTER ([A-Z]+)$", name)
    if m and "GREEK" in name:
        small, word = m.group(1), m.group(2)
        pair = GREEK_WORD.get(word)
        if pair:
            return pair[0] if small == "SMALL" else pair[1]
    if "DOUBLE-STRUCK CAPITAL" in name:
        letter = name.split()[-1]
        if len(letter) == 1:
            return r"\mathbb{" + letter + "}"
    if "FRAKTUR CAPITAL" in name or "BLACK-LETTER CAPITAL" in name:
        letter = name.split()[-1]
        if len(letter) == 1:
            return r"\mathfrak{" + letter + "}"
    if "SCRIPT CAPITAL" in name:
        letter = name.split()[-1]
        if len(letter) == 1:
            return r"\mathcal{" + letter + "}"
    return None


def _char_math(ch: str) -> str | None:
    if ch in MATH_CHARS:
        return MATH_CHARS[ch]
    named = _math_from_name(ch)
    if named:
        return named
    acc = _accent_letter(ch)
    if acc:
        return r"\text{" + acc + "}"
    return None


def _char_text(ch: str) -> str | None:
    if ch in TEXT_CHARS:
        return TEXT_CHARS[ch]
    if ch in MATH_CHARS or _math_from_name(ch):
        cmd = _char_math(ch)
        if cmd is None:
            return None
        return "$" + cmd + "$"
    acc = _accent_letter(ch)
    if acc:
        return acc
    name = unicodedata.name(ch, "")
    if name.startswith("COMBINING "):
        return ""
    if name.startswith("LATIN SMALL LIGATURE"):
        return unicodedata.normalize("NFKD", ch)
    return None


def _finish(cmd: str) -> str:
    """Keep a control word from swallowing the next letter."""
    if re.fullmatch(r"\\[A-Za-z]+", cmd):
        return cmd + "{}"
    return cmd


def _clean_markup(s: str) -> str:
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = s.replace("**", "")
    s = s.replace("\t", "    ")
    # markdown links
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", s)
    # backticks: keep the inside
    s = s.replace("`", "")
    return s


def _emit_symbol(ch: str, math: bool) -> str | None:
    if not math:
        if ch in TEXT_CHARS:
            return TEXT_CHARS[ch]
        acc = _accent_letter(ch)
        if acc:
            return acc
        cmd = _char_math(ch)
        if cmd:
            return "$" + _finish(cmd) + "$"
        return None
    cmd = _char_math(ch)
    if cmd:
        return _finish(cmd)
    return None


def _append_piece(out: list[str], piece: str) -> None:
    """Join adjacent inline-math atoms so '$\\Vert$$_{1}$' does not become display math.

    A second superscript or subscript is kept in its own math list, separated by
    an empty group, so '$^{-}${}^{1}$' is legal.
    """
    script = piece.startswith("$^") or piece.startswith("$_")
    if (
        out
        and piece.startswith("$")
        and not piece.startswith("$$")
        and not script
        and out[-1].endswith("$")
        and not out[-1].endswith("\\$")
        and out[-1].count("$") % 2 == 0
    ):
        out[-1] = out[-1][:-1] + piece[1:]
        return
    if script and out and out[-1].endswith("$") and not out[-1].endswith("\\$"):
        out[-1] = out[-1] + "{}"
    out.append(piece)


def _sweep_unicode(text: str) -> str:
    """Replace any Unicode the first pass left inside the finished TeX."""
    out: list[str] = []
    i = 0
    n = len(text)
    math = False
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            out.append(ch)
            i += 1
            out.append(text[i])
            i += 1
            if text[i - 1].isalpha():
                while i < n and text[i].isalpha():
                    out.append(text[i])
                    i += 1
            continue
        if ch == "$":
            math = not math
            out.append(ch)
            i += 1
            continue
        if ord(ch) < 128:
            out.append(ch)
            i += 1
            continue
        repl = _emit_symbol(ch, math)
        if not repl:
            folded = unicodedata.normalize("NFKD", ch)
            folded = "".join(c for c in folded if not unicodedata.combining(c) and ord(c) < 128)
            repl = folded or "?"
        _append_piece(out, repl)
        i += 1
    return "".join(out)


def _matching_brace(s: str, i: int) -> int | None:
    """s[i] is '{'. Return the index after the matching '}'."""
    depth = 0
    j = i
    while j < len(s):
        if s[j] == "\\" and j + 1 < len(s):
            j += 2
            continue
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return None


def to_latex(s: str) -> str:
    """Convert a prose fragment to LaTeX. Math already in $...$ is preserved."""
    s = _clean_markup(s)
    s, urls = _shield_urls(s)
    s = unicodedata.normalize("NFC", s)
    out: list[str] = []
    i = 0
    n = len(s)
    math = False
    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n:
            nxt = s[i + 1]
            if nxt.isalpha():
                j = i + 2
                while j < n and s[j].isalpha():
                    j += 1
                name = s[i + 1 : j]
                if name in KEEP_CMDS and (math or name in TEXT_SAFE):
                    out.append(s[i:j])
                else:
                    _append_piece(out, r"\textbackslash " + name + " ")
                i = j
                continue
            out.append(ch)
            out.append(nxt)
            i += 2
            continue
        if s.startswith("$$", i):
            math = not math
            out.append("$$")
            i += 2
            continue
        if ch == "$":
            math = not math
            out.append("$")
            i += 1
            continue
        if ch == "~":
            _append_piece(out, r"\sim{}" if math else r"$\sim$")
            i += 1
            continue
        if not math and ch in "_^" and i + 1 < n:
            op = ch
            nxt = s[i + 1]
            if nxt == "{":
                end = _matching_brace(s, i + 1)
                if end is not None:
                    inner = to_latex_math(s[i + 2 : end - 1])
                    _append_piece(out, "$" + op + "{" + inner + "}$")
                    i = end
                    continue
            elif nxt.isalnum():
                _append_piece(out, "$" + op + "{" + nxt + "}$")
                i += 2
                continue
        if not math and ch in "%&#_":
            out.append("\\" + ch)
            i += 1
            continue
        if math and ch in "%#&":
            out.append("\\" + ch)
            i += 1
            continue
        if not math and ch == "^":
            out.append(r"\^{}")
            i += 1
            continue
        if ord(ch) < 128:
            out.append(ch)
            i += 1
            continue
        repl = _emit_symbol(ch, math)
        if repl is None:
            if unicodedata.category(ch).startswith("M"):
                i += 1
                continue
            folded = unicodedata.normalize("NFKD", ch)
            folded = "".join(c for c in folded if not unicodedata.combining(c))
            if folded and all(ord(c) < 128 for c in folded):
                out.append(folded)
            else:
                out.append("?")
            i += 1
            continue
        _append_piece(out, repl)
        i += 1
    text = _sweep_unicode("".join(out))
    for n, url in enumerate(urls):
        text = text.replace(f"URLTOKEN{n}URL", r"\url{" + url + "}")
    if text.count("$") % 2 == 1:
        text = text.replace("$", r"\$")
    diff = text.count("{") - text.count("}")
    if 0 < diff <= 4:
        text += "}" * diff
    elif -4 <= diff < 0:
        text = "{" * (-diff) + text
    return text


def to_latex_math(s: str) -> str:
    """Convert a fragment that will sit inside math mode. Dollars in it are escaped."""
    saved = to_latex("$" + s + "$")
    if saved.startswith("$") and saved.endswith("$") and saved.count("$") == 2:
        return saved[1:-1]
    return saved.replace("$", "")


def prose_to_latex(s: str) -> str:
    return to_latex(s)


PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{mathrsfs}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\hypersetup{pdfauthor={Curated by Paata Ivanisvili}}
\setlist[itemize]{topsep=3pt,itemsep=2pt,leftmargin=1.4em}
\setlist[enumerate]{topsep=3pt,itemsep=2pt,leftmargin=1.4em}
\newtheorem{theorem}{Theorem}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{question}[theorem]{Question}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\newcommand{\R}{\mathbb{R}}
\newcommand{\C}{\mathbb{C}}
\newcommand{\Z}{\mathbb{Z}}
\newcommand{\N}{\mathbb{N}}
\newcommand{\Q}{\mathbb{Q}}
\newcommand{\F}{\mathbb{F}}
\newcommand{\T}{\mathbb{T}}
\providecommand{\E}{\mathbb{E}}
\setlength{\parskip}{0.35em}
\setlength{\parindent}{0pt}
"""

# Control words copied through from the catalog. Anything else is printed as text.
KEEP_CMDS = {
    "alpha", "beta", "gamma", "delta", "epsilon", "varepsilon", "zeta", "eta", "theta",
    "vartheta", "iota", "kappa", "lambda", "mu", "nu", "xi", "pi", "varpi", "rho",
    "varrho", "sigma", "varsigma", "tau", "upsilon", "phi", "varphi", "chi", "psi",
    "omega", "Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi", "Sigma", "Upsilon",
    "Phi", "Psi", "Omega", "ell", "infty", "partial", "nabla", "pm", "mp", "times",
    "cdot", "circ", "oplus", "otimes", "odot", "ominus", "le", "ge", "leq", "geq",
    "leqslant", "geqslant", "leqq", "geqq", "neq", "ne", "equiv", "sim", "simeq",
    "approx", "cong", "ll", "gg", "in", "notin", "ni", "subset", "supset", "subseteq",
    "supseteq", "subsetneq", "supsetneq", "cap", "cup", "wedge", "vee", "neg",
    "forall", "exists", "emptyset", "varnothing", "to", "mapsto", "rightarrow",
    "leftarrow", "leftrightarrow", "Rightarrow", "Leftarrow", "Leftrightarrow",
    "longrightarrow", "longleftarrow", "Longrightarrow", "Longleftarrow",
    "hookrightarrow", "hookleftarrow", "uparrow", "downarrow", "nearrow", "searrow",
    "swarrow", "nwarrow", "iff", "implies", "langle", "rangle", "lvert", "rvert",
    "vert", "Vert", "lVert", "rVert", "lfloor", "rfloor", "lceil", "rceil", "ldots",
    "cdots", "vdots", "ddots", "dots", "quad", "qquad", "hat", "tilde", "bar", "vec",
    "dot", "ddot", "widehat", "widetilde", "overline", "underline", "overbrace",
    "underbrace", "left", "right", "big", "Big", "bigg", "Bigg", "bigl", "bigr",
    "Bigl", "Bigr", "biggl", "biggr", "Biggl", "Biggr", "text", "textbf", "textit",
    "textrm", "texttt", "textsc", "textsf", "textup", "textnormal", "textmd", "emph",
    "mathrm", "mathbf", "mathit", "mathsf", "mathtt", "mathcal", "mathscr", "mathfrak",
    "mathbb", "boldsymbol", "operatorname", "label", "ref", "eqref", "pageref", "cite",
    "url", "href", "noindent", "par", "item", "begin", "end", "displaystyle",
    "textstyle", "scriptstyle", "scriptscriptstyle", "limits", "nolimits", "bmod",
    "pmod", "mod", "binom", "dbinom", "tbinom", "frac", "dfrac", "tfrac", "sqrt",
    "sum", "prod", "coprod", "int", "iint", "iiint", "oint", "bigcap", "bigcup",
    "bigvee", "bigwedge", "bigoplus", "bigotimes", "log", "ln", "exp", "sin", "cos",
    "tan", "cot", "min", "max", "sup", "inf", "lim", "limsup", "liminf", "det", "dim",
    "ker", "deg", "gcd", "hom", "arg", "Pr", "mid", "nmid", "parallel", "nparallel",
    "setminus", "backslash", "colon", "prime", "star", "ast", "bullet", "propto",
    "asymp", "models", "prec", "succ", "preceq", "succeq", "not", "nleq", "ngeq",
    "nless", "ngtr", "nsim", "ncong", "nsubseteq", "nsupseteq", "Re", "Im", "hbar",
    "wp", "aleph", "imath", "jmath", "surd", "angle", "perp", "top", "bot", "vdash",
    "dashv", "lesssim", "gtrsim", "lessapprox", "gtrapprox", "eqslantless",
    "eqslantgtr", "approxeq", "triangle", "square", "blacksquare", "complement",
    "smallsetminus", "mathop", "mathrel", "mathbin", "mathord", "smash", "phantom",
    "hphantom", "vphantom", "stackrel", "overset", "underset", "hbox", "mbox",
    "ensuremath", "section", "subsection", "paragraph", "item", "itemize",
    "enumerate", "maketitle", "title", "author", "date", "newcommand", "providecommand",
    "newtheorem", "theoremstyle", "setlength", "parskip", "parindent", "bigskip",
    "medskip", "smallskip", "hfill", "vfill", "hspace", "vspace", "newline",
    "linebreak", "footnote", "caption", "centering", "rule", "S", "dag", "ddag", "P",
    "textcopyright", "textbullet", "textbackslash", "textasciitilde",
    "textcommabelow", "sim", "o", "O", "l", "L", "ae", "AE", "oe", "OE", "ss", "i",
    "j", "H", "c", "u", "v", "r", "k", "d", "b", "t", "aa", "AA", "R", "C", "Z", "N",
    "Q", "F", "T", "E", "phi", "varepsilon", "varphi", "infty", "cdot", "le", "ge",
    "neq", "ell", "Vert", "times", "in", "subset", "to", "partial", "nabla", "pm",
    "oplus", "otimes", "cap", "cup", "forall", "exists", "emptyset", "langle",
    "rangle", "lfloor", "rfloor", "lceil", "rceil", "hat", "sqrt", "frac", "sum",
    "prod", "int", "left", "right", "mathrm", "mathbf", "mathcal", "mathscr",
    "mathfrak", "mathbb", "operatorname", "text", "emph", "textbf", "textit",
    "label", "ref", "eqref", "url", "begin", "end", "item", "noindent", "quad",
    "qquad", "ldots", "cdots", "dots", "bmod", "pmod", "log", "min", "max", "sup",
    "inf", "lim", "det", "dim", "ker", "gcd", "Pr", "mid", "parallel", "setminus",
    "colon", "not", "Re", "Im", "hbar", "ell", "sim", "leq", "geq", "leqslant",
    "geqslant", "lesssim", "gtrsim", "rightarrow", "leftarrow", "Rightarrow",
    "mapsto", "hookrightarrow", "uparrow", "downarrow", "nearrow", "searrow",
    "nrightarrow", "nmid", "ncong", "cong", "approx", "equiv", "ll", "gg", "in",
    "notin", "subset", "subseteq", "supset", "supseteq", "cup", "cap", "vee",
    "wedge", "circ", "bullet", "star", "ast", "cdot", "pm", "mp", "forall",
    "exists", "neg", "emptyset", "infty", "partial", "nabla", "angle", "perp",
    "ldots", "cdots", "hat", "tilde", "bar", "vec", "overline", "underline",
    "widehat", "widetilde", "frac", "sqrt", "binom", "sum", "prod", "int", "coprod",
    "oint", "left", "right", "big", "Big", "bigg", "Bigg", "displaystyle",
    "textstyle", "limits", "nolimits", "text", "mathrm", "mathbf", "mathit",
    "mathcal", "mathscr", "mathfrak", "mathbb", "operatorname", "emph", "textbf",
    "textit", "texttt", "textrm", "label", "ref", "eqref", "cite", "url", "href",
    "begin", "end", "item", "noindent", "par", "section", "subsection", "paragraph",
    "bigskip", "medskip", "smallskip", "hfill", "newline", "footnote", "rule",
    "textbackslash", "textcommabelow", "textcopyright", "textbullet",
    "textasciitilde", "sim", "break", "cr", "over", "choose", "atop", "land", "lor",
    "land", "lor", "lnot", "vert", "Vert", "lvert", "rvert", "lVert", "rVert",
    "bigl", "bigr", "Bigl", "Bigr", "biggl", "biggr", "Biggl", "Biggr", "mathop",
    "mathrel", "mathbin", "mathord", "smash", "phantom", "stackrel", "overset",
    "underset", "hbox", "mbox", "ensuremath", "allowbreak", "nobreak", "slash",
    "And", "AND", "thanks", "maketitle", "documentclass", "usepackage",
}


# Commands that are legal in text mode. Math commands are kept only inside $...$.
TEXT_SAFE = {
    "emph", "textbf", "textit", "textrm", "texttt", "textsc", "textsf", "textup",
    "textnormal", "textmd", "textbackslash", "textcopyright", "textbullet",
    "textasciitilde", "textcommabelow", "cite", "url", "href", "noindent", "par",
    "item", "section", "subsection", "paragraph", "footnote", "thanks", "hfill",
    "newline", "linebreak", "bigskip", "medskip", "smallskip", "qquad", "quad",
    "ldots", "dots", "S", "dag", "ddag", "P", "o", "O", "l", "L", "ae", "AE",
    "oe", "OE", "ss", "i", "j", "H", "c", "u", "v", "r", "k", "d", "b", "t",
    "aa", "AA", "label", "ref", "eqref", "pageref", "allowbreak", "nobreak",
    "slash", "copyright",
}


def _escape_unknown_commands(s: str) -> str:
    def repl(m: re.Match) -> str:
        name = m.group(1)
        if name in KEEP_CMDS:
            return m.group(0)
        return r"\textbackslash " + name + " "

    return re.sub(r"\\([A-Za-z]+)", repl, s)


def _shield_urls(s: str) -> tuple[str, list[str]]:
    urls: list[str] = []

    def repl(m: re.Match) -> str:
        raw = m.group(0)
        trim = raw.rstrip(").,;]")
        tail = raw[len(trim) :]
        urls.append(trim)
        return f" URLTOKEN{len(urls) - 1}URL " + tail

    return re.sub(r"https?://\S+", repl, s), urls


_SOURCE_REF = re.compile(r"\\(eqref|ref|cite)\s*(?:\[([^\]]*)\])?\s*\{((?:[^{}]|\{[^{}]*\})*)\}")
QUOTATION_SENTENCE = "The quotation is the statement as recorded."
SOURCE_REF_NOTE = " Cross-references inside the quotation are printed as the labels used in the source file."


def _label_tt(label: str) -> str:
    label = re.sub(r"[${}]", "", label.strip()).replace("\\", "/")
    for ch, rep in (("_", r"\_"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("$", r"\$"), ("^", r"\^{}"), ("~", r"\~{}")):
        label = label.replace(ch, rep)
    return r"\texttt{" + label + "}"


def source_refs_to_text(tex: str) -> str:
    """Print \\ref, \\eqref and \\cite copied from a source file as that file's labels.

    A sheet has no bibliography, and its labels come only from quoted source text and are never resolved (one
    pdflatex pass), so these commands would print as ?? and [?].
    """
    has_bib = "\\bibitem" in tex
    changed = False

    def repl(m: re.Match) -> str:
        nonlocal changed
        kind, opt, key = m.group(1), m.group(2), m.group(3)
        if kind == "cite" and has_bib:
            return m.group(0)
        changed = True
        if kind == "eqref":
            return "(" + _label_tt(key) + ")"
        if kind == "ref":
            return _label_tt(key)
        keys = ", ".join(_label_tt(k) for k in key.split(","))
        return "[" + keys + (", " + opt if opt else "") + "]"

    out = _SOURCE_REF.sub(repl, tex)
    if changed and QUOTATION_SENTENCE in out and SOURCE_REF_NOTE.strip() not in out:
        out = out.replace(QUOTATION_SENTENCE, QUOTATION_SENTENCE + SOURCE_REF_NOTE, 1)
    return out


def document(title: str, body: str) -> str:
    safe_title = title.replace("\n", " ")
    return (
        PREAMBLE
        + "\\title{"
        + safe_title
        + "}\n"
        + "\\author{Curated by Paata Ivanisvili}\n"
        + "\\date{6 December 2026}\n"
        + "\\begin{document}\n\\maketitle\n"
        + source_refs_to_text(body)
        + "\n\\bigskip\\noindent\\footnotesize Prepared with Grok Bot and Cursor agents.\n"
        + "\\end{document}\n"
    )
