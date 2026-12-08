"""Entdecken-Karte: Badestrände als Kategorie, Direkteinstieg per #entdecken (Dez 2026)."""
import re,sys
LBL={"de":"Badestrände","en":"Beaches","fr":"Plages","es":"Playas","it":"Spiagge","nl":"Stranden","sv":"Badstränder","nb":"Badestrender","da":"Badestrande","fi":"Uimarannat","pt":"Praias","hu":"Strandok","el":"Παραλίες"}
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read(); n=0
    if "beach:['" not in s:
        a="rail:['🚆'"
        assert a in s,(f,'CAT')
        s=s.replace(a,"beach:['🏖','#f7d774','nwr[\"natural\"=\"beach\"](B);',60], "+a,1); n+=1
        b="if(has('bus')&&t.highway==='bus_stop')return'bus';"
        assert b in s,(f,'kat')
        s=s.replace(b,"if(has('beach')&&t.natural==='beach')return'beach';"+b,1); n+=1
        def rep(m):
            return m.group(0)+"beach:'"+LBL.get(m.group(1),"Beaches")+"',"
        s,k=re.subn(r"\b(de|en|fr|es|it|nl|sv|nb|da|fi|pt|hu|el):\{smap:[^{}]*?c:\{[^{}]*?museum:'[^']*',",rep,s); n+=k
    if "#entdecken" not in s:
        s=s.replace("</body>","<script>if(/entdecken|explore/.test(location.hash)){var _i=document.getElementById('intro');if(_i)_i.classList.add('off');var _k=(location.hash.split('=')[1]||'');if(_k)setTimeout(function(){var b=document.querySelector('button[data-k="'+_k+'"]');if(b)b.click()},900)}</script>\n</body>",1); n+=1
    open(f,'w',encoding='utf-8').write(s); print(f,n)
