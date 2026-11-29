// Prüft alle internen Links und Anker der gebauten Seite (ohne Netz). Aufruf: node links.js ../site /wahl-optik-entwurf/
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(process.argv[2] || '../site'), BASE = process.argv[3] || '/wahl-optik-entwurf/';
const files = []; (function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? walk(p) : p.endsWith('.html') && files.push(p); } })(ROOT);
const ids = f => new Set([...fs.readFileSync(f, 'utf8').matchAll(/\sid="([^"]+)"/g)].map(m => m[1]));
let tot = 0, bad = [];
for (const f of files) {
  const html = fs.readFileSync(f, 'utf8');
  for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    let u = m[1]; if (/^(https?:|tel:|mailto:|data:)/.test(u)) continue; tot++;
    let [p, h] = u.split('#');
    let t = p === '' ? f : (p.startsWith(BASE) ? path.join(ROOT, p.slice(BASE.length)) : path.resolve(path.dirname(f), p));
    if (fs.existsSync(t) && fs.statSync(t).isDirectory()) t = path.join(t, 'index.html');
    if (!fs.existsSync(t)) { bad.push([path.relative(ROOT, f), u]); continue; }
    if (h && t.endsWith('.html') && !ids(t).has(h)) bad.push([path.relative(ROOT, f), u + ' (Anker fehlt)']);
  }
}
console.log(`Links geprüft: ${tot}, tot: ${bad.length}`); bad.forEach(b => console.log(' ', b.join(' -> '))); process.exit(bad.length ? 1 : 0);
