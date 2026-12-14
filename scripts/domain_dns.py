#!/usr/bin/env python3
"""DNS einer einzelnen Domain bei All-Inkl auf GitHub Pages richten – für Seiten außerhalb von portale.json.

Aufruf: python scripts/domain_dns.py eu-b2r.com              (Probelauf)
        python scripts/domain_dns.py eu-b2r.com --anwenden
"""
import os
import sys

from allinkl import Kas, KasFehler, dns_einrichten

argv = sys.argv[1:]
anwenden = "--anwenden" in argv
domains = [a.strip().lower() for a in argv if not a.startswith("--") and a.strip()]
if not domains:
    sys.exit("Bitte Domain angeben, z. B. eu-b2r.com")
# Zwei All-Inkl-Kundenkonten: erst das Hauptkonto, dann (falls hinterlegt) das zweite
konten = [("Konto 1", os.environ.get("KAS_LOGIN", ""), os.environ.get("KAS_PASSWORT", "")),
          ("Konto 2", os.environ.get("KAS2_LOGIN", ""), os.environ.get("KAS2_PASSWORT", ""))]
konten = [(n, l.strip(), pw.strip()) for n, l, pw in konten if l.strip() and pw.strip()]
if not anwenden:
    print("PROBELAUF – es wird nichts geändert.\n")
fehler = 0
for d in domains:
    print(d)
    for i, (name, login, pw) in enumerate(konten):
        try:
            dns_einrichten(Kas(login, pw), {"domain": d}, "friesh-stack", anwenden)
            print(f"  ({name})")
            break
        except KasFehler as e:
            if "zone_not_found" in str(e) and i < len(konten) - 1:
                print(f"  – nicht in {name}, versuche das nächste Konto")
                continue
            fehler += 1
            print(f"  ! {name}: {e}")
            break
sys.exit(1 if fehler else 0)
