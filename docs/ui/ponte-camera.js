"use strict";
/* ===== Ponte delle schermate di Grafica (docs/ui) con la camera =====
   Stesso contratto della regia (ui/CONTRATTO.md): la schermata vive in un iframe, l'app le manda lo stato e riceve le azioni.
   11 = collegamento e permessi, 12 = camera in ripresa. Il <video> della camera non passa dal postMessage: la pagina lo mostra sopra lo slot. */
const CiakCam = (() => {
  const V = 1, T = (f, d) => { try { return f(); } catch { return d; } };
  let m = null; // schermata montata: { nome, frame, ready }
  const hms = (ms) => { const s = Math.floor(ms / 1000); return [Math.floor(s / 3600), Math.floor(s / 60) % 60, s % 60].map((x) => String(x).padStart(2, "0")).join(":"); };
  const go = () => T(() => store.get("gdc.camGo", "") === pairing.c, false);
  const stato11 = () => {
    const err = String(lastErr || ""), fase = stream ? (/^Microfono/.test(err) ? "microfono" : "pronta") : (opening ? "richiesta" : /Camera non disponibile|NotAllowed|permesso/i.test(err) ? "negato" : "ask");
    return { bind: { fase, "camera-nome": cfg.name || "Camera" }, liste: {} };
  };
  const stato12 = () => {
    const s = T(() => stateObj(), {}), conn = rt && /^connesso/.test(rt.status), sp = T(() => spaceInfo(), {}), modo = { video: "Video", foto: "Foto", timelapse: "Timelapse" }[s.cap] || "Video";
    return { bind: {
      "camera-nome": label || cfg.name || "Camera", tempo: hms(s.recMs || 0), batteria: s.battery != null ? `Batteria ${Math.round(s.battery)}%` : "Batteria n/d",
      collegamento: conn ? "Collegata alla regia" : "In attesa della regia", "modo-testo": s.slow ? modo + " · rallentatore" : modo,
      spazio: sp.known ? (sp.avail >= 1e9 ? (sp.avail / 1e9).toFixed(1) + " GB liberi" : Math.round(sp.avail / 1048576) + " MB liberi") : "Spazio n/d",
      "clip-n": String(s.clipsTot || 0), comandi: cfg.localRec ? "si" : "no", registra: s.rec ? "si" : "no" }, liste: {} };
  };
  const T2 = T;

  /* etichetta della versione in basso a destra: dice quale versione dell'app e delle schermate è davvero in uso (contro la cache di Safari) */
  function verBadge(mm) {
    const on = window.GDC_PUB && GDC_PUB.active(); let b = document.getElementById("pvVer");
    if (!on) { if (b) b.remove(); return; }
    if (!b) { b = document.createElement("div"); b.id = "pvVer"; b.style.cssText = "position:fixed;right:8px;bottom:8px;z-index:60;font:11px/1 system-ui,sans-serif;padding:4px 8px;border-radius:999px;background:rgba(0,0,0,.55);color:#fff;pointer-events:none"; document.body.appendChild(b); }
    const app = String(PAGE_VERSION).split(" ").pop(), sc = T(() => { const s = mm && mm.frame.contentDocument.querySelector('script[src*="ciak-ui"]'); return s ? (/v=(r\d+)/.exec(s.src) || [])[1] || "?" : ""; }, "");
    const bad = sc && sc !== app; b.textContent = sc ? `app ${app} · schermata ${sc}${bad ? " ⚠ vecchia: ricarica" : ""}` : `app ${app}`; b.style.background = bad ? "rgba(180,30,30,.85)" : "rgba(0,0,0,.55)";
  }
  const BUILD = { permessi: stato11, camera: stato12 };
  const exitSession = async () => {
    if (recording && !confirm("C'è una registrazione in corso: se esci, si ferma e la clip resta sul telefono. Esco?")) return;
    if (!recording && !confirm("Esci dalla sessione? La camera si scollega dalla regia. Le clip già registrate restano su questo telefono.")) return;
    if (recording) { stopRec(); for (let i = 0; i < 20 && recording; i++) await sleep(250); }
    try { stopCam(); } catch { /* ok */ } leaveSession("Hai lasciato la sessione: inquadra il QR valido della regia.");
  };
  const ask = () => { if (welcomePending) $("wGo").click(); else $("camBtn").click(); };
  const soon = (n) => () => dbg("info", "ui", `azione ${n}: non ancora disponibile (placeholder)`);
  /* Aiuto / Come funziona / Privacy sopra la schermata della camera */
  let helpBox = null;
  function openHelp(file) {
    const th = T(() => store.get("gdc.pvTheme", "auto"), "auto");
    if (!helpBox) { helpBox = document.createElement("div"); helpBox.style.cssText = "position:fixed;inset:0;z-index:70;background:#1C1713"; const f = document.createElement("iframe"); f.style.cssText = "border:0;width:100%;height:100%;display:block"; helpBox.appendChild(f); document.body.appendChild(helpBox); }
    helpBox.firstChild.src = `ui/${file}.html?v=${String(PAGE_VERSION).split(" ").pop()}&tema=${th === "light" ? "chiaro" : th === "dark" ? "scuro" : "auto"}`;
  }
  function closeHelp() { if (helpBox) { helpBox.remove(); helpBox = null; } }
  window.addEventListener("message", (e) => {
    const d = e.data; if (!helpBox || !d || e.source !== helpBox.firstChild.contentWindow) return;
    if (d.ciak === "pronto") { e.source.postMessage({ ciak: "stato", v: V, bind: {}, liste: {} }, "*"); return; }
    if (d.ciak !== "azione") return;
    const a = d.action; if (a === "indietro") closeHelp(); else if (AZ[a] && /^(apri-|nuova-sessione)/.test(a)) AZ[a](d.payload || {}); else if (a === "nuova-sessione") closeHelp();
  });
  const AZ = {
    "richiedi-permessi": ask, "riprova-permessi": ask, "riprova-microfono": ask,
    "vai-alla-camera": () => { store.set("gdc.camGo", pairing.c); if (typeof PubCam !== "undefined") PubCam.tick(true); },
    home: () => { if (helpBox) closeHelp(); exitSession(); },
    "lascia-sessione": exitSession, "esci-sessione": exitSession,
    rec: () => { if (cfg.localRec && !recording) startRec(); }, stop: () => { if (cfg.localRec && recording) stopRec(true); },
    foto: () => { if (cfg.localRec) takePhoto("telefono"); }, zoom: (p) => { const z = Number(p && p.valore); if (z) setZoom(z); },
    "cambia-nome": () => { const n = prompt("Nome della camera", cfg.name || ""); if (n && n.trim()) { cfg.name = n.trim().slice(0, 30); store.set("gdc.camCfg", cfg); try { rt && rt.setMeta({ name: cfg.name, device: cfg.device }); publish(); } catch { /* ok */ } } },
    "cambia-tema": (p) => { const t = p && p.tema; if (["auto", "light", "dark"].includes(t)) store.set("gdc.pvTheme", t); },
    aiuto: () => openHelp("18-aiuto"), "apri-come-funziona": () => openHelp("19-come-funziona"), "apri-aiuto": () => openHelp("18-aiuto"), "apri-impostazioni": () => closeHelp(), "apri-privacy": () => openHelp("20-privacy-termini"), "continua-senza-audio": soon("continua-senza-audio"), "tieni-schermo-acceso": soon("tieni-schermo-acceso"), indietro: () => { if (helpBox) { closeHelp(); return; } if (m && m.nome === "permessi" && !recording) { try { stopCam(); } catch { /* ok */ } leaveSession("Hai lasciato la sessione: inquadra il QR valido della regia."); } else exitSession(); },
  };
  const push = () => { if (m && m.ready && m.frame.contentWindow) { const f = BUILD[m.nome]; if (f) m.frame.contentWindow.postMessage({ ciak: "stato", v: V, ...f() }, "*"); } };
  function show(el, nome) { // monta la schermata a tutta finestra dentro `el`
    if (m && m.nome === nome && m.frame.isConnected) return;
    if (typeof PubCam !== "undefined") PubCam.stageBack();
    el.innerHTML = ""; el.style.padding = "0"; el.style.overflow = "hidden";
    const f = document.createElement("iframe"), th = T(() => store.get("gdc.pvTheme", "auto"), "auto");
    f.src = `ui/${nome === "camera" ? "12-camera-in-ripresa" : "11-collegamento-permessi"}.html?v=${String(PAGE_VERSION).split(" ").pop()}&tema=${th === "light" ? "chiaro" : th === "dark" ? "scuro" : "auto"}`; f.title = nome;
    f.style.cssText = "position:absolute;inset:0;width:100%;height:100%;border:0;background:#1C1713"; el.appendChild(f);
    m = { nome, frame: f, ready: false }; dbg("info", "ui", `camera: schermata ${nome}`);
  }
  function video() { // la <div id="stage"> della camera sta sopra lo slot "video"
    const st = document.getElementById("stage"); if (!m || m.nome !== "camera" || !st) return;
    const d = T(() => m.frame.contentDocument, null), sl = d && d.querySelector('[data-ciak-slot="video"]'); if (!sl) return;
    if (!st.dataset.ciakCam) { st.dataset.ciakCam = "1"; st.dataset.ciakOrig = st.style.cssText; if (typeof PubCam !== "undefined" && !PubCam.stageHome) PubCam.stageHome = { p: st.parentNode, n: st.nextSibling }; document.body.appendChild(st); }
    const f = m.frame.getBoundingClientRect(), r = sl.getBoundingClientRect();
    /* spostare lo stage nel documento può mettere in pausa il <video> (Safari): lo faccio ripartire e registro lo stato ogni 15 s */
    const vd = document.getElementById("vid");
    if (vd && vd.srcObject) {
      if (vd.paused && Date.now() - (vd.ciakPlayT || 0) > 1000) { vd.ciakPlayT = Date.now(); vd.play().then(() => dbg("info", "ui", "camera: video ripartito dopo lo spostamento")).catch((e) => dbg("warn", "ui", `camera: play() ${e.name}`)); }
      if (Date.now() - (vd.ciakDiagT || 0) > 15000) { vd.ciakDiagT = Date.now(); const tr = vd.srcObject.getVideoTracks()[0]; dbg("info", "ui", `diagnosi camera: video in pausa ${vd.paused}, stato ${vd.readyState}, ${vd.videoWidth}x${vd.videoHeight}, traccia ${tr ? tr.readyState + (tr.muted ? " muta" : "") : "assente"}, pagina ${document.visibilityState}`); }
    }
    st.style.cssText = `position:fixed;left:${f.left + r.left}px;top:${f.top + r.top}px;width:${r.width}px;height:${r.height}px;z-index:36;pointer-events:none;margin:0;max-width:none;border-radius:0;background:#000`;
  }
  window.addEventListener("message", (e) => {
    const d = e.data; if (!d || typeof d !== "object" || !d.ciak || !m || e.source !== m.frame.contentWindow) return;
    if (d.ciak === "pronto") { m.ready = true; dbg("info", "ui", `schermata ${d.schermata}: pronta, azioni ${(d.azioni || []).length}`); push(); return; }
    if (d.ciak === "azione") { dbg("info", "ui", `azione ${d.action} ${JSON.stringify(d.payload || {}).replace(/("(?:password|pass|token)[A-Za-z_]*":)"[^"]*"/gi, '$1"***"')}`); const fn = AZ[d.action]; if (fn) { try { fn(d.payload || {}); } catch (er) { dbg("error", "ui", `azione ${d.action}: ${er.message}`); } } else if (!/^(esempio|cambia-tema|menu)/.test(d.action)) dbg("warn", "ui", `azione sconosciuta: ${d.action}`); }
  });
  setInterval(push, 700); setInterval(() => verBadge(m), 1000); const tick = () => { T(video, 0); requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  return { show, go, push, AZ, BUILD, hms, stato11, stato12, get m() { return m; }, release() { m = null; } };
})();
