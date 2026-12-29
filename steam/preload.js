// The only things the page is allowed to ask the computer for.
const { contextBridge, ipcRenderer } = require('electron');
const got = ipcRenderer.sendSync('load');
contextBridge.exposeInMainWorld('NATIVE_SAVE', { s: got.s, c: got.c === '{}' ? '' : got.c });
contextBridge.exposeInMainWorld('NATIVE_OPT', got.o);
contextBridge.exposeInMainWorld('NATIVE', {
  platform: 'steam',
  save: (s, c) => ipcRenderer.send('save', s, c),
  saveOpt: (o) => ipcRenderer.send('options', o),
  ach: (id) => ipcRenderer.send('ach', id),
  full: () => ipcRenderer.send('full'),
  quit: () => ipcRenderer.send('quit')
});
