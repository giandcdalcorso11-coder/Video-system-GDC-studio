import { withEnv, sleep } from "../lib.mjs";
export const name = "Regia: vista Singola (una camera grande, numeri e frecce)";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    await dash.evaluate(() => Views.set("single")); await sleep(300);
    const n = await dash.evaluate(() => cameras.length);
    const vis = await dash.evaluate(() => [...document.querySelectorAll("#homeGrid .card")].filter((c) => getComputedStyle(c).display !== "none").length);
    t.check("in vista Singola è visibile una sola camera", vis === Math.min(1, n), `${vis} di ${n}`);
    if (n > 1) {
      const a = await dash.evaluate(() => Views.sel);
      await dash.click('#vwChips [data-vstep="1"]');
      t.check("la freccia › cambia camera", a !== await dash.evaluate(() => Views.sel));
    }
    await dash.evaluate(() => Views.set("auto"));
  });
}
