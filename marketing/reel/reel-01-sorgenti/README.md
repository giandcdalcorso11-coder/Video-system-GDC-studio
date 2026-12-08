# Reel 01 — sorgenti dell'animazione

Versione HTML dell'animazione, renderizzata fotogramma per fotogramma in MP4 (1080×1920, 25 s, 30 fps, audio muto).
**È una ricreazione del concept del mockup Home, non una registrazione dello schermo del mockup** (i file `.dc.html` della sessione Grafica richiedono un runtime, `support.js`, che non è nel repository).

Per rigenerarla: scaricare Jost 400/600/700 come `jost-400.ttf` ecc. nella stessa cartella, sostituire `__LOGO__` in `animazione.html` con l'SVG di `design/mockup/00-logo/sorgenti/originali/gdc-master.svg` (colore carta `#F5F0E8`), salvare come `anim.html` e lanciare `node render.js` (serve Playwright e ffmpeg).
Il video finito non è nel repository (file pesante): lo consegna Gianluca/la sessione in chat.
