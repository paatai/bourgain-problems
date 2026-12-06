#!/usr/bin/env python3
"""Download arXiv e-print sources (fallback: pdf) for every id in /agent/work/arxiv/list.tsv.

Output: /agent/work/arxiv/src/<id>/ (unpacked TeX) or /agent/work/arxiv/pdf/<id>.pdf, and a plain-text
version /agent/work/arxiv/txt/<id>.txt (TeX concatenated, or pdftotext output).
"""
import gzip, io, os, re, subprocess, sys, tarfile, time, urllib.request

BASE = "/agent/work/arxiv"
UA = {"User-Agent": "bourgain72-research/1.0 (read-only literature survey)"}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read(), r.headers.get("Content-Type", "")


def tex_text(srcdir):
    parts = []
    for root, _, files in os.walk(srcdir):
        for f in sorted(files):
            if f.endswith((".tex", ".ltx", ".TEX")):
                try:
                    parts.append(open(os.path.join(root, f), errors="replace").read())
                except Exception:
                    pass
    return "\n".join(parts)


def main():
    ids = [l.split("\t")[1] for l in open(f"{BASE}/list.tsv") if l.strip()]
    for d in ("src", "pdf", "txt"):
        os.makedirs(f"{BASE}/{d}", exist_ok=True)
    for aid in ids:
        key = aid.replace("/", "_")
        out_txt = f"{BASE}/txt/{key}.txt"
        if os.path.exists(out_txt) and os.path.getsize(out_txt) > 2000:
            continue
        text = ""
        try:
            data, ctype = fetch(f"https://export.arxiv.org/e-print/{aid}")
            srcdir = f"{BASE}/src/{key}"
            os.makedirs(srcdir, exist_ok=True)
            raw = data
            try:
                raw = gzip.decompress(data)
            except Exception:
                pass
            try:
                with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
                    tf.extractall(srcdir, filter="data")
            except tarfile.ReadError:
                if raw[:4] == b"%PDF":
                    open(f"{BASE}/pdf/{key}.pdf", "wb").write(raw)
                else:
                    open(f"{srcdir}/main.tex", "wb").write(raw)
            text = tex_text(srcdir)
        except Exception as e:
            print("src fail", aid, e, file=sys.stderr)
        time.sleep(3)
        if len(text) < 2000:
            try:
                pdfp = f"{BASE}/pdf/{key}.pdf"
                if not os.path.exists(pdfp):
                    data, _ = fetch(f"https://export.arxiv.org/pdf/{aid}")
                    open(pdfp, "wb").write(data)
                    time.sleep(3)
                text = subprocess.run(["pdftotext", "-layout", pdfp, "-"], capture_output=True,
                                      text=True, errors="replace").stdout
            except Exception as e:
                print("pdf fail", aid, e, file=sys.stderr)
        open(out_txt, "w").write(text)
        print(aid, len(text), flush=True)


if __name__ == "__main__":
    main()
