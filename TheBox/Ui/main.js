const { app, BrowserWindow } = require('electron');
const path = require('path');

function createWindow() {
    const win = new BrowserWindow({
        width: 420,
        height: 620,
        resizable: false, // บล็อกขนาดไว้ให้ UI สวยงาม ไม่เบี้ยว
        autoHideMenuBar: true, // ซ่อนแถบเมนูด้านบนเพื่อความมินิมอล
        webPreferences: {
            nodeIntegration: true,
            contextIsolation: false
        }
    });

    win.loadFile('index.html');
    //win.webContents.openDevTools();
}

app.whenReady().then(createWindow);

app.on('window-all-closed', () => {
    if (process.platform !== 'darwin') app.quit();
});

