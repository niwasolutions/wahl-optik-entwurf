const puppeteer = require('puppeteer-core');
const B='http://127.0.0.1:8770/wahl-optik-entwurf/';
const P=['','brillen/','glaeser/','kontaktlinsen/','sehtest/','kinderbrillen/','low-vision/','service/','ueber-uns/','kontakt/','impressum/','datenschutz/','barrierefreiheit/','sitemap/'];
(async()=>{const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--headless=new']});
const pg=await b.newPage();await pg.setViewport({width:320,height:640});let bad=[];
for(const p of P){await pg.goto(B+p,{waitUntil:'networkidle0'});const r=await pg.evaluate(()=>{const w=document.documentElement.clientWidth;const o=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>w+1&&r.width>0&&getComputedStyle(e).position!=='fixed'}).slice(0,3).map(e=>e.className||e.tagName);return {sw:document.documentElement.scrollWidth,w,o}});if(r.sw>r.w||r.o.length)bad.push([p,r]);}
console.log('320px:',bad.length?JSON.stringify(bad):'kein horizontales Scrollen auf '+P.length+' Seiten');await b.close();})();
