// The computer version. It opens the game in its own window, keeps the save as a normal file, and talks to Steam when Steam is there.
const { app, BrowserWindow, ipcMain, Menu, shell, powerSaveBlocker } = require('electron');
const fs = require('node:fs');
const path = require('node:path');

const SELFTEST = process.argv.includes('--selftest');
const cfg = JSON.parse(fs.readFileSync(path.join(__dirname, 'steam.json'), 'utf8'));
let win = null, steam = null, steamTimer = null;

// always the same folder, so Steam Cloud can find it
if (!app.commandLine.hasSwitch('user-data-dir')) app.setPath('userData', path.join(app.getPath('appData'), 'GraveyardShiftPizza'));
if (!app.requestSingleInstanceLock()) app.quit();

// ---------- Steam ----------
try {
  if (cfg.appId > 0 && !SELFTEST) {
    const sw = require('steamworks.js');
    if (app.isPackaged && sw.restartAppIfNecessary(cfg.appId)) app.exit(0);
    steam = sw.init(cfg.appId);
    sw.electronEnableSteamOverlay();
  }
} catch (e) { steam = null; console.warn('Steam is not running, so the game carries on without it:', e.message); }

// ---------- the save, as a file ----------
// The folder is set up for Steam Auto-Cloud: see README.md
const dir = () => path.join(app.getPath('userData'), 'saves');
const file = (n) => path.join(dir(), n);
const read = (n) => { for (const f of [file(n), file(n + '.bak')]) { try { const t = fs.readFileSync(f, 'utf8'); if (t) { JSON.parse(t); return t; } } catch {} } return ''; };
function write(n, text) {
  if (typeof text !== 'string' || text.length > 4e6) return;
  try { JSON.parse(text || '{}'); fs.mkdirSync(dir(), { recursive: true }); const f = file(n), t = f + '.new'; fs.writeFileSync(t, text); if (fs.existsSync(f)) fs.copyFileSync(f, f + '.bak'); fs.renameSync(t, f); } catch (e) { console.error('Could not save:', e.message); }
}
ipcMain.on('load', (e) => { e.returnValue = { s: read('save.json'), c: read('customer.json'), o: read('settings.json') }; });
ipcMain.on('save', (e, s, c) => { write('save.json', s); write('customer.json', c || '{}'); });
ipcMain.on('options', (e, o) => write('settings.json', o));
ipcMain.on('ach', (e, id) => { if (/^[A-Z0-9_]{2,40}$/.test(String(id)) && steam) try { if (!steam.achievement.isActivated(id)) steam.achievement.activate(id); } catch (err) { console.warn('achievement', id, err.message); } });
ipcMain.on('full', () => win && win.setFullScreen(!win.isFullScreen()));
ipcMain.on('quit', () => app.quit());

function open() {
  const st = (() => { try { return JSON.parse(fs.readFileSync(file('window.json'), 'utf8')); } catch { return {}; } })();
  win = new BrowserWindow({
    width: st.width || 1280, height: st.height || 800, minWidth: 960, minHeight: 600, fullscreen: SELFTEST ? false : st.full !== false, show: false,
    backgroundColor: '#0c0807', title: 'Graveyard Shift Pizza', autoHideMenuBar: true, icon: path.join(__dirname, 'build', 'icon.png'),
    webPreferences: { preload: path.join(__dirname, 'preload.js'), contextIsolation: true, nodeIntegration: false, sandbox: true, backgroundThrottling: true, autoplayPolicy: 'no-user-gesture-required', spellcheck: false }
  });
  if (process.platform !== 'darwin') win.removeMenu();
  win.once('ready-to-show', () => win.show());
  win.on('close', () => { try { const b = win.getNormalBounds(); fs.mkdirSync(dir(), { recursive: true }); fs.writeFileSync(file('window.json'), JSON.stringify({ width: b.width, height: b.height, full: win.isFullScreen() })); } catch {} });
  // the game never leaves its own page
  win.webContents.on('will-navigate', (e, url) => { if (url !== win.webContents.getURL()) e.preventDefault(); });
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https:\/\/store\.steampowered\.com\//.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.session.setPermissionRequestHandler((wc, p, cb) => cb(p === 'fullscreen' || p === 'pointerLock'));
  win.webContents.on('before-input-event', (e, i) => { if (i.type === 'keyDown' && (i.key === 'F11' || (i.alt && i.key === 'Enter'))) { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); } });
  win.webContents.on('render-process-gone', (e, d) => { console.error('page stopped:', d.reason); if (!SELFTEST && d.reason !== 'clean-exit') win.reload(); });
  // words and buttons grow with the screen, so they can be read from a couch and on a small handheld
  const fit = () => { if (!win || win.isDestroyed()) return; const [w, h] = win.getContentSize(); win.webContents.setZoomFactor(Math.max(0.8, Math.min(3.2, Math.min(h / 860, w / 1376)))); };
  win.on('resize', fit); win.webContents.on('did-finish-load', fit);
  win.loadFile(path.join(__dirname, 'app', 'index.html'));
  if (SELFTEST) selftest();
}

// `npm test`: opens the game, checks that it starts, saves and loads, and closes again
async function selftest() {
  const wait = (ms) => new Promise((r) => setTimeout(r, ms)), js = (c) => win.webContents.executeJavaScript(c), bad = [];
  win.webContents.on('console-message', (ev) => { if (ev.level === 'error') bad.push(ev.message); });
  await new Promise((r) => win.webContents.once('did-finish-load', r)); await wait(2500);
  const out = await js(`(async()=>{ const w=ms=>new Promise(r=>setTimeout(r,ms)); const o={three:typeof THREE!=='undefined'&&THREE.REVISION,threeD:!!R3.ok,native:!!window.NATIVE,fonts:document.fonts.check('16px "Special Elite"')&&document.fonts.check('16px Bungee')}; S.money=1234; S.pro=1; save(); await w(400); return o })()`).catch((e) => ({ error: String(e) }));
  await wait(300); out.saved = /"money":1234/.test(read('save.json')); out.errors = bad;
  console.log('SELFTEST ' + JSON.stringify(out)); const good = out.three === '128' && out.native && out.fonts && out.saved && !bad.length;
  app.exit(good ? 0 : 1);
}

app.whenReady().then(() => {
  if (process.platform === 'darwin') Menu.setApplicationMenu(Menu.buildFromTemplate([{ role: 'appMenu' }, { role: 'windowMenu' }])); else Menu.setApplicationMenu(null);
  try { powerSaveBlocker.start('prevent-display-sleep'); } catch {}
  open();
});
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.on('window-all-closed', () => app.quit());
