import { withEnv, sleep } from "../lib.mjs";
export const name = "Prova 60 fps: misura le tre risoluzioni, riporta il risultato e riapre la camera";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const cam = await t.cam("camA");
    await cam.evaluate(() => openCam()); await t.until(() => cam.evaluate(() => !!stream));
    const res = await cam.evaluate(() => fpsProbe());
    t.check("la prova restituisce un riassunto", typeof res === "string" && /60 fps/.test(res), res);
    const log = await cam.evaluate(() => dbgBuf.filter((x) => /FPS (720p|1080p|4K)/.test(x.m)).length);
    t.check("nel registro ci sono le tre risoluzioni", log === 3, String(log));
    t.check("il risultato è ricordato", await cam.evaluate(() => !!(store.get("gdc.fpsProbe", {}) || {})[cfg.facing]));
    t.check("la camera si riapre dopo la prova", await t.until(() => cam.evaluate(() => !!stream && stream.getVideoTracks()[0].readyState === "live"), 15000));
    await cam.evaluate(() => startRec()); await t.until(() => cam.evaluate(() => !!recording));
    const r2 = await cam.evaluate(() => fpsProbe());
    t.check("durante il REC la prova si rifiuta", /non eseguita/.test(r2), r2);
    await cam.evaluate(() => stopRec(true));
  });
}
