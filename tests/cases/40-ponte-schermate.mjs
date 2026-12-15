import fs from "node:fs";
import path from "node:path";
import { DOCS, results } from "../lib.mjs";
export const name = "Ponte schermate (contratto Grafica): azioni e stato (senza browser)";
const ok = (n, c, d = "") => results.push({ name: n, ok: !!c, detail: c ? "" : String(d) });
export async function run() {
  const src = fs.readFileSync(path.join(DOCS, "ui/ponte.js"), "utf8").replace('"use strict";', "");
  const calls = [], log = [];
  const g = {
    Mode: { setMode: (id, m) => calls.push(["modo", id, m]), serToggle: (id) => calls.push(["serie", id]), setAll: (m) => calls.push(["modoTutte", m]), of: () => "video", start: (id) => calls.push(["start", id]), stop: (id) => calls.push(["stop", id]) },
    command: (id, m) => calls.push(["cmd", id, m.cmd, m.on]),
    cameras: [{ id: "a", num: 1, name: "Cam A", localRec: true }, { id: "b", num: 2, name: "Cam B" }],
    state: { a: { online: true, rec: true, recStart: Date.now() - 65000, battery: 0.5, charging: false, space: { known: true, minLeft: 40 }, res: "1080p" }, b: { online: false } },
    Session: { rename: (t) => calls.push(["titolo", t]), label: () => "Padel", code: () => "A3F9-0C2B" }, Plan: { max: 8 }, Marks: { list: [1, 2] }, camTitle: (c) => c.name,
    Views: { openAdd: () => calls.push(["add"]), set: (m) => calls.push(["vista", m]) }, Perm: { setAll: (v) => calls.push(["perm", v]), setCam: (id, v) => calls.push(["permCam", id, v]) },
    Xfer: { jobs: new Map(), route: "auto", refresh() {} }, store: { set() {}, get: (k, d) => d }, PAGE_VERSION: "dashboard r0", dbg: (l, c, m) => log.push([l, m]),
    document: { getElementById: () => null, querySelector: () => null, body: { appendChild() {} }, createElement: () => ({ style: {}, appendChild() {}, remove() {}, addEventListener() {} }) }, window: { addEventListener() {}, GDC_DEV: null }, addEventListener() {}, setInterval() {}, requestAnimationFrame() {}, setTimeout() {}, location: {},
  };
  const B = new Function(...Object.keys(g), src + ";return CiakBridge;")(...Object.values(g));
  B.AZ["rec"]({ id: "a" }); B.AZ["stop"]({ id: "a" }); B.AZ["rec-tutte"](); B.AZ["comandi-telefoni"]({ on: true }); B.AZ["vista"]({ vista: "singola" }); g.state.a.rec = false; B.AZ["rallentatore"]({ id: "a", on: true }); B.AZ["percorso-file"]({ percorso: "relay" });
  ok("rec e stop arrivano alle funzioni dell'app", calls.some((c) => c[0] === "start" && c[1] === "a") && calls.some((c) => c[0] === "stop"));
  ok("rec-tutte avvia tutte le camere", calls.filter((c) => c[0] === "start").length === 3);
  ok("comandi-telefoni, vista singola, rallentatore", calls.some((c) => c[0] === "perm" && c[1] === true) && calls.some((c) => c[0] === "vista" && c[1] === "single") && calls.some((c) => c[2] === "slow_cfg" && c[3] === true));
  ok("percorso-file relay imposta la rotta", g.Xfer.route === "relay");
  g.state.a.rec = true; calls.length = 0; B.AZ["modo"]({ id: "a", modo: "timelapse" }); B.AZ["modo-tutte"]({ modo: "video" }); B.AZ["rallentatore"]({ id: "a", on: true });
  ok("durante la registrazione non si cambia modo (né slow motion)", calls.length === 0, JSON.stringify(calls));
  g.state.a.rec = false;
  B.AZ["modo"]({ id: "a", modo: "timelapse" }); B.AZ["comandi-telefono"]({ id: "b", on: true }); B.AZ["scatto-perpetuo"]({ id: "a", on: true }); B.AZ["modifica-titolo"]({ titolo: "Finale" }); B.AZ["modo-tutte"]({ modo: "foto" });
  ok("modo, comandi-telefono per camera, scatto perpetuo, titolo, modo-tutte", calls.some((c) => c[0] === "modo" && c[2] === "timelapse") && calls.some((c) => c[0] === "permCam" && c[1] === "b" && c[2] === true) && calls.some((c) => c[0] === "serie" && c[1] === "a") && calls.some((c) => c[0] === "titolo" && c[1] === "Finale") && calls.some((c) => c[0] === "modoTutte" && c[1] === "foto"));
  g.state.a.rec = true;
  ok("azioni segnaposto della Home registrate senza errore", ["accedi", "usa-preset", "come-funziona", "privacy"].every((k) => typeof B.AZ[k] === "function") && (() => { B.AZ["usa-preset"]({}); return log.some((l) => /non ancora disponibile/.test(l[1])); })());
  ok("azioni di Nuova sessione (05) registrate", ["crea-sessione", "accetta-camera", "rifiuta-camera", "apri-regia", "copia-link", "indietro"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di Aggiungi camera (07) registrate", ["chiudi", "copia-codice", "copia-link", "conferma-nuove-camere", "accetta-camera", "rifiuta-camera", "accetta-tutte", "vedi-pass"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di Dettagli camera (08) registrate", ["dettagli", "intervallo-timelapse", "qualita-camera", "zoom-camera", "postazione-fissa", "rinomina-camera", "rimuovi", "standby", "apri-trasferimenti"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di File e trasferimenti (09) registrate", ["pausa-trasferimenti", "riprendi-trasferimenti", "trasferisci-tutto", "invia-ora", "riprova-cartella", "cambia-cartella", "destinazione", "salva-file", "modo-trasferimento", "elimina-dopo-controllo", "anteprima-durante", "percorso-file", "esporta-csv"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di Fine sessione (10) registrate", ["termina-sessione", "aspetta-trasferimenti", "termina-comunque", "conferma-termina-comunque", "torna-alla-regia", "salva-come-preset", "crea-account", "apri-cartella", "esporta-segnali", "nuova-sessione"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di Impostazioni (15) registrate", ["impostazioni", "scegli-tema", "salva-nome", "notifiche", "vedi-piani", "elimina-account", "apri-privacy", "apri-aiuto", "copia-codice", "esci", "indietro"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di Nuova password (17) registrate", ["cambia-password", "continua", "chiedi-nuovo-link"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni di Le mie sessioni (14) registrate", ["vedi-tutte-le-sessioni", "elimina-sessione", "nuova-da-sessione", "scarica-file-mancanti", "torna-alla-regia", "nuova-sessione", "indietro"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni delle pagine di testo (18-20) registrate", ["apri-aiuto", "apri-come-funziona", "apri-privacy", "apri-impostazioni", "aiuto", "privacy", "termini", "come-funziona"].every((k) => typeof B.AZ[k] === "function"));
  ok("azione home (logo) registrata", typeof B.AZ.home === "function");
  ok("azioni della dashboard del titolare registrate", ["apri-dashboard", "cerca", "apri-risultato", "crea-codice", "revoca-codice"].every((k) => typeof B.AZ[k] === "function"));
  ok("azioni dei colori (Pro) registrate", typeof B.AZ.colori === "function" && typeof B.AZ["colori-ripristina"] === "function");
  ok("torna-alla-home registrata", typeof B.AZ["torna-alla-home"] === "function");
  ok("azione profilo registrata", typeof B.AZ.profilo === "function");
  ok("azioni della nuova barra (zoom, scatto, preset) registrate", ["zoom-tutte", "scatto-perpetuo-impostazioni", "scatto-perpetuo-tutte", "apri-preset", "azzera-preset"].every((k) => typeof B.AZ[k] === "function"));
  const s = B.statoRegia();
  ok("stato: titolo, codice e numero di camere", s.bind["titolo-sessione"] === "Padel" && s.bind["codice-sessione"] === "A3F9-0C2B" && s.bind["camere-n"] === "2" && s.bind["camere-max"] === "8");
  ok("stato: tempo di sessione in REC", /^00:01:0\d$/.test(s.bind["tempo-sessione"]), s.bind["tempo-sessione"]);
  ok("stato: lista camere con batteria, spazio e comandi telefono", s.liste.camere[0].batteria === 50 && s.liste.camere[0]["spazio-min"] === 40 && s.liste.camere[0]["comandi-telefono"] === true && s.liste.camere[1].online === false);
}
