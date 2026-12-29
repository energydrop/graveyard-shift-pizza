// Makes a copy of the game that needs no internet connection: the 3D library and the two fonts are put inside the page.
// Usage: node tools/bundle.mjs <output file> [more output files]
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(join(root, 'tools', 'package.json'));
const find = (name) => require.resolve(name);
const outs = process.argv.slice(2);
if (!outs.length) { console.error('Say where to put it: node tools/bundle.mjs steam/app/index.html'); process.exit(1); }

let html = readFileSync(join(root, 'index.html'), 'utf8');
const swap = (from, to, what) => {
  const n = html.split(from).length - 1;
  if (n !== 1) throw new Error(`Expected to find ${what} once in index.html, found ${n}`);
  html = html.replace(from, () => to);
};

const three = readFileSync(find('three/build/three.min.js'), 'utf8');
if (!three.includes('"128"')) throw new Error('three.js must be release 128');
swap('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>',
  `<script>${three.replace(/<\/script/gi, '<\\/script')}</script>`, 'the three.js link');

const font = (family, file) => `@font-face{font-family:"${family}";font-style:normal;font-weight:400;font-display:block;src:url(data:font/woff2;base64,${readFileSync(find(file)).toString('base64')}) format("woff2")}`;
swap('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bungee&family=Special+Elite&display=swap">',
  `<style>${font('Bungee', '@fontsource/bungee/files/bungee-latin-400-normal.woff2')}${font('Special Elite', '@fontsource/special-elite/files/special-elite-latin-400-normal.woff2')}</style>`, 'the font link');

html = html.replace(/<link rel="preconnect"[^>]*>\s*/g, '');
const left = html.match(/(?:src|href)="https?:[^"]*"/g);
if (left) throw new Error('Still points at the internet: ' + left.join(', '));

for (const o of outs) { mkdirSync(dirname(join(root, o)), { recursive: true }); writeFileSync(join(root, o), html); console.log(`${o}  ${(html.length / 1048576).toFixed(2)} MB`); }
