import { withEnv, sleep } from "../lib.mjs";
export const name = "Carico: molte camere insieme (GDC_N, default 8) con anteprime e REC contemporaneo";
export async function run() {
  const N = Math.max(2, Math.min(16, Number(process.env.GDC_N) || 8));
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash(`&dev=1&maxcams=${Math.max(N, 8)}`);
    const t0 = Date.now(), pages = [];
    for (let i = 1; i <= N; i++) pages.push(await t.cam("cam" + String(i).padStart(2, "0")));
    t.check(`${N} camere entrano nella regia`, await t.until(async () => (await dash.evaluate(() => cameras.length)) === N, 60000), await dash.evaluate(() => cameras.length));
    t.check(`${N} camere in linea`, await t.until(async () => (await dash.evaluate(() => cameras.filter((c) => state[c.id] && state[c.id].online).length)) === N, 60000), await dash.evaluate(() => cameras.filter((c) => state[c.id] && state[c.id].online).length));
    const tJoin = Date.now() - t0;
    await dash.evaluate(() => cameras.forEach((c) => command(c.id, { cmd: "preview_start" })));
    await sleep(8000);
    await dash.evaluate(() => cameras.forEach((c) => command(c.id, { cmd: "rec_start" })));
    t.check(`REC contemporaneo su ${N} camere`, await t.until(async () => (await dash.evaluate(() => cameras.filter((c) => state[c.id] && state[c.id].rec).length)) === N, 60000), await dash.evaluate(() => cameras.filter((c) => state[c.id] && state[c.id].rec).length));
    await sleep(15000);
    const perf = await dash.evaluate(() => ({ heapMB: performance.memory ? Math.round(performance.memory.usedJSHeapSize / 1048576) : null, rec: cameras.filter((c) => state[c.id] && state[c.id].rec).length }));
    t.check("dopo 15 s tutte registrano ancora", perf.rec === N, JSON.stringify(perf));
    await dash.evaluate(() => cameras.forEach((c) => command(c.id, { cmd: "rec_stop" })));
    t.check("STOP su tutte", await t.until(async () => (await dash.evaluate(() => cameras.filter((c) => state[c.id] && state[c.id].rec).length)) === 0, 60000));
    const errs = t.errs.length;
    console.log(`  [carico] N=${N}: ingresso e collegamento in ${Math.round(tJoin / 1000)} s, memoria della regia ${perf.heapMB ?? "n.d."} MB, errori di pagina ${errs}`);
    t.check("nessun errore di pagina", errs === 0, t.errs.slice(0, 3).join(" | "));
  });
}
