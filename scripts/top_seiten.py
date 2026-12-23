"""Holt die anonymen Zählerdaten (pai-zaehler) und schreibt die drei meistbesuchten
Unterseiten je Website-Gruppe nach content/top-seiten.json.
Gruppen: Lesezeichen (b2r-Seiten), BnB-Gästeportale, ostseebad-mönchgut.de."""
import json, re, sys, urllib.request, datetime, collections, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://pai-zaehler.friesh.workers.dev/daten?tage="
TAGE = int(sys.argv[1]) if len(sys.argv) > 1 else 7

portale = json.load(open(ROOT / "portale.json", encoding="utf-8"))["portale"]
BNB = {p["domain"].lower() for p in portale if p.get("domain")}
MOENCHGUT = {"xn--ostseebad-mnchgut-9zb.de", "ostseebad-mönchgut.de", "ruegenwebdesign.de"}

def gruppe(host):
    h = host.lower().removeprefix("www.")
    if re.search(r"(^|[.-])b2r\.", h) or h.startswith("db2r."):
        return "lesezeichen"
    if h in MOENCHGUT:
        return "moenchgut"
    if h in BNB:
        return "bnb"
    return None

# Seiten, die nicht „ausgebaut“ werden sollen
AUS = re.compile(r"^/?$|impressum|datenschutz|rechtliches|agb|google[0-9a-f]+\.html|404|admin|zaehler", re.I)

def holen(tage):
    q = urllib.request.Request(API + str(tage), headers={"User-Agent": "Mozilla/5.0 (top-seiten; friesh-stack)", "Accept": "application/json"})
    with urllib.request.urlopen(q, timeout=60) as a:
        return json.load(a)

def eintraege(daten):
    """Liefert (host, pfad, aufrufe) – robust gegenüber dem genauen Format."""
    for liste_key in ("tage", "seiten", "pfade", "daten"):
        for e in daten.get(liste_key) or []:
            if not isinstance(e, dict):
                continue
            n = e.get("a", e.get("n", e.get("aufrufe", 0))) or 0
            host = e.get("seite") or e.get("host") or e.get("domain") or ""
            pfad = e.get("pfad") or e.get("p") or e.get("path")
            if pfad is None and "/" in host:
                host, _, rest = host.partition("/")
                pfad = "/" + rest
            if isinstance(e.get("pfade"), dict):          # {"/x.html": 12, ...}
                for p2, n2 in e["pfade"].items():
                    yield host, p2, n2
                continue
            yield host, pfad or "/", n

def main():
    daten = holen(TAGE)
    summe = collections.defaultdict(collections.Counter)
    for host, pfad, n in eintraege(daten):
        g = gruppe(host)
        if g:
            summe[g][(host.lower(), pfad)] += int(n or 0)
    ergebnis = {"stand": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"), "zeitraum_tage": TAGE, "gruppen": {}}
    for g in ("moenchgut", "lesezeichen", "bnb"):
        c = summe.get(g, collections.Counter())
        alle = [{"host": h, "pfad": p, "aufrufe": n} for (h, p), n in c.most_common()]
        unter = [x for x in alle if not AUS.search(x["pfad"].split("#")[0].lstrip("/")) or "#" in x["pfad"]]
        unter = [x for x in unter if x["pfad"] not in ("/", "")]
        ergebnis["gruppen"][g] = {"aufrufe_gesamt": sum(c.values()), "top3": unter[:3], "top10": unter[:10]}
    # kleine Formatprobe, damit man die Struktur nachvollziehen kann (nur Zählwerte, keine Personendaten)
    probe = {k: (v[:3] if isinstance(v, list) else v) for k, v in daten.items()}
    ergebnis["format_probe"] = probe
    ziel = ROOT / "content" / "top-seiten.json"
    ziel.write_text(json.dumps(ergebnis, ensure_ascii=False, indent=1), encoding="utf-8")
    for g, v in ergebnis["gruppen"].items():
        print(g, v["aufrufe_gesamt"], [(x["host"], x["pfad"], x["aufrufe"]) for x in v["top3"]])

if __name__ == "__main__":
    main()
