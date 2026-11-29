const puppeteer = require('puppeteer-core');
// Hinweis: Chrome headless meldet pointer:none. Die blink-settings simulieren eine Maus, damit bei 1280 px die Desktop-Variante (hover:hover, pointer:fine) geprüft wird.
const fs = require('fs');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = process.env.BASE || 'http://127.0.0.1:8770/wahl-optik-entwurf/';
const pages = process.env.PAGES !== undefined ? process.env.PAGES.split(',') : JSON.parse(fs.readFileSync(__dirname + '/seiten.json', 'utf8'));
(async () => {
  const browser = await puppeteer.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--headless=new', '--blink-settings=primaryPointerType=4,primaryHoverType=2,availablePointerTypes=4,availableHoverTypes=2'] });
  let total = 0; const report = [];
  const host = new URL(BASE).host;
  for (const w of [375, 1280]) {
    for (const p of pages) {
      const page = await browser.newPage(); await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
      await page.setViewport({ width: w, height: 900 }); if (w === 1280) await page.setBypassCSP(true);
      const ext = []; const consoleErr = [];
      page.on('request', r => { const u = new URL(r.url()); if (u.host !== host && !u.protocol.startsWith('data')) ext.push(r.url()); });
      page.on('console', m => { if (m.type() === 'error') consoleErr.push(m.text()); });
      const resp = await page.goto(BASE + p, { waitUntil: 'networkidle0' });
      await page.evaluate(axeSrc);
      const res = await page.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }));
      const cookies = await page.cookies();
      const ls = await page.evaluate(() => localStorage.length + sessionStorage.length);
      const scroll = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      total += res.violations.length;
      report.push({ w, p, status: resp.status(), violations: res.violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, t: v.nodes.slice(0, 2).map(n => n.target.join(' ')) })), incomplete: res.incomplete.map(v => v.id), ext, cookies: cookies.length, storage: ls, hscroll: scroll, consoleErr });
      await page.close();
    }
  }
  // Tastatur: erste Tab-Stops (mobil)
  const page = await browser.newPage(); await page.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
  await page.setViewport({ width: 375, height: 900 });
  await page.goto(BASE, { waitUntil: 'networkidle0' });
  const tabs = [];
  for (let i = 0; i < 6; i++) { await page.keyboard.press('Tab'); tabs.push(await page.evaluate(() => (document.activeElement.innerText || document.activeElement.id || document.activeElement.tagName).trim().slice(0, 40))); }
  // Menü mobil
  const menu = await page.evaluate(() => { const b = document.querySelector('.menu-toggle'); return { hidden: b.hidden, exp: b.getAttribute('aria-expanded'), navVisible: getComputedStyle(document.getElementById('hauptmenue')).display }; });
  await page.focus('.menu-toggle'); await page.keyboard.press('Enter');
  const menu2 = await page.evaluate(() => ({ exp: document.querySelector('.menu-toggle').getAttribute('aria-expanded'), navVisible: getComputedStyle(document.getElementById('hauptmenue')).display }));
  await browser.close();
  fs.writeFileSync(process.env.REPORT || 'axe-report.json', JSON.stringify({ total, report, tabs, menu, menu2 }, null, 1));
  console.log('AXE violations total:', total);
  for (const r of report) if (r.violations.length || r.ext.length || r.cookies || r.storage || r.hscroll || r.consoleErr.length || r.status !== 200) console.log(JSON.stringify(r));
  const probleme = report.filter(r => r.violations.length || r.ext.length || r.cookies || r.storage || r.hscroll || r.consoleErr.length || r.status >= 400).length;
  if (total || probleme) { console.error('FEHLER: Barrierefreiheit/Regeln verletzt, Veröffentlichung gestoppt.'); process.exitCode = 1; }
  console.log('tabs', tabs); console.log('menu', menu, menu2);
})();
