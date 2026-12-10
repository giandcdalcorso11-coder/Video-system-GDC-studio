"use strict";
/* ===== Permessi delle camere e modo di ripresa ===== */
// Permesso: il telefono può avviare e fermare la registrazione da solo. Il valore voluto sta nel record di ogni camera (c.localRec)
// e si rimanda alla camera se il suo stato dice altro; "per tutte" lo imposta su tutte e sulle camere che entreranno.
const Perm = {
  all: store.get("gdc.permAll", false), syncAt: {},
  setCam(id, v) { const c = camById(id); if (!c) return; c.localRec = !!v; saveCams(); command(id, { cmd: "perm_cfg", localRec: !!v }); dbg("info", "camere", `${id}: la camera ${v ? "può" : "non può"} avviare e fermare da sola`); this.render(); },
  setAll(v) { this.all = !!v; store.set("gdc.permAll", this.all); cameras.forEach((c) => { c.localRec = this.all; }); saveCams(); cameras.forEach((c) => state[c.id] && state[c.id].online && command(c.id, { cmd: "perm_cfg", localRec: this.all })); dbg("info", "camere", `tutte le camere ${this.all ? "possono" : "non possono"} avviare e fermare da sole`); refresh(); },
  sync(c, st) { if (c.localRec === undefined || st.localRec === c.localRec) return; const now = Date.now(); if (now - (this.syncAt[c.id] || 0) < 20000) return; this.syncAt[c.id] = now; transport.send(c.id, { cmd: "perm_cfg", localRec: !!c.localRec }); },
  panel() {
    if (!REAL) return "";
    return `<section class="panel" id="permPanel"><label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="permAllChk" style="width:auto;min-height:0"> Tutte le camere possono avviare e fermare la registrazione da sole</label>
      <div class="muted" style="margin:2px 0 0 26px;font-size:13px">Spenta, comanda solo la regia. Vale anche per i telefoni che entreranno; si può cambiare camera per camera nel dettaglio. L'ultima parola è sempre della regia: il suo STOP ferma ogni camera.</div></section>`;
  },
  render() { const c = $("#permAllChk"); if (!c) return; const v = cameras.map((x) => !!x.localRec), n = v.filter(Boolean).length; c.checked = v.length ? n === v.length : this.all; c.indeterminate = n > 0 && n < v.length; },
};
// Modo di ripresa di ogni camera: Video o Time-lapse. REC tutte e STOP tutte fanno partire e fermare ogni camera nel suo modo.
const Mode = {
  of(c) { return c && (c.mode === "timelapse" || c.mode === "foto") ? c.mode : "video"; },
  tl(c) { return { mode: "auto", int: 5, fps: 30, q: 0.92, ...((c && c.tl) || {}) }; },
  ser: { on: false, int: 5, total: 0, ...(store.get("gdc.serie", {}) || {}) }, // scatto perpetuo: cadenza (s) e durata totale (s, 0 = infinito), uguali per tutte le camere
  saveSer(patch) { Object.assign(this.ser, patch); store.set("gdc.serie", this.ser); dbg("info", "camere", `scatto perpetuo: ${this.ser.on ? "attivo" : "singolo"}, cadenza ${this.ser.int} s, durata ${this.ser.total ? this.ser.total / 60 + " min" : "infinita"}`); cameras.forEach((c) => { if (this.of(c) === "foto" && state[c.id] && state[c.id].online) command(c.id, { cmd: "set_mode", mode: "foto", serie: !!this.ser.on }); }); refresh(); },
  setMode(id, m, quiet) { const c = camById(id); if (!c) return; c.mode = m === "timelapse" || m === "foto" ? m : "video"; saveCams(); dbg("info", "camere", `${id}: modo di ripresa ${c.mode}`); if (REAL && state[id] && state[id].online) command(id, { cmd: "set_mode", mode: c.mode, serie: !!this.ser.on }); if (!quiet) refresh(); },
  setAll(m) { cameras.forEach((c) => this.setMode(c.id, m, true)); refresh(); },
  /* Video/Foto/Time-lapse si sceglie anche sul telefono: se cambia lì la regia lo segue; al primo stato dopo il collegamento vale quello della regia */
  syncCap(c, cap, prev) {
    const mine = this.of(c);
    if (prev === undefined) { if (mine !== cap || (mine === "foto" && !!state[c.id].capSer !== !!this.ser.on)) command(c.id, { cmd: "set_mode", mode: mine, serie: !!this.ser.on }); return; }
    if (cap !== prev && cap !== mine) { c.mode = cap; saveCams(); dbg("info", "camere", `${c.id}: modo cambiato sul telefono: ${cap}`); if (typeof refresh === "function") refresh(); }
  },
  allMode() { const on = cameras.filter((c) => state[c.id] && state[c.id].online); if (!on.length) return ""; const m = this.of(on[0]); return on.every((c) => this.of(c) === m) ? m : "misto"; },
  startLabel(c) { const m = this.of(c); return m === "foto" ? (this.ser.on ? "◉ Avvia scatto" : "◉ Scatta") : m === "timelapse" ? "● Avvia time-lapse" : "● REC"; },
  saveTl(id, patch) { const c = camById(id); if (!c) return; c.tl = { ...this.tl(c), ...patch }; saveCams(); },
  start(id) { const c = camById(id), st = state[id]; if (!c || !st || !st.online || st.rec || st.tl) return; if (this.of(c) === "foto") { if (this.ser.on) { if (!(st.ser && st.ser.on)) command(id, { cmd: "serie_start", int: this.ser.int, total: this.ser.total }); } else command(id, { cmd: "photo" }); return; } if (this.of(c) === "timelapse") { const t = this.tl(c); command(id, { cmd: "tl_start", mode: t.mode, int: t.int, fps: t.fps, q: t.q }); } else command(id, { cmd: "rec_start" }); },
  stop(id) { const st = state[id]; if (!st) return; if (st.rec) command(id, { cmd: "rec_stop" }); else if (st.ser && st.ser.on) command(id, { cmd: "serie_stop" }); else if (st.tl && st.tl.stage === "shooting") command(id, { cmd: "tl_stop" }); },
  serToggle(id) { const st = state[id]; if (!st || !st.online) return; if (st.ser && st.ser.on) command(id, { cmd: "serie_stop" }); else command(id, { cmd: "serie_start", int: this.ser.int, total: this.ser.total }); },
  busy(st) { return !!(st && ((st.ser && st.ser.on) || st.rec || (st.tl && st.tl.stage === "shooting"))); },
};
document.addEventListener("change", (e) => {
  if (e.target.id === "permAllChk") { Perm.setAll(e.target.checked); return; }
  const lc = e.target.closest("#localRecChk"); if (lc) { Perm.setCam(lc.closest("[data-cam]").dataset.cam, lc.checked); return; }
  const ms = e.target.closest("#modeSel"); if (ms) { Mode.setMode(ms.closest("[data-cam]").dataset.cam, ms.value); }
});

/* selettore Video / Foto per tutte le camere (come sull'iPhone) */
document.addEventListener("click", (e) => { const b = e.target.closest("[data-capall]"); if (b && REAL) { Mode.setAll(b.dataset.capall); } });
{ const st = document.createElement("style"); st.textContent = `.capSegD{display:inline-flex;gap:3px;background:var(--panel-2,#222);padding:3px;border-radius:999px;border:1px solid var(--line,#444)}
.capSegD button{border:0;background:transparent;min-height:34px;min-width:64px;padding:4px 14px;border-radius:999px;color:var(--muted,#999);font-weight:700;margin:0;font:inherit;font-weight:700;cursor:pointer}
.capSegD button[aria-pressed="true"]{background:#FFD60A;color:#000}
.capSegD[hidden]{display:none}`; document.head.appendChild(st); }
