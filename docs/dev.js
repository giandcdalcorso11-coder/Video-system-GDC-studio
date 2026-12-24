/* Modalità Base / Avanzata / Preview (già "Pubblica") + invio dei log a Supabase (tabella gdc_dev_logs, sola scrittura).
   Avanzata: impostazioni complete, test e registri (la usiamo noi per lo sviluppo).
   Pubblica (test): il percorso che vedrebbe un cliente (home, creazione della sessione, ingresso delle camere), senza strumenti da sviluppatore.
   In questa fase di prove i log tecnici sono accesi di default in tutte le modalità; chi vuole li spegne con l'interruttore (visibile in Avanzata). */
(function () {
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage non disponibile */ } },
  };
  const hide = (s) => String(s)
    .replace(/gdc1\.[A-Za-z0-9_~-]{10,}/g, "gdc1.…")
    .replace(/eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}/g, "jwt…")
    .replace(/sb_(publishable|secret)_[A-Za-z0-9_-]+/g, "chiave…")
    .replace(/("(?:password|pass|token|secret)[A-Za-z_]*"\s*:\s*)"[^"]*"/gi, '$1"***"')
    .replace(/\b([A-Za-z0-9])[A-Za-z0-9._%+-]*@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b/g, "$1***@$2");  /* indirizzi email: resta la prima lettera e il dominio */
  const pad = (n) => String(n).padStart(2, "0");
  const d0 = new Date();
  const SESS = `${String(d0.getFullYear()).slice(2)}${pad(d0.getMonth() + 1)}${pad(d0.getDate())}-${pad(d0.getHours())}${pad(d0.getMinutes())}-${Math.random().toString(36).slice(2, 6)}`;

  const forced = new URLSearchParams(location.search).get("dev") === "1"; // link di prova: invia i log tecnici anche in modalità Base
  const pubLive = (() => { try { const x = JSON.parse(localStorage.getItem("gdc.session") || "null"); const keep = localStorage.getItem("gdc.pubHome") === "1"; localStorage.removeItem("gdc.pubHome"); return keep || !!(x && x.pub && localStorage.getItem("gdc.pair")); } catch { return false; } })();
  let cfg = null, mode = store.get("gdc.mode", "adv") === "pub" ? "pub" : "adv"; // niente più modalità Base: si parte da Avanzata e la scelta di Preview resta anche cambiando pagina (regia, camera)
  let sending = store.get("gdc.devsend", true) !== false || forced; // la Pubblica riparte solo con una sessione pubblica aperta: altrimenti si apre dal selettore
  const live = () => sending;
  const queue = []; let seq = 0, timer = 0, sent = 0, failed = 0, lastErr = "", backoff = 0, busy = false, started = false;
  const QMAX = 3000;

  function css() {
    if (document.getElementById("gdcDevCss")) return;
    const s = document.createElement("style"); s.id = "gdcDevCss";
    s.textContent = `body:not(.adv) .adv-only{display:none !important}
body:not(.pub) .pub-only{display:none !important}
body.pub .nopub{display:none !important}
#gdcMode{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:6px 0}
#gdcMode .seg{display:inline-flex;gap:3px;background:var(--panel-2,#222);padding:3px;border-radius:10px;border:1px solid var(--line,#444)}
#gdcMode .seg button{border:0;background:transparent;min-height:32px;padding:5px 12px;border-radius:8px;color:var(--muted,#999);font-weight:600;margin:0;font:inherit}
#gdcMode .seg button[aria-pressed="true"]{background:var(--panel,#111);color:var(--text,#eee);box-shadow:0 1px 2px rgba(0,0,0,.2)}
#gdcMode label{display:none;align-items:center;gap:6px;margin:0;font-size:12px;color:var(--muted,#999)}
body.adv #gdcMode label{display:inline-flex}
#gdcMode input{width:auto;min-height:0;margin:0}
#gdcMode .st{font-size:12px;color:var(--muted,#999)}`;
    document.head.appendChild(s);
  }

  function apply() {
    document.body.classList.toggle("adv", mode === "adv"); document.body.classList.toggle("pub", mode === "pub");
    document.querySelectorAll("#gdcMode [data-mode]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.mode === mode)));
    const cb = document.getElementById("gdcSend"); if (cb) cb.checked = sending;
    backBtn(); status(); try { document.dispatchEvent(new CustomEvent("gdcmode", { detail: mode })); } catch { /* ok */ }
  }
  /* in Preview c'è sempre, fuori dalle pagine (in basso a sinistra), il pulsante per tornare ad Avanzata: nessuna schermata è un vicolo cieco */
  function backBtn() {
    let b = document.getElementById("gdcBack");
    if (mode !== "pub") { if (b) b.remove(); return; }
    if (b) return;
    b = document.createElement("button"); b.id = "gdcBack"; b.type = "button"; b.textContent = "‹ Avanzata"; b.title = "Torna alla modalità Avanzata";
    b.style.cssText = "position:fixed;left:8px;bottom:8px;z-index:2147483000;font:600 12px/1 system-ui,sans-serif;padding:8px 12px;border-radius:999px;border:1px solid rgba(255,255,255,.35);background:rgba(20,20,20,.78);color:#fff;opacity:.85;cursor:pointer;min-height:32px";
    b.onclick = () => { setMode("adv"); location.reload(); };
    document.body.appendChild(b);
  }
  function status() {
    const el = document.getElementById("gdcSendSt"); if (!el) return;
    if (mode !== "adv") { el.textContent = ""; return; }
    if (!cfg || !cfg.url) { el.textContent = sending ? "invio non disponibile (nessun abbinamento)" : ""; return; }
    el.textContent = sending ? `log inviati: ${sent}${queue.length ? " · in coda " + queue.length : ""}${failed ? " · errori " + failed : ""}${lastErr ? " (" + lastErr + ")" : ""}` : "";
  }

  function mount(host) {
    css();
    const box = document.createElement("div"); box.id = "gdcMode";
    box.innerHTML = `<span class="seg" role="group" aria-label="Modalità"><button data-mode="adv" aria-pressed="false">Avanzata</button><button data-mode="pub" aria-pressed="false">Preview</button></span>
<a id="gdcNav" style="font-size:12px;margin-left:8px"></a><label><input type="checkbox" id="gdcSend"> Invia i log a Claude</label><span class="st" id="gdcSendSt"></span><span class="st adv-only" id="gdcVer"></span>`;
    host.appendChild(box);
    { const n = document.createElement("div"); n.className = "st pub-only"; n.style.margin = "4px 0 8px"; n.textContent = "Prova: vengono inviati dati tecnici sul funzionamento (modello, browser, rete, errori). Nessuna foto, video o audio."; host.appendChild(n); }
    if (forced) { const n = document.createElement("div"); n.className = "st"; n.style.margin = "4px 0 8px"; n.textContent = "Modalità prova: vengono inviati log tecnici (modello, browser, rete, funzioni disponibili). Nessuna foto, video o audio."; host.appendChild(n); }
    { const a = box.querySelector("#gdcNav"), cam = /camera\.html$/.test(location.pathname); a.href = cam ? "dashboard.html" : "camera.html"; a.textContent = cam ? "Vai alla regia ›" : "Vai alla camera ›"; }
    box.addEventListener("click", (e) => { const b = e.target.closest("[data-mode]"); if (b) setMode(b.dataset.mode); });
    box.querySelector("#gdcSend").addEventListener("change", (e) => setSending(e.target.checked));
    box.querySelector("#gdcVer").textContent = cfg && cfg.ver ? cfg.ver : "";
    apply();
  }

  function setMode(m) {
    mode = m === "pub" ? "pub" : "adv"; store.set("gdc.mode", mode); apply();
    if (cfg && cfg.log) cfg.log("info", `modalità: ${mode === "adv" ? "avanzata" : "preview"}`);
    schedule();
  }
  function setSending(on) {
    sending = !!on; store.set("gdc.devsend", sending);
    if (cfg && cfg.log) cfg.log("info", `invio log a Claude: ${sending ? "attivo" : "spento"} (sessione ${SESS})`);
    if (sending && cfg && cfg.backlog) { try { cfg.backlog().forEach((x) => enqueue(x.t, x.l, x.m)); } catch { /* ok */ } }
    apply(); schedule();
  }

  function enqueue(t, lv, msg) {
    queue.push({ sess: SESS, n: ++seq, role: cfg.role, dev: String(cfg.dev()).slice(0, 60), ver: cfg.ver, t_ms: Math.round(t), lv: String(lv).slice(0, 10), msg: hide(msg).slice(0, 4000) });
    if (queue.length > QMAX) queue.splice(0, queue.length - QMAX);
  }
  function push(t, lv, msg) {
    if (!cfg || !live() || !cfg.url) return;
    enqueue(t, lv, msg); schedule();
  }
  function schedule() { if (!timer && queue.length && live()) timer = setTimeout(() => { timer = 0; flush(); }, 3000 + backoff); }

  async function flush(final) {
    if (busy || !cfg || !cfg.url || !queue.length || !live()) return;
    busy = true; const batch = queue.splice(0, 100);
    try {
      const r = await fetch(cfg.url.replace(/\/$/, "") + "/rest/v1/gdc_dev_logs", {
        method: "POST", keepalive: !!final && JSON.stringify(batch).length < 60000,
        headers: { apikey: cfg.key, Authorization: "Bearer " + cfg.key, "Content-Type": "application/json", Prefer: "return=minimal" },
        body: JSON.stringify(batch),
      });
      if (!r.ok) throw new Error("HTTP " + r.status);
      sent += batch.length; backoff = 0; lastErr = "";
    } catch (e) {
      failed++; lastErr = String(e.message || e).slice(0, 40); backoff = Math.min(30000, (backoff || 2000) * 2);
      queue.unshift(...batch); if (queue.length > QMAX) queue.splice(0, queue.length - QMAX);
    } finally { busy = false; status(); schedule(); }
  }

  /* cfg: { role, dev: () => id, ver, pairing, log(level,msg), backlog(): [{t,l,m}], host: elemento dove mettere l'interruttore } */
  function init(c) {
    if (started) return; started = true;
    cfg = { role: c.role, dev: c.dev, ver: c.ver, log: c.log, backlog: c.backlog, url: c.pairing ? c.pairing.u : (c.role === "camera" ? "https://mjcnvpwjvwrucwjptgiu.supabase.co" : ""), key: c.pairing ? c.pairing.k : (c.role === "camera" ? "sb_publishable_yrBSyHO-zale430dzkr1qA_dhssgD5g" : "") };
    const go = () => { if (c.host) mount(c.host); else apply(); };
    if (document.body) go(); else document.addEventListener("DOMContentLoaded", go);
    if (live() && cfg.backlog) { try { cfg.backlog().forEach((x) => enqueue(x.t, x.l, x.m)); } catch { /* ok */ } schedule(); }
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") flush(true); });
    addEventListener("pagehide", () => flush(true));
    setInterval(status, 2000);
  }

  window.GDC_DEV = { init, push, setMode, get mode() { return mode; }, get sending() { return sending; }, session: SESS, flush: () => flush(false) };
})();
