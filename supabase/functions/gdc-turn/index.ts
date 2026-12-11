// Credenziali a scadenza breve per il relay Cloudflare.
// Difese (nessun costo): interruttore relay_off/stop_all; al massimo 12 richieste all'ora per canale (o per indirizzo se manca il canale),
// al massimo 3000 richieste in 24 ore in totale; credenziali da 4 ore.
import { createClient } from "npm:@supabase/supabase-js@2";
const CORS = { "Access-Control-Allow-Origin": Deno.env.get("ALLOWED_ORIGIN") ?? "https://giandcdalcorso11-coder.github.io", "Access-Control-Allow-Headers": "authorization, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const J = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status, headers: { ...CORS, "content-type": "application/json" } });
const PER_WHO_HOUR = Number(Deno.env.get("TURN_PER_HOUR") ?? 12), PER_DAY = Number(Deno.env.get("TURN_PER_DAY") ?? 3000), TTL = 14400;
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    // interruttore del titolare (la tabella può non esistere ancora: in quel caso si va avanti)
    try { const { data: ctl } = await sb.from("app_control").select("stop_all,relay_off").eq("id", 1).maybeSingle(); if (ctl && (ctl.stop_all || ctl.relay_off)) return J({ iceServers: [], ttl: 0, off: true }); } catch { /* ok */ }
    const body = await req.json().catch(() => ({}));
    const ch = typeof body.c === "string" && /^[A-Za-z0-9_-]{8,40}$/.test(body.c) ? "c:" + body.c : "";
    const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim().slice(0, 45) || "?";
    const who = ch || "ip:" + ip;
    const hourAgo = new Date(Date.now() - 3600_000).toISOString(), dayAgo = new Date(Date.now() - 86400_000).toISOString();
    const h = await sb.from("turn_calls").select("id", { count: "exact", head: true }).eq("who", who).gt("at", hourAgo);
    const d = await sb.from("turn_calls").select("id", { count: "exact", head: true }).gt("at", dayAgo);
    if (!h.error && (h.count ?? 0) >= PER_WHO_HOUR) return J({ iceServers: [], ttl: 0, limited: true }, 429);
    if (!d.error && (d.count ?? 0) >= PER_DAY) return J({ iceServers: [], ttl: 0, limited: true }, 429);
    await sb.from("turn_calls").insert({ who });
    const key = Deno.env.get("TURN_KEY_ID")!, token = Deno.env.get("TURN_API_TOKEN")!;
    const r = await fetch(`https://rtc.live.cloudflare.com/v1/turn/keys/${key}/credentials/generate-ice-servers`, { method: "POST", headers: { Authorization: `Bearer ${token}`, "content-type": "application/json" }, body: JSON.stringify({ ttl: TTL }) });
    const data = await r.json();
    const turn = (data.iceServers ?? []).filter((s: { username?: string }) => s.username);
    return J({ iceServers: turn, ttl: TTL });
  } catch (e) { return J({ error: String(e) }, 500); }
});
