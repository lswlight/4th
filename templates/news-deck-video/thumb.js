const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await pg.goto('file://' + path.resolve('thumb.html'), { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: 'out/thumbnail.png' }); await b.close(); })();
