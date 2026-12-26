import { withEnv, sleep } from "../lib.mjs";
export const name = "Trasferimenti: «Annulla» salta i file in attesa senza bloccare i successivi; la camera chiede un trasferimento";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    const cam = await t.cam("camF", { name: "Campo 1" });
    await t.until(() => dash.evaluate(() => !!state.camF && state.camF.online));
    await dash.evaluate(() => { Xfer.auto = false; store.set("gdc.xauto", false); Dest.mode = "device"; });
    await cam.evaluate(async () => { await db.putSession({ id: "a1", start: Date.now(), end: Date.now(), dur: 1, bytes: 1000, chunks: 1, mime: "video/mp4", status: "pronta" }); await loadSessions(); publish(); });
    await t.until(() => dash.evaluate(() => (state.camF.clips || []).some((k) => k.id === "a1")));
    await dash.evaluate(() => { (state.camF.clips || []).forEach((k) => { k.sc = pairing.c; }); CiakBridge.AZ["annulla-trasferimenti"](); });
    t.check("annulla non lascia il blocco «i file restano sulle camere»", await dash.evaluate(() => Xfer.hold === false && JSON.parse(localStorage.getItem("gdc.xhold") || "false") === false));
    t.check("la clip in attesa viene saltata (le altre no)", await dash.evaluate(() => Xfer.saltata("camF", "a1") === true && Xfer.saltata("camF", "a2") === false));
    await dash.evaluate(() => Xfer.avviaOra()); await sleep(300);
    t.check("«Avvia trasferimenti» riprende anche quelle saltate", await dash.evaluate(() => Xfer.saltata("camF", "a1") === false));
  });
}
