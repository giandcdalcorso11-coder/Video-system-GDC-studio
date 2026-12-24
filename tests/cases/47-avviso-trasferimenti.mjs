import { withEnv } from "../lib.mjs";
export const name = "Regia: avviso dei trasferimenti («completati» / «mancano N») nello stato per la schermata";
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    const dash = await t.dash();
    const b = await dash.evaluate(() => CiakBridge.statoRegia().bind);
    t.check("lo stato espone mancanti, completati e avviso", ["trasferimenti-mancanti", "trasferimenti-completati", "trasferimenti-avviso"].every((k) => k in b), JSON.stringify(Object.keys(b).filter((k) => /trasf/.test(k))));
    t.check("senza clip: nessun avviso e «completati» = no", b["trasferimenti-avviso"] === "" && b["trasferimenti-completati"] === "no" && b["trasferimenti-mancanti"] === "0", JSON.stringify(b["trasferimenti-avviso"]));
  });
}
