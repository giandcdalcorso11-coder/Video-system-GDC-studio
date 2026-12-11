# Reel 06 — "Il mio ufficio, tante camere" (primo video con riprese reali)

**Versione 0 (piano di riprese) · 2026-12-10** · 9:16, ~28 s · girato con il sistema stesso (telefoni come camere, regia sul PC o sull'iPad) e montato con transizioni in motion graphics, nello stile dei reel 01–05.
**Idea di Gianluca:** si inquadra tutto l'ufficio; con transizioni in motion graphics la ripresa **salta da una camera all'altra** e il **focus va su ciò su cui sta lavorando**: **la stampante 3D** e **il PC**.
**Il reel racconta il prodotto senza spiegarlo:** si vede che con più camere si segue il lavoro da più punti di vista, e la regia che li dirige. Il nome compare solo nel logo finale.

## 1. Camere (4 telefoni; versione minima con 3)
| Camera | Cosa inquadra | Posizione | Ruolo nel montaggio |
|---|---|---|---|
| **A · Panoramica** | tutto l'ufficio, con te e le due postazioni | in alto in un angolo (treppiede, mensola), un po' dall'alto, ripresa **fissa** | apertura, ritorni "respiro", chiusura |
| **B · Stampante 3D** | la stampante al lavoro (piatto e ugello, o la stampante intera) | vicina e leggermente di lato, a livello del piano di stampa, ripresa fissa | le "azioni" della stampante |
| **C · PC / scrivania** | lo schermo del PC e le tue mani (sopra la spalla o di lato; senza dati sensibili a schermo) | dietro/di lato a te, inclinata verso lo schermo | le "azioni" al PC |
| **D · Tu (volto o dettaglio)** | il tuo volto che guarda ora lo schermo, ora la stampante (o un dettaglio: mani, tazza, filamento) | davanti o di lato, a media distanza | gli stacchi "emozione" tra A, B e C |

Versione a 3 camere: A, B, C (D si sostituisce con un movimento della A o con un dettaglio ripreso a mano).

## 2. Struttura del reel (28 s circa, 120 BPM: una battuta = 0,5 s)
| Tempo | Camera | Cosa succede | Transizione / grafica | Testo |
|---|---|---|---|---|
| 0–3 | A | panoramica dell'ufficio, tu al PC, la stampante accesa | apertura con barre del ciak o scatto di macchina fotografica | "Questo è il mio ufficio." |
| 3–6 | A → C | zoom/glitch su un riquadro che "cresce" e diventa tutto lo schermo del PC | **da griglia a schermo intero** (come nella vista Singola dell'app): la panoramica si divide in riquadri, quello del PC si espande | "Qui progetto." |
| 6–10 | C | mani e schermo (CAD, codice, file); un momento chiave sullo schermo | anello di **focus** giallo che si stringe sullo schermo, resto sfocato | etichetta "Camera 3 · PC" |
| 10–11 | C → B | **salto** sulla stampante nel momento in cui l'ugello parte | scatto di macchina fotografica + flash + linea di scansione | |
| 11–16 | B | la stampante al lavoro, strato dopo strato; time-lapse accelerato (×12) in alcune parti | chip "×12" e barra di avanzamento della stampa che si riempie | "Qui stampo." |
| 16–19 | B → D | stacco sul tuo volto che guarda la stampante | glitch rosso/azzurro, whoosh | |
| 19–22 | D → A | tu ti giri verso il PC, il campo si allarga sulla panoramica | rimpicciolimento: il fotogramma torna in riquadro nella griglia | "Tutto insieme." |
| 22–25 | regia | schermo della regia con le quattro camere in diretta e il tasto REC | **registrazione dello schermo** della regia (o mockup se l'app non è pronta) | "Un tocco, tutte le camere." |
| 25–28 | — | barre del ciak → bacchetta batte → logo Ciak Stuff | come nei reel 01–05 | "Un progetto by GDC Stuff · @giandcdalcorso" |

Ritmo: stacchi sulle battute (0,5 / 1 s); le transizioni durano 0,3–0,6 s e si fanno **sull'azione** (ugello che parte, tasto premuto, testa che si gira) per nascondere il salto.

## 3. Grafiche in motion graphics: kit PRONTO (2026-12-10)
1. **Barre del ciak e logo** (chiusura, già pronte).
2. **Transizione "griglia → schermo intero"** (riquadro che si espande).
3. **Anello di focus** giallo con angoli del mirino (come nelle schermate dell'app), con sfocatura del resto.
4. **Etichette camera** "Camera N · Nome" con pallino REC e timecode, in sovrimpressione.
5. **Scatto + flash** (transizione secca) e **glitch rosso/azzurro**.
6. **Chip "×12"** e barra di avanzamento della stampa.
**Kit pronto** (clip con sfondo trasparente, 1080×1920, 30 fps; WebM e sequenze PNG, consegnati in chat; sorgenti in `sorgenti-motion/kit-transizioni/`): etichette camera 1–4 (REC, timecode, "Camera N · Nome"), anello di fuoco, scatto + flash, glitch, chip ×12 con barra "Stampa", chiusura ciak + logo. Gli effetti che toccano l'immagine (sfocatura attorno al fuoco, riquadro che si espande, zoom, scambio di camera) si fanno sul video in montaggio.

## 3b. Il montaggio lo faccio io (accordo 2026-12-10)
Gianluca invia le clip; io le monto con ffmpeg e le animazioni HTML:
1. **Sincronizzazione** dei take con il colpo di ciak (picco audio) o con i marcatori di "Segna".
2. **Taglio** sulla struttura del punto 2, con stacchi sulle battute e transizioni sull'azione.
3. **Effetti sul video** (zoom/espansione del riquadro, sfocatura del fuoco, time-lapse ×12) e **sovrapposizione** del kit.
4. **Audio**: ambiente dei telefoni dove serve e musica sintetica a 120 BPM con gli effetti (scatto, flash, ciak).
5. Consegna di una **v1 da rivedere**, poi le correzioni (come per i reel 01–05).
**Limiti da sapere:** non posso guardare il video in movimento, controllo fotogrammi a campione e livelli audio; quindi la tua revisione resta indispensabile. Per i file: meglio mandare solo i take scelti (60–90 s per camera) in 1080p verticale; se pesano troppo, mandane una copia più leggera e tieni gli originali. Le clip restano nella sessione: niente dati sensibili a schermo.

## 4. Come si gira (scheda in `../documenti/scheda-riprese-ufficio.md`)
- Una **sessione unica di ripresa continua** con tutte le camere in REC dalla regia: **2–3 take da 60–90 s** in cui fai davvero ciò che mostri (lavori al PC, la stampante stampa).
- All'inizio **un colpo di ciak** (anche a mano davanti alle camere) e, durante il take, il pulsante **"Segna"** della regia a ogni azione importante: i marcatori restano in tutte le clip e aiutano il montaggio.
- Tutte le clip arrivano nella cartella del PC (nome per camera): si montano insieme.

## 5. Due versioni possibili dello stesso girato
- **Versione "salti di camera"** (questo piano): un solo flusso temporale, si salta da una camera all'altra.
- **Versione "multi-vista"**: split screen con le quattro camere insieme, poi una si espande: ottima per il reel 07 o per una variante breve da ~12 s.

## 6. Da decidere con Gianluca
1. Quanti telefoni/dispositivi puoi usare come camere (4 o 3)? E quale fa da regia (PC o iPad)?
2. Come sono disposti PC e stampante (vicini o in due angoli)? Serve la panoramica che li contenga entrambi?
3. Volto in video: sì o no (cambia la camera D)?
4. Dove prendiamo lo schermo della regia: registrazione del prototipo oggi o interfaccia finale più avanti (consigliato: girare ora l'ufficio e aggiungere la regia quando l'app è finita)?
5. Vuoi che prepari subito il **kit di transizioni** (clip con trasparenza) per montare con i tuoi strumenti?

## 7. Credibilità e cautele
- Il reel mostra il sistema in uso: va girato con **l'app funzionante** e pubblicato quando è completa (regola già decisa). Non mostrare funzioni non ancora esistenti.
- Niente dati sensibili sullo schermo del PC, nomi di clienti, password o file privati.
- Se compaiono altre persone, serve il loro consenso.
- Il sonoro delle camere è quello dei telefoni (rumore ambiente, stampante); la musica va aggiunta in montaggio (anche con l'audio sintetico del progetto).

---

## 8. Schema reale delle camere (da Gianluca, 2026-12-11)

Sostituisce le 4 camere ipotizzate al §1. Le **camere sono 5**, la **regia è il PC** sulla scrivania.

| Camera | Dove | Cosa mostra | Ruolo nel reel |
|---|---|---|---|
| **Cam 5** | angolo alto, vista d'insieme | tutto l'ufficio, lui alla scrivania | apertura e ritorno (panoramica) |
| **Cam 3** | angolo alto opposto | scrivania, regia, stampante sullo sfondo | seconda panoramica, lui che entra/si muove |
| **Cam 1** | zona montaggio (scrivania nera, microfono) | PC e lavoro al computer | focus "PC" |
| **Cam 2** | zona CNC 2D | la macchina in lavorazione | aggancio alla serie CNC 2D |
| **Cam 4** | stampante 3D | la stampa | focus "stampante" |

Note di montaggio: 5 camere = oltre il piano gratuito (4), quindi nel reel/caption niente "gratis"; il limite reale è da verificare con Sistema (checklist). Le due viste alte (5 e 3) vanno usate come apertura e come "respiro" tra i salti; la regia (schermo PC) si inserisce quando l'app è finita. Serve la stessa durata di registrazione su tutte con ciak iniziale per la sincronia.

### 8b. Aggiunte di Gianluca (2026-12-11, più tardi)
- **Cam 6 dal punto della regia**: inquadra Gianluca che, dal PC, inquadra i QR delle camere. Camere totali = 6 (oltre le 4 del gratuito, entro le 8 del limite attuale).
- **Transizioni "POV 3D"**: lo studio sembra uno spazio 3D e il punto di vista entra nelle varie camere, per far capire che le riprese sono quasi simultanee. Realizzazione prevista (senza ricostruzione 3D vera): sulla panoramica zoom/spinta verso la posizione della camera con motion blur, icona camera + cono di vista come nei suoi disegni, poi l'immagine della camera arriva con zoom-out che combacia. Prima si prova su due fermi immagine, poi sulle riprese vere.
- **CNC 2D**: se i video del progetto non sono pronti prima dell'app, la macchina non compare oppure si oscura con effetto pixel/glitch. Da decidere più avanti.
