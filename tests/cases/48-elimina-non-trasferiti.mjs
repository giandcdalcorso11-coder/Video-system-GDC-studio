import { withEnv, sleep } from "../lib.mjs";
export const name = "File non trasferiti: eliminazione con doppia conferma (regia e camera), i trasferiti restano";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    const cam = await t.cam("camE", { name: "Campo 1" });
    await t.until(() => dash.evaluate(() => !!state.camE && state.camE.online));
    const semina = () => cam.evaluate(async () => {
      for (const [id, status] of [["p1", "pronta"], ["p2", "pronta"], ["ok1", "inviata"]]) await db.putSession({ id, start: Date.now(), end: Date.now(), dur: 1, bytes: 1048576, chunks: 1, mime: "video/mp4", status });
      await loadSessions(); publish();
    });
    const restano = () => cam.evaluate(() => sessions.map((s) => s.id).sort().join(","));
    await semina();
    t.check("la camera comunica quanti file non sono trasferiti", await t.until(() => dash.evaluate(() => state.camE && state.camE.pendN === 2)));
    let domande = 0, rispondi = () => false;
    dash.on("dialog", (d) => { domande++; rispondi(domande) ? d.accept() : d.dismiss(); });
    rispondi = (n) => n === 1;
    await dash.evaluate(() => CiakBridge.AZ["elimina-non-trasferiti"]());
    await sleep(600);
    t.check("se si annulla alla seconda conferma non si elimina nulla", domande === 2 && (await restano()) === "ok1,p1,p2", `${domande} ${await restano()}`);
    domande = 0; rispondi = () => true;
    await dash.evaluate(() => CiakBridge.AZ["elimina-non-trasferiti"]());
    t.check("con due conferme i file non trasferiti spariscono, quello trasferito resta", await t.until(async () => (await restano()) === "ok1"), await restano());
    // dalla camera: pagina «Invio file» (schermata 13) con il pulsante
    await cam.evaluate(() => { localStorage.setItem("gdc.mode", JSON.stringify("pub")); });
    await cam.reload(); await t.until(() => cam.evaluate(() => typeof CiakCam !== "undefined" && !!CiakCam.m));
    await semina(); cam.on("dialog", (d) => d.accept());
    await cam.evaluate(() => CiakCam.AZ["apri-file"]());
    const frame = () => cam.frames().find((f) => /13-invio-file/.test(f.url()));
    t.check("in «Invio file» compare il pulsante per eliminare i file non trasferiti", await t.until(async () => !!frame() && await frame().evaluate(() => !!document.querySelector('[data-ciak-action="elimina-non-trasferiti"]'))));
    await frame().click('[data-ciak-action="elimina-non-trasferiti"]');
    t.check("dal telefono: dopo due conferme restano solo i file già trasferiti", await t.until(async () => (await restano()) === "ok1"), await restano());
  });
}
