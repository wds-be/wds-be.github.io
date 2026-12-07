// Tekent het merkicoon van wds-be in de huisstijl (zoals TravelPin en DartMetrics):
// blauw diagonaal verloop, één witte vorm met blauwe schaduw, vlakke illustratie in enkel
// TravelPin-blauw, -groen en -oranje, met doorschijnende witte lijnen.
// Hier: een witte app-tegel met een 2x2-raster van tegels = "een familie van apps".
//
// Gebruik (heeft @resvg/resvg-js nodig, bv. uit de map DartMetrics):
//   node icon.mjs
import { createRequire } from 'node:module';
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
let Resvg;
for (const from of ['./', '../../DartMetrics/']) {
  try {
    ({ Resvg } = require(require.resolve('@resvg/resvg-js', { paths: [fileURLToPath(new URL(from, import.meta.url))] })));
    break;
  } catch {}
}

// Witte tegel 252..772 (zelfde grootte als de speld van TravelPin en de schijf van DartMetrics),
// daarin een raster van 2x2 tegels van 184 met 30 tussenruimte
const W0 = 252;
const W = 520;
const S = 184;
const A = W0 + (W - 2 * S - 30) / 2; // eerste kolom/rij
const B = A + S + 30; // tweede kolom/rij
const c = (o) => o + S / 2; // midden van een tegel

const tile = (x, y, fill, lines) =>
  `<rect x="${x}" y="${y}" width="${S}" height="${S}" rx="42" fill="${fill}"/>` +
  `<g fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="12" stroke-linecap="round" stroke-linejoin="round">${lines}</g>`;

const art = `
  <rect filter="url(#shadow)" x="${W0}" y="${W0}" width="${W}" height="${W}" rx="116" fill="#FFFFFF"/>
  ${tile(A, A, 'url(#blue)', `<path d="M${c(A) - 50} ${c(A)}h100M${c(A)} ${c(A) - 50}v100"/>`)}
  ${tile(B, A, '#F2A93B', `<circle cx="${c(B)}" cy="${c(A)}" r="42"/>`)}
  ${tile(A, B, '#3CC88A', `<path d="M${c(A) - 52} ${c(B) + 34}l38-38 32 26 54-56"/>`)}
  ${tile(B, B, 'url(#blue)', `<path d="M${c(B) - 46} ${c(B) - 30}h92M${c(B) - 46} ${c(B)}h92M${c(B) - 46} ${c(B) + 30}h56"/>`)}`;

const defs = `<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#1B5FD0"/><stop offset="1" stop-color="#22B0D8"/>
  </linearGradient>
  <linearGradient id="blue" x1="0" y1="0" x2="0.4" y2="1">
    <stop offset="0" stop-color="#2E86E8"/><stop offset="1" stop-color="#1B5FD0"/>
  </linearGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#0B2E66" flood-opacity="0.35"/>
  </filter>
</defs>`;

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">${defs}<rect width="1024" height="1024" rx="224" fill="url(#bg)"/>${art}</svg>`;

writeFileSync('img/wds-be.svg', svg);
console.log('  img/wds-be.svg');
if (!Resvg) {
  console.log('  (@resvg/resvg-js niet gevonden: enkel de SVG gemaakt)');
} else {
  for (const [file, w] of [['img/wds-be.png', 512], ['img/wds-be-180.png', 180], ['img/wds-be-32.png', 32]]) {
    writeFileSync(file, new Resvg(svg, { fitTo: { mode: 'width', value: w } }).render().asPng());
    console.log('  ' + file);
  }
}
