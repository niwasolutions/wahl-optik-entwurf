// Ganzseiten-Screenshots bei 375 und 1280 px. Aufruf: BASE=... OUT=... PAGES=",brillen/" node shot.js
const puppeteer = require('puppeteer-core');
const BASE = process.env.BASE || 'http://127.0.0.1:8770/wahl-optik-entwurf/';
const OUT = process.env.OUT || '.';
const pages = (process.env.PAGES ?? ',kontakt/').split(',');
(async () => {
  const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--headless=new', '--blink-settings=primaryPointerType=4,primaryHoverType=2,availablePointerTypes=4,availableHoverTypes=2'] });
  for (const w of [375, 1280]) for (const p of pages) {
    const pg = await b.newPage(); await pg.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]); await pg.setViewport({ width: w, height: w === 375 ? 812 : 900, deviceScaleFactor: 1 });
    await pg.goto(BASE + p, { waitUntil: 'networkidle0' }); await pg.evaluate(() => document.fonts.ready);
    // Schwebenden Anrufknopf für die Ganzseitenaufnahme ausblenden (er hängt am Bildschirm, nicht an der Seite)
    await pg.evaluate(() => { const a = document.querySelector('.schwebe-tel'); if (a) a.style.setProperty('display', 'none', 'important'); });
    const n = (p.replace(/\/$/, '').replace(/\//g, '-') || 'start') + (w === 375 ? '-mobil-375' : '-desktop-1280') + '.png';
    await pg.screenshot({ path: OUT + '/' + n, fullPage: true }); console.log(n); await pg.close();
  }
  await b.close();
})();
