/* Account di Ciak Stuff: registrazione, accesso, uscita e profilo (Supabase Auth via REST, senza librerie).
   - Progetto condiviso con un'altra app: qui si usano solo le tabelle ciak_* e le funzioni ciak_*.
   - La chiave è quella pubblica (sb_publishable_): sicura da mettere nel codice, i dati li protegge la sicurezza a livello di riga.
   - Sessione salvata in localStorage ("gdc.acct"). Piano: "nessuno" (senza account) | "gratis" | "pro" (Pro/Pass). */
(function () {
  "use strict";
  const CFG = { u: "https://mjcnvpwjvwrucwjptgiu.supabase.co", k: "sb_publishable_yrBSyHO-zale430dzkr1qA_dhssgD5g" };
  const KEY = "gdc.acct";
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch { return null; } };
  const save = (s) => { try { s ? localStorage.setItem(KEY, JSON.stringify(s)) : localStorage.removeItem(KEY); } catch { /* ok */ } };
  let ses = load(), prof = null, profAt = 0;
  const listeners = [];
  const emit = () => listeners.forEach((f) => { try { f(); } catch { /* ok */ } });

  /* messaggi chiari in italiano per gli errori più comuni */
  function msg(e) {
    const m = String((e && (e.msg || e.message || e.error_description || e.error)) || e || "").toLowerCase(), c = e && (e.error_code || e.code);
    if (c === "invalid_credentials" || m.includes("invalid login")) return "Email o password non corrette.";
    if (c === "email_not_confirmed" || m.includes("not confirmed")) return "Devi prima confermare l'email: controlla la posta.";
    if (c === "user_already_exists" || m.includes("already registered")) return "Esiste già un account con questa email: prova ad accedere.";
    if (c === "weak_password" || m.includes("password should")) return "Password troppo debole: usa almeno 8 caratteri.";
    if (c === "validation_failed" || m.includes("unable to validate email") || m.includes("invalid email")) return "Email non valida.";
    if (c === "over_email_send_rate_limit" || c === "over_request_rate_limit" || m.includes("rate limit") || m.includes("security purposes")) return "Limite di email raggiunto: riprova tra circa un'ora, oppure accedi con la password.";
    if (m.includes("failed to fetch") || m.includes("network")) return "Nessuna connessione: riprova.";
    return "Operazione non riuscita. Riprova.";
  }
  const back = () => "?redirect_to=" + encodeURIComponent(location.origin + location.pathname);
  const ok = (r) => ({ ok: true, ...r });
  const ko = (e) => ({ ok: false, errore: msg(e) });

  async function call(path, { method = "POST", body, token } = {}) {
    const r = await fetch(CFG.u + path, { method, headers: { apikey: CFG.k, "Content-Type": "application/json", Authorization: "Bearer " + (token || CFG.k) }, body: body ? JSON.stringify(body) : undefined });
    let j = null; try { j = await r.json(); } catch { /* corpo vuoto */ }
    if (!r.ok) { const er = new Error((j && (j.msg || j.message || j.error_description)) || "errore " + r.status); er.code = j && (j.error_code || j.code); throw er; }
    return j;
  }
  function takeSession(j) {
    if (!j || !j.access_token) return false;
    ses = { access: j.access_token, refresh: j.refresh_token, exp: Date.now() + (Number(j.expires_in) || 3600) * 1000 - 30000, id: (j.user || {}).id || (ses && ses.id), email: (j.user || {}).email || (ses && ses.email) };
    save(ses); prof = null; return true;
  }
  /* token valido (lo rinnova se scaduto) */
  async function token() {
    if (!ses) return null;
    if (Date.now() < ses.exp) return ses.access;
    try { const j = await call("/auth/v1/token?grant_type=refresh_token", { body: { refresh_token: ses.refresh } }); if (takeSession(j)) return ses.access; } catch (e) { if (e.code !== undefined || /invalid|expired|not found/i.test(e.message)) { ses = null; save(null); emit(); } }
    return ses ? ses.access : null;
  }

  async function signUp({ email, password, nome }) {
    try {
      const j = await call("/auth/v1/signup" + back(), { body: { email: String(email || "").trim(), password, data: { nome: String(nome || "").slice(0, 60) } } });
      if (j && Array.isArray(j.identities) && j.identities.length === 0) return ko({ error_code: "user_already_exists" }); // email già registrata: Supabase non manda nessuna email
      if (takeSession(j)) { await profile(true, nome); emit(); return ok({ fase: "dentro" }); }
      return ok({ fase: "conferma" }); // conferma via email attiva: nessuna sessione finché non si apre il link
    } catch (e) { return ko(e); }
  }
  async function signIn({ email, password }) {
    try { const j = await call("/auth/v1/token?grant_type=password", { body: { email: String(email || "").trim(), password } }); takeSession(j); await profile(true); emit(); return ok({ fase: "dentro" }); } catch (e) { return ko(e); }
  }
  /* link via email (senza password); crea = true consente di creare l'account */
  async function magic({ email, crea }) {
    try { await call("/auth/v1/otp" + back(), { body: { email: String(email || "").trim(), create_user: !!crea } }); return ok({ fase: "link" }); } catch (e) { return ko(e); }
  }
  async function recover({ email }) {
    try { await call("/auth/v1/recover" + back(), { body: { email: String(email || "").trim() } }); return ok({ fase: "link" }); } catch (e) { return ko(e); }
  }
  async function signOut() {
    const t = ses && ses.access; ses = null; prof = null; save(null);
    if (t) { try { await call("/auth/v1/logout", { token: t }); } catch { /* ok */ } }
    emit(); return ok({});
  }
  /* se si torna dal link della email, l'indirizzo contiene i token nel frammento (#access_token=...) */
  function fromHash() {
    const h = location.hash || ""; if (!/access_token=/.test(h)) return false;
    const q = new URLSearchParams(h.replace(/^#\/?/, "")); const a = q.get("access_token"); if (!a) return false;
    ses = { access: a, refresh: q.get("refresh_token"), exp: Date.now() + (Number(q.get("expires_in")) || 3600) * 1000 - 30000, id: null, email: null };
    save(ses); try { history.replaceState(null, "", location.pathname + location.search); } catch { /* ok */ }
    return true;
  }
  /* profilo: lo legge; se manca lo crea (piano gratis) con la funzione ciak_crea_profilo */
  async function profile(force, nome) {
    if (!ses) return null;
    if (prof && !force && Date.now() - profAt < 60000) return prof;
    const t = await token(); if (!t) return null;
    try {
      let rows = await call("/rest/v1/ciak_profili?select=*", { method: "GET", token: t });
      if (!rows || !rows.length) { const r = await call("/rest/v1/rpc/ciak_crea_profilo", { token: t, body: { p_nome: String(nome || (ses.email || "").split("@")[0] || "") } }); rows = [r]; }
      prof = rows[0]; profAt = Date.now();
      if (!ses.id && prof && prof.user_id) { ses.id = prof.user_id; save(ses); }
    } catch { /* offline o tabelle non pronte: resta senza profilo */ }
    return prof;
  }
  const piano = () => (!ses ? "nessuno" : prof ? prof.piano : "gratis");
  window.GDC_ACCT = {
    signUp, signIn, magic, recover, signOut, profile, token, msg,
    get logged() { return !!ses; }, get email() { return (ses && ses.email) || ""; }, get nome() { return (prof && prof.nome) || ""; }, get piano() { return piano(); },
    onChange: (f) => listeners.push(f),
  };
  if (fromHash()) profile(true).then(emit);
  else if (ses) profile().then(emit);
})();
