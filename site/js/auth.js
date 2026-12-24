// Accounts via Supabase (email+password). Everything here is optional:
// if Supabase is not configured or is down, the rest of the site keeps working.
import { CONFIG } from '../config.js';

const withTimeout = (p, ms = CONFIG.authTimeoutMs) =>
  Promise.race([p, new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), ms))]);

export function validateEmail(e) { return typeof e === 'string' && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e.trim()) && e.length <= 254; }
export function validatePassword(p) { return typeof p === 'string' && p.length >= 8 && p.length <= 72; }
/** Egyptian mobile; optional. Returns normalized "+20 1XXXXXXXXX" digits or null (empty) or false (invalid). */
export function normalizePhone(p) {
  if (p == null || String(p).trim() === '') return null;
  const d = String(p).replace(/[\s\-()]/g, '').replace(/[٠-٩]/g, (c) => '٠١٢٣٤٥٦٧٨٩'.indexOf(c));
  const m = /^(?:\+?20|0)?(1[0125]\d{8})$/.exec(d);
  return m ? '+20' + m[1] : false;
}

/** A Supabase session is kept under a key shaped sb-<ref>-auth-token; its presence is all we need to know. */
export function hasStoredSession() {
  try { return Object.keys(localStorage).some((k) => /^sb-.*-auth-token$/.test(k)); } catch { return false; }
}

export class AuthService {
  constructor() { this.client = null; this.status = 'disabled'; this.user = null; this.listeners = new Set(); this.recovery = false; this.loading = null; }
  on(fn) { this.listeners.add(fn); return () => this.listeners.delete(fn); }
  emit() { for (const f of this.listeners) { try { f(this); } catch { /* ignore */ } } }

  /** True when a session is already stored on this device: the only case where the library is needed at boot. */
  hasStoredSession() { return hasStoredSession(); }
  init() { if (!this.loading) this.loading = this.load(); return this.loading; }
  async load() {
    if (!CONFIG.supabaseUrl || !CONFIG.supabaseAnonKey) { this.status = 'disabled'; return this; }
    try {
      await withTimeout(loadScript('vendor/supabase.js'), 10000);
      if (!window.supabase || !window.supabase.createClient) throw new Error('lib');
      this.client = window.supabase.createClient(CONFIG.supabaseUrl, CONFIG.supabaseAnonKey, {
        auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true },
      });
      this.client.auth.onAuthStateChange((event, session) => {
        this.user = session ? session.user : null;
        if (event === 'PASSWORD_RECOVERY') { this.recovery = true; this.skipWelcome(); }
        this.status = 'ready'; this.emit();
      });
      const { data } = await withTimeout(this.client.auth.getSession());
      this.user = data && data.session ? data.session.user : null;
      this.status = 'ready';
    } catch { this.status = 'down'; }
    this.emit();
    return this;
  }

  /** A reader who came from a reset link is not a new member: mark the welcome message as already sent, so the
   *  automatic «أهلًا بيك في أوفر» push never reaches them. Best effort — a missing RPC must not break the reset. */
  skipWelcome() {
    if (this.welcomeSkipped || !this.client || !this.client.rpc) return;
    this.welcomeSkipped = true;
    try { const p = this.client.rpc('skip_welcome'); if (p && p.catch) p.catch(() => {}); } catch { /* older project */ }
  }

  displayName() {
    const m = this.user && this.user.user_metadata;
    return (m && m.display_name) || (this.user && this.user.email) || '';
  }

  async signUp({ name, email, password, phone, captchaToken }) {
    const p = normalizePhone(phone);
    const { data, error } = await this.call(() => this.client.auth.signUp({
      email: email.trim(), password,
      options: { data: { display_name: name.trim().slice(0, 60), phone: p || null }, emailRedirectTo: location.origin + location.pathname, ...(captchaToken ? { captchaToken } : {}) },
    }));
    if (error) throw mapError(error);
    // With "Confirm email" off Supabase returns a session; with it on there is none yet.
    return { needsConfirm: !(data && data.session) };
  }
  async signIn({ email, password, captchaToken }) {
    const { error } = await this.call(() => this.client.auth.signInWithPassword({ email: email.trim(), password, ...(captchaToken ? { options: { captchaToken } } : {}) }));
    if (error) throw mapError(error);
  }
  async signOut() { try { await withTimeout(this.client.auth.signOut()); } catch { /* local sign out below */ } this.user = null; this.emit(); }
  async sendReset(email, captchaToken) {
    const { error } = await this.call(() => this.client.auth.resetPasswordForEmail(email.trim(), { redirectTo: location.origin + location.pathname, ...(captchaToken ? { captchaToken } : {}) }));
    if (error && isCaptchaError(error)) throw mapError(error); // a failed CAPTCHA must be shown, not hidden like an unknown email
    if (error && error.status !== 400 && error.status !== 422) throw mapError(error);
  }
  async setNewPassword(password) {
    const { error } = await this.call(() => this.client.auth.updateUser({ password }));
    if (error) throw mapError(error);
    this.recovery = false; this.emit();
  }
  /** Profile (name + optional UNVERIFIED phone). Row Level Security limits this to the signed-in user's own row. */
  async getProfile() {
    if (!this.user) return null;
    const { data, error } = await this.call(() => this.client.from('profiles').select('display_name, phone').eq('id', this.user.id).maybeSingle());
    if (error) throw mapError(error);
    return data || { display_name: this.displayName(), phone: null };
  }
  async updateProfile({ name, phone }) {
    const p = normalizePhone(phone);
    if (p === false) throw Object.assign(new Error('phone'), { code: 'phone' });
    const { error } = await this.call(() => this.client.from('profiles').update({ display_name: String(name || '').trim().slice(0, 60), phone: p }).eq('id', this.user.id));
    if (error) throw mapError(error);
    return { name: String(name || '').trim(), phone: p };
  }
  async call(fn) {
    if (!this.client) throw Object.assign(new Error('disabled'), { code: 'disabled' });
    try {
      const r = await withTimeout(fn());
      if (r && r.error && isNetworkError(r.error)) throw Object.assign(new Error('down'), { name: 'TypeError' });
      return r;
    } catch (e) { if (e && (e.message === 'timeout' || e.name === 'TypeError')) { this.status = 'down'; this.emit(); throw Object.assign(new Error('down'), { code: 'down' }); } throw e; }
  }
}

export function isNetworkError(error) {
  const name = String(error && error.name || ''); const msg = String(error && error.message || '').toLowerCase();
  return name === 'AuthRetryableFetchError' || /failed to fetch|networkerror|load failed|fetch failed/.test(msg) || (error && error.status === 0);
}

export const isCaptchaError = (error) => /captcha/i.test([error && error.message, error && error.code].join(' '));

export function mapError(error) {
  const msg = String(error && error.message || '').toLowerCase();
  if (isCaptchaError(error)) return Object.assign(new Error('captcha'), { code: 'captcha' });
  if (/already registered|already exists/.test(msg)) return Object.assign(new Error('exists'), { code: 'exists' });
  if (/invalid login|invalid credentials/.test(msg)) return Object.assign(new Error('login'), { code: 'login' });
  // Supabase's per-address resend window says "For security purposes, you can only request this after 43 seconds."
  // and answers 429; the plain wording never matched, so the user saw the generic error (live test, 15 Dec 2026).
  if ((error && error.status === 429) || /rate limit|too many|only request this after|security purposes/.test(msg)) return Object.assign(new Error('rate'), { code: 'rate' });
  return Object.assign(new Error('generic'), { code: 'generic' });
}

function loadScript(src) {
  return new Promise((resolve, reject) => {
    const s = document.createElement('script');
    s.src = src; s.onload = resolve; s.onerror = () => reject(new Error('script'));
    document.head.appendChild(s);
  });
}
