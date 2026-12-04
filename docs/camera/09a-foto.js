"use strict";
/* ===== Foto: scatto singolo dal flusso della camera, con selettore Video / Foto come sull'iPhone =====
   La foto è una "registrazione" di un solo pezzo (JPEG): stessa archiviazione, stesso elenco clip e stesso trasferimento verso la regia.
   La scelta Video/Foto si può fare sul telefono o dalla regia: l'ultima vince, e lo stato torna alla regia. */
let capMode = store.get("gdc.capMode", "video") === "foto" ? "foto" : "video";
const Photo = { n: 0, last: 0, busy: false, count: 0 };
function setCapMode(m, src) {
  m = m === "foto" ? "foto" : "video"; if (m === capMode) { capUi(); return; }
  capMode = m; store.set("gdc.capMode", m); dbg("info", `modo di ripresa: ${m === "foto" ? "foto" : "video"}${src ? ` (da ${src})` : ""}`); capUi(); try { publish(); } catch { /* ok */ }
}
function capFlash() { const st = $("stage"); if (!st) return; const f = document.createElement("div"); f.className = "capFlash"; st.appendChild(f); setTimeout(() => f.remove(), 260); try { navigator.vibrate && navigator.vibrate(30); } catch { /* ok */ } }
async function takePhoto(src) {
  if (Photo.busy) return false; Photo.busy = true;
  try {
    const v = $("vid"), vt = stream && stream.getVideoTracks()[0];
    if (!vt || vt.readyState !== "live") { lastErr = "Foto non scattata: la camera non è aperta"; dbg("warn", "foto: camera non aperta"); publish(); return false; }
    if (vt.muted || !v.videoWidth || !v.videoHeight) { lastErr = "Foto non scattata: la camera è silenziata dal sistema (sveglia, chiamata o altra app)"; dbg("warn", "foto: traccia silenziata o video senza dimensioni", { muta: vt.muted, w: v.videoWidth }); publish(); return false; }
    const t0 = performance.now(), w = v.videoWidth, h = v.videoHeight, c = document.createElement("canvas"); c.width = w; c.height = h; c.getContext("2d").drawImage(v, 0, 0, w, h);
    const blob = await new Promise((r) => c.toBlob(r, "image/jpeg", 0.95)); c.width = c.height = 0;
    if (!blob || !blob.size) throw new Error("immagine vuota");
    const start = Date.now(), sid = "p" + start.toString(36) + ((++Photo.n) % 36).toString(36);
    await db.putChunk(`${sid}:000001`, blob);
    await db.putSession({ id: sid, start, end: start, dur: 0, bytes: blob.size, chunks: 1, mime: "image/jpeg", res: `${w}x${h}`, bps: 0, status: "pronta", kind: "foto" });
    Photo.last = start; Photo.count++; capFlash(); lastErr = lastErr.startsWith("Foto non scattata") ? "" : lastErr;
    dbg("info", `foto scattata (${src || "telefono"}): ${w}×${h}, ${(blob.size / 1048576).toFixed(2)} MB in ${Math.round(performance.now() - t0)} ms`, { id: sid });
    await loadSessions(); publish(); return true;
  } catch (e) { lastErr = "Foto non salvata: " + (e.name || e.message); dbg("error", `foto non salvata: ${e.name}: ${e.message}`); publish(); return false; }
  finally { Photo.busy = false; }
}
function capUi() {
  document.querySelectorAll("#capBar [data-cap]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.cap === capMode)));
  const sh = $("shutter"); if (sh) sh.hidden = capMode !== "foto";
}
(function capInit() {
  if (!document.getElementById("capCss")) {
    const s = document.createElement("style"); s.id = "capCss";
    s.textContent = `#capBar{position:absolute;left:0;right:0;bottom:10px;display:flex;flex-direction:column;align-items:center;gap:10px;z-index:6;pointer-events:none;touch-action:pan-y}
#capBar .capSeg{display:inline-flex;gap:4px;background:#000a;border-radius:999px;padding:4px;pointer-events:auto;backdrop-filter:blur(6px)}
#capBar .capSeg button{border:0;background:transparent;color:#fff;font:600 13px/1 system-ui,sans-serif;letter-spacing:.06em;min-height:36px;min-width:72px;padding:0 14px;border-radius:999px;margin:0;cursor:pointer}
#capBar .capSeg button[aria-pressed="true"]{background:#FFD60A;color:#000}
#capBar #shutter{pointer-events:auto;width:64px;height:64px;border-radius:50%;border:4px solid #fff;background:#fff;box-shadow:inset 0 0 0 4px #000;margin:0;padding:0;cursor:pointer}
#capBar #shutter:active{transform:scale(.92)}
#capBar #shutter[hidden]{display:none}
#stage .stLive{bottom:84px !important}
#stage .capFlash{position:absolute;inset:0;background:#fff;opacity:.85;z-index:7;pointer-events:none;animation:capFl .26s ease-out forwards}
@keyframes capFl{to{opacity:0}}
@media (prefers-reduced-motion:reduce){#stage .capFlash{animation:none;opacity:.5}}`;
    document.head.appendChild(s);
  }
  const st = $("stage"); if (!st || $("capBar")) return;
  const bar = document.createElement("div"); bar.id = "capBar";
  bar.innerHTML = `<button id="shutter" aria-label="Scatta una foto" hidden></button><div class="capSeg" role="group" aria-label="Modo di ripresa"><button data-cap="video" aria-pressed="true">VIDEO</button><button data-cap="foto" aria-pressed="false">FOTO</button></div>`;
  st.appendChild(bar);
  bar.addEventListener("click", (e) => { const b = e.target.closest("[data-cap]"); if (b) setCapMode(b.dataset.cap, "telefono"); if (e.target.closest("#shutter")) takePhoto("telefono"); });
  let x0 = null; // scorrimento orizzontale come sull'iPhone: a sinistra Foto, a destra Video
  bar.addEventListener("pointerdown", (e) => { if (e.target.closest("#shutter")) return; x0 = e.clientX; });
  bar.addEventListener("pointerup", (e) => { if (x0 == null) return; const dx = e.clientX - x0; x0 = null; if (Math.abs(dx) > 30) setCapMode(dx < 0 ? "foto" : "video", "telefono"); });
  capUi();
})();
