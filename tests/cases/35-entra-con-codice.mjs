import { withEnv, sleep } from "../lib.mjs";
export const name = "Entra con codice: codice breve o collegamento, nome della camera, abbinamento (rete finta)";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const c = await t.ctx.newPage(); c.on("pageerror", (e) => t.errs.push("entra: " + e.message));
    await c.addInitScript(() => { localStorage.setItem("gdc.mode", JSON.stringify("pub")); if (!sessionStorage.getItem("g")) { sessionStorage.setItem("g", "1"); localStorage.removeItem("gdc.pair"); } });
    let esito = "ok", chiamate = 0;
    await c.route("**/rest/v1/rpc/ciak_risolvi_codice", async (r) => { chiamate++; const link = await c.evaluate(() => GDC_RT.Pair.encode({ u: "https://x.supabase.co", k: "sb_publishable_x", c: "abcdefghijklmnopqrstuv" }, false)); r.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(esito === "ok" ? { esito: "ok", collegamento: link, nome: "Partita" } : { esito }) }); });
    await c.goto(`${t.base}/camera.html?mock=1`); await t.until(() => c.evaluate(() => typeof CiakCam !== "undefined" && !!CiakCam.m));
    const st = () => c.evaluate(() => CiakCam.BUILD.entra().bind);
    t.check("parte dal passo «codice»", (await st()).fase === "codice");
    esito = "non-trovato"; await c.evaluate(() => CiakCam.AZ["entra-con-codice"]({ codice: "ZZZZ-0000" })); await sleep(300);
    t.check("codice sbagliato: esito «non-trovato» e si resta sul codice", (await st()).esito === "non-trovato" && (await st()).fase === "codice");
    esito = "conclusa"; await c.evaluate(() => CiakCam.AZ["entra-con-codice"]({ codice: "ZZZZ-0000" })); await sleep(300);
    t.check("sessione conclusa: esito «conclusa»", (await st()).esito === "conclusa");
    esito = "ok"; await c.evaluate(() => CiakCam.AZ["entra-con-nome"]({ codice: "ABCD-1234" })); await sleep(300);
    t.check("«Prima voglio dare un nome»: passo «nome» con il titolo della sessione", (await st()).fase === "nome" && (await st())["nome-sessione"] === "Partita");
    await c.evaluate(() => CiakCam.AZ["cambia-codice"]()); t.check("«cambia codice» torna al codice", (await st()).fase === "codice");
    await c.evaluate(() => CiakCam.AZ["entra-con-nome"]({ codice: "ABCD-1234" })); await sleep(300);
    await Promise.all([c.waitForEvent("load", { timeout: 15000 }).catch(() => {}), c.evaluate(() => CiakCam.AZ.collegati({ codice: "ABCD-1234", nome: "Camera Prova" }))]);
    await sleep(800);
    t.check("«Collegati»: abbinamento salvato, nome della camera e pagina ricaricata", await c.evaluate(() => { const p = JSON.parse(localStorage.getItem("gdc.pair") || "null"), cc = JSON.parse(localStorage.getItem("gdc.camCfg") || "null"); return !!p && p.c === "abcdefghijklmnopqrstuv" && cc && cc.name === "Camera Prova"; }));
    t.check("la richiesta di codice passa dal server (rete finta)", chiamate >= 4);
  });
}
