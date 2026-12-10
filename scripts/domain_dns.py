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
kas = Kas(os.environ["KAS_LOGIN"].strip(), os.environ["KAS_PASSWORT"].strip())
if not anwenden:
    print("PROBELAUF – es wird nichts geändert.\n")
fehler = 0
for d in domains:
    print(d)
    try:
        dns_einrichten(kas, {"domain": d}, "friesh-stack", anwenden)
    except KasFehler as e:
        fehler += 1
        print(f"  ! {e}")
sys.exit(1 if fehler else 0)
