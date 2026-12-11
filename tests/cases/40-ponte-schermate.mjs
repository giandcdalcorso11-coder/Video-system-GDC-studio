import fs from "node:fs";
import path from "node:path";
import { DOCS, results } from "../lib.mjs";
export const name = "Ponte schermate (contratto Grafica): azioni e stato (senza browser)";
const ok = (n, c, d = "") => results.push({ name: n, ok: !!c, detail: c ? "" : String(d) });
export async function run() {
  const src = fs.readFileSync(path.join(DOCS, "ui/ponte.js"), "utf8").replace('"use strict";', "");
  const calls = [], log = [];
  const g = {
    Mode: { start: (id) => calls.push(["start", id]), stop: (id) => calls.push(["stop", id]) },
    command: (id, m) => calls.push(["cmd", id, m.cmd, m.on]),
    cameras: [{ id: "a", num: 1, name: "Cam A", localRec: true }, { id: "b", num: 2, name: "Cam B" }],
    state: { a: { online: true, rec: true, recStart: Date.now() - 65000, battery: 0.5, charging: false, space: { known: true, minLeft: 40 }, res: "1080p" }, b: { online: false } },
    Session: { label: () => "Padel", code: () => "A3F9-0C2B" }, Plan: { max: 8 }, Marks: { list: [1, 2] }, camTitle: (c) => c.name,
    Views: { openAdd: () => calls.push(["add"]), set: (m) => calls.push(["vista", m]) }, Perm: { setAll: (v) => calls.push(["perm", v]) },
    Xfer: { jobs: new Map(), route: "auto", refresh() {} }, store: { set() {} }, dbg: (l, c, m) => log.push([l, m]),
    document: { getElementById: () => null, querySelector: () => null, createElement: () => ({ style: {} }) }, window: { addEventListener() {}, GDC_DEV: null }, setInterval() {}, setTimeout() {}, location: {},
  };
  const B = new Function(...Object.keys(g), src + ";return CiakBridge;")(...Object.values(g));
  B.AZ["rec"]({ id: "a" }); B.AZ["stop"]({ id: "a" }); B.AZ["rec-tutte"](); B.AZ["comandi-telefoni"]({ on: true }); B.AZ["vista"]({ vista: "singola" }); B.AZ["rallentatore"]({ id: "a", on: true }); B.AZ["percorso-file"]({ percorso: "relay" });
  ok("rec e stop arrivano alle funzioni dell'app", calls.some((c) => c[0] === "start" && c[1] === "a") && calls.some((c) => c[0] === "stop"));
  ok("rec-tutte avvia tutte le camere", calls.filter((c) => c[0] === "start").length === 3);
  ok("comandi-telefoni, vista singola, rallentatore", calls.some((c) => c[0] === "perm" && c[1] === true) && calls.some((c) => c[0] === "vista" && c[1] === "single") && calls.some((c) => c[2] === "slow_cfg" && c[3] === true));
  ok("percorso-file relay imposta la rotta", g.Xfer.route === "relay");
  const s = B.statoRegia();
  ok("stato: titolo, codice e numero di camere", s.bind["titolo-sessione"] === "Padel" && s.bind["codice-sessione"] === "A3F9-0C2B" && s.bind["camere-n"] === "2" && s.bind["camere-max"] === "8");
  ok("stato: tempo di sessione in REC", /^00:01:0\d$/.test(s.bind["tempo-sessione"]), s.bind["tempo-sessione"]);
  ok("stato: lista camere con batteria, spazio e comandi telefono", s.liste.camere[0].batteria === 50 && s.liste.camere[0]["spazio-min"] === 40 && s.liste.camere[0]["comandi-telefono"] === true && s.liste.camere[1].online === false);
}
