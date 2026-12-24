// Visits, presence and the "send us a suggestion" banner. Loaded on every page (module, no exports).
// Talks only to the push worker's /api routes; it never touches the notification endpoints.
import { CONFIG } from '../config.js';

const API = (CONFIG.pushApi || '').replace(/\/$/, '');
const ls = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } },
};

const uid = () => (crypto.randomUUID ? crypto.randomUUID() : 'v' + Math.random().toString(36).slice(2) + Date.now().toString(36));

let visitor = ls.get('awfar-vid');
const isNew = !visitor;
if (!visitor) { visitor = uid(); ls.set('awfar-vid', visitor); }
const session = sessionStorage.getItem('awfar-sid') || uid();
sessionStorage.setItem('awfar-sid', session);

const device = /iPhone|iPad|iPod/i.test(navigator.userAgent) ? 'ios' : /Android/i.test(navigator.userAgent) ? 'android' : 'desktop';
// Our own agents and test browsers mark themselves so the daily report can leave them out of the visitor numbers
// (owner's instruction, 13 Dec 2026). The flag is sticky in this browser, and any link with ?awfar_agent=1 sets it.
const AGENT = (() => {
  try {
    return navigator.webdriver === true || ls.get('awfar-agent') === '1' || /[?&]awfar_agent=1/.test(location.search);
  } catch { return false; }
})();
if (AGENT) ls.set('awfar-agent', '1');

async function post(path, body) {
  if (!API) return null;
  const payload = JSON.stringify(body);
  // keepalive keeps the request alive if the page closes, but the browser caps such a body at 64KB,
  // so anything carrying a recorded clip goes out as a normal request
  const opts = { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: payload };
  if (payload.length < 60000) opts.keepalive = true;
  try {
    const res = await fetch(API + path, opts);
    const data = await res.json().catch(() => ({}));
    if (res.ok) return data;
    return data && data.error ? data : null;
  } catch { return null; }
}

// ---- visits ----
let lastTracked = '';
function trackVisit() {
  const path = location.hash || location.pathname || '/';
  if (path === lastTracked) return;
  lastTracked = path;
  post('/api/track', {
    visitorId: visitor, sessionId: session, path, agent: AGENT,
    referrer: document.referrer || '', isNew: isNew && !sessionStorage.getItem('awfar-tracked'),
  }).then(() => sessionStorage.setItem('awfar-tracked', '1'));
}

// ---- presence ----
function heartbeat() {
  if (document.visibilityState === 'hidden') return;
  post('/api/presence', { visitorId: visitor, path: location.hash || '/', device, userId: (sessionUser() || {}).id || null });
}

trackVisit();
heartbeat();
window.addEventListener('hashchange', trackVisit);
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') heartbeat(); });
setInterval(heartbeat, 45000);

// ---- "ابعت لنا اقتراح أو شكوى" banner ----
const BANNER_KEY = 'awfar-banner-off';
const el = (tag, props = {}, kids = []) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') n.className = v;
    else if (k === 'text') n.textContent = v;
    else if (k.startsWith('on') && typeof v === 'function') n.addEventListener(k.slice(2), v);
    else if (v != null) n.setAttribute(k, v);
  }
  for (const kid of [].concat(kids)) if (kid) n.appendChild(kid);
  return n;
};

function dialog() {
  let dlg = document.getElementById('awfar-feedback');
  if (dlg) return dlg;
  const heading = el('h2', { text: 'ابعت لنا اقتراح أو شكوى' });
  const msg = el('p', { class: 'fb-msg' });
  const kind = el('select', { class: 'fb-kind', name: 'kind' }, [
    el('option', { value: 'suggestion', text: 'اقتراح' }),
    el('option', { value: 'complaint', text: 'شكوى' }),
    el('option', { value: 'bug', text: 'مشكلة في الموقع' }),
    el('option', { value: 'other', text: 'حاجة تانية' }),
    el('option', { value: 'price', text: 'سعر غلط' }),
  ]);
  const body = el('textarea', { class: 'fb-body', rows: '4', placeholder: 'اكتب رسالتك هنا', maxlength: '4000' });
  const contact = el('input', { class: 'fb-contact', type: 'text', placeholder: 'وسيلة تواصل (اختياري)', maxlength: '200' });
  const files = el('input', { class: 'fb-files', type: 'file', accept: 'image/*', multiple: 'multiple' });
  const fileBtn = el('span', { class: 'fb-filebtn', text: 'ارفع صور' });
  const fileName = el('span', { class: 'fb-filename', text: '' });
  const fileBox = el('label', { class: 'fb-filebox' }, [fileBtn, fileName, files]);
  const thumbs = el('div', { class: 'fb-thumbs' });
  // a recorded voice note (up to a minute) or a 10-second video, next to the photos
  const rec = el('div', { class: 'fb-rec' });
  const recMsg = el('span', { class: 'fb-recmsg', text: '' });
  const audioBtn = el('button', { class: 'fb-recbtn', type: 'button', text: 'سجّل صوتك (دقيقة)' });
  const videoBtn = el('button', { class: 'fb-recbtn', type: 'button', text: 'فيديو ١٠ ثواني' });
  const audioPrev = el('div', { class: 'fb-prev' });
  const videoPrev = el('div', { class: 'fb-prev' });
  let audioClip = null;
  let videoClip = null;
  let stopActive = null;
  const canRecord = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
  // one horizontal row: the pictures button and the two record buttons side by side (they shrink, never wrap)
  const toolsRow = el('div', { class: 'fb-tools' }, [fileBox]);
  if (canRecord) toolsRow.append(audioBtn, videoBtn);
  else toolsRow.append(el('span', { class: 'fb-recmsg', text: 'التسجيل مش متاح في المتصفح ده' }));
  rec.append(audioPrev, videoPrev, recMsg);
  const submit = el('button', { class: 'fb-send', type: 'submit', text: 'ابعت' });
  const cancel = el('button', { class: 'fb-cancel', type: 'button', text: 'إلغاء', });
  const captcha = el('div', { class: 'fb-captcha' });
  let picked = [];

  files.addEventListener('change', async () => {
    picked = Array.from(files.files || []).slice(0, 3);
    thumbs.innerHTML = '';
    for (const f of picked) {
      const img = el('img', { alt: '' });
      img.src = URL.createObjectURL(f);
      thumbs.appendChild(img);
    }
    fileName.textContent = picked.length ? picked.map((f) => f.name).join('، ') : '';
    if (picked.length > 3) msg.textContent = '٣ صور بالكتير';
  });

  const clock = (ms) => { const t = Math.max(0, Math.round(ms / 1000)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); };
  const toDataUrl = (blob) => new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(r.result); r.onerror = rej; r.readAsDataURL(blob); });
  const pickMime = (kind) => {
    const cands = kind === 'video'
      ? ['video/webm;codecs=vp8,opus', 'video/webm;codecs=vp9,opus', 'video/webm', 'video/mp4']
      : ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg'];
    for (const c of cands) { try { if (window.MediaRecorder.isTypeSupported(c)) return c; } catch (e) { /* next */ } }
    return '';
  };
  function startRec(kind) {
    if (!canRecord || stopActive) return;
    const isVideo = kind === 'video';
    const maxMs = isVideo ? 10000 : 60000;
    const btn = isVideo ? videoBtn : audioBtn;
    const other = isVideo ? audioBtn : videoBtn;
    const prev = isVideo ? videoPrev : audioPrev;
    const setClip = (clip) => { if (isVideo) videoClip = clip; else audioClip = clip; };
    const clear = () => { const old = isVideo ? videoClip : audioClip; if (old && old.url) URL.revokeObjectURL(old.url); setClip(null); prev.textContent = ''; };
    recMsg.textContent = '';
    clear();
    btn.disabled = true; other.disabled = true;
    let cancelled = false;
    let stream = null;
    let mr = null;
    let tick = null;
    let hard = null;
    const finish = () => {
      if (tick) clearInterval(tick);
      if (hard) clearTimeout(hard);
      if (stream) { try { stream.getTracks().forEach((t) => t.stop()); } catch (e) { /* gone */ } }
      btn.disabled = false; other.disabled = false; stopActive = null;
    };
    const live = el('div', { class: 'fb-live' });
    const cam = isVideo ? el('video', { class: 'fb-cam', autoplay: '', muted: '', playsinline: '' }) : null;
    const count = el('span', { class: 'fb-count', text: clock(0) + ' / ' + clock(maxMs) });
    const stopBtn = el('button', { class: 'fb-stop', type: 'button', text: 'وقّف' });
    const cancelBtn = el('button', { class: 'fb-x', type: 'button', text: 'إلغاء' });
    if (cam) live.append(cam);
    live.append(el('span', { class: 'fb-dot' }), count, stopBtn, cancelBtn);
    prev.textContent = ''; prev.append(live);
    stopActive = () => { cancelled = true; try { if (mr) mr.stop(); } catch (e) { /* not started */ } finish(); prev.textContent = ''; };
    cancelBtn.addEventListener('click', () => { if (stopActive) stopActive(); });
    stopBtn.addEventListener('click', () => { try { if (mr) mr.stop(); } catch (e) { /* not started */ } });
    navigator.mediaDevices.getUserMedia(isVideo ? { audio: true, video: { facingMode: 'user', width: { ideal: 640 } } } : { audio: true })
      .then((s) => {
        stream = s;
        if (cam) cam.srcObject = s;
        const mime = pickMime(kind);
        try { mr = new MediaRecorder(s, mime ? { mimeType: mime } : undefined); }
        catch (e) { finish(); prev.textContent = ''; recMsg.textContent = 'التسجيل مش مدعوم في المتصفح ده'; return; }
        const chunks = [];
        const started = Date.now();
        mr.addEventListener('dataavailable', (e) => { if (e.data && e.data.size) chunks.push(e.data); });
        mr.addEventListener('stop', () => {
          const ms = Math.min(Date.now() - started, maxMs);
          finish();
          if (cancelled) return;
          const type = String(mr.mimeType || mime || (isVideo ? 'video/webm' : 'audio/webm')).split(';')[0];
          const blob = new Blob(chunks, { type });
          if (!blob.size) { prev.textContent = ''; recMsg.textContent = 'التسجيل فاضي، جرب تاني'; return; }
          const url = URL.createObjectURL(blob);
          setClip({ blob, ms, url, type });
          const player = isVideo
            ? el('video', { class: 'fb-clip', src: url, controls: 'controls', playsinline: '' })
            : el('audio', { class: 'fb-clip', src: url, controls: 'controls' });
          const del = el('button', { class: 'fb-x', type: 'button', text: 'امسح' });
          del.addEventListener('click', () => { clear(); recMsg.textContent = ''; });
          prev.textContent = '';
          prev.append(el('div', { class: 'fb-clipbox' }, [player, el('span', { class: 'fb-cliplen', text: (isVideo ? 'فيديو ' : 'تسجيل ') + clock(ms) }), del]));
        });
        tick = setInterval(() => { count.textContent = clock(Date.now() - started) + ' / ' + clock(maxMs); }, 200);
        hard = setTimeout(() => { try { mr.stop(); } catch (e) { /* already stopped */ } }, maxMs);
        mr.start();
      })
      .catch((e) => {
        finish(); prev.textContent = '';
        recMsg.textContent = e && (e.name === 'NotAllowedError' || e.name === 'SecurityError')
          ? 'لازم تسمح للموقع بالميكروفون' + (isVideo ? ' والكاميرا' : '')
          : 'مقدرناش نفتح ' + (isVideo ? 'الكاميرا' : 'الميكروفون');
      });
  }
  audioBtn.addEventListener('click', () => startRec('audio'));
  videoBtn.addEventListener('click', () => startRec('video'));

  const form = el('form', { class: 'fb-form' }, [kind, body, contact, toolsRow, thumbs, rec, captcha, el('div', { class: 'fb-actions' }, [submit, cancel]), msg]);
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!body.value.trim()) { msg.textContent = 'اكتب الرسالة الأول'; return; }
    submit.disabled = true; msg.textContent = 'بيتبعت...';
    try {
      if (reportOffer) {
        // The corrected price travels inside the note: the report endpoint's body is fixed, and a field it does not
        // know could be rejected (17 Dec 2026).
        const rp = Number(rightPrice.value);
        const noteText = [body.value.trim(), rp > 0 ? 'السعر الصحيح: ' + rp : ''].filter(Boolean).join(' | ');
        const out = await post('/api/report', { offerId: reportOffer.id, offerName: reportOffer.name, store: reportOffer.store || null, price: reportOffer.price || null, printedPrice: reportOffer.printedPrice || null, note: noteText, userId: (sessionUser() || {}).id || null, visitorId: visitor });
        if (!out) { msg.textContent = 'مقدرناش نبعت، جرب تاني'; submit.disabled = false; return; }
        msg.textContent = 'وصلنا، شكرًا!';
        setTimeout(() => dlg.close(), 1200);
        form.reset(); reportOffer = null; submit.disabled = false; return;
      }
      if (stopActive) { msg.textContent = 'خلّي التسجيل يخلص أو اضغط وقّف الأول'; submit.disabled = false; return; }
      const images = [];
      for (const f of picked) images.push(await shrink(f));
      const token = (document.querySelector('#awfar-feedback [name="cf-turnstile-response"]') || {}).value || '';
      const out = await post('/api/ticket', {
        kind: kind.value, body: body.value.trim(), contact: contact.value.trim(),
        images, turnstileToken: token, visitorId: visitor,
        audio: audioClip ? await toDataUrl(audioClip.blob) : null,
        video: videoClip ? await toDataUrl(videoClip.blob) : null,
        // the recorder's own timing: a webm file's cluster timecodes under-report the length
        audioMs: audioClip ? audioClip.ms : null,
        videoMs: videoClip ? videoClip.ms : null,
      });
      if (!out) { msg.textContent = 'مقدرناش نبعت، جرب تاني'; submit.disabled = false; return; }
      if (out.error === 'captcha') { msg.textContent = 'لازم تأكد إنك مش روبوت'; submit.disabled = false; return; }
      if (out.error === 'media-duration') { msg.textContent = 'التسجيل أطول من المسموح — الصوت دقيقة واحدة، والفيديو ١٠ ثواني'; submit.disabled = false; return; }
      if (out.error === 'media-size') { msg.textContent = 'حجم التسجيل كبير، جرب تسجيل أقصر'; submit.disabled = false; return; }
      if (out.error === 'media-type' || out.error === 'media-upload') { msg.textContent = 'مقدرناش نرفع التسجيل، جرب تاني'; submit.disabled = false; return; }
      msg.textContent = 'وصلتنا، شكرًا!';
      setTimeout(() => dlg.close(), 1200);
      form.reset(); picked = []; thumbs.innerHTML = '';
      if (audioClip && audioClip.url) URL.revokeObjectURL(audioClip.url);
      if (videoClip && videoClip.url) URL.revokeObjectURL(videoClip.url);
      audioClip = null; videoClip = null; audioPrev.textContent = ''; videoPrev.textContent = '';
    } catch { msg.textContent = 'مقدرناش نبعت، جرب تاني'; }
    submit.disabled = false;
  });

  dlg = el('dialog', { id: 'awfar-feedback', class: 'fb-dlg' }, [heading, form]);
  const softClose = () => {
    const hasMedia = !!(audioClip || videoClip || stopActive);
    if ((body.value.trim() || picked.length || hasMedia) && !confirm('فيه محتوى مكتوب. تقفل من غير ما تبعته؟')) return;
    if (stopActive) stopActive();
    dlg.close();
  };
  dlg.addEventListener('click', (e) => { if (e.target === dlg) softClose(); });
  dlg.addEventListener('cancel', (e) => { e.preventDefault(); softClose(); });
  cancel.addEventListener('click', (e) => { e.preventDefault(); softClose(); });
  document.body.appendChild(dlg);
  mountCaptcha(captcha);
  return dlg;
}

/** One dialog for both: a general suggestion/complaint, or a report on one offer. */
let reportOffer = null;
function openDialog(opts = {}) {
  const dlg = dialog();
  reportOffer = opts.report || null;
  const heading = dlg.querySelector('h2');
  const kind = dlg.querySelector('.fb-kind');
  const msg = dlg.querySelector('.fb-msg');
  const body = dlg.querySelector('.fb-body');
  if (msg) msg.textContent = '';
  if (heading) heading.textContent = reportOffer ? 'بلّغ عن سعر غلط' : 'ابعت لنا اقتراح أو شكوى';
  if (kind) kind.value = reportOffer ? 'price' : 'suggestion';
  if (body) body.placeholder = reportOffer ? 'إيه الغلط في السعر؟ (اختياري)' : 'اكتب رسالتك هنا';
  // The report has to name its subject: the owner's survey found a form that never said which product it was about.
  let sum = dlg.querySelector('.fb-offer');
  if (!sum) {
    sum = document.createElement('div');
    sum.className = 'fb-offer';
    const f = dlg.querySelector('.fb-form');
    if (f) f.insertBefore(sum, f.firstChild);
  }
  // In report mode the type select said «سعر غلط» as if it were a label, with its dropdown arrow reading as a stray
  // glyph (owner's report, 17 Dec 2026): the report is already about a price, so the select goes and a real
  // «السعر الصحيح» field takes its place.
  const rightPrice = (() => {
    let inp = dlg.querySelector('.fb-right-price');
    if (!inp) {
      // text + inputmode=decimal, not type=number: the number input's spinner read as a stray glyph beside the
      // field (owner's report, 17 Dec 2026), and a decimal keypad is what the field needs on a phone.
      inp = el('input', { class: 'fb-right-price', type: 'text', inputmode: 'decimal', autocomplete: 'off', maxlength: '10', placeholder: 'السعر الصحيح (اختياري)' });
      const f = dlg.querySelector('.fb-form');
      if (f) f.insertBefore(inp, f.firstChild);
    }
    return inp;
  })();
  if (reportOffer) {
    const bits = [reportOffer.name, reportOffer.store, reportOffer.price ? reportOffer.price + ' ج.م' : null].filter(Boolean);
    sum.textContent = bits.join(' — ');
    sum.style.cssText = 'margin:0 0 10px;font-weight:600;font-size:14px;line-height:1.6';
    sum.style.display = '';
    rightPrice.style.display = '';
    if (kind) kind.style.display = 'none';
  } else {
    sum.textContent = '';
    sum.style.display = 'none';
    rightPrice.style.display = 'none';
    if (kind) kind.style.display = '';
  }
  const cap = dlg.querySelector('.fb-captcha');
  if (cap) cap.style.display = reportOffer ? 'none' : '';
  dlg.showModal();
  return dlg;
}

/** Downscale in the browser before uploading: max 1400px on the long side, JPEG ~0.72. */
function shrink(file) {
  return new Promise((resolve) => {
    const img = new Image();
    img.onload = () => {
      const scale = Math.min(1, 1400 / Math.max(img.width, img.height));
      const c = document.createElement('canvas');
      c.width = Math.round(img.width * scale);
      c.height = Math.round(img.height * scale);
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      resolve(c.toDataURL('image/jpeg', 0.72));
    };
    img.onerror = () => resolve('');
    img.src = URL.createObjectURL(file);
  });
}

function mountCaptcha(host) {
  if (!CONFIG.turnstileSiteKey) return;
  const s = document.createElement('script');
  s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
  s.async = true;
  s.onload = () => {
    if (window.turnstile) window.turnstile.render(host, { sitekey: CONFIG.turnstileSiteKey, theme: 'auto', language: 'ar' });
  };
  document.head.appendChild(s);
}

/** An owner who already had notifications on (before admin subscriptions existed) gets linked
 *  the moment they open the site: re-post the existing subscription with their session token. */
async function linkAdminPush() {
  try {
    if (!(await isAdmin())) return;
    const m = await import('./push.js');
    if ((await m.getState()) !== 'on') return;
    await m.resync();
  } catch { /* best effort: notifications still work for stores */ }
}

async function banner() {
  if (ls.get(BANNER_KEY) === '1') return;
  // the owner keeps the banner; everyone else finds the same entry in the account menu instead
  if (!(await isAdmin())) { const old = document.getElementById('awfar-banner'); if (old) old.remove(); return; }
  const main = document.getElementById('main');
  if (!main || document.getElementById('awfar-banner')) return;
  if (!/^#\/(offers|cosmetics|magazines)?$/.test(location.hash || '#/offers')) return;
  const box = el('div', { id: 'awfar-banner', class: 'fb-banner' }, [
    el('span', { text: 'عندك اقتراح أو شكوى؟' }),
    el('button', { type: 'button', text: 'ابعت لنا', onclick: () => openDialog() }),
    el('button', { type: 'button', class: 'fb-x', 'aria-label': 'إغلاق', text: '×', onclick: () => { ls.set(BANNER_KEY, '1'); box.remove(); } }),
  ]);
  main.insertBefore(box, main.firstChild);
}

// The card's tool row calls this to open the same dialog for its own offer (owner's order, 17 Dec 2026).
window.awfarReport = (id, name, store, price) => openDialog({ report: { id, name, store: store || null, price: price || null } });

// ---- "بلّغ عن سعر غلط" on the offer page ----
function reportButton() {
  const m = /^#\/offer\/(.+)$/.exec(location.hash || '');
  if (!m || document.getElementById('awfar-report')) return;
  const id = decodeURIComponent(m[1]);
  const main = document.getElementById('main');
  if (!main) return;
  const btn = el('button', { id: 'awfar-report', class: 'fb-report', type: 'button', text: 'بلّغ عن سعر غلط' });
  btn.addEventListener('click', () => openDialog({ report: { id, name: document.title } }));
  const anchor = Array.from(main.querySelectorAll('button')).find((b) => /المصدر|source/i.test(b.textContent || ''));
  if (anchor && anchor.parentElement) anchor.parentElement.insertBefore(btn, anchor.nextSibling);
  else main.appendChild(btn);
}

let mo = null;
let moT = 0;
// the offer page's action row: one size, one shape, icons only - the label becomes title + aria-label
function normalizeActions() {
  for (const b of document.querySelectorAll('.detail .actions.wide .btn')) {
    if (b.classList.contains('primary')) continue;
    const lbl = b.querySelector('.lbl');
    const txt = lbl ? String(lbl.textContent || '').trim() : '';
    if (!txt) continue;
    if (!b.getAttribute('title')) b.setAttribute('title', txt);
    if (!b.getAttribute('aria-label')) b.setAttribute('aria-label', txt);
  }
}
function refresh() {
  banner();
  linkAdminPush();
  /* offer-page report button removed: reporting now comes from the card flag only */
  cardReports();
  normalizeActions();
}
refresh();
window.addEventListener('hashchange', () => setTimeout(refresh, 60));
document.addEventListener('DOMContentLoaded', () => {
  refresh();
  mo = new MutationObserver(() => { clearTimeout(moT); moT = setTimeout(refresh, 120); });
  const main = document.getElementById('main');
  if (main) mo.observe(main, { childList: true, subtree: true });
});

// ---- owner-only entry in the account menu ----
// The database decides: is_admin() is called with the signed-in user's own token. Nothing here
// compares emails in the browser, and nothing is rendered when the function says no.
var adminCache = null; // { token, ok } — var so an early refresh() cannot hit the temporal dead zone
function sessionToken() {
  try {
    const ref = (String(CONFIG.supabaseUrl || '').match(/\/\/([a-z0-9]+)\./) || [])[1];
    if (!ref) return '';
    const raw = ls.get('sb-' + ref + '-auth-token');
    if (!raw) return '';
    const j = JSON.parse(raw);
    return (j && (j.access_token || (j.currentSession && j.currentSession.access_token))) || '';
  } catch { return ''; }
}

function sessionUser() {
  try {
    const ref = (String(CONFIG.supabaseUrl || '').match(/\/\/([a-z0-9]+)\./) || [])[1];
    if (!ref) return null;
    const raw = ls.get('sb-' + ref + '-auth-token');
    if (!raw) return null;
    const j = JSON.parse(raw);
    const u = (j && (j.user || (j.currentSession && j.currentSession.user))) || null;
    return u && u.id ? u : null;
  } catch { return null; }
}

async function isAdmin() {
  const token = sessionToken();
  if (!token) { adminCache = null; return false; }
  if (adminCache && adminCache.token === token) return adminCache.ok;
  try {
    const res = await fetch(String(CONFIG.supabaseUrl || '').replace(/\/$/, '') + '/rest/v1/rpc/is_admin', {
      method: 'POST',
      headers: { apikey: CONFIG.supabaseAnonKey, Authorization: 'Bearer ' + token, 'Content-Type': 'application/json' },
      body: '{}',
    });
    const ok = res.ok ? (await res.json()) === true : false;
    adminCache = { token, ok };
    return ok;
  } catch { adminCache = { token, ok: false }; return false; }
}

const CHAT_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-8.5 8.4H8l-4 3v-6.2A8.4 8.4 0 0 1 12.5 3 8.4 8.4 0 0 1 21 11.5Z"/></svg>';

async function addMenuItem() {
  const dlg = document.getElementById('menu');
  if (!dlg || !dlg.open) return;
  const admin = await isAdmin();
  const id = admin ? 'awfar-admin-item' : 'awfar-feedback-item';
  const otherId = admin ? 'awfar-feedback-item' : 'awfar-admin-item';
  const stale = document.getElementById(otherId);
  if (stale) stale.remove();
  if (document.getElementById(id)) return;
  const entries = dlg.querySelectorAll('.mitem');
  if (!entries.length) return;
  const last = entries[entries.length - 1];
  if (!last || !last.parentNode) return;
  const btn = document.createElement('button');
  btn.id = id;
  btn.type = 'button';
  btn.className = last.className;
  if (admin) {
    const ic = last.querySelector('svg');
    if (ic) btn.appendChild(ic.cloneNode(true));
  } else {
    btn.innerHTML = CHAT_ICON;
  }
  const label = document.createElement('span');
  label.textContent = admin ? 'لوحة التحكم' : 'اقتراح أو شكوى';
  btn.appendChild(label);
  btn.addEventListener('click', () => {
    dlg.close();
    if (admin) location.hash = '#/admin';
    else openDialog();
  });
  last.parentNode.insertBefore(btn, last);
}

const menuEl = document.getElementById('menu');
if (menuEl) new MutationObserver(() => { addMenuItem(); }).observe(menuEl, { attributes: true, attributeFilter: ['open'], childList: true, subtree: true });

// ---- a report flag on every offer card (not only on the offer page) ----
const FLAG_ICON = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9.5v4"/><path d="M12 17.2h.01"/></svg>';
function cardReports() {
  const cards = document.querySelectorAll('article.card[data-id]');
  for (const card of cards) {
    if (card.querySelector('.card-report')) continue;
    // app.js's own toolRow renders «بلّغ عن سعر غلط» (17 Dec 2026). Injecting a second one put two identical flags
    // side by side in every card (owner's survey report): a card that already has one in its tool row is left alone.
    const rowTools = card.querySelector('.tools');
    if (rowTools && rowTools.querySelector('[aria-label="بلّغ عن سعر غلط"]')) continue;
    const id = card.getAttribute('data-id');
    if (!id) continue;
    // the thumb is a <div> on sheet cards but the <img> itself on photo cards: a button appended to an
    // <img> is never rendered (0x0), so fall back to the card there and let CSS place it top-left.
    const thumbEl = card.querySelector('.thumb');
    const thumb = (thumbEl && thumbEl.tagName !== 'IMG') ? thumbEl : card;
    const nameEl = card.querySelector('.name');
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'card-report';
    btn.setAttribute('aria-label', 'بلّغ عن سعر غلط');
    btn.title = 'بلّغ عن سعر غلط';
    btn.innerHTML = FLAG_ICON;
    const num = (sel) => {
      const el2 = card.querySelector(sel);
      const t = el2 ? String(el2.textContent || '').replace(/[\u0660-\u0669]/g, (d) => String(d.charCodeAt(0) - 0x0660)).replace(/[^\d.]/g, '') : '';
      const v = parseFloat(t);
      return Number.isFinite(v) && v > 0 ? v : null;
    };
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      const storeEl = card.querySelector('.store');
      openDialog({
        report: {
          id,
          name: (nameEl ? nameEl.textContent : document.title).trim(),
          store: storeEl ? storeEl.textContent.trim() : null,
          price: num('.price'),
          printedPrice: num('.old'),
        },
      });
    });
    // In the card's own tool row, beside cart / source / compare / share: an icon in the row reads as an action,
    // where the same flag floating over the picture read as a warning about the offer (owner, 12 Dec 2026).
    const tools = card.querySelector('.tools');
    if (tools) { btn.className = 'card-report ibtn tool'; tools.appendChild(btn); }
    else thumb.appendChild(btn);
  }
  // the offer page itself has no card of its own: the same flag sits in its row of action buttons,
  // first in the row, drawn like the buttons beside it (icon plus a short label)
  const row = document.querySelector('.detail .actions.wide');
  const heroId = (/^#\/offer\/(.+)$/.exec(location.hash || '') || [])[1];
  if (row && heroId && !row.querySelector('.report-btn')) {
    const hb = document.createElement('button');
    hb.type = 'button';
    hb.className = 'btn report-btn';
    hb.setAttribute('aria-label', 'بلّغ عن سعر غلط');
    hb.title = 'بلّغ عن سعر غلط';
    hb.innerHTML = FLAG_ICON; // icon only: the text lives in title + aria-label, like the rest of the row
    const txt = (sel) => { const e2 = document.querySelector('.detail ' + sel); return e2 ? e2.textContent.trim() : null; };
    const numOf = (sel) => {
      const e2 = document.querySelector('.detail ' + sel);
      const t2 = e2 ? String(e2.textContent || '').replace(/[\u0660-\u0669]/g, (d) => String(d.charCodeAt(0) - 0x0660)).replace(/[^\d.]/g, '') : '';
      const v = parseFloat(t2);
      return Number.isFinite(v) && v > 0 ? v : null;
    };
    hb.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      openDialog({ report: { id: decodeURIComponent(heroId), name: (document.querySelector('.detail h1') || {}).textContent || document.title, store: txt('.store'), price: numOf('.price'), printedPrice: numOf('.old') } });
    });
    row.prepend(hb);
  }
}

// ---- a message from the owner to members, shown inside the app for signed-in users ----
// The row is readable only by the member it was addressed to (RLS), so a visitor never sees it.
const BC_KEY = 'awfar-bcast-seen';
async function showBroadcast() {
  const tok = sessionToken();
  if (!tok || !CONFIG.supabaseUrl) return;
  try {
    const base = String(CONFIG.supabaseUrl).replace(/\/$/, '');
    const res = await fetch(base + '/rest/v1/broadcasts?select=id,title,body,url&order=created_at.desc&limit=1', {
      headers: { apikey: CONFIG.supabaseAnonKey, Authorization: 'Bearer ' + tok },
    });
    if (!res.ok) return;
    const rows = await res.json().catch(() => []);
    const b = Array.isArray(rows) ? rows[0] : null;
    if (!b || !b.id) return;
    let seen = '';
    try { seen = localStorage.getItem(BC_KEY) || ''; } catch { /* private mode */ }
    if (seen === b.id) return;
    const old = document.getElementById('awfar-bcast');
    if (old) old.remove();
    const main = document.getElementById('main');
    if (!main || !main.parentNode) return;
    const bar = el('div', { id: 'awfar-bcast', class: 'bcast' }, [
      el('div', { class: 'bcast-txt' }, [el('strong', { text: b.title }), el('p', { text: b.body })]),
      b.url ? el('a', {
        class: 'bcast-go', href: b.url, text: 'اعرف أكتر',
        // a bar that points at the page you are already on looks broken: open the notifications dialog instead
        onclick: (e) => { if (!b.url || b.url === (location.hash || '#/offers')) { e.preventDefault(); if (window.awfarOpenNotify) window.awfarOpenNotify(); } },
      }) : null,
      el('button', {
        class: 'bcast-x', type: 'button', 'aria-label': 'إغلاق', text: '×',
        onclick: () => { try { localStorage.setItem(BC_KEY, b.id); } catch { /* ignore */ } bar.remove(); },
      }),
    ]);
    main.parentNode.insertBefore(bar, main);
  } catch { /* a message bar is never worth an error on screen */ }
}
setTimeout(showBroadcast, 2500);
window.addEventListener('hashchange', () => setTimeout(showBroadcast, 900));
