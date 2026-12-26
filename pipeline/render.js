// Renders HTML scenes with headless Chromium.
// Usage: node render.js jobs.json
// Still job:    { "html": "/abs/a.html", "png": "/abs/a.png", "w": 1920, "h": 1080, "scale": 2 }
// Animated job: { "html": "/abs/a.html", "mp4": "/abs/a.mp4", "w": 1920, "h": 1080, "dur": 4.2, "fps": 25 }
// Animated jobs freeze every CSS animation and step them frame by frame, so motion is
// perfectly smooth and deterministic no matter how slow the machine is.
// Optional "check": { "sel": "[data-recon]", "windows": [[a, b], ...] } (seconds into the job): on sampled frames
// inside each window, at least one element matching sel must be visible (inside the frame, opaque, not covered).
// Used for the "AI reconstruction" / "Illustration" labels: the render fails if one is missing. Still jobs check once.
const fs = require('fs');
const { spawn } = require('child_process');
const { chromium } = require('playwright');

async function visible(page, sel) {
  return page.evaluate((sel) => {
    for (const el of document.querySelectorAll(sel)) {
      const b = el.getBoundingClientRect();
      if (b.width < 40 || b.height < 16) continue;
      if (b.left < -1 || b.top < -1 || b.right > innerWidth + 1 || b.bottom > innerHeight + 1) continue;
      let o = 1;
      for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
        const cs = getComputedStyle(n);
        if (cs.visibility === 'hidden' || cs.display === 'none') { o = 0; break; }
        o *= parseFloat(cs.opacity);
      }
      if (o < 0.9) continue;
      // the topmost element that can actually be seen at the label's centre must be the label (invisible layers,
      // e.g. a later rail block waiting for its turn at opacity 0, don't count as covering it)
      const op = (n) => { let v = 1; for (; n && n.nodeType === 1; n = n.parentElement) { const c = getComputedStyle(n);
        if (c.visibility === 'hidden' || c.display === 'none') return 0; v *= parseFloat(c.opacity); } return v; };
      const top = document.elementsFromPoint(b.left + b.width / 2, b.top + b.height / 2).find((n) => op(n) > 0.05);
      if (top && (top === el || el.contains(top))) return true;
    }
    return false;
  }, sel);
}

function mustCheck(job, i) {
  if (!job.check || !job.check.windows) return false;
  const t = i / job.fps, last = Math.max(1, Math.round(job.dur * job.fps)) - 1;
  return job.check.windows.some(([a, b]) => t >= a - 1e-6 && t <= b - 0.5 / job.fps) && (i % 5 === 0 || i === last);
}

async function encode(page, job) {
  const frames = Math.max(1, Math.round(job.dur * job.fps));
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(job.fps), '-i', '-',
    '-frames:v', String(frames), '-c:v', 'libx264', '-preset', job.preset || 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p',
    '-r', String(job.fps), job.mp4], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('close', (c) => (c ? rej(new Error('ffmpeg ' + c)) : res())));
  for (let i = 0; i < frames; i++) {
    const t = (i / job.fps) * 1000;
    await page.evaluate((t) => {
      for (const a of document.getAnimations()) { a.pause(); a.currentTime = t; }
      // scenes driven by script (the 3D map camera) get the same clock
      if (window.__frame) window.__frame(t / 1000);
    }, t);
    if (mustCheck(job, i) && !(await visible(page, job.check.sel))) {
      throw new Error(`Reconstruction label not visible at ${(i / job.fps).toFixed(2)} s of ${job.mp4} (check ${job.check.sel})`);
    }
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await done;
}

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const pages = {};
  for (const job of jobs) {
    const scale = job.mp4 ? 1 : job.scale || 2;
    const key = `${job.w}x${job.h}@${scale}`;
    if (!pages[key]) {
      const ctx = await browser.newContext({ viewport: { width: job.w, height: job.h }, deviceScaleFactor: scale });
      pages[key] = await ctx.newPage();
    }
    const page = pages[key];
    await page.goto('file://' + job.html);
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {}))));
    if (job.mp4) {
      await encode(page, job);
      process.stdout.write('.');
    } else {
      if (job.at !== undefined) {  // a still taken at a given moment of the scene's animation
        await page.evaluate((t) => {
          for (const a of document.getAnimations()) { a.pause(); a.currentTime = t * 1000; }
          if (window.__frame) window.__frame(t);
        }, job.at);
      }
      if (job.check && !(await visible(page, job.check.sel))) {
        throw new Error(`Reconstruction label not visible in ${job.png} (check ${job.check.sel})`);
      }
      await page.screenshot({ path: job.png, type: job.png.endsWith('.jpg') ? 'jpeg' : 'png', ...(job.png.endsWith('.jpg') ? { quality: 93 } : {}) });
    }
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
