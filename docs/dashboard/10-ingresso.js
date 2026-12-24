"use strict";
// ingresso di nuovi telefoni: QR + conferma (accetta / rifiuta) decisa dalla regia
// sessione: nome e "nuova sessione" (nuovo canale = nuovo QR, nuove chiavi, elenco camere vuoto)
const Session = {
  cur: store.get("gdc.session", null) || { name: "", start: Date.now() },
  label() { return this.cur.name ? this.cur.name : "Sessione senza nome"; },
  save() { store.set("gdc.session", this.cur); },
  /* codice della sessione: 8 caratteri ricavati dal canale (es. A3F9-0C2B), da leggere a voce */
  code() { try { const c = (pairing && pairing.c) || GDC_RT.Pair.load().c || ""; const s = String(c).slice(0, 8).toUpperCase(); return s.length === 8 ? s.slice(0, 4) + "-" + s.slice(4) : "—"; } catch { return "—"; } },
  rename(n) { this.cur.name = String(n || "").replace(/[<>&"]/g, "").trim().slice(0, 60); this.save(); this.paint(); dbg("info", "sessione", `nome: “${this.cur.name}”`); },
  paint() { const el = $("#sessTxt"); if (el) el.textContent = REAL ? this.label() + " · " : ""; const r = $("#sessRowName"); if (r) r.textContent = this.label(); },
  /* avvisa le camere sul canale vecchio: così non restano accese senza nessuno che le comandi, e chiedono un QR valido */
  async notifyEnd() {
    if (REAL && cameras.length && typeof transport !== "undefined" && transport.rt) {
      for (const c of cameras) { try { transport.send(c.id, { cmd: "session_end", name: this.cur.name }); } catch { /* ok */ } }
      try { await Promise.race([transport.q || Promise.resolve(), new Promise((r) => setTimeout(r, 2500))]); } catch { /* ok */ }
      await new Promise((r) => setTimeout(r, 1200)); dbg("info", "sessione", `avviso di chiusura inviato a ${cameras.length} camere sul canale vecchio`);
    }
  },
  async begin(name, quiet) {
    if (window.GDC_CTRL && GDC_CTRL.blocks("sessione")) { alert("Non si possono creare nuove sessioni in questo momento. " + GDC_CTRL.why()); return; }
    const old = { nome: this.cur.name, camere: cameras.length };
    await this.notifyEnd();
    this.cur = { name: String(name || "").replace(/[<>&"]/g, "").trim().slice(0, 60), start: Date.now(), ...(this.cur.activity ? { activity: this.cur.activity, venue: this.cur.venue || "", color: this.cur.color || "", pub: !!this.cur.pub } : {}) }; this.save();
    GDC_RT.Pair.save({ u: pairing.u, k: pairing.k, c: GDC_RT.Pair.newChannel() }); // senza chiavi: la regia ne crea di nuove al riavvio
    store.set(CAM_KEY, []); store.set("gdc.rejected", []);
    dbg("info", "sessione", `nuova sessione “${this.cur.name}”: nuovo canale, chiavi rifatte, elenco camere azzerato`, old);
    store.set("gdc.addOpenNext", !quiet); // dopo il ricaricamento si apre da sola la finestra con il QR nuovo: serve subito per rimettere le camere in sessione
    location.reload();
  },
};
/* Numero massimo di camere della sessione: per ora un valore unico (8); con i piani sarà 4 gratis e 8 con Pro o pass. Per le prove: ?maxcams=N */
const Plan = { max: (() => { const q = Number(new URLSearchParams(location.search).get("maxcams")); return q >= 1 && q <= 64 ? Math.round(q) : 8; })(), full: {}, isFull() { return cameras.length >= this.max || !!(window.GDC_CTRL && GDC_CTRL.blocks("camera")); },
  refuse(m) { const now = Date.now(); if (!this.full[m.id]) { this.full[m.id] = now; dbg("warn", "camere", `ingresso rifiutato per limite camere (${cameras.length}/${this.max}): ${m.id}`, { device: m.device, name: m.name }); log("", `“${m.name || m.id}” non può entrare: la sessione ha già ${this.max} camere`); } Join.deny(m.id, "full"); } };
const Join = {
  approve: store.get("gdc.approve", true), pending: {}, ok: new Set(), rejected: new Set(store.get("gdc.rejected", [])), greeted: {}, denied: {}, qrOpen: store.get("gdc.qrOpen", false),
  hold(m) {
    const now = Date.now(), p = this.pending[m.id]; this.pending[m.id] = { m, first: p ? p.first : now, seen: now };
    if (!p) { dbg("info", "camere", `richiesta di ingresso da ${m.id}`, { device: m.device, name: m.name, os: m.os, batteria: m.battery }); log("", `“${m.name || m.id}” (${m.device || "telefono"}) chiede di entrare`); this.render(); }
  },
  accept(id) { const p = this.pending[id]; if (!p) return; delete this.pending[id]; if (Plan.isFull()) { Plan.refuse(p.m); this.render(); return; } this.ok.add(id); dbg("info", "camere", `accettata ${id}`); transport.onCamState(p.m); /* crea la camera (con il suo numero) e le comunica l'ingresso */ if (camById(id)) { this.greeted[id] = 0; this.greet(id); } this.render(); },
  reject(id) { delete this.pending[id]; this.rejected.add(id); store.set("gdc.rejected", [...this.rejected]); this.denied[id] = Date.now(); transport.send(id, { cmd: "join_result", ok: false }); dbg("info", "camere", `rifiutata ${id}`); log("", "Telefono rifiutato"); this.render(); if (curDetail == null) route(); },
  greet(id) { const now = Date.now(); if (now - (this.greeted[id] || 0) > 60000) { this.greeted[id] = now; transport.send(id, { cmd: "join_result", ok: true, label: labelOf(id), session: Session.cur.name || "" }); } },
  deny(id, why) { const now = Date.now(); if (now - (this.denied[id] || 0) > 20000) { this.denied[id] = now; transport.send(id, { cmd: "join_result", ok: false, ...(why ? { why, max: Plan.max } : {}) }); } },
  sweep() { const now = Date.now(); let ch = false; for (const id in this.pending) if (now - this.pending[id].seen > 8000) { delete this.pending[id]; ch = true; } if (ch) this.render(); },
  render() {
    { const cc = $("#camCount"); if (cc) cc.innerHTML = `Camere collegate: <b>${cameras.length}</b> di ${Plan.max}${cameras.length >= Plan.max ? " · limite raggiunto" : ""}`; }
    let el = $("#joinBar"); if (!el) { el = document.createElement("div"); el.id = "joinBar"; const v = $("#view"); v.parentNode.insertBefore(el, v); }
    const ids = Object.keys(this.pending); el.hidden = !ids.length;
    const html = ids.map((id) => { const m = this.pending[id].m, sp = m.space && m.space.known ? ` · spazio per circa ${m.space.minLeft} min` : "";
      return `<section class="panel" style="margin-bottom:12px;border-color:var(--warn,#c77d00);display:flex;flex-wrap:wrap;gap:12px;align-items:center"><div style="flex:1;min-width:220px"><b>“${esc(m.name || id)}” vuole entrare</b><div class="muted">${esc(m.device || "Telefono")} · ${esc(m.os || "—")}${m.battery != null ? " · batteria " + Math.round(m.battery) + "%" : ""}${sp}</div></div><button class="ghost" data-jn="rej" data-id="${esc(id)}">Rifiuta</button><button class="primary" data-jn="acc" data-id="${esc(id)}">Accetta</button></section>`; }).join("") + (ids.length > 1 ? `<div style="margin:-4px 0 12px;text-align:right"><button class="ghost" data-jn="all">Accetta tutte (${ids.length})</button></div>` : "");
    el.innerHTML = html; const mb = $("#joinModalBar"); if (mb) { mb.innerHTML = html; }
  },
  link() { const l = GDC_RT.Pair.link("camera.html", pairing); return new URLSearchParams(location.search).get("dev") === "1" ? l.replace("#", "?dev=1#") : l; },
  panel() {
    if (!REAL) return "";
    if (typeof PubUI !== "undefined" && PubUI.sessionOn()) return PubUI.qrPanel();
    return `<section class="panel" id="addPhone"><div class="row"><h2 style="margin:0">Aggiungi un telefono</h2><button id="qrBtn">${this.qrOpen ? "Nascondi QR" : "Mostra QR"}</button></div>
      <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end;margin-top:10px"><div style="flex:1;min-width:200px"><label for="sessName" class="muted" style="font-size:13px">Nome della sessione</label><input id="sessName" type="text" maxlength="60" placeholder="Per esempio: Set di domenica" value="${esc(Session.cur.name)}" style="width:100%"></div></div>
      <div id="camCount" class="muted" style="margin:6px 0 0;font-size:13px">Camere collegate: <b>${cameras.length}</b> di ${Plan.max}${cameras.length >= Plan.max ? " · limite raggiunto" : ""}</div>
      <div class="muted" style="margin:4px 0 0;font-size:13px">Con “Nuova sessione” il QR cambia: i telefoni collegati ora dovranno rientrare con il nuovo QR. Le clip restano sui telefoni.</div>
      <label style="display:flex;gap:8px;align-items:center;margin-top:10px"><input type="checkbox" id="apprChk" style="width:auto;min-height:0" ${this.approve ? "checked" : ""}> Chiedi conferma prima di far entrare un telefono nuovo</label>
      <div class="muted" style="margin:2px 0 0 26px;font-size:13px">${this.approve ? "Un telefono nuovo compare qui con Accetta e Rifiuta. Quelli già collegati rientrano da soli." : "Chi apre il link entra subito, senza chiedere."}</div>
      <div id="qrBox" ${this.qrOpen ? "" : "hidden"} style="margin-top:12px"><div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center"><div id="qrImg" style="background:#fff;padding:10px;border-radius:10px;width:340px;height:340px;box-sizing:border-box"></div><div style="flex:1;min-width:200px"><div>Sul telefono apri la <b>fotocamera</b> e inquadra il QR, poi tocca il link che compare.</div><div class="muted" style="margin-top:6px">Funziona con iPhone e Android. Il telefono si collega già a questa regia.</div><div class="row" style="margin-top:10px;justify-content:flex-start"><button class="ghost" id="qrCopy">Copia link</button>${this.rejected.size ? `<button class="ghost" id="rejClr">Dimentica i rifiutati (${this.rejected.size})</button>` : ""}</div></div></div></div></section>`;
  },
  draw() { Session.paint(); const b = $("#qrImg"); if (!b || !this.qrOpen) return; try { const q = qrcode(0, "L"); q.addData(this.link()); q.make(); b.innerHTML = q.createSvgTag({ cellSize: 4, margin: 16, scalable: true }); const sv = b.querySelector("svg"); if (sv) { sv.style.width = "100%"; sv.style.height = "100%"; } } catch (e) { b.textContent = "QR non generabile: " + e.message; dbg("error", "ui", `QR: ${e.message}`); } },
};
document.addEventListener("click", async (e) => {
  const j = e.target.closest("[data-jn]"); if (j) { if (j.dataset.jn === "all") { Object.keys(Join.pending).forEach((id) => Join.accept(id)); return; } j.dataset.jn === "acc" ? Join.accept(j.dataset.id) : Join.reject(j.dataset.id); return; }
  if (e.target.closest("#qrBtn")) { Join.qrOpen = !Join.qrOpen; store.set("gdc.qrOpen", Join.qrOpen); const bx = $("#qrBox"); if (bx) bx.hidden = !Join.qrOpen; e.target.closest("#qrBtn").textContent = Join.qrOpen ? "Nascondi QR" : "Mostra QR"; Join.draw(); return; }
  if (e.target.closest("#titleEdit")) { const box = $("#sessTitleBox"); if (!box) return; box.innerHTML = `<input id="titleIn" type="text" maxlength="60" value="${esc(Session.cur.name || "")}" aria-label="Titolo della sessione" style="min-width:200px"> <button class="ghost" id="titleOk" aria-label="Salva il titolo">✓</button>`; const i = $("#titleIn"); if (i) { i.focus(); i.select(); } return; }
  if (e.target.closest("#titleOk")) { const i = $("#titleIn"); Session.rename(i ? i.value : ""); const box = $("#sessTitleBox"); if (box) box.innerHTML = `Sessione: <b id="sessRowName">${esc(Session.label())}</b> <button class="ghost" id="titleEdit" aria-label="Cambia il titolo della sessione" title="Cambia il titolo (il codice della sessione resta lo stesso)">✎</button>`; return; }
  if (e.target.closest("#sessEnd")) {
    const rec = cameras.filter((c) => state[c.id] && (state[c.id].rec || state[c.id].tl));
    if (rec.length) { alert(`Ci sono ancora camere in registrazione (${rec.map((c) => c.num || c.name).join(", ")}). Ferma tutto prima di terminare la sessione.`); return; }
    if (!confirm(`Terminare la sessione “${Session.label()}”?\n\nLe camere vengono scollegate (i video restano sui telefoni e si possono ancora scaricare da lì).`)) return;
    dbg("info", "ui", "sessione terminata dalla regia"); Session.begin("", true); return;
  }
  if (e.target.closest("#sessNewHome")) { store.set("gdc.nuovaReady", false); location.hash = "#/nuova"; return; }
  if (e.target.closest("#qrCopy")) { try { await navigator.clipboard.writeText(Join.link()); e.target.textContent = "Copiato ✓"; } catch { e.target.textContent = "Copia non riuscita"; } return; }
  if (e.target.closest("#rejClr")) { Join.rejected.clear(); store.set("gdc.rejected", []); dbg("info", "camere", "rifiuti dimenticati"); route(); }
});
document.addEventListener("change", (e) => {
  if (e.target.id === "sessName") { Session.rename(e.target.value); return; }
  const pn = e.target.closest('[data-bind="proUi"]'); if (pn) { const id = pn.dataset.cam, k = e.target.dataset.pk || e.target.dataset.pm || e.target.dataset.pt; if (k && k !== "reset") { const v = e.target.type === "checkbox" ? e.target.checked : e.target.type === "range" ? Number(e.target.value) : e.target.value; command(id, { cmd: "pro", set: { [k]: v } }); } return; } });
document.addEventListener("input", (e) => { const pn = e.target.closest('[data-bind="proUi"]'); if (pn && e.target.type === "range") { const t = pn.querySelector(`[data-pv="${e.target.dataset.pk}"]`); if (t) t.textContent = e.target.value; clearTimeout(e.target._t); const k = e.target.dataset.pk, id = pn.dataset.cam, v = Number(e.target.value); e.target._t = setTimeout(() => command(id, { cmd: "pro", set: { [k]: v } }), 250); } });
document.addEventListener("click", (e) => { const b = e.target.closest('[data-bind="proUi"] [data-pk="reset"]'); if (b) command(b.closest("[data-cam]").dataset.cam, { cmd: "pro", reset: true }); });
document.addEventListener("change", (e) => { if (e.target.id === "apprChk") { Join.approve = e.target.checked; store.set("gdc.approve", Join.approve); dbg("info", "camere", `conferma prima di far entrare: ${Join.approve}`); if (!Join.approve) Object.keys(Join.pending).forEach((id) => Join.accept(id)); Xfer.refresh(); const t = e.target.parentNode.nextElementSibling; if (t) t.textContent = Join.approve ? "Un telefono nuovo compare qui con Accetta e Rifiuta. Quelli già collegati rientrano da soli." : "Chi apre il link entra subito, senza chiedere."; } });
