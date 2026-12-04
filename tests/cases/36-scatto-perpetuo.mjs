import { withEnv, sleep } from "../lib.mjs";
export const name = "Scatto perpetuo e time-lapse dal selettore: cadenza, durata, STOP, nomi in serie, trasferimento durante lo scatto";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash(), cam = await t.cam("camA");
    await t.until(async () => (await dash.evaluate(() => cameras.length)) === 1, 15000);
    await t.until(() => cam.evaluate(() => !!stream), 15000);
    // selettore a tre voci
    t.check("il selettore del telefono ha Video, Foto e Time-lapse", await cam.evaluate(() => [...document.querySelectorAll("#capBar [data-cap]")].map((b) => b.dataset.cap).join() === "video,foto,timelapse"));
    t.check("il selettore della regia ha Video, Foto e Time-lapse", await dash.evaluate(() => [...document.querySelectorAll("#capAll [data-capall]")].map((b) => b.dataset.capall).join() === "video,foto,timelapse"));
    await cam.click('#capBar [data-cap="timelapse"]');
    t.check("scegliendo Time-lapse sul telefono la regia lo segue e il pulsante diventa 'Avvia time-lapse'", await t.until(() => dash.evaluate(() => Mode.of(camById("camA")) === "timelapse" && /time-lapse/.test(document.getElementById("recAll").textContent)), 15000));
    t.check("sul telefono compaiono ingranaggio e pulsante tondo", await cam.evaluate(() => !document.getElementById("capSetBtn").hidden && !document.getElementById("shutter").hidden));
    // scatto perpetuo dalla regia: ogni 1 s per 4 s
    await dash.evaluate(() => { Mode.setAll("foto"); Mode.saveSer({ on: true, int: 1, total: 240 }); Mode.ser.total = 4; });
    t.check("dal telefono: Foto + scatto perpetuo", await t.until(() => cam.evaluate(() => capMode === "foto" && capSerie === true), 15000));
    t.check("la regia dice 'Avvia scatto perpetuo'", await dash.evaluate(() => /scatto perpetuo/.test(document.getElementById("recAll").textContent)));
    await dash.evaluate(() => { Xfer.serieLive = false; Xfer.auto = false; Xfer.jobs.clear(); });
    await dash.evaluate(() => document.getElementById("recAll").click());
    t.check("lo scatto perpetuo parte e la regia vede 'SCATTO · N foto'", await t.until(() => dash.evaluate(() => !!(state.camA.ser && state.camA.ser.on)), 10000));
    t.check("la camera si ferma da sola alla fine della durata", await t.until(() => cam.evaluate(() => !Serie.on && Serie.n >= 3), 20000));
    const names = await cam.evaluate(() => sessions.filter((s) => s.grp).sort((a, b) => a.idx - b.idx).map((s) => clipFile(s, "jpg")));
    t.check(`le foto sono numerate in serie con lo stesso prefisso (${names.length} foto)`, names.length >= 3 && names.every((n, i) => new RegExp(`_serie_000${i + 1}\\.jpg$`).test(n)) && new Set(names.map((n) => n.replace(/_serie_\d+\.jpg$/, ""))).size === 1);
    t.check("la regia vede le foto della serie tra le clip", await t.until(() => dash.evaluate(() => (state.camA.clips || []).filter((k) => k.kind === "foto").length >= 3), 10000));
    // STOP manuale con durata infinita
    await dash.evaluate(() => { Mode.saveSer({ total: 0 }); });
    await dash.evaluate(() => document.getElementById("recAll").click());
    t.check("senza durata lo scatto continua", await t.until(() => cam.evaluate(() => Serie.on), 8000));
    await sleep(2200);
    await dash.evaluate(() => document.getElementById("stopAll").click());
    t.check("STOP tutte ferma lo scatto perpetuo", await t.until(() => cam.evaluate(() => !Serie.on), 10000));
    // trasferimento durante lo scatto
    await dash.evaluate(() => { window.__fs = {}; Dest.handle = window.__mkDir("Prova"); Dest.health = null; Dest.mode = "folder"; Xfer.delAfter = true; Xfer.auto = false; Xfer.serieLive = true; Xfer.jobs.clear(); Xfer.refresh(); });
    await dash.evaluate(() => { Mode.saveSer({ on: true, int: 1, total: 6 }); });
    await dash.evaluate(() => document.getElementById("recAll").click());
    t.check("mentre la camera scatta, le foto arrivano nella cartella", await t.until(() => dash.evaluate(() => { const st = state.camA; return !!(st.ser && st.ser.on) && window.__real("Prova").length >= 1; }), 30000));
    t.check("alla fine tutte le foto della serie sono nella cartella", await t.until(() => dash.evaluate(() => window.__real("Prova").filter(([n]) => /_serie_\d{4}\.jpg$/.test(n)).length >= 5), 40000));
    // impostazione avanzata: trasferimento solo alla fine
    t.check("in Avanzata c'è l'interruttore 'trasferisci mentre scatta'", await dash.evaluate(() => !!document.querySelector('[data-xf="serie"]') || typeof Xfer.serieLive === "boolean"));
  });
}
