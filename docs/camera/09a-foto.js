"use strict";
/* ===== Foto: scatto singolo dal flusso della camera, con selettore Video / Foto come sull'iPhone =====
   La foto è una "registrazione" di un solo pezzo (JPEG): stessa archiviazione, stesso elenco clip e stesso trasferimento verso la regia.
   La scelta Video/Foto si può fare sul telefono o dalla regia: l'ultima vince, e lo stato torna alla regia. */
const CAPS = ["video", "foto", "timelapse"];
let capMode = CAPS.includes(store.get("gdc.capMode", "video")) ? store.get("gdc.capMode", "video") : "video";
let capSerie = !!store.get("gdc.capSerie", false); // dentro Foto: scatto singolo o scatto perpetuo
const SerCfg = { int: 5, total: 0, tlMode: "auto", tlInt: 5, ...(store.get("gdc.serCfg", {}) || {}) }; // cadenza (s) e durata totale (s, 0 = infinito) del telefono; per il time-lapse automatico o a intervallo
const saveSerCfg = () => store.set("gdc.serCfg", SerCfg);
const Photo = { n: 0, last: 0, busy: false, count: 0 };
function setCapMode(m, src, serie) {
  m = CAPS.includes(m) ? m : "video"; const sr = serie === undefined ? capSerie : !!serie;
  if (m === capMode && sr === capSerie) { capUi(); return; }
  if (m === "timelapse" && Serie.on) serieStop("cambio modo"); // lo scatto perpetuo continua anche passando a Video (e durante il REC): si ferma solo per il time-lapse
  capMode = m; capSerie = sr; store.set("gdc.capMode", m); store.set("gdc.capSerie", sr);
  dbg("info", `modo di ripresa: ${m}${m === "foto" ? (sr ? " (scatto perpetuo)" : " (singolo)") : ""}${src ? ` (da ${src})` : ""}`); capUi(); try { publish(); } catch { /* ok */ }
}
function capFlash() { const st = $("stage"); if (!st) return; const f = document.createElement("div"); f.className = "capFlash"; st.appendChild(f); setTimeout(() => f.remove(), 260); try { navigator.vibrate && navigator.vibrate(30); } catch { /* ok */ } }
/* scatta e salva una foto: restituisce la registrazione creata (o null). meta: { grp, gs, idx } per le foto di uno scatto perpetuo */
async function snapPhoto(src, meta) {
  const v = $("vid"), vt = stream && stream.getVideoTracks()[0];
  if (!vt || vt.readyState !== "live") { lastErr = "Foto non scattata: la camera non è aperta"; dbg("warn", "foto: camera non aperta"); publish(); return null; }
  if (vt.muted || !v.videoWidth || !v.videoHeight) { lastErr = "Foto non scattata: la camera è silenziata dal sistema (sveglia, chiamata o altra app)"; dbg("warn", "foto: traccia silenziata o video senza dimensioni", { muta: vt.muted, w: v.videoWidth }); publish(); return null; }
  const t0 = performance.now(), w = v.videoWidth, h = v.videoHeight, c = document.createElement("canvas"); c.width = w; c.height = h; c.getContext("2d").drawImage(v, 0, 0, w, h);
  const blob = await new Promise((r) => c.toBlob(r, "image/jpeg", recording ? 0.85 : 0.95)); c.width = c.height = 0;
  if (!blob || !blob.size) throw new Error("immagine vuota");
  const start = Date.now(), sid = "p" + start.toString(36) + ((++Photo.n) % 36).toString(36) + (meta ? "_" + meta.idx : "");
  await db.putChunk(`${sid}:000001`, blob);
  const s = { id: sid, start, end: start, dur: 0, bytes: blob.size, chunks: 1, mime: "image/jpeg", res: `${w}x${h}`, bps: 0, status: "pronta", kind: "foto", ...(meta ? { grp: meta.grp, gs: meta.gs, idx: meta.idx } : {}) };
  await db.putSession(s); tagClip(sid); if (meta) sessions.unshift(s);
  Photo.last = start; Photo.count++; lastErr = lastErr.startsWith("Foto non scattata") ? "" : lastErr;
  if (!meta) dbg("info", `foto scattata (${src || "telefono"}): ${w}×${h}, ${(blob.size / 1048576).toFixed(2)} MB in ${Math.round(performance.now() - t0)} ms`, { id: sid });
  return s;
}
async function takePhoto(src) {
  if (Photo.busy) return false; Photo.busy = true;
  try { const s = await snapPhoto(src); if (!s) return false; capFlash(); await loadSessions(); publish(); return true; }
  catch (e) { lastErr = "Foto non salvata: " + (e.name || e.message); dbg("error", `foto non salvata: ${e.name}: ${e.message}`); publish(); return false; }
  finally { Photo.busy = false; }
}
/* ===== Scatto perpetuo: foto a cadenza regolare, per un tempo totale o all'infinito ===== */
const Serie = { on: false, g: "", gs: 0, int: 5, total: 0, n: 0, skipped: 0, errs: 0, timer: 0, why: "" };
function serieState() { return Serie.on || Serie.n ? { on: Serie.on, n: Serie.n, skipped: Serie.skipped, errs: Serie.errs, int: Serie.int, total: Serie.total, left: Serie.on && Serie.total ? Math.max(0, Math.round((Serie.gs + Serie.total * 1000 - Date.now()) / 1000)) : null } : null; }
async function serieStart(o) {
  if (Serie.on) { dbg("warn", "scatto perpetuo già in corso"); return false; }
  if (tl) { lastErr = "Time-lapse in corso: fermalo prima dello scatto perpetuo"; publish(); return false; }
  const int = Math.max(1, Math.round(Number(o && o.int) || SerCfg.int)), total = Math.max(0, Math.round(Number(o && o.total) || 0));
  if (!stream) { try { await openCam(); } catch { return false; } }
  const vt = stream && stream.getVideoTracks()[0]; if (!vt || vt.readyState !== "live") { lastErr = "Scatto perpetuo non avviato: la camera non è aperta"; publish(); return false; }
  Object.assign(Serie, { on: true, g: "g" + Date.now().toString(36), gs: Date.now(), int, total, n: 0, skipped: 0, errs: 0, why: "" });
  dbg("info", `scatto perpetuo avviato: una foto ogni ${int} s, ${total ? "per " + Math.round(total / 60) + " min" : "senza limite"}`, { gruppo: Serie.g });
  lastErr = lastErr.startsWith("Scatto perpetuo") ? "" : lastErr; capUi(); publish(); serieNext(0); return true;
}
function serieNext(k) { // la cadenza si misura dall'inizio: un ritardo non sposta tutte le foto successive
  clearTimeout(Serie.timer); if (!Serie.on) return;
  const due = Serie.gs + k * Serie.int * 1000, end = Serie.total ? Serie.gs + Serie.total * 1000 : 0;
  if (end && due > end + 500) { Serie.timer = setTimeout(() => serieStop("durata completata"), Math.max(0, end - Date.now())); return; } // la serie finisce allo scadere del tempo, non alla foto successiva
  Serie.timer = setTimeout(() => serieTick(k), Math.max(0, due - Date.now()));
}
async function serieTick(k) {
  if (!Serie.on) return;
  if (Serie.total && Date.now() - Serie.gs > Serie.total * 1000 + 500) { serieStop("durata completata"); return; }
  const sp = typeof spaceInfo === "function" ? spaceInfo() : null; if (sp && sp.known && sp.level === "crit") { lastErr = "Scatto perpetuo fermato: lo spazio sul telefono sta finendo"; serieStop("spazio quasi finito"); return; }
  const vt = stream && stream.getVideoTracks()[0]; if (!vt || vt.readyState === "ended") { lastErr = "Scatto perpetuo fermato: la camera si è chiusa"; serieStop("camera chiusa"); return; }
  if (!Photo.busy) {
    Photo.busy = true;
    try { const s = await snapPhoto("serie", { grp: Serie.g, gs: Serie.gs, idx: Serie.n + 1 }); if (s) { Serie.n++; capFlash(); } else { Serie.skipped++; if (Serie.skipped === 1 || Serie.skipped % 20 === 0) dbg("warn", `scatto perpetuo: foto saltata (${Serie.skipped} in tutto): camera non disponibile`); } }
    catch (e) { Serie.errs++; Serie.skipped++; lastErr = "Scatto perpetuo: foto non salvata (" + (e.name || e.message) + ")"; dbg("error", `scatto perpetuo: ${e.name}: ${e.message}`); if (Serie.errs >= 5) { serieStop("troppi errori di salvataggio"); return; } }
    finally { Photo.busy = false; }
    if (Serie.n && Serie.n % 10 === 0) { dbg("info", `scatto perpetuo: ${Serie.n} foto, ${Serie.skipped} saltate`); loadSessions().then(publish).catch(() => {}); } else publish();
  }
  serieNext(k + 1);
}
function serieStop(why) {
  if (!Serie.on) return; clearTimeout(Serie.timer); Serie.on = false; Serie.why = why || "";
  dbg("info", `scatto perpetuo fermato (${why || "richiesta"}): ${Serie.n} foto, ${Serie.skipped} saltate`);
  loadSessions().then(() => { capUi(); publish(); }).catch(() => { capUi(); publish(); });
}
/* elenco clip pubblicato alla regia: le foto di una serie da trasferire (le più vecchie per prime) non si perdono oltre le 40 più recenti */
function pubClips() {
  const norm = sessions.filter((s) => !s.grp).slice(0, 40), ser = sessions.filter((s) => s.grp && s.status === "pronta").sort((a, b) => a.start - b.start).slice(0, 25);
  return [...norm, ...ser].sort((a, b) => b.start - a.start);
}
function capUi() {
  document.querySelectorAll("#capBar [data-cap]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.cap === capMode)));
  const sh = $("shutter"), set = $("capSetBtn"), cnt = $("capCnt"), tlOn = !!(tl && tl.stage === "shooting");
  if (sh) { sh.hidden = capMode === "video"; sh.classList.toggle("on", capMode === "foto" ? Serie.on : capMode === "timelapse" ? tlOn : false); sh.setAttribute("aria-label", capMode === "foto" ? (capSerie ? (Serie.on ? "Ferma lo scatto perpetuo" : "Avvia lo scatto perpetuo") : "Scatta una foto") : capMode === "timelapse" ? (tlOn ? "Ferma il time-lapse" : "Avvia il time-lapse") : ""); sh.classList.toggle("ser", capMode !== "video" && (capMode === "timelapse" || capSerie)); }
  if (set) set.hidden = false;
  const sb = $("serBtn"); if (sb) { sb.hidden = capMode !== "video"; sb.classList.toggle("on", Serie.on); sb.setAttribute("aria-pressed", String(Serie.on)); sb.setAttribute("aria-label", Serie.on ? "Ferma lo scatto perpetuo" : "Avvia lo scatto perpetuo"); }
  if (cnt) { const t = (capMode === "foto" ? (Serie.on || Serie.n) : capMode === "video" && Serie.on) ? `${Serie.n} foto${Serie.skipped ? " · " + Serie.skipped + " saltate" : ""}${Serie.on && Serie.total ? " · " + fmtLeft(serieState().left) : ""}` : capMode === "timelapse" && tl && tl.stage ? `${tl.keys ? tl.keys.length : 0} immagini` : ""; cnt.textContent = t; cnt.hidden = !t; }
  const sheet = $("capSheet"); if (sheet && !sheet.hidden) capSheetFill();
}
const fmtLeft = (sec) => sec == null ? "" : sec >= 60 ? `${Math.floor(sec / 60)} min ${sec % 60} s` : `${sec} s`;
function capSheetFill() {
  const sh = $("capSheet"); if (!sh) return; const f = capMode === "foto", v = capMode === "video";
  sh.querySelector("[data-ctitle]").textContent = v ? "Scatto perpetuo" : f ? "Foto" : "Time-lapse";
  sh.querySelector("[data-cforfoto]").hidden = capMode === "timelapse"; sh.querySelector("[data-cfortl]").hidden = capMode !== "timelapse"; sh.querySelector("[data-cmodeseg]").hidden = v;
  sh.querySelectorAll("[data-cser]").forEach((b) => b.setAttribute("aria-pressed", String((b.dataset.cser === "1") === capSerie)));
  sh.querySelector("[data-cserbox]").hidden = !(v || (f && capSerie));
  const iv = sh.querySelector("#capInt"), tt = sh.querySelector("#capTot"); const PI = [1, 2, 5, 10, 30, 60], PT = [0, 300, 900, 1800, 3600];
  if (document.activeElement !== iv) iv.value = PI.includes(SerCfg.int) ? String(SerCfg.int) : "x"; if (document.activeElement !== tt) tt.value = PT.includes(SerCfg.total) ? String(SerCfg.total) : "x";
  sh.querySelector("#capIntX").hidden = iv.value !== "x"; sh.querySelector("#capTotX").hidden = tt.value !== "x";
  const run = Serie.on || (tl && tl.stage === "shooting"); sh.querySelectorAll("select,input,[data-cser]").forEach((x) => (x.disabled = !!run));
  sh.querySelectorAll("[data-ctl]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.ctl === SerCfg.tlMode)));
  sh.querySelector("#capTlX").hidden = SerCfg.tlMode !== "fixed";
}
(function capInit() {
  if (!document.getElementById("capCss")) {
    const s = document.createElement("style"); s.id = "capCss";
    s.textContent = `#capBar{position:absolute;left:0;right:0;bottom:10px;display:flex;flex-direction:column;align-items:center;gap:8px;z-index:6;pointer-events:none;touch-action:pan-y}
#capBar .capSeg{display:inline-flex;gap:3px;background:#000a;border-radius:999px;padding:4px;pointer-events:auto;backdrop-filter:blur(6px)}
#capBar .capSeg button{border:0;background:transparent;color:#fff;font:600 12px/1 system-ui,sans-serif;letter-spacing:.05em;min-height:36px;min-width:64px;padding:0 10px;border-radius:999px;margin:0;cursor:pointer}
#capBar .capSeg button[aria-pressed="true"]{background:#FFD60A;color:#000}
#capBar .capRow{display:flex;align-items:center;justify-content:center;gap:22px;width:100%}
#capBar #shutter{pointer-events:auto;width:64px;height:64px;border-radius:50%;border:4px solid #fff;background:#fff;box-shadow:inset 0 0 0 4px #000;margin:0;padding:0;cursor:pointer;flex:none}
#capBar #shutter.ser{background:#FFD60A}
#capBar #shutter.on{background:#FF5A4A;border-color:#fff;box-shadow:inset 0 0 0 20px #FF5A4A,inset 0 0 0 4px #000;border-radius:14px}
#capBar #shutter:active{transform:scale(.92)}
#capBar #shutter[hidden],#capBar #capSetBtn[hidden],#capBar #capCnt[hidden]{display:none}
#capBar #capSetBtn{pointer-events:auto;width:44px;height:44px;border-radius:50%;border:0;background:#000a;color:#fff;font-size:20px;margin:0;padding:0;cursor:pointer;backdrop-filter:blur(6px)}
#capBar #serBtn{pointer-events:auto;width:44px;height:44px;border-radius:50%;border:0;background:#000a;color:#fff;font-size:20px;margin:0;padding:0;cursor:pointer;backdrop-filter:blur(6px)}
#capBar #serBtn[hidden]{display:none}
#capBar #serBtn.on{background:#FF5A4A}
#capBar #capCnt{pointer-events:none;background:#000b;color:#fff;border-radius:999px;padding:4px 12px;font:600 12px/1.4 system-ui,sans-serif}
#stage .stLive{bottom:112px !important}
#capSheet{position:absolute;left:8px;right:8px;bottom:8px;z-index:8;background:#14171c;color:#F3F4F6;border:1px solid #2C313A;border-radius:18px;padding:14px;font:14px/1.4 system-ui,sans-serif;max-height:92%;overflow:auto;pointer-events:auto}
#capSheet[hidden]{display:none}
#capSheet h3{margin:0 0 10px;font-size:16px}
#capSheet .r{display:flex;gap:8px;align-items:center;margin:8px 0;flex-wrap:wrap}
#capSheet label{flex:1;min-width:120px;display:block;font-size:12px;color:#A9B0BB}
#capSheet label[hidden]{display:none}
#capSheet select,#capSheet input{width:100%;min-height:40px;margin:4px 0 0;background:#0E1013;color:#F3F4F6;border:1px solid #2C313A;border-radius:10px;padding:0 10px;font:inherit}
#capSheet .seg{display:inline-flex;gap:3px;background:#0E1013;border:1px solid #2C313A;border-radius:999px;padding:3px}
#capSheet .seg button{border:0;background:transparent;color:#A9B0BB;min-height:36px;padding:0 14px;border-radius:999px;font:inherit;font-weight:600;margin:0}
#capSheet .seg button[aria-pressed="true"]{background:#FFD60A;color:#000}
#capSheet .ok{width:100%;min-height:44px;margin:8px 0 0;border:0;border-radius:12px;background:#3DDC97;color:#0E1013;font:inherit;font-weight:700}
#capSheet .hint{font-size:12px;color:#A9B0BB;margin:4px 0}
#stage .capFlash{position:absolute;inset:0;background:#fff;opacity:.85;z-index:7;pointer-events:none;animation:capFl .26s ease-out forwards}
@keyframes capFl{to{opacity:0}}
@media (prefers-reduced-motion:reduce){#stage .capFlash{animation:none;opacity:.5}}`;
    document.head.appendChild(s);
  }
  const st = $("stage"); if (!st || $("capBar")) return;
  const bar = document.createElement("div"); bar.id = "capBar";
  bar.innerHTML = `<span id="capCnt" hidden></span><div class="capRow"><button id="capSetBtn" aria-label="Impostazioni di scatto" hidden>⚙</button><button id="shutter" aria-label="Scatta una foto" hidden></button><button id="serBtn" aria-label="Avvia lo scatto perpetuo" aria-pressed="false" hidden>⏱</button></div><div class="capSeg" role="group" aria-label="Modo di ripresa"><button data-cap="video" aria-pressed="true">VIDEO</button><button data-cap="foto" aria-pressed="false">FOTO</button><button data-cap="timelapse" aria-pressed="false">TIME-LAPSE</button></div>`;
  st.appendChild(bar);
  const sheet = document.createElement("div"); sheet.id = "capSheet"; sheet.hidden = true;
  sheet.innerHTML = `<h3 data-ctitle>Foto</h3>
<div data-cforfoto><div class="r" data-cmodeseg><div class="seg" role="group" aria-label="Tipo di scatto"><button data-cser="0">Scatto singolo</button><button data-cser="1">Scatto perpetuo</button></div></div>
<div data-cserbox><div class="r"><label>Una foto ogni<select id="capInt"><option value="1">1 secondo</option><option value="2">2 secondi</option><option value="5">5 secondi</option><option value="10">10 secondi</option><option value="30">30 secondi</option><option value="60">1 minuto</option><option value="x">Altro…</option></select></label><label id="capIntX" hidden>Secondi (da 1)<input type="number" id="capIntV" min="1" max="3600" inputmode="numeric"></label></div>
<div class="r"><label>Durata totale<select id="capTot"><option value="0">Infinito</option><option value="300">5 minuti</option><option value="900">15 minuti</option><option value="1800">30 minuti</option><option value="3600">1 ora</option><option value="x">Altro…</option></select></label><label id="capTotX" hidden>Minuti<input type="number" id="capTotV" min="1" max="1440" inputmode="numeric"></label></div>
<div class="hint">Con "Infinito" lo scatto continua finché non lo fermi o lo spazio sul telefono sta per finire. Tieni lo schermo acceso.</div></div></div>
<div data-cfortl hidden><div class="r"><div class="seg" role="group" aria-label="Tipo di time-lapse"><button data-ctl="auto">Automatico</button><button data-ctl="fixed">A intervallo</button></div></div><div class="r" id="capTlX" hidden><label>Un'immagine ogni (secondi)<input type="number" id="capTlV" min="1" max="3600" inputmode="numeric"></label></div><div class="hint">Automatico: come sull'iPhone, la cadenza si adatta alla durata. Alla fine si crea un video.</div></div>
<button class="ok" id="capSheetOk">Fatto</button>`;
  st.appendChild(sheet);
  bar.addEventListener("click", (e) => {
    const b = e.target.closest("[data-cap]"); if (b) { setCapMode(b.dataset.cap, "telefono"); return; }
    if (e.target.closest("#capSetBtn")) { sheet.hidden = !sheet.hidden; if (!sheet.hidden) capSheetFill(); return; }
    if (e.target.closest("#serBtn")) { Serie.on ? serieStop("fermato sul telefono") : serieStart({ int: SerCfg.int, total: SerCfg.total }); setTimeout(capUi, 300); return; }
    if (e.target.closest("#shutter")) {
      if (capMode === "foto" && capSerie) { Serie.on ? serieStop("fermato sul telefono") : serieStart({ int: SerCfg.int, total: SerCfg.total }); }
      else if (capMode === "foto") takePhoto("telefono");
      else if (capMode === "timelapse") { if (tl && tl.stage === "shooting") tlStop(); else tlStart({ mode: SerCfg.tlMode === "fixed" ? "man" : "auto", int: SerCfg.tlInt, fps: 30, q: 0.92 }); }
      setTimeout(capUi, 300);
    }
  });
  sheet.addEventListener("click", (e) => {
    const a = e.target.closest("[data-cser]"); if (a) { setCapMode("foto", "telefono", a.dataset.cser === "1"); return; }
    const t = e.target.closest("[data-ctl]"); if (t) { SerCfg.tlMode = t.dataset.ctl; saveSerCfg(); capSheetFill(); return; }
    if (e.target.closest("#capSheetOk")) sheet.hidden = true;
  });
  sheet.addEventListener("change", (e) => {
    const id = e.target.id;
    if (id === "capInt") { if (e.target.value === "x") { $("capIntX").hidden = false; return; } SerCfg.int = Number(e.target.value); }
    else if (id === "capIntV") SerCfg.int = Math.max(1, Math.min(3600, Math.round(Number(e.target.value) || 5)));
    else if (id === "capTot") { if (e.target.value === "x") { $("capTotX").hidden = false; return; } SerCfg.total = Number(e.target.value); }
    else if (id === "capTotV") SerCfg.total = Math.max(1, Math.min(1440, Math.round(Number(e.target.value) || 1))) * 60;
    else if (id === "capTlV") SerCfg.tlInt = Math.max(1, Math.min(3600, Math.round(Number(e.target.value) || 5)));
    saveSerCfg(); capSheetFill();
  });
  let x0 = null; // scorrimento orizzontale come sull'iPhone: a sinistra il modo successivo, a destra il precedente
  bar.addEventListener("pointerdown", (e) => { if (e.target.closest("#shutter,#capSetBtn,#serBtn")) return; x0 = e.clientX; });
  bar.addEventListener("pointerup", (e) => { if (x0 == null) return; const dx = e.clientX - x0; x0 = null; if (Math.abs(dx) > 30) { const i = CAPS.indexOf(capMode) + (dx < 0 ? 1 : -1); if (i >= 0 && i < CAPS.length) setCapMode(CAPS[i], "telefono"); } });
  setInterval(capUi, 700); capUi();
})();
