"""Holt die anonymen Zählerdaten (pai-zaehler) und schreibt die drei meistbesuchten
Unterseiten je Website-Gruppe nach content/top-seiten.json.
Gruppen: Lesezeichen (b2r-Seiten), BnB-Gästeportale, ostseebad-mönchgut.de."""
import json, re, sys, urllib.request, datetime, collections, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://pai-zaehler.friesh.workers.dev/daten?tage="
TAGE = int(sys.argv[1]) if len(sys.argv) > 1 else 30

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

def main():
    daten = holen(TAGE)
    gesamt = collections.Counter()
    for e in daten.get("tage") or []:
        g = gruppe(e.get("seite", ""))
        if g:
            gesamt[g] += int(e.get("a") or 0)
    summe = collections.defaultdict(collections.Counter)
    besucher = collections.defaultdict(collections.Counter)
    for e in daten.get("pfade") or []:
        host, pfad = (e.get("seite") or "").lower(), e.get("pfad") or "/"
        g = gruppe(host)
        if not g:
            continue
        # Lesezeichen ist eine Quelle (literatur-news), gespiegelt auf alle Länderseiten -> nach Pfad zusammenfassen
        key = ("*-b2r", pfad) if g == "lesezeichen" else (host, pfad)
        summe[g][key] += int(e.get("a") or 0)
        besucher[g][key] += int(e.get("b") or 0)
    ergebnis = {"stand": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "zeitraum_tage": TAGE,
                "hinweis": "a = Aufrufe, b = Besucher (anonym). Startseiten-Abschnitte erscheinen als /#abschnitt.", "gruppen": {}}
    for g in ("moenchgut", "lesezeichen", "bnb"):
        c = summe.get(g, collections.Counter())
        alle = [{"host": h, "pfad": p, "aufrufe": n, "besucher": besucher[g][(h, p)]} for (h, p), n in c.most_common()]
        unter = [x for x in alle if x["pfad"] not in ("/", "") and ("#" in x["pfad"] or not AUS.search(x["pfad"].lstrip("/")))]
        ergebnis["gruppen"][g] = {"aufrufe_gesamt": gesamt[g], "top3": unter[:3], "top10": unter[:10]}
    ziel = ROOT / "content" / "top-seiten.json"
    ziel.write_text(json.dumps(ergebnis, ensure_ascii=False, indent=1), encoding="utf-8")
    for g, v in ergebnis["gruppen"].items():
        print(g, v["aufrufe_gesamt"], [(x["host"], x["pfad"], x["aufrufe"]) for x in v["top3"]])

if __name__ == "__main__":
    main()
