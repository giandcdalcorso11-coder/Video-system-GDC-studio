# Design — Ciak Stuff

Tutto ciò che riguarda la grafica della webapp pubblica **Ciak Stuff** (nome di prodotto del Video System GDC Studio).
Questa cartella è il punto di riferimento della **sessione grafica**.

| Cosa | Dove |
|---|---|
| Decisioni di marchio, palette, font, stile, tema | [`BRAND.md`](BRAND.md) |
| Elenco delle 20 pagine con stato dei mockup | [`PAGINE.md`](PAGINE.md) |
| Mockup (sorgenti e file pubblicati) | [`mockup/`](mockup/) — una cartella per pagina, es. `mockup/01-home/` |
| Loghi (quando Gianluca li disegna) | `loghi/` (da creare) |

## Regole di lavoro
- I mockup sono **artifact "Design canvas"** pubblicati su claude.ai; i file sorgente stanno qui nel repository, così non si perdono e chiunque può rigenerarli e ripubblicarli.
- Una cartella per pagina: `mockup/NN-nome/`, con `README.md` (link all'artifact, versione, stato) e `sorgenti/` (generatore e CSS).
- Ogni pagina in tre layout (PC, iPad, telefono) e due temi (scuro, chiaro).
- Dopo ogni pagina aggiornare lo stato in `PAGINE.md`.
- Le decisioni nuove vanno anche nel documento di sessione (`../documento-sessione-video-system-gdc-studio.md`).
