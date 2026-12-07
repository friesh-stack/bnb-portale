import re,sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
i=s.index('id="lSoGehts"'); j=s.index('<div style="text-align:center;margin-top:28px">',i)
blk=s[i:j]
m=re.search(r'unter <b>(ihr-name\.[^<]+)</b> online – und erscheint mit Preis auf der Karte ([^<.]+)\.',blk)
adr,karte=(m.group(1),m.group(2)) if m else ("ihr-name.eu-bnb.com","des Portals")
neu=f'''id="lSoGehts">
      <div class="wrap">
        <div class="eyebrow">So einfach geht's</div>
        <h2>In 10 Minuten zur fertigen Website – die KI erklärt jeden Schritt</h2><p class="lead" style="margin-top:-6px">Sie müssen nichts vorbereiten und nichts von Technik verstehen. Wir geben das Format vor, Sie sehen vorher, wie Ihre Seite aussehen wird – und liefern nur Ihre Inhalte, so wie es Ihnen am liebsten ist.</p>
        <div class="how how4">
          <div class="hw"><div class="num">1</div><div class="ic">🖼️</div><h3>Format ansehen</h3><p>Sie sehen sofort, wie Ihre Seite aufgebaut ist: Fotos, Beschreibung, Umgebung, Preise, Belegung und Anfrageformular. <a href="#lBeispiele" onclick="go('#lBeispiele');return false">Beispiel ansehen ›</a></p></div>
          <div class="hw"><div class="num">2</div><div class="ic">📷</div><h3>Fotos oder Screenshots hochladen</h3><p>Fotos aus Ihrer Handy-Galerie – die KI erkennt Schlafzimmer, Bad oder Terrasse und schreibt Bildunterschriften. Haben Sie schon einen Eintrag woanders, reichen Screenshots davon: Texte und Preise liest die KI selbst aus.</p></div>
          <div class="hw"><div class="num">3</div><div class="ic">🎤</div><h3>Erzählen oder eintippen</h3><p>Sagen Sie dem Sprachassistenten, was Ihre Wohnung ausmacht – oder tippen Sie den Text ein. Die KI fragt nach, was noch fehlt (Personen, Hund, Saisonpreise) und bringt alles ins vorgegebene Format.</p></div>
          <div class="hw"><div class="num">4</div><div class="ic">🌐</div><h3>Prüfen und online gehen</h3><p>Sie sehen die fertige Vorschau und ändern, was Sie möchten. Dann geht Ihre Seite unter <b>{adr}</b> oder Ihrer eigenen Domain online – 14 Tage gratis, mit Preis auf der Karte {karte}.</p></div>
        </div>
        '''
s=s[:i]+neu+s[j:]
if '.how4{' not in s:
    s=s.replace('</style>','.how.how4{grid-template-columns:repeat(4,1fr)}@media(max-width:900px){.how.how4{grid-template-columns:1fr 1fr}}@media(max-width:560px){.how.how4{grid-template-columns:1fr}}</style>',1)
open(f,'w',encoding='utf-8').write(s); print(f,adr,'|',karte)
