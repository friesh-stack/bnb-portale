(function () {
  // ---- Sprache ----
  var btns = document.querySelectorAll('.langs button');
  var verfuegbar = Array.prototype.map.call(btns, function (b) { return b.dataset.lang; });
  function setzeSprache(l) {
    document.querySelectorAll('[lang]').forEach(function (el) {
      if (el === document.documentElement) return;
      if (verfuegbar.indexOf(el.getAttribute('lang')) < 0 || el.hasAttribute('data-fest')) return;
      el.hidden = el.getAttribute('lang') !== l;
    });
    btns.forEach(function (b) { b.classList.toggle('an', b.dataset.lang === l); });
    var sel = document.querySelector('.lang-select'); if (sel) sel.value = l;
    document.documentElement.lang = l;
    try { localStorage.setItem('bnb_lang', l); } catch (e) {}
    window.__bnbLang = l;
    if (window.__bnbKarte) window.__bnbKarte();
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { setzeSprache(b.dataset.lang); }); });
  var auswahl = document.querySelector('.lang-select');
  if (auswahl) auswahl.addEventListener('change', function () { setzeSprache(auswahl.value); });
  if (!verfuegbar.length) window.__bnbLang = document.documentElement.lang.slice(0, 2);
  if (verfuegbar.length) {
    var start = null;
    try { start = localStorage.getItem('bnb_lang'); } catch (e) {}
    if (verfuegbar.indexOf(start) < 0) {
      var nav = (navigator.language || '').slice(0, 2);
      start = verfuegbar.indexOf(nav) >= 0 ? nav : verfuegbar[0];
    }
    setzeSprache(start);
  }

  // ---- Diashow ----
  var slides = document.querySelectorAll('.slide');
  if (slides.length > 1) {
    var i = 0;
    setInterval(function () {
      slides[i].classList.remove('an');
      i = (i + 1) % slides.length;
      slides[i].classList.add('an');
    }, 6000);
  }

  // ---- Karte (erst nach Klick, wegen Datenschutz) ----
  var knopf = document.getElementById('mapLaden');
  var datenEl = document.getElementById('mapDaten');
  if (!knopf || !datenEl) return;
  var daten = JSON.parse(datenEl.textContent);
  knopf.addEventListener('click', function () {
    var css = document.createElement('link');
    css.rel = 'stylesheet'; css.href = 'assets/leaflet/leaflet.css';
    document.head.appendChild(css);
    var js = document.createElement('script');
    js.src = 'assets/leaflet/leaflet.js';
    js.onload = zeigeKarte;
    document.body.appendChild(js);
  });
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function zeigeKarte() {
    var box = document.getElementById('map');
    box.innerHTML = '';
    var map = L.map(box, { scrollWheelZoom: false }).setView(daten.c, daten.z);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(map);
    var marker = [];
    function zeichne() {
      marker.forEach(function (m) { map.removeLayer(m); });
      marker = [];
      var l = window.__bnbLang || Object.keys((daten.p[0] || {}).t || {de: 1})[0];
      daten.p.forEach(function (p) {
        var t = (p.t && (p.t[l] || p.t.de || p.t.en)) || '';
        var html = '<div class="pfeil' + (p.link ? ' link' : '') + '"><div class="schild">' + esc(p.n) +
          '</div><div class="spitze"></div></div>';
        var icon = L.divIcon({ className: 'pfeil-icon', html: html, iconSize: [0, 0], iconAnchor: [0, 0] });
        var m = L.marker([p.lat, p.lon], { icon: icon }).addTo(map);
        var pop = '<strong>' + esc(p.n) + '</strong>' + (t ? '<br>' + esc(t) : '') +
          (p.link ? '<br><a href="' + esc(p.link) + '" target="_blank" rel="noopener">' + esc(p.link.replace(/^https?:\/\//, '')) + ' →</a>' : '');
        m.bindPopup(pop, { offset: [0, -34] });
        marker.push(m);
      });
    }
    zeichne();
    entzerre();
    if (daten.p.length > 1) map.fitBounds(L.latLngBounds(daten.p.map(function (p) { return [p.lat, p.lon]; })), { padding: [50, 50], maxZoom: daten.z + 2 });
    // Überlappende Schilder ausblenden (nur Pfeil bleibt, Name per Antippen)
    function entzerre() {
      var belegt = [];
      marker.forEach(function (m, i) {
        var el = m.getElement(); if (!el) return;
        var pt = map.latLngToContainerPoint(m.getLatLng());
        var b = daten.p[i].n.length * 7 + 20;
        var box = [pt.x - b / 2, pt.y - 48, pt.x + b / 2, pt.y - 14];
        var frei = belegt.every(function (o) { return box[2] < o[0] || box[0] > o[2] || box[3] < o[1] || box[1] > o[3]; });
        el.classList.toggle('klein', !frei);
        if (frei) belegt.push(box);
      });
    }
    map.on('zoomend moveend', entzerre);
    var altZeichne = zeichne;
    zeichne = function () { altZeichne(); entzerre(); };
    window.__bnbKarte = zeichne;
  }
})();
(function () {
  var f = document.getElementById('vform'); if (!f) return;
  document.querySelectorAll('[data-paket]').forEach(function (a) {
    a.addEventListener('click', function () { f.paket.value = a.dataset.paket; });
  });
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var opts = Array.prototype.map.call(document.querySelectorAll('.zopt input:checked'), function (c) { return c.dataset.t.replace(/^\S+\s/, ''); });
    var t = 'Hallo,\n\nich interessiere mich für ' + f.dataset.marke + ' (' + f.paket.options[f.paket.selectedIndex].text + ').\n' +
      'Anzahl Unterkünfte: ' + f.anz.value + '\n' + (opts.length ? 'Zusatzoptionen: ' + opts.join(', ') + '\n' : '') +
      (f.msg.value.trim() ? '\n' + f.msg.value.trim() + '\n' : '') + '\n' + f.name.value + '\n' + f.mail.value + (f.tel.value ? '\n' + f.tel.value : '');
    location.href = 'mailto:' + f.dataset.mail + '?subject=' + encodeURIComponent('Vermieter-Anfrage ' + f.dataset.marke + ' – ' + f.name.value) + '&body=' + encodeURIComponent(t);
    f.querySelector('.ok').hidden = false;
  });
})();

// ---- Fußball: Spieltag der Vereine (live über places-proxy) und Fr–Mo Liga-Ergebnisse + Tabelle (fussball.json) ----
(function () {
  var box = document.getElementById('fbBox'); if (!box || !window.fetch) return;
  var tpl = document.getElementById('fbLbl'), lbl = {};
  if (tpl) Array.prototype.forEach.call(tpl.content.querySelectorAll('i[data-k]'), function (i) { lbl[i.dataset.k] = i.innerHTML; });
  function L(k) { // Beschriftung in allen Sprachen; die aktuelle bleibt sichtbar, die Umschaltung der Seite erfasst die übrigen
    var d = document.createElement('span'); d.innerHTML = lbl[k] || ''; var cur = document.documentElement.lang || '';
    Array.prototype.forEach.call(d.querySelectorAll('[lang]'), function (e) { e.hidden = e.getAttribute('lang') !== cur; });
    if (!d.querySelector('[lang]:not([hidden])')) { var f = d.querySelector('[lang]'); if (f) f.hidden = false; }
    return d.innerHTML;
  }
  function esc(x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function heute(t) { var d = new Date(t), n = new Date(); return d.toDateString() === n.toDateString(); }
  function zeit(t, mitTag) { var d = new Date(t), l = document.documentElement.lang || 'de';
    return (mitTag ? d.toLocaleDateString(l, { weekday: 'short' }) + ' ' : '') + d.toLocaleTimeString(l, { hour: '2-digit', minute: '2-digit' }); }
  var wt = new Date().getDay(), wochenende = wt === 5 || wt === 6 || wt === 0 || wt === 1;
  var vereine = '', liga = '', laeuft = false, offen = false;
  function zeigen() {
    if (!vereine && !liga) { box.hidden = true; return; }
    box.innerHTML = '<strong>⚽ ' + L('titel') + '</strong>' + vereine + liga;
    box.hidden = false;
  }
  function vereineLaden() {
    if (!box.dataset.v) return;
    fetch('https://places-proxy.friesh.workers.dev/fussball?v=' + encodeURIComponent(box.dataset.v)).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d) return;
      var z = [], seen = {}; laeuft = false; offen = false;
      Object.keys(d).forEach(function (id) {
        var x = d[id] || {};
        (x.live || []).forEach(function (m) { var k = m.h + m.a + m.t; if (seen[k]) return; seen[k] = 1; laeuft = true;
          z.push('<li class="live"><b>● LIVE</b> ' + esc(m.h) + ' <b>' + m.s[0] + ':' + m.s[1] + '</b> ' + esc(m.a) + '</li>'); });
        (x.naechste || []).forEach(function (m) { var k = m.h + m.a + m.t; if (seen[k] || !heute(m.t)) return; seen[k] = 1; offen = true;
          z.push('<li>' + L('heute') + ' ' + zeit(m.t) + ' · ' + esc(m.h) + ' – ' + esc(m.a) + '</li>'); });
        (x.letzte || []).forEach(function (m) { var k = m.h + m.a + m.t; if (seen[k] || !heute(m.t)) return; seen[k] = 1;
          z.push('<li>' + L('ende') + ': ' + esc(m.h) + ' <b>' + m.s[0] + ':' + m.s[1] + '</b> ' + esc(m.a) + '</li>'); });
      });
      vereine = z.length ? '<ul>' + z.join('') + '</ul>' : ''; zeigen();
      if (laeuft || offen) setTimeout(vereineLaden, 120000);
    }).catch(function () { });
  }
  function ligaLaden() {
    if (!wochenende) return;
    fetch('fussball.json', { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d || !d.tabelle || !d.tabelle.length) return;
      var top = {}; d.tabelle.slice(0, 5).forEach(function (r) { top[r[1]] = 1; });
      var sp = (d.spiele || []).filter(function (m) { return (top[m.h] || top[m.a]) && m.s && m.s[0] != null; });
      var h = '<p class="fb-liga"><b>' + esc(d.liga) + '</b></p>';
      if (sp.length) h += '<ul>' + sp.map(function (m) { return '<li>' + zeit(m.t, true) + ' · ' + esc(m.h) + ' <b>' + m.s[0] + ':' + m.s[1] + '</b> ' + esc(m.a) + (m.st === 'LIVE' ? ' <b style="color:#d6304f">● LIVE</b>' : '') + '</li>'; }).join('') + '</ul>';
      h += '<p class="fb-tab">' + L('tab') + ': ' + d.tabelle.slice(0, 5).map(function (r) { return r[0] + '. ' + esc(r[1]) + ' <b>' + r[4] + '</b>'; }).join(' · ') + '</p>';
      h += '<small class="q">' + esc(d.quelle) + ' · ' + new Date(d.stand).toLocaleString(document.documentElement.lang || 'de', { weekday: 'short', hour: '2-digit', minute: '2-digit' }) + '</small>';
      liga = h; zeigen();
    }).catch(function () { });
  }
  vereineLaden(); ligaLaden();
})();
