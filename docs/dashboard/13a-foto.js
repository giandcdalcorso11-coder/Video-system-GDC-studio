"use strict";
/* ===== Foto e time-lapse in regia: selettore Video | Foto | Time-lapse per tutte le camere e impostazioni di scatto =====
   Il selettore sta accanto a REC tutte (e nella barra della sessione Pubblica). L'ingranaggio apre le impostazioni del modo scelto:
   Foto: scatto singolo o perpetuo (cadenza e durata totale); Time-lapse: automatico o a intervallo. */
const FotoUI = {
  PI: [1, 2, 5, 10, 30, 60], PT: [0, 300, 900, 1800, 3600],
  open() {
    const m = Mode.allMode(); if (m !== "foto" && m !== "timelapse") return;
    let el = document.getElementById("capModal"); if (el) el.remove();
    el = document.createElement("div"); el.id = "capModal"; el.setAttribute("role", "dialog"); el.setAttribute("aria-modal", "true");
    const S = Mode.ser, tl = Mode.tl(cameras[0] || {}), f = m === "foto";
    const opt = (list, cur, fmt) => list.map((v) => `<option value="${v}" ${v === cur ? "selected" : ""}>${fmt(v)}</option>`).join("") + `<option value="x" ${list.includes(cur) ? "" : "selected"}>Altro…</option>`;
    el.innerHTML = `<div class="cm-box"><h2>${f ? "Foto" : "Time-lapse"}</h2>
      ${f ? `<div class="capSegD" role="group" aria-label="Tipo di scatto"><button data-cmser="0" aria-pressed="${!S.on}">Scatto singolo</button><button data-cmser="1" aria-pressed="${!!S.on}">Scatto perpetuo</button></div>
      <div id="cmSerBox" ${S.on ? "" : "hidden"}>
        <label>Una foto ogni<select id="cmInt">${opt(this.PI, S.int, (v) => v >= 60 ? "1 minuto" : v + (v === 1 ? " secondo" : " secondi"))}</select></label>
        <label id="cmIntX" ${this.PI.includes(S.int) ? "hidden" : ""}>Secondi (da 1)<input type="number" id="cmIntV" min="1" max="3600" value="${S.int}"></label>
        <label>Durata totale<select id="cmTot">${opt(this.PT, S.total, (v) => v === 0 ? "Infinito" : v >= 3600 ? "1 ora" : v / 60 + " minuti")}</select></label>
        <label id="cmTotX" ${this.PT.includes(S.total) ? "hidden" : ""}>Minuti<input type="number" id="cmTotV" min="1" max="1440" value="${Math.round(S.total / 60) || 1}"></label>
        <p class="muted">Con “Infinito” lo scatto continua finché non premi STOP tutte o lo spazio sul telefono sta per finire. Le foto si trasferiscono mentre le camere scattano (si cambia in Avanzata).</p></div>`
      : `<div class="capSegD" role="group" aria-label="Tipo di time-lapse"><button data-cmtl="auto" aria-pressed="${tl.mode === "auto"}">Automatico</button><button data-cmtl="man" aria-pressed="${tl.mode === "man"}">A intervallo</button></div>
      <label id="cmTlX" ${tl.mode === "man" ? "" : "hidden"}>Un'immagine ogni (secondi)<input type="number" id="cmTlV" min="1" max="3600" value="${tl.int}"></label>
      <p class="muted">Automatico: come sull'iPhone, la cadenza si adatta alla durata. Alla fine ogni camera crea un video.</p>`}
      <button class="primary" id="cmOk">Fatto</button></div>`;
    document.body.appendChild(el); const first = el.querySelector("button,select,input"); if (first) first.focus();
  },
  close() { const el = document.getElementById("capModal"); if (el) el.remove(); const g = [...document.querySelectorAll("[data-capgear]")].find((x) => x.offsetParent); if (g) g.focus(); },
};
document.addEventListener("click", (e) => {
  if (e.target.closest("[data-capgear]")) { FotoUI.open(); return; }
  const m = document.getElementById("capModal"); if (!m) return;
  if (e.target === m || e.target.closest("#cmOk")) { FotoUI.close(); return; }
  const a = e.target.closest("[data-cmser]"); if (a) { Mode.saveSer({ on: a.dataset.cmser === "1" }); FotoUI.open(); return; }
  const t = e.target.closest("[data-cmtl]"); if (t) { cameras.forEach((c) => Mode.saveTl(c.id, { mode: t.dataset.cmtl })); FotoUI.open(); }
});
document.addEventListener("change", (e) => {
  const id = e.target.id; if (!document.getElementById("capModal") || !id || id.slice(0, 2) !== "cm") return;
  if (id === "cmInt") { if (e.target.value === "x") { document.getElementById("cmIntX").hidden = false; return; } Mode.saveSer({ int: Number(e.target.value) }); FotoUI.open(); }
  else if (id === "cmIntV") Mode.saveSer({ int: Math.max(1, Math.min(3600, Math.round(Number(e.target.value) || 5))) });
  else if (id === "cmTot") { if (e.target.value === "x") { document.getElementById("cmTotX").hidden = false; return; } Mode.saveSer({ total: Number(e.target.value) }); FotoUI.open(); }
  else if (id === "cmTotV") Mode.saveSer({ total: Math.max(1, Math.min(1440, Math.round(Number(e.target.value) || 1))) * 60 });
  else if (id === "cmTlV") cameras.forEach((c) => Mode.saveTl(c.id, { int: Math.max(1, Math.min(3600, Math.round(Number(e.target.value) || 5))) }));
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && document.getElementById("capModal")) FotoUI.close(); });
{ const st = document.createElement("style"); st.textContent = `#capModal{position:fixed;inset:0;background:#000a;z-index:90;display:flex;align-items:center;justify-content:center;padding:16px}
#capModal .cm-box{background:var(--panel,#14171c);color:var(--text,#F3F4F6);border:1px solid var(--line,#2C313A);border-radius:18px;padding:20px;width:min(460px,100%);max-height:92vh;overflow:auto;display:flex;flex-direction:column;gap:12px}
#capModal h2{margin:0;font-size:20px}
#capModal label{display:block;font-size:13px;color:var(--muted,#A9B0BB)}
#capModal label[hidden]{display:none}
#capModal label select,#capModal label input{width:100%;margin-top:4px}
#capModal .primary{min-height:44px}
[data-capgear]{min-width:44px;min-height:40px;font-size:18px}
[data-capgear][hidden]{display:none}`; document.head.appendChild(st); }
