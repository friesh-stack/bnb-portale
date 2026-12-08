"""Badestrände: Sand-/Kies-/Steinstrand, Kurkarte/Eintritt, EU-Wasserqualität im Ortsfenster (Dez 2026)."""
import sys,json
BWT={
"de":dict(wt="Wassertemperatur",sand="Sandstrand",kies="Kiesstrand",stein="Steinstrand",typ="Strand",fee="Kurkarte / Eintritt",feeY="erforderlich",feeN="frei",feeK="in Kurorten mit Kurkarte – bitte vor Ort prüfen",wq="Wasserqualität",q=["","ausgezeichnet","gut","ausreichend","mangelhaft"],src="EU-Badegewässerbewertung (EEA), letzte Badesaison",nd="keine EU-Messstelle in der Nähe"),
"en":dict(wt="Water temperature",sand="Sandy beach",kies="Pebble beach",stein="Rocky beach",typ="Beach",fee="Spa card / entry",feeY="required",feeN="free",feeK="spa card needed in spa towns – please check locally",wq="Water quality",q=["","excellent","good","sufficient","poor"],src="EU bathing water assessment (EEA), last season",nd="no EU monitoring point nearby"),
"fr":dict(wt="Température de l'eau",sand="Plage de sable",kies="Plage de galets",stein="Plage rocheuse",typ="Plage",fee="Accès",feeY="payant",feeN="gratuit",feeK="taxe de séjour possible – à vérifier sur place",wq="Qualité de l'eau",q=["","excellente","bonne","suffisante","insuffisante"],src="Évaluation UE des eaux de baignade (AEE)",nd="aucun point de mesure UE à proximité"),
"es":dict(wt="Temperatura del agua",sand="Playa de arena",kies="Playa de guijarros",stein="Playa rocosa",typ="Playa",fee="Acceso",feeY="de pago",feeN="gratuito",feeK="posible tasa local – compruébelo allí",wq="Calidad del agua",q=["","excelente","buena","suficiente","insuficiente"],src="Evaluación UE de aguas de baño (AEMA)",nd="sin punto de control UE cerca"),
"it":dict(wt="Temperatura dell'acqua",sand="Spiaggia di sabbia",kies="Spiaggia di ciottoli",stein="Spiaggia rocciosa",typ="Spiaggia",fee="Accesso",feeY="a pagamento",feeN="libero",feeK="possibile tassa locale – verificare sul posto",wq="Qualità dell'acqua",q=["","eccellente","buona","sufficiente","scarsa"],src="Valutazione UE acque di balneazione (AEA)",nd="nessun punto di monitoraggio UE vicino"),
"nl":dict(wt="Watertemperatuur",sand="Zandstrand",kies="Kiezelstrand",stein="Rotsstrand",typ="Strand",fee="Toegang",feeY="betaald",feeN="gratis",feeK="kuurkaart in kuuroorden – ter plaatse controleren",wq="Waterkwaliteit",q=["","uitstekend","goed","voldoende","slecht"],src="EU-zwemwaterbeoordeling (EEA)",nd="geen EU-meetpunt in de buurt"),
"sv":dict(wt="Vattentemperatur",sand="Sandstrand",kies="Klapperstensstrand",stein="Klippstrand",typ="Strand",fee="Avgift",feeY="ja",feeN="gratis",feeK="kontrollera på plats",wq="Vattenkvalitet",q=["","utmärkt","bra","tillfredsställande","dålig"],src="EU:s badvattenbedömning (EEA)",nd="ingen EU-mätpunkt i närheten"),
"nb":dict(wt="Vanntemperatur",sand="Sandstrand",kies="Rullesteinsstrand",stein="Svaberg",typ="Strand",fee="Avgift",feeY="ja",feeN="gratis",feeK="sjekk på stedet",wq="Vannkvalitet",q=["","utmerket","god","tilfredsstillende","dårlig"],src="EUs badevannsvurdering (EEA)",nd="ingen EU-målestasjon i nærheten"),
"da":dict(wt="Vandtemperatur",sand="Sandstrand",kies="Stenstrand (småsten)",stein="Klippestrand",typ="Strand",fee="Afgift",feeY="ja",feeN="gratis",feeK="tjek på stedet",wq="Vandkvalitet",q=["","udmærket","god","tilfredsstillende","ringe"],src="EU's badevandsvurdering (EEA)",nd="intet EU-målepunkt i nærheden"),
"fi":dict(wt="Veden lämpötila",sand="Hiekkaranta",kies="Somerikkoranta",stein="Kallioranta",typ="Ranta",fee="Maksu",feeY="kyllä",feeN="maksuton",feeK="tarkista paikan päällä",wq="Veden laatu",q=["","erinomainen","hyvä","tyydyttävä","huono"],src="EU:n uimavesiarviointi (EEA)",nd="ei EU-mittauspistettä lähellä"),
"pt":dict(wt="Temperatura da água",sand="Praia de areia",kies="Praia de seixos",stein="Praia rochosa",typ="Praia",fee="Acesso",feeY="pago",feeN="gratuito",feeK="possível taxa local – verifique no local",wq="Qualidade da água",q=["","excelente","boa","suficiente","má"],src="Avaliação UE das águas balneares (AEA)",nd="sem ponto de monitorização UE perto"),
"hu":dict(wt="Vízhőmérséklet",sand="Homokos strand",kies="Kavicsos strand",stein="Köves strand",typ="Strand",fee="Belépő",feeY="fizetős",feeN="ingyenes",feeK="helyben ellenőrizze",wq="Vízminőség",q=["","kiváló","jó","megfelelő","nem megfelelő"],src="EU fürdővízminősítés (EEA)",nd="nincs EU-mérőpont a közelben"),
"el":dict(wt="Θερμοκρασία νερού",sand="Αμμώδης παραλία",kies="Παραλία με βότσαλα",stein="Βραχώδης παραλία",typ="Παραλία",fee="Είσοδος",feeY="με χρέωση",feeN="δωρεάν",feeK="ελέγξτε επιτόπου",wq="Ποιότητα νερού",q=["","εξαιρετική","καλή","επαρκής","ανεπαρκής"],src="Αξιολόγηση ΕΕ υδάτων κολύμβησης (ΕΟΠ)",nd="κανένα σημείο μέτρησης ΕΕ κοντά"),
}
JS=r'''
const BWT=__BWT__;const bwT=()=>BWT[(typeof LG!=='undefined'&&BWT[LG])?LG:'de']||BWT.de;
let BWD=null;function bwLoad(){if(BWD)return Promise.resolve(BWD);return fetch('orte.json').then(r=>r.json()).then(j=>BWD=j.bw||[]).catch(()=>BWD=[])}
function strandRows(it){const b=bwT(),t=it.t||{},s=(t.surface||'').toLowerCase();const typ=/sand/.test(s)?b.sand:/pebble|gravel|shingle|kies/.test(s)?b.kies:/stone|rock|concrete|bedrock/.test(s)?b.stein:'';
const kur=/ostsee|mnchgut|moenchgut|nordsee|sylt|amrum|foehr|wangeroog|usedom|hiddensee|^$|localhost/.test(location.hostname);
const fee=(t.fee==='yes'||t.charge)?b.feeY+(t.charge?' ('+t.charge+')':''):t.fee==='no'?b.feeN:((typeof LG!=='undefined'?LG:'de')==='de'&&kur?b.feeK:'');
return (typ?`<p class="row"><span>${esc(b.typ)}</span><b>${esc(typ)}</b></p>`:'')+(fee?`<p class="row"><span>${esc(b.fee)}</span><b>${esc(fee)}</b></p>`:'')+`<p class="row" id="bwT"><span>${esc(b.wt)}</span><b>…</b></p><p class="row" id="bwQ"><span>${esc(b.wq)}</span><b>…</b></p>`}
function bwFill(it){fetch('https://marine-api.open-meteo.com/v1/marine?latitude='+it.lat.toFixed(3)+'&longitude='+it.lon.toFixed(3)+'&current=sea_surface_temperature&timezone=auto').then(r=>r.json()).then(j=>{const el=document.getElementById('bwT');if(!el)return;const v=j&&j.current&&j.current.sea_surface_temperature;if(v==null){el.remove();return}el.querySelector('b').textContent=Math.round(v)+' °C'}).catch(()=>{const el=document.getElementById('bwT');if(el)el.remove()});bwLoad().then(L2=>{const el=document.getElementById('bwQ');if(!el)return;if(!L2.length){el.remove();return}const b=bwT();let best=null,bd=1.5;for(const w of L2){const d=Math.hypot((w[0]-it.lat)*111,(w[1]-it.lon)*111*Math.cos(it.lat*Math.PI/180));if(d<bd){bd=d;best=w}}
if(!best||!best[3]){el.innerHTML=`<span>${esc(b.wq)}</span><b style="font-weight:400;opacity:.75">${esc(b.nd)}</b>`;return}
const st=['','★★★★','★★★','★★','★'][best[3]]||'',col=['','#2e9e4f','#5fb3ff','#e0b23b','#d9534f'][best[3]]||'';
el.outerHTML=`<p class="row"><span>${esc(b.wq)}</span><b style="color:${col}">${esc(b.q[best[3]])} ${st}</b></p><p class="src" style="margin-top:2px">${esc(best[2]||'')} · ${esc(b.src)}</p>`})}
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'function strandRows' in s: print(f,'schon'); continue
    a='function showPoi(it){'
    assert a in s,f
    s=s.replace(a,JS.replace('__BWT__',json.dumps(BWT,ensure_ascii=False))+a,1)
    b='''<p class="row" style="gap:8px;flex-wrap:wrap;margin-top:12px">'''
    i=s.index(a); j=s.index(b,i)
    s=s[:j]+"${it.k==='beach'?strandRows(it):''}"+s[j:]
    c="panel.classList.add('open');panel.scrollTop=0;if(it.k==='stadium')"
    assert c in s,f
    s=s.replace(c,"panel.classList.add('open');panel.scrollTop=0;if(it.k==='beach')bwFill(it);if(it.k==='stadium')",1)
    open(f,'w',encoding='utf-8').write(s); print(f,'ok')
