#!/usr/bin/env python3
"""Eigene Inhalte für die vier Inselseiten (Sylt, Amrum, Föhr, Wangerooge). Schreibt die index.html in den Nachbar-Repos um.
Aufruf: python3 inseln.py [Ordner mit den Repos]. Kann beliebig oft laufen. Texte: content/inseln.json"""
import json,re,os,sys,html
H=os.path.dirname(os.path.abspath(__file__));B=sys.argv[1] if len(sys.argv)>1 else os.path.abspath(H+'/../..')
D=json.load(open(H+'/../content/inseln.json',encoding='utf-8'));e=lambda s:html.escape(s,quote=True)
CSS='''<style id="insel">.gs{display:grid;grid-template-columns:1fr 1fr;gap:26px 40px;align-items:center;margin:34px 0}.gs figure{margin:0}.gs figcaption{font-size:.84rem;color:var(--muted);margin-top:6px}.gs img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:18px;box-shadow:var(--shadow)}.gs:nth-of-type(even)>figure{order:2}.gs h3{font-size:1.5rem}.gs p{margin:0}.stt{width:100%;border-collapse:collapse;margin-top:18px}.stt th,.stt td{text-align:left;padding:12px 14px 12px 0;border-bottom:1px solid var(--line);vertical-align:top}.stt th{color:var(--accent)}.tabw{overflow-x:auto}.plan+p .btn{white-space:normal;text-align:center}.plan{list-style:none;padding:0;margin:20px 0 0;max-width:820px}.plan li{display:grid;grid-template-columns:9.5rem 1fr;gap:14px;padding:12px 0;border-bottom:1px solid var(--line)}.plan b{color:var(--accent)}.faq{display:grid;grid-template-columns:1fr 1fr;gap:22px 40px;margin-top:20px}.faq h3{font-size:1.15rem;margin-bottom:4px}.faq p{margin:0}.ql{font-size:.86rem;color:var(--muted);margin-top:26px}@media(max-width:760px){.gs,.faq{grid-template-columns:minmax(0,1fr)}.gs:nth-of-type(even)>figure{order:0}.plan li{grid-template-columns:1fr;gap:2px}}</style>'''
for k,d in D.items():
    p=f'{B}/{k}bnb/index.html';t=open(p,encoding='utf-8').read();N=d['name'];F=json.load(open(f'{H}/../photos/{k}.json',encoding='utf-8'))
    orte=json.loads(re.sub(r'([{,]\s*)(n|km|t|tags)\s*:(?=\s*["\[])',r'\1"\2":',re.search(r'var ORTE=(\[.*?\n\]);',t,re.S)[1]))
    sek=lambda i,inh,w=0:f'<section id="{i}"{" style=background:var(--white)" if w else ""}>\n  <div class="wrap">{inh}</div>\n</section>\n'
    bild=lambda n,a:f'<figure><img src="fotos/{k}/{n}.jpg" alt="{e(a)}" loading="lazy"{" style=object-position:left" if (k,n)==("sylt",3) else ""}><figcaption>{e(a)}</figcaption></figure>'
    neu={
    'gesch':sek('besonders',f'<h2>{d["bes"][0]}</h2><p class="lead">{d["bes"][1]}</p>'+''.join(f'<div class="gs">{bild(n,a)}<div><h3>{h}</h3><p>{x}</p></div></div>' for n,a,h,x in d['gs'])),
    'orte':sek('orte',f'<h2>{d["orte"][0]}</h2><p class="lead">{d["orte"][1]}</p><div class="orte">'+''.join(f'<div class="ort"><div class="top"></div><div class="in"><h3>{e(o["n"])}</h3><div class="km">{e(o["km"])}</div><p>{e(o["t"])}</p></div></div>' for o in orte)+'</div>',1),
    'strand':sek('straende',f'<h2>{d["strand"][0]}</h2><p class="lead">{d["strand"][1]}</p><div class="tabw"><table class="stt"><tr><th>{d["strand"][2]}</th><th>{d["strand"][3]}</th></tr>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a,b in d['strand'][4])+f'</table></div><p class="ql">{d["strand"][5]}</p>'),
    'plan':sek('tag',f'<h2>{d["plan"][0]}</h2><ol class="plan">'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in d['plan'][1])+f'</ol><h2 style="margin-top:46px">{d["jahr"][0]}</h2><ol class="plan">'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in d['jahr'][1])+f'</ol><p style="margin-top:22px"><a class="btn" href="aktuell.html">{d["akt"]}</a></p>',1),
    'faq':sek('fragen',f'<h2>{d["ft"]}</h2><div class="faq">'+''.join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q,a in d['faq'])+'</div><p class="ql">Quellen: '+', '.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in d['ql'])+'. Stand Dezember 2026.</p>')}
    # alte und frühere eigene Abschnitte entfernen
    t=re.sub(r'<style id="insel">.*?</style>','',t,flags=re.S).replace('</head>',CSS+'</head>',1)
    for i in('unterkuenfte','orte','eindruecke','tipps','besonders','straende','tag','fragen'):t=re.sub(r'<section id="%s".*?</section>\n*'%i,'',t,flags=re.S)
    m='<section id="anreise"';assert t.count(m)==1,k
    t=t.replace(m,''.join(neu[x] for x in d['folge'])+m)
    t=t.replace('<section class="vm"',neu['faq']+'<section class="vm"',1)
    t=re.sub(r'<div class="strip">.*?</div></div>\n',lambda _:'<div class="strip"><div class="wrap">'+''.join(f'<div><b>{a}</b><small>{b}</small></div>' for a,b in d['zahl'])+'</div></div>\n',t,count=1,flags=re.S)
    t=re.sub(r'<h1>.*?</h1>\s*<p class="sub">.*?</p>',lambda _:f'<h1>{d["h1"]}</h1>\n    <p class="sub">{d["sub"]}</p>',t,count=1,flags=re.S)
    a=t.index('<section id="anreise"');z=t.index('</section>',a);s=t[a:z]
    s=re.sub(r'<h2>.*?</h2>\s*<p class="lead">.*?</p>',lambda _:f'<h2>{d["an"][0]}</h2>\n    <p class="lead">{d["an"][1]}</p>',s,count=1,flags=re.S)
    s=re.sub(r'<div class="anreise">.*?</div>\s*<p class="muted".*?</p>',lambda _:'<ol class="plan">'+''.join(f'<li><b>{x}</b><span>{y}</span></li>' for x,y in d['an'][2])+'</ol>',s,count=1,flags=re.S)
    s=re.sub(r'(<ul class="kur">.*?</ul>\s*)<p class="ihint">.*?</p>',lambda q:q[1]+f'<p class="ihint">{d["kur"]}</p>',s,count=1,flags=re.S);
    if 'satz' in d:s=re.sub(r'<ul class="kur">.*?</ul>',lambda _:'<ul class="kur"><li>'+d['satz']+'</li></ul>',s,count=1,flags=re.S)
    t=t[:a]+s+t[z:]
    t=re.sub(r'<section class="vm".*?</section>',lambda _:f'<section class="vm" id="vermieter">\n  <div class="wrap"><h2>{d["vm"][0]}</h2><p style="max-width:62ch">{d["vm"][1]}</p><a class="btn light" href="https://nordsee-webdesign.de/#inselseite">{d["vm"][2]}</a></div>\n</section>',t,count=1,flags=re.S)
    t=re.sub(r'<div class="nl">.*?</div>',lambda _:'<div class="nl">'+''.join(f'<a href="#{i}">{n}</a>' for i,n in d['nav'])+f'<a class="btn" href="https://nordseebnb.de/?ort={N}">Unterkunft finden</a></div>',t,count=1,flags=re.S)
    f=t.index('<footer>');z=t.index('</footer>',f)
    # Titelbild-Nachweis bleibt über .credit im Kopf; hier nur kurz die Fotos dieser Seite
    be=', '.join(f'<a href="{x["seite"]}" target="_blank" rel="noopener">{e(x["autor"])}</a> (<a href="{x["lizenz_url"]}" target="_blank" rel="noopener license">{x["lizenz"]}</a>)' for i,x in enumerate(F,1) if any(g[0]==i for g in d['gs']))
    c=t[f:z];hero=re.search(r'<!--titelbild-->.*?<!--/titelbild-->',c,re.S)
    if not hero:
        q=re.search(r'<b>Bildnachweise:</b>(.*?), Ausschnitt angepasst',c,re.S);hero='<!--titelbild-->Titelbild: '+re.sub(r'^\s+','',q[1])+'<!--/titelbild-->'
    else:hero=hero[0]
    t=t[:f]+f'''<footer>
  <div class="wrap">
    <div class="links"><a href="https://nordseebnb.de/">NordseeBnB</a><a href="aktuell.html">Aktuelles von {N}</a><a href="#impressum" onclick="return info('impressum')">Impressum</a><a href="#datenschutz" onclick="return info('datenschutz')">Datenschutz</a></div>
    <p>{d["fuss"]}</p>
    <p class="credits">{hero}. Weitere Fotos: {be}, Ausschnitte angepasst.</p>
    <div class="sig"><span>© <span id="yr"></span> {N}BnB</span><span>Ein friesh-stack Projekt</span></div>
  </div>
'''+t[z:]
    t=re.sub(r'  \$\("orteGrid"\).*?\n','',t)
    # Titel, Beschreibung, Fragen für Suchmaschinen
    t=re.sub(r'<title>.*?</title>',f'<title>{e(d["titel"])}</title>',t,count=1)
    for n in('name="description"','property="og:description"'):t=re.sub(r'<meta %s content="[^"]*"'%n,lambda _:f'<meta {n} content="{e(d["besch"])}"',t,count=1)
    t=re.sub(r'<meta property="og:title" content="[^"]*"',lambda _:f'<meta property="og:title" content="{e(d["titel"])}"',t,count=1)
    ld={"@context":"https://schema.org","@graph":[{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in d['faq']]},{"@type":"TouristDestination","name":N,"url":f"https://{k}bnb.de/","description":d['besch']}]}
    t=re.sub(r'<script type="application/ld\+json" id="insel-ld">.*?</script>','',t,flags=re.S).replace('</head>','<script type="application/ld+json" id="insel-ld">'+json.dumps(ld,ensure_ascii=False)+'</script></head>',1)
    open(p,'w',encoding='utf-8').write(t);print(k,len(t))
