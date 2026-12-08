"""Badestrände: Strandtyp – FKK, Textil, gemischt, Hundestrand, Kitesurfen, Badeaufsicht, Naturstrand (aus OSM-Tags und Namen)."""
import sys,json
A={
"de":["Strandtyp","FKK","Textilstrand","FKK & Textil","Hundestrand","Kitesurfen","Badeaufsicht","Naturstrand","Strandabschnitt"],
"en":["Beach type","Naturist","Textile beach","Naturist & textile","Dog beach","Kitesurfing","Lifeguard","Natural beach","Beach section"],
"fr":["Type de plage","Naturiste","Plage textile","Naturiste & textile","Plage pour chiens","Kitesurf","Surveillée","Plage naturelle","Plage"],
"es":["Tipo de playa","Nudista","Playa textil","Nudista y textil","Playa para perros","Kitesurf","Socorrista","Playa natural","Playa"],
"it":["Tipo di spiaggia","Naturista","Spiaggia tessile","Naturista e tessile","Spiaggia per cani","Kitesurf","Bagnino","Spiaggia naturale","Spiaggia"],
"nl":["Strandtype","Naturisten","Textielstrand","Naturisten & textiel","Hondenstrand","Kitesurfen","Strandwacht","Natuurstrand","Strand"],
"sv":["Strandtyp","Naturist","Textilstrand","Naturist & textil","Hundstrand","Kitesurfing","Badvakt","Naturstrand","Strand"],
"nb":["Strandtype","Naturist","Tekstilstrand","Naturist og tekstil","Hundestrand","Kitesurfing","Livvakt","Naturstrand","Strand"],
"da":["Strandtype","Naturist","Tekstilstrand","Naturist & tekstil","Hundestrand","Kitesurfing","Livredder","Naturstrand","Strand"],
"fi":["Rantatyyppi","Naturisti","Tekstiiliranta","Naturisti ja tekstiili","Koiraranta","Leijalautailu","Rantavalvonta","Luonnonranta","Ranta"],
"pt":["Tipo de praia","Naturista","Praia têxtil","Naturista e têxtil","Praia para cães","Kitesurf","Nadador-salvador","Praia natural","Praia"],
"hu":["Strand típusa","Naturista","Textil strand","Naturista és textil","Kutyás strand","Kitesurf","Vízimentő","Természetes strand","Strand"],
"el":["Τύπος παραλίας","Γυμνιστική","Παραλία με ρούχα","Γυμνιστική & με ρούχα","Παραλία για σκύλους","Kitesurf","Ναυαγοσώστης","Φυσική παραλία","Παραλία"]}
JS=r'''
const SART=__A__;const saT=()=>SART[(typeof LG!=='undefined'&&SART[LG])?LG:'de']||SART.de;
function strandArt(t){const a=saT(),n=(t.name||'').toLowerCase(),nu=(t.nudism||'').toLowerCase(),r=[];
if(/fkk|nudist|naturis/.test(n)||nu==='yes'||nu==='designated'||nu==='obligatory')r.push('🌿 '+a[1]);else if(nu==='customary'||nu==='permissive'||nu==='partial')r.push(a[3]);else if(nu==='no'||/textil/.test(n))r.push(a[2]);
if(/hund|dog|hunde/.test(n)||t.dog==='yes'||t.dog==='designated')r.push('🐕 '+a[4]);
if(/kite|surf|sportstrand/.test(n)||/kitesurf|windsurf/.test(t.sport||''))r.push('🪁 '+a[5]);
if(t.supervised==='yes'||t.supervised==='seasonal')r.push('🛟 '+a[6]);
if(/natur/.test(n)&&!/naturis/.test(n))r.push('🌾 '+a[7]);
return r.length?`<p class="row"><span>${esc(a[0])}</span><b>${esc(r.join(' · '))}</b></p>`:''}
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'function strandArt' in s: print(f,'schon'); continue
    a='function strandRows(it){'
    assert a in s,f
    s=s.replace(a,JS.replace('__A__',json.dumps(A,ensure_ascii=False))+a,1)
    b="return (typ?`<p class=\"row\"><span>${esc(b.typ)}</span><b>${esc(typ)}</b></p>`:'')"
    assert b in s,f
    s=s.replace(b,"return strandArt(t)+"+b[len("return "):],1)
    # unbenannte Strände: Name aus Kategorie
    open(f,'w',encoding='utf-8').write(s); print(f,'ok')
