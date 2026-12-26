"use strict";
/* ===== Ponte delle schermate di Grafica (docs/ui) con la camera =====
   Stesso contratto della regia (ui/CONTRATTO.md): la schermata vive in un iframe, l'app le manda lo stato e riceve le azioni.
   11 = collegamento e permessi, 12 = camera in ripresa. Il <video> della camera non passa dal postMessage: la pagina lo mostra sopra lo slot. */
const CiakCam = (() => {
  const V = 1, T = (f, d) => { try { return f(); } catch { return d; } };
  let m = null; // schermata montata: { nome, frame, ready }
  let senzaAudio = false; // l'utente ha scelto di continuare senza microfono
  /* breve avviso sopra la schermata (le schermate non hanno un campo per i messaggi dell'app) */
  const avviso = (t) => T(() => { let a = document.getElementById("pvAvviso"); if (!a) { a = document.createElement("div"); a.id = "pvAvviso"; a.setAttribute("role", "status"); a.style.cssText = "position:fixed;left:50%;bottom:56px;transform:translateX(-50%);z-index:70;max-width:86vw;font:13px/1.35 system-ui,sans-serif;padding:9px 14px;border-radius:14px;background:rgba(20,20,24,.92);color:#fff;text-align:center;pointer-events:none"; document.body.appendChild(a); } a.textContent = t; a.style.display = "block"; clearTimeout(avviso.t); avviso.t = setTimeout(() => { a.style.display = "none"; }, 3200); });
  const schermoAcceso = () => T(() => !!wl, false);
  const hms = (ms) => { const s = Math.floor(ms / 1000); return [Math.floor(s / 3600), Math.floor(s / 60) % 60, s % 60].map((x) => String(x).padStart(2, "0")).join(":"); };
  const go = () => T(() => store.get("gdc.camGo", "") === pairing.c, false);
  /* valori veri di batteria, spazio e collegamento (mai numeri di esempio: se il browser non li dà, lo si dice) */
  const veri = () => { const s = T(() => stateObj(), {}), sp = T(() => spaceInfo(), {});
    return { batteria: s.battery != null ? `Batteria ${Math.round(s.battery)}%` : "Batteria n/d",
      spazio: sp.known ? (sp.avail >= 1e9 ? (sp.avail / 1e9).toFixed(1) + " GB liberi" : Math.round(sp.avail / 1048576) + " MB liberi") : "Spazio n/d",
      collegamento: T(() => (rt && /^connesso/.test(rt.status)), false) ? "Collegata alla regia" : "In attesa della regia" }; };
  const stato11 = () => {
    const err = String(lastErr || ""), fase = stream ? (/^Microfono/.test(err) && !senzaAudio ? "microfono" : "pronta") : (opening ? "richiesta" : /Camera non disponibile|NotAllowed|permesso/i.test(err) ? "negato" : "ask");
    return { bind: { fase, "camera-nome": cfg.name || "Camera", ...veri() }, liste: {} };
  };
  const stato12 = () => {
    const s = T(() => stateObj(), {}), conn = rt && /^connesso/.test(rt.status), sp = T(() => spaceInfo(), {}), modo = { video: "Video", foto: "Foto", timelapse: "Timelapse" }[s.cap] || "Video";
    return { bind: {
      "camera-nome": label || cfg.name || "Camera", tempo: hms(s.recMs || 0), batteria: s.battery != null ? `Batteria ${Math.round(s.battery)}%` : "Batteria n/d",
      collegamento: conn ? "Collegata alla regia" : "In attesa della regia", "modo-testo": s.slow ? modo + " · rallentatore" : modo,
      spazio: sp.known ? (sp.avail >= 1e9 ? (sp.avail / 1e9).toFixed(1) + " GB liberi" : Math.round(sp.avail / 1048576) + " MB liberi") : "Spazio n/d",
      "clip-n": String(s.clipsTot || 0), "schermo-acceso": schermoAcceso() ? "si" : "no", "zoom-disponibile": s.zoom && s.zoom.native ? "si" : "no", "zoom-min": String(s.zoom && s.zoom.native ? s.zoom.min : 1), "da-trasferire-n": String(s.pendN || 0), "da-trasferire-mb": String(s.pendMB || 0), qualita: /4K|2160/i.test(s.res || "") ? "alta" : "standard", "qualita-testo": s.res || "", "torcia-disponibile": s.pro && s.pro.torch ? "si" : "no", torcia: s.pro && s.pro.torch && s.pro.torch.cur ? "si" : "no", zoom: String(s.zoom && s.zoom.cur ? Math.round(Number(s.zoom.cur) * 10) / 10 : 1), comandi: cfg.localRec ? "si" : "no", "scatto-perpetuo": s.ser && s.ser.on ? "si" : "no", timelapse: s.tl && s.tl.stage === "shooting" ? "si" : "no", registra: s.rec ? "si" : "no" }, liste: {} };
  };
  const T2 = T;

  /* etichetta della versione in basso a destra: dice quale versione dell'app e delle schermate è davvero in uso (contro la cache di Safari) */
  function verBadge(mm) {
    const on = window.GDC_PUB && GDC_PUB.active(); let b = document.getElementById("pvVer");
    /* sulla schermata di ripresa i due riquadri di prova stanno in alto al centro: in basso coprivano «File» e le informazioni */
    const inRipresa = !!(mm && mm.nome === "camera"), alto = () => { const g = document.getElementById("gdcBack"); if (g) { g.style.top = inRipresa ? "8px" : ""; g.style.bottom = inRipresa ? "auto" : ""; g.style.left = inRipresa ? "64px" : ""; g.style.opacity = inRipresa ? ".7" : ""; } if (b) { b.style.top = inRipresa ? "8px" : ""; b.style.bottom = inRipresa ? "auto" : "8px"; b.style.right = inRipresa ? "64px" : "8px"; } };
    T(alto, 0);
    if (!on) { if (b) b.remove(); return; }
    if (!b) { b = document.createElement("div"); b.id = "pvVer"; b.style.cssText = "position:fixed;right:8px;bottom:8px;z-index:60;font:11px/1 system-ui,sans-serif;padding:4px 8px;border-radius:999px;background:rgba(0,0,0,.55);color:#fff;pointer-events:none"; document.body.appendChild(b); }
    const app = String(PAGE_VERSION).split(" ").pop(), sc = T(() => { const s = mm && mm.frame.contentDocument.querySelector('script[src*="ciak-ui"]'); return s ? (/v=(r\d+)/.exec(s.src) || [])[1] || "?" : ""; }, "");
    const bad = sc && sc !== app; b.textContent = sc ? `app ${app} · schermata ${sc}${bad ? " ⚠ vecchia: ricarica" : ""}` : `app ${app}`; b.style.background = bad ? "rgba(180,30,30,.85)" : "rgba(0,0,0,.55)";
  }
  /* ---- Entra con codice (schermata 04/05-entra-con-codice): la camera entra in una sessione con codice, QR o link ---- */
  const ENT = { fase: "codice", esito: "", nomeSess: "", coll: null, timer: 0 };
  const SB = { u: "https://mjcnvpwjvwrucwjptgiu.supabase.co", k: "sb_publishable_yrBSyHO-zale430dzkr1qA_dhssgD5g" };
  const stato05 = () => ({ bind: { fase: ENT.fase, esito: ENT.esito, "nome-sessione": ENT.nomeSess, "nome-camera": cfg.name || "" }, liste: {} });
  /* il testo può essere un collegamento completo (gdc1…, anche dentro un indirizzo) o il codice breve della regia */
  async function risolvi(testo) {
    const t = String(testo || "").trim(); if (!t) return { esito: "non-trovato" };
    const p = GDC_RT.Pair.decode(t); if (p) return { esito: "ok", collegamento: "gdc1." + (t.match(/gdc1\.([A-Za-z0-9_-]+)/) || [])[1] + (p.linkId ? "~" + p.linkId : ""), nome: "" };
    try {
      const r = await fetch(SB.u + "/rest/v1/rpc/ciak_risolvi_codice", { method: "POST", headers: { apikey: SB.k, Authorization: "Bearer " + SB.k, "Content-Type": "application/json" }, body: JSON.stringify({ p_codice: t }) });
      if (!r.ok) return { esito: "non-trovato" }; return await r.json();
    } catch { return { esito: "non-trovato" }; }
  }
  function entra(coll, nome) {
    const p = GDC_RT.Pair.decode(coll); if (!p) { ENT.esito = "non-trovato"; ENT.fase = "codice"; return; }
    if (nome && nome.trim()) { cfg.name = nome.trim().slice(0, 30); store.set("gdc.camCfg", cfg); }
    ENT.fase = "attesa"; ENT.esito = ""; dbg("info", "ui", "entra con codice: collegamento alla sessione");
    clearTimeout(ENT.timer); ENT.timer = setTimeout(() => { GDC_RT.Pair.save(p); ENT.fase = "collegato"; setTimeout(() => location.reload(), 700); }, 600);
  }
  /* scanner del QR: la fotocamera del telefono nello slot «scanner».
     Il video sta DENTRO la schermata (stesso documento del riquadro), così scorre insieme a lei senza spostarsi.
     Lettore: BarcodeDetector del browser se c'è; altrimenti ZXing (wasm, caricato solo qui), con jsQR come ripiego. */
  const SCAN = { v: null, st: null, c: null, t: 0, zx: null };
  function caricaZXing() {
    if (SCAN.zx) return SCAN.zx;
    SCAN.zx = new Promise((ok, ko) => { const sc = document.createElement("script"); sc.src = "zxing/reader.js"; sc.onload = () => ok(window.ZXingWASM); sc.onerror = () => ko(new Error("lettore non scaricato")); document.head.appendChild(sc); })
      .then((z) => { z.prepareZXingModule({ overrides: { locateFile: (p, pre) => (p.endsWith(".wasm") ? new URL("zxing/" + p, location.href).href : pre + p) } }); return z; });
    SCAN.zx.catch(() => { SCAN.zx = null; });
    return SCAN.zx;
  }
  async function scanAvvia() {
    scanFerma();
    try {
      SCAN.st = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment", width: { ideal: 1920 }, height: { ideal: 1080 } }, audio: false }); SCAN.n = 0; SCAN.busy = false; SCAN.logT = 0;
      SCAN.c = document.createElement("canvas"); const bd = "BarcodeDetector" in window ? new BarcodeDetector({ formats: ["qr_code"] }) : null;
      let zx = null; if (!bd) { try { zx = await caricaZXing(); } catch (e) { dbg("warn", "ui", `scanner QR: ZXing non disponibile (${e.message}), uso jsQR`); } }
      if (!SCAN.st) return; // fermato nel frattempo
      dbg("info", "ui", `scanner QR avviato (${bd ? "BarcodeDetector" : zx ? "ZXing" : window.jsQR ? "jsQR" : "nessun lettore disponibile"})`);
      SCAN.t = setInterval(async () => {
        const v = SCAN.v; if (!v || v.readyState < 2 || SCAN.busy) return; let txt = ""; SCAN.busy = true; SCAN.n++;
        if (Date.now() - SCAN.logT > 5000) { SCAN.logT = Date.now(); dbg("info", "ui", `scanner QR: ${SCAN.n} immagini analizzate, video ${v.videoWidth}x${v.videoHeight}`); }
        try {
          if (bd) { const r = await bd.detect(v); txt = r[0] ? r[0].rawValue : ""; }
          else {
            /* a turno a piena risoluzione e ridotta: ridurre attenua l'effetto moiré degli schermi, che a volte impedisce la lettura */
            const w = v.videoWidth, h = v.videoHeight, k = Math.min(1, [1600, 1000, 720][SCAN.n % 3] / Math.max(w, h)); SCAN.c.width = Math.round(w * k); SCAN.c.height = Math.round(h * k); const g = SCAN.c.getContext("2d", { willReadFrequently: true }); g.drawImage(v, 0, 0, SCAN.c.width, SCAN.c.height); const im = g.getImageData(0, 0, SCAN.c.width, SCAN.c.height);
            if (zx) { const r = await zx.readBarcodes(im, { formats: ["QRCode"], tryHarder: true, maxNumberOfSymbols: 1 }); txt = r[0] ? r[0].text : ""; }
            else if (window.jsQR) { const q = jsQR(im.data, im.width, im.height); txt = q ? q.data : ""; }
          }
        } catch (e) { if (!SCAN.errLog) { SCAN.errLog = true; dbg("warn", "ui", `scanner QR: errore del lettore: ${e.message}`); } }
        SCAN.busy = false;
        if (!txt || !SCAN.st) return; dbg("info", "ui", `scanner QR: letto un codice di ${txt.length} caratteri`); scanFerma(); const r = await risolvi(txt.includes("#") ? txt.split("#").pop() : txt);
        if (r.esito === "ok") { ENT.coll = r.collegamento; ENT.nomeSess = r.nome || ""; entra(r.collegamento, ""); } else { dbg("warn", "ui", `scanner QR: codice letto ma non valido (${r.esito || "non-trovato"})`); ENT.esito = r.esito || "non-trovato"; ENT.fase = "codice"; }
      }, 300);
    } catch (e) { dbg("warn", "ui", `scanner QR: ${e.name}`); ENT.fase = "codice"; ENT.esito = "non-trovato"; }
  }
  function scanFerma() { clearInterval(SCAN.t); try { SCAN.st && SCAN.st.getTracks().forEach((t) => t.stop()); } catch { /* ok */ } SCAN.st = null; if (SCAN.v) { SCAN.v.remove(); SCAN.v = null; } }
  /* il video sta nel documento della schermata ma FUORI dalla parte che si ridisegna: se fosse dentro il riquadro, a ogni aggiornamento
     verrebbe tolto e rimesso (sfarfallio col disegno di esempio). Segue il riquadro in coordinate del documento, così scorre con la pagina. */
  function scanPosiziona() {
    if (!SCAN.st || !m || m.nome !== "entra" || ENT.fase !== "scansione") { if (SCAN.v) SCAN.v.style.display = "none"; return; }
    const d = T(() => m.frame.contentDocument, null); if (!d) return;
    const sl = [...d.querySelectorAll('[data-ciak-slot="scanner"]')].find((x) => { const r = x.getBoundingClientRect(); return r.width > 20 && r.height > 20; }); if (!sl) return;
    let v = SCAN.v;
    if (!v || v.ownerDocument !== d || !v.isConnected) { if (v) v.remove(); v = SCAN.v = d.createElement("video"); v.id = "entScan"; v.muted = true; v.playsInline = true; v.autoplay = true; v.setAttribute("playsinline", ""); v.srcObject = SCAN.st; d.body.appendChild(v); v.play().catch(() => {}); }
    const r = sl.getBoundingClientRect(), w = d.defaultView;
    v.style.cssText = `position:absolute;left:${r.left + w.scrollX}px;top:${r.top + w.scrollY}px;width:${r.width}px;height:${r.height}px;object-fit:cover;pointer-events:none;background:#000;border-radius:14px;z-index:50`;
  }
  const BUILD = { permessi: stato11, camera: stato12, entra: stato05 };
  const exitSession = async () => {
    if (recording && !confirm("C'è una registrazione in corso: se esci, si ferma e la clip resta sul telefono. Esco?")) return;
    if (!recording && !confirm("Esci dalla sessione? La camera si scollega dalla regia. Le clip già registrate restano su questo telefono.")) return;
    if (recording) { stopRec(); for (let i = 0; i < 20 && recording; i++) await sleep(250); }
    try { stopCam(); } catch { /* ok */ } leaveSession("Hai lasciato la sessione: inquadra il QR valido della regia.");
  };
  const ask = () => {
    /* camera segnata «già aperta in un'altra scheda» (di solito una scheda rimasta in sospeso): il pulsante non deve restare muto */
    if (typeof CAM_DUP !== "undefined" && CAM_DUP) { const o = T(() => Lease.read(), null); if (o && o.rec) { if (!confirm("Questa camera sta registrando in un'altra scheda. Prendere il controllo ferma quella registrazione. Continuo?")) return; } dbg("info", "ui", "camera già aperta in un'altra scheda: prendo il controllo da questa"); $("dupBtn").click(); return; }
    if (welcomePending) $("wGo").click(); else $("camBtn").click();
  };
  const soon = (n) => () => dbg("info", "ui", `azione ${n}: non ancora disponibile (placeholder)`);
  /* Aiuto / Come funziona / Privacy sopra la schermata della camera */
  let helpBox = null, helpFn = null;
  /* pagina 13 «Invio file»: stato di ogni clip rispetto alla regia */
  const stato13 = () => {
    const xs = T(() => xferBusy, null), L = T(() => sessions.filter((c) => c.kind !== "serie").slice().reverse(), []);
    const frase = (c) => { const a = Array.isArray(c.saved) ? c.saved : [];
      if (xs && xs.sid === c.id) return { stato: "in-invio", pct: xs.pct || 0, testo: `In trasferimento alla regia · ${xs.pct || 0}%` };
      if (c.status === "inviata") { if (!a.length) return { stato: "consegnata", testo: "Ricevuto dalla regia · non ancora salvato" }; const gal = a.some((x) => x.dove === "galleria"), cart = [...new Set(a.filter((x) => x.dove === "cartella").map((x) => x.cartella))]; return { stato: "salvata", testo: "Ricevuto e salvato dalla regia " + [gal ? "in galleria" : "", ...cart.map((q) => (q ? `nella cartella “${q}”` : "in una cartella"))].filter(Boolean).join(" e ") }; }
      if (c.status === "in corso") return { stato: "in-coda", testo: "In registrazione" };
      return { stato: "sul-telefono", testo: "Non ancora partito: è sul telefono" }; };
    const clip = L.map((c) => ({ id: c.id, eliminabile: c.status === "pronta" ? "si" : "no", inviabile: c.status === "pronta" ? "si" : "no", nome: T(() => clipFile(c, extOf(c.mime)), c.id), dimensione: `${Math.round((c.bytes || 0) / 1048576)} MB`, percentuale: xs && xs.sid === c.id ? xs.pct || 0 : 0, ...frase(c) }));
    const cons = clip.filter((c) => c.stato === "consegnata" || c.stato === "salvata").length, resto = L.filter((c) => c.status === "pronta"), mb = resto.reduce((a, c) => a + (c.bytes || 0), 0) / 1048576;
    return { bind: { ...veri(), "regia-collegata": T(() => (rt && /^connesso/.test(rt.status) ? "si" : "no"), "no"), "clip-rimaste": resto.length ? `${resto.length} clip (${mb >= 1024 ? (mb / 1024).toFixed(1) + " GB" : Math.round(mb) + " MB"})` : "nessuna", fase: xs ? "invio" : (clip.length && cons === clip.length ? "consegnati" : "invio"), "clip-testo": `${cons} di ${clip.length} clip consegnate`, "clip-rimaste-n": String(resto.length), "gb-testo": mb >= 1 ? `${(mb / 1024).toFixed(1)} GB ancora sul telefono` : "", collegamento: T(() => (rt && /^connesso/.test(rt.status) ? "Collegata alla regia" : "In attesa della regia"), ""), "nota-file": xs ? "Tieni aperta questa pagina finché il trasferimento non finisce." : (resto.length ? "I file partono quando la regia li richiede." : ""), "clip-rimaste": resto.length ? `${resto.length} clip (${(mb / 1024).toFixed(1)} GB)` : "", "avanzamento-pct": String(xs ? xs.pct || 0 : 0), "clip-rimaste-n": String(resto.length) }, liste: { clip } };
  };
  setInterval(() => { if (helpBox && helpFn && helpBox.firstChild.contentWindow) helpBox.firstChild.contentWindow.postMessage({ ciak: "stato", v: V, ...helpFn() }, "*"); }, 1000);
  function openHelp(file, fn) {
    helpFn = fn || null;
    const th = T(() => store.get("gdc.pvTheme", "auto"), "auto");
    if (!helpBox) { helpBox = document.createElement("div"); helpBox.style.cssText = "position:fixed;inset:0;z-index:70;background:#1C1713"; const f = document.createElement("iframe"); f.style.cssText = "border:0;width:100%;height:100%;display:block"; helpBox.appendChild(f); document.body.appendChild(helpBox); }
    helpBox.firstChild.src = `ui/${file}.html?v=${String(PAGE_VERSION).split(" ").pop()}&tema=${th === "light" ? "chiaro" : th === "dark" ? "scuro" : "auto"}`;
  }
  function closeHelp() { if (helpBox) { helpBox.remove(); helpBox = null; helpFn = null; } }
  window.addEventListener("message", (e) => {
    const d = e.data; if (!helpBox || !d || e.source !== helpBox.firstChild.contentWindow) return;
    if (d.ciak === "pronto") { e.source.postMessage({ ciak: "stato", v: V, ...(helpFn ? helpFn() : { bind: {}, liste: {} }) }, "*"); return; }
    if (d.ciak !== "azione") return;
    const a = d.action; if (a === "indietro") closeHelp(); else if (a === "elimina-non-trasferiti" || a === "elimina-file" || a === "invia-file") { const fn = helpFn, w = e.source; Promise.resolve(AZ[a](d.payload || {})).then(() => { if (fn && helpBox) w.postMessage({ ciak: "stato", v: V, ...fn() }, "*"); }); } else if (AZ[a] && /^(apri-|nuova-sessione)/.test(a)) AZ[a](d.payload || {}); else if (a === "nuova-sessione") closeHelp();
  });
  const AZ = {
    torcia: (p) => T(() => applyPro({ torch: !!(p && (p.on === true || p.on === "si")) }).then(() => push()), 0),
    "scansiona-qr": () => { ENT.fase = "scansione"; ENT.esito = ""; scanAvvia(); },
    "cambia-codice": () => { scanFerma(); clearTimeout(ENT.timer); ENT.fase = "codice"; ENT.esito = ""; },
    "annulla-attesa": () => { clearTimeout(ENT.timer); ENT.fase = "codice"; ENT.esito = ""; },
    "entra-con-codice": async (p) => { ENT.esito = ""; const r = await risolvi(p.codice); if (r.esito === "ok") { ENT.coll = r.collegamento; ENT.nomeSess = r.nome || ""; entra(r.collegamento, ""); } else { ENT.esito = r.esito || "non-trovato"; ENT.fase = "codice"; } },
    "entra-con-nome": async (p) => { ENT.esito = ""; const r = await risolvi(p.codice); if (r.esito === "ok") { ENT.coll = r.collegamento; ENT.nomeSess = r.nome || ""; ENT.fase = "nome"; } else { ENT.esito = r.esito || "non-trovato"; ENT.fase = "codice"; } },
    collegati: async (p) => { let c = ENT.coll; if (!c) { const r = await risolvi(p.codice); if (r.esito !== "ok") { ENT.esito = r.esito || "non-trovato"; ENT.fase = "codice"; return; } c = r.collegamento; } entra(c, p.nome); },
    "richiedi-permessi": () => { senzaAudio = false; ask(); }, "riprova-permessi": () => { senzaAudio = false; ask(); }, "riprova-microfono": () => { senzaAudio = false; ask(); },
    "vai-alla-camera": () => { store.set("gdc.camGo", pairing.c); if (typeof PubCam !== "undefined") PubCam.tick(true); },
    home: () => { if (helpBox) closeHelp(); if (m && m.nome === "entra") { location.href = "dashboard.html"; return; } exitSession(); },
    "lascia-sessione": exitSession, "esci-sessione": exitSession,
    rec: () => { if (cfg.localRec && !recording) startRec(); }, stop: () => { if (cfg.localRec && recording) stopRec(true); },
    foto: () => { if (cfg.localRec) takePhoto("telefono"); }, "scatto-perpetuo": (p) => { if (!cfg.localRec) return; const on = p && p.on != null ? (p.on === true || p.on === "si") : !Serie.on; if (on && !Serie.on) serieStart({ int: Serie.int, total: Serie.total }).then(() => push()); else if (!on && Serie.on) { serieStop("fermato sul telefono"); push(); } },
    timelapse: (p) => { if (!cfg.localRec) return; const attivo = !!(tl && tl.stage === "shooting"), on = p && p.on != null ? (p.on === true || p.on === "si") : !attivo; if (on && !tl) tlStart({ mode: "auto" }).then(() => push()); else if (!on && attivo) { tlStop(); push(); } }, zoom: (p) => { const z = Number(p && p.valore); if (z) setZoom(z); },
    "cambia-nome": () => { const n = prompt("Nome della camera", cfg.name || ""); if (n && n.trim()) { cfg.name = n.trim().slice(0, 30); store.set("gdc.camCfg", cfg); try { rt && rt.setMeta({ name: cfg.name, device: cfg.device }); publish(); } catch { /* ok */ } } },
    "cambia-tema": (p) => { const t = p && p.tema; if (["auto", "light", "dark"].includes(t)) store.set("gdc.pvTheme", t); },
    "apri-file": () => openHelp("13-invio-file", stato13), "invia-file": (p) => { const ids = [].concat((p && (p.ids || p.id)) || []); if (!ids.length) return; if (!(rt && /^connesso/.test(rt.status))) { avviso("La regia non è collegata"); return; } rt.send("xreq", { id: ID, sids: ids }); avviso(ids.length === 1 ? "Richiesta inviata alla regia" : `Richiesta inviata per ${ids.length} file`); },
    "elimina-file": async (p) => {
      const ids = [].concat((p && (p.ids || p.id)) || []), L = T(() => sessions.filter((c) => c.status === "pronta" && ids.includes(c.id)), []);
      if (!L.length) { avviso("Si possono eliminare solo i file non ancora arrivati"); return; }
      if (!confirm(`Eliminare ${L.length === 1 ? "questo file" : L.length + " file"} da questo telefono?`) || !confirm("Conferma definitiva: non si potranno recuperare. Eliminare?")) return;
      const n = await scartaNonTrasferiti(L.map((c) => c.id)); avviso(n === 1 ? "File eliminato" : `${n} file eliminati`); push();
    },
    "elimina-non-trasferiti": async () => {
      const L = T(() => sessions.filter((c) => c.status === "pronta"), []), mb = Math.round(L.reduce((a, c) => a + (c.bytes || 0), 0) / 1048576);
      if (!L.length) { avviso("Non ci sono file non trasferiti da eliminare"); return; }
      if (!confirm(`Eliminare da questo telefono ${L.length} file non ancora trasferiti (${mb >= 1024 ? (mb / 1024).toFixed(1) + " GB" : mb + " MB"})? Quelli già trasferiti non vengono toccati.`)) return;
      if (!confirm(`Conferma definitiva: ${L.length} file verranno cancellati e NON si potranno recuperare. Eliminarli?`)) return;
      const n = await scartaNonTrasferiti(); avviso(`${n} file eliminati`); push();
    }, "riprendi-invio": () => {}, "torna-alla-home": () => closeHelp(),
    aiuto: () => openHelp("18-aiuto"), "apri-come-funziona": () => closeHelp(), "apri-aiuto": () => openHelp("18-aiuto"), "apri-impostazioni": () => closeHelp(), "apri-privacy": () => openHelp("20-privacy-termini"), "continua-senza-audio": () => { senzaAudio = true; dbg("info", "ui", "l'utente continua senza audio: registro solo il video"); avviso("Continui senza audio: registro solo il video"); push(); }, "tieni-schermo-acceso": async () => { if (!("wakeLock" in navigator)) { avviso("Questo browser non può tenere lo schermo acceso: disattiva il blocco automatico dalle impostazioni del telefono"); return; } try { if (typeof wakeOn === "function") await wakeOn(); } catch { /* ok */ } avviso(schermoAcceso() ? "Lo schermo resta acceso finché la camera è aperta" : "Non riesco a tenere lo schermo acceso: tocca lo schermo e riprova"); push(); }, indietro: () => { if (helpBox) { closeHelp(); return; } if (m && m.nome === "entra") { if (ENT.fase !== "codice") { scanFerma(); clearTimeout(ENT.timer); ENT.fase = "codice"; ENT.esito = ""; } else location.href = "dashboard.html"; return; } if (m && m.nome === "camera" && !recording) { /* freccia della schermata 12: torna alla 11 senza lasciare la sessione (si esce dal menu ⋯) */ store.set("gdc.camGo", ""); dbg("info", "ui", "indietro dalla camera: torno alla schermata dei permessi, resto in sessione"); if (typeof PubCam !== "undefined") PubCam.tick(true); return; } if (m && m.nome === "permessi" && !recording) { try { stopCam(); } catch { /* ok */ } leaveSession("Hai lasciato la sessione: inquadra il QR valido della regia."); } else exitSession(); },
  };
  const push = () => { if (m && m.ready && m.frame.contentWindow) { const f = BUILD[m.nome]; if (f) m.frame.contentWindow.postMessage({ ciak: "stato", v: V, ...f() }, "*"); } };
  /* Invio da tastiera: in un campo di testo dentro una schermata, «Invio» preme il pulsante di conferma vicino (✓, Salva, Usa…) */
  function ciakInvio(f) {
    f.addEventListener("load", () => { try {
      const d = f.contentDocument; if (!d) return;
      d.addEventListener("keydown", (e) => {
        if (e.key !== "Enter" || e.isComposing || e.shiftKey) return; const t = e.target;
        if (!t || t.tagName !== "INPUT" || /^(checkbox|radio|button|submit|range|color|file)$/.test(t.type)) return;
        const txt = (b) => `${b.dataset.ciakAction || ""} ${b.getAttribute("aria-label") || ""} ${b.textContent || ""}`;
        for (let a = t.parentElement, i = 0; a && i < 4; a = a.parentElement, i++) {
          const bs = [...a.querySelectorAll("button[data-ciak-action]")].filter((b) => !b.disabled && !/annulla|chiudi|indietro|elimina|✕|✗|esci/i.test(txt(b)));
          const ok = bs.find((b) => /✓|salva|conferma|aggiungi|usa|cambia|invia|entra|crea|ok\b/i.test(txt(b))) || (bs.length === 1 ? bs[0] : null);
          if (ok) { e.preventDefault(); ok.click(); return; }
        }
      });
    } catch { /* ok */ } });
  }
  function show(el, nome) { // monta la schermata a tutta finestra dentro `el`
    if (m && m.nome === nome && m.frame.isConnected) return;
    if (typeof PubCam !== "undefined") PubCam.stageBack();
    el.innerHTML = ""; el.style.padding = "0"; el.style.overflow = "hidden";
    const f = document.createElement("iframe"), th = T(() => store.get("gdc.pvTheme", "auto"), "auto");
    f.src = `ui/${nome === "camera" ? "12-camera-in-ripresa" : nome === "entra" ? "05-entra-con-codice" : "11-collegamento-permessi"}.html?v=${String(PAGE_VERSION).split(" ").pop()}&tema=${th === "light" ? "chiaro" : th === "dark" ? "scuro" : "auto"}`; f.title = nome;
    f.style.cssText = "position:absolute;inset:0;width:100%;height:100%;border:0;background:#1C1713"; ciakInvio(f); el.appendChild(f);
    m = { nome, frame: f, ready: false }; dbg("info", "ui", `camera: schermata ${nome}`);
  }
  function video() { // la <div id="stage"> della camera sta sopra lo slot "video"
    const st = document.getElementById("stage"); if (!m || (m.nome !== "camera" && m.nome !== "permessi") || !st) return;
    const d = T(() => m.frame.contentDocument, null); if (!d) return;
    /* la schermata ha più riquadri (telefono, tablet…): prendo quello che si vede davvero, altrimenti il video finisce in uno nascosto e resta nero */
    const tutti = [...d.querySelectorAll('[data-ciak-slot="video"]')], sl = tutti.find((x) => { const q = x.getBoundingClientRect(); return q.width > 20 && q.height > 20; }) || tutti[0]; if (!sl) return;
    /* dentro le schermate i comandi li disegna la schermata (e solo se la regia li ha dati): la vecchia barra Video/Foto/Time-lapse sopra il video non deve comparire */
    if (!document.getElementById("ciakNoCap")) { const c = document.createElement("style"); c.id = "ciakNoCap"; c.textContent = "#stage[data-ciak-cam] #capBar,#stage[data-ciak-cam] #capSheet,#stage[data-ciak-cam] .stGrid,#stage[data-ciak-cam] .stLive,#stage[data-ciak-cam] .stZoom,#stage[data-ciak-cam] .stRec{display:none!important}"; document.head.appendChild(c); }
    if (!st.dataset.ciakCam) { st.dataset.ciakCam = "1"; st.dataset.ciakOrig = st.style.cssText; if (typeof PubCam !== "undefined" && !PubCam.stageHome) PubCam.stageHome = { p: st.parentNode, n: st.nextSibling }; document.body.appendChild(st); }
    const vd = document.getElementById("vid"), live = !!(vd && vd.srcObject), piena = m.nome === "camera", f = m.frame.getBoundingClientRect(), r = sl.getBoundingClientRect();
    /* «ripresa» (12): il video vero sta DIETRO la schermata, a tutto schermo, e la schermata è trasparente: così pulsanti e informazioni stanno sopra.
       «permessi» (11): l'anteprima è un riquadro senza niente sopra, il video si appoggia sul riquadro. */
    const trasp = piena && live, el = m.frame.parentElement;
    m.frame.style.background = trasp ? "transparent" : "#1C1713"; if (el) el.style.background = trasp ? "transparent" : "";
    /* se la schermata ha uno schema colori diverso dalla pagina il browser le mette un fondo bianco opaco */
    m.frame.style.colorScheme = trasp ? "normal" : ""; d.documentElement.style.colorScheme = trasp ? "normal" : "";
    [d.documentElement, d.body, ...d.querySelectorAll(".zw, .r, .stg0, .cam")].forEach((x) => { if (x) x.style.background = trasp ? "transparent" : ""; });
    { const o = d.querySelector(".orbs"); if (o) o.style.display = trasp ? "none" : ""; }
    st.style.cssText = piena
      ? "position:fixed;left:0;top:0;width:100%;height:100%;z-index:39;pointer-events:none;margin:0;max-width:none;max-height:none;aspect-ratio:auto;border-radius:0;background:#000"
      : `position:fixed;left:${f.left + r.left}px;top:${f.top + r.top}px;width:${r.width}px;height:${r.height}px;z-index:41;pointer-events:none;margin:0;max-width:none;max-height:none;aspect-ratio:auto;border-radius:0;background:#000`;
    if (live) {
      if (vd.paused && Date.now() - (vd.ciakPlayT || 0) > 1000) { vd.ciakPlayT = Date.now(); vd.play().catch((e) => dbg("warn", "ui", `camera: play() ${e.name}`)); }
      if (Date.now() - (vd.ciakDiagT || 0) > 15000) { vd.ciakDiagT = Date.now(); const tr = vd.srcObject.getVideoTracks()[0]; dbg("info", "ui", `diagnosi camera: video in pausa ${vd.paused}, stato ${vd.readyState}, ${vd.videoWidth}x${vd.videoHeight}, traccia ${tr ? tr.readyState + (tr.muted ? " muta" : "") : "assente"}, pagina ${document.visibilityState}`); }
    }
  }
  window.addEventListener("message", (e) => {
    const d = e.data; if (!d || typeof d !== "object" || !d.ciak || !m || e.source !== m.frame.contentWindow) return;
    if (d.ciak === "pronto") { m.ready = true; dbg("info", "ui", `schermata ${d.schermata}: pronta, azioni ${(d.azioni || []).length}`); push(); return; }
    if (d.ciak === "azione") { dbg("info", "ui", `azione ${d.action} ${JSON.stringify(d.payload || {}).replace(/("(?:password|pass|token)[A-Za-z_]*":)"[^"]*"/gi, '$1"***"')}`); const fn = AZ[d.action]; if (fn) { try { fn(d.payload || {}); } catch (er) { dbg("error", "ui", `azione ${d.action}: ${er.message}`); } } else if (!/^(esempio|cambia-tema|menu)/.test(d.action)) dbg("warn", "ui", `azione sconosciuta: ${d.action}`); }
  });
  setInterval(push, 700); setInterval(() => verBadge(m), 1000); const tick = () => { T(video, 0); T(scanPosiziona, 0); requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  return { show, go, push, AZ, BUILD, hms, stato11, stato12, get m() { return m; }, release() { m = null; } };
})();
