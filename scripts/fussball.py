#!/usr/bin/env python3
"""Fußball je Portal: Tabelle der 1. Liga und Spiele des Wochenendes (Fr–So).

Quellen (alle frei):
  - OpenLigaDB (Deutschland, ohne Schlüssel, vollständige Tabelle, Ergebnisse sofort)
  - football-data.org (Frankreich, Spanien, Italien, Portugal; Secret FOOTBALL_DATA_KEY;
    vollständige Tabelle, Ergebnisse leicht verzögert)
  - TheSportsDB, freier Schlüssel (übrige Länder und Ausweichquelle): nur die ersten 5 der Tabelle

Schreibt content/fussball/<repo>.json und lädt die Datei als fussball.json direkt in das
Portal-Repo (und bei Rügen zusätzlich nach ostseebad-moenchgut).
Aufruf: python scripts/fussball.py [slug ...]
"""
import base64, datetime as dt, json, os, sys, time, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "bnb-portale-fussball/1.0 (+https://github.com/friesh-stack/bnb-portale)"
FD_KEY = os.environ.get("FOOTBALL_DATA_KEY", "").strip()
JETZT = dt.datetime.now(dt.timezone.utc)
SAISON = JETZT.year if JETZT.month >= 7 else JETZT.year - 1      # Herbst–Frühjahr-Ligen
SAISON_TSDB = f"{SAISON}-{SAISON + 1}"
SAISON_NORD = str(JETZT.year)                                        # Kalenderjahr-Ligen (Skandinavien)

# Liga je Portal: (Anzeige-Name, Quelle, Kennung, TheSportsDB-ID, Saison-Art)
LIGA = {
    "ostsee": ("Bundesliga", "oldb", "bl1", "4331", "w"), "hamburg": ("Bundesliga", "oldb", "bl1", "4331", "w"),
    "muenchen": ("Bundesliga", "oldb", "bl1", "4331", "w"),
    "france": ("Ligue 1", "fd", "FL1", "4334", "w"), "espana": ("LaLiga", "fd", "PD", "4335", "w"),
    "italia": ("Serie A", "fd", "SA", "4332", "w"), "portugal": ("Liga Portugal", "fd", "PPL", "4344", "w"),
    "danmark": ("Superligaen", "tsdb", "", "4340", "w"), "sverige": ("Allsvenskan", "tsdb", "", "4347", "n"),
    "norge": ("Eliteserien", "tsdb", "", "4358", "n"), "suomi": ("Veikkausliiga", "tsdb", "", "4636", "n"),
    "oesterreich": ("Bundesliga Österreich", "tsdb", "", "4621", "w"), "schweiz": ("Super League", "tsdb", "", "4675", "w"),
    "griechenland": ("Super League Greece", "tsdb", "", "4336", "w"), "ungarn": ("NB I", "tsdb", "", "4690", "w"),
}


def hole(url, kopf=None, versuche=3):
    for v in range(versuche):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, **(kopf or {})})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429 and v < versuche - 1:
                time.sleep(65); continue
            raise
        except Exception:
            if v == versuche - 1:
                raise
            time.sleep(10)


def wochenende():
    """Fr 00:00 bis So 23:59 (Berliner Zeit grob, UTC+1) des laufenden bzw. letzten Wochenendes."""
    heute = (JETZT + dt.timedelta(hours=1)).date()
    wt = heute.weekday()  # Mo=0
    fr = heute - dt.timedelta(days=(wt - 4) % 7)
    if wt < 4 and (heute - fr).days > 6:
        fr -= dt.timedelta(days=7)
    return fr, fr + dt.timedelta(days=2)


def oldb(c):
    t = hole(f"https://api.openligadb.de/getbltable/{c}/{SAISON}")
    tab = [[i + 1, x["teamName"], x["matches"], x["goalDiff"], x["points"]] for i, x in enumerate(t)]
    fr, so = wochenende()
    sp = []
    for m in hole(f"https://api.openligadb.de/getmatchdata/{c}/{SAISON}"):
        d = dt.datetime.fromisoformat(m["matchDateTimeUTC"].replace("Z", "+00:00"))
        if not (fr <= (d + dt.timedelta(hours=1)).date() <= so):
            continue
        end = next((r for r in m.get("matchResults") or [] if r.get("resultTypeID") == 2), None)
        tor = (m.get("goals") or [])[-1:] or [None]
        if m.get("matchIsFinished") and end:
            s, st = [end["pointsTeam1"], end["pointsTeam2"]], "FT"
        elif d <= JETZT:
            s, st = [tor[0]["scoreTeam1"], tor[0]["scoreTeam2"]] if tor[0] else [0, 0], "LIVE"
        else:
            s, st = None, "SCHED"
        sp.append({"t": m["matchDateTimeUTC"], "h": m["team1"]["teamName"], "a": m["team2"]["teamName"], "s": s, "st": st})
    return tab, sp, True, "OpenLigaDB"


def fd(c):
    k = {"X-Auth-Token": FD_KEY}
    st = hole(f"https://api.football-data.org/v4/competitions/{c}/standings", k)
    tot = next((s for s in st.get("standings", []) if s.get("type") == "TOTAL"), {"table": []})
    tab = [[r["position"], r["team"].get("shortName") or r["team"]["name"], r["playedGames"], r["goalDifference"], r["points"]] for r in tot["table"]]
    fr, so = wochenende()
    ms = hole(f"https://api.football-data.org/v4/competitions/{c}/matches?dateFrom={fr}&dateTo={so}", k)
    sp = []
    for m in ms.get("matches", []):
        ft = m.get("score", {}).get("fullTime", {})
        stt = {"FINISHED": "FT", "IN_PLAY": "LIVE", "PAUSED": "LIVE"}.get(m.get("status"), "SCHED")
        sp.append({"t": m["utcDate"], "h": m["homeTeam"].get("shortName") or m["homeTeam"]["name"],
                   "a": m["awayTeam"].get("shortName") or m["awayTeam"]["name"],
                   "s": [ft.get("home"), ft.get("away")] if stt != "SCHED" and ft.get("home") is not None else None, "st": stt})
    time.sleep(7)  # freier Zugang: 10 Abrufe pro Minute
    return tab, sp, True, "football-data.org"


def tsdb(i, art):
    s = SAISON_NORD if art == "n" else SAISON_TSDB
    t = hole(f"https://www.thesportsdb.com/api/v1/json/123/lookuptable.php?l={i}&s={s}")
    tab = [[int(r["intRank"]), r["strTeam"], int(r["intPlayed"] or 0), int(r["intGoalDifference"] or 0), int(r["intPoints"] or 0)]
           for r in (t.get("table") or [])]
    time.sleep(3)
    return tab, [], False, "TheSportsDB"


def laden(slug):
    name, q, c, i, art = LIGA[slug]
    if q == "oldb":
        try:
            return name, *oldb(c)
        except Exception as e:
            print("   OpenLigaDB-Fehler:", e)
    if q == "fd" and FD_KEY:
        try:
            return name, *fd(c)
        except Exception as e:
            print("   football-data.org-Fehler:", e)
    return name, *tsdb(i, art)


def hochladen(gh_token, repo, daten):
    """Einzelne Datei fussball.json über die Contents-API ins Portal-Repo schreiben."""
    api = f"https://api.github.com/repos/friesh-stack/{repo}/contents/fussball.json"
    kopf = {"Authorization": f"Bearer {gh_token}", "Accept": "application/vnd.github+json", "User-Agent": UA}
    sha = None
    try:
        with urllib.request.urlopen(urllib.request.Request(api, headers=kopf), timeout=30) as r:
            alt = json.load(r); sha = alt["sha"]
            if base64.b64decode(alt["content"]) == daten:
                print(f"   = {repo} unverändert"); return
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    body = {"message": f"auto: Fußball {JETZT:%Y-%m-%d %H:%M}", "content": base64.b64encode(daten).decode()}
    if sha:
        body["sha"] = sha
    req = urllib.request.Request(api, method="PUT", data=json.dumps(body).encode(), headers={**kopf, "Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=60).read()
    print(f"   ↑ {repo}/fussball.json")


def main(argv):
    cfg = json.loads((ROOT / "portale.json").read_text(encoding="utf-8"))
    nur = set(argv)
    ziel = ROOT / "content" / "fussball"; ziel.mkdir(parents=True, exist_ok=True)
    tok = os.environ.get("GH_PAT", "")
    for p in cfg["portale"]:
        if not p.get("spiel") or p["slug"] not in LIGA or (nur and p["slug"] not in nur):
            continue
        try:
            name, tab, sp, voll, quelle = laden(p["slug"])
        except Exception as e:
            print(f"{p['slug']}: Fehler {e} – alte Datei bleibt"); continue
        d = {"stand": JETZT.strftime("%Y-%m-%dT%H:%M:%SZ"), "liga": name, "quelle": quelle, "voll": voll, "tabelle": tab, "spiele": sp}
        roh = json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()
        (ziel / f"{p['repo']}.json").write_bytes(roh)
        print(f"{p['slug']}: {name} · {len(tab)} Plätze · {len(sp)} Spiele · {quelle} · 1. {tab[0][1] if tab else '–'}")
        if tok:
            for repo in [p["repo"]] + (["ostseebad-moenchgut"] if p["slug"] == "ostsee" else []):
                try:
                    hochladen(tok, repo, roh)
                except Exception as e:
                    print("   Upload-Fehler", repo, e)


if __name__ == "__main__":
    main(sys.argv[1:])
