"use strict";
/* ===== Prova 60 fps: quali risoluzioni e fotogrammi al secondo dà davvero questo dispositivo =====
   Serve per decidere dove offrire il rallentatore 2× (ripresa a 60 fps da montare a 30). Non registra niente: apre la camera a
   720p, 1080p e 4K chiedendo 60 fps, legge cosa dichiara il dispositivo e misura i fotogrammi realmente consegnati. Il risultato va nel registro
   e viene ricordato (gdc.fpsProbe) per la scelta 30/60 che arriverà dopo. Si fa con camera ferma o aperta, mai durante REC o time-lapse. */
let fpsProbing = false;
async function fpsProbe() {
  if (fpsProbing) return "prova già in corso";
  if (recording || (tl && tl.stage) || (typeof Serie !== "undefined" && Serie.on)) { lastErr = "Ferma registrazione, time-lapse e scatto perpetuo prima della prova 60 fps"; publish(); return "non eseguita: ripresa in corso"; }
  fpsProbing = true; const wasOpen = !!stream, out = {}, P = (m, x) => dbg("info", "FPS " + m, x), btn = $("fpsTest");
  if (btn) { btn.disabled = true; btn.textContent = "Prova 60 fps in corso…"; }
  try {
    if (stream) { closePreviews(); stream.getTracks().forEach((t) => { t.onended = null; try { t.stop(); } catch { /* ok */ } }); stream = null; await sleep(400); }
    P(`inizio prova su ${cfg.facing}`, { device: cfg.device, os: OS });
    for (const res of ["720p", "1080p", "4K"]) {
      const [w, h] = RES[res]; let st = null, o = null;
      try {
        st = await navigator.mediaDevices.getUserMedia({ video: { facingMode: cfg.facing, width: { ideal: w }, height: { ideal: h }, frameRate: { ideal: 60 } }, audio: false });
        const vt = st.getVideoTracks()[0], s = vt.getSettings(); let cap = null; try { cap = vt.getCapabilities ? vt.getCapabilities().frameRate : null; } catch { /* ok */ }
        const v = document.createElement("video"); v.muted = true; v.playsInline = true; v.setAttribute("playsinline", ""); v.srcObject = st; await v.play().catch(() => {});
        for (let i = 0; i < 40 && !v.videoWidth; i++) await sleep(50);
        let n = 0, first = 0, last = 0;
        await sleep(1000); // la camera appena aperta consegna all'inizio meno fotogrammi: si misura dopo un secondo di assestamento
        if (v.requestVideoFrameCallback) { await new Promise((done) => { const t0 = performance.now(); const cb = (now) => { n++; if (!first) first = now; last = now; if (performance.now() - t0 < 2000) v.requestVideoFrameCallback(cb); else done(); }; v.requestVideoFrameCallback(cb); setTimeout(done, 3500); }); }
        const measured = n > 2 && last > first ? Math.round(((n - 1) * 1000) / (last - first)) : null;
        o = { ottenuto: `${s.width}x${s.height}`, dichiarati: s.frameRate ?? null, massimo: cap && cap.max ? Math.round(cap.max) : null, misurati: measured, ok60: measured != null && measured >= 55 };
        v.srcObject = null;
      } catch (e) { o = { errore: `${e.name}: ${e.message}` }; }
      finally { if (st) st.getTracks().forEach((t) => { try { t.stop(); } catch { /* ok */ } }); await sleep(300); }
      out[res] = o; P(`${res}: ${o.errore ? "errore " + o.errore : `ottenuto ${o.ottenuto}, dichiarati ${o.dichiarati ?? "n/d"} fps, massimo ${o.massimo ?? "n/d"}, misurati ${o.misurati ?? "n/d"} fps${o.ok60 ? " → 60 fps possibili" : ""}`}`);
    }
    const best = Object.entries(out).filter(([, o]) => o.ok60).map(([r]) => r);
    const rec = store.get("gdc.fpsProbe", {}) || {}; rec[cfg.facing] = { at: Date.now(), res: out }; store.set("gdc.fpsProbe", rec);
    const sum = best.length ? `60 fps misurati a: ${best.join(", ")}` : "60 fps non ottenuti a nessuna risoluzione";
    P(`risultato: ${sum}`, out); return sum;
  } catch (e) { dbg("error", `FPS prova: ${e.name}: ${e.message}`); return `errore: ${e.name}`; }
  finally {
    fpsProbing = false; if (btn) { btn.disabled = false; btn.textContent = "Prova 60 fps"; }
    if (wasOpen) { try { await openCam(); } catch (e) { dbg("warn", `FPS: camera non riaperta: ${e.name}: ${e.message}`); } }
    publish();
  }
}
