# Sorgenti dei reel 01 e 02 (motion graphics)

`motion.html` è un'animazione in HTML guidata dal tempo (`render(t)`): `?reel=1` o `?reel=2`. `render.js` la registra fotogramma per fotogramma in MP4 1080×1920 a 30 fps (serve Playwright e ffmpeg; audio muto).
Per rigenerare: scaricare Jost 400/600/700 come `jost-400.ttf` ecc. nella stessa cartella e sostituire `__LOGO__` con l'SVG di `design/mockup/00-logo/sorgenti/originali/gdc-master.svg` (colore `#F5F0E8`, senza backtick). Poi `node render.js 1 reel-01.mp4`.
È una ricreazione grafica del concept (non uno screen recording dei mockup). I video finiti non sono nel repository (file pesanti).
Ritmo pensato a 120 BPM (1 battuta = 0,5 s): gli stacchi cadono su multipli di 0,5 s per agganciare la musica.

**Aggiornamento 2026-12-09 (reel 01 v3):** `motion.html` include ora il logo Ciak Stuff animato, preso da `gen_logo.py` della sessione Grafica (ramo `claude/grafica-mockup`): si sostituisce anche `__CLOGO__` con l'SVG prodotto da `gen_logo.logo()` dentro un contenitore con le variabili `--fg --st --fl`. Le animazioni CSS del logo sono messe in pausa e pilotate con `currentTime` (anche all'indietro). Render: `render.js` apre `motion2.html` (il file generato dopo le sostituzioni).

**Audio reel 01 (2026-12-09):** `audio-reel-01.py` genera con numpy una colonna sonora sintetica originale (120 BPM, nessun campione esterno, nessun diritto) con effetti: scatto di macchina fotografica, flash, ciak che batte, pellicola/rullino che scorre, riser e battito cardiaco durante lo stallo al 99%. Si unisce al video con ffmpeg (`-map 0:v -map 1:a`). È un primo audio sintetico: per un suono più professionale sostituirlo in fase di montaggio con musica e SFX scelti da Gianluca.

**Reel 02 v3 (2026-12-09):** le schermate di telefoni e regia riprendono le scene del mockup Home (sole e dune, ciak, mirino con griglia e "1×", palette dei tre profili colore); regia con 4 riquadri e pulsante REC; cartella e cartella aperta disegnate; finale con la transizione del logo da GDC Stuff a Ciak Stuff (stessa animazione CSS della sessione Grafica, in avanti). Come per il reel 01 servono `__LOGO__` e `__CLOGO__`.

**Reel 03 (2026-12-09):** stesso `motion.html` con `?reel=3`; audio da `audio-reel-03.py`. Nota: dal reel 03 le sezioni dei reel 2 e 3 sono racchiuse in `if(REEL===…)` (prima la sezione del reel 2 veniva creata anche negli altri reel: il reel 01 già pubblicato non è toccato).

**Reel 04 e 05 (2026-12-09):** `?reel=4` e `?reel=5` in `motion.html`; audio da `audio-reel-04.py` / `audio-reel-05.py` (sintetico, stesse funzioni dei reel precedenti).
