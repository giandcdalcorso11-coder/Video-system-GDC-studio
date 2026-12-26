"use strict";
/* ===== Ponte tra le schermate di Grafica (docs/ui/NN-nome.html) e le funzioni dell'app =====
   Contratto: messaggi postMessage con { ciak, v: 1, ... }.
   Dalla schermata: { ciak:"pronto", schermata, azioni, bind, liste }  e  { ciak:"azione", action, payload }
   Verso la schermata: { ciak:"stato", v:1, bind:{...}, liste:{...}, tema, dispositivo }
   Le anteprime video non passano di qui: nella schermata ci sono segnaposto <div data-ciak-slot="anteprima" data-id="..."> e l'app
   ci mette dentro il suo <video> (stesso dominio). Il ponte non conosce l'aspetto: traduce solo azioni in funzioni e dati in "stato". */
const CiakBridge = (() => {
  const V = 1;
  let overHome = false; // con la sessione aperta, "Indietro" mostra la Home sopra la regia; "Regia" ci torna
  const T = (f, d) => { try { return f(); } catch { return d; } };
  /* azione -> funzione dell'app. Ogni voce riceve il payload della schermata. Le funzioni non presenti (app non ancora pronta) vengono saltate e registrate. */
  const redatto = (p) => { try { const o = { ...p }; for (const k of Object.keys(o)) if (/pass|token|secret|attuale|nuova|ripeti/i.test(k)) o[k] = "***"; return o; } catch { return {}; } };
  const inRec = (id) => !!T(() => state[id].rec || state[id].tl, false);
  const AZ = {
    // regia, per camera
    "rec": (p) => Mode.start(p.id),
    "stop": (p) => Mode.stop(p.id),
    "standby": (p) => command(p.id, { cmd: "standby", on: !(state[p.id] && state[p.id].standby) }),
    "modo": (p) => { if (inRec(p.id)) return dbg("info", "ui", "modo: non si cambia durante la registrazione"); if (T(() => state[p.id].slow, false)) command(p.id, { cmd: "slow_cfg", on: false }); Mode.setMode(p.id, p.modo); }, // scegliendo Video o Time-lapse il rallentatore si spegne
    "foto": (p) => command(p.id, { cmd: "photo" }),
    "scatto-perpetuo": (p) => { const s0 = state[p.id]; if (!!(s0 && s0.ser && s0.ser.on) !== !!p.on) Mode.serToggle(p.id); },
    "comandi-telefono": (p) => Perm.setCam(p.id, !!p.on),
    "apri-trasferimenti": (p) => { if (fineBox) { openFile(); return; } if (window.GDC_PUB && GDC_PUB.active() && document.getElementById("pvRegia")) { closeDet(); openFile(); } else location.hash = "#/cam/" + (p.id || (cameras[0] && cameras[0].id)); },
    "dettagli": (p) => { if (window.GDC_PUB && GDC_PUB.active() && document.getElementById("pvRegia")) openDet(p.id); else location.hash = "#/cam/" + p.id; },
    "rimuovi": (p) => { transport.remove(p.id); delete state[p.id]; cameras = cameras.filter((x) => x.id !== p.id); saveCams(); closeDet(); },
    "rallentatore": (p) => { if (inRec(p.id)) return dbg("info", "ui", "slow motion: non si cambia durante la registrazione"); command(p.id, { cmd: "slow_cfg", on: !!p.on }); },
    // regia, globali
    "rec-tutte": () => cameras.forEach((c) => Mode.start(c.id)),
    "stop-tutte": () => cameras.forEach((c) => Mode.stop(c.id)),
    "foto-tutte": () => cameras.forEach((c) => command(c.id, { cmd: "photo" })),
    "scatto-perpetuo-impostazioni": (p) => { const o = Mode.ser; if (p.ogni != null) o.int = Math.max(1, Number(p.ogni) || 5); if (p.per != null) o.total = Math.max(0, Number(p.per) || 0); store.set("gdc.serie", { int: o.int, total: o.total }); },
    "zoom-tutte": (p) => { const z = Math.max(0.5, Math.min(5, Number(p.valore) || 1)); store.set("gdc.zoomAll", z); cameras.forEach((c) => { const zz = state[c.id] && state[c.id].zoom; if (!zz || zz.native !== false) command(c.id, { cmd: "zoom", z }); }); },
    "apri-preset": () => apriPreset(),
    "azzera-preset": () => store.set("gdc.presetNome", ""),
    "scatto-perpetuo-tutte": (p) => { if (p.ogni != null || p.per != null) AZ["scatto-perpetuo-impostazioni"](p); /* se almeno una camera sta già scattando, il tocco ferma tutte (anche se una si è fermata da sola, es. spazio finito) */ const inCorso = cameras.some((c) => state[c.id] && state[c.id].ser && state[c.id].ser.on); if (inCorso && p.on) p = { ...p, on: false }; cameras.forEach((c) => { const s0 = state[c.id]; if (!!(s0 && s0.ser && s0.ser.on) !== !!p.on) Mode.serToggle(c.id); }); },
    "modo-tutte": (p) => { if (cameras.some((c) => inRec(c.id))) return dbg("info", "ui", "modo: non si cambia durante la registrazione"); const slow = p.modo === "rallentatore"; cameras.forEach((c) => { if (!!T(() => state[c.id].slow, false) !== slow) command(c.id, { cmd: "slow_cfg", on: slow }); }); Mode.setAll(slow ? "video" : p.modo); },
    "modifica-titolo": (p) => { Session.rename(p.titolo); try { if (window.GDC_ACCT && GDC_ACCT.logged) GDC_ACCT.rinominaSessione(String((GDC_RT.Pair.load() || {}).c || "").slice(0, 8).toUpperCase(), Session.cur.name); } catch { /* ok */ } },
    "segna": () => { const b = document.getElementById("markBtn"); if (b) b.click(); },
    "aggiungi-camera": () => { if (window.GDC_PUB && GDC_PUB.active() && typeof PubUI !== "undefined" && PubUI.live() && document.getElementById("pvRegia")) openAdd(); else Views.openAdd(); },
    impostazioni: () => openImp(),
    "apri-dashboard": () => { if (T(() => GDC_ACCT.admin, false)) openDash(); },
    cerca: async (p) => { DASH.tipo = p.tipo || "sessione"; DASH.risultati = []; try { DASH.risultati = await GDC_ACCT.adm.cerca(p.testo, DASH.tipo); } catch (e) { dbg("warn", "ui", "dashboard: " + e.message); } },
    "apri-risultato": async (p) => { try { DASH.dett = await GDC_ACCT.adm.dettaglio(p.id); } catch (e) { dbg("warn", "ui", "dashboard: " + e.message); } },
    "crea-codice": async (p) => { try { DASH.codiceCreato = await GDC_ACCT.adm.creaCodice({ per: p.per, ore: p.ore, scadenza: p.scadenza || null, usiMax: p["usi-max"], permessi: p.permessi }); DASH.codici = await GDC_ACCT.adm.codici(); } catch (e) { dbg("warn", "ui", "dashboard: " + e.message); } },
    "revoca-codice": async (p) => { try { await GDC_ACCT.adm.revocaCodice(p.id); DASH.codici = await GDC_ACCT.adm.codici(); } catch (e) { dbg("warn", "ui", "dashboard: " + e.message); } },
    profilo: () => { if (T(() => GDC_ACCT.logged, false)) openImp(); else openAcc("accedi"); },
    colori: (p) => { if (!T(() => GDC_ACCT.piano === "pro", false)) return; const c = { principale: p.principale, secondario: p.secondario, terziario: p.terziario }; store.set("gdc.colori", c); T(() => GDC_ACCT.salvaColori(c), 0); },
    "colori-ripristina": () => { store.set("gdc.colori", null); T(() => GDC_ACCT.salvaColori(null), 0); },
    "apri-sessione": () => openSes(),
    "torna-alla-home": () => AZ.home(),
    home: () => { closeDash(); closePw(); closeAcc(); closeTesto(); closeSes(); closeImp(); closeFile(); closeDet(); closeAdd(); if (fineBox) { FIN.passo === "fatto" ? fineHome() : closeFine(); return; } if (typeof PubUI === "undefined") return; if (PubUI.live()) { overHome = true; syncRegia(); } else PubUI.closeForm(); },
    "vedi-tutte-le-sessioni": () => openSes(),
    "elimina-sessione": async (p) => { if (!p || !p.id || !confirm("Eliminare questa sessione dallo storico?")) return; const r = await GDC_ACCT.eliminaSessione(p.id); SES.messaggio = r.ok ? "" : r.errore; },
    "nuova-da-sessione": () => { closeSes(); fineHome(true); },
    "scarica-file-mancanti": () => { dbg("info", "ui", "scarica-file-mancanti: i file sono sui telefoni"); alert("Le clip rimaste sono ancora sui telefoni. Per scaricarle: crea una nuova sessione, collega gli stessi telefoni e apri «Trasferimenti»: le vedrai in elenco."); },
    "cambia-password": async (p) => { PW.inCorso = true; PW.errore = ""; const r = await GDC_ACCT.cambiaPassword(p && p.password); PW.inCorso = false; if (r.ok) { PW.fase = "fatto"; } else { PW.errore = r.errore; if (/Link scaduto/.test(r.errore)) PW.fase = "scaduto"; } },
    continua: () => { if (pwBox) { GDC_ACCT.chiudiRecupero(); closePw(); } },
    "chiedi-nuovo-link": () => { closePw(); GDC_ACCT.chiudiRecupero(); openAcc("accedi"); },
    "scegli-tema": (p) => { const t = p && p.tema; const m = { auto: "auto", chiaro: "light", scuro: "dark" }[t]; if (m) store.set("gdc.pvTheme", m); },
    /* Impostazioni › Account: password ed email (riconferma con la password attuale, esito in `password-esito` / `email-esito`) */
    "cambia-password-account": async (p) => { SIC.pw = { esito: "", busy: true }; const r = await GDC_ACCT.cambiaPasswordAccount({ attuale: p && p.attuale, nuova: p && p.nuova, ripeti: p && p.ripeti }); SIC.pw = { esito: r.esito || (r.ok ? "ok" : "errore"), busy: false }; dbg(r.ok ? "info" : "warn", "account", `cambia-password: ${SIC.pw.esito}`); if (r.ok) setTimeout(() => { if (SIC.pw.esito === "ok") SIC.pw = { esito: "", busy: false }; }, 8000); },
    "cambia-email-account": async (p) => { SIC.em = { esito: "", busy: true }; const r = await GDC_ACCT.cambiaEmailAccount({ email: p && p.email, password: p && p.password }); SIC.em = { esito: r.esito || (r.ok ? "inviata" : "errore"), busy: false }; dbg(r.ok ? "info" : "warn", "account", `cambia-email: ${SIC.em.esito}`); },
    "mostra-password": () => {}, /* solo aspetto: lo fa la schermata */
    "azzera-esito-account": () => { SIC.pw = { esito: "", busy: false }; SIC.em = { esito: "", busy: false }; SIC.del = { esito: "", busy: false }; },
    "salva-nome": async (p) => { if (window.GDC_ACCT) { const r = await GDC_ACCT.setNome(p && p.nome); if (!r.ok) dbg("warn", "ui", "salva-nome: " + r.errore); } },
    notifiche: (p) => { if (p && p.tipo) store.set("gdc.notif." + p.tipo, p.on === true || p.on === "si" || p.on === "true"); },
    "vedi-piani": () => vediPiani(),
    "elimina-account": async () => { if (SIC.del.busy) return; SIC.del = { esito: "", busy: true }; const r = await GDC_ACCT.eliminaAccount(); SIC.del = { esito: r.esito === "ok" ? (r.accesso === "eliminato" ? "eliminato" : "dati-eliminati") : (r.esito || "errore"), busy: false }; dbg(r.esito === "ok" ? "info" : "warn", "account", `elimina-account: ${SIC.del.esito}`); avvisoAccount({ eliminato: "Account eliminato. I tuoi dati sono stati cancellati.", "dati-eliminati": "Dati di Ciak Stuff cancellati. L'accesso resta, perché serve a un'altra app dello stesso account.", admin: "Il titolare non può eliminarsi da qui: togli prima il ruolo di titolare.", accesso: "Accedi di nuovo per eliminare l'account." }[SIC.del.esito] || "Non è stato possibile eliminare l'account: riprova tra poco."); },
    "apri-privacy": () => openTesto("privacy"), privacy: () => openTesto("privacy"), termini: () => openTesto("privacy"),
    "apri-aiuto": () => openTesto("aiuto"), aiuto: () => openTesto("aiuto"),
    /* «Come funziona» non ha più una finestra: dalla Home la schermata scorre da sola alla sezione; dall'Aiuto chiudo e porto la Home alla sezione */
    "come-funziona": () => {},
    "apri-come-funziona": () => { closeTesto(); setTimeout(() => { try { const h = mounted.find((x) => x.nome === "home"); const e = h && h.frame.contentDocument.getElementById("come"); if (e) e.scrollIntoView({ behavior: "smooth", block: "start" }); } catch { /* ok */ } }, 150); },
    "apri-impostazioni": () => { closeTesto(); openImp(); },
    "termina-sessione": () => { if (fineBox) return fineEsegui(FIN.passo === "sicuro" || FIN.passo === "attesa"); if (typeof PubUI !== "undefined" && GDC_PUB.active() && PubUI.live()) openFine(); else { const b = document.getElementById("sessEnd"); if (b) b.click(); else dbg("warn", "ui", "termina-sessione: pulsante non trovato"); } },
    "vista-successiva": () => Views.step(1), "vista-precedente": () => Views.step(-1),
    "comandi-telefoni": (p) => Perm.setAll(!!p.on),
    "vista": (p) => Views.set({ singola: "single", scorrimento: "scroll", libera: "free", auto: "auto" }[p.vista || p.value] || "auto"),
    "percorso-file": (p) => { const pr = { diretto: "direct", automatico: "auto" }[p.percorso] || p.percorso; if (["auto", "direct", "relay"].includes(pr)) { Xfer.route = pr; store.set("gdc.xroute", Xfer.route); Xfer.refresh(); } },
    // home
    "scegli-regia": () => { if (typeof PubUI === "undefined") return; if (PubUI.live()) { overHome = false; syncRegia(); } else PubUI.openForm(); },
    "scegli-camera": () => { location.href = "camera.html"; },
    "esci": () => { if (impBox) closeImp(); if (window.GDC_ACCT && GDC_ACCT.logged) GDC_ACCT.signOut(); else if (window.GDC_DEV) { GDC_DEV.setMode("adv"); location.reload(); } },
    // nuova sessione (05)
    "crea-sessione": (p) => { if (typeof PubUI !== "undefined") PubUI.createFrom(p); },
    "accetta-camera": (p) => Join.accept(p.id), "rifiuta-camera": (p) => Join.reject(p.id),
    "apri-regia": () => { store.set("gdc.pvPronta", false); syncRegia(); },
    "copia-link": () => { try { navigator.clipboard.writeText(Join.link()); } catch { /* ok */ } },
    "cambia-tema": (p) => { const t = p && p.tema; if (["auto", "light", "dark"].includes(t)) store.set("gdc.pvTheme", t); }, // la schermata lo applica da sola; qui lo ricordiamo per le prossime
    "indietro": () => { if (dashBox) { closeDash(); return; } if (pwBox) { GDC_ACCT.chiudiRecupero(); closePw(); return; } if (accBox) { closeAcc(); return; } if (txtBox) { closeTesto(); return; } if (sesBox) { closeSes(); return; } if (impBox) { closeImp(); return; } if (fineBox) { FIN.passo === "fatto" ? fineHome() : closeFine(); return; } if (detBox) { closeDet(); return; } if (addBox) { closeAdd(); return; } if (fileBox) { closeFile(); return; } if (typeof PubUI === "undefined") return; if (PubUI.live()) { overHome = true; syncRegia(); } else PubUI.closeForm(); },
    "inizia-sessione": () => { if (typeof PubUI === "undefined") return; if (PubUI.live()) { overHome = false; syncRegia(); } else PubUI.openForm(); },
    // segnaposto: dipendono da account e Supabase dedicato (nell'app non esistono ancora); si registrano senza errore
    ...Object.fromEntries(["accedi", "usa-preset", "entra-con-codice"].map((k) => [k, (p) => dbg("info", "ui", `azione ${k}: non ancora disponibile (serve account/Supabase)`, p)])),
    // Aggiungi camera (07): finestra sopra la regia
    "chiudi": () => { if (detBox) closeDet(); else closeAdd(); },
    // Fine sessione (10)
    "aspetta-trasferimenti": () => { FIN.passo = "attesa"; T(() => Xfer.allCams(), 0); },
    "termina-comunque": () => { FIN.passo = "sicuro"; }, "conferma-termina-comunque": () => fineEsegui(true),
    "torna-alla-regia": () => { closeSes(); closeFine(); },
    "salva-come-preset": () => dbg("info", "ui", "salva-come-preset: da collegare ai preset dell'account"),
    "apri-cartella": () => { const n = T(() => (Dest.handle ? Dest.handle.name : ""), ""); dbg("info", "ui", "apri-cartella: il browser non può aprire una cartella"); alert(n ? `Il browser non può aprire la cartella da qui. I file sono nella cartella «${n}» del tuo computer.` : "Nessuna cartella scelta: i file sono nella memoria del dispositivo (usa Salva dalla pagina Trasferimenti)."); },
    "esporta-segnali": () => T(() => Marks.exportAll(), 0),
    "nuova-sessione": () => { if (txtBox || sesBox) { closeTesto(); closeSes(); if (typeof PubUI !== "undefined" && !PubUI.live()) PubUI.openForm(); return; } closeFine(); fineHome(true); },
    // File e trasferimenti (09)
    "pausa-trasferimenti": () => { Xfer.paused = true; Xfer.pauseAuto = Xfer.auto; Xfer.auto = false; Xfer.active().forEach((j) => Xfer.cancel(j.id)); },
    "riprendi-trasferimenti": () => { Xfer.paused = false; if (Xfer.pauseAuto !== undefined) Xfer.auto = Xfer.pauseAuto; [...Xfer.jobs.values()].filter((j) => j.state === "errore" && !j.test).forEach((j) => Xfer.resume(j.id)); Xfer.autoAll(); },
    "trasferisci-tutto": () => Xfer.allCams(), "avvia-trasferimenti": () => Xfer.avviaOra(),
    /* ferma tutti i trasferimenti in corso e in coda e non ne fa ripartire da soli: i file restano sulle camere */
    "annulla-trasferimenti": () => {
      const att = T(() => Xfer.active(), []), inAttesa = [];
      cameras.forEach((c) => ((state[c.id] && state[c.id].clips) || []).forEach((k) => { if (k.id && k.status === "pronta" && Xfer.diSessione(k)) inAttesa.push(c.id + ":" + k.id); }));
      const chiavi = [...new Set([...att.map((x) => x.camId + ":" + x.sid), ...inAttesa])];
      Xfer.salta(chiavi); att.forEach((x) => Xfer.cancel(x.id)); Xfer.refresh();
      dbg("info", "ui", `annulla trasferimenti: ${att.length} fermati, ${chiavi.length} in tutto`);
      avvisoAccount(chiavi.length ? `Trasferimento annullato per ${chiavi.length} file: restano sulle camere. Le nuove riprese partono da sole.` : "Non c'è niente da annullare.");
    },
    "invia-ora": (p) => { for (const c of cameras) { const k = ((state[c.id] && state[c.id].clips) || []).find((x) => x.id === p.id); if (k) { Xfer.start(c.id, k); break; } } },
    "riprova-cartella": () => { Dest.health = null; Xfer.ensureDest().then(() => Dest.check()).then(() => Xfer.refresh()); },
    "cambia-cartella": () => { Xfer.pick().then(() => Dest.check()); },
    "destinazione": (p) => { Dest.mode = p.dest === "memoria" ? "device" : "folder"; store.set("gdc.dest", Dest.mode); Xfer.refresh(); },
    "salva-file": () => { const sel = Xfer.selezionati(); if (!sel.length) { alert(Xfer.salvabili().length ? "Nessun file selezionato: metti la spunta sui file da salvare." : "Non ci sono file da salvare."); return; } return Xfer.saveMany(sel); },
    /* scarica di nuovo un file (già salvato o no) in galleria, nella cartella della sessione o in un'altra cartella */
    "scarica-di-nuovo": async (p) => {
      const c = cameras.find((x) => ((state[x.id] && state[x.id].clips) || []).some((k) => k.id === p.id)), k = c && state[c.id].clips.find((x) => x.id === p.id); if (!k) { alert("Questo file non è più sul telefono."); return; }
      try {
        if (p.dove === "galleria") await Xfer.start(c.id, k, { dest: "device", again: true });
        else if (p.dove === "altra-cartella") { if (!window.showDirectoryPicker) { alert("Questo dispositivo non può scegliere una cartella."); return; } const h = await window.showDirectoryPicker({ mode: "readwrite" }); await Xfer.start(c.id, k, { dest: "folder", handle: h, again: true }); }
        else await Xfer.start(c.id, k, { dest: "folder", again: true });
      } catch (e) { if (e.name !== "AbortError") dbg("warn", "ui", `scarica-di-nuovo: ${e.name}: ${e.message}`); }
    },
    "seleziona-file": (p) => { const j = [...Xfer.jobs.values()].filter((x) => !x.test && x.sid === p.id).pop(); if (j) { j.sel = p.selezionato === undefined ? j.sel === false : !!p.selezionato; Xfer.refresh(); } },
    "seleziona-tutti": (p) => { const on = p && p.selezionato !== undefined ? !!p.selezionato : true; Xfer.salvabili().forEach((j) => { j.sel = on; }); Xfer.refresh(); },
    "modo-trasferimento": (p) => { Xfer.hold = p.modo === "sulle-camere"; Xfer.auto = p.modo === "automatico"; store.set("gdc.xhold", Xfer.hold); store.set("gdc.xauto", Xfer.auto); Xfer.refresh(); if (!Xfer.hold) Xfer.autoAll(); },
    "elimina-dopo-controllo": (p) => { Xfer.delAfter = !!p.on; store.set("gdc.xdel", Xfer.delAfter); Xfer.refresh(); },
    "anteprima-durante": (p) => { Xfer.keepPrev = !!p.on; store.set("gdc.xprev", Xfer.keepPrev); Xfer.refresh(); T(() => Preview.ensureAll(), 0); },
    "esporta-csv": () => { const righe = [["camera", "file", "tipo", "MB", "stato"]]; cameras.forEach((c, i) => ((state[c.id] && state[c.id].clips) || []).forEach((k) => righe.push([c.num || i + 1, k.file, k.kind || "video", k.mb || "", k.status]))); const csv = righe.map((r) => r.map((x) => '"' + String(x == null ? "" : x).replace(/"/g, '""') + '"').join(",")).join("\n"); const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv" })); a.download = "clip.csv"; a.click(); },
    // Dettagli camera (08)
    "intervallo-timelapse": (p) => Mode.saveTl(p.id, { mode: "man", int: Number(p.secondi) || 5 }),
    "qualita-tutte": (p) => { if (p.qualita === "alta" && !(window.GDC_ACCT && GDC_ACCT.piano === "pro")) return; if (cameras.some((c) => { const st = state[c.id]; return st && (st.rec || st.tl); })) { dbg("info", "ui", "qualita-tutte: ignorata, una camera sta registrando"); return; } store.set("gdc.qualAll", p.qualita === "alta" ? "alta" : "standard"); cameras.forEach((c) => command(c.id, p.qualita === "alta" ? { cmd: "config", res: "4K", bps: 20000000 } : { cmd: "config", res: "1080p", bps: 8000000 })); },
    "qualita-camera": (p) => { if (p.qualita === "alta" && !(window.GDC_ACCT && GDC_ACCT.piano === "pro")) return; command(p.id, p.qualita === "alta" ? { cmd: "config", res: "4K", bps: 20000000 } : { cmd: "config", res: "1080p", bps: 8000000 }); },
    "zoom-camera": (p) => command(p.id, { cmd: "zoom", z: Math.max(0.5, Math.min(5, Number(p.valore) || 1)) }),
    /* elimina i file non ancora trasferiti da tutte le camere collegate: doppia conferma, non si recuperano */
    "elimina-non-trasferiti": () => {
      const on = cameras.filter((c) => state[c.id] && state[c.id].online), off = cameras.length - on.length;
      const conta = (c) => { const s = state[c.id]; return s.pendN != null ? s.pendN : (s.clips || []).filter((k) => k.status === "pronta").length; };
      const n = on.reduce((a, c) => a + conta(c), 0), mb = on.reduce((a, c) => a + (state[c.id].pendMB || 0), 0), coinvolte = on.filter((c) => conta(c) > 0);
      if (!n) { avvisoAccount(off ? "Nelle camere collegate non ci sono file da eliminare (quelle spente non sono raggiungibili)." : "Non ci sono file non trasferiti da eliminare."); return; }
      const dim = mb >= 1024 ? `${(mb / 1024).toFixed(1)} GB` : `${mb} MB`;
      if (!confirm(`Eliminare ${n} file non ancora trasferiti (${dim}) da ${coinvolte.length} camere? I file già trasferiti non vengono toccati.${off ? " Le camere non collegate restano com'erano." : ""}`)) return;
      if (!confirm(`Conferma definitiva: ${n} file verranno cancellati dai telefoni e NON si potranno recuperare. Eliminarli?`)) return;
      T(() => Xfer.active(), []).forEach((j) => Xfer.cancel(j.id));
      coinvolte.forEach((c) => command(c.id, { cmd: "clips_discard" }));
      dbg("info", "ui", `elimina non trasferiti: ${n} file da ${coinvolte.length} camere`);
      avvisoAccount(`Richiesta inviata: ${n} file in eliminazione.`);
    },
    /* menu (tre puntini) di una clip: trasferirla o eliminarla dalla camera */
    "trasferisci-clip": (p) => { const c = cameras.find((x) => ((state[x.id] && state[x.id].clips) || []).some((k) => k.id === p.id)); if (c) Xfer.richiesti(c.id, [p.id]); },
    "elimina-clip": (p) => {
      const c = cameras.find((x) => ((state[x.id] && state[x.id].clips) || []).some((k) => k.id === p.id)); if (!c) return;
      const k = state[c.id].clips.find((y) => y.id === p.id); if (k.status !== "pronta") { avvisoAccount("Questa clip è già arrivata alla regia: non va eliminata da qui."); return; }
      if (!confirm(`Eliminare «${k.file || "questa clip"}» dalla camera? Non è ancora arrivata alla regia.`) || !confirm("Conferma definitiva: non si potrà recuperare. Eliminarla?")) return;
      T(() => Xfer.active(), []).filter((j) => j.sid === p.id).forEach((j) => Xfer.cancel(j.id)); command(c.id, { cmd: "clips_discard", ids: [p.id] });
    },
    /* torcia e bilanciamento del bianco: solo per i telefoni che li dichiarano (stato `pro` della camera) */
    "torcia": (p) => command(p.id, { cmd: "pro", set: { torch: p.on === true || p.on === "si" } }),
    "torcia-tutte": (p) => { const on = p.on === true || p.on === "si"; cameras.forEach((c) => { if (state[c.id] && state[c.id].pro && state[c.id].pro.torch) command(c.id, { cmd: "pro", set: { torch: on } }); }); },
    "bianco": (p) => command(p.id, { cmd: "pro", set: p.valore === "caldo" ? { whiteBalanceMode: "manual", colorTemperature: 3200 } : p.valore === "freddo" ? { whiteBalanceMode: "manual", colorTemperature: 6500 } : { whiteBalanceMode: "continuous" } }),
    "postazione-fissa": (p) => command(p.id, { cmd: "station_cfg", on: !!p.on }),
    "rinomina-camera": (p) => { const c = camById(p.id), n = String(p.nome || "").replace(/[<>&"]/g, "").trim().slice(0, 40); if (!c || !n) return; c.name = n; c.renamed = true; saveCams(); transport.send(p.id, { cmd: "rename", name: c.name, device: c.device }); },
    "copia-codice": (p) => { try { navigator.clipboard.writeText((p && p.codice) || Session.code()); } catch { /* ok */ } },
    "conferma-nuove-camere": (p) => { Join.approve = !!p.on; store.set("gdc.approve", Join.approve); },
    "accetta-tutte": () => Object.keys(Join.pending).forEach((id) => Join.accept(id)),
    "vedi-pass": () => dbg("info", "ui", "vedi-pass: i pass a ore non sono ancora attivi"),
    // account (schermata 02): modulo docs/account.js
    "accedi": (p) => (p && p.email !== undefined ? accEsegui("accedi", p) : openAcc("accedi")),
    "crea-account": (p) => { if (p.email === undefined) return openAcc("crea"); if (!p.consenso) { ACC.errore = "Per creare l'account devi accettare privacy e termini."; return; } return accEsegui("crea", p); },
    "manda-link": (p) => { if (p.modo === "crea" && !p.consenso) { ACC.errore = "Per creare l'account devi accettare privacy e termini."; return; } return accEsegui("link", p); },
    "password-dimenticata": (p) => accEsegui("recupero", p), "reinvia-link": (p) => accEsegui("link", p),
    "accedi-google": () => { ACC.errore = "L'accesso con Google non è ancora attivo."; }, "accedi-apple": () => { ACC.errore = "L'accesso con Apple non è ancora attivo."; },
    "usa-codice-invito": (p) => usaCodiceInvito(p && p.codice), "attiva-pass": () => attivaPassAz(),
    "continua-senza-account": () => closeAcc(),
    // preset dell'account (Home e 05)
    "salva-preset": async (p) => { const r = await GDC_ACCT.savePreset(p.preset || p); dbg(r.ok ? "info" : "warn", "account", `salva-preset: ${r.ok ? "ok" : r.errore}`); },
    "elimina-preset": async (p) => { if (confirm("Eliminare questo preset?")) await GDC_ACCT.deletePreset(p.id); },
    "duplica-preset": (p) => GDC_ACCT.duplicatePreset(p.id),
  };
  /* dati dell'app -> "stato" per la schermata regia */
  /* riepilogo dei trasferimenti per il pannello a destra della regia */
  function trasfBind() {
    const tutte = T(() => clipTrasf(), []), c = tutte.filter((x) => x.vecchia !== "si"), n = (k) => c.filter((x) => x.stato === k).length, att = T(() => Xfer.active().length, 0), regis = cameras.filter((x) => state[x.id] && (state[x.id].rec || state[x.id].tl)).length;
    const js = T(() => [...Xfer.jobs.values()].filter((j) => !j.test && (j.state === "in corso" || j.state === "attesa")), []), sz = js.reduce((a, j) => a + (j.size || 0), 0), g = js.reduce((a, j) => a + (j.got || 0), 0);
    const manc = c.length - n("fatto"), compl = c.length > 0 && manc === 0 && !att;
    /* avviso alla fine dei trasferimenti: una sola volta quando passa da «mancano file» a «tutto arrivato» */
    if (trasfBind.ult > 0 && manc === 0 && compl) avvisoAccount(`Trasferimenti completati: ${c.length} ${c.length === 1 ? "file arrivato" : "file arrivati"}`);
    trasfBind.ult = compl ? 0 : manc;
    return { "trasferimenti-mancanti": String(manc), "trasferimenti-completati": compl ? "si" : "no", "trasferimenti-avviso": !c.length ? "" : compl ? "Trasferimenti completati" : manc === 1 ? "Manca 1 file da trasferire" : `Mancano ${manc} file da trasferire`, "trasferimenti-in-corso": String(att || n("in-corso")), "trasferimenti-in-coda": String(n("in-coda")), "trasferimenti-fatti": String(n("fatto")), "trasferimenti-totale": String(c.length), "trasferimenti-sulle-camere": String(n("sulla-camera")), "trasferimenti-errori": String(n("errore")), "trasferimenti-pct": String(sz ? Math.round((g / sz) * 100) : 0), "camere-in-ripresa": String(regis), "zoom-tutte-min": String(cameras.reduce((m, x) => { const z = state[x.id] && state[x.id].zoom; return z && z.native ? Math.min(m, z.min) : m; }, 1)), "torcia-tutte-disponibile": cameras.some((x) => state[x.id] && state[x.id].pro && state[x.id].pro.torch) ? "si" : "no", "torcia-tutte": cameras.some((x) => state[x.id] && state[x.id].pro && state[x.id].pro.torch && state[x.id].pro.torch.cur) ? "si" : "no" };
  }
  function statoRegia() {
    const cams = (typeof cameras !== "undefined" ? cameras : []), st = (typeof state !== "undefined" ? state : {});
    const rec = cams.filter((c) => st[c.id] && st[c.id].rec);
    return {
      bind: {
        "titolo-sessione": T(() => Session.label(), ""), "codice-sessione": T(() => Session.code(), ""), "camere-n": String(cams.length),
        account: "no", "camere-max": String(T(() => Plan.max, 8)), "tempo-sessione": rec.length ? fmt(Math.max(...rec.map((c) => Date.now() - (st[c.id].recStart || Date.now())))) : "00:00:00",
        "segni-n": String(T(() => (Marks.list ? Marks.list.length : 0), 0)),
        ...trasfBind(),
      },
      liste: {
        trasferimenti: T(() => clipTrasf().slice(-12).reverse(), []),
        camere: cams.map((c, i) => {
          const s = st[c.id] || {};
          return { id: c.id, num: c.num || i + 1, nome: T(() => camTitle(c), c.name || c.id), online: !!s.online, rec: !!s.rec,
            tempo: s.rec ? fmt(Date.now() - (s.recStart || Date.now())) : "", batteria: s.battery == null ? null : Math.round(s.battery * (s.battery <= 1 ? 100 : 1)), carica: !!s.charging,
            "spazio-min": s.space && s.space.known ? s.space.minLeft : null, qualita: s.res || "", "trasferimento-pct": T(() => xferPct(c.id), null), "comandi-telefono": c.localRec === true, modo: T(() => Mode.of(c), "video"), rallentatore: !!s.slow, zoom: String(s.zoom && s.zoom.cur ? Math.round(Number(s.zoom.cur) * 10) / 10 : 1), "zoom-min": String(s.zoom && s.zoom.native ? s.zoom.min : 1), "zoom-disponibile": !!(s.zoom && s.zoom.native), "torcia-disponibile": !!(s.pro && s.pro.torch), torcia: !!(s.pro && s.pro.torch && s.pro.torch.cur), "bianco-disponibile": !!(s.pro && s.pro.wb), "scatto-perpetuo": !!(s.ser && s.ser.on), "trasferimento-testo": s.tl && s.tl.stage === "rendering" ? `Creo il video · ${Math.round((s.tl.progress || 0) * 100)}%` : "", stato: s.online ? (s.rec || (s.tl && s.tl.stage === "shooting") ? "rec" : "pronta") : "offline" };
        }),
      },
    };
  }
  const fmt = (ms) => { const s = Math.max(0, Math.floor(ms / 1000)), p = (n) => String(n).padStart(2, "0"); return `${p(Math.floor(s / 3600))}:${p(Math.floor(s / 60) % 60)}:${p(s % 60)}`; };
  const xferPct = (id) => { const js = [...Xfer.jobs.values()].filter((j) => !j.test && j.camId === id && (j.state === "in corso" || j.state === "attesa")); if (!js.length) return null; const sz = js.reduce((a, j) => a + (j.size || 0), 0), g = js.reduce((a, j) => a + (j.got || 0), 0); return sz ? Math.min(100, Math.round(g / sz * 100)) : 0; };
  /* avviso sulla cartella (solo dove si può salvare in una cartella, cioè su computer) */
  function cartellaAvviso() {
    if (!("showDirectoryPicker" in window) || Dest.mode === "device") return "";
    if (!Dest.handle) return "Scegli la cartella dove salvare i file: senza, i trasferimenti non partono da soli.";
    if (Dest.health && !Dest.health.ok) return `La cartella «${Dest.handle.name}» non è scrivibile: ${Dest.health.msg}`;
    return "";
  }
  let avvisoCartella = "";
  function statoNuova() {
    { const a = T(() => cartellaAvviso(), ""); if (a && a !== avvisoCartella) setTimeout(() => avvisoAccount(a), 300); avvisoCartella = a; }
    const cams = cameras, pend = T(() => Object.keys(Join.pending), []);
    return {
      bind: { "cartella-avviso": T(() => cartellaAvviso(), ""), fase: store.get("gdc.pvPronta", false) === true && T(() => PubUI.live(), false) ? "pronta" : "form", ...(T(() => Session.cur.name, "") ? { "nome-sessione": Session.cur.name } : {}), "codice-sessione": T(() => Session.code(), ""), "camere-n": String(cams.length), "camere-max": String(T(() => store.get("gdc.camsExpected", Plan.max), 8)) },
      liste: {
        preset: presetListe(), /* i preset base (Studio, Sport, Esperienze, Eventi) sono nella schermata; qui solo quelli dell account */
        camere: cams.map((c, i) => ({ id: c.id, nome: T(() => camTitle(c), c.name || c.id), stato: "collegata" })).concat(pend.map((id) => ({ id, nome: T(() => Join.pending[id].m.name || id, id), stato: "in-attesa" }))),
      },
    };
  }
  /* ---- Accesso (schermata 02) a tutto schermo sopra la pagina ---- */
  const ACC = { fase: "form", scheda: "accedi", errore: "", email: "", esito: "" };
  /* codice invito: se l'utente è dentro lo riscatto subito; altrimenti lo tengo da parte e lo riscatto appena entra */
  const ESITI = { valido: "valido", "non-valido": "non-valido", scaduto: "scaduto", "gia-usato": "gia-usato", "troppi-tentativi": "troppi-tentativi" };
  const fraseFino = (r) => (r && r.fino ? ` Vale fino al ${new Date(r.fino).toLocaleString("it-IT", { day: "numeric", month: "long", hour: "2-digit", minute: "2-digit" })}.` : "");
  async function riscattaPendente() {
    const k = store.get("gdc.codicePend", ""); if (!k || !window.GDC_ACCT || !GDC_ACCT.logged) return null;
    const r = await GDC_ACCT.usaCodice(k); dbg("info", "account", `codice invito: ${r.esito}`);
    store.set("gdc.codicePend", ""); ACC.esito = ESITI[r.esito] || "";
    if (r.esito === "valido") { ACC.esito = ""; closeAcc(); setTimeout(() => alert(r.ore > 0 ? `Codice riscattato: pass di ${r.ore} ore. Lo attivi quando vuoi dalle Impostazioni${r.utilizzabile_fino ? ", entro il " + quando(r.utilizzabile_fino) : ""}.` : "Codice applicato: il tuo account ora ha i permessi del codice."), 300); return true; }
    if (!ESITI[r.esito]) ACC.errore = "Non riesco a controllare il codice adesso. Riprova.";
    return false;
  }
  /* stato del pass a ore: nessuno | da-attivare | attivo */
  const quando = (iso) => new Date(iso).toLocaleString("it-IT", { day: "numeric", month: "long", hour: "2-digit", minute: "2-digit" });
  const resto = (iso) => { const m = Math.max(0, Math.round((new Date(iso).getTime() - Date.now()) / 60000)); return m >= 60 ? `${Math.floor(m / 60)} h ${String(m % 60).padStart(2, "0")} min` : `${m} min`; };
  function passBind() {
    const q = T(() => GDC_ACCT.pass, null);
    if (!q) return { "pass-stato": "nessuno", "pass-testo": "", "pass-ore": "", "pass-mancano": "" };
    if (q.stato === "attivo") { const t = q.ore > 0 ? `Pass attivo per ${q.ore} ore · mancano ${resto(q.fino)}` : "Pass attivo"; return { "pass-stato": "attivo", "pass-testo": t, "pass-ore": String(q.ore || ""), "pass-mancano": q.ore > 0 ? resto(q.fino) : "" }; }
    const t = `Pass di ${q.ore} ore da attivare${q.utilizzabile_fino ? " · utilizzabile fino al " + quando(q.utilizzabile_fino) : ""}`;
    return { "pass-stato": "da-attivare", "pass-testo": t, "pass-ore": String(q.ore || ""), "pass-mancano": "" };
  }
  async function attivaPassAz() { if (!window.GDC_ACCT) return; const r = await GDC_ACCT.attivaPass(); dbg("info", "account", `attiva-pass: ${r.esito}`); if (r.esito === "attivato") setTimeout(() => alert(`Pass attivo per ${r.ore} ore.`), 200); else if (r.esito === "gia-attivo") alert("Hai già un pass attivo."); else if (r.esito === "nessun-pass") alert("Non c'è nessun pass da attivare."); }
  async function usaCodiceInvito(codice) {
    const k = String(codice || "").trim(); ACC.errore = ""; ACC.esito = ""; if (!k) return;
    store.set("gdc.codicePend", k);
    if (!(window.GDC_ACCT && GDC_ACCT.logged)) { ACC.errore = "Accedi o crea l'account: il codice sarà applicato appena entri."; return; }
    await riscattaPendente();
  }
  let accBox = null;
  const temaFiltro = () => { const t = store.get("gdc.pvTheme", "auto"); return t === "light" ? "chiaro" : t === "dark" ? "scuro" : "auto"; };
  function openAcc(scheda) {
    ACC.fase = "form"; ACC.errore = ""; ACC.email = ""; if (scheda) ACC.scheda = scheda;
    if (accBox) return;
    accBox = document.createElement("div"); accBox.id = "pvAcc"; accBox.style.cssText = "position:fixed;inset:0;z-index:50;background:#1C1713";
    document.body.appendChild(accBox); mount(accBox, "accesso", "ui/02-accesso.html", { tema: temaFiltro() });
  }
  function closeAcc() { if (!accBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "accesso")); accBox.remove(); accBox = null; }
  async function accEsegui(cosa, p) {
    if (!window.GDC_ACCT) { ACC.errore = "Account non disponibile."; return; }
    ACC.errore = ""; ACC.email = String(p.email || "").trim();
    const A = GDC_ACCT, r = cosa === "accedi" ? await A.signIn(p) : cosa === "crea" ? await A.signUp(p) : cosa === "link" ? await A.magic({ email: p.email, crea: p.modo === "crea" }) : await A.recover(p);
    dbg(r.ok ? "info" : "warn", "account", `${cosa}: ${r.ok ? r.fase : r.errore}`);
    if (!r.ok) { ACC.errore = r.errore; return; }
    if (r.fase === "dentro") { if ((await riscattaPendente()) === null) closeAcc(); } else ACC.fase = "link-inviato";
  }
  const nomeAcc = () => (window.GDC_ACCT && (GDC_ACCT.nome || GDC_ACCT.email.split("@")[0])) || "";
  const presetListe = () => T(() => GDC_ACCT.presets.map((x) => ({ id: x.id, nome: x.nome, info: x.info, valori: x.valori })), []);
  const statoHome = () => { const A = window.GDC_ACCT, si = !!(A && A.logged), n = nomeAcc(); return { bind: { "cartella-avviso": T(() => cartellaAvviso(), ""), account: si ? "si" : "no", "account-nome": n, "account-iniziale": (n[0] || "").toUpperCase(), "account-piano": A && A.piano === "pro" ? (A.pass && A.pass.stato === "attivo" && A.pass.ore > 0 ? `Pass attivo · mancano ${resto(A.pass.fino)}` : "Account Pro") : A && A.pass && A.pass.stato === "da-attivare" ? "Pass da attivare" : "Account gratuito", "colori-modificabili": A && A.piano === "pro" ? "si" : "no", ...passBind() }, liste: { preset: presetListe(), storico: T(() => GDC_ACCT.storico, []) } }; };
  const statoAccesso = () => ({ bind: { fase: ACC.fase, scheda: ACC.scheda, errore: ACC.errore, ...(ACC.esito ? { "codice-esito": ACC.esito } : {}), ...(ACC.fase === "link-inviato" ? { email: ACC.email } : {}) }, liste: {} });
  /* ---- Aggiungi camera (schermata 07) sopra la regia ---- */
  let addBox = null;
  function openAdd() {
    if (addBox) return;
    addBox = document.createElement("div"); addBox.id = "pvAdd"; addBox.style.cssText = "position:fixed;inset:0;z-index:45;background:transparent";
    document.body.appendChild(addBox); mount(addBox, "aggiungi", "ui/07-aggiungi-camera.html", { tema: temaFiltro() });
  }
  function closeAdd() { if (!addBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "aggiungi")); addBox.remove(); addBox = null; }
  const statoAggiungi = () => ({ bind: { "codice-sessione": T(() => Session.code(), ""), "nome-sessione": T(() => Session.label(), ""), "camere-n": String(T(() => cameras.length, 0)), "camere-max": String(T(() => Plan.max, 8)), conferma: T(() => (Join.approve ? "si" : "no"), "si"), "limite-raggiunto": T(() => (Plan.isFull() ? "si" : "no"), "no") },
    liste: { "in-attesa": T(() => Object.keys(Join.pending).map((id) => ({ id, nome: Join.pending[id].m.name || id })), []) } });
  /* ---- Dettagli camera (schermata 08) sopra la regia ---- */
  let detBox = null, detId = null;
  function openDet(id) {
    detId = id; if (detBox) return;
    detBox = document.createElement("div"); detBox.id = "pvDet"; detBox.style.cssText = "position:fixed;inset:0;z-index:45;background:transparent";
    document.body.appendChild(detBox); mount(detBox, "dettagli", "ui/08-dettagli-camera.html", { tema: temaFiltro() });
  }
  function closeDet() { if (!detBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "dettagli")); detBox.remove(); detBox = null; detId = null; }
  function statoDettagli() {
    const c = T(() => camById(detId), null), st = T(() => state[detId], null) || {};
    if (!c) return { bind: { "camera-id": detId || "", rimossa: "si" }, liste: {} };
    const t = T(() => Mode.tl(c), {}), z = st.zoom && st.zoom.cur ? Number(st.zoom.cur) : 1;
    return { bind: {
      "camera-id": detId, "torcia-disponibile": st.pro && st.pro.torch ? "si" : "no", torcia: st.pro && st.pro.torch && st.pro.torch.cur ? "si" : "no", "bianco-disponibile": st.pro && st.pro.wb ? "si" : "no", bianco: st.pro && st.pro.wb && st.pro.wb.cur === "manual" ? (Number(st.pro.wb.temp && st.pro.wb.temp.cur) >= 5000 ? "freddo" : "caldo") : "auto", "nome-camera": T(() => camTitle(c), c.name || detId), numero: String(c.num || ""), registrando: st.rec ? "si" : "no", modo: T(() => (Mode.of(c) === "timelapse" ? "timelapse" : "video"), "video"),
      intervallo: String(t.int || 5), qualita: /4K|2160/i.test(st.res || "") ? "alta" : "standard", zoom: String(Math.round(z * 2) / 2), "comandi-telefono": c.localRec === true ? "si" : "no", "postazione-fissa": st.station ? "si" : "no", standby: st.standby ? "si" : "no", rimossa: "no",
      "pro-attivo": T(() => (GDC_ACCT.piano === "pro" ? "si" : "no"), "no"), batteria: st.battery == null ? "" : `Batteria ${Math.round(st.battery * (st.battery <= 1 ? 100 : 1))}%`, spazio: st.space && st.space.known ? `Spazio per circa ${st.space.minLeft} min` : "", collegamento: st.online ? "Collegata" : "Non collegata", stato: st.rec ? "In registrazione" : st.standby ? "In pausa" : st.online ? "Pronta" : "Offline",
      "file-titolo": "", "file-nota": T(() => { const p = xferPct(detId); return p == null ? "" : `Trasferimento ${p}%`; }, "") }, liste: {} };
  }
  /* ---- File e trasferimenti (schermata 09), a pagina intera sopra la regia ---- */
  let fileBox = null;
  function openFile() {
    if (fileBox) return;
    fileBox = document.createElement("div"); fileBox.id = "pvFile"; fileBox.style.cssText = "position:fixed;inset:0;z-index:44;background:#1C1713";
    document.body.appendChild(fileBox); mount(fileBox, "file", "ui/09-file-trasferimenti.html", { tema: temaFiltro() });
  }
  function closeFile() { if (!fileBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "file")); fileBox.remove(); fileBox = null; }
  /* elenco clip con stato di trasferimento (pagina File e pannello della regia) */
  /* «già salvato»: in galleria o in cartella (anche da un salvataggio fatto a metà sessione) */
  function salvatoCampi(camId, sid) {
    const r = T(() => Xfer.salvatoDi(camId, sid), []); if (!r.length) return { salvato: "no", "salvato-dove": "", "salvato-testo": "" };
    const gal = r.some((x) => x.dove === "galleria"), cart = [...new Set(r.filter((x) => x.dove === "cartella").map((x) => x.cartella || ""))];
    const pezzi = []; if (gal) pezzi.push("in galleria"); cart.forEach((c) => pezzi.push(c ? `nella cartella “${c}”` : "in una cartella"));
    return { salvato: "si", "salvato-dove": gal && cart.length ? "entrambi" : gal ? "galleria" : "cartella", "salvato-testo": "Già salvato " + pezzi.join(" e ") };
  }
  function clipTrasf() {
    const jobs = [...Xfer.jobs.values()].filter((j) => !j.test), clip = [];
    cameras.forEach((c, i) => ((state[c.id] && state[c.id].clips) || []).filter((k) => k.id).forEach((k) => {
      const j = jobs.filter((x) => x.camId === c.id && x.sid === k.id).pop();
      const giaSalvato = T(() => Xfer.salvatoDi(c.id, k.id).length > 0, false);
      const stato = j ? ({ ok: "fatto", "in corso": "in-corso", attesa: "in-coda", interrotto: "in-pausa", errore: "errore" }[j.state] || "in-coda") : k.status === "inviata" ? (!giaSalvato && T(() => Dest.mode === "device", false) ? "da-riscaricare" : "fatto") : "sulla-camera";
      const pct = j && j.state === "in corso" && j.size ? Math.min(100, Math.round(((j.got || 0) / j.size) * 100)) : null;
      clip.push({ id: k.id, camera: String(c.num || i + 1), nome: k.file || k.id, dimensione: k.mb ? `~${k.mb} MB` : "", stato, ...(pct != null ? { pct } : {}), salvabile: j && j.state === "ok" && j.where === "memoria" && !j.saved && j.blob ? "si" : "no", selezionato: j && j.sel === false ? "no" : "si", vecchia: !j && !T(() => Xfer.diSessione(k), true) ? "si" : "no", ...salvatoCampi(c.id, k.id) });
    }));
    return clip;
  }
  function statoFile() {
    const clip = clipTrasf();
    const fatte = clip.filter((x) => x.stato === "fatto").length, mbDaFare = cameras.reduce((a, c) => a + ((state[c.id] && state[c.id].clips) || []).filter((k) => k.status === "pronta").reduce((b, k) => b + (Number(k.mb) || 0), 0), 0);
    const mode = T(() => (Xfer.hold ? "sulle-camere" : Xfer.auto ? "automatico" : "manuale"), "automatico"), h = T(() => Dest.health, null);
    return { bind: {
      "titolo-sessione": T(() => Session.label(), ""), destinazione: T(() => (Dest.mode === "device" ? "memoria" : "cartella"), "cartella"), "modo-trasferimento": mode,
      percorso: ({ auto: "automatico", direct: "diretto", relay: "relay" }[T(() => Xfer.route, "auto")] || "automatico"), "in-pausa": Xfer.paused ? "si" : "no", "cartella-problema": h && !h.ok ? "si" : "no",
      "elimina-dopo-controllo": T(() => (Xfer.delAfter ? "si" : "no"), "no"), "anteprima-durante": T(() => (Xfer.keepPrev ? "si" : "no"), "si"),
      "riepilogo-clip": `${fatte} di ${clip.length} clip trasferite`, "selezionati-n": String(T(() => Xfer.selezionati().length, 0)), "salvati-n": String(clip.filter((x) => x.salvato === "si").length), "da-trasferire-n": String(clip.filter((x) => x.stato === "sulla-camera").length), "cartelle-disponibili": T(() => (typeof FS !== "undefined" && FS ? "si" : "no"), "no"), "non-salvati-n": String(clip.filter((x) => x.stato === "da-riscaricare").length), "salvabili-n": String(T(() => Xfer.salvabili().length, 0)), "riepilogo-gb": mbDaFare ? `${(mbDaFare / 1024).toFixed(1)} GB da trasferire` : "", "cartella-percorso": T(() => (Dest.handle ? Dest.handle.name : ""), ""),
      "cartella-stato": h ? h.msg || "" : "", "memoria-stato": T(() => Xfer.memState || "", "") }, liste: { clip } };
  }
  /* ---- Nuova password (schermata 17): si apre tornando dal link di recupero ---- */
  const PW = { fase: "form", inCorso: false, errore: "" };
  let pwBox = null;
  function openPw(fase) {
    PW.fase = fase; PW.inCorso = false; PW.errore = ""; if (pwBox) return;
    pwBox = document.createElement("div"); pwBox.id = "pvPw"; pwBox.style.cssText = "position:fixed;inset:0;z-index:52;background:#1C1713";
    document.body.appendChild(pwBox); mount(pwBox, "nuovapw", "ui/17-nuova-password.html", { tema: temaFiltro() });
  }
  function closePw() { if (!pwBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "nuovapw")); pwBox.remove(); pwBox = null; }
  const statoNuovaPw = () => ({ bind: { fase: PW.fase, "in-corso": PW.inCorso ? "si" : "no", errore: PW.errore }, liste: {} });
  setInterval(() => { const r = T(() => GDC_ACCT.recupero, ""); if (r && !pwBox) openPw(r); }, 800);
  /* codice breve della sessione: la regia lo pubblica, così le camere possono entrare scrivendolo (Entra con codice) */
  let pubCanale = "", pubT = 0;
  const SBR = { u: "https://mjcnvpwjvwrucwjptgiu.supabase.co", k: "sb_publishable_yrBSyHO-zale430dzkr1qA_dhssgD5g" };
  async function pubblicaCanale() {
    if (!T(() => GDC_PUB.active() && PubUI.live(), false)) return;
    const cod = T(() => Session.code(), "").replace(/[^A-Z0-9]/g, ""), pr = T(() => pairing, null); if (cod.length !== 8 || !pr) return;
    const coll = GDC_RT.Pair.encode({ u: pr.u, k: pr.k, c: pr.c, ...(pr.p ? { p: pr.p } : {}) }, false), chiave = cod + coll.length; if (pubCanale === chiave && Date.now() - pubT < 600000) return;
    pubCanale = chiave; pubT = Date.now();
    try { await fetch(SBR.u + "/rest/v1/rpc/ciak_pubblica_canale", { method: "POST", keepalive: true, headers: { apikey: SBR.k, Authorization: "Bearer " + SBR.k, "Content-Type": "application/json" }, body: JSON.stringify({ p_codice: cod, p_collegamento: coll, p_nome: T(() => Session.label(), ""), p_ore: 24 }) }); dbg("info", "ui", `codice breve ${cod} pubblicato`); } catch { pubCanale = ""; }
  }
  setInterval(pubblicaCanale, 15000); setTimeout(pubblicaCanale, 3000);
  /* impostazioni scelte alla creazione (qualità, postazione fissa): applicate a ogni camera appena è pronta */
  const cfgOk = new Set();
  setInterval(() => {
    const c0 = store.get("gdc.sessCfg", null); if (!c0 || !T(() => GDC_PUB.active() && PubUI.live(), false)) return;
    const pro = T(() => GDC_ACCT.logged && GDC_ACCT.piano === "pro", false), res = c0.res === "4K" && !pro ? "1080p" : c0.res, bps = { "720p": 4e6, "1080p": 8e6, "4K": 20e6 }[res] || 8e6;
    cameras.forEach((c) => { const st = state[c.id]; if (!st || !st.online || !st.camReady || cfgOk.has(c.id)) return; cfgOk.add(c.id);
      if (!st.res || !String(st.res).startsWith(res)) command(c.id, { cmd: "config", res, bps });
      if (c0.stat && !st.station) command(c.id, { cmd: "station_cfg", on: true });
      dbg("info", "ui", `impostazioni di sessione applicate a ${c.id}: ${res}${c0.stat ? ", postazione fissa" : ""}`); });
  }, 2500);
  /* ---- Pagine di testo: Aiuto (18), Come funziona (19), Privacy e Termini (20) ---- */
  const TXT = { aiuto: "ui/18-aiuto.html", privacy: "ui/20-privacy-termini.html" };
  let txtBox = null;
  function openTesto(k) {
    closeTesto();
    txtBox = document.createElement("div"); txtBox.id = "pvTxt"; txtBox.style.cssText = "position:fixed;inset:0;z-index:49;background:#1C1713";
    document.body.appendChild(txtBox); mount(txtBox, "testo", TXT[k], { tema: temaFiltro() });
  }
  function closeTesto() { if (!txtBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "testo")); txtBox.remove(); txtBox = null; }
  /* ---- Le mie sessioni (schermata 14) ---- */
  const SES = { messaggio: "" };
  let sesBox = null;
  function openSes() {
    if (sesBox) return; SES.messaggio = "";
    sesBox = document.createElement("div"); sesBox.id = "pvSes"; sesBox.style.cssText = "position:fixed;inset:0;z-index:48;background:#1C1713";
    document.body.appendChild(sesBox); mount(sesBox, "sessioni", "ui/14-le-mie-sessioni.html", { tema: temaFiltro() });
    T(() => GDC_ACCT.loadSessioni(), 0);
  }
  function closeSes() { if (!sesBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "sessioni")); sesBox.remove(); sesBox = null; }
  const statoSessioni = () => ({ bind: { messaggio: SES.messaggio }, liste: { sessioni: T(() => GDC_ACCT.sessioniLista, []) } });
  /* ---- Dashboard riservata al titolare (schermata 21) ---- */
  const DASH = { riep: null, codici: [], risultati: [], dett: null, tipo: "sessione", codiceCreato: "" };
  let dashBox = null;
  async function caricaDash() {
    try { DASH.riep = await GDC_ACCT.adm.riepilogo(); } catch (e) { dbg("warn", "ui", "dashboard: " + e.message); }
    try { DASH.codici = await GDC_ACCT.adm.codici(); } catch { /* ok */ }
  }
  function openDash() {
    if (dashBox) return; DASH.codiceCreato = ""; DASH.dett = null;
    dashBox = document.createElement("div"); dashBox.id = "pvDash"; dashBox.style.cssText = "position:fixed;inset:0;z-index:49;background:#1C1713";
    document.body.appendChild(dashBox); mount(dashBox, "dashboard", "ui/21-dashboard-titolare.html", { tema: temaFiltro() }); caricaDash();
  }
  function closeDash() { if (!dashBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "dashboard")); dashBox.remove(); dashBox = null; }
  const num = (x) => (x == null ? "—" : String(x));
  function statoDash() {
    const r = DASH.riep || {}, d = DASH.dett || {}, q = (iso) => { try { return iso ? new Date(iso).toLocaleString("it-IT", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }) : "—"; } catch { return "—"; } };
    const bind = { "iscritti-totale": num(r.iscritti_totale), "iscritti-nuovi": num(r.iscritti_nuovi), "sessioni-oggi": num(r.sessioni_oggi), "camere-medie": num(r.camere_medie), "minuti-registrati": num(r.minuti_registrati), "ultimo-accesso": q(r.ultimo_accesso),
      browser: d.browser || "", "versione-app": d.versione_app || "", "stato-collegamenti": d.stato_collegamenti || "", "stato-trasferimenti": d.stato_trasferimenti || "" };
    if (DASH.codiceCreato) { DASH.codiceT = DASH.codiceT || Date.now(); if (Date.now() - DASH.codiceT > 8000) { DASH.codiceCreato = ""; DASH.codiceT = 0; } } else DASH.codiceT = 0; // il codice si vede una sola volta
    bind["codice-creato"] = DASH.codiceCreato;
    return { bind, liste: { "sessioni-giorno": r.sessioni_giorno || [], errori: r.errori || [], risultati: DASH.risultati, eventi: d.eventi || [],
      "codici-invito": (DASH.codici || []).map((c) => ({ id: c.id, per: c.per, ore: c.ore, scadenza: c.scadenza, usi: c.usi, "usi-max": c.usi_max, permessi: c.permessi && typeof c.permessi === "object" ? Object.keys(c.permessi).filter((k) => c.permessi[k]).join(", ") : String(c.permessi || ""), stato: c.stato })) } };
  }
  /* ---- Impostazioni / Profilo (schermata 15) ---- */
  let impBox = null;
  function openImp() {
    T(() => GDC_ACCT.profile(true), 0); // rilegge il piano (può essere cambiato dall'amministratore)
    if (impBox) return;
    impBox = document.createElement("div"); impBox.id = "pvImp"; impBox.style.cssText = "position:fixed;inset:0;z-index:48;background:#1C1713";
    document.body.appendChild(impBox); mount(impBox, "impostazioni", "ui/15-impostazioni.html", { tema: temaFiltro() });
  }
  function closeImp() { if (!impBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "impostazioni")); impBox.remove(); impBox = null; }
  const avvisoAccount = (t) => T(() => { let a = document.getElementById("pvAvvisoAcc"); if (!a) { a = document.createElement("div"); a.id = "pvAvvisoAcc"; a.setAttribute("role", "status"); a.style.cssText = "position:fixed;left:50%;bottom:56px;transform:translateX(-50%);z-index:70;max-width:86vw;font:13px/1.35 system-ui,sans-serif;padding:9px 14px;border-radius:14px;background:rgba(20,20,24,.92);color:#fff;text-align:center;pointer-events:none"; document.body.appendChild(a); } a.textContent = t; a.style.display = "block"; clearTimeout(avvisoAccount.t); avvisoAccount.t = setTimeout(() => { a.style.display = "none"; }, 6000); }, null);
  /* ---- pannelli semplici dell'app (Piani, Scegli preset): finché Grafica non li disegna ---- */
  function pannello(id, titolo, corpo) {
    const vecchio = document.getElementById(id); if (vecchio) vecchio.remove();
    const el = document.createElement("div"); el.id = id; el.setAttribute("role", "dialog"); el.setAttribute("aria-label", titolo);
    el.style.cssText = "position:fixed;inset:0;z-index:72;background:rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center;padding:16px;font:14px/1.45 system-ui,sans-serif";
    const box = document.createElement("div"); box.style.cssText = "background:#1C1713;color:#F3F4F6;border-radius:20px;padding:18px;max-width:440px;width:100%;max-height:86vh;overflow:auto;box-shadow:0 10px 40px rgba(0,0,0,.5)";
    const h = document.createElement("div"); h.textContent = titolo; h.style.cssText = "font-weight:700;font-size:17px;margin-bottom:10px"; box.appendChild(h);
    box.appendChild(corpo);
    const chiudi = document.createElement("button"); chiudi.textContent = "Chiudi"; chiudi.style.cssText = "margin-top:14px;width:100%;padding:11px;border-radius:12px;border:0;background:#3a3129;color:#fff;font:inherit;font-weight:600;cursor:pointer";
    chiudi.onclick = () => el.remove(); box.appendChild(chiudi); el.appendChild(box); el.addEventListener("click", (e) => { if (e.target === el) el.remove(); }); document.body.appendChild(el); return el;
  }
  const riga = (t, sub, onclick) => { const b = document.createElement(onclick ? "button" : "div"); b.style.cssText = "display:block;width:100%;text-align:left;margin:6px 0;padding:10px 12px;border-radius:12px;border:1px solid #3a3129;background:#241d17;color:#F3F4F6;font:inherit;" + (onclick ? "cursor:pointer" : ""); const a = document.createElement("div"); a.textContent = t; a.style.fontWeight = "600"; b.appendChild(a); if (sub) { const c = document.createElement("div"); c.textContent = sub; c.style.cssText = "font-size:12.5px;opacity:.75;margin-top:2px"; b.appendChild(c); } if (onclick) b.onclick = onclick; return b; };
  function vediPiani() {
    const pro = T(() => GDC_ACCT.piano === "pro", false), c = document.createElement("div");
    c.appendChild(riga(pro ? "Il tuo piano: Pro" : "Il tuo piano: Gratuito", pro ? "Hai tutte le funzioni Pro." : "Le funzioni di base sono incluse."));
    c.appendChild(riga("Gratuito", "Camere e regia, trasferimento dei file sul tuo computer o sul telefono, qualità standard (1080p)."));
    c.appendChild(riga("Pro", "Qualità alta (4K), vista personalizzata delle camere, colori dell'app personalizzati e controlli avanzati della camera."));
    c.appendChild(riga("Come avere Pro oggi", "Con un codice invito: Impostazioni › «Hai un codice invito?» (anche a ore, attivi tu il pass quando serve). I pagamenti non ci sono ancora."));
    pannello("pvPiani", "Piani", c);
  }
  function apriPreset() {
    const c = document.createElement("div"), scelto = store.get("gdc.presetNome", "") || "";
    const base = T(() => (GDC_PUB.PRESETS || []).map((x) => ({ nome: x.name, info: x.note, valori: null })), []), mio = T(() => GDC_ACCT.presets.map((x) => ({ nome: x.nome, info: x.info, valori: x.valori })), []);
    const tutti = [...base, ...mio]; if (!tutti.length) c.appendChild(riga("Nessun preset disponibile"));
    tutti.forEach((x) => c.appendChild(riga((x.nome === scelto ? "✓ " : "") + x.nome, x.info, () => { scegliPreset(x); const el = document.getElementById("pvPreset"); if (el) el.remove(); })));
    pannello("pvPreset", "Scegli preset", c);
  }
  /* applica a sessione in corso ciò che si può cambiare senza fermare nessuno: nome, modo principale, vista, qualità */
  function scegliPreset(x) {
    store.set("gdc.presetNome", x.nome || ""); const v = x.valori || {};
    const mp = { "Video": "video", "Foto": "foto", "Time-lapse": "timelapse", "Rallentatore 2×": "slowmotion" }[v.main]; if (mp) store.set("gdc.mainMode", mp);
    const vm = { "Automatico": "auto", "Singola": "single", "Scorrimento": "scroll", "Personalizzato": "free" }[v.view]; if (vm) T(() => Views.set(vm), 0);
    if (v.res === "4K" || v.res === "1080p") AZ["qualita-tutte"]({ qualita: v.res === "4K" ? "alta" : "standard" });
    dbg("info", "ui", `preset scelto in sessione: ${x.nome}`);
  }
  const SIC = { pw: { esito: "", busy: false }, em: { esito: "", busy: false }, del: { esito: "", busy: false } }; /* esiti dei cambi password/email */
  function statoImpostazioni() {
    const lg = T(() => GDC_ACCT.logged, false), pi = T(() => GDC_ACCT.piano, "nessuno");
    const nt = (k) => (store.get("gdc.notif." + k, true) ? "si" : "no");
    return { bind: { account: lg ? "si" : "no", piano: pi === "pro" ? "pro" : "gratuito", "sessione-in-corso": T(() => GDC_PUB.active() && PubUI.live(), false) ? "si" : "no",
      "notifica-trasferimenti": nt("trasferimenti"), "notifica-camera": nt("camera"), "notifica-fine": nt("fine"),
      email: T(() => GDC_ACCT.email, ""), "password-esito": SIC.pw.esito, "password-in-corso": SIC.pw.busy ? "si" : "no", "email-esito": SIC.em.esito, "elimina-esito": SIC.del.esito, "elimina-in-corso": SIC.del.busy ? "si" : "no", "email-in-corso": SIC.em.busy ? "si" : "no", "email-in-attesa": T(() => GDC_ACCT.emailInAttesa, ""), "email-cambiata": T(() => (GDC_ACCT.emailCambiata ? "si" : "no"), "no"), "nome-account": T(() => GDC_ACCT.nome, ""), "codice-assistenza": T(() => (Session.code() || ""), ""), "codice-assistenza-etichetta": "Codice assistenza", ...(ACC.esito ? { "codice-esito": ACC.esito } : {}), ...passBind() }, liste: {} };
  }
  /* ---- Fine sessione (schermata 10) ---- */
  const FIN = { passo: "chiedi", snap: null };
  let fineBox = null;
  const fmtDur = (ms) => { const m = Math.max(0, Math.round(ms / 60000)); return m >= 60 ? `${Math.floor(m / 60)} h ${m % 60} min` : `${m} min`; };
  const clipsSospese = () => { let n = 0, mb = 0; cameras.forEach((c) => ((state[c.id] && state[c.id].clips) || []).forEach((k) => { if (k.id && k.status === "pronta") { n++; mb += Number(k.mb) || 0; } })); return { n, mb }; };
  function openFine() {
    if (fineBox) return; FIN.passo = "chiedi"; FIN.snap = null;
    fineBox = document.createElement("div"); fineBox.id = "pvFine"; fineBox.style.cssText = "position:fixed;inset:0;z-index:47;background:#1C1713";
    document.body.appendChild(fineBox); mount(fineBox, "fine", "ui/10-fine-sessione.html", { tema: temaFiltro() });
  }
  function closeFine() { if (!fineBox) return; mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "fine")); fineBox.remove(); fineBox = null; }
  /* ferma le camere che registrano e termina la sessione (poi la schermata mostra «Sessione conclusa») */
  async function fineEsegui(forza) {
    const prima = FIN.passo;
    const staRegistrando = cameras.some((c) => { const st = state[c.id]; return st && (st.rec || st.tl); });
    cameras.forEach((c) => { const st = state[c.id]; if (st && (st.rec || st.tl)) T(() => Mode.stop(c.id), 0); });
    /* con file ancora sulle camere (anche appena registrati) non termino subito: aspetto i trasferimenti, poi si conferma */
    if (!forza && prima === "chiedi") {
      if (staRegistrando) await new Promise((r) => setTimeout(r, 2500));
      if (clipsSospese().n > 0) { dbg("info", "ui", "fine sessione: file ancora sulle camere, aspetto i trasferimenti", clipsSospese()); FIN.passo = "attesa"; T(() => Xfer.allCams(), 0); return; }
    }
    const sosp = clipsSospese();
    FIN.snap = { durata: fmtDur(Date.now() - (T(() => Session.cur.start, Date.now()))), camere: cameras.length, clip: cameras.reduce((a, c) => a + ((state[c.id] && state[c.id].clips) || []).filter((k) => k.id).length, 0), segni: T(() => (Marks.list ? Marks.list.length : 0), 0), sospese: sosp };
    dbg("info", "ui", "fine sessione: termino la sessione", FIN.snap);
    try { await PubUI.finish({ camere: FIN.snap.camere, durata: FIN.snap.durata, durata_min: Math.max(0, Math.round((Date.now() - T(() => Session.cur.start, Date.now())) / 60000)), clip: FIN.snap.clip, segni: FIN.snap.segni, sospese: sosp.n, sospeseMb: Math.round(sosp.mb) }); } catch (e) { dbg("error", "ui", `fine sessione: ${e.message}`); }
    FIN.passo = "fatto";
  }
  function fineHome(nuova) { try { if (nuova) store.set("gdc.pvForm", false); } catch { /* ok */ } location.reload(); }
  function statoFine() {
    const reg = cameras.filter((c) => state[c.id] && (state[c.id].rec || state[c.id].tl)).length, sosp = FIN.snap ? FIN.snap.sospese : clipsSospese(), snap = FIN.snap;
    const att = T(() => Xfer.active().length, 0);
    /* finiti i trasferimenti e niente più sulle camere: chiudo da solo (niente «Terminare adesso?» a lavoro finito) */
    if (FIN.passo === "attesa" && !att && !clipsSospese().n && !FIN.chiudo) { FIN.chiudo = true; setTimeout(() => { fineEsegui(true).finally(() => { FIN.chiudo = false; }); }, 400); }
    else if (FIN.passo === "attesa" && !att && clipsSospese().n && !FIN.chiudo) { FIN.fermoDa = FIN.fermoDa || Date.now(); if (Date.now() - FIN.fermoDa > 8000) FIN.passo = "sicuro"; } else FIN.fermoDa = 0; /* tra un file e l'altro i trasferimenti si fermano un attimo: aspetto 8 s prima di dire che sono fermi */
    const pct = (() => { const js = [...Xfer.jobs.values()].filter((j) => !j.test && (j.state === "in corso" || j.state === "attesa")); const sz = js.reduce((a, j) => a + (j.size || 0), 0), g = js.reduce((a, j) => a + (j.got || 0), 0); return sz ? Math.round((g / sz) * 100) : 0; })();
    return { bind: {
      passo: FIN.passo, situazione: reg ? "registrando" : sosp.n ? "in-sospeso" : "pulito", account: T(() => (GDC_ACCT.logged ? "si" : "no"), "no"), "trasferimento-pct": String(pct), "rimaste-sulle-camere": sosp.n ? "si" : "no",
      "titolo-sessione": T(() => Session.label(), ""), "codice-sessione": T(() => Session.code(), ""), durata: snap ? snap.durata : fmtDur(Date.now() - T(() => Session.cur.start, Date.now())),
      "camere-n": String(snap ? snap.camere : cameras.length), "clip-n": String(snap ? snap.clip : cameras.reduce((a, c) => a + ((state[c.id] && state[c.id].clips) || []).filter((k) => k.id).length, 0)),
      "segni-n": String(snap ? snap.segni : T(() => (Marks.list ? Marks.list.length : 0), 0)), "clip-sospese": sosp.n ? `${sosp.n} clip · ${sosp.mb >= 1024 ? (sosp.mb / 1024).toFixed(1) + " GB" : Math.round(sosp.mb) + " MB"}` : "", "cartella-percorso": T(() => (Dest.handle ? Dest.handle.name : ""), "") }, liste: {} };
  }
  const BUILD = { regia: statoRegia, nuova: statoNuova, home: statoHome, accesso: statoAccesso, aggiungi: statoAggiungi, dettagli: statoDettagli, file: statoFile, fine: statoFine, impostazioni: statoImpostazioni, dashboard: statoDash, nuovapw: statoNuovaPw, sessioni: statoSessioni, testo: () => ({ bind: {}, liste: {} }) };
  /* Preview: con una sessione aperta la regia è la schermata 06 di Grafica, a tutto schermo sopra la regia di sempre (che resta sotto, nascosta, e fa da motore) */
  function syncRegia() {
    const on = window.GDC_PUB && GDC_PUB.active() && typeof PubUI !== "undefined" && PubUI.live() && (location.hash === "" || location.hash === "#/");
    const want = overHome ? "home" : store.get("gdc.pvPronta", false) === true ? "nuova" : "regia";
    let box = document.getElementById("pvRegia");
    if (box && on && box.dataset.s !== want) { giveBackVideos(); mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== box.dataset.s)); box.remove(); box = null; }
    if (!on) { if (box) { giveBackVideos(); mounted.splice(0, mounted.length, ...mounted.filter((m) => m.nome !== "regia")); box.remove(); } return; }
    if (box) return;
    box = document.createElement("div"); box.id = "pvRegia"; box.dataset.s = want; box.style.cssText = "position:fixed;inset:0;z-index:35;background:#1C1713";
    document.body.appendChild(box);
    const m = mount(box, want, { nuova: "ui/05-nuova-sessione.html", home: "ui/01-home.html", regia: "ui/06-regia.html" }[want], { tema: (store.get("gdc.pvTheme", "auto") === "light" ? "chiaro" : store.get("gdc.pvTheme", "auto") === "dark" ? "scuro" : "auto") });
    dbg("info", "ui", `Preview: schermata ${want} dalla schermata di Grafica`);
  }
  setInterval(syncRegia, 700); addEventListener("hashchange", syncRegia);

  const mounted = [];
  /* etichetta della versione in basso a destra: dice quale versione dell'app e delle schermate è davvero in uso (contro la cache di Safari) */
  function verBadge(m) {
    const on = window.GDC_PUB && GDC_PUB.active(); let b = document.getElementById("pvVer");
    if (!on) { if (b) b.remove(); return; }
    if (!b) { b = document.createElement("div"); b.id = "pvVer"; b.style.cssText = "position:fixed;right:8px;bottom:8px;z-index:60;font:11px/1 system-ui,sans-serif;padding:4px 8px;border-radius:999px;background:rgba(0,0,0,.55);color:#fff;pointer-events:none"; document.body.appendChild(b); }
    const app = String(PAGE_VERSION).split(" ").pop(), sc = T(() => { const s = m && m.frame.contentDocument.querySelector('script[src*="ciak-ui"]'); return s ? (/v=(r\d+)/.exec(s.src) || [])[1] || "?" : ""; }, "");
    const bad = sc && sc !== app; b.textContent = sc ? `app ${app} · schermata ${sc}${bad ? " ⚠ vecchia: ricarica" : ""}` : `app ${app}`; b.style.background = bad ? "rgba(180,30,30,.85)" : "rgba(0,0,0,.55)";
  }

  /* Monta una schermata in un iframe dentro host. nome = "regia" | "home" | ... ; file = percorso. Restituisce l'oggetto montato. */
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
  function mount(host, nome, file, opt = {}) {
    const f = document.createElement("iframe"); f.src = file + (file.includes("?") ? "&" : "?") + "v=" + String(PAGE_VERSION).split(" ").pop() + "&tema=" + (opt.tema || "auto"); f.title = nome; f.style.cssText = "border:0;width:100%;height:100%;display:block";
    ciakInvio(f); host.appendChild(f);
    const m = { nome, frame: f, ready: false, push: () => push(m) }; mounted.push(m); return m;
  }
  /* personalizzazione a 3 colori: solo con account Pro; salvati sull'account (e nel browser) */
  const COL0 = { principale: "#2B5F9E", secondario: "#C8A96E", terziario: "#FFFFFF" };
  function bindColori() {
    const pro = T(() => GDC_ACCT.logged && GDC_ACCT.piano === "pro", false), c = pro ? T(() => GDC_ACCT.colori, null) || store.get("gdc.colori", null) || COL0 : COL0;
    return { personalizzazione: pro ? "si" : "no", "colore-principale": c.principale || COL0.principale, "colore-secondario": c.secondario || COL0.secondario, "colore-terziario": c.terziario || COL0.terziario };
  }
  function push(m) { const fn = BUILD[m.nome]; if (!fn || !m.frame.contentWindow) return; const s = fn(); m.frame.contentWindow.postMessage({ ciak: "stato", v: V, ...s, bind: { ...bindColori(), "account-iniziale": ((nomeAcc()[0] || "")).toUpperCase(),
      account: T(() => (GDC_ACCT.logged ? "si" : "no"), "no"), admin: T(() => (GDC_ACCT.admin ? "si" : "no"), "no"), piano: T(() => (GDC_ACCT.logged && GDC_ACCT.piano === "pro" ? "pro" : "gratuito"), "gratuito"),
      "modo-principale": store.get("gdc.mainMode", "video"), "qualita-tutte": (() => { const l = cameras.map((c) => /4K|2160/i.test((state[c.id] && state[c.id].res) || "") ? "alta" : "standard"); return !l.length ? "standard" : l.every((x) => x === l[0]) ? l[0] : "misto"; })(), "preset-nome": store.get("gdc.presetNome", "") || "", zoom: Number(store.get("gdc.zoomAll", 1)) || 1, "scatto-ogni": T(() => Mode.ser.int, 5), "scatto-per": T(() => Mode.ser.total, 0),
      destinazione: T(() => (Dest.mode === "device" ? "memoria" : "cartella"), "cartella"), "cartella-percorso": T(() => (Dest.handle ? Dest.handle.name : ""), ""), "cartella-stato": T(() => { const h = Dest.handle ? Dest.health : null; return h ? h.msg || "" : ""; }, ""),
      ...(s.bind || {}) } }, "*"); }
  function qr(m) {
    const d = T(() => m.frame.contentDocument, null); if (!d) return;
    d.querySelectorAll('[data-ciak-slot="qr"]').forEach((sl) => {
      const k = T(() => Join.link(), ""); if (!k) return;
      const mio = () => sl.querySelector("svg[data-ciak-qr]");
      const put = () => { sl.innerHTML = sl._qrHtml; const sv = sl.querySelector("svg"); if (sv) { sv.setAttribute("data-ciak-qr", "1"); sv.style.width = "100%"; sv.style.height = "100%"; } };
      if (sl.dataset.ciakQr !== k || !mio()) { try { if (sl.dataset.ciakQr !== k || !sl._qrHtml) { const q = qrcode(0, "L"); q.addData(k); q.make(); sl._qrHtml = q.createSvgTag({ cellSize: 4, margin: 16, scalable: true }); } put(); sl.dataset.ciakQr = k; } catch { return; } }
      /* la schermata ridisegna il segnaposto (anche un QR finto) a ogni aggiornamento: rimetto il QR vero nello stesso istante (prima che venga disegnato), così non sfarfalla */
      if (!sl._qrMO) { const opt = { childList: true, subtree: true }; sl._qrMO = new MutationObserver(() => { if (sl._qrHtml && !mio()) { sl._qrMO.disconnect(); put(); sl._qrMO.observe(sl, opt); } }); sl._qrMO.observe(sl, opt); }
    });
  }
  function slots(m) {
    if (Date.now() - (m.qrT || 0) > 700) { m.qrT = Date.now(); qr(m); } // mette i <video> dell'app nei segnaposto della schermata
    /* i <video> restano nel documento principale (l'app li trova da lì): li metto sopra la schermata, nella posizione dei segnaposto */
    const d = T(() => m.frame.contentDocument, null); if (!d) return;
    let lay = document.getElementById("pvVideo"); if (!lay) { lay = document.createElement("div"); lay.id = "pvVideo"; lay.style.cssText = "position:fixed;inset:0;z-index:36;pointer-events:none;overflow:hidden"; document.body.appendChild(lay); }
    lay.style.zIndex = detBox ? "46" : "36"; // con i Dettagli aperti il video sta sopra la finestra
    const fr = m.frame.getBoundingClientRect(), seen = seenAll;
    if (detBox && m.nome !== "dettagli") return; // dietro la finestra dei Dettagli i video della regia non si vedono
    d.querySelectorAll('[data-ciak-slot="anteprima"]').forEach((sl) => {
      const id = sl.dataset.id; if (!id) return;
      const v = lay.querySelector(`video[data-vid="${id}"]`) || document.querySelector(`video[data-vid="${id}"]`); if (!v) return; // quello già nello strato (è lui che riceve il flusso)
      if (v.parentNode !== lay) lay.appendChild(v);
      /* spostare un <video> nel documento lo mette in pausa (Safari/iPad in particolare): lo faccio ripartire */
      if (v.srcObject && v.paused && !v.hidden && Date.now() - (v.ciakPlayT || 0) > 1000) { v.ciakPlayT = Date.now(); v.muted = true; v.playsInline = true; v.setAttribute("playsinline", ""); v.play().then(() => dbg("info", "ui", `anteprima ${id}: video ripartito dopo lo spostamento`)).catch((e) => dbg("warn", "ui", `anteprima ${id}: play() ${e.name}`)); }
      seen.add(v);
      if (Date.now() - (v.ciakDiagT || 0) > 15000) { v.ciakDiagT = Date.now(); const b = v.getBoundingClientRect(); dbg("info", "ui", `diagnosi video ${id}: in pausa ${v.paused}, stato ${v.readyState}, immagine ${v.videoWidth}x${v.videoHeight}, riquadro ${Math.round(b.width)}x${Math.round(b.height)} a ${Math.round(b.left)},${Math.round(b.top)}, nascosto ${v.hidden}, riquadro schermata ${Math.round(fr.width)}x${Math.round(fr.height)}`); }
      let r = sl.getBoundingClientRect(), L = r.left, Tp = r.top, R = r.right, B = r.bottom;
      for (let a = sl.parentElement; a && a !== d.documentElement; a = a.parentElement) { const o = d.defaultView.getComputedStyle(a); if (/(auto|scroll|hidden|clip)/.test(o.overflow + o.overflowX + o.overflowY)) { const q = a.getBoundingClientRect(); L = Math.max(L, q.left); Tp = Math.max(Tp, q.top); R = Math.min(R, q.right); B = Math.min(B, q.bottom); } }
      L = Math.max(L, 0); Tp = Math.max(Tp, 0); R = Math.min(R, fr.width); B = Math.min(B, fr.height);
      const full = sl.getBoundingClientRect();
      /* una camera ha scattato una foto: lampo sulla sua anteprima (la conferma la dà il tasto Foto della schermata) */
      { const ph = T(() => Number((state[id] || {}).photos) || 0, 0); if (v.ciakPh === undefined) v.ciakPh = ph; else if (ph > v.ciakPh) { v.ciakPh = ph; segnoFoto(v); } else v.ciakPh = ph; }
      { const er = T(() => String((state[id] || {}).err || ""), ""); if (v.ciakErr === undefined) v.ciakErr = er; else if (er !== v.ciakErr) { v.ciakErr = er; if (/Scatto perpetuo fermato/.test(er)) avvisoAccount(`${T(() => (cameras.find((c) => c.id === id) || {}).name || "Camera", "Camera")}: ${er}`); } }
      { const bx = sl.parentElement; if (bx) bx.style.background = v.srcObject && !v.hidden ? "#000" : ""; } /* sotto il video via l'immagine finta della schermata: se il video segue in ritardo lo scorrimento non si vede più sotto */
      v.style.cssText = `position:fixed;left:${fr.left + full.left}px;top:${fr.top + full.top}px;width:${full.width}px;height:${full.height}px;object-fit:contain;background:#000;border-radius:inherit;clip-path:${ritaglio(d, full, L, Tp, R, B, fr)};${R <= L || B <= Tp ? "display:none;" : ""}`;
    });
  }
  /* il video sta sopra la schermata: gli lascio dei «buchi» dove la schermata disegna pannelli e barra, così restano sopra di lui */
  function ritaglio(d, full, L, Tp, R, B, fr) {
    const x1 = Math.max(0, L - full.left), y1 = Math.max(0, Tp - full.top), x2 = full.width - Math.max(0, full.right - R), y2 = full.height - Math.max(0, full.bottom - B), buchi = [];
    d.querySelectorAll('.bar, .pop, [role="dialog"]').forEach((el) => {
      const q = el.getBoundingClientRect(); if (q.width < 4 || q.height < 4) return; const cs = d.defaultView.getComputedStyle(el); if (cs.display === "none" || cs.visibility === "hidden" || cs.opacity === "0") return;
      const a = Math.max(x1, q.left - full.left), b = Math.max(y1, q.top - full.top), c = Math.min(x2, q.right - full.left), e = Math.min(y2, q.bottom - full.top);
      if (c > a && e > b) buchi.push([a, b, c, e]);
    });
    if (!buchi.length) return `inset(${y1}px ${full.width - x2}px ${full.height - y2}px ${x1}px)`;
    const p = (a, b) => `${a.toFixed(1)}px ${b.toFixed(1)}px`, pt = [p(x1, y1), p(x2, y1), p(x2, y2), p(x1, y2), p(x1, y1)];
    buchi.forEach(([a, b, c, e]) => pt.push(p(a, b), p(c, b), p(c, e), p(a, e), p(a, b), p(x1, y1)));
    return `polygon(evenodd, ${pt.join(", ")})`;
  }
  function segnoFoto(v) {
    const bb = v.getBoundingClientRect(); if (bb.width < 10) return;
    const fl = document.createElement("div"); fl.style.cssText = `position:fixed;left:${bb.left}px;top:${bb.top}px;width:${bb.width}px;height:${bb.height}px;background:#fff;opacity:.8;z-index:37;pointer-events:none;transition:opacity .45s ease-out`; document.body.appendChild(fl); requestAnimationFrame(() => { fl.style.opacity = "0"; }); setTimeout(() => fl.remove(), 550);
  }
  const seenAll = new Set();
  function giveBackVideos() { const lay = document.getElementById("pvVideo"); if (!lay) return; [...lay.children].forEach((v) => { const c = document.querySelector(`#homeGrid [data-cam="${v.dataset.vid}"]`); v.removeAttribute("style"); if (c) c.insertBefore(v, c.firstChild); }); lay.remove(); }
  function onMessage(e) {
    const d = e.data; if (!d || typeof d !== "object" || !d.ciak) return;
    const m = mounted.find((x) => x.frame.contentWindow === e.source); if (!m && !CiakBridge.loose) return;
    if (d.ciak === "pronto") { if (m) m.ready = true; T(() => { const w = m.frame.contentWindow, b = w.document.body, r = (sel) => { const e = w.document.querySelector(sel); if (!e) return null; const q = e.getBoundingClientRect(); return Math.round(q.width) + "x" + Math.round(q.height); }; dbg("info", "ui", `misure ${d.schermata}: finestra ${w.innerWidth}x${w.innerHeight} dpr ${w.devicePixelRatio} schermo ${screen.width}x${screen.height} tocco ${w.matchMedia("(pointer: coarse)").matches} vista ${w.Ciak && w.Ciak.vista} layout ${b.className || b.dataset.layout || ""} logo ${r("svg[class*=logo],.logo,[data-ciak-logo]")}`); }, null); dbg("info", "ui", `schermata ${d.schermata}: pronta, azioni ${(d.azioni || []).length}, bind ${(d.bind || []).length}, liste ${(d.liste || []).length}`); const miss = (d.azioni || []).filter((a) => !AZ[a]); if (miss.length) dbg("warn", "ui", `schermata ${d.schermata}: azioni senza funzione nell'app: ${miss.join(", ")}`); if (m) push(m); return; }
    if (d.ciak === "azione") { const fn = AZ[d.action]; dbg("info", "ui", `azione ${d.action}`, redatto(d.payload || {})); if (!fn) { if (!/^(esempio|cambia-tema|menu|logo$|apri-il-mio|chiudi-il-mio|rivedi-apertura|cambia-vista|altro-sessione|trasferimenti-pannello|menu-clip|chiedi-annulla-trasferimenti|impostazioni-sessione|modifica-titolo-apri|rinomina-apri|mostra-password|modifica-titolo|vista-|sposta-|ridimensiona|ripristina-disp|apri-preset|nuovo-preset|indietro-preset|preset-campo|personalizza|scegli-preset|scegli-modo|scegli-qualita|spunta|scegli-vista)/.test(d.action)) dbg("warn", "ui", `azione sconosciuta: ${d.action}`); return; } try { fn(d.payload || {}); } catch (x) { dbg("error", "ui", `azione ${d.action} fallita: ${x.message}`); } if (m) setTimeout(() => push(m), 150); }
  }
  window.addEventListener("message", onMessage);
  setInterval(() => { mounted.forEach((m) => { if (m.ready) push(m); }); verBadge(mounted.find((m) => m.ready)); }, 1000);
  const tick = () => { seenAll.clear(); mounted.forEach((m) => { if (m.ready) T(() => slots(m), 0); }); const lay = document.getElementById("pvVideo"); if (lay) [...lay.children].forEach((v) => { if (!seenAll.has(v)) v.style.display = "none"; }); requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  return { V, AZ, mount, push, statoRegia, fmt, mounted, ritaglio, segnoFoto, loose: false };
})();
