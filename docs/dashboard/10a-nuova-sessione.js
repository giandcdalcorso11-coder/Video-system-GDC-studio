"use strict";
/* ===== Pagina "Nuova sessione" (pagina 5 dei mockup) =====
   Un tocco su "Crea sessione"; nome, camere previste e conferma d'ingresso sono facoltativi dietro "Personalizza prima".
   Dopo la creazione: "Sessione pronta" con QR, link da copiare, camere che arrivano (Accetta / Rifiuta, barra sopra) e "Apri la regia".
   Il codice a 8 caratteri e i preset dell'account non esistono ancora (arriveranno con l'account). */
const Nuova = {
  exp: Math.max(1, Math.min(64, Number(store.get("gdc.camsExpected", 3)) || 3)), pers: false, timer: 0,
  ready() { return REAL && store.get("gdc.nuovaReady", false) === true; },
  show() {
    clearInterval(this.timer); Preview.stopAll();
    if (!REAL) { $("#view").innerHTML = `<section class="panel"><h2>Nuova sessione</h2><p class="muted">Disponibile con il collegamento reale.</p></section>`; return; }
    if (this.ready()) { store.set("gdc.addOpenNext", false); this.showReady(); this.timer = setInterval(() => this.tick(), 1500); return; }
    this.showForm();
  },
  showForm() {
    const max = Plan.max;
    $("#view").innerHTML = `<section class="panel" id="nuova" style="max-width:560px;margin:0 auto">
      <h2 style="margin-top:0">Nuova sessione</h2>
      <p class="muted">Un tocco e la sessione è pronta: avrai un QR da far leggere ai telefoni. I telefoni collegati ora dovranno rientrare con il nuovo QR (le clip restano sui telefoni).</p>
      <button class="primary" id="nuCreate" style="width:100%;min-height:52px;font-size:18px">Crea sessione</button>
      <div style="margin-top:14px"><button class="ghost" id="nuPers" aria-expanded="${this.pers}">${this.pers ? "▾" : "▸"} Personalizza prima</button></div>
      <div id="nuPersBox" ${this.pers ? "" : "hidden"} style="margin-top:10px">
        <label class="muted" for="nuName" style="font-size:13px">Nome della sessione (facoltativo)</label>
        <input id="nuName" type="text" maxlength="60" placeholder="Per esempio: Set di domenica" value="${esc(Session.cur.name || "")}" style="width:100%">
        <div class="row" style="gap:10px;align-items:center;margin-top:12px"><span>Camere previste</span>
          <button class="ghost" id="nuMinus" aria-label="Una camera in meno">−</button><b id="nuExp" aria-live="polite">${this.exp}</b><button class="ghost" id="nuPlus" aria-label="Una camera in più">+</button>
          <span class="muted" style="font-size:12px">massimo ${max}</span></div>
        <label style="display:flex;gap:8px;align-items:center;margin-top:12px"><input type="checkbox" id="nuAppr" style="width:auto;min-height:0" ${Join.approve ? "checked" : ""}> Chiedi conferma ai nuovi telefoni</label>
        <div class="muted" style="font-size:12px;margin:2px 0 0 26px">Il nome, le camere previste e la conferma si cambiano anche dopo, dalla regia.</div>
      </div></section>`;
  },
  showReady() {
    Join.qrOpen = true; store.set("gdc.qrOpen", true);
    $("#view").innerHTML = `<section class="panel" id="nuovaReady" style="max-width:640px;margin:0 auto">
      <h2 style="margin-top:0">Sessione pronta${Session.cur.name ? ` · ${esc(Session.cur.name)}` : ""}</h2>
      <div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center">
        <div id="qrImg" style="background:#fff;padding:10px;border-radius:10px;width:300px;height:300px;box-sizing:border-box" role="img" aria-label="Codice QR della sessione"></div>
        <div style="flex:1;min-width:200px"><div>Fai leggere il QR ai telefoni: apri la <b>fotocamera</b>, inquadra il QR e tocca il link che compare.</div>
          <div style="margin-top:10px"><button id="qrCopy">Copia il link</button></div>
          <div class="muted" style="font-size:12px;margin-top:8px">Il QR vale per tutta la sessione, uno per tutte le camere.</div></div></div>
      <h3 style="margin:16px 0 6px">Le camere si collegano <span class="muted" id="nuCount"></span></h3>
      <ul id="nuCams" style="list-style:none;margin:0;padding:0"></ul>
      <div class="muted" style="font-size:12px;margin-top:6px">Chi arriva compare nella barra in alto con Accetta e Rifiuta (se la conferma è accesa).</div>
      <button class="primary" id="nuOpen" style="width:100%;min-height:52px;font-size:18px;margin-top:14px">Apri la regia</button></section>`;
    Join.draw(); this.tick();
  },
  tick() {
    const ul = $("#nuCams"); if (!ul) { clearInterval(this.timer); return; }
    const n = cameras.length, ex = store.get("gdc.camsExpected", this.exp);
    $("#nuCount").textContent = `· ${n} di ${ex} previste`;
    const html = cameras.map((c) => { const st = state[c.id], on = st && st.online; return `<li style="padding:6px 0;border-top:1px solid var(--line,#333)">${on ? "🟢" : "⚪"} <b>${esc(camTitle(c))}</b> <span class="muted">${on ? "collegata" : "non in linea"}</span></li>`; }).join("") || `<li class="muted" style="padding:6px 0">Nessuna camera ancora.</li>`;
    if (ul.innerHTML !== html) ul.innerHTML = html;
  },
};
document.addEventListener("click", (e) => {
  if (!$("#nuova") && !$("#nuovaReady")) return;
  if (e.target.closest("#nuPers")) { Nuova.pers = !Nuova.pers; Nuova.showForm(); return; }
  if (e.target.closest("#nuMinus")) { Nuova.exp = Math.max(1, Nuova.exp - 1); $("#nuExp").textContent = Nuova.exp; return; }
  if (e.target.closest("#nuPlus")) { Nuova.exp = Math.min(Plan.max, Nuova.exp + 1); $("#nuExp").textContent = Nuova.exp; return; }
  if (e.target.closest("#nuCreate")) {
    const nm = $("#nuName"), ap = $("#nuAppr");
    if (ap) { Join.approve = ap.checked; store.set("gdc.approve", Join.approve); }
    store.set("gdc.camsExpected", Math.min(Nuova.exp, Plan.max)); store.set("gdc.nuovaReady", true);
    dbg("info", "sessione", `crea sessione dalla pagina Nuova sessione: camere previste ${Nuova.exp}, conferma ${Join.approve}`);
    Session.begin(nm ? nm.value : ""); return;
  }
  if (e.target.closest("#nuOpen")) { store.set("gdc.nuovaReady", false); clearInterval(Nuova.timer); location.hash = "#/"; return; }
});
