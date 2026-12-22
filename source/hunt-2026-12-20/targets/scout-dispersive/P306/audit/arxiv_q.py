# Helper for the literature part of the audit: arXiv API listing. Usage: arxiv_q.py "query" [max]
import sys, re, html, time, urllib.parse, urllib.request
def run(q, n=40):
    u = "https://export.arxiv.org/api/query?search_query=" + urllib.parse.quote(q) + "&start=0&max_results=%d&sortBy=submittedDate&sortOrder=descending" % n
    d = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode()
    print("### %s  total=%s" % (q, re.findall(r"totalResults>(\d+)", d)))
    for e in re.findall(r"<entry>(.*?)</entry>", d, re.S):
        i = re.search(r"<id>(.*?)</id>", e).group(1).split("/")[-1]
        t = " ".join(html.unescape(re.search(r"<title>(.*?)</title>", e, re.S).group(1)).split())
        p = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        a = ", ".join(re.findall(r"<name>(.*?)</name>", e))
        print(p, i, "|", t, "|", a[:110])
args = sys.argv[1:]
for a in args:
    q, _, n = a.partition("@@")
    try:
        run(q, int(n) if n else 40)
    except Exception as ex:
        print("ERR", a, ex)
    time.sleep(3)
