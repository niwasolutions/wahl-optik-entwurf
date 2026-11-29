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
  var els = document.querySelectorAll('.kopf-zentral, .marke-kachel, .bento-kachel, .besuch-kachel, .kachel, .warum li, .bild:not(.bild-hero), .kapitel-kopf');
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('sichtbar'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  Array.prototype.forEach.call(els, function (el) { el.classList.add('reveal'); io.observe(el); });
})();
