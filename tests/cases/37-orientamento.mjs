import { withEnv } from "../lib.mjs";
export const name = "Orientamento: la regia gira la scheda (verticale/orizzontale) e segnala la rotazione durante REC";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash(), cam = await t.cam("camA");
    await t.until(async () => (await dash.evaluate(() => cameras.length)) === 1, 15000);
    t.check("la camera è aperta", await t.until(() => cam.evaluate(() => !!stream), 15000));
    const setDim = (w, h) => cam.evaluate(([w, h]) => { const v = document.getElementById("vid"); Object.defineProperty(v, "videoWidth", { get: () => w, configurable: true }); Object.defineProperty(v, "videoHeight", { get: () => h, configurable: true }); publish(); }, [w, h]);
    const ratio = () => dash.evaluate(() => { const r = document.querySelector('.view[data-cam="camA"]').getBoundingClientRect(); return r.width / r.height; });
    await dash.evaluate(() => { document.body.classList.remove("adv"); Object.defineProperty(GDC_DEV, "mode", { get: () => "pub", configurable: true }); }); // le proporzioni della scheda si misurano senza gli strumenti di Avanzata
    await setDim(360, 640);
    t.check("camera in verticale: la scheda è 9:16 e non ha la classe 'land'", await t.until(() => dash.evaluate(() => !document.querySelector('.view[data-cam="camA"]').classList.contains("land") && /Verticale/.test(state.camA.orient)), 15000) && Math.abs((await ratio()) - 9 / 16) < 0.02, "ratio " + (await ratio()) + " " + (await dash.evaluate(() => document.querySelector('.view[data-cam="camA"]').className + "|" + (state.camA && state.camA.orient))));
    await setDim(640, 360);
    t.check("camera ruotata in orizzontale: la scheda diventa 16:9", await t.until(() => dash.evaluate(() => document.querySelector('.view[data-cam="camA"]').classList.contains("land") && /Orizzontale/.test(state.camA.orient)), 15000) && Math.abs((await ratio()) - 16 / 9) < 0.03, "ratio " + (await ratio()));
    await setDim(360, 640);
    t.check("e torna 9:16 quando il telefono torna in verticale", await t.until(() => dash.evaluate(() => !document.querySelector('.view[data-cam="camA"]').classList.contains("land")), 15000));
    await dash.evaluate(() => { Mode.saveSer({ on: false }); Mode.setAll("video"); });
    await dash.evaluate(() => document.getElementById("recAll").click());
    t.check("REC avviata in verticale: l'orientamento di partenza è registrato", await t.until(() => cam.evaluate(() => !!recording && recording.orient === "v" && !recording.orientLost), 15000));
    await cam.evaluate(() => { const v = document.getElementById("vid"); Object.defineProperty(v, "videoWidth", { get: () => 640, configurable: true }); Object.defineProperty(v, "videoHeight", { get: () => 360, configurable: true }); stageFit("prova rotazione"); });
    t.check("ruotando il telefono durante REC viene segnalato (telefono e regia)", await t.until(() => cam.evaluate(() => recording.orientLost === true && /ruotato/.test(lastErr)), 15000) && await t.until(() => dash.evaluate(() => state.camA.orientLost === true && /ruotata durante REC/.test(state.camA.orient)), 15000));
    await dash.evaluate(() => document.getElementById("stopAll").click());
    t.check("la registrazione si ferma normalmente", await t.until(() => cam.evaluate(() => !recording), 20000));
  });
}
