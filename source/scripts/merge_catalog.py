#!/usr/bin/env python3
"""Build CATALOG.md from the per-source catalogs in catalog/*.md.

Usage: python3 scripts/merge_catalog.py [--review]

Entries are parsed with catalog_parse.py; quotes and all other fields are copied verbatim.  Duplicate
detection is hand-curated in catalog_curation.py (CLUSTERS); papers are keyed automatically (arXiv id,
normalized quoted title, DOI) with hand-made overrides.  Status lines in the master index come from
targets/<slug>/STATUS.md (deep status), from status_early.md (E entries), from the curated status
columns of memorial_and_attributions.md and attributions_from_abstracts.md, or from the catalogers'
first impressions, in that order of preference; all except deep status are marked as unverified.
"""
import os
import re
import sys
import unicodedata
from collections import OrderedDict, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalog_parse import ROOT, CAT, SOURCES, all_entries, field, arxiv_list  # noqa: E402
import catalog_curation as C  # noqa: E402

OUT = os.path.join(ROOT, 'CATALOG.md')
SRC_ORDER = list(SOURCES.keys())


# ----------------------------------------------------------------------------------------------- helpers
def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def paper_field(e):
    return field(e, 'Paper') or field(e, 'Posed in') or ''


def before_link(p):
    return re.split(r'\bLink:', p)[0]


def trunc(s, n=None):
    s = re.sub(r'\s+', ' ', s or '').strip()
    if n and len(s) > n:
        s = s[:n].rsplit(' ', 1)[0] + ' …'
    return s


def cell(s, n=None):
    return trunc(s, n).replace('|', '\\|')


def id_sort_key(i):
    m = re.match(r'([A-Z]+\d?)-?(\d+)?', i)
    src = 'E' if i.startswith('E') else re.match(r'[A-Z]+\d?', i).group(0)
    src = src if src in SRC_ORDER else 'E'
    num = int(m.group(2)) if m and m.group(2) else 0
    return (SRC_ORDER.index(src), num, i)


def is_status_E(k, e):
    return e['src'] != 'status_early.md' or 'STATUS' in e['head']


# ----------------------------------------------------------------------------------------------- papers
TITLE_RE = re.compile(r'["“]((?:[^"”\\]|\\.){8,}?)["”]')


def title_norm(t):
    t = t.replace('\\"', '').replace('\\times', ' x ')
    return norm(re.sub(r'\$|\\[a-zA-Z]+|\\', ' ', t))


def quoted_title(e):
    mm = TITLE_RE.search(before_link(paper_field(e)))
    return ('T:' + title_norm(mm.group(1))) if mm else None


def raw_key(e, AX):
    p = before_link(paper_field(e))
    m = re.match(r'\s*(?:as|same as) (\w+-\d+)', p)
    if m:
        return 'as:' + m.group(1)
    hits = []
    for mm in re.finditer(r'arXiv[: ]*((?:math|math-ph)/\d{7}|\d{4}\.\d{4,5})', p):
        if mm.group(1) in AX:
            hits.append((mm.start(), 'arXiv:' + mm.group(1)))
            break
    if hits and e['src'].startswith('arxiv_part'):
        return hits[0][1]
    mm = TITLE_RE.search(p)
    if mm:
        hits.append((mm.start(), quoted_title(e)))
    if hits:
        return sorted(hits)[0][1]
    mm = re.search(r'doi\.org/(10\.[^\s;,)]+)', paper_field(e)) or re.search(r'\bdoi[: ]+(10\.[^\s;,)]+)', paper_field(e), re.I)
    if mm:
        return 'doi:' + mm.group(1).rstrip('.').lower()
    return 'raw:' + p[:70]


def paper_keys(E, AX):
    """Entry id -> paper key ('arXiv:<id>', 'T:<normalized title>', 'doi:...', 'K:<curated>')."""
    to_ax = {}
    for aid, (date, idv, title, auth) in AX.items():
        to_ax.setdefault('T:' + title_norm(title), 'arXiv:' + aid)
    raw = {k: raw_key(e, AX) for k, e in E.items()}
    for k, e in E.items():
        if e['src'].startswith('arxiv_part') and raw[k].startswith('arXiv:'):
            t = quoted_title(e)
            if t:
                to_ax.setdefault(t, raw[k])
    titles = set(v for v in raw.values() if v.startswith('T:')) | set(t for t in (quoted_title(e) for e in E.values()) if t)

    def canon(pk):
        if pk.startswith('T:') and pk not in titles:
            cands = sorted(t for t in titles if t.startswith(pk))
            if len(cands) > 1:
                print('WARNING: ambiguous curated key %r -> %s' % (pk, cands[:3]))
            if cands:
                pk = min(cands, key=len)
        pk = to_ax.get(pk, pk)
        return pk

    alias = {canon(a): b for a, b in C.PAPER_ALIAS.items()}
    alias = {a: canon(b) for a, b in alias.items()}
    keys = {}
    for k in E:
        keys[k] = canon(C.PAPER_OVERRIDE[k]) if k in C.PAPER_OVERRIDE else canon(raw[k]) if not raw[k].startswith('as:') else raw[k]
    for _ in range(4):
        for k, v in list(keys.items()):
            if v.startswith('as:'):
                keys[k] = keys.get(v[3:], v)
    for k in keys:
        keys[k] = alias.get(keys[k], keys[k])
    return keys, canon


def load_zbmath():
    rows = []
    path = os.path.join(CAT, 'zbmath_publications.tsv')
    with open(path, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for line in f:
            r = dict(zip(head, line.rstrip('\n').split('\t')))
            r['n'] = title_norm(r['title'])
            rows.append(r)
    return rows


def surnames(auth, sep):
    names = [a.strip() for a in auth.split(sep) if a.strip()]
    out = []
    for a in names:
        if sep == ';' and ',' in a:
            out.append(a.split(',')[0].strip())
        else:
            out.append(a.split()[-1])
    if len(out) > 4:
        out = out[:3] + ['et al.']
    return ', '.join(out)


def year_from_text(p):
    p = re.sub(r'https?://\S+', ' ', before_link(p))
    ys = [int(y) for y in re.findall(r'(?<![\d/.])(19[5-9]\d|20[0-2]\d)(?![\d])', p)]
    return max(ys) if ys else 0


ACC = {'"': {'a': 'ä', 'o': 'ö', 'u': 'ü', 'e': 'ë', 'i': 'ï', 'A': 'Ä', 'O': 'Ö', 'U': 'Ü'},
       "'": {'a': 'á', 'e': 'é', 'i': 'í', 'o': 'ó', 'u': 'ú', 'c': 'ć', 'n': 'ń', 's': 'ś', 'z': 'ź', 'E': 'É'},
       '`': {'a': 'à', 'e': 'è', 'i': 'ì', 'o': 'ò', 'u': 'ù'}}


def tex_accents(t):
    t = re.sub(r'\\(["\'`])\s*\{?\s*\\?([A-Za-z])\}?', lambda m: ACC[m.group(1)].get(m.group(2), m.group(2)), t)
    t = re.sub(r'\\H\s*\{?([oOuU])\}?', lambda m: {'o': 'ő', 'O': 'Ő', 'u': 'ű', 'U': 'Ű'}[m.group(1)], t)
    return t


PUBL = r'(?:Springer(?:-Verlag)?|Birkhäuser|Princeton Univ(?:ersity|\.) Press|Cambridge University Press|Marcel Dekker|Academic Press)'


def strip_publishers(s):
    s = re.sub(r'\s*(?:Basel|Berlin|Boston, MA|New York, NY|Princeton, NJ|Cambridge|Heidelberg|Cham|Dordrecht)\s*:\s*' + PUBL +
               r'\s*(?:\(ISBN[^)]*\))?\s*[.,]?', '', s)
    s = re.sub(r'\bSpringer\s+(?=INdAM)', '', s)
    s = re.sub(r',?\s*\b' + PUBL + r'(?=\s*[,.;)]|\s*$)', '', s)
    return s


def zb_tex(s):
    return re.sub(r'\\[()]', '$', s).replace('$.$', '$.').strip()


def zb_fill(m, zb):
    m['year'] = int(zb['year'])
    title = zb_tex(zb['title']).rstrip('.')
    src = strip_publishers(zb['source']).rstrip('.')
    m['short'] = '%s, "%s", %s' % (surnames(zb['authors'], ';'), title, src)
    m['head'] = '%s, "%s", %s (zbMATH %s)' % (zb['authors'], title, src, zb['zbl'])
    m['link'] = (zb['links'].split()[0] if zb.get('links') else '') or 'https://zbmath.org/?q=an:' + zb['zbl']


def paper_meta(keys, E, AX, ZB, pmeta):
    members = defaultdict(list)
    for k, v in keys.items():
        members[v].append(k)
    meta = {}
    for pk, ks in members.items():
        ks = sorted(ks, key=id_sort_key)
        fields = [paper_field(E[k]) for k in ks]
        good = [f for f in fields if not re.match(r'\s*(as |same as |Bourgain,|BPST|BLM|ABGHV|BCLT|cited|Rudin)', f)] or fields
        lead = max(good, key=lambda f: len(before_link(f))) if good else ''
        links = []
        for f in fields:
            links += re.findall(r'https?://[^\s;,)]+', f)
        ref = re.sub(r'^-?\s*\([a-z]\)\s*', '', before_link(lead).strip())
        ref = re.split(r';\s*\([b-z]\)\s', ref)[0].strip().rstrip('.;,')
        m = dict(key=pk, entries=ks, year=0, short='', ref=ref, link='')
        if pk.startswith('arXiv:'):
            aid = pk[6:]
            date, idv, title, auth = AX[aid]
            title = tex_accents(title)
            m['year'] = int(date[:4])
            m['ysrc'] = 'ax'
            venue = ''
            for f in good:
                mm = re.search(r'["”]\s*,\s*(.*)', before_link(f))
                if mm:
                    v = re.split(r';\s|,\s*arXiv|\s+arXiv|\(arXiv|(?<=[\d)])\.\s+(?=[A-Z])|:\s+(?=abstract|intro|Section|§)', mm.group(1))[0]
                    v = v.strip().rstrip('.,')
                    if v.count(')') > v.count('('):
                        v = v.rstrip(')')
                    if v and not v.lower().startswith(('arxiv', 'preprint')) and re.search(r'\d', v):
                        venue = v
                        break
            m['short'] = '%s, "%s", %s%sarXiv:%s (%s)' % (surnames(auth, ';'), title, venue, '; ' if venue else '', aid, date[:4])
            m['link'] = 'https://arxiv.org/abs/' + aid
            m['head'] = '%s, "%s"%s; arXiv:%s (%s)' % (auth.replace(';', ','), title, (', ' + venue) if venue else '', idv, date)
        else:
            zb = None
            if pk.startswith('T:'):
                t = pk[2:]
                cands = [r for r in ZB if r['n'] == t] or [r for r in ZB if r['n'].replace(' ', '') == t.replace(' ', '')]
                if not cands and len(t) >= 30:
                    cands = [r for r in ZB if r['n'].startswith(t) or (len(r['n']) >= 30 and t.startswith(r['n']))]
                if len(cands) > 1 and 'zbl' not in pmeta.get(pk, {}):
                    print('NOTE: %d zbMATH records for %r (years %s); using the first' % (
                        len(cands), t[:60], sorted(set(r['year'] for r in cands))))
                zb = cands[0] if cands else None
            if 'zbl' in pmeta.get(pk, {}):
                zb = next(r for r in ZB if r['zbl'] == pmeta[pk]['zbl'])
            if zb:
                zb_fill(m, zb)
                m['ysrc'] = 'zb'
            else:
                m['ysrc'] = 'txt'
                m['year'] = year_from_text(lead)
                m['short'] = m['ref']
                m['head'] = m['ref']
                m['link'] = links[0] if links else ''
        ov = pmeta.get(pk, {})
        for a in ('year', 'short', 'ref', 'link'):
            if a in ov:
                m[a] = ov[a]
                m['ysrc'] = 'meta'
        if 'ref' in ov:
            m['head'] = ov['ref']
        if 'head' in ov:
            m['head'] = ov['head']
        for a in ('short', 'ref', 'head'):
            m[a] = strip_publishers(m[a])
        meta[pk] = m
    return meta


# ----------------------------------------------------------------------------------------------- status
def md_table(path, idcol, cols):
    out = {}
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) > max(cols) and re.match(idcol, c[0]):
            out[c[0]] = [c[i] for i in cols]
    return out


LD_TAB = md_table(os.path.join(CAT, 'attributions_from_abstracts.md'), r'LD-\d+', [2, 3, 4])   # area, status, attack
MEM_TAB = md_table(os.path.join(CAT, 'memorial_and_attributions.md'), r'MEM-\d+', [3, 4])      # status, attack

CATS = [(r'EXCLUDED', 'EXCLUDED'),
        (r'DISPROVED|NEGATIVELY|\bFALSE\b|\bdisproved\b|\bnegative(ly)?\b|\bcounterexample', 'SOLVED (negative)'),
        (r'PARTIAL|IMPROVED|\b[Pp]artial(ly)?\b|\b[Pp]artly\b|\b(was|were|been|later|since|subsequently)\s+improved\b|'
         r'\b[Ii]mproved\s+(to|by|upon|bounds were)\b', 'PARTIAL'),
        (r'CLAIMED|\bclaimed\b', 'SOLVED (claimed)'),
        (r'SOLVED|SUPERSEDED|ANSWERED|SETTLED|\b[Ss]olved\b|\b[Ss]ettled\b|\b[Rr]esolved\b|\b[Aa]nswered\b|\bproved\b', 'SOLVED'),
        (r'OPEN|\b[Oo]pen\b(?!-ended)|\bunsolved\b|\bunresolved\b', 'OPEN'),
        (r'UNKNOWN|UNCLEAR|\b[Uu]nknown\b|\b[Uu]nclear\b', 'UNCLEAR')]
RANK = {'EXCLUDED': 9, 'SOLVED': 5, 'SOLVED (negative)': 5, 'SOLVED (claimed)': 4, 'PARTIAL': 3, 'OPEN': 2, 'UNCLEAR': 1}


def classify(text):
    hits = []
    for n, (pat, cat) in enumerate(CATS):
        m = re.search(pat, text)
        if m:
            hits.append((m.start(), n, cat))
    if not hits:
        return None
    hits.sort()
    cat = hits[0][2]
    if cat == 'SOLVED':
        q = re.match(r'(SOLVED|[Ss]olved)\s*\(?(negative|claimed)', text[hits[0][0]:])
        if q:
            return 'SOLVED (%s)' % q.group(2)
    if cat.startswith('SOLVED') and OPEN_STRONG.search(text):
        return 'PARTIAL'
    return cat


OPEN_STRONG = re.compile(r'\bOPEN\b|(?i:\b(remains?|still|are|is|left|stays?)\s+open\b|\b(may|might|could)\s+(still\s+)?be\s+open\b|'
                         r'\bopen (for|in|case|when|if)\b)|'
                         r'[≥>]=?\s*\d+\s*(is\s+|are\s+)?open\b')


ABBR = set('''Math Ann Proc Invent Soc Acad Sci Funct Anal Phys Comm Commun Amer Am Israel Isr Geom Lett Res Not Int
Publ Inst Ec Norm Sup Adv Trans Bull Ergodic Dyn Syst Lond Nat Natl Rev Compos Sel Arith Pure Appl Russ Surv Izv
Electron Probab Stat Mech Comput Combin Comb Differ Equ Eqs Diff Ser Vol vol No no pp Eur Ital Fenn Mat Sb Univ
al cf vs resp Thm Prop Sect Sec Ch Fig eq Eq Conj Lem Rem Cor Def Jr Prof approx Dept ca Ref Refs'''.split())


def sentence_bounds(text, seps='.;'):
    ends = [0]
    for m in re.finditer(r'[%s]\s+' % seps, text):
        if m.group(0)[0] == '.':
            w = re.search(r'([A-Za-z]+)$', text[:m.start()])
            w = w.group(1) if w else ''
            if (len(w) == 1) or w in ABBR or re.search(r'(e\.g|i\.e|et al)$', text[:m.start()]):
                continue
        ends.append(m.end())
    ends.append(len(text) + 1)
    return ends


def sentence_with(text, pos):
    ends = sentence_bounds(text)
    for a, b in zip(ends, ends[1:]):
        if a <= pos < b:
            return text[a:b].strip()
    return text[pos:pos + 200].strip()


def sentences_from(text, start, minlen=140, maxn=3, seps='.;'):
    ends = sentence_bounds(text, seps)
    sel = []
    for a, b in zip(ends, ends[1:]):
        if b <= start:
            continue
        sel.append(text[max(a, start):b].strip())
        if len(' '.join(sel)) >= minlen or len(sel) >= maxn:
            break
    return ' '.join(sel)


def tidy(s):
    s = s.replace('**', '')
    s = re.sub(r'^\s*-?\s*Status[^:]{0,40}:\s*', '', s)
    cut = re.search(r'(?:^|[.;,]\s+|\s-\s+|\s)(?=(?:72\s?h\b|72h|72-hour|72 hours?|72-h)\b)', s)
    if cut and cut.start() > 3:
        s = s[:cut.start() + 1].rstrip(' -;,')
    return s.strip()


def entry_status(k, e):
    """(category, snippet) as reported in the entry's own catalog."""
    fi = re.sub(r'\s+', ' ', field(e, 'First impression') or '')
    if e['src'] == 'status_early.md':
        m = re.search(r'--\s*STATUS:\s*(.*)$', e['head'])
        s = m.group(1).strip() if m else ''
        ev = re.sub(r'\s+', ' ', field(e, 'Evidence') or '')
        cat = 'OPEN' if 'OPEN' in s else ('SOLVED' if 'SOLVED' in s else 'UNCLEAR')
        return cat, (s + ('; ' + ev if ev else ''))
    if k in LD_TAB:
        s = LD_TAB[k][1]
        ev = field(e, 'Status evidence') or ''
        bullets = [re.sub(r'\s+', ' ', b).strip() for b in re.split(r'\n\s*-\s+', '\n' + ev) if b.strip()]
        w = re.match(r'[A-Z]+', s)
        pick = [b for b in bullets if w and b.startswith(w.group(0))] or [b for b in bullets if 'arXiv' in b]
        if pick and pick[0].startswith(s):
            return classify(s) or 'UNCLEAR', pick[0]
        return classify(s) or 'UNCLEAR', s + (' — ' + pick[0] if pick else '')
    if k in MEM_TAB:
        s = MEM_TAB[k][0]
        m = re.search(r'Status[^:.]{0,40}:\s*', fi)
        return classify(s) or 'UNCLEAR', tidy(sentences_from(fi, m.start())) if m else s
    if not fi:
        fi = re.sub(r'\s+', ' ', field(e, 'Status evidence') or '')
    m = re.search(r'Status[^:.]{0,40}:\s*', fi)
    if m:
        sent = sentences_from(fi, m.start())
        cat = classify(fi[m.start():m.end() + 260])
        if cat:
            return cat, tidy(sent)
    m = re.search(r'\*\*(SOLVED[^*]*|OPEN|PARTIAL[^*]*|DISPROVED|CLAIMED SOLVED|Solved|solved)\*\*', fi)
    if m:
        return classify(m.group(1)) or 'UNCLEAR', tidy(sentences_from(fi, sentence_bounds_start(fi, m.start())))
    m = re.search(r'EXCLUDED|DISPROVED|PARTIAL|CLAIMED|SOLVED|ANSWERED|OPEN|UNKNOWN|UNCLEAR|\b[Ss]olved\b', fi)
    if m:
        sent = sentences_from(fi, sentence_bounds_start(fi, m.start()))
        return classify(sent) or 'UNCLEAR', tidy(sent)
    cat = classify(fi)
    return cat or 'UNCLEAR', tidy(fi[:220])


def sentence_bounds_start(text, pos):
    st = 0
    for a in sentence_bounds(text):
        if a <= pos:
            st = a
    return st


def entry_attack(k, e):
    if k in LD_TAB:
        return LD_TAB[k][2]
    if k in MEM_TAB:
        return MEM_TAB[k][1].replace('**', '')
    a = field(e, 'Attackability')
    if a:
        return re.sub(r'\s+', ' ', a)
    fi = re.sub(r'\s+', ' ', field(e, 'First impression') or '')
    for pat in (r'72[- ]?h(our)?', r'\btarget\b', r'\bcandidate\b', r'\bSkip\b', r'testable'):
        m = re.search(pat, fi)
        if m:
            return sentence_with(fi, m.start())
    return ''


IDPAT = r'(?:AX\d|ZA|ZB|ZC|ZD|PL|MEM|LD)-\d+|E\d[a-z]?(?:-[A-Za-z0-9]+)?'


STATUS_HEAD = re.compile(r'^#{2,4}\s+(.*?)\s+--\s*STATUS:\s*(.+?)\s*$', re.M)


def deep_bullet(body, name, maxlen, minlen=40, maxn=1):
    m = re.search(r'^-\s*(?:\*\*)?' + name + r'[^:.\n]*[:.](?:\*\*)?\s*(.*?)(?=^- |\Z)', body, re.M | re.S)
    if not m:
        return ''
    t = re.sub(r'\s+', ' ', m.group(1)).strip()
    t = re.sub(r'^-\s*', '', t)
    t = sentences_from(t, 0, minlen=minlen, maxn=maxn, seps='.')
    return trunc(t, maxlen).rstrip(';. ') if t else ''


def deep_statuses():
    """targets/<slug>/STATUS.md protocol entries ("### ID title -- STATUS: verdict") -> per-ID verdict."""
    out = []
    tdir = os.path.join(ROOT, 'targets')
    if not os.path.isdir(tdir):
        return out
    for slug in sorted(os.listdir(tdir)):
        p = os.path.join(tdir, slug, 'STATUS.md')
        if not os.path.isfile(p):
            continue
        txt = open(p, encoding='utf-8').read()
        heads = list(STATUS_HEAD.finditer(txt))
        per = OrderedDict()
        for n, h in enumerate(heads):
            m = re.match(r'((?:%s)(?:\s*[/,&]\s*(?:%s))*)\s' % (IDPAT, IDPAT), h.group(1) + ' ')
            if not m:
                continue
            end = heads[n + 1].start() if n + 1 < len(heads) else len(txt)
            body = re.split(r'^(?:#|```)', txt[h.end():end], flags=re.M)[0]
            verdict = h.group(2).strip()
            ev = deep_bullet(body, 'Evidence', 220)
            rem = deep_bullet(body, 'What remains', 260, minlen=120, maxn=2)
            dot = lambda s: s if s.endswith('…') else s + '.'
            text = verdict + (' — ' + dot(ev) if ev else '') + (' What remains: ' + dot(rem) if rem else '')
            for i in re.findall(IDPAT, m.group(1)):
                per.setdefault(i, (verdict, text.replace('**', '')))
        if per:
            out.append(dict(slug=slug, ids=list(per), per=per, path='targets/%s/STATUS.md' % slug))
    return out


# ----------------------------------------------------------------------------------------------- problems
def build_problems(E, keys, meta, canon):
    in_ids = {}
    clusters = []
    for c in C.CLUSTERS:
        ids = [i for i in c['ids'] if i in E]
        part = [i for i in c.get('part', []) if i in E]
        missing = [i for i in c['ids'] + c.get('part', []) if i not in E]
        if missing:
            print('WARNING: cluster ids not found:', missing)
        if not ids:
            continue
        for i in ids:
            if i in in_ids:
                raise SystemExit('entry %s in two clusters' % i)
            in_ids[i] = len(clusters)
        c = dict(c, ids=ids, part=part)
        if c.get('paper'):
            c['paper'] = canon(c['paper'])
            if c['paper'] not in meta:
                raise SystemExit('unknown primary paper %r' % c['paper'])
        clusters.append(c)
    for k in E:
        if k not in in_ids:
            d = dict(C.SINGLE.get(k, {}))
            d['ids'] = [k]
            d['part'] = d.get('part', [])
            in_ids[k] = len(clusters)
            clusters.append(d)
    for c in clusters:
        if not c.get('paper'):
            c['paper'] = min((keys[i] for i in c['ids']), key=lambda pk: (meta[pk]['year'] or 9999, c['ids'].index(next(i for i in c['ids'] if keys[i] == pk))))
        c['year'] = meta[c['paper']]['year']
        lead_in_paper = [i for i in c['ids'] if keys[i] == c['paper']] or c['ids']
        c['lead'] = lead_in_paper[0]
    order = {k: n for n, k in enumerate(E)}
    clusters.sort(key=lambda c: (c['year'] or 9999, c['paper'], min(order[i] for i in c['ids'])))
    for n, c in enumerate(clusters, 1):
        c['pid'] = 'P%03d' % n
    primary_of = {}
    for c in clusters:
        for i in c['ids']:
            primary_of[i] = c['pid']
    return clusters, primary_of


def problem_status(c, E, deep):
    for d in deep:
        hit = [i for i in c['ids'] if i in d['per']]
        if hit:
            verdict, txt = d['per'][hit[0]]
            return classify(verdict) or 'UNCLEAR', 'deep status (%s) [%s]: %s' % (d['path'], ', '.join(hit), txt), True
    if c.get('status'):
        s = c['status']
        return s[0], s[1], (len(s) > 2 and s[2])
    cands = []
    for i in c['ids']:
        cat, snip = entry_status(i, E[i])
        tier = 3 if E[i]['src'] == 'status_early.md' else (2 if (i in LD_TAB or i in MEM_TAB) else 1)
        cands.append((tier, RANK.get(cat, 0), cat, snip, i))
    cands.sort(key=lambda x: (-(x[0] if x[2] != 'UNCLEAR' else 0), -x[1]))
    tier, _, cat, snip, i = cands[0]
    label = '%s [%s]' % (cell(snip, 230), i)
    if tier == 3:
        label += ' (status check, status_early.md)'
    return cat, label, tier == 3


# ----------------------------------------------------------------------------------------------- output
def paper_tables():
    """Rows of the per-source paper tables that list no catalog entry."""
    files = ['arxiv_part1.md', 'arxiv_part2.md', 'arxiv_part3.md', 'problem_lists.md', 'zb_pre1988.md',
             'zb_1988_1999.md', 'zb_2000_2007.md', 'zb_2008plus.md']
    out = OrderedDict()
    idre = re.compile(r'(AX\d|ZA|ZB|ZC|ZD|PL)-\d+')
    for fn in files:
        p = os.path.join(CAT, fn)
        if not os.path.exists(p):
            continue
        rows, head = [], None
        lines = open(p, encoding='utf-8').read().split('\n')
        for n, line in enumerate(lines):
            if not line.startswith('|'):
                head = None
                continue
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if head is None:
                head = [h.lower() for h in c]
                continue
            if set(line.strip()) <= set('|-: '):
                continue
            ecol = None
            for j, h in enumerate(head):
                if 'entr' in h or 'open' in h:
                    ecol = j
            if ecol is None or ecol >= len(c):
                continue
            if idre.search(line):
                continue
            ent = c[ecol]
            if ent.lower().startswith('not accessed') or 'not accessed' in ' '.join(c[:3]).lower():
                continue
            if not re.match(r'(-|—|none|0\b|$)', ent.strip().lower()) and not ent.strip().lower().startswith('0'):
                continue
            desc = [x for j, x in enumerate(c) if j != ecol and x and not re.fullmatch(r'S?\d+', x)]
            rows.append((desc, ent))
        out[fn] = rows
    return out


def clean_title(t):
    return re.sub(r'\s*\((?:DUPLICATE|[Dd]uplicate|[Oo]verlaps|[Ss]ame as)\b[^)]*\)', '', t).strip()


def render(E, keys, meta, clusters, primary_of, deep, za_note):
    L = []
    nsrc = OrderedDict()
    for k, e in E.items():
        nsrc[e['src']] = nsrc.get(e['src'], 0) + 1
    multi = [c for c in clusters if len(c['ids']) > 1]
    merged = sum(len(c['ids']) for c in multi)
    papers_with = OrderedDict()
    for c in clusters:
        papers_with.setdefault(c['paper'], []).append(c)
    stated_in = defaultdict(list)          # paper -> clusters with a member (primary or part) from that paper
    for c in clusters:
        for i in c['ids'] + c['part']:
            if c not in stated_in[keys[i]]:
                stated_in[keys[i]].append(c)

    L.append('# BOURGAIN72 catalog of open problems stated in Jean Bourgain\'s papers')
    L.append('')
    L.append('Generated by `scripts/merge_catalog.py` (merge data: `scripts/catalog_curation.py`) from the per-source catalogs in `catalog/`. Do not edit by hand; edit the sources or the curation file and re-run.')
    L.append('')
    L.append('## 1. Scope, sources, conventions')
    L.append('')
    L.append('**Scope.** Problems, questions and conjectures that are explicitly stated in Jean Bourgain\'s papers (including joint papers, problem-list papers, surveys and books), plus problems that later literature or memorial surveys attribute to him. Recalled famous conjectures of others are included when Bourgain states them in a paper (marked as such in the source entries). Each source entry records where the statement is made, the verbatim quote, the type, the area, where the text came from, and the cataloger\'s first impression.')
    L.append('')
    L.append('**Sources and counts.**')
    L.append('')
    L.append('| Source catalog | IDs | Entries | Coverage |')
    L.append('|---|---|---|---|')
    cover = {
        'arxiv_part1.md': 'arXiv papers 2000–2012 (of the 128 arXiv papers by Bourgain, `catalog/arxiv_list.tsv`)',
        'arxiv_part2.md': 'arXiv papers 2013–2014',
        'arxiv_part3.md': 'arXiv papers 2015–2022',
        'problem_lists.md': 'problem-list papers, ICM addresses, surveys and books',
        'memorial_and_attributions.md': 'memorial surveys (Bull. AMS 2021, Notices AMS 2020–21, Analysis at Large 2022, …) and attributions found from them',
        'attributions_from_abstracts.md': 'later-literature attributions found in arXiv abstracts ("a question of Bourgain", …)',
        'zb_pre1988.md': 'zbMATH Open records before 1988 (of the 543 zbMATH records, `catalog/zbmath_publications.tsv`)',
        'zb_1988_1999.md': 'zbMATH records 1988–1999',
        'zb_2000_2007.md': 'zbMATH records 2000–2007 not on arXiv',
        'zb_2008plus.md': 'zbMATH records 2008 onward not on arXiv',
        'status_early.md': 'early STATUS check of three arXiv papers (status information only; listed as duplicates)',
    }
    for pre, (fn, pat) in SOURCES.items():
        n = nsrc.get(fn, 0)
        if fn == 'zb_pre1988.md' and n == 0:
            L.append('| `catalog/%s` | %s-* | 0 | %s — **not included**: %s |' % (fn, pre, cover.get(fn, ''), za_note))
        else:
            L.append('| `catalog/%s` | %s | %d | %s |' % (fn, pre + '-*' if pre != 'E' else 'E*', n, cover.get(fn, '')))
    L.append('')
    L.append('Total source entries: **%d**. Distinct problems after merging duplicates: **%d**, from **%d** papers (or oral sources). %d entries were merged into %d multi-entry problems.' % (len(E), len(clusters), len(papers_with), merged, len(multi)))
    L.append('')
    if za_note.startswith('included'):
        L.append('`catalog/zb_pre1988.md` (ZA-*): ' + za_note + '.')
        L.append('')
    L.append('**Conventions.**')
    L.append('')
    L.append('- IDs are the per-source IDs of the catalogs above (AX1/AX2/AX3 = arXiv parts, PL = problem lists, MEM = memorial surveys, LD = abstract leads, ZA/ZB/ZC/ZD = zbMATH periods, E = status_early). Problem numbers P001… are assigned here, in order of the year of the (primary) Bourgain paper; for arXiv papers the year of the first arXiv version is used, otherwise the publication year (zbMATH).')
    L.append('- Quotes and all other fields in Section 3 are copied verbatim from the cited source catalog entry; the only change is that publisher names are dropped from bibliographic data (project rule: no company names). In the source entries, "secondary" (or "SECONDARY", "Secondary") marks a quote taken from a review or a later paper rather than from Bourgain\'s own text; LD entries quote the later paper ("Lead") unless marked "Original".')
    L.append('- Duplicates (the same problem in two catalogs, or restated in several Bourgain papers) are merged into one problem; genuinely different sub-questions of one paper are kept apart. "(part)" after an ID means the source entry combines several questions and only part of it is this problem; its verbatim text is printed under the problem it is listed with first.')
    L.append('- The status column summarizes what the catalogers reported, with the ID of the entry it is taken from. It is **unverified** unless it comes from a deep status check (`targets/<slug>/STATUS.md`); entries from `catalog/status_early.md` (a STATUS check of three papers) are labelled as such. SOLVED (claimed) means a recent preprint claims a solution.')
    L.append('- The attackability note is the cataloger\'s first-impression comment (72-hour plausibility), not a triage decision.')
    L.append('')
    pid_of = {i: c['pid'] for c in clusters for i in c['ids']}
    L.append('**Owner\'s exclusion.** Bourgain\'s 1993 L^1 question (J. Bourgain, "On the spectral type of Ornstein\'s class one transformations", Israel J. Math. 84 (1993) 53–63: L^1 norms of L^2-normalized exponential sums / idempotent polynomials; ZB-041 = MEM-037 = LD-052, %s) and its parent question in the same paper (rank-one transformations with absolutely continuous spectrum, ZB-039, %s) are **EXCLUDED-OWNER**: they are listed for completeness only and are not to be worked on.' % (pid_of.get('ZB-041', '?'), pid_of.get('ZB-039', '?')))
    L.append('')
    if deep:
        L.append('**Deep status files used:** ' + '; '.join('`%s` (%s)' % (d['path'], ', '.join(d['ids'])) for d in deep) + '.')
        L.append('')
    if 'ZA-033' in pid_of:
        sidon = 'the Sidon decomposition question for (Z/4Z)^I (ZA-033, %s) is reported SOLVED by M. Lewko, arXiv:2606.06669 (June 2026; the Z case stays open)' % pid_of['ZA-033']
    else:
        sidon = 'the Sidon decomposition question for (Z/4Z)^I, raised in Bourgain\'s "Subspaces of L^∞_N, arithmetical diameter and Sidon sets" (LNM 1153, 1985) and in the 2001 Λ_p survey, is reported SOLVED by M. Lewko, arXiv:2606.06669 (June 2026; the Z case stays open); it has no entry in the source catalogs'
    L.append('**Side leads from `catalog/status_early.md` used in the status column:** %s; M. Lewko, arXiv:2609.18491 (Sept 2026) reports negative answers to Kolmogorov\'s rearrangement problem and Garsia\'s conjecture (%s); the oral points-in-thin-strips question (MEM-001, %s) is reported open.' % (
        sidon, pid_of.get('ZB-068', '?'), pid_of.get('MEM-001', '?')))
    L.append('')

    # ---- master index
    L.append('## 2. Master index (one row per distinct problem, by year of the Bourgain paper)')
    L.append('')
    L.append('| Problem | IDs | Paper | Location | Statement | Area | Status as reported (unverified unless marked) | Attackability note |')
    L.append('|---|---|---|---|---|---|---|---|')
    for c in clusters:
        lead = E[c['lead']]
        ids = ', '.join(c['ids']) + ''.join(', %s (part)' % p for p in c['part'])
        pm = meta[c['paper']]
        others = []
        for i in c['ids'] + c['part']:
            pk = keys[i]
            if pk != c['paper'] and pk not in others:
                others.append(pk)
        paper = cell(pm['short'], 170)
        if others:
            paper += ' — also: ' + '; '.join(cell(meta[o]['short'], 70) for o in others)
        loc = field(lead, 'Location') or ''
        if not loc.strip():
            for i in c['ids']:
                if field(E[i], 'Location').strip():
                    loc = '[%s] %s' % (i, field(E[i], 'Location'))
                    break
        stmt = c.get('stmt') or clean_title(lead['title'])
        area = c.get('area') or ''
        if not area:
            for i in c['ids']:
                area = field(E[i], 'Area') or (LD_TAB.get(i, ['', '', ''])[0])
                if area:
                    break
        cat, st, verified = problem_status(c, E, deep)
        stcell = '**%s** — %s%s' % (cat, st, '' if verified or 'status_early' in st or cat == 'EXCLUDED' or 'unverified' in st else ' (unverified)')
        attack = c.get('attack') or ''
        if not attack:
            for i in c['ids']:
                attack = entry_attack(i, E[i])
                if attack:
                    if len(c['ids']) > 1:
                        attack = '[%s] %s' % (i, attack)
                    break
        attack = re.sub(r'^(\[[^]]+\]\s*)?-\s*', r'\1', attack.strip())
        if re.fullmatch(r'(\[[^]]+\]\s*)?-?', attack):
            attack = ''
        L.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (
            c['pid'], cell(ids), paper, cell(loc, 140) or '—', cell(stmt, 260), cell(area, 60),
            cell(stcell, 440), cell(attack, 200) or '—'))
    L.append('')

    # ---- full entries
    L.append('## 3. Full entries, grouped by paper (chronological)')
    L.append('')
    L.append('Each problem lists its source entries verbatim. A paper heading is followed by the problems whose primary source it is; problems that are also stated in the paper but are filed under an earlier paper are cross-referenced.')
    L.append('')
    pkeys = sorted(set(keys.values()), key=lambda pk: (meta[pk]['year'] or 9999, pk))
    for pk in pkeys:
        pm = meta[pk]
        own = papers_with.get(pk, [])
        cross = [c for c in stated_in.get(pk, []) if c['paper'] != pk]
        if not own and not cross:
            continue
        L.append('### %s — %s' % (pm['year'] or 'n.d.', pm['head']))
        L.append('')
        if pm['link']:
            L.append('Link: ' + pm['link'])
            L.append('')
        if cross:
            L.append('Also stated in this paper (filed under an earlier paper or another primary source): ' + '; '.join(
                '%s (%s)' % (c['pid'], ', '.join(i for i in c['ids'] + c['part'] if keys[i] == pk)) for c in cross) + '.')
            L.append('')
        for c in own:
            stmt = c.get('stmt') or clean_title(E[c['lead']]['title'])
            L.append('#### %s — %s' % (c['pid'], stmt))
            L.append('')
            ids = ', '.join(c['ids']) + ''.join(', %s (part)' % p for p in c['part'])
            L.append('IDs: %s' % ids)
            L.append('')
            for i in sorted(c['ids'], key=lambda x: (0 if x == c['lead'] else 1, id_sort_key(x))):
                e = E[i]
                L.append('##### %s  %s  (`catalog/%s`)' % (i, e['title'], e['src']))
                L.append('')
                inpaper = False
                for line in e['lines']:
                    if re.match(r'-\s*\w', line):
                        inpaper = bool(re.match(r'-\s*(Paper|Posed in)\b', line))
                    L.append(strip_publishers(line) if inpaper else line)
                L.append('')
            for p in c['part']:
                L.append('- %s (part): the source entry also covers other questions; its verbatim text is under %s.' % (p, primary_of[p]))
            if c['part']:
                L.append('')

    # ---- no-problem papers
    L.append('## 4. Papers checked with no open problems')
    L.append('')
    L.append('Rows of the per-source paper tables that list no entry (the cataloger read the paper, or its review, and found no explicitly stated open problem). Notes are the catalogers\'.')
    L.append('')
    by_ax, by_zbl, by_title = defaultdict(list), defaultdict(list), []
    for pk, cs in stated_in.items():
        if pk.startswith('arXiv:'):
            by_ax[pk[6:]] += cs
        z = re.search(r'\(zbMATH (\d{4}\.\d{5})\)', meta[pk]['head'])
        if z:
            by_zbl[z.group(1)] += cs
        t = re.search(r'"([^"]{8,})"|\*([^*]{8,})\*', meta[pk]['short'])
        if t:
            by_title.append((title_norm(tex_accents(t.group(1) or t.group(2))), cs))

    def see_also(fn, desc):
        text = ' '.join(desc)
        hits = []
        if fn.startswith('arxiv'):
            for a in re.findall(r'(\d{4}\.\d{4,5}|(?:math|math-ph)/\d{7})', text):
                hits += by_ax.get(a, [])
        elif fn.startswith('zb_'):
            for z in re.findall(r'\b(\d{4}\.\d{5})\b', text):
                hits += by_zbl.get(z, [])
        if not hits and not fn.startswith('arxiv'):
            base = desc[0] if fn == 'problem_lists.md' or len(desc) < 2 else desc[1]
            t = re.search(r'"([^"]{8,})"', base)
            t = title_norm(tex_accents(t.group(1) if t else re.split(r',', base)[0]))
            if len(t) >= 15:
                for pt, cs in by_title:
                    n = min(len(t), len(pt), 40)
                    if n >= 15 and t[:n] == pt[:n]:
                        hits += cs
        out = []
        for c in hits:
            if c['pid'] not in out:
                out.append(c['pid'])
        return out

    for fn, rows in paper_tables().items():
        if not rows:
            continue
        L.append('**`catalog/%s`** (%d papers):' % (fn, len(rows)))
        L.append('')
        for desc, ent in rows:
            note = '' if ent.strip() in ('-', '—', '0', 'none', '') else ' — ' + ent
            sa = see_also(fn, desc)
            if sa:
                note += ' — but other catalogs record problems from this paper: ' + ', '.join(sa)
            L.append('- ' + ' | '.join(desc) + note)
        L.append('')
    return '\n'.join(L) + '\n', merged, len(multi), len(papers_with)


def main():
    E = all_entries()
    E = OrderedDict((k, e) for k, e in E.items() if is_status_E(k, e))
    AX = arxiv_list()
    ZB = load_zbmath()
    keys, canon = paper_keys(E, AX)
    pmeta = {canon(k): v for k, v in C.PAPER_META.items()}
    meta = paper_meta(keys, E, AX, ZB, pmeta)
    for pk in set(C.PAPER_OVERRIDE.values()) | set(C.PAPER_ALIAS.values()):
        if canon(pk) not in meta:
            print('WARNING: unused paper key in curation:', pk)
    clusters, primary_of = build_problems(E, keys, meta, canon)
    deep = deep_statuses()
    za_path = os.path.join(CAT, 'zb_pre1988.md')
    nza = sum(1 for e in E.values() if e['src'] == 'zb_pre1988.md')
    if nza:
        za_note = 'included (%d ZA entries)' % nza
    else:
        za_note = os.environ.get('ZA_NOTE', 'the file had not appeared when this catalog was generated')
    if '--review' in sys.argv:
        for c in clusters:
            cat, st, _ = problem_status(c, E, deep)
            print('%s %s %-40s | %-8s | %s' % (c['pid'], c['year'], ','.join(c['ids'])[:40], cat, st[:150]))
        return
    if '--papers' in sys.argv:
        for pk in sorted(meta, key=lambda p: (meta[p]['year'] or 9999, p)):
            m = meta[pk]
            print('%s %-4s | %-55s | %s | %s' % (m['year'], m.get('ysrc'), pk[:55], ' '.join(m['entries']), m['short'][:150]))
        return
    text, merged, nmulti, npapers = render(E, keys, meta, clusters, primary_of, deep, za_note)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote', OUT)
    print('source entries:', len(E))
    print('distinct problems:', len(clusters))
    print('papers (or oral sources) with problems:', npapers)
    print('entries merged into multi-entry problems: %d (in %d problems)' % (merged, nmulti))
    print('zb_pre1988.md:', za_note)


if __name__ == '__main__':
    main()
