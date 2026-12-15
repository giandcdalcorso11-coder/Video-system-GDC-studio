import { withEnv, sleep } from "../lib.mjs";
export const name = "Preview: una sola immagine live per camera (il video nello strato della schermata riceve il flusso)";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const ctxInit = () => { localStorage.setItem("gdc.mode", JSON.stringify("pub")); localStorage.setItem("gdc.session", JSON.stringify({ name: "Prova", start: Date.now(), until: Date.now() + 36e5, activity: "studio", venue: "", color: "verde", pub: true })); };
    const p = await t.ctx.newPage(); await p.addInitScript(ctxInit); await p.setViewportSize({ width: 1280, height: 800 });
    await p.goto(`${t.base}/dashboard.html?mock=1&dev=1#${t.codeDash}`);
    await t.until(() => p.evaluate(() => typeof Join !== "undefined" && typeof CiakBridge !== "undefined"));
    await t.cam("camA"); await t.cam("camB");
    await t.until(async () => (await p.evaluate(() => cameras.length)) === 2, 20000);
    await sleep(9000);
    const r = await p.evaluate(() => JSON.stringify([...document.querySelectorAll("video[data-vid]")].map((v) => ({ id: v.dataset.vid, par: v.parentNode.id || v.parentNode.className, paused: v.paused, w: v.videoWidth, hidden: v.hidden, disp: getComputedStyle(v).display }))));
    t.check("un solo video per camera, in vista e con immagine", await p.evaluate(() => ["camA", "camB"].every((id) => { const l = [...document.querySelectorAll(`video[data-vid="${id}"]`)].filter((v) => getComputedStyle(v).display !== "none" && !v.hidden && v.videoWidth > 0 && !v.paused); return l.length === 1; })), r);
  });
}
