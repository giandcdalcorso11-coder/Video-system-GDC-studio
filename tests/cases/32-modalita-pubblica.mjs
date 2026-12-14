import { withEnv, sleep } from "../lib.mjs";
export const name = "Preview (test): Avanzata di partenza, Home di Grafica, scelta che resta tra le pagine, pulsante per tornare ad Avanzata";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const p = await t.ctx.newPage(); p.on("pageerror", (e) => t.errs.push("preview: " + e.message));
    await p.goto(`${t.base}/dashboard.html?mock=1`); await t.until(() => p.evaluate(() => typeof GDC_DEV !== "undefined" && typeof PubUI !== "undefined" && typeof CiakBridge !== "undefined"));
    const ev = (f, a) => p.evaluate(f, a);
    t.check("i log tecnici sono accesi di default", await ev(() => GDC_DEV.sending === true));
    t.check("si parte da Avanzata: nessuna home di Preview, nessun pulsante di ritorno", await ev(() => document.body.classList.contains("adv") && !document.getElementById("pubHome") && !document.getElementById("gdcBack")));
    t.check("le modalità sono solo Avanzata e Preview (la Base non c'è più)", await ev(() => [...document.querySelectorAll("#gdcMode [data-mode]")].map((b) => b.textContent).join("|") === "Avanzata|Preview"));
    t.check("c'è il collegamento alla camera nella barra delle modalità", await ev(() => /camera\.html$/.test(document.getElementById("gdcNav").href)));
    await p.click('#gdcMode [data-mode="pub"]');
    t.check("scegliendo Preview compare la Home di Grafica (iframe 01-home) e il pulsante '‹ Avanzata'", await t.until(() => ev(() => !!document.querySelector("#pubHome iframe") && /01-home/.test(document.querySelector("#pubHome iframe").src) && !!document.getElementById("gdcBack")), 10000));
    t.check("il corpo è in modalità pub e senza strumenti da sviluppatore", await ev(() => document.body.classList.contains("pub") && !document.body.classList.contains("adv")));
    t.check("la scelta di Preview resta salvata (per regia e camera)", await ev(() => JSON.parse(localStorage.getItem("gdc.mode")) === "pub"));
    t.check("dalla Home si aprono e si chiudono Impostazioni, Aiuto e Accesso con 'indietro'", await (async () => { const out = []; for (const [a, id] of [["impostazioni", "pvImp"], ["aiuto", "pvTxt"], ["accedi", "pvAcc"]]) { await ev((a) => CiakBridge.AZ[a]({}), a); await sleep(250); const o = await ev((id) => !!document.getElementById(id), id); await ev(() => CiakBridge.AZ.indietro()); await sleep(250); out.push(o && !(await ev((id) => !!document.getElementById(id), id))); } return out.every(Boolean); })());
    await Promise.all([p.waitForEvent("load", { timeout: 20000 }).catch(() => {}), ev(() => CiakBridge.AZ["scegli-regia"]())]);
    t.check("'Regia' apre il modulo Nuova sessione (iframe 05) e 'indietro' torna alla Home", await t.until(() => ev(() => !!document.querySelector("#pubHome iframe") && /05-nuova-sessione/.test(document.querySelector("#pubHome iframe").src)), 15000) && await (async () => { await ev(() => CiakBridge.AZ.indietro()); return t.until(() => ev(() => /01-home/.test((document.querySelector("#pubHome iframe") || {}).src || "")), 8000); })());
    await Promise.all([p.waitForNavigation({ timeout: 20000 }).catch(() => {}), p.click("#gdcBack")]);
    await sleep(500);
    t.check("'‹ Avanzata' riporta ad Avanzata", await t.until(() => ev(() => document.body.classList.contains("adv") && !document.getElementById("gdcBack") && !document.getElementById("pubHome")), 10000));
    // camera: la scelta di Preview resta anche cambiando pagina
    await p.evaluate(() => GDC_DEV.setMode("pub"));
    await p.evaluate(() => localStorage.removeItem("gdc.pair")); // regia e camera condividono il browser: la camera deve partire senza abbinamento
    { const c = await t.ctx.newPage(); c.on("pageerror", (e) => t.errs.push("preview camera: " + e.message));
      await c.goto(`${t.base}/camera.html?mock=1`); await t.until(() => c.evaluate(() => typeof PubCam !== "undefined" && typeof pairing !== "undefined"));
      t.check("la camera senza abbinamento resta in Preview e mostra 'Entra in una sessione' con il ritorno ad Avanzata", await t.until(() => c.evaluate(() => document.body.classList.contains("pub") && !!document.getElementById("pubHome") && /Entra in una sessione/.test(document.getElementById("pubHome").textContent) && !!document.getElementById("gdcBack")), 8000));
      await c.click("#pubCode");
      t.check("'Non riesco a inquadrare il QR' mostra il campo per incollare il codice", await c.evaluate(() => !document.getElementById("pubHome") && !document.getElementById("pairBox").hidden));
      await c.close(); }
  });
}
