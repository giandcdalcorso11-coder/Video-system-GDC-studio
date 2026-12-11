// Riscatto di un codice invito: chiama la funzione SQL redeem_code con l'utente che fa la richiesta (anche anonimo).
import { createClient } from "npm:@supabase/supabase-js@2";
const CORS = { "Access-Control-Allow-Origin": Deno.env.get("ALLOWED_ORIGIN") ?? "https://giandcdalcorso11-coder.github.io", "Access-Control-Allow-Headers": "authorization, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: req.headers.get("Authorization") ?? "" } } });
  const { code } = await req.json().catch(() => ({ code: "" }));
  const { data, error } = await sb.rpc("redeem_code", { p_code: String(code ?? "").slice(0, 40) });
  return new Response(JSON.stringify(error ? { ok: false, why: "errore" } : data), { headers: { ...CORS, "content-type": "application/json" } });
});
