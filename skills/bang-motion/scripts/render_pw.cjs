/* 4th 저장소에서 더한 파일(원본 bang-motion 에는 없음).
   Playwright 로 점검 사진과 MP4 를 뽑는다. CDN 이 막힌 환경에서도 GSAP·Three.js 를 npm 에서 받아 대신 넣어 준다.

     node render_pw.cjs snap index.html 폴더 1 3.5 8        그 초의 화면을 PNG 로
     node render_pw.cjs mp4  index.html 결과.mp4 30 [소리]   전체를 MP4 로 (fps 기본 30)

   환경변수: JOBS=동시 작업 수(기본 4), CRF=화질(기본 17), FROM·TO=일부 구간만(초), BANG_CACHE=라이브러리 저장 폴더 */
const fs = require('fs'), path = require('path'), os = require('os');
const { spawn, execFileSync } = require('child_process'), { pathToFileURL } = require('url');
const { chromium } = require('playwright');
const [mode, html, out, ...arg] = process.argv.slice(2);
if (!['snap', 'mp4'].includes(mode) || !html || !out || (mode === 'snap' && !arg.length)) {
  console.log('사용법: node render_pw.cjs snap <index.html> <폴더> <초>...  |  mp4 <index.html> <결과.mp4> [fps] [소리]'); process.exit(1);
}
const CACHE = process.env.BANG_CACHE || path.join(os.homedir(), '.cache', 'bang-motion'), errs = new Set();
const lib = (name, ver, file) => {
  const dir = path.join(CACHE, `${name}-${ver}`);
  if (!fs.existsSync(path.join(dir, 'package'))) {
    fs.mkdirSync(dir, { recursive: true });
    const tgz = execFileSync('npm', ['pack', '--silent', `${name}@${ver}`], { cwd: dir, encoding: 'utf8' }).trim().split('\n').pop();
    execFileSync('tar', ['xzf', tgz], { cwd: dir });
  }
  const root = path.join(dir, 'package'), f = path.resolve(root, file);
  if (!f.startsWith(root + path.sep)) throw Error('잘못된 경로: ' + file);
  return f;
};
const find = u => {
  let m = /^https:\/\/cdn\.jsdelivr\.net\/npm\/([a-z0-9-]+)@([\d.]+)\/([^?#]+)/.exec(u); if (m) return lib(m[1], m[2], m[3]);
  m = /^https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/gsap\/([\d.]+)\/([^?#]+)/.exec(u); return m && lib('gsap', m[1], 'dist/' + m[2]);
};
async function open(br) {
  const page = await br.newPage();
  page.on('pageerror', e => errs.add(e.message));
  page.on('requestfailed', r => errs.add('못 불러옴: ' + r.url()));
  await page.route(/^https:\/\/(cdn\.jsdelivr\.net|cdnjs\.cloudflare\.com)\//, async r => {
    try { const f = find(r.request().url()); if (f) return await r.fulfill({ path: f, contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } }); } catch (e) { errs.add(e.message); }
    await r.continue();
  });
  await page.goto(pathToFileURL(path.resolve(html)).href + '?clean=1', { waitUntil: 'load', timeout: 120000 });
  await page.waitForFunction('window.OPENER && OPENER.ready && (!OPENER.clipsReady || OPENER.clipsReady())', null, { timeout: 60000 })
    .catch(() => { throw Error('페이지가 준비되지 않음: ' + [...errs].join(' / ')); });
  await page.evaluate(() => document.fonts.ready.then(() => 0));
  const o = await page.evaluate(() => ({ W: OPENER.W || 1920, H: OPENER.H || 1080, D: OPENER.DURATION }));
  await page.setViewportSize({ width: o.W, height: o.H });
  return { page, ...o };
}
const seek = (page, t) => page.evaluate(async t => {
  const raf = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  if (OPENER.seekFrame) await OPENER.seekFrame(t);
  OPENER.seek(t); await raf(); OPENER.seek(t);
}, t);
const ff = (a, stdin) => { const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', ...a], { stdio: [stdin ? 'pipe' : 'ignore', 'inherit', 'inherit'] });
  p.done = new Promise((ok, no) => { p.on('error', no); p.on('close', c => c ? no(Error('ffmpeg 실패 ' + c)) : ok()); }); return p; };
const brs = [], launch = async () => { const b = await chromium.launch({ args: ['--use-gl=angle', '--enable-webgl', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] }); brs.push(b); return b; };
(async () => {
  try {
    if (mode === 'snap') {
      fs.mkdirSync(out, { recursive: true }); const { page, D } = await open(await launch());
      for (const s of arg) { await seek(page, +s); await page.screenshot({ path: path.join(out, `t${(+s).toFixed(2).replace('.', '_')}.png`) }); }
      console.log(`${out}: ${arg.length}장 (전체 ${D}초)`);
    } else {
      const fps = +arg[0] || 30, J = +process.env.JOBS || 4, part = j => `${path.resolve(out)}.${j}.mp4`, list = path.resolve(out) + '.txt'; let D;
      await Promise.all([...Array(J).keys()].map(async j => {
        const o = await open(await launch()), t0 = +process.env.FROM || 0; D = Math.min(+process.env.TO || o.D, o.D) - t0; const n = Math.round(D * fps);
        const p = ff(['-f', 'image2pipe', '-framerate', fps, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', process.env.CRF || 17, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', part(j)].map(String), true);
        for (let i = Math.round(n * j / J); i < Math.round(n * (j + 1) / J); i++) {
          await seek(o.page, t0 + i / fps); const b = await o.page.screenshot({ type: 'jpeg', quality: 95 });
          if (!p.stdin.write(b)) await new Promise(r => p.stdin.once('drain', r));
        }
        p.stdin.end(); await p.done;
      }));
      fs.writeFileSync(list, [...Array(J).keys()].map(j => `file '${path.basename(part(j))}'`).join('\n'));
      await ff(['-f', 'concat', '-safe', '0', '-i', list, ...(arg[1] ? ['-ss', String(+process.env.FROM || 0), '-i', arg[1], '-c:a', 'aac', '-b:a', '192k'] : []), '-c:v', 'copy', '-t', String(D), '-movflags', '+faststart', out]).done;
      [...Array(J).keys()].forEach(j => fs.unlinkSync(part(j))); fs.unlinkSync(list); console.log(`${out}: ${D}초, ${fps}fps`);
    }
  } finally { await Promise.all(brs.map(b => b.close())); }
  if (errs.size) { console.log('경고:\n' + [...errs].join('\n')); process.exitCode = 2; }
})().catch(e => { console.error(e.message); process.exit(1); });
