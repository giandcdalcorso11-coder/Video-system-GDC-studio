import { withEnv } from "../lib.mjs";
export const name = "Regia: il pulsante Termina sessione c'è e chiede conferma";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    t.check("pulsante Termina sessione presente", await dash.evaluate(() => !!document.getElementById("sessEnd")));
    let asked = false; dash.once("dialog", async (d) => { asked = d.type() === "confirm"; await d.dismiss(); });
    await dash.click("#sessEnd"); await new Promise((r) => setTimeout(r, 300));
    t.check("chiede conferma e, se annullo, la sessione resta", asked && await dash.evaluate(() => !!document.getElementById("sessEnd")));
  });
}
