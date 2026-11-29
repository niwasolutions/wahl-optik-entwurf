// Wahl Optik Beispielentwurf (aus Praxis Piller übernommen): Menü und dezente Einblendung. Speichert nichts, sendet nichts.
(function () {
  document.documentElement.classList.add('js');
  var btn = document.querySelector('.menu-toggle');
  var nav = document.getElementById('hauptmenue');
  if (btn && nav) {
    var mq = window.matchMedia('(max-width: 63.99rem)');
    function setup() {
      if (mq.matches) { btn.hidden = false; nav.classList.add('collapsed'); btn.setAttribute('aria-expanded', 'false'); }
      else { btn.hidden = true; nav.classList.remove('collapsed'); }
    }
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('collapsed', open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') {
        btn.setAttribute('aria-expanded', 'false'); nav.classList.add('collapsed'); btn.focus();
      }
    });
    mq.addEventListener('change', setup); setup();
  }
})();

// Abgelaufene Hinweise ausblenden (aus Piller Entwurf 2). Speichert nichts.
(function () {
  var d = new Date();
  var heute = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  Array.prototype.forEach.call(document.querySelectorAll('[data-bis]'), function (el) { if (el.getAttribute('data-bis') < heute) el.hidden = true; });
})();

// Dezente Einblendung beim Scrollen. Nur wenn keine reduzierte Bewegung gewünscht ist. Speichert nichts.
(function () {
  if (!('IntersectionObserver' in window)) return;
  if (!window.matchMedia('(prefers-reduced-motion: no-preference)').matches) return;
  var els = document.querySelectorAll('.kopf-zentral, .bento-kachel, .besuch-kachel, .kachel, .marke-karte, .anker-karte, .schritte li, .anruf-karte, .zeitleiste li, .bild:not(.bild-hero), .kapitel-kopf');
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('sichtbar'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  Array.prototype.forEach.call(els, function (el) { el.classList.add('reveal'); io.observe(el); });
})();

// Optik-Menü (Desktop): Aufklappen per Knopf, schließen mit Escape oder Klick daneben. Speichert nichts.
(function () {
  var li = document.querySelector('.hat-sub');
  if (!li) return;
  var btn = li.querySelector('.sub-toggle');
  function setze(offen) { btn.setAttribute('aria-expanded', String(offen)); li.classList.toggle('offen', offen); }
  btn.addEventListener('click', function () { setze(btn.getAttribute('aria-expanded') !== 'true'); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && li.classList.contains('offen')) { setze(false); btn.focus(); } });
  document.addEventListener('click', function (e) { if (!li.contains(e.target)) setze(false); });
  li.addEventListener('focusout', function (e) { if (e.relatedTarget && !li.contains(e.relatedTarget)) setze(false); });
})();

// Schwebender Anrufknopf: nur sichtbar, wenn gerade keine Telefonnummer (Kopf, Bühne, Anrufaufrufe) im Blick ist.
(function () {
  var knopf = document.querySelector('.schwebe-tel');
  if (!knopf || !('IntersectionObserver' in window)) return;
  // Nur mobil: am Desktop (breit, Maus) ist der Knopf per CSS entfernt, der Beobachter läuft dann nicht.
  var desktop = window.matchMedia('(min-width:64rem) and (hover:hover) and (pointer:fine)');
  var io = null;
  var anker = document.querySelectorAll('.tel-anker');
  var sichtbar = new Set();
  function start() {
  io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting && e.target.offsetParent !== null) sichtbar.add(e.target); else sichtbar.delete(e.target); });
    knopf.classList.toggle('zeigen', sichtbar.size === 0);
  }, { threshold: 0.6 });
  Array.prototype.forEach.call(anker, function (a) { io.observe(a); });
  }
  function pruefen() {
    if (desktop.matches) { if (io) { io.disconnect(); io = null; sichtbar.clear(); } knopf.classList.remove('zeigen'); }
    else if (!io) start();
  }
  pruefen();
  if (desktop.addEventListener) desktop.addEventListener('change', pruefen); else if (desktop.addListener) desktop.addListener(pruefen);
})();
