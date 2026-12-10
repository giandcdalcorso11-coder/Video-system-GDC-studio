// Credenziali a scadenza breve per il relay Cloudflare. Rispetta l'interruttore relay_off / stop_all.
import { createClient } from "npm:@supabase/supabase-js@2";
const CORS = { "Access-Control-Allow-Origin": Deno.env.get("ALLOWED_ORIGIN") ?? "https://giandcdalcorso11-coder.github.io", "Access-Control-Allow-Headers": "authorization, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const { data: ctl } = await sb.from("app_control").select("stop_all,relay_off").eq("id", 1).maybeSingle();
    if (ctl && (ctl.stop_all || ctl.relay_off)) return new Response(JSON.stringify({ iceServers: [], ttl: 0, off: true }), { headers: { ...CORS, "content-type": "application/json" } });
    const key = Deno.env.get("TURN_KEY_ID")!, token = Deno.env.get("TURN_API_TOKEN")!;
    const r = await fetch(`https://rtc.live.cloudflare.com/v1/turn/keys/${key}/credentials/generate-ice-servers`, { method: "POST", headers: { Authorization: `Bearer ${token}`, "content-type": "application/json" }, body: JSON.stringify({ ttl: 21600 }) });
    const d = await r.json();
    const turn = (d.iceServers ?? []).filter((s: { username?: string }) => s.username);
    return new Response(JSON.stringify({ iceServers: turn, ttl: 21600 }), { headers: { ...CORS, "content-type": "application/json" } });
  } catch (e) { return new Response(JSON.stringify({ error: String(e) }), { status: 500, headers: { ...CORS, "content-type": "application/json" } }); }
});
