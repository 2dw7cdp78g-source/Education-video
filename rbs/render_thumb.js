// Render an episode's thumbnail.html to thumbnail-16x9.png and cover-9x16.png.
// Usage: node rbs/render_thumb.js rbs/day-01-antikythera
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch();
  for (const [fmt, w, h, out] of [['16x9', 1280, 720, 'thumbnail-16x9.png'], ['9x16', 1080, 1920, 'cover-9x16.png']]) {
    const pg = await b.newPage({ viewport: { width: w, height: h } });
    await pg.goto('file://' + path.join(dir, 'thumbnail.html') + '?fmt=' + fmt);
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(dir, out) });
    console.log('wrote', path.join(dir, out));
  }
  await b.close();
})();
