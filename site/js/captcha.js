// Cloudflare Turnstile (optional). Active ONLY when CONFIG.turnstileSiteKey is set.
// Without a key nothing is loaded, no widget is shown, and no captchaToken is sent.
import { CONFIG } from '../config.js';
import { getLang } from './i18n.js';

const SRC = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
let loading = null;

export const captchaEnabled = () => typeof CONFIG.turnstileSiteKey === 'string' && CONFIG.turnstileSiteKey.trim() !== '';

/** Loads Cloudflare's script once (cached promise). Rejects if it cannot load (blocked / offline). */
export function loadTurnstile() {
  if (window.turnstile) return Promise.resolve(window.turnstile);
  if (!loading) {
    loading = new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = SRC; s.async = true; s.defer = true;
      s.onload = () => (window.turnstile ? resolve(window.turnstile) : reject(new Error('turnstile')));
      s.onerror = () => { loading = null; s.remove(); reject(new Error('turnstile')); };
      document.head.appendChild(s);
    });
  }
  return loading;
}

/**
 * Renders the widget inside `box`. Callbacks: onChange(token|null) fires when the token appears / expires / resets,
 * onFail() when the widget or the script cannot load. Returns {token(), reset(), remove()}.
 */
export function mountCaptcha(box, { onChange, onFail }) {
  let token = null; let id = null; let dead = false;
  const set = (v) => { token = v; onChange(v); };
  loadTurnstile().then((ts) => {
    if (dead) return;
    id = ts.render(box, {
      sitekey: CONFIG.turnstileSiteKey.trim(), language: getLang() === 'ar' ? 'ar' : 'en', theme: 'auto',
      callback: (tk) => set(tk), 'expired-callback': () => set(null), 'error-callback': () => { set(null); onFail(); },
      'unsupported-callback': () => { set(null); onFail(); },
    });
  }).catch(() => { if (!dead) onFail(); });
  return {
    token: () => token,
    reset() { set(null); try { if (id !== null && window.turnstile) window.turnstile.reset(id); } catch { /* ignore */ } },
    remove() { dead = true; try { if (id !== null && window.turnstile) window.turnstile.remove(id); } catch { /* ignore */ } },
  };
}
