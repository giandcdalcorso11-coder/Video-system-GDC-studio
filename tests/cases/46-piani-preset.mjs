import { withEnv } from "../lib.mjs";
export const name = "Preview: «Vedi piani» e «Scegli preset» in sessione sono collegati";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    await dash.evaluate(() => { localStorage.setItem("gdc.mode", JSON.stringify("pub")); });
    t.check("le due azioni non sono più segnaposto", await dash.evaluate(() => typeof CiakBridge !== "undefined" && ["vedi-piani", "apri-preset"].every((a) => typeof CiakBridge.AZ[a] === "function" && !/non ancora|non è ancora/.test(String(CiakBridge.AZ[a])))));
    await dash.evaluate(() => CiakBridge.AZ["vedi-piani"]());
    t.check("«Vedi piani» apre il pannello con Gratuito e Pro, senza prezzi inventati", await dash.evaluate(() => { const e = document.getElementById("pvPiani"); return !!e && /Gratuito/.test(e.textContent) && /Pro/.test(e.textContent) && !/€/.test(e.textContent); }));
    await dash.evaluate(() => document.querySelector("#pvPiani button:last-child").click());
    t.check("«Chiudi» chiude il pannello", await dash.evaluate(() => !document.getElementById("pvPiani")));
    await dash.evaluate(() => CiakBridge.AZ["apri-preset"]());
    t.check("«Scegli preset» elenca i preset base", await dash.evaluate(() => { const e = document.getElementById("pvPreset"); return !!e && /Studio/.test(e.textContent) && /Sport/.test(e.textContent); }));
    await dash.evaluate(() => { [...document.querySelectorAll("#pvPreset button")].find((b) => /Sport/.test(b.textContent)).click(); });
    t.check("scegliere un preset lo imposta come preset della sessione e chiude il pannello", await dash.evaluate(() => JSON.parse(localStorage.getItem("gdc.presetNome")) === "Sport" && !document.getElementById("pvPreset")));
  });
}
