import { withEnv } from "../lib.mjs";
export const name = "Foto: selettore Video/Foto sul telefono e in regia, scatto singolo e trasferimento del file .jpg";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash(), cam = await t.cam("camA");
    await t.until(async () => (await dash.evaluate(() => cameras.length)) === 1, 15000);
    t.check("la camera è aperta e il selettore Video/Foto è sul riquadro", await t.until(() => cam.evaluate(() => !!stream && !!document.querySelector("#capBar [data-cap=foto]")), 15000));
    t.check("di partenza è Video", await cam.evaluate(() => capMode === "video" && document.getElementById("shutter").hidden));
    await cam.click('#capBar [data-cap="foto"]');
    t.check("scegliendo Foto sul telefono compare l'otturatore", await cam.evaluate(() => capMode === "foto" && !document.getElementById("shutter").hidden));
    t.check("la regia segue il cambio: la camera passa a Foto e il pulsante diventa 'Scatta'", await t.until(() => dash.evaluate(() => Mode.of(camById("camA")) === "foto" && /Scatta/.test(document.getElementById("recAll").textContent)), 15000));
    await dash.evaluate(() => Mode.setAll("video"));
    t.check("dalla regia 'Video' riporta il telefono in Video", await t.until(() => cam.evaluate(() => capMode === "video"), 15000));
    await dash.evaluate(() => { Mode.saveSer({ on: false }); Mode.setAll("foto"); });
    t.check("dalla regia 'Foto' mette il telefono in Foto", await t.until(() => cam.evaluate(() => capMode === "foto"), 15000));
    await dash.evaluate(() => document.getElementById("recAll").click());
    t.check("'Scatta tutte' crea una foto sul telefono (JPEG)", await t.until(() => cam.evaluate(() => sessions.some((s) => s.kind === "foto" && s.mime === "image/jpeg" && s.bytes > 1000 && s.status === "pronta")), 15000));
    t.check("la regia la vede tra le clip con nome .jpg e tipo foto", await t.until(() => dash.evaluate(() => (state.camA.clips || []).some((k) => k.kind === "foto" && /_foto\d{3}\.jpg$/.test(k.file))), 15000));
    await cam.click("#shutter");
    t.check("l'otturatore sul telefono scatta una seconda foto con nome diverso", await t.until(() => cam.evaluate(() => new Set(sessions.filter((s) => s.kind === "foto").map((s) => clipFile(s, "jpg"))).size === 2), 15000));
    t.check("lo scatto non ha fermato né avviato registrazioni", await cam.evaluate(() => !recording));
    // trasferimento del file
    const clip = await dash.evaluate(() => (state.camA.clips || []).find((k) => k.kind === "foto").id);
    await dash.evaluate(() => { location.hash = "#/cam/camA"; });
    await dash.evaluate(() => { Xfer.jobs.clear(); window.__fs = {}; Dest.handle = window.__mkDir("Prova"); Dest.health = null; Dest.mode = "folder"; Xfer.delAfter = false; Xfer.auto = false; Xfer.refresh(); });
    await t.until(() => dash.evaluate((s) => !!document.querySelector(`[data-xf="go"][data-sid="${s}"]:not([disabled])`), clip), 15000);
    await dash.evaluate((s) => document.querySelector(`[data-xf="go"][data-sid="${s}"]`).click(), clip);
    t.check("il trasferimento della foto riesce e viene verificato", (await t.until(() => dash.evaluate(() => { const j = [...Xfer.jobs.values()][0]; return j && /^(ok|errore)$/.test(j.state) ? j.state : false; }), 30000)) === "ok");
    t.check("nella cartella c'è un solo file .jpg che inizia come un JPEG (FF D8)", await dash.evaluate(async () => { const f = window.__real("Prova"); if (f.length !== 1 || !/\.jpg$/.test(f[0][0])) return false; const p = f[0][1][0], u = new Uint8Array(p.arrayBuffer ? await p.arrayBuffer() : p); return u[0] === 0xFF && u[1] === 0xD8 && u.length > 1000; }));
  });
}
