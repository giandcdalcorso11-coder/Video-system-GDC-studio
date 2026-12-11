import fs from "node:fs";
import path from "node:path";
import { DOCS, results } from "../lib.mjs";
export const name = "Slow motion 2×: riscrittura dei tempi MP4 (senza browser)";
const ok = (n, c, d = "") => results.push({ name: n, ok: !!c, detail: c ? "" : String(d) });
const box = (n, ...c) => { const b = Buffer.concat(c); const h = Buffer.alloc(8); h.writeUInt32BE(b.length + 8); h.write(n, 4); return Buffer.concat([h, b]); };
export async function run() {
  const src = fs.readFileSync(path.join(DOCS, "camera/08a-slowmo.js"), "utf8").replace('"use strict";', "");
  const SLOW = new Function("cfg", "db", src + ";return SLOW;")({}, {});
  const mv = Buffer.alloc(100); mv.writeUInt32BE(1000, 12);
  const md = Buffer.alloc(100); md.writeUInt32BE(30000, 12);
  const mk = () => new Uint8Array(Buffer.concat([box("ftyp", Buffer.from("isom")), box("moov", box("mvhd", mv), box("trak", box("mdia", box("mdhd", md))))]));
  const u = mk(), r = SLOW.patch(u), b = Buffer.from(u);
  ok("MP4 normale: tempi dimezzati", r.ok && r.patched === 2, JSON.stringify(r));
  ok("mdhd 30000 → 15000", b.readUInt32BE(b.indexOf("mdhd") + 16) === 15000);
  ok("mvhd 1000 → 500", b.readUInt32BE(b.indexOf("mvhd") + 16) === 500);
  md.writeUInt32BE(29999, 12);
  ok("timescale dispari: rifiuta senza far finta", !SLOW.patch(mk()).ok);
  ok("dati che non sono MP4: rifiuta", !SLOW.patch(new Uint8Array(500)).ok);
}
