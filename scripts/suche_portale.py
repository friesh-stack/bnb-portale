#!/usr/bin/env python3
"""Suchmaschinen-Teil der Gästeportale: eigene Startseite je Sprache (/de/, /en/ …), Symbol, Vorschau, strukturierte Daten, Sitemap, robots.txt.
Wird am Ende von build.py aufgerufen.  `python scripts/suche_portale.py melden [slugs]` meldet die Adressen nach dem Hochladen über IndexNow."""
import re
import shutil
import sys
from pathlib import Path

import config
import suche

ROOT = Path(__file__).resolve().parent.parent
SCHLUESSEL = "4b9d2e7f10c84a63b5e1f07d92ac3e58"


def adressen(p):
    """{pfad: sprache} der Startseiten; die erste Sprache liegt auf der Hauptadresse"""
    if p["modus"] != "neu" or len(p["sprachen"]) < 2:
        return {}
    return {("" if i == 0 else s + "/"): s for i, s in enumerate(p["sprachen"])}


def anwenden(s, p, ziel, namen):
    dom, A = p["domain"], adressen(p)
    titel, links = {}, ""
    if A:
        links = '<p class="sprachlinks">' + " · ".join(f'<a href="/{a}" hreflang="{sp}" lang="{sp}" data-fest>{namen[sp]}</a>' for a, sp in A.items()) + "</p>"
        alle = s.sp
        for a, sp in A.items():
            if not a:
                continue
            s.sp = [sp]
            t = s.index()
            t = t.replace("<head>\n", '<head>\n<base href="/">\n', 1).replace(f'<link rel="canonical" href="https://{dom}/">', f'<link rel="canonical" href="https://{dom}/{a}">')
            t = re.sub(r'href="(?:index\.html)?#', f'href="/{a}#', t).replace('href="index.html"', f'href="/{a}"')
            t = re.sub(r'<div class="langs[^"]*"></div>', lambda m: '<div class="langs viele"><select class="lang-select" style="display:block" aria-label="Sprache / Language" onchange="location.href=this.value">' + "".join(f'<option value="/{b}"{" selected" if b == a else ""}>{namen[x]}</option>' for b, x in A.items()) + "</select></div>", t, count=1)
            (ziel / sp).mkdir(exist_ok=True)
            (ziel / sp / "index.html").write_text(t, encoding="utf-8")
            titel[a] = (f'{p["marke"]} – {s.wert(p["titel"], sp)}', s.wert(p["intro"], sp))
        s.sp = alle
        for f in [ziel / (a + "index.html") for a in A]:
            f.write_text(f.read_text(encoding="utf-8").replace("<footer class=\"fuss\">", "<footer class=\"fuss\">\n  " + links, 1), encoding="utf-8")
    spiel = p.get("spiel")
    if spiel and (ziel / spiel["datei"]).exists():
        titel[spiel["datei"]] = (f'{s.wert(spiel["titel"], p["sprachen"][0])} – {p["marke"]}', s.wert(spiel["text"], p["sprachen"][0]))
    fotos = s.fotos()
    G = [(sp, f"https://{dom}/{a}") for a, sp in A.items()]
    if G:
        G.append(("x-default", f"https://{dom}/" + ("en/" if "en/" in A else "")))
    for f in (ROOT / "assets" / "symbole").iterdir():
        shutil.copy(f, ziel / f.name)
    pf = suche.ergaenzen(str(ziel), dom, p["marke"], thema=s.wert(p["region"], p["sprachen"][0]), bild=fotos[0]["datei"] if fotos else "",
                         geschwister={a: G for a in A} if G else None, titel=titel, sitemap=True, schluessel=SCHLUESSEL)
    if p["modus"] == "bestand":  # die Startseite liegt nur im Ziel-Repo
        f = ziel / "sitemap.xml"
        f.write_text(f.read_text(encoding="utf-8").replace("<url>", f"<url><loc>https://{dom}/</loc></url>\n<url>", 1), encoding="utf-8")
    return pf


def main(argv):
    cfg = config.lade()
    for p in cfg["portale"]:
        f = ROOT / "dist" / p["repo"] / "sitemap.xml"
        if (not argv or p["slug"] in argv) and f.exists() and p.get("allinkl") == "dns":
            suche.melden(p["domain"], SCHLUESSEL, re.findall(r"<url><loc>(.*?)</loc>", f.read_text(encoding="utf-8")))


if __name__ == "__main__":
    main([a for a in sys.argv[1:] if a != "melden"])
