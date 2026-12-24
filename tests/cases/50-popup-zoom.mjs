import { withEnv } from "../lib.mjs";
export const name = "Regia Preview: ritaglio delle anteprime sotto i pannelli, zoom 0,5, lampo della foto";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    const r = await dash.evaluate(() => {
      const d = document.implementation.createHTMLDocument(""); Object.defineProperty(d, "defaultView", { value: { getComputedStyle: () => ({ display: "block", visibility: "visible", opacity: "1" }) } });
      const full = { left: 100, top: 100, right: 500, bottom: 400, width: 400, height: 300 };
      const senza = CiakBridge.ritaglio(d, full, 100, 100, 500, 400, { width: 1000, height: 800 });
      const p = d.createElement("div"); p.className = "pop"; p.getBoundingClientRect = () => ({ left: 150, top: 150, right: 250, bottom: 220, width: 100, height: 70 }); d.body.appendChild(p);
      const con = CiakBridge.ritaglio(d, full, 100, 100, 500, 400, { width: 1000, height: 800 });
      return { senza, con };
    });
    t.check("senza pannelli il video è ritagliato solo dai bordi", r.senza === "inset(0px 0px 0px 0px)", r.senza);
    t.check("con un pannello sopra il video ha un buco delle sue misure", /^polygon\(evenodd/.test(r.con) && /50\.0px 50\.0px, 150\.0px 50\.0px, 150\.0px 120\.0px, 50\.0px 120\.0px/.test(r.con), r.con);
    t.check("lo zoom accetta 0,5", await dash.evaluate(() => { CiakBridge.AZ["zoom-tutte"]({ valore: 0.5 }); return JSON.parse(localStorage.getItem("gdc.zoomAll")) === 0.5; }));
    await dash.evaluate(() => { const v = document.createElement("div"); v.style.cssText = "position:fixed;left:20px;top:20px;width:200px;height:120px"; document.body.appendChild(v); CiakBridge.segnoFoto(v); });
    t.check("la foto fa un lampo sul riquadro, senza avvisi o pillole", await dash.evaluate(() => { const c = [...document.body.children]; return c.some((e) => /rgb\(255, 255, 255\)/.test(e.style.background)) && !c.some((e) => e.textContent === "Foto ✓"); }));
  });
}
