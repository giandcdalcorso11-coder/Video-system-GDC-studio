import { withEnv, sleep } from "../lib.mjs";
export const name = "Pagina Nuova sessione (camere previste, conferma) e riga dei parametri della camera in Avanzata";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    await dash.evaluate(() => GDC_DEV.setMode("adv"));
    await dash.evaluate(() => { location.hash = "#/nuova"; }); await t.until(() => dash.evaluate(() => !!document.getElementById("nuCreate")));
    await dash.click("#nuPers");
    t.check("Personalizza prima mostra nome, camere previste, conferma", await dash.evaluate(() => !!document.getElementById("nuName") && !!document.getElementById("nuExp") && !!document.getElementById("nuAppr")));
    const e0 = Number(await dash.evaluate(() => document.getElementById("nuExp").textContent));
    await dash.click("#nuPlus"); await dash.click("#nuPlus");
    t.check("il + aumenta le camere previste", Number(await dash.evaluate(() => document.getElementById("nuExp").textContent)) === Math.min(8, e0 + 2));
    await dash.evaluate(() => { for (let i = 0; i < 20; i++) document.getElementById("nuPlus").click(); });
    t.check("non supera il massimo del piano", Number(await dash.evaluate(() => document.getElementById("nuExp").textContent)) === 8);
    await dash.evaluate(() => { location.hash = "#/"; }); await sleep(500);
    const cam = await t.cam("camA");
    await t.until(async () => (await dash.evaluate(() => cameras.length)) === 1);
    await dash.evaluate(() => command("camA", { cmd: "rec_start" }));
    const par = () => dash.evaluate(() => { const e = document.querySelector('[data-bind="params"]'); return e && !e.hidden ? e.textContent : ""; });
    t.check("in Avanzata la camera mostra la riga dei parametri (qualità, fps, dimensione)", await t.until(async () => /Mbps/.test(await par()) && /fps/.test(await par()) && /\d+×\d+/.test(await par()), 20000), await par());
    await dash.evaluate(() => command("camA", { cmd: "rec_stop" }));
  });
}
