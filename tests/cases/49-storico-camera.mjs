import { withEnv } from "../lib.mjs";
export const name = "Storico: le sessioni fatte come camera compaiono in «Le mie sessioni» e si possono eliminare";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    const cam = await t.cam("camH", { name: "Campo 4" });
    t.check("la camera registra la sessione a cui partecipa", await t.until(() => cam.evaluate(() => (JSON.parse(localStorage.getItem("gdc.camSess") || "[]")[0] || {}).c === pairing.c)));
    await cam.evaluate(() => tagClip("prova1"));
    t.check("le clip registrate vengono contate", await cam.evaluate(() => JSON.parse(localStorage.getItem("gdc.camSess"))[0].clip === 1));
    await dash.evaluate(() => { localStorage.setItem("gdc.camSess", JSON.stringify([{ c: "canale-di-prova", t: Date.now(), nome: "Gara di prova", camera: "iPad GDC", clip: 3 }])); });
    await dash.evaluate(() => CiakBridge.AZ["apri-sessione"]());
    const fr = () => dash.frames().find((f) => /14-le-mie-sessioni/.test(f.url()));
    t.check("«Le mie sessioni» mostra la sessione fatta come camera", await t.until(async () => !!fr() && /Gara di prova/.test(await fr().evaluate(() => document.body.innerText))), fr() ? await fr().evaluate(() => document.body.innerText.slice(0, 300)) : "nessun frame");
    dash.on("dialog", (d) => d.accept());
    await dash.evaluate(() => CiakBridge.AZ["elimina-sessione"]({ id: "cam:canale-di-prova" }));
    t.check("si può eliminare dallo storico", await dash.evaluate(() => JSON.parse(localStorage.getItem("gdc.camSess")).length === 0));
  });
}
