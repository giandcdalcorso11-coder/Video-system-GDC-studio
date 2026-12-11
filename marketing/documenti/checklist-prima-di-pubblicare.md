# Checklist prima di pubblicare i reel

**Versione 2 · 2026-12-10.** Decisione di Gianluca (2026-12-10): i reel sono **preparati per il momento in cui l'app sarà finita e completa**, quindi **cloud e Slow Motion compaiono come se esistessero** (senza badge "in arrivo"). Per questo, **prima di pubblicare** ogni reel va verificato punto per punto: se una funzione mostrata non esiste ancora, il reel non va online (o si rigenera senza quella parte, dalle sorgenti in `../reel/sorgenti-motion/`).

## Funzioni mostrate nei reel e da verificare (stato al 2026-12-10)
| Funzione / affermazione | Dove | Stato oggi | Serve prima di pubblicare |
|---|---|---|---|
| **Cloud / archiviazione online** | reel 05 (capitolo "E il cloud") | non esiste (mockup, pagina 17 "in arrivo") | cloud funzionante; testo "Archiviazione a scelta, anche online" coerente con ciò che fa (es. durata, limiti) |
| **Slow Motion** | reel 04 (capitolo "Slow Motion", senza badge dal 2026-12-10) | **rimandato** nel prototipo: dal browser non esistono 120/240 fps (solo 60 dove il telefono li dà) | **deve esistere** prima di pubblicare il reel 04; altrimenti il capitolo va tolto e il reel rigenerato. **Aggiornamento 2026-12-11 (sessione Sistema):** non è ancora nell'app; l'app potrà offrire un "rallentatore 2×" (ripresa a 60 fps montata a 30 fps) solo dove il dispositivo lo permette, ancora da misurare. **Non promettere 120/240 fps né "su tutti i telefoni"**; se il capitolo resta, parlare di "rallentatore" senza numeri. Sistema avvisa quando è provato |
| **Scatto perpetuo anche durante una ripresa** | reel 04 (testo aggiunto nella v4) | **confermato da Gianluca (2026-12-10) e implementato nella r62**; **non ancora provato su dispositivi** (prova 8) | la prova su dispositivi |
| **Scatto perpetuo: intervallo e durata modificabili** (es. ogni 20 s per 10 minuti) | reel 04 | nel prototipo l'intervallo è impostabile e la durata anche "senza limite" | confermare che i valori mostrati rientrano nelle opzioni reali |
| **Fino a 8 camere** | reel 03 | **piano gratuito: 4 camere; Pro o pass: fino a 8** (confermato da Gianluca). Sessione Sistema, r63 (2026-12-10): limite configurabile, 8 per ora, 4 gratis e 8 Pro quando ci saranno i piani; la sessione porta l'app al punto in cui "fino a 8" è vero (prove di carico in corso) | verificare l'esito delle prove di carico; valutare se nel reel va detto "fino a 8 camere" con Pro o pass per non far credere che siano gratuite |
| **REC su tutte con un tocco dalla regia** | reel 02 | prototipo ok (comandi e REC provati su dispositivi veri) | nessuna novità richiesta |
| **File ordinati e nominati** (nomi tipo Camera1_clip01) | reel 02 | nel prototipo i nomi sono `Camera<N>_<nome>_<data>_<ora>.mp4` | allineare l'esempio al formato reale |
| **Cartella a tua scelta** | reel 02 | prototipo (cartella del computer o memoria del dispositivo) | confermare su iPad/Safari (lì il salvataggio è diverso) |
| **Scatto perpetuo** | reel 04 | fix r61 sulla fine del tempo non ancora verificato su dispositivo | prova su dispositivo |
| **QR uno per sessione, niente app, solo browser** | reel 03 | vero nel prototipo | confermare "Entra con codice" e "Entra subito" se mostrati |
| **Qualità 720p / 1080p / 4K** | reel 05 | opzioni nel prototipo, 4K solo dove il telefono lo dà | testo "4K dove il telefono la offre" resta |
| **Viste: Automatico, Singola, Scorrimento, Personalizzato (sposta e ridimensiona con le maniglie)** | reel 05 | prototipo: Automatico, Scorrimento, Personalizzato (sposta/ridimensiona); **Singola solo nel mockup** (pagina 6); misure S/M/L solo nel mockup e **non nell'app** (maniglie a piacimento, confermato 2026-12-10) | verificare che la vista Singola esista nell'app finale con questo nome |
| **Tema Auto / Chiaro / Scuro, nomi camere** | reel 05 | prototipo/mockup | verificare nell'app finale |
| **Sicurezza** (clip recuperate, postazione fissa, spazio) | reel 05 | prototipo | non estendere a promesse generali di privacy |
| **Logo Ciak Stuff definitivo** | reel 01–05 | è la prova animata (CIAK in Jost) | se il logo cambia, rigenerare i video |
| **Nome Ciak Stuff / GDC Stuff** | reel 01–05 | ricerca TMview del 2026-12-10: le frasi esatte non risultano, ma **CIAK è già registrato** (classi 9 e 41, UE e Italia) e **GDC** in classi 9, 41 e 42 (UE). Gianluca ha deciso di mantenere i nomi e fare un **consulto a Pescara** (documento in `marchio/`) | **non pubblicare i reel che mostrano il nome finché il consulto non è concluso**; mai scrivere "marchio"/"registrato"; dominio da scegliere dopo il consulto |

## Controlli sui contenuti
- [ ] Nessun riferimento a DaVinci Resolve nei video e nelle didascalie (decisione 2026-12-09).
- [ ] Nessun prezzo, piano o numero non confermato.
- [ ] Musica/effetti: quelli sintetici sono liberi da diritti; musiche scelte a mano vanno verificate.
- [ ] Le schermate sono ricreazioni del mockup: se l'app finale è diversa, valutare di sostituirle con registrazioni reali.
- [ ] Ogni didascalia termina con una domanda al pubblico e l'handle @giandcdalcorso nel video.
