#!/usr/bin/env python3
"""Spiegelt die Literaturseite (friesh-stack/literatur-news, eu-b2r.com) auf die Länderseiten:
friesh-stack/db2r (db2r.de) und friesh-stack/uk-b2r (uk-b2r.com).

- legt das Repo db2r an, falls es fehlt, schaltet GitHub Pages ein und setzt die Domain db2r.de
- übernimmt alle Dateien außer CNAME und .github/ (eigener CNAME: db2r.de)
- die Seite erkennt den Domainnamen selbst und startet dann auf Deutsch mit Land Deutschland
Umgebung: GH_PAT
"""
import base64, os, re, sys, time
import github_deploy as gd

OWNER, QUELLE = "friesh-stack", "literatur-news"
ZIELE = [("db2r", "db2r.de"), ("uk-b2r", "uk-b2r.com"), ("us-b2r", "us-b2r.com"), ("at-b2r", "at-b2r.at"), ("dk-b2r", "dk-b2r.dk"), ("ch-b2r", "ch-b2r.ch"), ("se-b2r", "se-b2r.com")]
ZIEL, DOMAIN = ZIELE[0]
# Länder-Unterseiten, die es nur auf eu-b2r.com gibt (werden nicht gespiegelt)
NUR_EUROPA = ("it/", "fr/", "es/", "no/")


def _sitemap(txt):
    # Unterseiten, die hier nicht gespiegelt werden, nicht in die Sitemap aufnehmen (sonst 404 bei Google)
    txt = re.sub(r"<url>\s*<loc>https://eu-b2r\.com/(?:" + "|".join(NUR_EUROPA) + r")[^<]*</loc>.*?</url>\s*", "", txt, flags=re.S)
    # Hauptadressen auf db2r.de umstellen; hreflang-Verweise auf die Europa-Seite bleiben erhalten
    txt = txt.replace("<loc>https://eu-b2r.com/", "<loc>https://" + DOMAIN + "/")
    return txt


def _robots(txt):
    return txt.replace("https://eu-b2r.com/sitemap.xml", "https://" + DOMAIN + "/sitemap.xml")


UMSCHREIBEN = {"sitemap.xml": _sitemap, "robots.txt": _robots}


def landesseiten():
    """Seiten in der Sprache des Landes (literatur-news/scripts/statisch.py); braucht QUELLE_DIR"""
    d = os.environ.get("QUELLE_DIR", "")
    if not d:
        return {}
    sys.path.insert(0, os.path.join(d, "scripts"))
    import statisch
    return statisch.bauen(d, DOMAIN)


def main():
    gh = gd.GH(os.environ.get("GH_PAT", ""))
    p = {"repo": ZIEL, "domain": DOMAIN, "modus": "neu", "allinkl": "dns"}
    repo = gd.repo_sicherstellen(gh, OWNER, p, False)
    q = gh("GET", f"/repos/{OWNER}/{QUELLE}")
    qref = gh("GET", f"/repos/{OWNER}/{QUELLE}/git/ref/heads/{q['default_branch']}")["object"]["sha"]
    qbaum = gh("GET", f"/repos/{OWNER}/{QUELLE}/git/trees/{qref}?recursive=1")["tree"]
    quell = {e["path"]: e["sha"] for e in qbaum if e["type"] == "blob"
             and e["path"] != "CNAME" and not e["path"].startswith((".github/",) + NUR_EUROPA)}

    branch = repo["default_branch"]
    zref = gh("GET", f"/repos/{OWNER}/{ZIEL}/git/ref/heads/{branch}")["object"]["sha"]
    zbaum_sha = gh("GET", f"/repos/{OWNER}/{ZIEL}/git/commits/{zref}")["tree"]["sha"]
    vorhanden = {e["path"]: e["sha"] for e in gh("GET", f"/repos/{OWNER}/{ZIEL}/git/trees/{zbaum_sha}?recursive=1")["tree"]
                 if e["type"] == "blob"}

    fertig = landesseiten()
    eintraege = []
    for pfad, sha in sorted(quell.items()):
        blob = None
        if pfad in UMSCHREIBEN or pfad in fertig:
            if pfad in fertig:
                neu_txt = fertig[pfad].encode("utf-8")
            else:
                blob = gh("GET", f"/repos/{OWNER}/{QUELLE}/git/blobs/{sha}")
                roh = base64.b64decode(blob["content"]).decode("utf-8")
                neu_txt = UMSCHREIBEN[pfad](roh).encode("utf-8")
            if vorhanden.get(pfad) == gd.blob_sha(neu_txt):
                continue
            neu = gh("POST", f"/repos/{OWNER}/{ZIEL}/git/blobs", {"content": base64.b64encode(neu_txt).decode(), "encoding": "base64"})
            eintraege.append({"path": pfad, "mode": "100644", "type": "blob", "sha": neu["sha"]})
            continue
        if vorhanden.get(pfad) == sha:
            continue
        blob = gh("GET", f"/repos/{OWNER}/{QUELLE}/git/blobs/{sha}")
        neu = gh("POST", f"/repos/{OWNER}/{ZIEL}/git/blobs", {"content": blob["content"].replace("\n", ""), "encoding": "base64"})
        eintraege.append({"path": pfad, "mode": "100644", "type": "blob", "sha": neu["sha"]})
    cname = (DOMAIN + "\n").encode()
    if vorhanden.get("CNAME") != gd.blob_sha(cname):
        neu = gh("POST", f"/repos/{OWNER}/{ZIEL}/git/blobs", {"content": base64.b64encode(cname).decode(), "encoding": "base64"})
        eintraege.append({"path": "CNAME", "mode": "100644", "type": "blob", "sha": neu["sha"]})
    # Dateien, die es in der Quelle nicht mehr gibt, entfernen (README und CNAME bleiben)
    # (die Länder-Unterseiten it/ fr/ es/ no/ gibt es nur auf eu-b2r.com)
    for pfad in vorhanden:
        if pfad not in quell and pfad not in ("CNAME", "README.md"):
            eintraege.append({"path": pfad, "mode": "100644", "type": "blob", "sha": None})

    if eintraege:
        tree = gh("POST", f"/repos/{OWNER}/{ZIEL}/git/trees", {"base_tree": zbaum_sha, "tree": eintraege})
        commit = gh("POST", f"/repos/{OWNER}/{ZIEL}/git/commits",
                    {"message": f"auto: Spiegel von {QUELLE} ({qref[:7]})", "tree": tree["sha"], "parents": [zref]})
        gh("PATCH", f"/repos/{OWNER}/{ZIEL}/git/refs/heads/{branch}", {"sha": commit["sha"]})
        print(f"✓ {len(eintraege)} Dateien übernommen, Commit {commit['sha'][:7]}")
    else:
        print("= keine Änderungen")
    gd.pages_einschalten(gh, OWNER, p, gh("GET", f"/repos/{OWNER}/{ZIEL}"), False)
    pg = gh("GET", f"/repos/{OWNER}/{ZIEL}/pages", ok404=True) or {}
    print(f"Pages: {pg.get('html_url','–')} · Domain {pg.get('cname','–')} · HTTPS erzwungen {pg.get('https_enforced')}")


if __name__ == "__main__":
    fehler = 0
    for ZIEL, DOMAIN in ZIELE:
        print(f"== {DOMAIN}")
        try:
            main()
        except Exception as e:
            fehler += 1
            print(f"! {DOMAIN}: {e}")
    sys.exit(1 if fehler else 0)
