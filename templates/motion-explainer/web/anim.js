// 장면 단계 애니메이션: data-s(등장 단계), data-o(퇴장 단계), data-a(fade|pop|left|grow|draw|zoom), data-count(숫자 올리기)
const E = {
  out: t => 1 - Math.pow(1 - t, 3),
  back: t => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
};
function fmt(el, v) {
  const dec = +(el.dataset.dec || 0);
  let s = dec ? v.toFixed(dec) : Math.round(v).toLocaleString('en-US');
  return (el.dataset.pre || '') + s + (el.dataset.suf || '');
}
function apply(el, p) {
  const a = el.dataset.a || 'fade';
  const e = E.out(p), b = E.back(p);
  el.style.visibility = p <= 0 ? 'hidden' : 'visible';
  if (a === 'grow') { el.style.opacity = 1; el.style.transformOrigin = 'left center'; el.style.transform = `scaleX(${e})`; }
  else if (a === 'growy') { el.style.opacity = 1; el.style.transformOrigin = 'center bottom'; el.style.transform = `scaleY(${e})`; }
  else if (a === 'draw') { el.style.opacity = 1; const L = el.getTotalLength ? el.getTotalLength() : 2000; el.style.strokeDasharray = L; el.style.strokeDashoffset = L * (1 - e); }
  else if (a === 'pop') { el.style.opacity = Math.min(1, p * 2); el.style.transform = `scale(${0.55 + 0.45 * b})`; }
  else if (a === 'left') { el.style.opacity = e; el.style.transform = `translateX(${(1 - e) * -80}px)`; }
  else if (a === 'right') { el.style.opacity = e; el.style.transform = `translateX(${(1 - e) * 80}px)`; }
  else if (a === 'zoom') { el.style.opacity = e; el.style.transform = `scale(${1.25 - 0.25 * e})`; }
  else if (a === 'none') { el.style.opacity = p > 0 ? 1 : 0; }
  else { el.style.opacity = e; el.style.transform = `translateY(${(1 - e) * 50}px)`; }
  const cs = el.dataset.count !== undefined ? [el] : el.querySelectorAll('[data-count]');
  cs.forEach(c => c.textContent = fmt(c, +c.dataset.count * (p >= 1 ? 1 : E.out(p))));
}
window.setState = function (k, p) {
  document.querySelectorAll('[data-s]').forEach(el => {
    const s = +el.dataset.s, o = el.dataset.o !== undefined ? +el.dataset.o : 1e9;
    let v = s < k ? 1 : s === k ? p : 0;
    if (o < k) v = 0; else if (o === k) v = Math.min(v, 1 - p);
    if (o <= k && (el.dataset.a === 'grow' || el.dataset.a === 'growy' || el.dataset.a === 'draw')) { el.style.opacity = o < k ? 0 : 1 - E.out(p); el.style.visibility = o < k ? 'hidden' : 'visible'; return; }
    apply(el, v);
  });
  document.querySelectorAll('[data-glow]').forEach(el => {
    const g = +el.dataset.glow; const on = g < k ? 1 : g === k ? p : 0;
    el.style.boxShadow = on ? `0 0 0 ${6 * on}px var(--y), 0 0 ${50 * on}px rgba(255,210,63,${.6 * on})` : '';
  });
};
document.addEventListener('DOMContentLoaded', () => window.setState(0, 0));
