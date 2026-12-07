// Tekent het merkicoon van wds-be in de huisstijl (zoals TravelPin en DartMetrics):
// blauw diagonaal verloop, één witte vorm met blauwe schaduw, vlakke illustratie in enkel
// TravelPin-blauw, -groen en -oranje, met doorschijnende witte lijnen.
// Hier: een witte app-tegel met een 2x2-raster van tegels = "een familie van apps".
//
// Gebruik (heeft @resvg/resvg-js nodig, bv. uit de map DartMetrics):
//   node icon.mjs
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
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

// ---------- Google Play-ontwikkelaarspagina
// Ontwikkelaarsicoon: 512x512, vierkant (Google rondt zelf af)
const devIcon = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">${defs}<rect width="1024" height="1024" fill="url(#bg)"/>${art}</svg>`;

// Kopafbeelding: 4096x2304 (16:9). Op smalle schermen snijdt Google de zijkanten weg,
// dus logo en tekst staan samen in het midden.
const HW = 4096;
const HH = 2304;
const K = 1.7; // schaal van de witte tegel (520 -> 884 px)
const tileSize = W * K;
const textW = 1450; // breedte van "wds-be" op 440 px (Segoe UI Bold)
const gap = 170;
const X0 = (HW - (tileSize + gap + textW)) / 2;
const Y0 = (HH - tileSize) / 2;
const TX = X0 + tileSize + gap;
// Zachte, doorschijnende tegels als achtergrondpatroon (zoals de witte lijnen in de iconen)
const deco = [
  [180, 220, 420], [3480, 160, 460], [3720, 1640, 380], [260, 1700, 360], [1500, 1960, 240], [2650, 120, 260],
]
  .map(([x, y, s]) => `<rect x="${x}" y="${y}" width="${s}" height="${s}" rx="${s * 0.23}" fill="#FFFFFF" fill-opacity="0.07"/>`)
  .join('');
const header = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${HW} ${HH}" width="${HW}" height="${HH}">${defs}
  <rect width="${HW}" height="${HH}" fill="url(#bg)"/>
  ${deco}
  <g transform="translate(${X0 - W0 * K} ${Y0 - W0 * K}) scale(${K})">${art}</g>
  <g font-family="Segoe UI, Arial, sans-serif" fill="#FFFFFF">
    <text x="${TX}" y="${HH / 2 + 40}" font-size="440" font-weight="700" letter-spacing="-8">wds<tspan fill="#BFE9FF">-be</tspan></text>
    <text x="${TX + 12}" y="${HH / 2 + 250}" font-size="138" font-weight="600" fill-opacity="0.95">Free · Quality · Local</text>
  </g>
</svg>`;

writeFileSync('img/wds-be.svg', svg);
console.log('  img/wds-be.svg');
if (!Resvg) {
  console.log('  (@resvg/resvg-js niet gevonden: enkel de SVG gemaakt)');
} else {
  const font = {
    loadSystemFonts: true,
    fontFiles: ['C:/Windows/Fonts/segoeui.ttf', 'C:/Windows/Fonts/segoeuib.ttf', 'C:/Windows/Fonts/seguisb.ttf'],
    defaultFontFamily: 'Segoe UI',
  };
  const out = [
    ['img/wds-be.png', svg, 512],
    ['img/wds-be-180.png', svg, 180],
    ['img/wds-be-32.png', svg, 32],
    ['brand/play-ontwikkelaarsicoon-512.png', devIcon, 512],
    ['brand/play-kopafbeelding-4096x2304.png', header, HW],
  ];
  mkdirSync('brand', { recursive: true });
  for (const [file, src, w] of out) {
    writeFileSync(file, new Resvg(src, { fitTo: { mode: 'width', value: w }, font }).render().asPng());
    console.log('  ' + file);
  }
}
