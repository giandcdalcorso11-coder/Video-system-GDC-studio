# Sorgenti dei reel 01 e 02 (motion graphics)

`motion.html` è un'animazione in HTML guidata dal tempo (`render(t)`): `?reel=1` o `?reel=2`. `render.js` la registra fotogramma per fotogramma in MP4 1080×1920 a 30 fps (serve Playwright e ffmpeg; audio muto).
Per rigenerare: scaricare Jost 400/600/700 come `jost-400.ttf` ecc. nella stessa cartella e sostituire `__LOGO__` con l'SVG di `design/mockup/00-logo/sorgenti/originali/gdc-master.svg` (colore `#F5F0E8`, senza backtick). Poi `node render.js 1 reel-01.mp4`.
È una ricreazione grafica del concept (non uno screen recording dei mockup). I video finiti non sono nel repository (file pesanti).
Ritmo pensato a 120 BPM (1 battuta = 0,5 s): gli stacchi cadono su multipli di 0,5 s per agganciare la musica.
