"use strict";
/* Interruttori di emergenza del titolare (tabella app_control del Supabase dedicato).
   Legge la riga con la chiave pubblica ogni 20 s. Se la tabella non esiste, la rete cade o la risposta non è valida, l'app va avanti come sempre ("fallisce aperto").
   Mai ferma una registrazione e non tocca le clip salvate sul telefono. */
(function () {
  const F0 = { stop_all: false, block_new_sessions: false, block_new_cameras: false, relay_off: false, cloud_off: false, notice: "", reload_after: null };
  const T0 = Date.now(); let bar = null;
  const C = window.GDC_CTRL = { f: { ...F0 }, ok: false, at: 0,
    blocks(kind) { // kind: "sessione" | "camera" | "relay"
      const f = this.f; return !!(f.stop_all || (kind === "sessione" && f.block_new_sessions) || (kind === "camera" && f.block_new_cameras) || (kind === "relay" && f.relay_off));
    },
    why() { return this.f.notice || (this.f.stop_all ? "Il servizio è sospeso per un problema. Le tue clip restano al sicuro sul telefono." : ""); } };
  function paint() {
    const f = C.f, reload = f.reload_after && Date.parse(f.reload_after) > T0 && Date.now() >= Date.parse(f.reload_after) ? "Esiste una versione aggiornata: ricarica la pagina quando puoi." : "";
    const txt = [f.stop_all ? "Servizio sospeso" : "", f.notice, reload].filter(Boolean).join(" · ");
    if (!txt) { if (bar) bar.hidden = true; return; }
    if (!bar) { bar = document.createElement("div"); bar.id = "ctrlBar"; bar.setAttribute("role", "alert"); bar.style.cssText = "position:sticky;top:0;z-index:99;background:#B3261E;color:#fff;padding:8px 12px;font:600 14px/1.4 system-ui,sans-serif;text-align:center"; document.body.prepend(bar); }
    bar.hidden = false; bar.textContent = txt;
  }
  async function poll() {
    try {
      const p = typeof pairing !== "undefined" ? pairing : null; if (!p || !p.u || !p.k) return;
      const r = await fetch(`${p.u.replace(/\/$/, "")}/rest/v1/app_control?id=eq.1&select=*`, { headers: { apikey: p.k, Authorization: "Bearer " + p.k } });
      if (!r.ok) return; const rows = await r.json(); if (!Array.isArray(rows) || !rows[0]) return;
      const was = JSON.stringify(C.f); C.f = { ...F0, ...Object.fromEntries(Object.keys(F0).map((k) => [k, rows[0][k] ?? F0[k]])) }; C.ok = true; C.at = Date.now();
      if (JSON.stringify(C.f) !== was) { try { dbg("warn", "controllo", `interruttori del titolare: ${JSON.stringify(C.f)}`); } catch { /* ok */ } }
      paint();
    } catch { /* fallisce aperto */ }
  }
  setTimeout(poll, 4000); setInterval(poll, 20000);
})();
