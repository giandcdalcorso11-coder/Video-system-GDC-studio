import fs from "node:fs";
import path from "node:path";
import { DOCS, results } from "../lib.mjs";
export const name = "Account (docs/account.js): registrazione, accesso, uscita, profilo (con rete finta)";
const ok = (n, c, d = "") => results.push({ name: n, ok: !!c, detail: c ? "" : String(d) });
export async function run() {
  const src = fs.readFileSync(path.join(DOCS, "account.js"), "utf8");
  const mem = {}, reqs = [];
  const profilo = { user_id: "u1", nome: "", piano: "gratis" };
  let modo = "ok", haProfilo = false;
  const fetch = async (url, o = {}) => {
    const u = url.replace("https://mjcnvpwjvwrucwjptgiu.supabase.co", ""), b = o.body ? JSON.parse(o.body) : null; reqs.push([u, o.method || "GET", b]);
    const r = (status, j) => ({ ok: status < 400, status, json: async () => j });
    if (u.startsWith("/auth/v1/signup")) return modo === "conferma" ? r(200, { id: "u1", email: b.email }) : modo === "esiste" ? r(422, { error_code: "user_already_exists", msg: "User already registered" }) : r(200, { access_token: "A1", refresh_token: "R1", expires_in: 3600, user: { id: "u1", email: b.email } });
    if (u.startsWith("/auth/v1/token?grant_type=password")) return b.password === "giusta" ? r(200, { access_token: "A2", refresh_token: "R2", expires_in: 3600, user: { id: "u1", email: b.email } }) : r(400, { error_code: "invalid_credentials", msg: "Invalid login credentials" });
    if (u.startsWith("/auth/v1/otp") || u.startsWith("/auth/v1/recover") || u.startsWith("/auth/v1/logout")) return r(200, {});
    if (u.startsWith("/rest/v1/ciak_profili")) return r(200, haProfilo ? [profilo] : []);
    if (u.startsWith("/rest/v1/rpc/ciak_crea_profilo")) { haProfilo = true; return r(200, { ...profilo, nome: b.p_nome }); }
    return r(404, {});
  };
  const localStorage = { getItem: (k) => (k in mem ? mem[k] : null), setItem: (k, v) => { mem[k] = String(v); }, removeItem: (k) => { delete mem[k]; } };
  const loc = { hash: "", origin: "https://x.y", pathname: "/dashboard.html", search: "" };
  const win = {};
  new Function("window", "fetch", "localStorage", "location", "history", src)(win, fetch, localStorage, loc, { replaceState() {} });
  const A = win.GDC_ACCT;
  ok("senza accesso: piano 'nessuno'", !A.logged && A.piano === "nessuno");
  let r = await A.signIn({ email: "a@b.it", password: "sbagliata" });
  ok("password sbagliata: errore in italiano, nessuna sessione", !r.ok && /non corrette/.test(r.errore) && !A.logged, JSON.stringify(r));
  modo = "esiste"; r = await A.signUp({ email: "a@b.it", password: "12345678", nome: "Gian" });
  ok("registrazione con email già usata: messaggio chiaro", !r.ok && /già un account/.test(r.errore), JSON.stringify(r));
  modo = "conferma"; r = await A.signUp({ email: "a@b.it", password: "12345678" });
  ok("registrazione con conferma email: fase 'conferma', ancora fuori", r.ok && r.fase === "conferma" && !A.logged, JSON.stringify(r));
  modo = "ok"; r = await A.signUp({ email: "a@b.it", password: "12345678", nome: "Gian" });
  ok("registrazione: dentro, profilo creato con nome e piano gratis", r.ok && A.logged && A.piano === "gratis" && A.nome === "Gian" && reqs.some((q) => q[0].includes("ciak_crea_profilo") && q[2].p_nome === "Gian"), JSON.stringify(r));
  ok("la sessione è salvata", !!mem["gdc.acct"]);
  await A.signOut();
  ok("uscita: sessione cancellata", !A.logged && !mem["gdc.acct"] && A.piano === "nessuno");
  r = await A.signIn({ email: "a@b.it", password: "giusta" });
  ok("accesso con password giusta", r.ok && A.logged && A.email === "a@b.it", JSON.stringify(r));
  profilo.piano = "pro"; await A.profile(true);
  ok("piano pro letto dal profilo", A.piano === "pro");
  r = await A.magic({ email: "a@b.it", crea: true });
  ok("link via email: richiesta con create_user", r.ok && reqs.some((q) => q[0].startsWith("/auth/v1/otp") && q[2].create_user === true));
  r = await A.recover({ email: "a@b.it" });
  ok("i link nelle email tornano alla pagina dell'app (redirect_to)", reqs.filter((q) => /signup|otp|recover/.test(q[0])).every((q) => q[0].includes("redirect_to=https%3A%2F%2Fx.y%2Fdashboard.html")));
  ok("password dimenticata", r.ok && reqs.some((q) => q[0].startsWith("/auth/v1/recover")));
  ok("la chiave usata è solo quella pubblica", !/service_role|eyJ/.test(src) && /sb_publishable_/.test(src));
}
