import { withEnv, sleep } from "../lib.mjs";
export const name = "Limite di camere della sessione: oltre il massimo la regia rifiuta e la camera lo dice";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash("&dev=1&maxcams=3");
    const cams = () => dash.evaluate(() => cameras.map((c) => c.id).join(","));
    const regia = (p) => p.evaluate(() => document.querySelector("#stat").textContent);
    const ids = ["camA", "camB", "camC"], pages = [];
    for (const id of ids) pages.push(await t.cam(id));
    t.check("le prime 3 camere entrano", await t.until(async () => (await cams()).split(",").filter(Boolean).length === 3, 30000), await cams());
    const c4 = await t.cam("camD");
    t.check("la quarta camera non entra", await t.until(async () => /NON accettata/.test(await regia(c4)), 20000), await regia(c4));
    t.check("il messaggio spiega il numero massimo", /numero massimo di camere \(3\)/.test(await regia(c4)), await regia(c4));
    t.check("l'elenco resta a 3 camere", (await cams()).split(",").length === 3, await cams());
    t.check("il rifiuto è nel registro della regia", await dash.evaluate(() => typeof dbgBuf !== "undefined" ? dbgBuf.some((x) => /limite camere/.test(x.m || "")) : true));
    // una camera già in elenco può rientrare anche a sessione piena
    await pages[0].reload(); await sleep(4000);
    t.check("una camera già in elenco rientra anche con la sessione piena", await t.until(async () => /accettata/.test(await regia(pages[0])), 20000), await regia(pages[0]));
  });
}
