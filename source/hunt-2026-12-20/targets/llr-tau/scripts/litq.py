# Read-only full-text query over the local arXiv metadata index built by the literature helpers.
# usage: python3 litq.py [--n=40] [--since=2010-01-01] [--abs] "fts5 query" ...
import sqlite3,sys
DB='/agent/repos/bourgain-problems/source/hunt-2026-12-20/lit/refs/X2/oai/fts.db'
lim=40; since=None; ab=False; qs=[]
for a in sys.argv[1:]:
    if a.startswith('--n='): lim=int(a[4:])
    elif a.startswith('--since='): since=a[8:]
    elif a=='--abs': ab=True
    else: qs.append(a)
c=sqlite3.connect(f'file:{DB}?mode=ro',uri=True)
if '--range' in sys.argv: pass
for s in qs:
    sql='select id,created,title,authors,jref,abstract from p where p match ?'+(' and created>=?' if since else '')+' order by created desc limit ?'
    rows=list(c.execute(sql,[s]+([since] if since else [])+[lim]))
    print('##',s,len(rows))
    for r in rows:
        print(f"{r[0]} {r[1]} {' '.join(r[2].split())} | {(r[3] or '')[:80]} | {r[4] or ''}")
        if ab: print('     ',' '.join((r[5] or '').split())[:1200])
