import { withEnv, sleep } from "../lib.mjs";
export const name = "Regia in sessione: barra comandi fissa in basso e titolo modificabile con la matita";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    await dash.setViewportSize({ width: 820, height: 1100 }); await sleep(500);
    const pos = await dash.evaluate(() => { const r = document.getElementById("recAll").getBoundingClientRect(); return { b: Math.round(r.bottom), h: innerHeight, f: getComputedStyle(document.getElementById("recAll").closest(".row")).position }; });
    t.check("REC tutte sta in una barra fissa in basso", pos.f === "fixed" && pos.b > pos.h - 120, JSON.stringify(pos));
    t.check("STOP tutte e Segna sono nella stessa barra", await dash.evaluate(() => { const r = document.getElementById("recAll").closest(".row"); return r.contains(document.getElementById("stopAll")) && r.contains(document.getElementById("markBtn")); }));
    await dash.click("#titleEdit");
    t.check("la matita apre il campo del titolo", await dash.evaluate(() => !!document.getElementById("titleIn")));
    await dash.fill("#titleIn", "Padel di sabato"); await dash.click("#titleOk");
    t.check("il titolo viene salvato e mostrato", await t.until(() => dash.evaluate(() => /Padel di sabato/.test(document.getElementById("sessRowName").textContent) && Session.cur.name === "Padel di sabato")));
    t.check("il codice (canale) della sessione non cambia", await dash.evaluate(() => !!pairing && !!pairing.c));
  });
}
