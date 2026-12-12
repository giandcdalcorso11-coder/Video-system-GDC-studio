# Mockup 01 — Home pubblica

- **Artifact (Design canvas):** https://claude.ai/artifact/8LP4up24sXP1sU2HxtNoq5 — slug `3b64b3a8-0464-4762-a45d-122425f099b4`
- **Stato:** pubblicato; 6 schede (PC, iPad, telefono × scuro, chiaro). Ultima versione 1796597130-8f91 (2026-12-06).
- **Contenuto:** titolo "Cosa fai in questa sessione?", sottotitolo "Tocca un dispositivo: regia o camera."; al centro la regia (laptop / iPad / telefono che si alternano con dissolvenza), intorno le camere che arrivano e si staccano (QR che viene inquadrato → linea → flusso dei dati); sotto "Come funziona", "Pensato per girare", Cloud "In arrivo", piè di pagina.

- **Schermi (2026-12-07):** i telefoni e i riquadri della regia usano i disegni A Orizzonte / C Ciak / E Mirino, uno per camera, specchiati nella regia (`scene()` in `gen9.py`). Esplorazione delle varianti in `varianti-schermi/`.

- **Apertura (2026-12-07):** all'avvio parte l'animazione del logo (GDC Stuff → CIAK Stuff, `mockup/00-logo/`); poi le due lineette centrali si aprono: quella in alto diventa la barra con logo, Come funziona, Aiuto, pallino del tema e Accedi; quella in basso scende e si apre nel pannello "Come funziona". Si rivede dal link "Rivedi l'apertura" nel piè di pagina. Le misure di arrivo (`INTRO` in `gen9.py`) sono quelle misurate sui tre layout: se cambia l'altezza dell'hero vanno rimisurate.
- **Tema:** solo un pallino nell'header (automatico = metà e metà, chiaro, scuro).
- **Pulsanti:** le pillole "REGIA · Dirigi" e "Camera N" sono trasparenti (solo testo); resta il riquadro in vetro intorno a ogni dispositivo. Tolti "Oppure scegli qui" e i due pulsanti.
- **Testi grandi:** claim "Gira · Dirigi · Consegna" a 24 px (PC), titolo a 68 px.

## Sorgenti (`sorgenti/`)
- `gen9.py` — generatore: scrive le 6 schede e `project/canvas.json`. Esegui da dentro `sorgenti/`: `python3 gen9.py`.
- `css9.css` — stile (temi, Liquid Glass, animazioni).
- `place.py` — calcolo delle posizioni dei telefoni attorno alla regia, senza sovrapposizioni.
- `project/` — i file già generati, così come pubblicati nell'artifact (`canvas.json` + `*.dc.html`).

## Come ripubblicare
Con lo strumento di pubblicazione degli artifact (`publish_files`) sullo slug qui sopra, con i file in `project/` (`as: project/<nome>`), `base_version` = versione corrente (da `get_artifact`) e lo stesso titolo.

## Note tecniche
- Nel generatore le parentesi graffe dei segnaposto sono `{{{{x}}}}` dentro le f-string e `{{x}}` nelle stringhe normali.
- Sul telefono e sull'iPad le posizioni delle camere sono fisse (`slots` in `build`); sul PC sono calcolate da `place.ring`.
- Layout: la larghezza di ogni riquadro-camera dipende dalla larghezza della pillola (`lw`).
