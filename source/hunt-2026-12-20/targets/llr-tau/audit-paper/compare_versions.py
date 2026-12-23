"""Compare the refereed version of the paper (10:12 UTC) with the final version (12:36 UTC).

Usage: python3 compare_versions.py OLD.tex NEW.tex
For every kind of environment the program lists how many blocks are identical, character by character,
and which blocks were changed, added or removed. It does the same for the labels, the citations and the
sections outside of these environments.
"""
import hashlib
import re
import sys

KINDS = ["theorem", "proposition", "lemma", "proof", "equation", "align", "quote", "tabular", "remark"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def blocks(text, kind):
    pattern = r"\\begin\{%s\*?\}.*?\\end\{%s\*?\}" % (kind, kind)
    return re.findall(pattern, text, flags=re.S)


def name(block):
    label = re.search(r"\\label\{([^}]*)\}", block)
    return label.group(1) if label else re.sub(r"\s+", " ", block)[:70]


def main(old_path, new_path):
    old, new = read(old_path), read(new_path)
    for title, path, text in (("old", old_path, old), ("new", new_path, new)):
        print(title, hashlib.sha256(text.encode("utf-8")).hexdigest())
    print()
    for kind in KINDS:
        a, b = blocks(old, kind), blocks(new, kind)
        same = [x for x in b if x in a]
        gone = [name(x) for x in a if x not in b]
        fresh = [name(x) for x in b if x not in a]
        order = [x for x in a if x in b] == same
        print(f"{kind:12s} old {len(a):3d}  new {len(b):3d}  identical {len(same):3d}  same order {order}")
        if gone or fresh:
            print("             only in old:", gone)
            print("             only in new:", fresh)
    print()
    la, lb = re.findall(r"\\label\{([^}]*)\}", old), re.findall(r"\\label\{([^}]*)\}", new)
    print("labels       old", len(la), " new", len(lb), " identical list:", la == lb)

    def cited(text):
        keys = set()
        for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", text):
            keys.update(k.strip() for k in group.split(","))
        return keys

    def entries(text):
        return set(re.findall(r"\\bibitem\[[^\]]*\]\{([^}]*)\}", text))

    print("bibliography old", len(entries(old)), " new", len(entries(new)),
          " added:", sorted(entries(new) - entries(old)), " removed:", sorted(entries(old) - entries(new)))
    print("cited without entry:", sorted(cited(new) - entries(new)),
          " entry without citation:", sorted(entries(new) - cited(new)))
    print("placeholders:", re.findall(r"GATE|TODO|XXX|\?\?", new))
    print()

    def sections(text):
        parts = re.split(r"(?=\\(?:sub)?section\*?\{)", text)
        return [(re.sub(r"\\label.*", "", p.split("\n", 1)[0]), p) for p in parts]

    sa, sb = dict(sections(old)), dict(sections(new))
    for head, body in sections(new):
        state = "NEW" if head not in sa else ("unchanged" if sa[head] == body else "changed")
        print(f"{state:10s}", head[:90])
    print("removed sections:", [h for h in sa if h not in sb])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
