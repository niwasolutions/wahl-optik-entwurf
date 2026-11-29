// Wahl Optik Beispielentwurf (aus Praxis Piller übernommen): Menü und Demo-Formular. Speichert nichts, sendet nichts.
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
  var form = document.getElementById('terminform');
  if (!form) return;
  var box = document.getElementById('fehler');
  var status = document.getElementById('status');
  function setErr(id, inputs, msg) {
    var p = document.getElementById(id);
    if (msg) { p.textContent = msg; p.hidden = false; } else { p.textContent = ''; p.hidden = true; }
    inputs.forEach(function (i) { if (msg) i.setAttribute('aria-invalid', 'true'); else i.removeAttribute('aria-invalid'); });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.textContent = '';
    var errors = [];
    var name = form.elements.name, tel = form.elements.tel, mail = form.elements.email, ds = form.elements.datenschutz;
    var st = form.querySelectorAll('input[name=anliegen]');
    var stOk = Array.prototype.some.call(st, function (r) { return r.checked; });
    setErr('name-err', [name], name.value.trim() ? '' : 'Bitte geben Sie Ihren Namen ein.');
    if (!name.value.trim()) errors.push(['name', 'Bitte geben Sie Ihren Namen ein.']);
    var kontaktFehlt = !tel.value.trim() && !mail.value.trim();
    setErr('kontakt-err', [tel, mail], kontaktFehlt ? 'Bitte geben Sie eine Telefonnummer oder eine E-Mail-Adresse an.' : '');
    if (kontaktFehlt) errors.push(['tel', 'Bitte geben Sie eine Telefonnummer oder eine E-Mail-Adresse an.']);
    var mailFalsch = mail.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail.value.trim());
    setErr('email-err', [mail], mailFalsch ? 'Die E-Mail-Adresse sieht nicht vollständig aus, zum Beispiel: name@beispiel.de' : '');
    if (mailFalsch) errors.push(['email', 'Die E-Mail-Adresse sieht nicht vollständig aus.']);
    setErr('anliegen-err', Array.prototype.slice.call(st), stOk ? '' : 'Bitte wählen Sie, worum es geht.');
    if (!stOk) errors.push(['an0', 'Bitte wählen Sie, worum es geht.']);
    setErr('ds-err', [ds], ds.checked ? '' : 'Bitte bestätigen Sie die Datenschutzhinweise.');
    if (!ds.checked) errors.push(['ds', 'Bitte bestätigen Sie die Datenschutzhinweise.']);
    if (errors.length) {
      box.innerHTML = '';
      var h = document.createElement('p'); h.textContent = 'Bitte prüfen Sie ' + errors.length + (errors.length === 1 ? ' Angabe:' : ' Angaben:'); box.appendChild(h);
      var ul = document.createElement('ul');
      errors.forEach(function (er) { var li = document.createElement('li'); var a = document.createElement('a'); a.href = '#' + er[0]; a.textContent = er[1]; li.appendChild(a); ul.appendChild(li); });
      box.appendChild(ul); box.hidden = false; box.focus();
      return;
    }
    box.hidden = true; box.innerHTML = '';
    if (form.elements.website.value) return; // Honeypot
    form.reset();
    status.textContent = 'Dies ist ein Beispielentwurf. Es wurde nichts gesendet. Im Echtbetrieb steht hier: Danke, Ihre Anfrage ist angekommen. Wir melden uns mit einem Terminvorschlag.';
    status.focus();
  });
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
  var els = document.querySelectorAll('.kopf-zentral, .marke-kachel, .bento-kachel, .angebot, .besuch-kachel, .kachel, .warum li, .bild:not(.bild-hero), .kapitel-kopf');
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('sichtbar'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  Array.prototype.forEach.call(els, function (el) { el.classList.add('reveal'); io.observe(el); });
})();
