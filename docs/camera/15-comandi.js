"use strict";
/* ===== Comandi dalla dashboard ===== */
// Con un link di camera che contiene la chiave pubblica della regia, si eseguono solo comandi firmati, non ripetuti e recenti
const cmdSeen = store.get("gdc.cmdSeen", {}); let denyAt = 0;
async function cmdGate(m) {
  if (!m || (m.to !== ID && m.to !== "*")) return;
  if (pairing && pairing.p) {
    const rest = { ...m }; delete rest.sig; let why = "";
    if (typeof m.sig !== "string" || !m.as || typeof m.an !== "number" || typeof m.at !== "number") why = "senza firma";
    else if (!(await GDC_AUTH.verify(pairing.p, rest, m.sig))) why = "firma non valida";
    else if (Math.abs(Date.now() - m.at) > 600000) why = "troppo vecchio (o orologio del telefono sfasato di oltre 10 minuti)";
    else { const seen = cmdSeen[m.as] || (cmdSeen[m.as] = []); if (seen.includes(m.an) || (seen.length >= 64 && m.an < Math.min(...seen))) why = "già ricevuto"; else { seen.push(m.an); if (seen.length > 64) seen.shift(); const ks = Object.keys(cmdSeen); while (ks.length > 20) delete cmdSeen[ks.shift()]; store.set("gdc.cmdSeen", cmdSeen); } }
    if (why) {
      dbg("warn", `comando ${String(m.cmd).slice(0, 30)} rifiutato: ${why}`);
      if (Date.now() - denyAt > 10000) { denyAt = Date.now(); try { rt.send("ack", { id: ID, cmd: String(m.cmd).slice(0, 30), rid: m.rid || null, ok: false, detail: "non autorizzato: " + why, ts: Date.now() }); } catch { /* ok */ } }
      return;
    }
  }
  return onCmd(m);
}
async function onCmd(m) {
  if (m.to !== ID && m.to !== "*") return;
  dbg("info", `comando ricevuto: ${m.cmd}`, m);
  let ok = true, detail = null;
  try {
    switch (m.cmd) {
      case "join_result": if (typeof m.session === "string" && m.session !== sessName) { sessName = m.session.slice(0, 60); store.set("gdc.sessName", sessName); dbg("info", `sessione della regia: “${sessName}”`); } if (m.label && m.label !== label) { label = String(m.label).slice(0, 30); store.set("gdc.label", label); dbg("info", `la regia ha assegnato il nome: ${label}`); renderClips(); } if (m.ok) segnaSessioneCamera(false); joinState = m.ok ? "ok" : "no"; joinWhy = m.ok ? "" : m.why === "full" ? `la sessione ha già il numero massimo di camere (${Number(m.max) || "?"})` : ""; dbg(m.ok ? "info" : "warn", m.ok ? "la regia ha accettato questa camera" : "la regia NON ha accettato questa camera: invio dello stato sospeso"); if (m.ok) publish(); else renderStat(); detail = { join: joinState }; break;
      case "session_end": { // la regia ha creato una nuova sessione: questa camera non è più comandata da nessuno. Chiudo in sicurezza e chiedo un QR valido
        detail = "sessione chiusa";
        const nm = String(m.name || "").replace(/[<>&"]/g, "").slice(0, 40), msg = `La regia ha chiuso la sessione${nm ? " “" + nm + "”" : ""}. Questa camera non è più collegata a nessuna regia: inquadra il QR valido della nuova sessione. Le clip già registrate restano su questo telefono.`;
        (async () => { if (recording) { dbg("warn", "sessione chiusa durante la ripresa: fermo e salvo la clip"); stopRec(); for (let i = 0; i < 24 && recording; i++) await sleep(250); } if (tl && tl.stage === "shooting") tlStop(); closePreviews(); try { stream && stream.getTracks().forEach((t) => { t.onended = null; t.stop(); }); } catch { /* ok */ } stream = null; leaveSession(msg); })();
        break; }
      case "ping": detail = { t0: m.t0 }; break;
      case "clock": clockOff = Number(m.off) || 0; store.set("gdc.clockOff", clockOff); dbg("info", `orologio: questo telefono è ${clockOff > 0 ? "avanti" : "indietro"} di ${Math.abs(clockOff)} ms rispetto alla regia (precisione ±${Math.round((Number(m.rtt) || 0) / 2)} ms): i nomi dei file lo correggono`); renderClips(); publish(); detail = { off: clockOff }; break;
      case "rec_start": await startRec(); ok = !!recording; detail = ok ? "registrazione avviata" : lastErr || "non avviata"; break;
      case "rec_stop": setWant(false); stopRec(true); detail = "stop richiesto"; break;
      case "standby": setStandby(!!m.on); detail = { standby }; break;
      case "config": if (!recording) { if (m.res && RES[m.res]) cfg.res = m.res; if (m.bps) cfg.bps = Number(m.bps); store.set("gdc.camCfg", cfg); syncForm(); if (stream) { try { await openCam(); } catch { ok = false; } } publish(); detail = { res: cfg.res, bps: cfg.bps }; } else { lastErr = "Impostazioni non applicate: registrazione in corso"; ok = false; detail = lastErr; publish(); } break;
      case "rename": if (m.name) cfg.name = m.name; if (m.device) cfg.device = m.device; store.set("gdc.camCfg", cfg); syncForm(); rt?.setMeta({ name: cfg.name, device: cfg.device }); publish(); detail = { name: cfg.name, device: cfg.device }; break;
      case "tl_start": ok = await tlStart(m); detail = ok ? "time-lapse avviato" : lastErr || "non avviato"; break;
      case "photo": ok = await takePhoto("regia"); detail = ok ? "foto scattata" : lastErr || "foto non scattata"; break;
      case "set_mode": setCapMode(m.mode, "regia", m.serie); detail = "modo " + capMode; break;
      case "serie_start": ok = await serieStart(m); detail = ok ? "scatto perpetuo avviato" : lastErr || "non avviato"; break;
      case "serie_stop": serieStop("fermato dalla regia"); detail = "stop richiesto"; break;
      case "tl_stop": tlStop(); detail = "stop richiesto"; break;
      case "preview_start": await startPreview(m.from, m.q); detail = "offerta inviata"; break;
      case "preview_stop": try { clearInterval(pcs[m.from]?.statT); pcs[m.from]?.pc.close(); } catch { /* ok */ } delete pcs[m.from]; detail = "chiusa"; break;
      case "zoom": detail = await setZoom(m.z); break;
      case "pro": detail = await applyPro(m.set, !!m.reset); ok = !Object.values(detail).some((x) => x !== "ok") || !!m.reset; break;
      case "perm_cfg": cfg.localRec = !!m.localRec; store.set("gdc.camCfg", cfg); dbg("info", `la regia ${cfg.localRec ? "permette" : "non permette"} al telefono di avviare e fermare la registrazione`); publish(); detail = { localRec: cfg.localRec }; break;
      case "clips_discard": detail = `${await scartaNonTrasferiti(Array.isArray(m.ids) ? m.ids : null)} eliminati`; break;
      case "file_saved": { const s = sessions.find((x) => x.id === m.sid); /* se la clip è già stata tolta dal telefono dopo la verifica, non la rimetto nell'archivio */ if (s && !(window.GONE && GONE.has(m.sid))) { const a = Array.isArray(s.saved) ? s.saved : []; if (!a.some((x) => x.dove === m.dove && (x.cartella || "") === (m.cartella || ""))) a.push({ dove: String(m.dove || ""), cartella: String(m.cartella || "").slice(0, 60), t: Date.now() }); s.saved = a; await db.putSession(s); dbg("info", `la regia ha salvato ${m.sid}: ${m.dove}${m.cartella ? " “" + m.cartella + "”" : ""}`); renderClips(); publish(); } detail = "ok"; break; }
      case "station_cfg": cfg.station = !!m.on; store.set("gdc.camCfg", cfg); dbg("info", `postazione fissa ${cfg.station ? "attivata" : "spenta"}`); publish(); detail = { station: cfg.station }; break;
      case "space_cfg": cfg.autoFree = !!m.autoFree; store.set("gdc.camCfg", cfg); dbg("info", `spazio: liberazione automatica delle clip verificate ${cfg.autoFree ? "attivata" : "spenta"}`); spaceTick(); publish(); detail = { autoFree: cfg.autoFree }; break;
      case "xfer_start": detail = await xferStart(m); break;
      case "xfer_test": detail = await xferTest(m); break;
      case "slow_cfg": if (recording) { ok = false; detail = "non cambio lo slow motion durante un REC"; } else { cfg.slow = !!m.on; store.set("gdc.camCfg", cfg); syncForm(); if (stream) { try { await openCam(); } catch { ok = false; } } publish(); detail = cfg.slow ? "slow motion 2× attivo (60 fps, senza audio)" : "slow motion spento"; } break;
      case "fps_probe": detail = await fpsProbe(); ok = !/^(non eseguita|errore|prova già)/.test(detail); break;
      case "battery": ok = setBat(m.level, m.charging, "dashboard"); detail = ok ? bat : "valore non valido"; break;
      default: ok = false; detail = "comando sconosciuto"; break;
    }
  } catch (e) { ok = false; detail = `${e.name}: ${e.message}`; dbg("error", `comando ${m.cmd} fallito: ${detail}`); }
  rt?.send("ack", { id: ID, cmd: m.cmd, rid: m.rid || null, ok, detail, ts: Date.now() });
}
