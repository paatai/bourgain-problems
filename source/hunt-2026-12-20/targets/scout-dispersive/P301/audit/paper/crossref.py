import json, urllib.parse, urllib.request
Q = [
 ("AM14","Semiclassical measures for the Schrödinger equation on the torus Anantharaman Macia"),
 ("BBZ13","Control for Schrödinger operators on 2-tori: rough potentials Bourgain Burq Zworski"),
 ("BD15","The proof of the l2 decoupling conjecture Bourgain Demeter Annals of Mathematics"),
 ("BDL24","Semi-classical observation suffices for observability: wave and Schrödinger equations Burq Dehman Le Rousseau"),
 ("BGSZ26","Trace and observability inequalities for Laplace eigenfunctions on the torus Burq Germain Sorella Zhu"),
 ("BM19","Long time dynamics of Schrödinger and wave equations on flat tori Berti Maspero"),
 ("Bo14","On the control problem for Schrödinger operators on tori Bourgain Geometric Aspects of Functional Analysis"),
 ("BZ12","Control for Schrödinger operators on tori Burq Zworski"),
 ("Ja90","Contrôle interne exact des vibrations d'une plaque rectangulaire Jaffard"),
]
for k,q in Q:
    url="https://api.crossref.org/works?rows=3&query.bibliographic="+urllib.parse.quote(q)
    req=urllib.request.Request(url,headers={"User-Agent":"reference-check/1.0"})
    try:
        d=json.load(urllib.request.urlopen(req,timeout=40))
    except Exception as e:
        print(k,"ERR",e); continue
    for it in d["message"]["items"][:3]:
        t=(it.get("title") or ["?"])[0]
        a=", ".join(x.get("family","?") for x in it.get("author",[]))
        yr=(it.get("issued",{}).get("date-parts") or [[None]])[0][0]
        print(k,"|",t[:95],"|",a[:60],"|",(it.get("container-title") or ["?"])[0][:60],"| vol",it.get("volume"),"no",it.get("issue"),"pp",it.get("page"),"art",it.get("article-number"),"|",yr,"|",it.get("DOI"))
    print()
