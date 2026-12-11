import { withEnv, sleep } from "../lib.mjs";
export const name = "Interruttori del titolare: senza tabella l'app va avanti; con stop o blocchi la regia obbedisce";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    t.check("senza tabella degli interruttori l'app è normale (fallisce aperto)", await dash.evaluate(() => !!window.GDC_CTRL && !GDC_CTRL.blocks("sessione") && !GDC_CTRL.blocks("camera") && !document.getElementById("ctrlBar")));
    await dash.evaluate(() => { GDC_CTRL.f.block_new_cameras = true; });
    const cam = await t.cam("camA");
    t.check("con 'blocca nuove camere' una camera nuova non entra", await t.until(async () => /NON accettata/.test(await cam.evaluate(() => document.querySelector("#stat").textContent)), 20000));
    t.check("la regia non ha camere", (await dash.evaluate(() => cameras.length)) === 0);
    await dash.evaluate(() => { GDC_CTRL.f.block_new_cameras = false; GDC_CTRL.f.stop_all = true; });
    t.check("con 'stop' sono bloccati sessioni, camere e relay", await dash.evaluate(() => GDC_CTRL.blocks("sessione") && GDC_CTRL.blocks("camera") && GDC_CTRL.blocks("relay")));
    t.check("il messaggio spiega che le clip restano al sicuro", await dash.evaluate(() => /clip restano al sicuro/.test(GDC_CTRL.why())));
  });
}
