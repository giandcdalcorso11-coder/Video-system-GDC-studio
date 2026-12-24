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
  let ses = load(), prof = null, profAt = 0, admin = false, emailInAttesa = "", emailCambiata = false;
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
    if (c === "same_password" || m.includes("different from the old")) return "La nuova password deve essere diversa da quella attuale.";
    if (c === "email_exists" || c === "email_address_invalid" && false) return "Questo indirizzo è già usato da un altro account.";
    if (c === "reauthentication_needed" || c === "reauthentication_not_valid") return "Per sicurezza accedi di nuovo e riprova.";
    if (m.includes("failed to fetch") || m.includes("network")) return "Nessuna connessione: riprova.";
    return "Operazione non riuscita. Riprova.";
  }
  const back = () => "?redirect_to=" + encodeURIComponent(location.origin + location.pathname);
  const ok = (r) => ({ ok: true, ...r });
  const ko = (e) => ({ ok: false, errore: msg(e), dettaglio: String((e && e.message) || e || "") });

  async function call(path, { method = "POST", body, token, extra } = {}) {
    const r = await fetch(CFG.u + path, { method, headers: { apikey: CFG.k, "Content-Type": "application/json", Authorization: "Bearer " + (token || CFG.k), ...(extra || {}) }, body: body ? JSON.stringify(body) : undefined });
    let j = null; try { j = await r.json(); } catch { /* corpo vuoto */ }
    if (!r.ok) { const er = new Error((j && (j.msg || j.message || j.error_description)) || "errore " + r.status); er.code = j && (j.error_code || j.code); throw er; }
    return j;
  }
  function takeSession(j) {
    if (!j || !j.access_token) return false;
    ses = { access: j.access_token, refresh: j.refresh_token, exp: Date.now() + (Number(j.expires_in) || 3600) * 1000 - 30000, id: (j.user || {}).id || (ses && ses.id), email: (j.user || {}).email || (ses && ses.email) };
    save(ses); prof = null; return true;
  }
  /* token valido (lo rinnova se scaduto). Un solo rinnovo alla volta; prima di rinnovare si rilegge la sessione salvata
     (un'altra scheda può averla già rinnovata: il refresh token si può usare una volta sola) */
  let rinnovo = null;
  async function token() {
    if (!ses) return null;
    if (Date.now() < ses.exp) return ses.access;
    if (!rinnovo) rinnovo = (async () => {
      const st = load();
      if (st && st.access && Date.now() < st.exp && st.refresh !== ses.refresh) { ses = st; return ses.access; }
      try { const j = await call("/auth/v1/token?grant_type=refresh_token", { body: { refresh_token: ses.refresh } }); if (takeSession(j)) return ses.access; }
      catch (e) {
        const st2 = load(); // un'altra scheda può aver vinto la corsa: uso la sua sessione
        if (st2 && st2.refresh && st2.refresh !== ses.refresh && st2.access) { ses = st2; return ses.access; }
        if (e.code !== undefined || /invalid|expired|not found/i.test(e.message)) { dbg0("sessione scaduta o revocata: esco dall'account (" + (e.code || e.message) + ")"); ses = null; prof = null; admin = false; admin = false; save(null); emit(); }
      }
      return ses ? ses.access : null;
    })().finally(() => { rinnovo = null; });
    return rinnovo;
  }
  const dbg0 = (m) => { try { if (typeof dbg === "function") dbg("warn", "account", m); } catch { /* ok */ } };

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
  async function cambiaPassword(password) {
    if (!ses) return ko("Link scaduto: chiedine uno nuovo.");
    const t = await token(); if (!t) return ko("Link scaduto: chiedine uno nuovo.");
    try { await call("/auth/v1/user", { method: "PUT", token: t, body: { password: String(password || "") } }); return ok({}); } catch (e) { return ko(e); }
  }
  /* ---- Password ed email dell'account: si chiede SEMPRE la password attuale (riconferma con un nuovo accesso) ---- */
  const ESITI_PW = { errata: "La password attuale non è corretta." };
  async function riconferma(pw) {
    if (!ses || !ses.email) { const e = new Error("accedi"); e.code = "no_session"; throw e; }
    try { const j = await call("/auth/v1/token?grant_type=password", { body: { email: ses.email, password: String(pw || "") } }); takeSession(j); return true; }
    catch (e) { if (e.code === "invalid_credentials" || /invalid login/i.test(e.message)) { const x = new Error("errata"); x.code = "password_errata"; throw x; } throw e; }
  }
  const esitoDa = (e) => (e.code === "password_errata" ? "errata" : e.code === "no_session" ? "accedi" : e.code === "same_password" ? "uguale" : e.code === "weak_password" ? "debole" : e.code === "over_request_rate_limit" || e.code === "over_email_send_rate_limit" ? "troppi-tentativi" : e.code === "email_exists" ? "usata" : /failed to fetch|network/i.test(e.message || "") ? "rete" : "errore");
  async function cambiaPasswordAccount({ attuale, nuova, ripeti }) {
    nuova = String(nuova || ""); attuale = String(attuale || "");
    if (!ses) return { ok: false, esito: "accedi", errore: "Accedi per cambiare la password." };
    if (!attuale) return { ok: false, esito: "errata", errore: ESITI_PW.errata };
    if (nuova.length < 8) return { ok: false, esito: "corta", errore: "La nuova password deve avere almeno 8 caratteri." };
    if (nuova === attuale) return { ok: false, esito: "uguale", errore: "La nuova password deve essere diversa da quella attuale." };
    if (ripeti !== undefined && String(ripeti) !== nuova) return { ok: false, esito: "non-coincidono", errore: "Le due password nuove non coincidono." };
    try {
      await riconferma(attuale);
      const t = await token(); await call("/auth/v1/user", { method: "PUT", token: t, body: { password: nuova } });
      /* esco dagli altri dispositivi: chi aveva la vecchia password resta fuori; questo dispositivo resta collegato */
      try { await call("/auth/v1/logout?scope=others", { token: t }); } catch { /* ok */ }
      dbg0("password cambiata: altre sessioni chiuse"); return ok({ esito: "ok" });
    } catch (e) { return { ok: false, esito: esitoDa(e), errore: e.code === "password_errata" ? ESITI_PW.errata : msg(e) }; }
  }
  async function cambiaEmailAccount({ email, password }) {
    email = String(email || "").trim(); const attuale = ses && ses.email ? ses.email.toLowerCase() : "";
    if (!ses) return { ok: false, esito: "accedi", errore: "Accedi per cambiare l'email." };
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return { ok: false, esito: "non-valida", errore: "Email non valida." };
    if (email.toLowerCase() === attuale) return { ok: false, esito: "uguale", errore: "È già l'email di questo account." };
    if (!password) return { ok: false, esito: "errata", errore: ESITI_PW.errata };
    try {
      await riconferma(password);
      const t = await token(); const j = await call("/auth/v1/user" + back(), { method: "PUT", token: t, body: { email } });
      emailInAttesa = (j && j.new_email) || email; emailCambiata = false; dbg0("cambio email richiesto: attesa di conferma"); emit();
      return ok({ esito: "inviata", email: emailInAttesa });
    } catch (e) { return { ok: false, esito: esitoDa(e), errore: e.code === "password_errata" ? ESITI_PW.errata : msg(e) }; }
  }
  async function eliminaSessione(id) {
    if (String(id).startsWith("cam:")) {
      const k = String(id).slice(4);
      try { await rest("ciak_partecipazioni?chiave=eq." + encodeURIComponent(k), { method: "DELETE" }); partecipazioni = partecipazioni.filter((x) => x.chiave !== k); salvaCoda(codaCamera().filter((x) => x.k !== k)); emit(); return ok({}); } catch (e) { return ko(e); }
    }
    try { await rest("ciak_sessioni?id=eq." + encodeURIComponent(id), { method: "DELETE" }); sessioni = sessioni.filter((x) => x.id !== id); emit(); return ok({}); } catch (e) { return ko(e); }
  }
  /* tre colori dell'app (Pro): {principale, secondario, terziario} oppure null per i predefiniti */
  async function salvaColori(c) {
    if (!ses) return ko("Non sei dentro.");
    const hex = (x) => (/^#[0-9a-fA-F]{6}$/.test(String(x || "")) ? String(x).toUpperCase() : null);
    const v = c && hex(c.principale) && hex(c.secondario) && hex(c.terziario) ? { principale: hex(c.principale), secondario: hex(c.secondario), terziario: hex(c.terziario) } : null;
    try { await rest("ciak_profili?user_id=eq." + encodeURIComponent(ses.id), { method: "PATCH", body: { colori: v } }); if (prof) prof.colori = v; emit(); return ok({}); } catch (e) { return ko(e); }
  }
  /* dashboard del titolare: funzioni sul server che controllano il ruolo admin e registrano ogni consultazione */
  const rpc = async (nome, body) => { const t = await token(); if (!t) throw new Error("non autenticato"); return call("/rest/v1/rpc/" + nome, { token: t, body: body || {} }); };
  const adm = {
    riepilogo: () => rpc("ciak_admin_riepilogo"), cerca: (testo, tipo) => rpc("ciak_admin_cerca", { p_testo: testo || "", p_tipo: tipo || "sessione" }),
    dettaglio: (id) => rpc("ciak_admin_dettaglio", { p_id: id }), codici: () => rpc("ciak_admin_codici"),
    creaCodice: (o) => rpc("ciak_admin_crea_codice", { p_per: o.per || "", p_ore: Number(o.ore) || 0, p_scade: o.scadenza || null, p_usi_max: Number(o.usiMax) || 1, p_permessi: o.permessi || {} }),
    revocaCodice: (id) => rpc("ciak_admin_revoca_codice", { p_id: id }),
  };
  async function setNome(nome) {
    if (!ses) return ko("Non sei dentro.");
    const n = String(nome || "").trim().slice(0, 60); if (!n) return ko("Scrivi un nome.");
    try { await rest("ciak_profili?user_id=eq." + encodeURIComponent(ses.id), { method: "PATCH", body: { nome: n } }); if (prof) prof.nome = n; emit(); return ok({}); } catch (e) { return ko(e); }
  }
  async function signOut() { pass = null;
    const t = ses && ses.access; ses = null; prof = null; admin = false; emailInAttesa = ""; emailCambiata = false; save(null);
    if (t) { try { await call("/auth/v1/logout?scope=local", { token: t }); } catch { /* ok */ } }
    emit(); return ok({});
  }
  /* se si torna dal link della email, l'indirizzo contiene i token nel frammento (#access_token=...) */
  let recupero = ""; /* "" | "form" (link di recupero valido) | "scaduto" */
  function fromHash() {
    const h = location.hash || "";
    if (/error_code=otp_expired|error=access_denied/.test(h)) { recupero = "scaduto"; try { history.replaceState(null, "", location.pathname + location.search); } catch { /* ok */ } return false; }
    if (!/access_token=/.test(h)) return false;
    if (/type=recovery/.test(h)) recupero = "form";
    if (/type=email_change/.test(h)) emailCambiata = true;
    const q = new URLSearchParams(h.replace(/^#\/?/, "")); const a = q.get("access_token"); if (!a) return false;
    ses = { access: a, refresh: q.get("refresh_token"), exp: Date.now() + (Number(q.get("expires_in")) || 3600) * 1000 - 30000, id: null, email: null };
    save(ses); try { history.replaceState(null, "", location.pathname + location.search); } catch { /* ok */ }
    return true;
  }
  /* profilo: lo legge; se manca lo crea (piano gratis) con la funzione ciak_crea_profilo */
  let pass = null; /* pass attivo da codice invito: {fino, permessi} */
  const passOk = () => !!pass && pass.stato === "attivo" && (!pass.fino || new Date(pass.fino).getTime() > Date.now());
  const passVisibile = () => (passOk() || (!!pass && pass.stato === "da-attivare" && (!pass.utilizzabile_fino || new Date(pass.utilizzabile_fino).getTime() > Date.now()))) ? pass : null;
  async function attivaPass() {
    const t = await token(); if (!t) return { esito: "accesso" };
    try { const r = await call("/rest/v1/rpc/ciak_attiva_pass", { token: t, body: {} }); await profile(true); emit(); return r || { esito: "errore" }; } catch (e) { return { esito: "errore", msg: String((e && e.message) || e) }; }
  }
  /* elimina i dati Ciak dell'utente (e l'accesso, se non serve alla vecchia app): funzione ciak_elimina_mio_account */
  async function eliminaAccount() {
    const t = await token(); if (!t) return { esito: "accesso" };
    try {
      const r = await call("/rest/v1/rpc/ciak_elimina_mio_account", { token: t, body: {} });
      if (r && r.esito === "ok") { await signOut(); return { esito: "ok", accesso: r.accesso }; }
      return { esito: (r && r.esito) || "errore" };
    } catch (e) { return { esito: "errore", msg: String((e && e.message) || e) }; }
  }
  async function usaCodice(codice) {
    const t = await token(); if (!t) return { esito: "accesso" };
    try { const r = await call("/rest/v1/rpc/ciak_usa_codice", { token: t, body: { p_codice: String(codice || "") } }); if (r && r.esito === "valido") { await profile(true); emit(); } return r || { esito: "non-valido" }; } catch (e) { return { esito: "errore", msg: String((e && e.message) || e) }; }
  }
  async function profile(force, nome) {
    if (!ses) return null;
    if (prof && !force && Date.now() - profAt < 60000) return prof;
    const t = await token(); if (!t) return null;
    try {
      let rows = await call("/rest/v1/ciak_profili?select=*", { method: "GET", token: t });
      if (!rows || !rows.length) { const r = await call("/rest/v1/rpc/ciak_crea_profilo", { token: t, body: { p_nome: String(nome || (ses.email || "").split("@")[0] || "") } }); rows = [r]; }
      prof = rows[0]; profAt = Date.now();
      try { const u = await call("/auth/v1/user", { method: "GET", token: t }); if (u) { emailInAttesa = u.new_email || ""; if (u.email && ses && u.email !== ses.email) { ses.email = u.email; save(ses); } } } catch { /* ok */ }
      try { const pa = await call("/rest/v1/rpc/ciak_pass_attivo", { token: t, body: {} }); pass = pa && pa.permessi ? pa : null; } catch { pass = null; }
      try { admin = (await call("/rest/v1/rpc/ciak_is_admin", { token: t, body: {} })) === true; } catch { admin = false; }
      if (!ses.id && prof && prof.user_id) { ses.id = prof.user_id; save(ses); }
    } catch { /* offline o tabelle non pronte: resta senza profilo */ }
    return prof;
  }

  /* ---- Dati dell'utente: preset e storico delle sessioni (tabelle ciak_preset, ciak_sessioni) ---- */
  const KEYS = ["loc", "cam", "col", "main", "res", "rec", "conf", "stat", "pc", "del", "view", "cmd"];
  let presets = [], sessioni = [];
  const rest = async (path, o = {}) => { const t = await token(); if (!t) throw new Error("non autenticato"); return call("/rest/v1/" + path, { ...o, token: t }); };
  /* il payload può arrivare come {nome, info, valori} (contratto) oppure piatto {name, info, loc, cam, ...} (editor della Home) */
  function normPreset(p) {
    p = p || {}; const v = {}, src = p.valori && typeof p.valori === "object" ? p.valori : p;
    KEYS.forEach((k) => { if (src[k] !== undefined) v[k] = src[k]; });
    return { id: p.id || null, nome: String(p.nome || p.name || "").trim().slice(0, 60), info: String(p.info || "").trim().slice(0, 300), valori: v };
  }
  async function loadPresets() {
    if (!ses) { presets = []; return presets; }
    try { const rows = await rest("ciak_preset?select=id,nome,info,valori&order=creato_il.asc", { method: "GET" }); presets = rows || []; } catch { /* resta la lista di prima */ }
    return presets;
  }
  async function savePreset(p) {
    const n = normPreset(p); if (!n.nome) return ko("Dai un nome al preset.");
    try {
      if (n.id) await rest("ciak_preset?id=eq." + encodeURIComponent(n.id), { method: "PATCH", body: { nome: n.nome, info: n.info, valori: n.valori, aggiornato_il: new Date().toISOString() } });
      else await rest("ciak_preset", { body: { user_id: ses.id, nome: n.nome, info: n.info, valori: n.valori } });
      await loadPresets(); emit(); return ok({});
    } catch (e) { return ko(e); }
  }
  async function deletePreset(id) { try { await rest("ciak_preset?id=eq." + encodeURIComponent(id), { method: "DELETE" }); await loadPresets(); emit(); return ok({}); } catch (e) { return ko(e); } }
  async function duplicatePreset(id) {
    const x = presets.find((q) => q.id === id); if (!x) return ko("Preset non trovato.");
    return savePreset({ nome: (x.nome + " (copia)").slice(0, 60), info: x.info, valori: x.valori });
  }
  /* sessioni fatte come camera: il dispositivo le annota (gdc.camSess), qui vanno sull'account e da lì si leggono */
  const codaCamera = () => { try { return JSON.parse(localStorage.getItem("gdc.camSess") || "[]"); } catch { return []; } };
  const salvaCoda = (L) => { try { localStorage.setItem("gdc.camSess", JSON.stringify(L)); } catch { /* ok */ } };
  let partecipazioni = [];
  async function inviaCamera() {
    if (!ses) return; const da = codaCamera().filter((x) => x.k && (!x.uid || x.uid === ses.id) && x.inviate !== x.clip); if (!da.length) return;
    const t = await token(); if (!t) return;
    await call("/rest/v1/ciak_partecipazioni?on_conflict=user_id,chiave", { token: t, extra: { Prefer: "resolution=merge-duplicates,return=minimal" }, body: da.map((x) => ({ user_id: ses.id, chiave: x.k, nome: String(x.nome || "Sessione").slice(0, 80), camera: String(x.camera || "Camera").slice(0, 40), clip: Math.min(100000, x.clip || 0), creato_il: new Date(x.t || Date.now()).toISOString() })) });
    const fatte = new Map(da.map((x) => [x.k, x.clip])); salvaCoda(codaCamera().map((x) => (fatte.has(x.k) ? { ...x, uid: ses.id, inviate: fatte.get(x.k) } : x)));
  }
  async function loadSessioni() {
    if (!ses) { sessioni = []; partecipazioni = []; return sessioni; }
    try { await inviaCamera(); } catch { /* si riprova alla prossima apertura */ }
    try { partecipazioni = (await rest("ciak_partecipazioni?select=chiave,nome,camera,clip,creato_il&order=creato_il.desc&limit=30", { method: "GET" })) || []; } catch { /* ok */ }
    try { sessioni = (await rest("ciak_sessioni?select=id,nome,codice,stato,creato_il,riepilogo&order=creato_il.desc&limit=30", { method: "GET" })) || []; } catch { /* ok */ }
    return sessioni;
  }
  /* registra una sessione nello storico (keepalive: la pagina può ricaricarsi subito dopo) */
  async function addSessione({ nome, codice }) {
    if (!ses) return; const t = await token(); if (!t) return;
    try { await fetch(CFG.u + "/rest/v1/ciak_sessioni", { method: "POST", keepalive: true, headers: { apikey: CFG.k, "Content-Type": "application/json", Authorization: "Bearer " + t }, body: JSON.stringify({ user_id: ses.id, nome: String(nome || "").slice(0, 60), codice: String(codice || "") }) }); } catch { /* ok */ }
  }
  /* il titolo cambiato in regia vale anche nello storico */
  async function rinominaSessione(codice, nome) {
    if (!ses || !codice) return; const t = await token(); if (!t) return; const n = String(nome || "").slice(0, 60);
    try { await fetch(CFG.u + "/rest/v1/ciak_sessioni?user_id=eq." + encodeURIComponent(ses.id) + "&codice=eq." + encodeURIComponent(codice) + "&stato=eq.attiva", { method: "PATCH", keepalive: true, headers: { apikey: CFG.k, "Content-Type": "application/json", Authorization: "Bearer " + t }, body: JSON.stringify({ nome: n }) }); } catch { /* ok */ }
    sessioni = sessioni.map((x) => (x.codice === codice && x.stato === "attiva" ? { ...x, nome: n } : x)); emit();
  }
  /* la sessione finisce: la segno conclusa (la riconosco dal codice del canale, scritto alla creazione) */
  async function concludiSessione(codice, riep) {
    if (!ses || !codice) return; const t = await token(); if (!t) return;
    try { await fetch(CFG.u + "/rest/v1/ciak_sessioni?user_id=eq." + encodeURIComponent(ses.id) + "&codice=eq." + encodeURIComponent(codice) + "&stato=eq.attiva", { method: "PATCH", keepalive: true, headers: { apikey: CFG.k, "Content-Type": "application/json", Authorization: "Bearer " + t }, body: JSON.stringify({ stato: "conclusa", conclusa_il: new Date().toISOString(), ...(riep ? { riepilogo: riep } : {}) }) }); } catch { /* ok */ }
    sessioni = sessioni.map((x) => (x.codice === codice && x.stato === "attiva" ? { ...x, stato: "conclusa", riepilogo: riep || x.riepilogo } : x)); emit();
  }
  const codiceCorrente = () => { try { return String((JSON.parse(localStorage.getItem("gdc.pair") || "null") || {}).c || "").slice(0, 8).toUpperCase(); } catch { return ""; } };
  const inCorso = (x) => x.stato === "attiva" && !!x.codice && x.codice === codiceCorrente() && (() => { try { return !!JSON.parse(localStorage.getItem("gdc.session") || "null"); } catch { return false; } })();
  const fmtQuando = (iso) => { try { return new Date(iso).toLocaleString("it-IT", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }); } catch { return ""; } };
  const piano = () => (!ses ? "nessuno" : prof ? (prof.piano === "pro" || passOk() ? "pro" : prof.piano) : "gratis");
  const vocCamera = () => partecipazioni.map((x) => { const come = `Come camera · ${x.camera || "Camera"}`; return { t: Date.parse(x.creato_il) || 0, id: "cam:" + x.chiave, titolo: x.nome || "Sessione", quando: fmtQuando(x.creato_il), camere: "", durata: "", clip: x.clip ? String(x.clip) : "", segni: "", stato: "ok", "stato-testo": come, codice: "", dettaglio: come }; });
  const conCamera = (l) => [...l, ...vocCamera()].sort((a, b) => b.t - a.t);
  window.GDC_ACCT = {
    signUp, signIn, magic, recover, signOut, setNome, usaCodice, eliminaAccount, get pass() { return passVisibile(); }, attivaPass, concludiSessione, rinominaSessione, salvaColori, eliminaSessione, cambiaPassword, cambiaPasswordAccount, cambiaEmailAccount, get emailInAttesa() { return emailInAttesa; }, get emailCambiata() { return emailCambiata; }, chiudiRecupero: () => { recupero = ""; }, get recupero() { return recupero; }, profile, token, msg, loadPresets, savePreset, deletePreset, duplicatePreset, loadSessioni, addSessione,
    get sessioniLista() { return conCamera(sessioni.map((x) => { const r = x.riepilogo || {}, live = inCorso(x), resto = Number(r.sospese) || 0; return { t: Date.parse(x.creato_il) || 0, id: x.id, titolo: x.nome || "Sessione", quando: fmtQuando(x.creato_il), camere: r.camere != null ? String(r.camere) : "", durata: r.durata || "", clip: r.clip != null ? String(r.clip) : "", segni: r.segni != null ? String(r.segni) : "", stato: live ? "in-corso" : resto ? "da-scaricare" : "ok", "stato-testo": live ? "In corso" : resto ? `${resto} clip rimaste sui telefoni` : "Conclusa", codice: x.codice || "" }; })); },
    get colori() { return (prof && prof.colori) || null; },
    get presets() { return presets; }, get storico() { return conCamera(sessioni.map((x) => ({ t: Date.parse(x.creato_il) || 0, id: x.id, titolo: x.nome || "Sessione", quando: fmtQuando(x.creato_il), dettaglio: x.codice ? "Codice " + x.codice : "" }))); },
    get admin() { return admin; }, adm,
    get logged() { return !!ses; }, get email() { return (ses && ses.email) || ""; }, get nome() { return (prof && prof.nome) || ""; }, get piano() { return piano(); },
    onChange: (f) => listeners.push(f),
  };
  const dati = () => Promise.all([loadPresets(), loadSessioni()]).then(emit);
  listeners.push(() => { if (ses && !dati.fatto) { dati.fatto = true; dati(); } if (!ses) { dati.fatto = false; presets = []; sessioni = []; partecipazioni = []; } });
  if (fromHash()) profile(true).then(emit);
  else if (ses) profile().then(emit);
})();
