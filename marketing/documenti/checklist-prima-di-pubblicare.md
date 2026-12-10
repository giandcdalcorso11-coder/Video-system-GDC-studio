# Checklist prima di pubblicare i reel

**Versione 1 · 2026-12-10.** Decisione di Gianluca (2026-12-10): i reel sono **preparati per il momento in cui l'app sarà finita e completa**, quindi il **cloud compare come se esistesse** (senza badge "in arrivo"). Per questo, **prima di pubblicare** ogni reel va verificato punto per punto: se una funzione mostrata non esiste ancora, il reel non va online (o si rigenera senza quella parte, dalle sorgenti in `../reel/sorgenti-motion/`).

## Funzioni mostrate nei reel e da verificare (stato al 2026-12-10)
| Funzione / affermazione | Dove | Stato oggi | Serve prima di pubblicare |
|---|---|---|---|
| **Cloud / archiviazione online** | reel 05 (capitolo "E il cloud") | non esiste (mockup, pagina 17 "in arrivo") | cloud funzionante; testo "Archiviazione a scelta, anche online" coerente con ciò che fa (es. durata, limiti) |
| **Slow-mo** | reel 04 (con badge "IN ARRIVO") | **rimandato**: dal browser non esistono 120/240 fps (solo 60 dove il telefono li dà) | decidere con la sessione Sistema: se esce, si toglie il badge; se non esce **il capitolo va tolto** (non si può mostrare come esistente) |
| **Fino a 8 camere** | reel 03 | numero indicato da Gianluca; nei documenti non c'è un limite a 8; prove fatte con 4 dispositivi | confermare il limite reale (e quello del piano gratuito) |
| **REC su tutte con un tocco dalla regia** | reel 02 | prototipo ok (comandi e REC provati su dispositivi veri) | nessuna novità richiesta |
| **File ordinati e nominati** (nomi tipo Camera1_clip01) | reel 02 | nel prototipo i nomi sono `Camera<N>_<nome>_<data>_<ora>.mp4` | allineare l'esempio al formato reale |
| **Cartella a tua scelta** | reel 02 | prototipo (cartella del computer o memoria del dispositivo) | confermare su iPad/Safari (lì il salvataggio è diverso) |
| **Scatto perpetuo** | reel 04 | fix r61 sulla fine del tempo non ancora verificato su dispositivo | prova su dispositivo |
| **QR uno per sessione, niente app, solo browser** | reel 03 | vero nel prototipo | confermare "Entra con codice" e "Entra subito" se mostrati |
| **Qualità 720p / 1080p / 4K** | reel 05 | opzioni nel prototipo, 4K solo dove il telefono lo dà | testo "4K dove il telefono la offre" resta |
| **Tema Auto / Chiaro / Scuro, viste, nomi camere** | reel 05 | prototipo/mockup | verificare nell'app finale |
| **Sicurezza** (clip recuperate, postazione fissa, spazio) | reel 05 | prototipo | non estendere a promesse generali di privacy |
| **Logo Ciak Stuff definitivo** | reel 01–05 | è la prova animata (CIAK in Jost) | se il logo cambia, rigenerare i video |
| **Nome Ciak Stuff libero/registrabile** | reel 01–05 | **non verificato** (EUIPO, UIBM, domini, store, social) | verifica completata prima di pubblicare i reel che mostrano il nome; mai scrivere "marchio"/"registrato" senza verifica |

## Controlli sui contenuti
- [ ] Nessun riferimento a DaVinci Resolve nei video e nelle didascalie (decisione 2026-12-09).
- [ ] Nessun prezzo, piano o numero non confermato.
- [ ] Musica/effetti: quelli sintetici sono liberi da diritti; musiche scelte a mano vanno verificate.
- [ ] Le schermate sono ricreazioni del mockup: se l'app finale è diversa, valutare di sostituirle con registrazioni reali.
- [ ] Ogni didascalia termina con una domanda al pubblico e l'handle @giandcdalcorso nel video.
