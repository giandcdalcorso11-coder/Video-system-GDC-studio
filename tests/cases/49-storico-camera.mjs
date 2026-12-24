import fs from "node:fs";
import path from "node:path";
import { DOCS, results, withEnv } from "../lib.mjs";
export const name = "Storico da camera sull'account: annotato dal dispositivo, inviato e letto dall'account, eliminabile (rete finta)";
const ok = (n, c, d = "") => results.push({ name: n, ok: !!c, detail: c ? "" : String(d) });
export async function run() {
  await withEnv({ approve: false }, async (t) => {
    await t.dash();
    const cam = await t.cam("camH", { name: "Campo 4" });
    t.check("la camera annota la sessione con un identificativo proprio", await t.until(() => cam.evaluate(() => { const x = JSON.parse(localStorage.getItem("gdc.camSess") || "[]")[0]; return !!x && /^[0-9a-f-]{36}$/.test(x.k); })));
    await cam.evaluate(() => tagClip("prova1"));
    t.check("le clip registrate vengono contate", await cam.evaluate(() => JSON.parse(localStorage.getItem("gdc.camSess"))[0].clip === 1));
  });
  const src = fs.readFileSync(path.join(DOCS, "account.js"), "utf8");
  const mem = {}, reqs = [], righe = [];
  const fetch = async (url, o = {}) => {
    const u = url.replace("https://mjcnvpwjvwrucwjptgiu.supabase.co", ""), b = o.body ? JSON.parse(o.body) : null; reqs.push([u, o.method, b, o.headers || {}]);
    const r = (status, j) => ({ ok: status < 400, status, json: async () => j });
    if (u.startsWith("/auth/v1/token")) return r(200, { access_token: "A", refresh_token: "R", expires_in: 3600, user: { id: "u1", email: "a@b.it" } });
    if (u.startsWith("/auth/v1/user")) return r(200, { id: "u1", email: "a@b.it" });
    if (u.startsWith("/auth/v1/logout")) return r(204, {});
    if (u.startsWith("/rest/v1/rpc/")) return r(200, false);
    if (u.startsWith("/rest/v1/ciak_profili")) return r(200, [{ user_id: "u1", nome: "", piano: "gratis" }]);
    if (u.startsWith("/rest/v1/ciak_partecipazioni")) {
      if (o.method === "POST") { b.forEach((x) => { const i = righe.findIndex((y) => y.chiave === x.chiave); if (i < 0) righe.push(x); else righe[i] = x; }); return r(201, null); }
      if (o.method === "DELETE") { const k = u.split("chiave=eq.")[1]; righe.splice(0, righe.length, ...righe.filter((y) => y.chiave !== k)); return r(204, null); }
      return r(200, righe);
    }
    return r(200, []);
  };
  const localStorage = { getItem: (k) => (k in mem ? mem[k] : null), setItem: (k, v) => { mem[k] = String(v); }, removeItem: (k) => { delete mem[k]; } };
  const win = {};
  new Function("window", "fetch", "localStorage", "location", "history", src)(win, fetch, localStorage, { hash: "", origin: "https://x.y", pathname: "/dashboard.html", search: "" }, { replaceState() {} });
  const A = win.GDC_ACCT;
  mem["gdc.camSess"] = JSON.stringify([{ c: "can1", k: "11111111-1111-4111-8111-111111111111", uid: "", t: Date.now(), nome: "Gara di prova", camera: "iPad GDC", clip: 3 }, { c: "can2", k: "22222222-2222-4222-8222-222222222222", uid: "altro-utente", t: Date.now(), nome: "Di un altro", camera: "X", clip: 1 }]);
  ok("senza accesso non compare nulla", A.sessioniLista.length === 0);
  await A.signIn({ email: "a@b.it", password: "prova-password-finta" });
  await A.loadSessioni();
  ok("con l'accesso la sessione da camera va sull'account e compare in elenco", righe.length === 1 && A.sessioniLista.some((s) => s.titolo === "Gara di prova" && s["stato-testo"] === "Come camera · iPad GDC" && s.clip === "3"), JSON.stringify(A.sessioniLista));
  ok("le annotazioni di un altro account non vengono inviate", !righe.some((x) => x.nome === "Di un altro"));
  reqs.length = 0; await A.loadSessioni();
  ok("se nulla è cambiato non si reinvia", !reqs.some((x) => /partecipazioni/.test(x[0]) && x[1] === "POST"));
  await A.eliminaSessione("cam:11111111-1111-4111-8111-111111111111");
  await A.loadSessioni();
  ok("eliminandola sparisce dall'account e non torna", righe.length === 0 && !A.sessioniLista.length, JSON.stringify(A.sessioniLista));
}
