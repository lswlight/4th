// slides.html → slides.pdf + slide_NN.png (사용: node render.js 장수)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const n = Number(process.argv[2]);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await pg.goto('file://' + path.resolve('out/slides.html'), { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: 'out/slides.pdf', width: '1920px', height: '1080px', printBackground: true });
  const secs = await pg.$$('section.page');
  for (let i = 0; i < n; i++) {
    await secs[i].screenshot({ path: 'out/slide_' + String(i + 1).padStart(2, '0') + '.png' });
  }
  const fams = await pg.evaluate(() => [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family))]);
  console.log('fonts', fams);
  await b.close();
})();
