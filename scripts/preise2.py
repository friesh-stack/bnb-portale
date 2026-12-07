#!/usr/bin/env python3
"""Neue Vermieter-Preise (Dez 2026):
 Variante 1 „KI-Website“: 9,99 €/Monat oder 99 €/Jahr, 14 Tage gratis, in 10 Minuten mit KI erstellt
 Variante 2 „Website + Belegungsplan“: 19,99 €/Monat oder 199 €/Jahr, 14 Tage gratis, alle Extras inklusive
 Buchungsservice und Vollservice bleiben.
Aufruf: preise2.py nordsee|ruegen <datei>"""
import re,sys
art,f=sys.argv[1],sys.argv[2]
s=open(f,encoding='utf-8').read(); n0=s
nord = art=="nordsee"
host = "nordseebnb.de" if nord else "ostseebad-mönchgut.de"
unter = ("Ihre Unterseite auf syltbnb.de, amrumbnb.de, foehrbnb.de oder wangeroogebnb.de – alle anderen Orte unter nordseebnb.de" if nord
         else "Ihre Unterseite auf ostseebad-mönchgut.de – oder Ihre eigene Domain")
fehl=[]
def R(a,b,cnt=1,muss=True):
    global s
    if a not in s:
        if muss: fehl.append(a[:70])
        return
    s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
def RX(p,b,muss=True,flags=re.S):
    global s
    s2,k=re.subn(p,lambda m:b,s,flags=flags)
    if k==0 and muss: fehl.append(p[:70])
    s=s2
V1="KI-Website"; V2="Website + Belegungsplan"
# 1) Pakete
RX(r'\{ id:"portal",.*?\] \},\s*\{ id:"website",.*?\] \},',
 '{ id:"portal",  name:"'+V1+'", provision:"0 %", grundgebuehr:"9,99 €", einheit:"pro Monat · oder 99 € im Jahr",\n'
 '    leistungen:["In 10 Minuten fertig – die KI erklärt jeden Schritt","Fotos oder Screenshots hochladen, Text per Sprachassistent erzählen oder eintippen – wir geben das Format vor","Website mit Fotos, Beschreibung, Saisonpreisen, Karte und Anfrageformular","Eintrag im Portal mit Ihrem Punkt auf der Karte","Anfragen per E-Mail oder WhatsApp","Impressum, Datenschutz und AGB inklusive"] },\n'
 '  { id:"website", name:"'+V2+'", provision:"0 %", grundgebuehr:"19,99 €", einheit:"pro Monat · oder 199 € im Jahr", top:true,\n'
 '    leistungen:["Alles aus der KI-Website","Belegungsplan mit freien Terminen und Tagespreisen","Sprachassistent beantwortet Gästefragen rund um die Uhr","Alle Extras inklusive: automatische Anfrage-Bearbeitung, Kurkarte, Anzahlungs-Erinnerung, Begrüßungs- und Dankesnachricht","'+unter+'","Änderungen an Preisen und Fotos inklusive"] },')
R('"Alles aus Inselseite + Portal"','"Alles aus Website + Belegungsplan"',muss=False)
R('"Alles aus Website + Portal"','"Alles aus Website + Belegungsplan"',muss=False)
R('lead="Alles aus „Website + Portal“','lead="Alles aus „Website + Belegungsplan“')
# Zusatzoptionen nur noch bei Buchungs-/Vollservice (Variante 2 hat alle Extras inklusive)
R('+(P.id!=="portal"?pkErweiterung(l):"")+','+(P.id!=="portal"&&P.id!=="website"?pkErweiterung(l):"")+')
# 2) FAQ
RX(r'\["Was kostet mich das\?","[^"]*"\]',
 '["Was kostet mich das?","Zwei Varianten, beide 14 Tage gratis zum Testen und immer 0 % Provision: Die KI-Website – in 10 Minuten mit der KI erstellt – kostet 9,99 € im Monat oder 99 € im Jahr. Website + Belegungsplan mit allen Extras kostet 19,99 € im Monat oder 199 € im Jahr. Der Buchungsservice hat eine feste Gebühr nach Absprache."]')
RX(r'(Kann ich das erst einmal ausprobieren\?","Ja\. )Portal-Eintrag und (?:Website|Inselseite) \+ Portal können Sie 14 Tage gratis testen\.',
 r'BEIDE')
s=s.replace('Kann ich das erst einmal ausprobieren?","BEIDE','Kann ich das erst einmal ausprobieren?","Ja. Beide Varianten – KI-Website und Website + Belegungsplan – können Sie 14 Tage gratis testen.')
R('Preis: 19 € im Monat."]','Preis: ab 9,99 € im Monat."]',muss=False)
# 3) Insel-/Preisbox und Werbekarte
R('<div class="islprice"><div><b>19 €</b><small>pro Monat</small></div>','<div class="islprice"><div><b>9,99 €</b><small>pro Monat · Variante 1</small></div>',muss=False)
R('eigene Unterseite für 19 € im Monat.','eigene Website ab 9,99 € im Monat.',muss=False)
# 4) AGB
RX(r'<p><b>2\. Leistungen\.</b> Portal-Eintrag, (?:Inselseite|Website) \+ Portal,? (?:und )?','<p><b>2. Leistungen.</b> KI-Website, Website + Belegungsplan, ')
RX(r'<p><b>3\. Testphase\.</b> Portal-Eintrag und (?:Inselseite|Website) \+ Portal können','<p><b>3. Testphase.</b> KI-Website und Website + Belegungsplan können')
RX(r'<p><b>4\. Preise\.</b> Portal-Eintrag: 99 € im ersten Jahr, danach 20 € pro Jahr \(ohne Zusatzoptionen\)\. (?:Inselseite|Website) \+ Portal: 19 € pro Monat; Zusatzoptionen nach Vereinbarung\.',
 '<p><b>4. Preise.</b> KI-Website: 9,99 € pro Monat oder 99 € pro Jahr. Website + Belegungsplan: 19,99 € pro Monat oder 199 € pro Jahr, alle Extras inklusive.')
# 5) Wissen des Sprachassistenten
RX(r'- Portal-Eintrag: 0 % Provision; 99 € im ersten Jahr, danach 20 € pro Jahr; ohne Zusatzoptionen\.[^\n]*?eigene Objektnummer\.',
 '- KI-Website (Variante 1): 0 % Provision; 9,99 € pro Monat oder 99 € pro Jahr; 14 Tage gratis. In 10 Minuten mit der KI erstellt – die KI erklärt jeden Schritt; Fotos oder Screenshots hochladen, Text per Sprachassistent erzählen oder eintippen, das Format geben wir vor. Website mit Fotos, Beschreibung, Saisonpreisen, Karte, Anfrageformular, Portal-Eintrag mit Kartenpunkt.')
RX(r'- Website \+ Portal \(am beliebtesten\): 0 % Provision; 19 € pro Monat; Zusatzoptionen dazubuchbar\.',
 '- Website + Belegungsplan (Variante 2, am beliebtesten): 0 % Provision; 19,99 € pro Monat oder 199 € pro Jahr; 14 Tage gratis; Belegungsplan und alle Extras inklusive (automatische Anfrage-Bearbeitung, Kurkarte, Anzahlungs-Erinnerung, Begrüßungs- und Dankesnachricht).')
s=re.sub(r'(- INSELSEITE \(Website als Unterseite\)): 19 € pro Monat, 0 % Provision, Zusatzoptionen dazubuchbar\.',
         r'\1: KI-Website 9,99 € pro Monat oder 99 € pro Jahr, mit Belegungsplan und allen Extras 19,99 € pro Monat oder 199 € pro Jahr, 0 % Provision.',s)
RX(r' Der reine Portal-Eintrag \(ohne Zusatzoptionen\) kostet 99 € im ersten Jahr, danach 20 € pro Jahr\.','',muss=False)
RX(r'- Preise: Portal-Eintrag 99 € im ersten Jahr, danach 20 € pro Jahr \(ohne Zusatzoptionen\); Website \+ Portal 19 € pro Monat, Zusatzoptionen dazubuchbar; Buchungsservice auf Anfrage\.',
 '- Preise: KI-Website 9,99 € pro Monat oder 99 € pro Jahr; Website + Belegungsplan 19,99 € pro Monat oder 199 € pro Jahr (alle Extras inklusive); beide 14 Tage gratis; Buchungsservice auf Anfrage.',muss=False)
R('Gratis-Test: Portal-Eintrag und Website + Portal 14 Tage gratis','Gratis-Test: KI-Website und Website + Belegungsplan 14 Tage gratis')
# FAQ-Text Nordsee „Ihre Website als Unterseite …“ (alt) vorsorglich
# 6) So geht's: 10 Minuten mit KI
R("<h2>In drei Schritten zur fertigen Website</h2>","<h2>In 10 Minuten zur fertigen Website – die KI erklärt jeden Schritt</h2><p class=\"lead\" style=\"margin-top:-6px\">Sie müssen nichts vorbereiten und nichts von Technik verstehen: Die KI fragt Sie der Reihe nach – Sie antworten per Sprache oder Text, und Ihre Website entsteht dabei vor Ihren Augen.</p>")
R('<h2>Wählen Sie, was zu Ihnen passt</h2>','<h2>Zwei Varianten – beide 14 Tage gratis</h2><p class="lead" style="text-align:center;margin:-4px auto 14px;max-width:720px"><b>KI-Website</b> für 9,99 € im Monat (99 € im Jahr) oder <b>Website + Belegungsplan</b> mit allen Extras für 19,99 € im Monat (199 € im Jahr). Dazu auf Wunsch unser Buchungsservice.</p>')
open(f,'w',encoding='utf-8').write(s)
rest=[re.sub(r'\s+',' ',s[max(0,m.start()-60):m.end()+60]) for m in re.finditer(r'(?<![\d,])19 €|99 € im (?:1\.|ersten)|20 € pro Jahr|Inselseite \+ Portal|Website \+ Portal|Zusatzoptionen dazubuchbar',re.sub(r'data:[^"\')]{200,}','D',s))]
print(f, 'geändert' if s!=n0 else 'UNVERÄNDERT', '| nicht gefunden:',fehl, '| Rest:',len(rest))
for r in rest[:12]: print('   ',r)
