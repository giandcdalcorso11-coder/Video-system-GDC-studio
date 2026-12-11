"use strict";
/* ===== Slow motion 2×: il clip esce già rallentato =====
   Il browser non registra a 120/240 fps: si registra a 60 fps (solo video, senza audio) e si riscrive il tempo del file MP4
   dimezzando la "timescale" (mvhd e mdhd) nell'intestazione: tutti i fotogrammi durano il doppio, quindi il file si riproduce
   già a metà velocità (60 fps registrati → 30 fps a 0,5×) e dura il doppio. I dati video non vengono toccati. */
const SLOW = {
  factor: 2,
  on() { return cfg.slow === true; },
  /* Dimezza la timescale in mvhd e mdhd dentro l'intestazione (primo pezzo). Restituisce { ok, motivo, patched }.
     Modifica u8 sul posto. Funziona con MP4 frammentato (Chrome, Safari). */
  patch(u8) {
    const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength), at = (i) => String.fromCharCode(u8[i], u8[i + 1], u8[i + 2], u8[i + 3]);
    const lim = Math.min(u8.length, 1 << 20); let patched = 0;
    const fix = (i) => { // i = posizione del nome del box ("mvhd" o "mdhd")
      const ver = u8[i + 4], to = i + 8 + (ver === 1 ? 16 : 8); if (to + 8 > u8.length) return "intestazione troncata";
      const ts = dv.getUint32(to); if (!ts || ts % 2) return `timescale ${ts} non dimezzabile`;
      dv.setUint32(to, ts / 2);
      if (ver === 0) { const d = dv.getUint32(to + 4); if (d && d < 0x7fffffff) dv.setUint32(to + 4, d * 2); }
      else { const hi = dv.getUint32(to + 4), lo = dv.getUint32(to + 8); if ((hi || lo) && !hi && lo < 0x7fffffff) dv.setUint32(to + 8, lo * 2); }
      patched++; return "";
    };
    let sawMoov = false;
    for (let i = 4; i + 8 < lim; i++) {
      const n = at(i);
      if (n === "moov") sawMoov = true;
      if (n === "mvhd" || n === "mdhd") { const r = fix(i); if (r) return { ok: false, motivo: r, patched }; i += 8; }
    }
    if (!sawMoov) return { ok: false, motivo: "intestazione MP4 non trovata nel primo pezzo", patched };
    return patched >= 2 ? { ok: true, patched } : { ok: false, motivo: "mvhd/mdhd non trovati", patched };
  },
  /* A fine registrazione: riscrive il primo pezzo del clip nell'archivio. */
  async finish(sid) {
    const k = `${sid}:000001`, b = await db.getChunk(k); if (!b) return { ok: false, motivo: "primo pezzo mancante" };
    const u8 = new Uint8Array(await b.arrayBuffer()), r = this.patch(u8); if (!r.ok) return r;
    await db.putChunk(k, new Blob([u8], { type: b.type || "video/mp4" })); return r;
  },
};
