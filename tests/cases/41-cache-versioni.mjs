import fs from "node:fs";
import path from "node:path";
import { DOCS, results } from "../lib.mjs";
export const name = "Cache: stessa versione ovunque, schermate di Grafica versionate (senza browser)";
const ok = (n, c, d = "") => results.push({ name: n, ok: !!c, detail: c ? "" : String(d) });
export async function run() {
  const rd = (f) => fs.readFileSync(path.join(DOCS, f), "utf8");
  const dash = rd("dashboard.html"), cam = rd("camera.html");
  const vd = (/PAGE_VERSION = "dashboard (r\d+)"/.exec(dash) || [])[1], vc = (/PAGE_VERSION = "camera (r\d+)"/.exec(cam) || [])[1];
  ok("dashboard.html e camera.html hanno la stessa versione", vd && vd === vc, `dashboard ${vd}, camera ${vc}`);
  const old = [...dash.matchAll(/\?v=(r\d+)/g)].map((m) => m[1]).filter((v) => v !== vd).concat([...cam.matchAll(/\?v=(r\d+)/g)].map((m) => m[1]).filter((v) => v !== vc));
  ok("tutti gli ?v= delle due pagine sono la versione attuale", !old.length, old.join(","));
  const uiDir = path.join(DOCS, "ui"), bad = [];
  for (const f of fs.readdirSync(uiDir).filter((x) => /^\d\d-.*\.html$/.test(x))) {
    const s = fs.readFileSync(path.join(uiDir, f), "utf8");
    for (const r of ["tokens.css", "componenti.css", "ciak-ui.js"]) { const m = new RegExp(`(?:src|href)="${r.replace(".", "\\.")}(?:\\?v=(r\\d+))?"`).exec(s); if (!m || m[1] !== vd) bad.push(`${f}: ${r} ${m ? m[1] || "senza versione" : "assente"}`); }
  }
  ok(`schermate in docs/ui: file collegati con ?v=${vd} (se fallisce: python3 docs/ui/versiona.py)`, !bad.length, bad.join("; "));
  ok("ponte e ponte-camera aprono le schermate con ?v= e mostrano l'etichetta versione", /"v=" \+ String\(PAGE_VERSION\)/.test(rd("ui/ponte.js")) && /v=\$\{String\(PAGE_VERSION\)/.test(rd("ui/ponte-camera.js")) && /pvVer/.test(rd("ui/ponte.js")) && /pvVer/.test(rd("ui/ponte-camera.js")));
}
