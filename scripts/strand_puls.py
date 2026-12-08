"""Badestrände: Gäste melden „leer / mittel / voll“ (Worker strand-puls), Anzeige der letzten 3 Stunden."""
import sys,json
PT={
"de":["Wie voll ist es gerade?","leer","mittel","voll","Noch keine Meldung in den letzten 3 Stunden – sagen Sie es den anderen Gästen!","Danke für Ihre Meldung!","Meldungen in den letzten 3 Std.","anonym, ohne Anmeldung"],
"en":["How busy is it right now?","quiet","medium","busy","No reports in the last 3 hours – tell other guests!","Thanks for your report!","reports in the last 3 hrs","anonymous, no sign-up"],
"fr":["Y a-t-il du monde en ce moment ?","calme","moyen","bondé","Aucun signalement depuis 3 heures – informez les autres !","Merci pour votre signalement !","signalements (3 dernières h)","anonyme, sans inscription"],
"es":["¿Cuánta gente hay ahora?","tranquila","media","llena","Sin avisos en las últimas 3 horas – ¡informe a los demás!","¡Gracias por su aviso!","avisos en las últimas 3 h","anónimo, sin registro"],
"it":["Quanta gente c'è adesso?","tranquilla","media","affollata","Nessuna segnalazione nelle ultime 3 ore – avvisa gli altri!","Grazie per la segnalazione!","segnalazioni nelle ultime 3 ore","anonimo, senza registrazione"],
"nl":["Hoe druk is het nu?","rustig","gemiddeld","druk","Nog geen meldingen in de laatste 3 uur – laat het anderen weten!","Bedankt voor uw melding!","meldingen in de laatste 3 uur","anoniem, zonder aanmelding"],
"sv":["Hur mycket folk är det nu?","lugnt","lagom","fullt","Inga rapporter de senaste 3 timmarna – berätta för andra!","Tack för din rapport!","rapporter senaste 3 tim","anonymt, utan inloggning"],
"nb":["Hvor fullt er det nå?","rolig","middels","fullt","Ingen meldinger siste 3 timer – fortell andre!","Takk for meldingen!","meldinger siste 3 timer","anonymt, uten innlogging"],
"da":["Hvor mange er der nu?","roligt","middel","fyldt","Ingen meldinger de sidste 3 timer – fortæl andre!","Tak for din melding!","meldinger de sidste 3 timer","anonymt, uden login"],
"fi":["Kuinka täyttä nyt on?","rauhallista","jonkin verran","täyttä","Ei ilmoituksia 3 tuntiin – kerro muille!","Kiitos ilmoituksesta!","ilmoitusta 3 tunnin aikana","nimetön, ei kirjautumista"],
"pt":["Quanta gente há agora?","calma","média","cheia","Sem avisos nas últimas 3 horas – avise os outros!","Obrigado pelo aviso!","avisos nas últimas 3 h","anónimo, sem registo"],
"hu":["Mennyire zsúfolt most?","nyugodt","közepes","zsúfolt","Az elmúlt 3 órában nem volt jelzés – szóljon másoknak!","Köszönjük a jelzést!","jelzés az elmúlt 3 órában","névtelen, regisztráció nélkül"],
"el":["Πόσο γεμάτη είναι τώρα;","ήσυχη","μέτρια","γεμάτη","Καμία αναφορά τις τελευταίες 3 ώρες – ενημερώστε τους άλλους!","Ευχαριστούμε!","αναφορές τις τελευταίες 3 ώρες","ανώνυμα, χωρίς εγγραφή"]}
JS=r'''
const PUL=__PT__,PULS_URL='https://strand-puls.friesh.workers.dev/puls';const pT=()=>PUL[(typeof LG!=='undefined'&&PUL[LG])?LG:'de']||PUL.de;
function pulsHTML(){const p=pT();return `<div id="bwP" style="margin-top:10px;padding:10px 12px;border-radius:12px;background:rgba(127,179,209,.12)"><p class="row" style="margin:0 0 6px"><span>${esc(p[0])}</span><b id="bwPs">…</b></p><div style="display:flex;gap:6px;flex-wrap:wrap">${[0,1,2].map(v=>`<button class="lb" data-pv="${v}" type="button">${['🙂','😐','😬'][v]} ${esc(p[v+1])}</button>`).join('')}</div><p class="src" style="margin-top:6px">${esc(p[7])}</p></div>`}
function pulsZeig(z){const el=document.getElementById('bwPs');if(!el)return;const p=pT();if(!z||!z.n){el.textContent='';el.parentNode.insertAdjacentHTML('afterend','');el.closest('#bwP').querySelector('.src').textContent=p[4]+' · '+p[7];return}
const m=[z.leer,z.mittel,z.voll],v=m.indexOf(Math.max(...m));el.textContent=['🙂','😐','😬'][v]+' '+p[v+1];el.closest('#bwP').querySelector('.src').textContent=z.n+' '+p[6]+' · '+p[7]}
function pulsFill(it){const id=(it.type||'')+(it.id||'');const box=document.getElementById('bwP');if(!box||!/^[a-z]{1,9}\d{1,14}$/.test(id)){if(box)box.remove();return}
fetch(PULS_URL+'?ids='+id).then(r=>r.ok?r.json():Promise.reject()).then(j=>pulsZeig(j[id])).catch(()=>{const b=document.getElementById('bwP');if(b)b.remove()});
box.querySelectorAll('[data-pv]').forEach(b=>b.onclick=()=>{let k='puls_'+id,t=0;try{t=+localStorage.getItem(k)||0}catch(e){}if(Date.now()-t<1800000){document.getElementById('bwPs').textContent=pT()[5];return}
fetch(PULS_URL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:id,v:+b.dataset.pv})}).then(r=>r.json()).then(z=>{try{localStorage.setItem(k,Date.now())}catch(e){}if(z&&z.n)pulsZeig(z);const s=document.getElementById('bwPs');if(s)s.textContent=pT()[5]+' '+s.textContent}).catch(()=>{})})}
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'function pulsFill' in s: print(f,'schon'); continue
    a='function strandRows(it){'
    assert a in s,f
    s=s.replace(a,JS.replace('__PT__',json.dumps(PT,ensure_ascii=False))+a,1)
    b="${it.k==='beach'?strandRows(it):''}"
    assert b in s,f
    s=s.replace(b,"${it.k==='beach'?strandRows(it)+pulsHTML():''}",1)
    c="if(it.k==='beach')bwFill(it);"
    s=s.replace(c,"if(it.k==='beach'){bwFill(it);pulsFill(it)}",1)
    open(f,'w',encoding='utf-8').write(s); print(f,'ok')
