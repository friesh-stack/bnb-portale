#!/usr/bin/env python3
"""Prüft alle GitHub-Pages-Seiten von friesh-stack mit eigener Domain auf „Enforce HTTPS“.
Aufruf: python scripts/https_check.py            (nur prüfen)
        python scripts/https_check.py --erzwingen (wo möglich einschalten)"""
import json, os, sys, urllib.request, urllib.error

def gh(m, p, d=None):
    r = urllib.request.Request("https://api.github.com" + p, method=m, data=json.dumps(d).encode() if d else None,
        headers={"Authorization": "Bearer " + os.environ["GH_PAT"], "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b"{}")
    except urllib.error.HTTPError as e:
        return {"_fehler": e.code, "_text": e.read().decode()[:200]}

erzwingen = "--erzwingen" in sys.argv
neu = [a for a in sys.argv[1:] if not a.startswith("-")]
google = ([a.split("=",1)[1] for a in sys.argv[1:] if a.startswith("--google=")] or [""])[0]
weg = [a[1:] for a in sys.argv[1:] if a.startswith("-") and not a.startswith("--")]  # -repo = Domain entfernen  # Repos, deren Zertifikat neu angefordert wird
import time
repos, seite = [], 1
while True:
    r = gh("GET", f"/user/repos?per_page=100&page={seite}&affiliation=owner")
    if not r: break
    repos += r; seite += 1
zeilen = []
for r in sorted(repos, key=lambda x: x["name"].lower()):
    if not r.get("has_pages"): continue
    p = gh("GET", f"/repos/{r['full_name']}/pages")
    if not p.get("cname"): continue
    if r["name"] in weg:
        x = gh("PUT", f"/repos/{r['full_name']}/pages", {"cname": None})
        print("✂ Domain entfernt:", p["cname"], "aus", r["name"], "" if "_fehler" not in x else x); continue
    if r["name"] in neu:
        cn = p["cname"]; gh("PUT", f"/repos/{r['full_name']}/pages", {"cname": None}); time.sleep(5)
        gh("PUT", f"/repos/{r['full_name']}/pages", {"cname": cn}); time.sleep(3)
        p = gh("GET", f"/repos/{r['full_name']}/pages"); print("↻ Zertifikat neu angefordert:", cn)
    if google:  # Google-Search-Console-Datei ins Pages-Verzeichnis legen
        import base64
        src = p.get("source") or {}; br = src.get("branch") or r.get("default_branch"); pfad = (src.get("path") or "/").strip("/")
        ziel = (pfad + "/" if pfad else "") + google
        da = gh("GET", f"/repos/{r['full_name']}/contents/{ziel}?ref={br}")
        if "_fehler" in da:
            x = gh("PUT", f"/repos/{r['full_name']}/contents/{ziel}", {"message": "Google Search Console: Bestätigungsdatei", "branch": br,
                   "content": base64.b64encode(f"google-site-verification: {google}".encode()).decode()})
            print("🔎", p["cname"], "→", ziel, "angelegt" if "_fehler" not in x else f"FEHLER {x}")
        else: print("🔎", p["cname"], "→ schon vorhanden")
    cert = (p.get("https_certificate") or {}).get("state", "–")
    ok = p.get("https_enforced")
    st = "✅ an" if ok else "❌ aus"
    if not ok and erzwingen:
        x = gh("PUT", f"/repos/{r['full_name']}/pages", {"cname": p["cname"], "https_enforced": True})
        st = "✅ jetzt eingeschaltet" if "_fehler" not in x else f"❌ geht noch nicht ({x['_text'][:80]})"
    b = gh("GET", f"/repos/{r['full_name']}/pages/builds/latest")
    bs = (b.get("status","–") + " " + (b.get("created_at","") or "")[:16] + (" " + str((b.get("error") or {}).get("message") or "") if (b.get("error") or {}).get("message") else ""))
    zeilen.append(f"| {p['cname']} | {r['name']} | {cert} | {st} | {bs} |")
print("| Domain | Repo | Zertifikat | Enforce HTTPS | Letzter Build |\n|---|---|---|---|---|\n" + "\n".join(zeilen))
