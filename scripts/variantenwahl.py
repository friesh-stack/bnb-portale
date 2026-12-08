"""Vor Login/E-Mail-Bestätigung: beide Varianten visuell anbieten (Dez 2026)."""
import sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
if 'function showVariants' in s: print(f,'schon drin'); sys.exit()
old='function startDraft(){if(SITE==="gast")return geheZu(PORTAL.vmUrl,"#entwurf");if(!SESSION){AFTER_LOGIN="draft";showLogin(true);return}'
assert old in s, f
s=s.replace(old,'var VW_OK=false;\nfunction startDraft(){if(SITE==="gast")return geheZu(PORTAL.vmUrl,"#entwurf");if(!SESSION){if(!VW_OK){showVariants();return}AFTER_LOGIN="draft";showLogin(true);return}',1)
MOCK1='''<svg viewBox="0 0 160 230" class="vwmock" aria-hidden="true"><rect x="1" y="1" width="158" height="228" rx="14" fill="#fff" stroke="#cfd8df"/><rect x="10" y="12" width="140" height="62" rx="8" fill="url(#vwg)"/><rect x="18" y="56" width="70" height="8" rx="3" fill="#fff" opacity=".9"/><rect x="10" y="82" width="110" height="7" rx="3" fill="#1f4e6b"/><rect x="10" y="94" width="130" height="5" rx="2" fill="#c9d3da"/><rect x="10" y="103" width="120" height="5" rx="2" fill="#c9d3da"/><rect x="10" y="116" width="42" height="30" rx="5" fill="#d9e6ee"/><rect x="59" y="116" width="42" height="30" rx="5" fill="#e6dccb"/><rect x="108" y="116" width="42" height="30" rx="5" fill="#d7e5d3"/><rect x="10" y="154" width="140" height="26" rx="6" fill="#f4f6f8"/><rect x="16" y="160" width="40" height="5" rx="2" fill="#8a9aa8"/><rect x="16" y="169" width="60" height="5" rx="2" fill="#8a9aa8"/><text x="144" y="172" text-anchor="end" font-size="10" font-weight="700" fill="#1f4e6b">ab 79 €</text><rect x="10" y="190" width="140" height="26" rx="13" fill="#1f4e6b"/><text x="80" y="207" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">Anfrage senden</text></svg>'''
MOCK2='''<svg viewBox="0 0 160 230" class="vwmock" aria-hidden="true"><rect x="1" y="1" width="158" height="228" rx="14" fill="#fff" stroke="#cfd8df"/><rect x="10" y="12" width="140" height="46" rx="8" fill="url(#vwg)"/><rect x="10" y="64" width="100" height="7" rx="3" fill="#1f4e6b"/><text x="10" y="86" font-size="8.5" font-weight="700" fill="#333">Belegung Juni</text>'''+''.join(f'<rect x="{10+c*20}" y="{92+r*17}" width="17" height="14" rx="3" fill="{col}"/>' for r in range(4) for c,col in enumerate([("#cfe8c7" if (r*7+c)%5 else "#f3c1bb") if (r*7+c)%9 else "#f6e6a8" for c in range(7)]))+'''<rect x="10" y="164" width="66" height="20" rx="10" fill="#eef4fa" stroke="#9bb3c8"/><text x="43" y="177" text-anchor="middle" font-size="8.5" fill="#1f4e6b">Kurkarte ✓</text><rect x="84" y="164" width="66" height="20" rx="10" fill="#eef4fa" stroke="#9bb3c8"/><text x="117" y="177" text-anchor="middle" font-size="8.5" fill="#1f4e6b">Auto-Antwort ✓</text><rect x="10" y="192" width="104" height="26" rx="13" fill="#1f4e6b"/><text x="62" y="209" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">Jetzt buchen</text><circle cx="135" cy="205" r="14" fill="#d98a4e"/><text x="135" y="210" text-anchor="middle" font-size="13">🎙</text></svg>'''
html='''<div id="vwMod" class="vwmod hidden" onclick="if(event.target===this)vwClose()"><div class="vwbox"><button class="vwx" onclick="vwClose()" aria-label="Schließen">✕</button>
<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="vwg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7fb3d1"/><stop offset="1" stop-color="#e9dfc8"/></linearGradient></defs></svg>
<div class="eyebrow">Bevor Sie starten</div><h2 style="margin:4px 0 6px">Welche Website passt zu Ihnen?</h2><p class="muted" style="margin:0 0 14px">Beide Varianten 14 Tage gratis, 0 % Provision. Sie können später jederzeit wechseln.</p>
<div class="vwgrid">
<div class="vwcard" id="vwc_portal">'''+MOCK1+'''<div><h3>KI-Website</h3><div class="vwpr"><b>9,99 €</b> im Monat<br><small>oder 99 € im Jahr</small></div><ul><li>In 10 Minuten mit der KI erstellt</li><li>Fotos, Beschreibung, Saisonpreise, Karte</li><li>Anfragen per E-Mail oder WhatsApp</li></ul><button class="btn" onclick="chooseVariant('portal')">Variante 1 wählen</button></div></div>
<div class="vwcard top" id="vwc_website"><span class="vwbadge">Am beliebtesten</span>'''+MOCK2+'''<div><h3>Website + Belegungsplan</h3><div class="vwpr"><b>19,99 €</b> im Monat<br><small>oder 199 € im Jahr</small></div><ul><li>Alles aus Variante 1</li><li>Belegungsplan mit freien Terminen und Preisen</li><li>Sprachassistent für Ihre Gäste</li><li>Alle Extras: Kurkarte, Auto-Antwort, Erinnerungen</li></ul><button class="btn" onclick="chooseVariant('website')">Variante 2 wählen</button></div></div>
</div>
<p class="muted" style="text-align:center;margin:14px 0 0;font-size:.9rem">Danach legen Sie Ihren Zugang an – mit einem Code per E-Mail, damit Ihre Seite nur Ihnen gehört.</p>
</div></div>'''
css='''.vwmod{position:fixed;inset:0;background:rgba(10,22,40,.55);z-index:9000;display:flex;align-items:flex-start;justify-content:center;overflow:auto;padding:18px 10px}.vwmod.hidden{display:none}
.vwbox{background:var(--bg,#fff);color:inherit;border-radius:18px;max-width:860px;width:100%;padding:22px 18px;position:relative;box-shadow:0 20px 60px rgba(0,0,0,.3)}
.vwx{position:absolute;top:10px;right:12px;border:0;background:transparent;font-size:1.3rem;cursor:pointer;color:inherit}
.vwgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.vwcard{position:relative;display:flex;gap:14px;align-items:flex-start;border:2px solid #dfe5ea;border-radius:16px;padding:14px;background:#fff;color:#1b2733}
.vwcard.top{border-color:#d98a4e}.vwcard.sel{box-shadow:0 0 0 3px rgba(31,78,107,.35)}.vwcard h3{margin:0 0 4px;font-size:1.1rem}.vwcard ul{margin:8px 0 12px;padding-left:18px;font-size:.92rem}.vwcard li{margin:3px 0}
.vwpr b{font-size:1.5rem;color:#1f4e6b}.vwpr small{color:#667}.vwmock{width:120px;flex:0 0 120px;height:auto}.vwbadge{position:absolute;top:-11px;right:14px;background:#d98a4e;color:#fff;font-size:.75rem;font-weight:700;padding:3px 10px;border-radius:20px}
@media(max-width:760px){.vwgrid{grid-template-columns:1fr}.vwmock{width:96px;flex-basis:96px}}'''
js='''
function showVariants(){var m=$("vwMod");if(!m)return;["portal","website"].forEach(function(id){var c=$("vwc_"+id);if(c)c.classList.toggle("sel",DRAFT&&DRAFT.paket===id)});m.classList.remove("hidden");document.body.style.overflow="hidden"}
function vwClose(){var m=$("vwMod");if(m)m.classList.add("hidden");document.body.style.overflow=""}
function chooseVariant(id){if(window.DRAFT)DRAFT.paket=id;["w_paket","o_paket"].forEach(function(k){var e=$(k);if(e)e.value=id});VW_OK=true;vwClose();startDraft()}
'''
s=s.replace('</style>',css+'</style>',1)
i=s.rindex('</body>'); s=s[:i]+html+s[i:]
s=s.replace('var VW_OK=false;\n','var VW_OK=false;'+js,1)
open(f,'w',encoding='utf-8').write(s); print(f,'ok')
