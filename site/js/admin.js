// Owner dashboard at #/admin. Everything here is gated twice: the worker verifies the session token with
// Supabase Auth and then checks the admins table, and the database enforces the same table through RLS.
// Nothing in this file decides who is an admin on its own.
import { CONFIG } from '../config.js';

const API = (CONFIG.pushApi || '').replace(/\/$/, '');
const h = (tag, props = {}, kids = []) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') n.className = v;
    else if (k === 'text') n.textContent = v;
    else if (k === 'html') n.innerHTML = v;
    else if (k.startsWith('on') && typeof v === 'function') n.addEventListener(k.slice(2), v);
    else if (v != null && v !== false) n.setAttribute(k, v === true ? '' : v);
  }
  for (const kid of [].concat(kids)) if (kid) n.appendChild(typeof kid === 'string' ? document.createTextNode(kid) : kid);
  return n;
};
const money = (n) => (n === null || n === undefined || n === '' || !Number.isFinite(+n) ? '—' : (+n).toLocaleString('en-US', { maximumFractionDigits: 2 }));
const dayLabel = (d) => new Date(d + 'T00:00:00').toLocaleDateString('ar-EG', { day: '2-digit', month: '2-digit' });

let client = null;
let session = null;

function loadLib() {
  if (window.supabase && window.supabase.createClient) return Promise.resolve();
  return new Promise((res, rej) => {
    const s = document.createElement('script');
    s.src = 'vendor/supabase.js';
    s.onload = res; s.onerror = rej;
    document.head.appendChild(s);
  });
}

async function auth() {
  await loadLib();
  client = window.supabase.createClient(CONFIG.supabaseUrl, CONFIG.supabaseAnonKey, { auth: { persistSession: true, autoRefreshToken: true } });
  const { data } = await client.auth.getSession();
  session = data && data.session ? data.session : null;
  return session;
}

async function api(path, opts = {}) {
  const res = await fetch(API + path, {
    ...opts,
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${session.access_token}`, ...(opts.headers || {}) },
  });
  const body = await res.json().catch(() => null);
  return { ok: res.ok, status: res.status, body };
}

const TABS = [
  ['stats', 'الإحصائيات'],
  ['users', 'المستخدمون'],
  ['inbox', 'الرسائل'],
  ['reports', 'بلاغات الأسعار'],
  ['maint', 'وضع الصيانة'],
  ['broadcast', 'رسالة للأعضاء'],
];

export async function mountAdmin(root) {
  root.append(h('p', { class: 'adm-load', text: 'جارٍ التحقق...' }));
  try {
    const s = await auth();
    root.textContent = '';
    if (!s) {
      root.append(
        h('div', { class: 'adm-gate' }, [
          h('h1', { text: 'لوحة التحكم' }),
          h('p', { text: 'الصفحة دي للمالك بس. سجّل دخول بحسابك من القائمة أول.' }),
          h('a', { class: 'adm-btn', href: '#/offers', text: 'رجوع للموقع' }),
        ]),
      );
      return;
    }
    // the server is the authority: ask it before drawing anything
    const probe = await api('/api/admin/users?per=1');
    if (!probe.ok) {
      root.append(h('div', { class: 'adm-gate' }, [h('h1', { text: 'مش مسموح' }), h('p', { text: `الحساب ${s.user.email} مش أدمن.` }), h('a', { class: 'adm-btn', href: '#/offers', text: 'رجوع للموقع' })]));
      return;
    }
    const shell = h('div', { class: 'adm' });
    const tabs = h('nav', { class: 'adm-tabs' });
    const panel = h('section', { class: 'adm-panel' });
    shell.append(h('header', { class: 'adm-head' }, [h('h1', { text: 'لوحة التحكم' }), h('span', { class: 'adm-who', text: s.user.email })]), tabs, panel);
    root.append(shell);
    const views = { stats: statsView, users: usersView, inbox: inboxView, reports: reportsView, maint: maintView, broadcast: broadcastView };
    const show = (id) => {
      tabs.querySelectorAll('button').forEach((b) => b.classList.toggle('on', b.dataset.id === id));
      panel.textContent = '';
      panel.append(h('p', { class: 'adm-load', text: 'جارٍ التحميل...' }));
      views[id](panel).catch((e) => { panel.textContent = ''; panel.append(h('p', { class: 'adm-err', text: 'تعذر التحميل: ' + (e && e.message || e) })); });
      // keep the address on the tab that is open; replaceState fires no hashchange, so the view is not re-mounted
      try { history.replaceState(null, '', id === 'stats' ? '#/admin' : '#/admin/' + id); } catch { /* older browsers */ }
    };
    for (const [id, label] of TABS) tabs.append(h('button', { type: 'button', 'data-id': id, text: label, onclick: () => show(id) }));
    const want = (/^#\/admin\/([a-z]+)/.exec(location.hash) || [])[1];
    show(views[want] ? want : 'stats');
  } catch (e) {
    root.textContent = '';
    root.append(h('p', { class: 'adm-err', text: 'تعذر فتح اللوحة: ' + (e && e.message || e) }));
  }
}

/** The maintenance switch. Its state lives in app_settings, so one press reaches every device. */
async function maintCard() {
  let st = { on: false };
  try {
    const res = await client.from('app_settings').select('value').eq('key', 'maintenance');
    const row = res && res.data && res.data.length ? res.data[0] : null;
    st = (row && row.value) || { on: false };
  } catch { st = { on: false }; }
  const on = !!st.on;
  const msg = h('input', { class: 'adm-search', type: 'text', maxlength: '300', placeholder: 'رسالة الصيانة (تظهر للزائر)', value: st.message || '' });
  const until = h('input', { class: 'adm-search', type: 'datetime-local', value: st.until ? new Date(st.until).toISOString().slice(0, 16) : '' });
  const info = h('span', { class: 'adm-note', text: on ? 'الموقع متوقف للزوار دلوقتي — إنت شايفه عادي' : 'الموقع شغال عادي' });
  const btn = h('button', { class: 'adm-mini ' + (on ? '' : 'danger'), type: 'button', text: on ? 'تفعيل الموقع' : 'تعطيل الموقع' });
  btn.addEventListener('click', async () => {
    if (!on && !confirm('الموقع هيتقفل لكل الزوار لحد ما تفعّله تاني. متأكد؟')) return;
    btn.disabled = true;
    const out = await api('/api/admin/maintenance', { method: 'POST', body: JSON.stringify({ on: !on, message: msg.value.trim(), until: until.value || null }) });
    btn.disabled = false;
    const nowOn = !!(out.body && out.body.state && out.body.state.on);
    info.textContent = out.ok ? (nowOn ? 'الموقع اتقفل للزوار — إنت بس اللي شايفه' : 'الموقع رجع شغال للكل') : 'مقدرناش نغيّر الوضع';
    if (out.ok) { const p = btn.closest('.adm-maint'); if (p) { const fresh = await maintCard(); p.replaceWith(fresh); } }
  });
  return h('div', { class: 'adm-maint' }, [
    h('div', { class: 'adm-tools' }, [h('h3', { text: 'وضع الصيانة' }), info]),
    h('div', { class: 'adm-form' }, [msg, until]),
    h('div', { class: 'adm-tools' }, [btn]),
  ]);
}

/** The list behind the notifications card: who has it on, on what, and when it was last seen. */
/** A searchable list behind a stat card: same sheet shell as the notifications list. */
function listSheet(title, head, rows, sum) {
  const dlg = h('dialog', { class: 'adm-sheet' });
  const search = h('input', { class: 'adm-search', type: 'search', placeholder: 'دوّر…' });
  const box = h('div', { class: 'adm-sheet-body' });
  const tbody = h('tbody');
  const draw = () => {
    const q = search.value.trim().toLowerCase();
    tbody.textContent = '';
    const hit = rows.filter((r) => !q || r.join(' ').toLowerCase().indexOf(q) >= 0);
    if (!hit.length) { tbody.append(h('tr', {}, [h('td', { colspan: String(head.length), class: 'adm-note', text: 'مفيش نتائج' })])); return; }
    for (const r of hit) tbody.append(h('tr', {}, r.map((c) => h('td', { text: c == null || c === '' ? '—' : String(c) }))));
  };
  search.addEventListener('input', draw);
  // tapping a row marks it and keeps the mark while the table is swiped sideways; tapping it again clears it
  tbody.addEventListener('click', (e) => {
    const tr = e.target && e.target.closest ? e.target.closest('tr') : null;
    if (!tr || !tbody.contains(tr)) return;
    const wasOn = tr.classList.contains('adm-row-sel');
    tbody.querySelectorAll('tr.adm-row-sel').forEach((x) => x.classList.remove('adm-row-sel'));
    if (!wasOn) tr.classList.add('adm-row-sel');
  });
  draw();
  box.append(h('table', { class: 'adm-table' }, [h('thead', {}, [h('tr', {}, head.map((x) => h('th', { text: x })))]), tbody]));
  dlg.append(
    h('div', { class: 'adm-sheet-head' }, [h('h3', { text: title }), h('button', { class: 'adm-mini', type: 'button', text: 'إغلاق', onclick: () => dlg.close() })]),
    sum ? h('p', { class: 'adm-sheet-sum', text: sum }) : null,
    search,
    box,
  );
  document.body.appendChild(dlg);
  dlg.addEventListener('close', () => dlg.remove());
  dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
  dlg.showModal();
  return dlg;
}

function subsSheet(list) {
  const rows = Array.isArray(list) ? list : [];
  const accounts = rows.filter((r) => r.uid).length;
  const devices = rows.reduce((n, r) => n + (Number(r.devices) || 0), 0);
  const dlg = h('dialog', { class: 'adm-sheet' });
  const search = h('input', { class: 'adm-search', type: 'search', placeholder: 'دوّر بالاسم أو الرقم أو نوع الجهاز' });
  const box = h('div', { class: 'adm-sheet-body' });
  const draw = () => {
    const q = search.value.trim().toLowerCase();
    box.textContent = '';
    const hit = rows.filter((r) => !q
      || String(r.name || '').toLowerCase().indexOf(q) >= 0
      || String(r.phone || '').indexOf(q) >= 0
      || (r.os || []).join(' ').toLowerCase().indexOf(q) >= 0);
    if (!hit.length) { box.append(h('p', { class: 'adm-note', text: 'مفيش حد مطابق' })); return; }
    for (const r of hit) {
      const when = r.last ? new Date(r.last).toLocaleString('ar-EG', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : '—';
      box.append(h('div', { class: 'adm-sub-row' }, [
        h('div', { class: 'adm-sub-main' }, [
          h('b', { text: r.name || 'بدون اسم' }),
          h('span', { class: 'adm-sub-phone', text: r.phone || 'مفيش رقم' }),
        ]),
        h('div', { class: 'adm-sub-meta' }, [
          h('span', { text: (r.os || []).join(' · ') || 'جهاز' }),
          h('span', { text: r.devices + ' جهاز' }),
          h('span', { text: 'آخر نشاط: ' + when }),
        ]),
      ]));
    }
  };
  search.addEventListener('input', draw);
  const close = h('button', { class: 'adm-mini', type: 'button', text: 'إغلاق' });
  close.addEventListener('click', () => dlg.close());
  const summary = h('p', { class: 'adm-sheet-sum', text: 'حسابات: ' + accounts + ' · أجهزة: ' + devices });
  dlg.append(h('div', { class: 'adm-sheet-head' }, [h('h3', { text: 'مفعّلين الإشعارات' }), close]), summary, search, box);
  dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('close', () => dlg.remove());
  document.body.append(dlg);
  draw();
  dlg.showModal();
}

async function statsView(panel) {
  const today = await client.rpc('admin_today');
  const t = (today.data && today.data[0]) || today.data || {};
  const users = await api('/api/admin/users?per=1');
  // live from the worker's KV, not a cache: how many devices really have notifications on
  const subs = await api('/api/admin/subs', { method: 'POST', body: '{}' });
  // the card counts accounts (the owner with two devices is one account); the list still shows devices
  const subCount = (subs.body && (subs.body.users != null ? subs.body.users : subs.body.subs)) || 0;
  // how many searches people ran today, and what came back empty (the daily report reads the same numbers)
  const srch = await api('/api/admin/searches?hours=24');
  const srchN = (srch.body && srch.body.totals && srch.body.totals.searches) || 0;
  const iso = (d) => new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  const state = { range: '7', from: '', to: '' };

  const IC = (d) => '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>';
  const cards = [
    ['مستخدمون مسجلون', money(users.body && users.body.total), 'green', '<path d="M16 19v-1a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v1"/><circle cx="9" cy="7" r="3.2"/><path d="M22 19v-1a4 4 0 0 0-3-3.9"/>', 'users'],
    ['على الموقع دلوقتي', money(t.online), 'teal', '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.4"/>', 'presence'],
    ['زيارات النهاردة', money(t.visits), 'blue', '<path d="M3 17l6-6 4 4 8-8"/><path d="M21 7v6h-6"/>', 'visits'],
    ['زوار النهاردة', money(t.visitors), 'indigo', '<circle cx="12" cy="8" r="3.4"/><path d="M5.5 20a6.5 6.5 0 0 1 13 0"/>', 'visitors'],
    ['جديد النهاردة', money(t.new_visitors), 'amber', '<path d="M12 5v14"/><path d="M5 12h14"/>', 'new'],
    ['رسائل جديدة', money(t.tickets_new), 'rose', '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/>', 'tickets'],
    ['بلاغات جديدة', money(t.reports_new), 'orange', '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9.5v4"/><path d="M12 17.2h.01"/>', 'reports'],
    ['بحث', money(srchN), 'teal', '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/>', 'search'],
    ['مفعّلين الإشعارات', money(subCount), 'indigo', '<path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/>', 'subs'],
  ];
  // one explicit, visible step for the owner: link this device's notifications to the dashboard
  const linkMsg = h('span', { class: 'adm-note', text: '' });
  const linkBtn = h('button', {
    class: 'adm-mini',
    type: 'button',
    text: 'ربط إشعارات اللوحة',
    onclick: async () => {
      linkBtn.disabled = true;
      linkMsg.textContent = '...';
      try {
        const m = await import('./push.js');
        const st = await m.getState();
        if (st !== 'on') {
          linkMsg.textContent = st === 'denied' ? 'الإشعارات مرفوضة من إعدادات المتصفح' : st === 'needs-install' ? 'لازم تضيف الموقع للشاشة الرئيسية الأول (آيفون)' : 'فعّل الإشعارات من الجرس الأول';
          return;
        }
        // re-subscribe from scratch: an old subscription may be bound to a different VAPID key,
        // and the push service rejects those with 401
        try { await m.disable(); } catch { /* nothing to remove */ }
        await m.enable(m.savedStores());
        linkMsg.textContent = 'تم ربط إشعارات اللوحة بالجهاز ده';
      } catch (e) {
        linkMsg.textContent = 'تعذر الربط، جرب تاني';
      } finally { linkBtn.disabled = false; }
    },
  });
  const linkBox = h('div', { class: 'adm-linknotify' }, [linkBtn, linkMsg]);

  const chips = h('div', { class: 'adm-chips' });
  const custom = h('div', { class: 'adm-custom' });
  const chartBox = h('div', { class: 'adm-chart' });
  panel.textContent = '';
  panel.append(
    h('div', { class: 'adm-cards' }, cards.map(([k, v, tone, ico, kind]) => h('div', { class: 'adm-card adm-card-link ' + tone, 'data-k': kind, role: 'button', tabindex: '0' }, [
      h('span', { class: 'adm-card-ico', html: IC(ico) }),
      h('b', { text: v }),
      h('span', { class: 'adm-card-lbl', text: k }),
    ]))),
    linkBox,
    h('div', { class: 'adm-filters' }, [chips, custom]),
    chartBox,
  );
  // every card opens the list behind its number
  // «الأربعاء 09/12/2026»: the Arabic day name plus a plain dd/mm/yyyy, in Cairo time
  const AR_DAYS = ['الأحد', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت'];
  const fmtDay = (x) => {
    if (!x) return '';
    const d = new Date(x);
    if (isNaN(d.getTime())) return String(x);
    const c = new Date(d.toLocaleString('en-US', { timeZone: 'Africa/Cairo' }));
    const dd = String(c.getDate()).padStart(2, '0');
    const mo = String(c.getMonth() + 1).padStart(2, '0');
    const h24 = c.getHours();
    const h12 = h24 % 12 === 0 ? 12 : h24 % 12;
    const mi = String(c.getMinutes()).padStart(2, '0');
    const ampm = h24 < 12 ? 'ص' : 'م';
    return AR_DAYS[c.getDay()] + ' ' + dd + '/' + mo + '/' + c.getFullYear() + ' · ' + h12 + ':' + mi + ' ' + ampm;
  };
  // who a row belongs to: a registered account (name and number) or a visitor
  const who = (u) => (u ? [u.name || 'مستخدم', u.phone || ''].filter(Boolean).join(' · ') : 'زائر');
  const openers = {
    users: async () => {
      const o = await api('/api/admin/users?per=100');
      const us = (o.body && o.body.users) || [];
      listSheet('المستخدمون', ['الاسم', 'الرقم', 'الإيميل', 'تاريخ التسجيل'], us.map((u) => [u.name || 'بدون اسم', u.phone || '', u.email || '', fmtDay(u.created_at)]), us.length + ' مستخدم');
    },
    presence: async () => {
      const o = await api('/api/admin/presence');
      const rs = (o.body && o.body.now) || [];
      listSheet('على الموقع دلوقتي', ['الوقت', 'المستخدم', 'الصفحة', 'الجهاز'], rs.map((r) => [fmtDay(r.last_seen), who(r.user_name || r.user_phone ? { name: r.user_name, phone: r.user_phone } : null), r.path || '', r.device || '']), rs.length + ' زائر');
    },
    visits: async () => {
      const o = await api('/api/admin/visits?mode=rows');
      const rs = (o.body && o.body.rows) || [];
      listSheet('زيارات النهاردة', ['الوقت', 'المستخدم', 'الصفحة', 'الجهاز', 'زائر جديد'], rs.map((r) => [fmtDay(r.ts), who(r.user), r.path || '', r.device || '', r.new_visitor ? 'جديد' : '']), rs.length + ' زيارة');
    },
    visitors: async () => {
      const o = await api('/api/admin/visits?mode=visitors');
      const rs = (o.body && o.body.visitors) || [];
      listSheet('زوار النهاردة', ['آخر زيارة', 'المستخدم', 'عدد الزيارات', 'الجهاز', 'آخر صفحة'], rs.map((r) => [fmtDay(r.last_ts), who(r.user), String(r.visits), r.device || '', r.path || '']), rs.length + ' زائر');
    },
    new: async () => {
      const o = await api('/api/admin/visits?mode=visitors&new=1');
      const rs = (o.body && o.body.visitors) || [];
      listSheet('جديد النهاردة', ['أول زيارة', 'المستخدم', 'عدد الزيارات', 'الجهاز'], rs.map((r) => [fmtDay(r.first_ts), who(r.user), String(r.visits), r.device || '']), rs.length + ' زائر جديد');
    },
    tickets: async () => {
      const { data } = await client.from('tickets').select('created_at,kind,body,status').eq('status', 'new').order('created_at', { ascending: false }).limit(100);
      const rs = data || [];
      listSheet('رسائل جديدة', ['الوقت', 'النوع', 'الرسالة'], rs.map((r) => [fmtDay(r.created_at), r.kind || '', String(r.body || '').slice(0, 120)]), rs.length + ' رسالة');
    },
    reports: async () => {
      const o = await api('/api/admin/reports?per=100');
      const rs = ((o.body && o.body.reports) || []).filter((r) => r.status === 'new');
      listSheet('بلاغات جديدة', ['الوقت', 'العرض', 'المحل', 'السعر', 'اللي بلّغ'], rs.map((r) => [fmtDay(r.created_at), r.offer_name || r.offer_id, r.store || '', money(r.price), r.guest ? 'زائر' : (r.name || 'مستخدم')]), rs.length + ' بلاغ');
    },
    search: async () => {
      const o = await api('/api/admin/searches?hours=24');
      const tot = (o.body && o.body.totals) || {};
      const top = (o.body && o.body.top) || [];
      const zero = (o.body && o.body.zero) || [];
      const rows = top.map((r) => [r.q, who(r.user), String(r.n), r.zero ? 'مفيش نتائج ×' + r.zero : 'فيه نتائج'])
        .concat(zero.filter((z) => !top.some((x) => x.q === z.q)).map((r) => [r.q, who(r.user), String(r.n), 'مفيش نتائج ×' + r.zero]));
      listSheet('البحث', ['الكلمة', 'المستخدم', 'مرات', 'النتيجة'], rows, 'بحث: ' + (tot.searches || 0) + ' · كلمات مختلفة: ' + (tot.words || 0) + ' · بدون نتائج: ' + (tot.zero || 0));
    },
    subs: async () => subsSheet(subs.body && subs.body.list),
  };
  for (const card of panel.querySelectorAll('.adm-card[data-k]')) {
    const fn = openers[card.getAttribute('data-k')];
    if (!fn) continue;
    const run = () => fn().catch((e) => { console.warn('card ' + card.getAttribute('data-k') + ': ' + (e && e.message || e)); });
    card.addEventListener('click', run);
    card.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); run(); } });
  }

  const bounds = () => {
    if (state.range === 'custom' && state.from && state.to) return { from: state.from, to: state.to };
    const now = new Date();
    const days = state.range === 'today' ? 1 : Number(state.range);
    const from = new Date(now); from.setDate(from.getDate() - (days - 1));
    return { from: iso(from), to: iso(now) };
  };

  const chart = (rows) => {
    const W = 640, H = 220, P = 26;
    const n = rows.length;
    const maxV = Math.max(1, ...rows.map((r) => +r.visits || 0));
    const x = (i) => (n <= 1 ? W / 2 : P + (i * (W - 2 * P)) / (n - 1));
    const y = (v) => H - P - ((+v || 0) / maxV) * (H - 2 * P);
    const line = (key) => rows.map((r, i) => (i ? 'L' : 'M') + x(i).toFixed(1) + ',' + y(r[key]).toFixed(1)).join(' ');
    const area = line('visits') + ' L' + x(n - 1).toFixed(1) + ',' + (H - P) + ' L' + x(0).toFixed(1) + ',' + (H - P) + ' Z';
    const grid = [0, 0.5, 1].map((f) => {
      const gy = (H - P - f * (H - 2 * P)).toFixed(1);
      return '<line x1="' + P + '" y1="' + gy + '" x2="' + (W - P) + '" y2="' + gy + '" stroke="#e6e8eb" stroke-width="1"/>' +
        '<text x="' + (P - 6) + '" y="' + (+gy + 4) + '" text-anchor="end" font-size="10" fill="#8b929a">' + Math.round(maxV * f) + '</text>';
    }).join('');
    const xlab = rows.map((r, i) => {
      if (n > 8 && i % Math.ceil(n / 6) !== 0 && i !== n - 1) return '';
      return '<text x="' + x(i).toFixed(1) + '" y="' + (H - 6) + '" text-anchor="middle" font-size="10" fill="#8b929a">' + dayLabel(r.day) + '</text>';
    }).join('');
    const dots = rows.map((r, i) => (n <= 1 || +r.visits > 0 ? '<circle cx="' + x(i).toFixed(1) + '" cy="' + y(r.visits).toFixed(1) + '" r="3" fill="#0a7d5a"/>' : '')).join('');
    const svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none" role="img" aria-label="زيارات وزوار مع الوقت">' +
      grid +
      '<path d="' + area + '" fill="rgba(10,125,90,.10)"/>' +
      '<path d="' + line('visits') + '" fill="none" stroke="#0a7d5a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>' +
      '<path d="' + line('visitors') + '" fill="none" stroke="#e0912f" stroke-width="2" stroke-dasharray="5 4" stroke-linejoin="round"/>' +
      dots + xlab + '</svg>';
    return h('div', { html: svg });
  };

  const draw = async () => {
    const { from, to } = bounds();
    chartBox.textContent = '';
    chartBox.append(h('p', { class: 'adm-load', text: 'جارٍ التحميل...' }));
    const res = await client.rpc('admin_series', { p_from: from, p_to: to });
    const rows = (res.data || []).map((r) => ({ day: r.day, visits: +r.visits, visitors: +r.visitors, new_visitors: +r.new_visitors }));
    chartBox.textContent = '';
    if (!rows.length) { chartBox.append(h('p', { class: 'adm-note', text: 'مفيش بيانات في الفترة دي.' })); return; }
    const sum = (k) => rows.reduce((a, r) => a + (+r[k] || 0), 0);
    chartBox.append(
      h('div', { class: 'adm-legend' }, [
        h('span', { class: 'adm-lg v', text: 'زيارات' }),
        h('span', { class: 'adm-lg u', text: 'زوار' }),
        h('span', { class: 'adm-sum', text: 'إجمالي الفترة: ' + money(sum('visits')) + ' زيارة · ' + money(sum('visitors')) + ' زائر' }),
      ]),
      chart(rows),
    );
  };

  const RANGES = [['today', 'النهاردة'], ['7', 'آخر ٧ أيام'], ['30', 'آخر ٣٠ يوم'], ['custom', 'مدى مخصص']];
  const paintChips = () => {
    chips.textContent = '';
    for (const [id, label] of RANGES) {
      chips.append(h('button', { type: 'button', class: 'adm-chip' + (state.range === id ? ' on' : ''), text: label, onclick: () => { state.range = id; paintChips(); custom.style.display = id === 'custom' ? 'flex' : 'none'; draw(); } }));
    }
    custom.style.display = state.range === 'custom' ? 'flex' : 'none';
  };
  const fromIn = h('input', { type: 'date', class: 'adm-date', onchange: (e) => { state.from = e.target.value; if (state.from && state.to) draw(); } });
  const toIn = h('input', { type: 'date', class: 'adm-date', onchange: (e) => { state.to = e.target.value; if (state.from && state.to) draw(); } });
  custom.append(h('span', { class: 'adm-note', text: 'من' }), fromIn, h('span', { class: 'adm-note', text: 'إلى' }), toIn);
  const b0 = bounds(); state.from = b0.from; state.to = b0.to; fromIn.value = b0.from; toIn.value = b0.to;
  paintChips();
  await draw();
}

async function usersView(panel) {
  const out = await api('/api/admin/users?page=1&per=100');
  const body = out.body || {};
  const all = body.users || [];
  const search = h('input', { class: 'adm-search', type: 'search', placeholder: 'دوّر بالإيميل أو الاسم أو رقم التليفون' });
  const tbody = h('tbody');
  const draw = () => {
    const q = search.value.trim().toLowerCase();
    const rows = all.filter((u) => !q || [u.email, u.name, u.phone].some((v) => String(v || '').toLowerCase().includes(q)));
    tbody.textContent = '';
    if (!rows.length) { tbody.append(h('tr', {}, [h('td', { colspan: '6', text: q ? 'مفيش نتايج للبحث ده' : 'مفيش مستخدمين' })])); return; }
    for (const u of rows) {
      const banned = !!u.banned_until && new Date(u.banned_until) > new Date();
      tbody.append(h('tr', {}, [
        h('td', { text: u.email || '—' }),
        h('td', { text: u.name || '—' }),
        u.phone ? h('td', { dir: 'ltr', class: 'adm-phone', text: u.phone }) : h('td', { text: '—' }),
        h('td', { text: (u.created_at || '').slice(0, 10) }),
        h('td', { text: (u.last_sign_in_at || '').slice(0, 16).replace('T', ' ') || '—' }),
        h('td', {}, [
          h('button', { class: 'adm-mini', type: 'button', text: banned ? 'تفعيل' : 'تعطيل', onclick: () => act(u, banned ? 'enable' : 'disable', () => usersView(panel)) }),
          h('button', { class: 'adm-mini danger', type: 'button', text: 'حذف', onclick: () => act(u, 'delete', () => usersView(panel)) }),
        ]),
      ]));
    }
  };
  search.addEventListener('input', draw);
  panel.textContent = '';
  panel.append(
    h('h2', { text: `المستخدمون (${money(body.total)})` }),
    h('div', { class: 'adm-toolbar' }, [search]),
    h('table', { class: 'adm-table' }, [
      h('thead', {}, [h('tr', {}, [
        h('th', { text: 'الإيميل' }), h('th', { text: 'الاسم' }), h('th', { text: 'رقم التليفون' }),
        h('th', { text: 'التسجيل' }), h('th', { text: 'آخر دخول' }), h('th', { text: 'إجراءات' }),
      ])]),
      tbody,
    ]),
  );
  draw();
}

async function act(u, action, after) {
  const verb = action === 'delete' ? 'حذف' : action === 'disable' ? 'تعطيل' : 'تفعيل';
  if (action === 'delete' && !confirm(`حذف حساب ${u.email} نهائيًا؟`)) return;
  const out = await api('/api/admin/user', { method: 'POST', body: JSON.stringify({ id: u.id, action }) });
  if (!out.ok) { alert(out.body && out.body.error === 'self' ? 'مش مسموح تحذف حسابك.' : `تعذر ${verb}`); return; }
  after();
}

const ST = { new: 'جديد', read: 'قيد المعالجة', done: 'تم الحل' };
function statusRow(tk, table, rerender) {
  return h('div', { class: 'adm-st' }, ['new', 'read', 'done'].map((s) => h('button', {
    class: 'adm-st-btn' + (tk.status === s ? ' on' : ''),
    text: ST[s],
    onclick: async () => {
      if (tk.status === s) return;
      const up = await client.from(table).update({ status: s }).eq('id', tk.id);
      if (up.error) { alert('تعذر تغيير الحالة'); return; }
      tk.status = s;
      rerender();
    },
  })));
}

async function inboxView(panel) {
  const { data } = await client.from('tickets').select('id,created_at,kind,body,contact,images,audio,video,audio_ms,video_ms,status').order('created_at', { ascending: false }).limit(30);
  panel.textContent = '';
  panel.append(h('h2', { text: 'الرسائل' }));
  if (!data || !data.length) { panel.append(h('p', { text: 'مفيش رسائل لسه' })); return; }
  for (const tk of data) {
    const pics = h('div', { class: 'adm-pics' });
    for (const path of tk.images || []) {
      const signed = await client.storage.from('tickets').createSignedUrl(path, 3600);
      if (signed && signed.data && signed.data.signedUrl) {
        const a = h('a', { href: signed.data.signedUrl, target: '_blank', rel: 'noopener' }, [h('img', { src: signed.data.signedUrl, alt: '' })]);
        pics.append(a);
      }
    }
    const media = h('div', { class: 'adm-media' });
    if (tk.audio) {
      const s1 = await client.storage.from('tickets').createSignedUrl(tk.audio, 3600);
      if (s1 && s1.data && s1.data.signedUrl) {
        media.append(h('div', { class: 'adm-media-row' }, [
          h('audio', { src: s1.data.signedUrl, controls: 'controls', preload: 'metadata' }),
          h('span', { class: 'adm-media-len', text: 'تسجيل صوتي ' + Math.round((tk.audio_ms || 0) / 1000) + ' ث' }),
        ]));
      }
    }
    if (tk.video) {
      const s2 = await client.storage.from('tickets').createSignedUrl(tk.video, 3600);
      if (s2 && s2.data && s2.data.signedUrl) {
        media.append(h('div', { class: 'adm-media-row' }, [
          h('video', { src: s2.data.signedUrl, controls: 'controls', playsinline: '', preload: 'metadata' }),
          h('span', { class: 'adm-media-len', text: 'فيديو ' + Math.round((tk.video_ms || 0) / 1000) + ' ث' }),
        ]));
      }
    }
    panel.append(
      h('article', { class: 'adm-msg' }, [
        h('div', { class: 'adm-msg-top' }, [h('b', { text: { suggestion: 'اقتراح', complaint: 'شكوى', bug: 'مشكلة', other: 'تاني' }[tk.kind] || tk.kind }), h('span', { class: 'adm-st-chip ' + (tk.status || 'new'), text: ST[tk.status] || tk.status || 'جديد' }), h('span', { text: (tk.created_at || '').slice(0, 16).replace('T', ' ') })]),
        h('p', { text: tk.body }),
        tk.contact ? h('p', { class: 'adm-contact', text: 'تواصل: ' + tk.contact }) : null,
        pics,
        media,
        statusRow(tk, 'tickets', () => inboxView(panel)),
      ]),
    );
  }
}

/** The maintenance switch gets its own tab: everything about it lives here, nothing on the stats page. */
async function maintView(panel) {
  panel.textContent = '';
  panel.append(h('h2', { text: 'وضع الصيانة' }));
  panel.append(await maintCard());
}

async function reportsView(panel) {
  const out = await api('/api/admin/reports?per=50');
  const data = (out.ok && out.body && out.body.reports) || [];
  panel.textContent = '';
  panel.append(h('h2', { text: 'بلاغات الأسعار' }));
  if (!data.length) { panel.append(h('p', { text: 'مفيش بلاغات لسه' })); return; }
  const rows = data.map((r) => h('tr', {}, [
    h('td', {}, [h('a', { href: '#/offer/' + encodeURIComponent(r.offer_id), text: r.offer_name || r.offer_id })]),
    h('td', { text: r.store || '—' }),
    h('td', { text: money(r.price) + (r.printed_price ? ' / ' + money(r.printed_price) : '') }),
    h('td', { text: r.note || '—' }),
    h('td', {}, [h('div', { class: 'adm-who' }, r.guest
      ? [h('span', { class: 'adm-guest', text: 'زائر' })]
      : [h('span', { text: r.name || 'مستخدم مسجّل' }), r.phone ? h('span', { class: 'adm-phone', text: r.phone }) : null])]),
    h('td', {}, [statusRow(r, 'offer_reports', () => reportsView(panel))]),
    h('td', { text: (r.created_at || '').slice(0, 16).replace('T', ' ') }),
  ]));
  panel.append(h('table', { class: 'adm-table' }, [h('thead', {}, [h('tr', {}, [h('th', { text: 'العرض' }), h('th', { text: 'المحل' }), h('th', { text: 'السعر' }), h('th', { text: 'ملاحظة' }), h('th', { text: 'اللي بلّغ' }), h('th', { text: 'الحالة' }), h('th', { text: 'الوقت' })])]), h('tbody', {}, rows)]));
}

async function broadcastView(panel) {
  const out = await api('/api/admin/users?page=1&per=200');
  const all = (out.body && out.body.users) || [];
  const picked = new Set();
  const state = { tpl: null, vars: {} };

  const title = h('input', { class: 'adm-search', type: 'text', placeholder: 'عنوان الرسالة (حتى ١٢٠ حرف)', maxlength: '120' });
  const text = h('textarea', { class: 'adm-text', rows: '4', placeholder: 'نص الرسالة (حتى ٦٠٠ حرف)', maxlength: '600' });
  const link = h('input', { class: 'adm-search', type: 'text', placeholder: 'لينك اختياري: #/store/اسم المحل أو #/offer/… (فاضي = الرئيسية)', maxlength: '300' });
  const varsBox = h('div', { class: 'adm-vars', hidden: true });
  const prev = h('div', { class: 'adm-prev' });
  const msg = h('p', { class: 'adm-note', text: '' });
  const confirmBox = h('div', { class: 'adm-confirm', hidden: true });
  const historyBox = h('div');
  const tplBox = h('div', { class: 'adm-tpls' });
  const tplMsg = h('p', { class: 'adm-note', text: '' });
  const autoBox = h('div', { class: 'adm-tpls' });
  const autoMsg = h('p', { class: 'adm-note', text: '' });

  const drawPrev = () => {
    prev.textContent = '';
    prev.append(h('div', { class: 'adm-prev-card' }, [
      h('span', { class: 'adm-prev-app', text: 'أوفر · إشعار' }),
      h('strong', { text: title.value.trim() || 'العنوان هيظهر هنا' }),
      h('p', { text: text.value.trim() || 'نص الرسالة هيظهر هنا' }),
      h('span', { class: 'adm-prev-link', text: link.value.trim() ? 'هيفتح: ' + link.value.trim() : 'هيفتح: الصفحة الرئيسية' }),
    ]));
  };
  for (const f of [title, text, link]) f.addEventListener('input', drawPrev);

  // a template writes {اسم} where a value is needed: each one becomes a small field here
  const PLACE = /\{([^{}]{1,40})\}/g;
  const missing = () => (title.value + ' ' + text.value).match(PLACE);
  const renderVars = () => {
    varsBox.textContent = '';
    const names = [...new Set(Array.from((title.value + ' ' + text.value).matchAll(PLACE)).map((m) => m[1]))];
    if (!names.length) { varsBox.hidden = true; return; }
    varsBox.hidden = false;
    varsBox.append(h('span', { class: 'adm-note', text: 'كمّل المتغيرات:' }));
    for (const n of names) {
      const inp = h('input', { class: 'adm-var', type: 'text', placeholder: n, value: state.vars[n] || '' });
      inp.addEventListener('input', () => {
        state.vars[n] = inp.value;
        if (!inp.value) return;
        const re = new RegExp('\\{' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\}', 'g');
        title.value = title.value.replace(re, inp.value);
        text.value = text.value.replace(re, inp.value);
        drawPrev();
      });
      varsBox.append(h('label', { class: 'adm-var-l' }, [h('span', { text: n }), inp]));
    }
  };
  const useTemplate = (t) => {
    title.value = t.title || ''; text.value = t.body || ''; link.value = t.link || '';
    state.tpl = t; state.vars = {};
    renderVars(); drawPrev();
    msg.textContent = 'القالب «' + t.title + '» اتحمّل — عدّل براحتك، والتعديل مش بيحفظ في القالب';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };
  const clearForm = () => {
    title.value = ''; text.value = ''; link.value = ''; state.tpl = null; state.vars = {};
    varsBox.hidden = true; drawPrev(); msg.textContent = '';
  };

  // ---- templates: use / edit / delete / activate ----
  let templates = [];
  const loadTemplates = async () => {
    const res = await client.from('message_templates').select('id,title,body,link,active,updated_at').order('updated_at', { ascending: false });
    templates = (res && res.data) || [];
    drawTemplates();
  };
  const drawTemplates = () => {
    tplBox.textContent = '';
    tplBox.append(h('div', { class: 'adm-tools' }, [
      h('h3', { text: 'القوالب (' + templates.length + ')' }),
      h('button', { class: 'adm-mini', type: 'button', text: 'قالب جديد', onclick: () => newTemplate() }),
    ]));
    if (!templates.length) { tplBox.append(h('p', { class: 'adm-note', text: 'مفيش قوالب' })); return; }
    const tbody = h('tbody');
    for (const t of templates) {
      const row = h('tr', { class: t.active ? '' : 'adm-off' }, [
        h('td', { class: 'adm-tpl-title' }, [h('span', { text: t.title })].concat(t.active ? [] : [h('span', { class: 'adm-badge', text: 'موقوف' })])),
        h('td', { class: 'adm-tpl-body', text: t.body }),
        h('td', { class: 'adm-acts' }, [
          h('button', { class: 'adm-mini go', type: 'button', text: 'استخدم', disabled: !t.active, title: t.active ? '' : 'القالب موقوف — فعّله الأول', onclick: () => useTemplate(t) }),
          h('button', { class: 'adm-mini', type: 'button', text: 'تعديل', onclick: () => editRow(row, t) }),
          h('button', { class: 'adm-mini', type: 'button', text: t.active ? 'إيقاف' : 'تفعيل', onclick: () => setActive(t, !t.active) }),
          h('button', { class: 'adm-mini danger', type: 'button', text: 'حذف', onclick: () => removeTemplate(t) }),
        ]),
      ]);
      tbody.append(row);
    }
    tplBox.append(h('table', { class: 'adm-table adm-tpls' }, [
      h('thead', {}, [h('tr', {}, [h('th', { text: 'العنوان' }), h('th', { text: 'النص' }), h('th', { text: 'إجراءات' })])]),
      tbody,
    ]));
  };
  const editRow = (row, t) => {
    const ti = h('input', { class: 'adm-search', type: 'text', value: t.title, maxlength: '120' });
    const bo = h('textarea', { class: 'adm-text', rows: '3', maxlength: '600' });
    bo.value = t.body;
    const li = h('input', { class: 'adm-search', type: 'text', value: t.link || '', placeholder: 'لينك اختياري', maxlength: '300' });
    row.textContent = '';
    row.append(
      h('td', { colspan: '2' }, [h('div', { class: 'adm-form' }, [ti, bo, li])]),
      h('td', { class: 'adm-acts' }, [
        h('button', {
          class: 'adm-mini go', type: 'button', text: 'حفظ',
          onclick: async () => {
            if (!ti.value.trim() || !bo.value.trim()) { tplMsg.textContent = 'العنوان والنص مطلوبين'; return; }
            const r = await client.from('message_templates').update({ title: ti.value.trim(), body: bo.value.trim(), link: li.value.trim() || null, updated_at: new Date().toISOString() }).eq('id', t.id);
            if (r && r.error) { tplMsg.textContent = 'مقدرناش نحفظ القالب'; return; }
            tplMsg.textContent = 'القالب اتحدّث';
            loadTemplates();
          },
        }),
        h('button', { class: 'adm-mini', type: 'button', text: 'إلغاء', onclick: () => loadTemplates() }),
      ]),
    );
  };
  const newTemplate = () => {
    const ti = h('input', { class: 'adm-search', type: 'text', placeholder: 'عنوان القالب', maxlength: '120' });
    const bo = h('textarea', { class: 'adm-text', rows: '3', placeholder: 'نص القالب — أي {متغير} هيبقى حقل صغير وقت الإرسال', maxlength: '600' });
    const li = h('input', { class: 'adm-search', type: 'text', placeholder: 'لينك اختياري', maxlength: '300' });
    const box = h('div', { class: 'adm-newtpl' }, [
      h('div', { class: 'adm-form' }, [ti, bo, li]),
      h('div', { class: 'adm-tools' }, [
        h('button', {
          class: 'adm-mini go', type: 'button', text: 'حفظ القالب',
          onclick: async () => {
            if (!ti.value.trim() || !bo.value.trim()) { tplMsg.textContent = 'العنوان والنص مطلوبين'; return; }
            const r = await client.from('message_templates').insert({ title: ti.value.trim(), body: bo.value.trim(), link: li.value.trim() || null });
            if (r && r.error) { tplMsg.textContent = 'مقدرناش نحفظ القالب'; return; }
            tplMsg.textContent = 'القالب اتضاف'; box.remove(); loadTemplates();
          },
        }),
        h('button', { class: 'adm-mini', type: 'button', text: 'إلغاء', onclick: () => box.remove() }),
      ]),
    ]);
    tplBox.prepend(box);
  };
  const setActive = async (t, active) => {
    const r = await client.from('message_templates').update({ active, updated_at: new Date().toISOString() }).eq('id', t.id);
    if (r && r.error) { tplMsg.textContent = 'مقدرناش نغيّر الحالة'; return; }
    loadTemplates();
  };
  const removeTemplate = async (t) => {
    if (!confirm('حذف القالب «' + t.title + '»؟')) return;
    const r = await client.from('message_templates').delete().eq('id', t.id);
    if (r && r.error) { tplMsg.textContent = 'مقدرناش نحذف القالب'; return; }
    tplMsg.textContent = 'القالب اتمسح'; loadTemplates();
  };
  const saveAsTemplate = async () => {
    if (!title.value.trim() || !text.value.trim()) { msg.textContent = 'العنوان والنص مطلوبين'; return; }
    if (state.tpl) {
      const r = await client.from('message_templates').update({ title: title.value.trim(), body: text.value.trim(), link: link.value.trim() || null, updated_at: new Date().toISOString() }).eq('id', state.tpl.id);
      if (r && r.error) { msg.textContent = 'مقدرناش نحفظ القالب'; return; }
      msg.textContent = 'التعديل اتحفظ في القالب «' + title.value.trim() + '»';
    } else {
      const r = await client.from('message_templates').insert({ title: title.value.trim(), body: text.value.trim(), link: link.value.trim() || null });
      if (r && r.error) { msg.textContent = 'مقدرناش نحفظ القالب'; return; }
      msg.textContent = 'اتحفظ كقالب جديد';
    }
    loadTemplates();
  };

  // ---- automatic messages: each template can fire on its own after signup ----
  const drawAuto = async () => {
    const r = await client.from('message_templates').select('id,title,auto_minutes,auto_active').order('updated_at', { ascending: false });
    const rows = (r && r.data) || [];
    const st = await client.from('app_settings').select('value').eq('key', 'auto_messages');
    const sinceRow = st && st.data && st.data.length ? st.data[0] : null;
    const sinceRaw = sinceRow && sinceRow.value && sinceRow.value.since ? String(sinceRow.value.since) : '';
    const since = sinceRaw ? sinceRaw.slice(0, 16).replace('T', ' ') : '—';
    autoBox.textContent = '';
    autoBox.append(h('div', { class: 'adm-tools' }, [
      h('h3', { text: 'الرسائل التلقائية للجدد' }),
      h('button', {
        class: 'adm-mini', type: 'button', text: 'شغّل الفحص دلوقتي',
        onclick: async (ev) => {
          ev.currentTarget.disabled = true;
          const out = await api('/api/admin/run-auto', { method: 'POST', body: '{}' });
          autoMsg.textContent = out.ok ? 'الفحص خلص: ' + ((out.body && out.body.sent) || 0) + ' رسالة اتبعتت' : 'الفحص فشل';
          ev.currentTarget.disabled = false;
          drawAuto(); drawHistory();
        },
      }),
    ]));
    autoBox.append(h('p', { class: 'adm-note', text: 'بتتبعت لوحدها بعد التسجيل. العدّاد بيبدأ من ' + since + ' — اللي اتسجل قبل كده مش هياخد رسالة ترحيب.' }));
    const tbody = h('tbody');
    for (const t of rows) {
      const mins = h('input', { class: 'adm-var', type: 'number', min: '0', max: '100000', value: t.auto_minutes === null || t.auto_minutes === undefined ? '' : String(t.auto_minutes), placeholder: '—' });
      const on = h('input', { type: 'checkbox', checked: !!t.auto_active });
      tbody.append(h('tr', {}, [
        h('td', { text: t.title }),
        h('td', {}, [mins]),
        h('td', {}, [on]),
        h('td', {}, [h('button', {
          class: 'adm-mini', type: 'button', text: 'حفظ',
          onclick: async () => {
            const v = mins.value.trim();
            const r2 = await client.from('message_templates').update({ auto_minutes: v === '' ? null : Math.max(0, parseInt(v, 10) || 0), auto_active: on.checked, updated_at: new Date().toISOString() }).eq('id', t.id);
            autoMsg.textContent = r2 && r2.error ? 'مقدرناش نحفظ' : 'اتحفظ: ' + t.title;
            drawAuto();
          },
        })]),
      ]));
    }
    autoBox.append(h('table', { class: 'adm-table adm-autos' }, [
      h('thead', {}, [h('tr', {}, [h('th', { text: 'القالب' }), h('th', { text: 'بعد (دقايق من التسجيل)' }), h('th', { text: 'مفعّل' }), h('th', { text: '' })])]),
      tbody,
    ]));
  };

  // ---- audience ----
  const audAll = h('input', { type: 'radio', name: 'bc-aud', value: 'all', checked: true });
  const audSome = h('input', { type: 'radio', name: 'bc-aud', value: 'users' });
  const search = h('input', { class: 'adm-search', type: 'search', placeholder: 'دوّر بالاسم أو الإيميل' });
  const list = h('div', { class: 'adm-pick' });
  const pickInfo = h('span', { class: 'adm-note', text: 'مفيش مستخدمين مختارين' });
  const pickWrap = h('div', { class: 'adm-pickwrap', hidden: true }, [search, list, pickInfo]);
  const audience = () => (audSome.checked ? 'users' : 'all');
  const drawUsers = () => {
    const q = search.value.trim().toLowerCase();
    list.textContent = '';
    const rows = all.filter((u) => !q || [u.email, u.name, u.phone].some((v) => String(v || '').toLowerCase().includes(q))).slice(0, 100);
    if (!rows.length) { list.append(h('p', { class: 'adm-note', text: 'مفيش نتايج' })); return; }
    for (const u of rows) {
      const cb = h('input', { type: 'checkbox', checked: picked.has(u.id) });
      cb.addEventListener('change', () => {
        if (cb.checked) picked.add(u.id); else picked.delete(u.id);
        pickInfo.textContent = picked.size ? picked.size + ' مستخدم مختار' : 'مفيش مستخدمين مختارين';
      });
      list.append(h('label', { class: 'adm-check' }, [cb, h('span', { text: (u.name || '—') + ' · ' + (u.email || '') })]));
    }
  };
  search.addEventListener('input', drawUsers);
  audAll.addEventListener('change', () => { pickWrap.hidden = true; });
  audSome.addEventListener('change', () => { pickWrap.hidden = false; if (!list.childElementCount) drawUsers(); });

  const payload = (dry) => ({ dry, title: title.value.trim(), body: text.value.trim(), url: link.value.trim(), audience: audience(), userIds: [...picked] });

  // ---- send: count first, then an explicit confirmation with the real number ----
  const sendBtn = h('button', { class: 'adm-mini go', type: 'button', text: 'راجع وأبعت' });
  sendBtn.addEventListener('click', async () => {
    confirmBox.hidden = true; confirmBox.textContent = ''; msg.textContent = '';
    if (!title.value.trim() || !text.value.trim()) { msg.textContent = 'العنوان والنص مطلوبين'; return; }
    if (missing()) { msg.textContent = 'فيه متغيرات لسه فاضية: ' + [...new Set(missing())].join(' '); return; }
    if (audience() === 'users' && !picked.size) { msg.textContent = 'اختار مستخدم واحد على الأقل'; return; }
    sendBtn.disabled = true;
    const dry = await api('/api/admin/broadcast', { method: 'POST', body: JSON.stringify(payload(true)) });
    sendBtn.disabled = false;
    const db = dry.body || {};
    if (!dry.ok) { msg.textContent = db.error === 'bad-url' ? 'اللينك مش مسموح: خليه #/store/… أو #/offer/… أو سيبه فاضي' : 'مقدرناش نحسب المستلمين'; return; }
    const n = db.recipients || 0;
    confirmBox.hidden = false;
    confirmBox.append(
      h('p', { text: n ? 'هتتبعت دلوقتي لـ ' + n + ' مشترك' + (audience() === 'users' ? ' من ' + picked.size + ' مستخدم مختار' : '') + '. الإرسال مش بيرجع.' : 'مفيش مشتركين مطابقين — مش هيتبعت حاجة.' }),
      h('div', { class: 'adm-tools' }, [
        h('button', {
          class: 'adm-mini go', type: 'button', text: n ? 'أبعت دلوقتي' : 'تمام',
          onclick: async (ev) => {
            if (!n) { confirmBox.hidden = true; return; }
            ev.currentTarget.disabled = true; msg.textContent = 'بيتبعت...';
            const r = await api('/api/admin/broadcast', { method: 'POST', body: JSON.stringify(payload(false)) });
            const rb = r.body || {};
            msg.textContent = r.ok ? 'اتبعتت لـ ' + (rb.recipients || 0) + '، وصلت لـ ' + (rb.delivered || 0) + ' جهاز' : 'فشل الإرسال';
            confirmBox.hidden = true;
            clearForm();
            drawHistory();
          },
        }),
        h('button', { class: 'adm-mini', type: 'button', text: 'إلغاء', onclick: () => { confirmBox.hidden = true; } }),
      ]),
    );
  });

  const drawHistory = async () => {
    const res = await client.from('broadcasts').select('id,title,audience,recipients,delivered,created_at').order('created_at', { ascending: false }).limit(20);
    const rows = (res && res.data) || [];
    historyBox.textContent = '';
    historyBox.append(h('h3', { text: 'الرسائل اللي اتبعتت' }));
    if (!rows.length) { historyBox.append(h('p', { class: 'adm-note', text: 'مفيش رسائل لسه' })); return; }
    historyBox.append(h('table', { class: 'adm-table' }, [
      h('thead', {}, [h('tr', {}, [h('th', { text: 'الوقت' }), h('th', { text: 'العنوان' }), h('th', { text: 'الجمهور' }), h('th', { text: 'المستلمين' }), h('th', { text: 'اتسلّم' })])]),
      h('tbody', {}, rows.map((r) => h('tr', {}, [
        h('td', { text: (r.created_at || '').slice(0, 16).replace('T', ' ') }),
        h('td', { text: r.title }),
        h('td', { text: r.audience === 'users' ? 'مستخدمين مختارين' : 'كل المشتركين' }),
        h('td', { text: money(r.recipients) }),
        h('td', { text: money(r.delivered) }),
      ]))),
    ]));
  };

  panel.textContent = '';
  panel.append(
    h('h2', { text: 'رسالة للأعضاء' }),
    tplBox,
    tplMsg,
    autoBox,
    autoMsg,
    h('h3', { text: 'الرسالة' }),
    h('div', { class: 'adm-form' }, [title, text, link]),
    varsBox,
    h('h3', { text: 'المعاينة' }),
    prev,
    h('div', { class: 'adm-tools' }, [sendBtn, h('button', { class: 'adm-mini', type: 'button', text: 'احفظ القالب', onclick: saveAsTemplate }), msg]),
    confirmBox,
    h('h3', { text: 'الجمهور' }),
    h('div', { class: 'adm-tools' }, [
      h('label', { class: 'adm-check' }, [audAll, h('span', { text: 'كل المشتركين في الإشعارات' })]),
      h('label', { class: 'adm-check' }, [audSome, h('span', { text: 'مستخدمين محددة' })]),
    ]),
    pickWrap,
    historyBox,
  );
  drawPrev(); drawUsers(); loadTemplates(); drawAuto(); drawHistory();
}
