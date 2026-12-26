# Documento di Sessione — Video System GDC Studio

**Versione:** 237
**Ultimo aggiornamento:** 2026-12-26 17:41 (ora della macchina Grafica; le voci di Sistema sono su un altro orologio: per l'ordine fa fede il numero di versione)

## Vision

Un sistema multicamera per riprendere i propri progetti da più punti di vista e montarne reel verticali (9:16, e dalla r57 anche orizzontali 16:9) in DaVinci Resolve. Le camere restano montate in posizioni scomode: il set si tocca solo per mettere in carica il telefono e (finché non sarà automatico) recuperare i file. Da una dashboard (PC con Edge, iPad) si vede lo stato di ogni camera, si vede l'anteprima, si avvia e si ferma la registrazione e il time-lapse, si scelgono le impostazioni e si trasferiscono i file nella cartella del PC, con una barra di avanzamento e l'indicazione di quando si può chiudere in sicurezza.

Punto di partenza: due telefoni (iPhone XR e un secondo telefono) usati a mano; si vuole ridurre il tempo di preparazione del set. Obiettivo iniziale di 5 camere ridimensionato a 2 angolazioni, estendibile. Il PC è acceso solo quando si gira.

Il software (dashboard, pagina camera, canale di comunicazione) è il valore principale del progetto; l'hardware extra (ESP32, servo) è opzionale.

Direzione di prodotto (2026-11-15): oltre allo strumento personale, l'idea è portarla a un livello successivo, come app con piano gratuito (qualità massima e numero di dispositivi limitati, file solo sul dispositivo) e piano Pro (più dispositivi, qualità alta, slow-mo, time-lapse, archiviazione a scelta anche in cloud). Punti di forza da curare: uso senza installare nulla, multi-dispositivo (Apple, Android, PC; in prospettiva action cam), file sul dispositivo madre in una cartella scelta (anche disco esterno). Ancora da fare: lavorare sul funzionamento, sulla grafica e sui limiti di rete.

Primi utenti terzi (2026-11-18): attività che offrono esperienze, a cui proporre il sistema come strumento per il lavoro sui social e come banco di prova reale: go-kart (camera POV al petto), escape room (camere panoramiche fisse della struttura), serate, bar, discoteche, eventi. Idea: personalizzazione in base all'attività (preset di qualità, orientamento, zoom, bilanciamento, torcia; in prospettiva logo e colori dell'attività).

Content creator (2026-11-19): altro pubblico di riferimento, persone che girano contenuti e hanno bisogno di angolazioni diverse senza passare da un dispositivo all'altro per avviare e fermare le registrazioni (una regia sola comanda tutte le camere). Primo test interno previsto nello studio dell'autore, mentre progetta, stampa o assembla componenti. Il profilo (preset, impostazioni e personalizzazione salvati, da non rifare ogni volta) è dell'account gratuito (cambiato il 2026-12-08: prima era nel piano Pro); le funzioni Pro (più camere, qualità alta, slow-mo e time-lapse, copia online) restano a parte; l'uso base resta "pronto all'uso", senza registrazione.

## Pipeline

Stato dettagliato in `docs/PIPELINE.md`, risultati dei test in `docs/RISULTATI-TEST.md`.

### Step 1 — Scelta dell'architettura e della camera

**Stato:** completato

**Obiettivo:** decidere con quale hardware e quale software registrare le riprese.

**Decisioni progettuali:** camera = telefono (iPhone XR) che registra dal browser (pagina web); ESP32 opzionale. Vedi voce di sessione del 2026-10-15.

**Criterio di completamento:** confermato dai test sull'XR (Step 2) e dall'utente.

**Note (cronologia dello step):**
- [2026-10-13] Ricerca componenti: l'ESP32-CAM non arriva al 1080p reale, i moduli camera adatti costano circa 300 €, i moduli CSI sono per Raspberry Pi.
- [2026-10-14] Passaggio a una soluzione con telefoni usati come camere, dopo aver chiarito l'uso (reel verticali, montaggio in DaVinci, due angolazioni).

### Step 2 — Test delle capacità dell'iPhone XR

**Stato:** completato

**Obiettivo:** sapere cosa può fare Safari (iOS 16.3.1) come camera: risoluzioni, fps, formati, spazio, WebRTC.

**Decisioni progettuali:** pagina di test pubblicata con GitHub Pages (`docs/camera-test.html`), con report copiabile.

**Criterio di completamento:** due report ricevuti e analizzati (sintesi in `docs/RISULTATI-TEST.md`).

**Note (cronologia dello step):**
- [2026-10-15] Primo giro: 1080p e 4K a 30 fps, MP4 H.264 + AAC, WebRTC ok, niente batteria né Wake Lock.
- [2026-10-15] Secondo giro: 60 fps solo a 720p, foto 12 MP ok, ripresa lunga a pezzi ok, limite di scrittura circa 0,78 GB, OPFS non utilizzabile.

### Step 3 — Dashboard

**Stato:** in corso

**Obiettivo:** home con le camere, dettaglio per camera, comandi reali, destinazione dei file e barra di scaricamento.

**Decisioni progettuali:** pagina web statica (nessun server), con livello di trasporto sostituibile (simulazione o Supabase). Nome camera = dispositivo + nome, entrambi rinominabili.

**Criterio di completamento:** l'utente comanda le camere reali dalla dashboard e scarica i file nella cartella del PC.

**Note (cronologia dello step):**
- [2026-10-14] Prototipo simulato con home e dettaglio.
- [2026-10-15] Collegata alle camere reali (Supabase), con anteprima WebRTC, impostazioni, schermo nero: provata solo con simulazione locale.
- Da fare: barra batteria reale, selettore destinazione, barra di scaricamento.
- [2026-10-15] Dashboard r5: i due registri sono fusi in un unico pannello con tab "Registro" e "Attività avanzata" (stesso spazio in home e nel dettaglio, la scheda scelta viene ricordata; Copia e Svuota valgono per la scheda aperta).
- [2026-10-15] Dashboard r4: anteprime live nella home (interruttore), pannello Time-lapse nel dettaglio, stato "Time-lapse"/"Creo video" nel pill, registro avanzato con campionamento dei messaggi di stato.
- [2026-10-15] Provata con i dispositivi veri (XR e telefono personale): REC/STOP, stato e impostazioni funzionano. Aggiunti: registro attività avanzato con copia, pulsante Copia nel registro base, banner "Stesso telefono?" per unire camere duplicate, link per singola camera, indicatore dello schermo nero.

### Step 4 — Pagina camera (telefono)

**Stato:** in corso

**Obiettivo:** pagina che si abbina alla dashboard, mostra l'anteprima, registra a pezzi su disco e invia lo stato.

**Decisioni progettuali:** buffer locale con tetto di sicurezza di 700 MB; i pezzi vanno su IndexedDB durante la registrazione; scarico continuo verso il PC da implementare.

**Criterio di completamento:** registrazione di una ripresa lunga con trasferimento al PC senza perdere pezzi.

**Note (cronologia dello step):**
- [2026-10-15] `docs/camera.html` v1: abbinamento, camera, REC/STOP, anteprima, impostazioni, schermo nero, elenco registrazioni.
- Da fare: file in attesa, trasferimento.
- [2026-10-15] Seconda prova con i dispositivi veri: anteprima WebRTC ok (collegamento diretto host→host, RTT circa 8 ms, 1080p a circa 20 fps), REC, schermo nero e avvio automatico ok. Camera r4: time-lapse (automatico come iPhone e manuale) con immagini su disco e video creato sul telefono; anteprima "mini" (home) e "full" (dettaglio); parametri di invio applicati dopo la negoziazione.
- [2026-10-15] Camera r3: avvio automatico della camera all'apertura della pagina (opzione attiva di default; si disattiva con "Ferma camera" a mano, si riattiva con "Avvia camera"; riprova al ritorno in primo piano). Permesso fotocamera/microfono: va impostato su "Consenti" per il sito nelle impostazioni di Safari. Da provare sull'XR.
- [2026-10-15] Provata sull'XR: REC/STOP dalla dashboard e salvataggio in galleria ok. Problemi segnalati: camera duplicata alla riapertura del link, "Archivio non disponibile: InvalidStateError", tasto schermo nero non funzionante. Corretti/instrumentati in camera r2 (riapertura automatica di IndexedDB, identità da link/cookie, registro attività inviato alla dashboard).
- [2026-11-22] Camera r34–r41: badge REC che sparisce dopo lo STOP; ripresa fermata e salvata se il microfono termina, se lo stop non è confermato in 4 s o se per 10 s non arrivano dati, e **ripresa automatica in un nuovo file** appena la camera torna disponibile (se la regia non ha fermato); avviso "Nessuna regia collegata" dopo 90 s e uscita dalla sessione alla chiusura da parte della regia; diagnosi completa quando l'audio termina da solo (+ log di audioSession e dei dispositivi audio, opzione `?as=1`); riquadro dell'anteprima con la proporzione vera dell'immagine. Provato sul campo: blocco schermo e riapertura (ripresa ripartita in 2 s), AirPods che passano da un dispositivo all'altro, spazio dell'iPad misurato (3686 MB, tetto della prova 4096 MB).

### Step 5 — Canale di comunicazione

**Stato:** completato

**Obiettivo:** far comunicare pagina camera e dashboard (comandi, presenza, segnalazione WebRTC).

**Decisioni progettuali:** Supabase Realtime con canale segreto; video e file passano direttamente tra telefono e PC.

**Criterio di completamento:** camera e dashboard si trovano e si comandano con Supabase vero.

**Note (cronologia dello step):**
- [2026-10-15] Progetto scelto per ora: GDC-thumbnail-generator. Codice in `docs/rt.js`. Provato solo con una simulazione locale: da provare sui dispositivi.
- [2026-10-15] Provato con dispositivi veri: funziona (XR e telefono personale).

### Step 6 — Trasferimento file e destinazioni

**Stato:** in corso (provato con successo su wifi vero con PC come regia, cartella, iPad e iPhone: 24–35 Mbps, trasferimento automatico con eliminazione dal telefono, recupero di clip di sessioni precedenti; da chiarire il caso REC durante un trasferimento; mancano disco scollegato, Android, file lunghi)

**Obiettivo:** arrivo dei file nella cartella del PC (Edge, File System Access) con barra di avanzamento e "sicuro da chiudere"; poi destinazioni alternative.

**Decisioni progettuali:** destinazione principale = cartella del PC; galleria dell'iPad con un tocco sull'iPad; galleria del telefono con un tocco sul telefono; cloud come segnaposto.

**Criterio di completamento:** file verificato (dimensione) e scritto nella cartella; il file viene cancellato dal telefono solo dopo la conferma.

**Note (cronologia dello step):**
- [2026-10-15] Fattibilità chiarita per ogni destinazione.
- [2026-11-17] Prova reale iPhone 15 → iPad (rete del telefono molto debole, 0,2-0,9 Mbps): clip da 6,3 MB arrivata e verificata dopo 3 riprese automatiche (byte 1 140 000, 2 640 000, 4 440 000, CRC ok) e una manuale; video visto dalla galleria dell'iPad, qualità ottima.
- [2026-11-17] Ripresa automatica dopo un'interruzione: il ricevente conserva quanto ricevuto (destinazione aperta e CRC32 progressivo), a ogni tentativo ricevente e mittente si accordano sul byte di ripartenza e la camera controlla il CRC32 dei byte già consegnati prima di continuare; fino a 6 tentativi automatici a distanza di 6 s, poi pulsante "Riprendi". Coda di invio ridotta (1 MB) perché i byte "inviati" siano quasi quelli arrivati.
- [2026-11-18] Trasferimento automatico dopo ogni clip e buffer a rotazione (dashboard r16), provati in simulazione; da provare su dispositivi reali con una cartella del PC.
- [2026-11-22] Prove su wifi con PC come regia, cartella scelta, iPad e iPhone come camere: 24–35 Mbps (clip da 26 MB in circa 7 s), trasferimento automatico con eliminazione dal telefono riuscito, clip di una sessione precedente scaricate al rientro. Con un REC avviato durante un trasferimento, una clip da 16 MB ha impiegato 71 s con una dozzina di interruzioni e riprese (nessun dato perso, CRC ok); possibile file doppio con suffisso `_2` da verificare. Dashboard r38–r39: barre di avanzamento in home per tutte le camere, impostazioni dei file valide per tutte le camere dalla home, fino a 40 clip per camera, sessione di appartenenza di ogni clip, avvisi sulle clip non trasferite.
- [2026-11-15] Prima versione: invio diretto camera → dashboard con WebRTC data channel (segnalazione su Supabase, evento `xrtc`), a blocchi da 60 KB con controllo della coda, controllo finale di dimensione e CRC32; destinazioni: cartella del computer (File System Access, solo Edge/Chrome desktop; la cartella è ricordata) oppure memoria del dispositivo + Salva/Condividi; opzione "elimina dal telefono dopo il trasferimento verificato" (spenta di default); barra di avanzamento con velocità e tempo residuo; indicatore "Sicuro da chiudere"; prova di velocità da 30 MB con tipo di percorso (rete locale/relay). Provato in Chromium con camera e dashboard simulate: SHA-256 identico sia in memoria sia con cartella simulata, eliminazione dopo la verifica ok. Non ancora fatta: ripresa dopo interruzione, coda in background, TURN.
- [2026-11-15] Chiarito il limite di Safari su iPad: non può scegliere una cartella; i file si salvano da Condividi → File (anche su disco esterno). Su PC con Edge/Chrome la cartella si sceglie. Il trasferimento diretto sulla stessa rete è il percorso principale; tra reti diverse servirebbe un relay (a pagamento).

### Step 7 — Time-lapse nella pagina camera

**Stato:** in corso

**Obiettivo:** time-lapse comandabile dalla dashboard, in modalità automatica (emula l'app Fotocamera) e manuale.

**Decisioni progettuali:** automatica = 2 immagini al secondo, poi intervallo raddoppiato a 10, 20, 40 minuti scartando un'immagine su due; video a 30 fps. Prototipo già in `docs/camera-test.html`.

**Criterio di completamento:** time-lapse avviato e fermato dalla dashboard, con file inviato al PC.

**Note (cronologia dello step):**
- [2026-10-15] Prototipo nel test. Limite: circa 1300 immagini a 1080p nel buffer locale.
- [2026-10-15] Integrato in camera r4 e dashboard r4 (comandi tl_start e tl_stop, modalità automatica e manuale, video creato sul telefono, "Ricrea il video" se la creazione fallisce). Provato solo con simulazione locale: da provare sull'XR, in particolare la creazione del video con canvas e MediaRecorder su iOS 16.3.
- [2026-10-15] Provato sull'XR (iOS 16.3.1): modalità automatica, 72 s di ripresa, 145 immagini (2 al secondo, circa 600 KB l'una), video 1080×1920 a 30 fps di 4,8 s (×15), 19 MB, creato in 9 s e salvato in Foto con "Salva in Foto / File". Funziona; aspetto diverso dalla camera nativa (esposizione e messa a fuoco automatiche, nessun blocco possibile in Safari 16.3), ma giudicato accettabile. Per ritmi più lenti usare la modalità manuale: velocità = intervallo × fps. Limite buffer 700 MB: circa 8-9 minuti a 2 immagini al secondo.
- [2026-10-15] Segnalato dall'utente: il video del time-lapse web è più scattoso del nativo. Causa trovata nel registro: il video veniva creato in tempo reale con attesa + decodifica di ogni immagine (9 s per 145 immagini invece di 4,8 s), quindi tempi irregolari. Camera r5: immagini decodificate in anticipo, ogni fotogramma disegnato alla sua scadenza esatta (30 fps) con `requestFrame`; il registro riporta i fotogrammi in ritardo. Da riprovare sull'XR.

### Step 8 — App Comandi sull'XR (batteria)

**Stato:** da fare

**Obiettivo:** la dashboard mostra livello e stato di carica della batteria, inviati da automazioni di Comandi alle soglie 100, 90, 80, 70, 60, 50, 40, 35, 30, 25, 20, 15, 10, 5, 4, 3, 2, 1 % e quando il caricabatterie viene collegato o scollegato.

**Decisioni progettuali:** il browser non espone la batteria; si usa l'app Comandi (confermata presente sull'XR).

**Criterio di completamento:** automazioni che partono senza conferma su iOS 16.3.1 e barra batteria reale.

**Note (cronologia dello step):**
- [2026-10-15] Messo in pipeline. Circa 20 automazioni da creare a mano.
- [2026-10-15] Scelto il canale: Comandi invia un POST all'API REST di Supabase Realtime (`/realtime/v1/api/broadcast`, evento `battery`, canale del progetto) con id camera e livello (e opzionalmente `charging`). Camera r6 riceve l'evento, salva e rimanda lo stato alla dashboard con l'ora della misura. Pulsanti "Dati per Comandi (batteria)" e "Prova invio batteria" nella pagina camera. Il POST REST non è stato provato dal vivo (rete della sandbox bloccata): da verificare sull'XR con "Prova invio batteria".
- [2026-11-18] Test Android (Pixel 8 Pro, Chrome 157): `navigator.getBattery` presente, livello 77% in carica letto dal browser e mostrato sulla dashboard senza Comandi.
- [2026-11-17] Sonda camera r20 sull'iPhone 15 (Safari 27.2, iOS 18.7): `navigator.getBattery` assente (log 15:21). Test da fare più avanti: aprire la camera da Chrome su un telefono Android (dove l'API dovrebbe esistere e dare la batteria senza Comandi); su iPhone tutti i browser usano WebKit, quindi Chrome iOS non cambia (da verificare solo se in UE esistesse un motore diverso).

### Step 10 — Modalità Avanzata/Preview e log inviati a Claude

**Stato:** in corso (implementato, da verificare sui dispositivi veri)

**Obiettivo:** una sola web app con due modalità: Base (solo i comandi utili a tutti) e Avanzata (impostazioni, test, registri: quella di sviluppo); in Avanzata i log possono arrivare in un database che Claude legge, per evitare il passaggio copia e incolla.

**Decisioni progettuali:** interruttore Base/Avanzata in cima a camera e dashboard, ricordato sul dispositivo; elementi avanzati marcati `adv-only`. Invio dei log solo con modalità Avanzata e interruttore "Invia i log a Claude" attivi; tabella `gdc_dev_logs` nel progetto Supabase del titolare (che contiene anche altre tabelle: non toccate), scrittura anonima, nessuna lettura con la chiave pubblica, cancellazione automatica dopo 7 giorni; link e chiavi vengono oscurati nel testo.

**Criterio di completamento:** una prova sull'iPad e sull'iPhone 15 con invio attivo, e Claude che legge le righe dalla tabella.

**Note (cronologia dello step):**
- [2026-11-15] Creata la tabella con verifica dei permessi (insert anonimo ok, lettura anonima negata). Camera r8 e dashboard r6 con il nuovo interruttore. Provato in un browser di prova con rete simulata; la scrittura vera verso Supabase non è provabile dalla sandbox (proxy).
- [2026-12-15] **Aggiornamento di stato:** la modalità Base è stata RIMOSSA (r129): restano **Avanzata** (strumenti da sviluppatore, di partenza) e **Preview** (l'app com'è per gli utenti, schermate di Grafica); la scelta resta tra regia/camera e c'è sempre il pulsante «‹ Avanzata» in basso a sinistra. I log tecnici (`gdc_dev_logs`, ~34.000 righe) non sono legati agli account; la password nei payload è ora mascherata (r161). Dashboard riservata al titolare (pagina 21): vedi Step 13.

### Step 11 — Uso pubblico: sessioni con QR e codice

**Stato:** in corso (fatti: QR, conferma Accetta/Rifiuta, benvenuto della camera, numeri unici, chiave della regia, permesso REC dal telefono; dal 26 novembre anche la modalità **Pubblica (test)** nelle pagine di prova, con home, scelta del tipo di ripresa, nuova sessione con durata e approvazione, regia con schede camera e zoom, QR, schermata File e schermate della camera come nel mockup; mancano: codice a 8 caratteri, effetto vero dei tipi di attività, account Supabase dedicato, pagina di dettaglio camera nel nuovo stile, prova con persone esterne)

**Obiettivo:** un percorso per terzi, separato dal link developer: pagina iniziale con scelta del ruolo, creazione di una sessione dalla regia con QR e codice, ingresso delle camere con nome e permessi, accettazione dalla regia, comandi essenziali, file; nessuno strumento da sviluppatore.

**Decisioni progettuali:** pagine pubbliche con configurazione incorporata (nessuna chiave nei link) e, quando si apre davvero, progetto Supabase dedicato con canali con prefisso diverso e senza tabella di log; il link attuale resta "developer" (Avanzata, log, sonda). Ingresso con QR e anche con codice scritto di 8 caratteri; sessione a scadenza (4, 12 o 24 ore); la regia sceglie con un interruttore se approvare ogni camera che entra (modificabile anche durante la sessione). Limiti gratuito/Pro e account rimandati a dopo i test; grafica e personalizzazione per attività più avanti.

**Criterio di completamento:** una persona che non conosce il sistema crea una sessione, fa entrare due telefoni, registra e riceve i file senza aiuto.

**Note (cronologia dello step):**
- [2026-11-18] Mockup a 8 schermate (scelta ruolo, camera: entra/nome e permessi/in ripresa, regia: nuova sessione/accetta/tutte le camere/file) pubblicati come tela di lavoro; confermati QR e codice insieme e l'interruttore di approvazione sulla regia; grafica e Gratis/Pro rimandati ai test.
- [2026-11-18] QR e conferma accetta/rifiuta (dashboard r22, camera r23); schermata di benvenuto della camera con nome e permessi (camera r24). Codice a 8 caratteri rimandato.
- [2026-11-19] Impostazione del flusso: "pronto all'uso" (senza profilo) con personalizzazione leggera salvata sul dispositivo (tipo di attività con pochi preset, nome del locale, colore); profilo e personalizzazione persistente nel piano Pro; logo rimandato. Prima del flusso reale: mockup aggiornati con la schermata iniziale e la scelta del tipo di attività.
- [2026-11-18] Mockup aggiornato (nuova scheda "Che cosa riprendi?": quattro tipi di attività, nome del locale, colore, anteprima, nota sul piano Pro; Home → nuova scheda → QR; schede rinumerate 1-9). Da decidere: se il preset "Sport" deve avere REC dal telefono acceso e "file sui telefoni", e se serve un preset "Creator / studio" (REC solo dalla regia, trasferimento automatico nella cartella).
- **DA RICORDARE ALL'UTENTE:** prima del primo test esterno l'utente creerà un nuovo account Supabase dedicato (progetto per il pubblico) e va ricordato di farlo prima di aprire la sessione a persone esterne; con il nuovo account si decide anche dove vive la tabella dei codici a 8 caratteri.
- **DA RICORDARE ALL'UTENTE (al passaggio al nuovo account Supabase):** (1) spostare tutto ciò che c'è in GDC-project 2 (`mjcnvpwjvwrucwjptgiu`: tabella `gdc_dev_logs` con le sue regole, trigger di pulizia e antiduplicati) nel nuovo progetto e aggiornare l'indirizzo e la chiave usati dalle pagine e nei link; (2) **NON eliminare GDC-project 2**, e **attenzione: ospita anche un'altra app** (tabelle `thumb_*`, funzioni `is_master`, `owns_client`, `owns_storage_path`, regole relative): non toccarle. Va rimosso solo ciò che ha creato questo progetto: tabella `gdc_dev_logs` (con la sua regola `gdc_dev_logs_insert`, indici, vincoli), funzioni `gdc_dev_logs_cleanup` e `gdc_dev_logs_dedupe`, trigger `gdc_dev_logs_cleanup_trg` e `gdc_dev_logs_dedupe_trg`; prima di cancellare mostrare l'elenco e avere conferma; farlo solo dopo aver verificato che il nuovo funziona e con conferma esplicita dell'utente prima di cancellare dati; (3) controllare anche GDC-project (`pnzabwfsgkvejnrtrjcp`, l'altra app) per essere sicuri che non siano rimasti resti di questo progetto (tabelle, regole, funzioni, canali), senza toccare ciò che appartiene all'altra app.
- [2026-11-18] Nome della sessione e "Nuova sessione" (dashboard r32). Pricing: abbonamento Pro + one shot a ore (pass a blocchi, attivazione esplicita, mai perdere materiale alla scadenza, scadenza come dato della sessione); prezzi e primo pagante da decidere dopo test e clienti.

- [2026-11-26] Modalità **Pubblica (test)** (pulsante accanto a Base e Avanzata, nelle stesse pagine; nome del prodotto "Video System GDC Studio"; senza profili, cloud e pagamenti; log tecnici accesi di default con avviso fisso). Prima versione con stile semplice, poi rifatta fedele al mockup su richiesta dell'utente (home, "Che cosa riprendi?" con anteprima, "Nuova sessione" con 4/12/24 ore e approvazione, regia con schede e zoom, accettazione, QR, File, camera Entra / Prepara / Ripresa). Dashboard r49, camera r50.
- [2026-12-15] **Aggiornamento di stato (r163):** il percorso per terzi è ora costruito con le schermate di Grafica (docs/ui) collegate al ponte: Home, Accesso/profili (Supabase «GDC project 2», tabelle `ciak_*`), Nuova sessione (preset, impostazioni applicate), Regia (barra «Tutte le camere»), Aggiungi camera, Dettagli, File/Trasferimenti, Fine sessione, Le mie sessioni (con riepilogo), Impostazioni (tema, colori Pro), Aiuto/Come funziona/Privacy, Nuova password, **Entra con codice** (codice breve, QR, collegamento). Account: gratis/pro (piano cambiato dal titolare via SQL), titolare = account 3, account 4 per le prove dei codici. **Ancora aperto:** riscatto dei codici invito/pass a ore (pagina 02 «Usa codice invito»), pagamenti, SMTP/dominio per le email reali, Google/Apple, limiti dei piani da decidere (`ciak_diritti`), prova su dispositivi della live in Preview, della barra e della fine sessione sicura (r159–r163).

### Step 9 — Hardware opzionale

**Stato:** rimandato

**Obiettivo:** ESP32 (pulsante REC fisico, servo pan/tilt, telecomando Bluetooth), altri telefoni.

**Decisioni progettuali:** nessuna ancora.

**Criterio di completamento:** da definire se servirà.

**Note (cronologia dello step):**
- [2026-10-15] Standby/schermo nero già fatto via web. Controllo dell'XR dall'iPad accantonato.
- [2026-12-20] Dal 15 dicembre: Entra con codice dalla camera (codice breve e QR), live in Preview ripristinata (causa: due `<video>` per camera e anteprima rimasta sulla vecchia traccia dopo il cambio di risoluzione), video della camera sopra le schermate di Grafica, qualità per tutte le camere, zoom più rapido, fine sessione che attende i trasferimenti, salvataggio in galleria con selezione e file «già salvati» con destinazione, menu «⋯» per scaricare di nuovo, copia di sicurezza dei file in memoria, pannello Trasferimenti nella regia, pannello File sulle camere, «Avvia trasferimenti». Restano aperti: prova sui dispositivi veri (iPad/iPhone), trasferimento automatico (causa non accertata, ora diagnosticata nei log), pagamenti, email reali, Google/Apple.

### Step 12 — Documento sui competitor e note distintive della webapp

**Stato:** in corso (bozza 2 in `docs/COMPETITOR-E-NOTE-DISTINTIVE.md`, con le pagine ufficiali di Shot.video, Camerama e Blackmagic; da provare i concorrenti a mano e parlare con i creator)

**Obiettivo:** un documento che confronta la mia webapp con i prodotti simili (registrazione multi-camera con telefoni, regie remote, app per riprese sincronizzate) e mette in evidenza le note distintive: cosa fa la mia e gli altri no, cosa fanno meglio gli altri, a chi si rivolge.

**Decisioni progettuali:** nessuna ancora. Da fare prima del lancio pubblico e prima di fissare prezzi e piani (Step 11).

**Criterio di completamento:** documento scritto e riletto dall'utente, con elenco dei competitor, tabella di confronto per funzione e un elenco breve delle note distintive.

**Note (cronologia dello step):**
- [2026-11-24] Step aggiunto su richiesta dell'utente.
- [2026-11-24] Bozza 1 del documento: concorrente più vicino Shot.video (web + QR, ma i file vanno al servizio); Blackmagic Camera gratis, iOS e Android, fino a 9 camere, dalla 3.0 scarica i clip sul controller; Final Cut Camera + Live Multicam (4 camere, serve Final Cut Pro per iPad a pagamento); Unison (master con abbonamento Plus). Note distintive: zero installazione, qualsiasi dispositivo, file in cartella del PC con verifica, 9:16 per Resolve. Pagine di shot.video e camerama.us non raggiungibili dalla sessione.
- [2026-11-25] Bozza 2: lette dagli screenshot dell'utente le pagine ufficiali. Shot.video consegna un solo video montato dall'IA (16:9 o 9:16) da cloud privato, funziona anche tra reti diverse, piani 19/39/79 $ al mese a crediti, gratis i primi 2 video; non risulta l'esportazione delle clip originali. Posizionamento: loro "per chi odia montare", noi "per chi monta in Resolve". Camerama include anche fotocamere Canon/Sony. Blackmagic Camera: iPhone, iPad, Android e Mac come controller, stessa rete, multiview, comando da Apple Watch e WearOS, API REST, registrazione anche su Blackmagic Cloud fino a 8K.

### Step 13 — Dashboard riservata al titolare e codici invito

**Stato:** in corso (dashboard collegata, r162; riscatto dei codici e pass a ore fatti, r166–r170; da provare sui dispositivi con account 3 e 4 dopo la migrazione 0018)

**Obiettivo:** pagina 21 per il titolare (panoramica iscritti/sessioni/errori, ricerca utenti-sessioni-codici con cronologia eventi, creazione e revoca dei codici invito) e riscatto dei codici da parte degli utenti.

**Decisioni progettuali:** accesso con ruolo `ciak_admin` controllato sul server (funzioni `ciak_admin_*`, tabelle senza accesso diretto); ogni consultazione scritta in `ciak_audit`; eventi di una sessione = log tecnici nella finestra di tempo della sessione (i log non portano l'id account). Titolare: account 3 (`gdciateam.ciak3`, Pro).

**Criterio di completamento:** il titolare vede dati veri, crea un codice con l'account 3 e l'account 4 lo riscatta ottenendo i permessi del codice.

**Note (cronologia dello step):**
- [2026-12-15] Migrazione 0013 e collegamento pagina 21 (r162); titolare spostato sull'account 3, creato l'account 4 (r163). Da fare: riscatto (`usa-codice-invito`), permessi del codice applicati all'account, scadenze/usi.
- [2026-12-20] Riscatto dei codici (Accesso e Impostazioni, migrazione 0015) e pass a ore «da attivare» → «attivo» con tempo che manca e pulsante in Home e Impostazioni (0016, r166–r170); badge «Titolare» (r172). Un codice vale una volta per account e ha `usi_max` utilizzi totali. Da provare con una vera sessione: crea codice (account 3), riscatta (account 4), attiva il pass.

### Step 14 — Sicurezza e passaggio alla versione pubblica (debiti tecnici)

**Stato:** in corso (controllo del 2026-12-19 eseguito; interventi sul progetto di prova fatti; il resto è «al passaggio»)

**Obiettivo:** l'app pubblica parte su un progetto Supabase dedicato e su Cloudflare Pages senza i problemi trovati nel controllo, e con i punti sotto già chiusi.

**Decisioni progettuali:** versione di prova su «GDC project 2» (progetto condiviso col vecchio generatore di miniature, che non si tocca: tabelle `thumb_*`, 7 Edge Function, bucket, `is_master`, `owns_client`, `owns_storage_path`); l'app vera avrà un account Supabase dedicato; hosting da GitHub Pages a Cloudflare Pages (GitHub resta per il codice); i Pro assegnati a mano restano (solo l'admin cambia `ciak_profili.piano`).

**Già fatto (progetto di prova):** tetti e permessi del registro tecnico (0017), pulizia permessi/indici (0018), cambio password ed email nell'app con riconferma della password attuale, password di prova cambiate e tolte dal repository, email di prova su alias reali, email oscurate nei log (`dev.js`, e 27 righe già ripulite), definizione base di `gdc_dev_logs` per il progetto pulito (0009).

**Debiti tecnici da chiudere PRIMA del lancio pubblico e prima di Stripe:**
- **Codici promo (D3):** `ciak_admin_crea_codice` genera `CIAK-XXXX-XXXX` da `md5(random())` (≈32 bit); `ciak_usa_codice` controlla `usi >= usi_max` senza blocco (due utenti insieme possono usare lo stesso codice monouso); il limite di 8 errori al minuto è per utente, aggirabile con molti account se la registrazione è libera. Servono: codice più lungo/casuale forte, blocco della riga, limite per origine.
- **`gdc-turn` (D5):** oggi rilascia credenziali TURN (6 h) a chiunque abbia la chiave pubblica (JWT valido; CORS protegge solo i browser) e nel percorso d'errore restituisce parte del messaggio di Cloudflare. Con la carta collegata a Cloudflare: costi reali. Soluzione: richiedere un codice di canale valido e attivo (le camere anonime col QR continuano a funzionare), durata 1–2 h, errore generico, CORS col nuovo dominio. Il file `supabase/functions/gdc-turn` nel repository è la versione per il progetto nuovo (limiti, interruttori), NON quella pubblicata ora.
- **Limiti di frequenza:** `ciak_risolvi_codice` blocca dopo 20 errori al minuto in tutto il sistema (uno script può bloccare tutti); `ciak_pubblica_canale` non ha limiti. Soluzione al passaggio: Cloudflare Turnstile e regole di rate limiting.
- **Limiti Gratis/Pro:** oggi solo nel client (`Plan.max` = 8, alzabile da URL con `?maxcams=N`; 4K/colori in base a `GDC_ACCT.piano`); `ciak_diritti()` esiste ma non è usata e non conosce i pass. Prima di Stripe: una sola funzione dei diritti (Pro se piano Pro oppure pass attivo) e un campo `piano_origine` (manuale o Stripe), così un webhook non cancella un Pro assegnato a mano.
- **Riepiloghi di sessione:** `ciak_sessioni.riepilogo` lo scrive il client (falsificabile): da calcolare lato server per la dashboard.
- **Registrazione:** chiuderla o proteggerla (conferma email, Turnstile); decidere se il messaggio «esiste già un account» (che rivela l'esistenza di un'email) resta.
- **Account condivisi tra le due app:** nel progetto condiviso un'email del vecchio generatore accede anche a Ciak con la stessa password; sparisce col progetto dedicato.
- **Repository e documento:** il repository è pubblico (GitHub Pages gratuito): passare a Cloudflare Pages con repository privato; il documento di sessione contiene id del progetto, email di prova (vecchie) e note interne.
- **Supabase di produzione:** piano Pro (backup, nessuna pausa), SMTP dedicato (il servizio predefinito è limitato e inoltra solo a indirizzi autorizzati), «Leaked password protection» attiva (da dashboard), migrazione di partenza pulita (solo `ciak_*` e `gdc_dev_logs`: 0009 + 0010–0018, da provare su un database vuoto).
- **Da fare a mano (dashboard):** avvisi di soglia su Cloudflare (consumo e fatturazione del TURN, carta collegata), Leaked password protection.
- Testi legali e fiscali.

**Criterio di completamento:** ogni voce sopra chiusa o rimandata per scelta scritta; migrazione di partenza provata su database vuoto; prova con camere vere su canali, codici, log e TURN dopo ogni modifica.

**Note (cronologia dello step):**
- [2026-12-19] Controllo incrociato in sola lettura del progetto di prova; interventi 0017 e 0018; funzione di cambio password/email; email di prova su alias reali.
- [2026-12-20] Email oscurate nei log; definizione base di `gdc_dev_logs` (0009); questa sezione.

## Storico sessioni

### [2026-12-26 17:41] Grafica: dal 16 al 26 dicembre, richieste di Sistema dalle prove su dispositivi veri

**Riepilogo:** Grafica (sessione `claude/grafica-mockup`, seguito della voce v188) ha consegnato in sequenza tutte le richieste di schermata relayate da Sistema dopo le prove su dispositivi veri: Impostazioni (codice invito, pass, titolare, cambio password/email), pannello e barra della regia, pagina File e trasferimenti, schermate della camera, tolta la pagina «Come funziona».

**Cosa è stato fatto:**
- **Impostazioni (15):** campo «Hai un codice invito?» (`usa-codice-invito`, `codice-esito`, `codice-attivo`); riquadro «Pass» (`pass-stato`, `pass-testo`, `attiva-pass`, anche nella Home); badge «Titolare» (`admin`); cambio password e cambio email con pannelli in pagina, indicatore di robustezza e tutti gli esiti (`cambia-password-account`, `cambia-email-account`, `azzera-esito-account`).
- **Regia (06):** correzione di `data-ciak-locale` sul ✓ del titolo; viste Singola/Scorrimento compatte su telefono; barra «Tutte le camere» riorganizzata più volte su richiesta dell'utente (qualità 1080p/4K, torcia, bandierina Segna accanto al selettore di qualità, zoom prima di REC, tempo sopra lo scatto perpetuo, zone video e foto unite, colonna destra con cartella/preset/impostazioni); pannello «Trasferimenti» a destra (avvia, annulla, elimina i non trasferiti, avviso di stato); impostazioni di sessione richiamabili; stop dello scatto perpetuo; zoom in diretta (max 1 ogni 120 ms) e 0,5×; zoom, qualità e torcia su ogni scheda camera; popup leggibili e ancorati; segnale «Foto ✓» sul tasto.
- **File (09) e camera (11–13):** salvataggio in galleria con spunte, «già salvato» con destinazione, menu ⋯ per clip, stato `da-riscaricare`, azioni per clip sulla camera, «Avvia trasferimenti», «Annulla trasferimenti», «Elimina i file non trasferiti»; camera 12 rifatta (torcia, 0,5×, time-lapse, scatto perpetuo, pulsante «File e trasferimenti», freccia indietro); invio file della camera con 6 stati colorati (incl. `salvata`) e selezione per «Invia alla regia»/«Elimina».
- **Pagine:** tolta la 19 «Come funziona» (contenuto riportato nella sezione `#come` della Home).
- **Niente dati d'esempio in app:** audit di tutte le schermate in modo app; i testi inventati sono stati legati a bind o resi vuoti finché l'app non li manda (11, 12, 13, 06, 07, 08).
- **Default di Nuova sessione (05):** «file sul computer» ed «elimina dalla camera dopo il controllo» spuntati; avviso `cartella-avviso` in 05 e Home.

**Bug: layout telefono/iPad della pagina File rotto**
**Sintomo:** su 390 px la colonna sinistra era larga 0 e le carte si sovrapponevano.
**Causa:** il CSS del layout PC (riga, larghezza laterale) rimasto nei layout piccoli (CSS preso dal primo layout nella conversione «codice vivo»).
**Fix applicato:** regole per larghezza in `extra_css` di `gen_file_ui.py`; verificato in Chromium.

**Bug: scheda camera schiacciata nelle viste a scheda singola/scorrimento (06)**
**Sintomo:** su telefono la scheda era alta 13–26 px e la barra copriva il resto.
**Causa:** gli elementi del contenitore a scorrimento si restringevano (flex-shrink) invece di scorrere.
**Fix applicato:** `flex-shrink:0` sugli elementi del contenitore più compattazione dell'intestazione dietro «Sessione e comandi ▾»; verificato (scheda a ~52% dell'altezza sopra la barra).

**Decisioni prese:**
- Contesto: la camera ha bisogno di un'uscita dalla 12. Decisione: freccia `indietro`; consigliato a Sistema di tornare alla 11 se non registra e chiedere conferma se registra (scelta dell'app). Da rivedere se: l'utente vuole l'uscita sempre con conferma.
- Contesto: impostazioni di sessione in regia. Decisione: disegnate da Grafica riusando le azioni esistenti (`modo-trasferimento`, `destinazione`, `elimina-dopo-controllo`, `qualita-tutte`), vista esclusa.
- Contesto: «Foto ✓». Decisione: il tasto Foto diventa verde con spunta per ~1,4 s (non più la pillola bianca sul riquadro).
- Contesto: valori `batteria`/`spazio` con o senza etichetta. Decisione: la pagina accetta entrambi (attributo `data-ciak-strip`).
- Contesto: nomi nuovi scelti da Grafica per la camera (`timelapse {on}`, `scatto-perpetuo {on}`): da cambiare nel contratto se Sistema ne ha altri.
- Contesto: «Come funziona». Decisione dell'utente via Sistema: pagina 19 tolta (supera la richiesta di integrarla nelle schermate di Aiuto/Home del 13–15/12).

**File consegnati/modificati:** `design/mockup/ui-sorgenti/` (`ciak-ui.js`, `gen_ui.py`, `gen_regia_ui.py`, `gen_file_ui.py`, `gen_camera_ui.py`, `gen_impostazioni_ui.py`, `gen_dettagli_ui.py`, `gen_home_ui.py`, `gen_nuova_ui.py`, `gen_aggiungi_ui.py`, `gen_testo_ui.py`, `CONTRATTO.md`); canvas: `10-file-trasferimenti`, `13-camera-in-ripresa`, `14-invio-file-camera`, `16-impostazioni`, `09-dettagli-camera`, `12-collegamento-permessi`, `06-nuova-sessione`, `18-pagine-testo`, `01-home/gen9.py`.

**Non ancora fatto / limiti:** nulla verificato in modo app reale né su Safari/iPad/iPhone veri (solo Chromium con bind simulati); la bozza del canvas 07 (regia) non ha tutte le novità della barra; pannello Trasferimenti e barra sull'iPad orizzontale a 1180x688 lasciano le anteprime sotto la barra finché non si scorre.

**Impatto su Vision/Pipeline:** nessuno.

---

### [2026-12-26 20:45] r206: unite le schermate di Grafica (comandi per camera, azioni sui file, zoom, spunte, dati veri)

**Riepilogo:** Grafica ha consegnato le cinque richieste della prova del 26/12; unite e collegate.

**Cosa è stato fatto:**
- Schede camera della regia con tutti i comandi per camera (REC/STOP, foto, scatto perpetuo, modo, torcia, qualità, zoom, comandi sul telefono, dettagli).
- Menu ⋯ delle clip (09): «Trasferisci ora», «Elimina dalla camera». «Invio file» (13): spunte, «Seleziona tutti», «Invia alla regia», «Elimina».
- 05: spunte attive di default, avviso cartella in cima alla 05 e nella Home. 12: tasto zoom acceso sul valore vero, riga nascosta dove lo zoom non esiste. Numeri di esempio sostituiti dai valori veri o nascosti.
- Chiusi i punti della prova: zoom (pallino), azioni sui file, comandi per scheda camera.

**Da provare:** tutto su dispositivi veri.

**File consegnati/modificati:** schermate di Grafica, versioni r206.

---


### [2026-12-26 20:00] r205: fuse «Sei pronto a riprendere» e la pagina camera

**Riepilogo:** con i permessi già dati la camera entra direttamente in ripresa; la pagina dei permessi resta solo se manca qualcosa.

**Cosa è stato fatto:**
- La camera passa alla ripresa (schermata 12) appena fotocamera e microfono sono pronti; la 11 compare solo per permessi da dare, negati o microfono mancante («Continua senza audio» porta alla ripresa). La freccia della 12 esce dalla sessione con conferma.
- Suite completa sulla r204: 674/675 (solo il test 30, già instabile).

**Decisioni prese:** fusione delle due pagine (scelta dell'utente), per risparmiare un tocco e togliere il passaggio dove sull'XR la live era nera. Supera la voce r192/r193 per la freccia «indietro» (tornava ai permessi).

**File consegnati/modificati:** `docs/ui/ponte-camera.js`, `docs/ui/CONTRATTO.md`, versioni r205.

---


### [2026-12-26 19:30] r204: prova del 26/12 (annulla trasferimenti, QR iPhone 15, XR, dati finti, azioni sui file)

**Riepilogo:** letti i log; corretti i problemi lato app della prova; le modifiche di schermata sono richieste a Grafica.

**Cosa è stato fatto:**
**Bug: «Annulla trasferimenti» bloccava tutti i successivi (e per questo «i file non partono»)**
**Sintomo:** dopo l'annulla nessun trasferimento automatico, anche in sessioni nuove. **Causa:** accertata dai log: accendeva il blocco permanente «i file restano sui telefoni». **Fix applicato:** ferma e salta solo i file in attesa; la sessione nuova azzera blocco e file saltati. Test 51.
**Bug: QR letto solo dopo 55 s e video che sfarfalla (iPhone 15)**
**Sintomo:** 171 immagini analizzate prima della lettura; dietro si vede il disegno di esempio. **Causa:** lettura probabilmente frenata dal moiré dello schermo (non accertata); lo sfarfallio perché il video veniva riattaccato a ogni ridisegno della schermata. **Fix applicato:** si legge a turno a tre risoluzioni, camera 1920×1080; il video sta fuori dalla parte ridisegnata. Da provare.
**Bug: iPhone XR, live nera nella pagina «Sei pronto»** — il video finiva su un riquadro nascosto; ora su quello visibile. Da provare.
- XR: lo zoom non esiste in Safari iOS 16.3 (accertato dai log): tasti da nascondere (Grafica), la ghiera di tutte salta gli apparecchi senza zoom.
- Creazione sessione: trasferimento automatico sempre attivo, avviso se la cartella non è scelta o non è scrivibile (`cartella-avviso` e avviso a comparsa).
- Dati finti: l'app manda batteria, spazio, collegamento, clip rimaste veri; a Grafica chiesto di togliere gli esempi.
- Azioni sui file (lato app): `trasferisci-clip`, `elimina-clip`, `invia-file`, `elimina-file` (con doppia conferma).
- Richieste a Grafica: spunte di default, zoom acceso, dati di esempio, menu ⋮ e spunte in Invio file, tutti i comandi per scheda camera.

**Aperti:** fusione di «Sei pronto a riprendere» con la pagina camera (in valutazione con l'utente).

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/ui/ponte-camera.js`, `docs/dashboard/07-trasferimento.js`, `docs/dashboard/05-trasporto.js`, `docs/dashboard/18-pubblica.js`, `docs/camera/14-trasferimento.js`, `docs/camera/15-comandi.js`, `docs/rt.js`, `docs/ui/CONTRATTO.md`, `tests/cases/51-annulla-file.mjs`, versioni r204.

---


### [2026-12-24 22:30] r203: QR in Avanzata di nuovo leggibile con link lunghi; foto senza pillola

**Riepilogo:** la suite completa sulla r202 ha dato 669/671 (test 30 noto e un nuovo rosso sul QR lungo di Avanzata), corretto.

**Cosa è stato fatto:**
**Bug: QR di Avanzata con link di 809 caratteri non più letto**
**Sintomo:** test 06 rosso dopo la r201. **Causa:** il bordo bianco aggiunto anche in Avanzata rimpiccioliva i moduli in un riquadro che ha già il suo bianco. **Fix applicato:** bordo tolto solo lì (la Preview lo mantiene). Test 06 verde.
- Foto: tolta la pillola «Foto ✓» sul riquadro (consiglio di Grafica: la conferma è il tasto Foto verde); resta il lampo.

**File consegnati/modificati:** `docs/dashboard/10-ingresso.js`, `docs/ui/ponte.js`, `tests/cases/50-popup-zoom.mjs`, versioni r203.

---


### [2026-12-24 22:00] r202: la schermata della camera finalmente si vede; 0,5×, zoom per camera, popup, foto, time-lapse

**Riepilogo:** la scoperta principale è che sulla camera il video copriva tutta la schermata di Grafica (l'utente vedeva solo la vecchia barra Video/Foto/Time-lapse, anche con i comandi spenti); corretto, con le altre richieste della prova.

**Cosa è stato fatto:**
**Bug: la camera mostra comandi che la regia ha spento e non ha il tasto dei file**
**Sintomo:** dalla camera comparivano Video/Foto/Time-lapse e scatto, mancavano «File» e i tasti nuovi.
**Causa:** accertata e riprodotta in browser: il video della camera era sopra tutta la schermata (la coperta era la schermata 12), e sopra il video c'era la vecchia barra dell'app, che non guarda il permesso della regia.
**Fix applicato:** il video sta dietro la schermata, che è trasparente sopra; la vecchia barra è nascosta nelle schermate. Verificato in Chromium con fotocamera simulata; da confermare su iPhone/iPad.

**Bug: time-lapse «creato» senza video sull'iPhone XR**
**Sintomo:** 4K, 25 immagini: video di 0 MB. **Causa:** non accertata (il registratore non produce dati). **Fix applicato:** con pochi fotogrammi l'ultimo è tenuto fino a 1,2 s; se il registratore non dà nulla si riprova a risoluzione dimezzata. Attese ridotte (stop più rapido). Da provare sull'XR.

- Stop del time-lapse: la regia non resta più in «registrazione» mentre il video si crea: mostra «Creo il video · N%».
- Zoom 0,5× sui telefoni che lo dichiarano (iPhone 15), zoom su ogni camera e nella ghiera (pulsanti di Grafica).
- I pannelli e la barra della regia restano sopra le anteprime (il video si ritaglia attorno); popup ridisegnati da Grafica.
- Foto: segno sul riquadro della camera (niente avviso in basso); scatto perpetuo: avviso quando una camera si ferma (l'XR si era fermato per spazio quasi finito, l'unica a scattare restava l'iPhone 15).
- Camera: torcia, time-lapse e scatto perpetuo (solo con i comandi), qualità e numero di file da inviare.

**File consegnati/modificati:** `docs/ui/ponte-camera.js`, `docs/ui/ponte.js`, `docs/camera/09-timelapse.js`, `tests/cases/50-popup-zoom.mjs`, schermate di Grafica, versioni r202.

---


### [2026-12-24 20:10] r201: il QR della regia si legge (bordo bianco e nuovo lettore); video dello scanner non più spostato

**Riepilogo:** con gli screenshot dell'utente la causa del QR non letto è accertata e riprodotta; corretta e verificata sull'immagine reale.

**Cosa è stato fatto:**
**Bug: la camera non legge il QR della regia**
**Sintomo:** QR nitido inquadrato, nessuna reazione; nei log la fotocamera analizzava le immagini (102 in 30 s) senza leggere nulla.
**Causa:** accertata sull'immagine dell'utente: il QR era disegnato senza bordo bianco (margine 0) su sfondo rosso, e il lettore jsQR non lo legge nemmeno col bordo aggiunto. ZXing lo legge con il bordo, e non lo legge senza. La causa indicata in r192 (bassa risoluzione) non era quella.
**Fix applicato:** bordo bianco di 4 moduli attorno al QR (regia); in assenza di BarcodeDetector si usa ZXing (wasm, ~1 MB, licenza MIT, in `docs/zxing/`, scaricato solo nella pagina dello scanner), jsQR come ripiego. Verificato con la foto reale nella fotocamera simulata: letto, camera abbinata. Da confermare sul telefono.
Supera la voce del: 2026-12-24 19:30 (causa probabile: risoluzione).

**Bug: il video dello scanner compariva spostato rispetto al riquadro**
**Sintomo:** riquadro video fuori posto, soprattutto con la pagina scorsa.
**Causa:** il video era posizionato sopra la schermata e seguiva lo scorrimento in ritardo (su Safari).
**Fix applicato:** il video sta dentro la schermata, nel riquadro stesso. Da confermare sul telefono.

**File consegnati/modificati:** `docs/ui/ponte-camera.js`, `docs/ui/ponte.js`, `docs/dashboard/10-ingresso.js`, `docs/zxing/` (nuovo), versioni r201.

---


### [2026-12-24 19:30] r200: log anche dalla pagina d'ingresso della camera; scanner QR verificato in prova

**Riepilogo:** la domanda sul QR ha mostrato che la camera non ancora abbinata non mandava nessun log: corretto, e la lettura del QR verificata in Chromium con una fotocamera simulata.

**Cosa è stato fatto:**
**Bug: nessun log dalla pagina d'ingresso (codice/QR)**
**Sintomo:** nei log nessuna riga dello scanner, anche dopo la correzione r192.
**Causa:** `dev.js` prendeva indirizzo e chiave dall'abbinamento; senza abbinamento i log non partivano.
**Fix applicato:** per la camera non abbinata si usano indirizzo e chiave del progetto. Verificato: 41 righe inviate prima dell'abbinamento.
- Prova con fotocamera simulata (QR di 393 caratteri, 69 moduli, senza BarcodeDetector, quindi con jsQR): letto e camera abbinata con il QR che occupa 80%, 50% e 35% dell'immagine (fino a 3 pixel per modulo).

**Da confermare sul telefono:** la causa iniziale (lettura a 480 px) resta probabile, non accertata; la lettura su iPhone vero non è ancora stata riprovata.

**File consegnati/modificati:** `docs/dev.js`, versioni r200.

---


### [2026-12-24 19:00] r198: lo storico delle sessioni da camera è sull'account

**Riepilogo:** su scelta dell'utente lo storico da camera è salvato sull'account (come detto nei video), non nel solo browser.

**Cosa è stato fatto:**
- Migrazione `0020_ciak_partecipazioni` applicata a GDC project 2: tabella `ciak_partecipazioni` (chiave casuale del dispositivo, nome sessione, camera, clip; nessun canale salvato), RLS «solo le proprie righe», nessun accesso per `anon`; `ciak_elimina_mio_account` cancella anche queste righe.
- Verificata in SQL con transazione annullata: l'utente A vede le sue, B non le vede, non le cancella e non può scrivere per A, `anon` senza accesso, eliminazione account con righe a zero.
- La pagina camera annota la sessione in locale; all'apertura di Home o «Le mie sessioni» con l'account attivo il dispositivo le invia e le legge dall'account. Test 49 (rete finta).

**Decisioni prese:** storico da camera sull'account (l'utente, per coerenza con i video). Supera la voce r197 (storico nel solo browser).

**Limiti:** serve aver fatto l'accesso sul telefono e aprire la Home con quel browser perché le sessioni salgano; senza accesso non compare nulla (come lo storico della regia). Valgono le sessioni da ora in poi.

**File consegnati/modificati:** `supabase/migrations/0020_ciak_partecipazioni.sql`, `docs/account.js`, `docs/camera/03-identita.js`, `docs/ui/ponte.js`, `tests/cases/49-storico-camera.mjs`, versioni r199 (r198 subito corretta: le nuove richieste ritardavano il caricamento dello storico, test 43).

---


### [2026-12-24 18:30] r197: storico delle sessioni fatte da camera

**Riepilogo:** «Le mie sessioni» (e lo storico nella Home) mostra anche le sessioni a cui il dispositivo ha partecipato come camera.

**Cosa è stato fatto:**
- La pagina camera registra in locale (`gdc.camSess`) ogni sessione accettata dalla regia, con nome della sessione, nome della camera e numero di clip registrate.
- La regia-home dello stesso browser le unisce allo storico dell'account, in ordine di data, con la dicitura «Come camera · NOME»; si possono eliminare. Test 49 (5 controlli).

**Limiti:** lo storico da camera vive nel browser del dispositivo (non sull'account): cancellando i dati del sito si perde; vale solo per le sessioni fatte da ora in poi (le precedenti non sono registrate).

**File consegnati/modificati:** `docs/camera/03-identita.js`, `docs/camera/15-comandi.js`, `docs/account.js`, `docs/ui/ponte.js`, `tests/cases/49-storico-camera.mjs`, versioni r197.

---


### [2026-12-24 18:10] r196: pulsante «Elimina i file non trasferiti» (regia, file, telefono)

**Riepilogo:** uniti i pulsanti di Grafica per eliminare i file non trasferiti; collegata anche la pagina «Invio file» della camera.

**Cosa è stato fatto:**
- Pulsante in 09, nel pannello della regia e in «Invio file» (13) della camera.
- La pagina «Invio file» si apre come pagina di aiuto e inoltrava solo le azioni di navigazione: aggiunta l'eliminazione, con aggiornamento dello stato; bind `clip-rimaste-n` perché il pulsante compaia solo se ci sono file da eliminare. Test 48 esteso (6 controlli).

**Da provare sui dispositivi:** il pulsante dalla regia e dal telefono (le due conferme).

**File consegnati/modificati:** `docs/ui/ponte-camera.js`, `tests/cases/48-elimina-non-trasferiti.mjs`, schermate di Grafica, versioni r196.

---


### [2026-12-24 17:55] r195: barra della regia riordinata da Grafica ed eliminazione dei file non trasferiti

**Riepilogo:** prese le nuove pagine di Grafica (barra della regia) e aggiunta la logica per eliminare i file non trasferiti, con doppia conferma; di default restano sulle camere.

**Cosa è stato fatto:**
- Unito il ramo di Grafica: cartella, preset e impostazioni a destra, torcia di tutte accanto alla qualità, «Segna» vicino, zoom prima di REC.
- Azione `elimina-non-trasferiti` in regia (tutte le camere collegate) e sulla camera (solo quel telefono): due conferme con conteggio e dimensione; mai i file già trasferiti, in invio o in registrazione. Comando `clips_discard`, conteggio `pendN`/`pendMB` comunicato dalle camere. Test 48 (4 controlli). Il pulsante lo disegna Grafica.
- Suite completa sulla r194: 651/652 (solo il test 30, già instabile).

**Decisioni prese:** di default i file non trasferiti restano sulle camere; si eliminano solo a richiesta con doppia conferma (scelta dell'utente). Le camere non collegate restano com'erano.

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/ui/ponte-camera.js`, `docs/camera/12-stato.js`, `docs/camera/14-trasferimento.js`, `docs/camera/15-comandi.js`, `docs/dashboard/05-trasporto.js`, `docs/ui/CONTRATTO.md`, `tests/cases/48-elimina-non-trasferiti.mjs`, schermate di Grafica, versioni r195.

---


### [2026-12-24 17:30] r194: pulsanti di Grafica per torcia, bianco, annulla trasferimenti e impostazioni di sessione

**Riepilogo:** uniti i pulsanti disegnati da Grafica per le richieste della seconda prova; ora torcia, bilanciamento del bianco, annulla trasferimenti, stop dello scatto perpetuo, zoom in diretta e impostazioni di sessione sono usabili.

**Cosa è stato fatto:**
- Unito il ramo di Grafica: torcia (scheda camera, barra, Dettagli), bianco Auto/Caldo/Freddo (Dettagli), «Annulla trasferimenti» con conferma (schermata 09 e pannello regia), etichetta «sessione precedente» sulle clip vecchie, pulsante «stop» dello scatto perpetuo, zoom inviato anche durante il trascinamento, pannello impostazioni di sessione nella barra (trasferimento, destinazione, elimina dopo il controllo, qualità).
- App: aggiunti alla schermata Dettagli i bind `torcia-disponibile`, `torcia`, `bianco-disponibile`, `bianco`.
- Quick set 204/204.

**Da provare sui dispositivi:** torcia (solo iPhone 15 nei log), bianco, annulla trasferimenti, impostazioni in sessione, stop dello scatto perpetuo, zoom in diretta.

**Aperti:** cancellazione dei file in sospeso (in attesa della scelta dell'utente) e storico delle sessioni fatte da camera.

**File consegnati/modificati:** `docs/ui/ponte.js`, schermate di Grafica, versioni r194.

---


### [2026-12-24 17:15] r193: seconda prova su dispositivi veri (camera bloccata, invio da tastiera, foto, scatto perpetuo, clip di sessioni vecchie, torcia)

**Riepilogo:** corretti i problemi della seconda prova; per torcia, annulla trasferimenti, zoom in diretta e icona di stop la parte app è pronta e i pulsanti li disegna Grafica; restano da decidere impostazioni in sessione, cancellazione dei file in sospeso e storico delle sessioni da camera.

**Cosa è stato fatto:**
**Bug: iPhone XR fermo su «ultimo passo» con il pulsante che non fa nulla**
**Sintomo:** dopo varie ricariche e prove con il microfono, il pulsante non rispondeva; risolto chiudendo Safari.
**Causa:** accertata dai log: «questa camera è già aperta in un'altra scheda (ultimo segno 55 s fa)». Il segno di vita restava valido 120 s anche per una pagina morta, e in Preview non c'era alcun avviso.
**Fix applicato:** il segno scade dopo 20 s (120 s se l'altra scheda registra); premendo il pulsante la scheda attuale prende il controllo (con conferma se l'altra registra). Da confermare sul telefono.

**Bug: lo scatto perpetuo non si fermava**
**Sintomo:** il pulsante restava «play»; il tocco non fermava.
**Causa:** il comando inviato dipende dal fatto che TUTTE le camere stiano scattando; una (XR, spazio finito) si era fermata da sola.
**Fix applicato:** se almeno una scatta, il tocco le ferma tutte. L'icona di stop la disegna Grafica.

**Bug: le clip di sessioni precedenti partivano con quella nuova**
**Sintomo:** 84 file in attesa di trasferimento non voluti.
**Causa:** le clip sulle camere non ricordavano la sessione in cui erano nate.
**Fix applicato:** ogni clip nuova ricorda il canale della sessione; trasferimento automatico e «Trasferisci tutto» prendono solo quelle della sessione corrente. Le clip vecchie (anche quelle senza canale) restano sulle camere e si trasferiscono a mano.

- Invio da tastiera in un campo di testo preme il pulsante di conferma vicino (✓, Salva, Usa…).
- Foto scattata da una camera: lampo sulla sua anteprima in regia e avviso con il nome.
- Trasferimento automatico attivo di default (chi l'ha spento resta spento).
- Azioni nuove: `annulla-trasferimenti`, `torcia`, `torcia-tutte`, `bianco`; campi per la torcia nella lista camere. La torcia esiste solo dove il telefono la dichiara (nei log: iPhone 15 sì; iPhone XR con iOS 16 e iPad no).

**Da fare (deciso con l'utente o da chiedere):** impostazioni della sessione richiamabili in sessione; cancellazione dei file in sospeso (dalla regia e dalle camere); storico delle sessioni a cui si è partecipati da camera.

**File consegnati/modificati:** `docs/camera/03-identita.js`, `docs/camera/12-stato.js`, `docs/dashboard/07-trasferimento.js`, `docs/ui/ponte.js`, `docs/ui/ponte-camera.js`, `docs/ui/CONTRATTO.md`, versioni r193.

---


### [2026-12-24 15:45] r192: correzioni dalla prova su dispositivi veri (QR, avviso trasferimenti, anteprima, indietro, «già salvato»)

**Riepilogo:** letti i log della prova del 24/12 (regia + iPhone XR, iPhone 15, iPad): corretti il lettore QR, l'immagine finta sotto le anteprime della regia, il comando «già salvato» che non arrivava alle camere, aggiunto l'avviso dei trasferimenti e il ritorno indietro dalla camera.

**Cosa è stato fatto:**
**Bug: la camera non riconosce il QR della regia**
**Sintomo:** dalla Home, «Camera» › scansione: il QR non viene letto; nei log nessuna riga dello scanner.
**Causa:** probabile (non accertata): l'iPhone XR (iOS 16.3) non ha BarcodeDetector e usa jsQR su un'immagine ridotta a 480 px; il QR della regia contiene un link lungo, quindi molto fitto.
**Fix applicato:** lettura a 1100 px, camera a 1280×720, un'analisi alla volta, righe di log (avvio, immagini analizzate ogni 5 s, codice letto, esito). Da confermare sul telefono.

**Bug: «già salvato» non arrivava alla camera**
**Sintomo:** 16 avvisi `file_saved non supportato su camera reale` nel log della regia.
**Causa:** `file_saved` mancava nell'elenco dei comandi ammessi dal trasporto (`05-trasporto.js`).
**Fix applicato:** aggiunto. Scoperto subito dopo dai test (03 e 04) un secondo problema: il comando poteva rimettere nell'archivio una clip appena tolta dal telefono dopo la verifica. Corretto con un elenco delle registrazioni già eliminate (`GONE`). Test 03 e 04 verdi (25/25).

**Bug: immagine finta visibile sotto le anteprime live della regia**
**Sintomo:** scorrendo, l'anteprima segue in ritardo e si vede l'immagine sotto.
**Causa:** le anteprime sono sopra la schermata e seguono lo scorrimento con un ritardo inevitabile (soprattutto iPad); sotto c'era lo sfondo illustrato del segnaposto.
**Fix applicato:** sotto il video lo sfondo diventa nero. Il ritardo resta, ma non si vede più l'immagine. Da confermare su iPad.

- Avviso dei trasferimenti: bind `trasferimenti-avviso`, `-completati`, `-mancanti`; Grafica ha disegnato la riga (09 e pannello della regia); più un avviso a comparsa all'arrivo dell'ultimo file.
- Freccia «indietro» nella schermata 12 (Grafica): da ferma torna ai permessi senza lasciare la sessione; se si registra chiede conferma prima di uscire.
- Letto nei log: errori ICE 701 (nomi dei server STUN/TURN non risolti dalla rete di una camera: due volte anteprima ferma ~15 s); wake lock non supportato su iOS 16.3 (iPhone XR) e rifiutato 3 volte sull'iPhone 15.
- Test 47 (3 controlli).

**Da provare:** QR con l'iPhone XR; scorrimento della regia su iPad; freccia indietro dalla camera; «già salvato» nel pannello file della camera; avviso a fine trasferimenti.

**File consegnati/modificati:** `docs/ui/ponte-camera.js`, `docs/ui/ponte.js`, `docs/dashboard/05-trasporto.js`, `docs/camera/14-trasferimento.js`, `docs/camera/15-comandi.js`, `docs/ui/CONTRATTO.md`, `tests/cases/47-avviso-trasferimenti.mjs`, schermate di Grafica, versioni r192.

---


### [2026-12-22 13:20] r191: «Vedi piani» e «Scegli preset» in sessione collegati

**Riepilogo:** gli ultimi due placeholder dell'app aprono ora un pannello semplice dell'app (finché Grafica non disegna le sue schermate): i piani con ciò che Gratuito e Pro fanno davvero oggi, e la scelta del preset durante la sessione.

**Cosa è stato fatto:**
- `vedi-piani`: pannello «Piani» con Gratuito e Pro descritti solo con ciò che il codice davvero distingue (qualità 4K, vista personalizzata, colori, controlli avanzati) e con la via per avere Pro oggi (codice invito in Impostazioni). Nessun prezzo né limite di camere inventati: i pagamenti non ci sono ancora.
- `apri-preset` (regia): pannello «Scegli preset» con i preset base e quelli dell'account. La scelta imposta il nome del preset, e se il preset ha valori applica modo principale, vista e qualità (4K solo con Pro, e non mentre una camera registra).
- Test 46 (6 controlli). Quick set 184 + 6.

**Decisione presa (da rivedere):** i due pannelli sono miei e provvisori; se Grafica li disegna, basta sostituirli mantenendo le azioni. I preset base (Studio, Sport, Esperienze, Eventi) in sessione cambiano solo il nome: i loro valori stanno nella schermata di creazione, non nel codice.

**File consegnati/modificati:** `docs/ui/ponte.js`, `tests/cases/46-piani-preset.mjs`, versioni r191.

---


### [2026-12-22 12:10] r190: elimina account (migrazione 0019)

**Riepilogo:** «Elimina account» ora funziona: una funzione sul server cancella i dati Ciak dell'utente e, se l'accesso non serve alla vecchia app Thumbnail Generator, anche l'accesso; il titolare è escluso.

**Cosa è stato fatto:**
- Spiegato prima il piano (rischio: `auth.users` è condiviso con la vecchia app) e ottenuto l'OK dell'utente. Poi migrazione `0019_ciak_elimina_account` applicata a GDC project 2: funzione `ciak_elimina_mio_account()` (SECURITY DEFINER, solo `authenticated`, nessun accesso per `anon`).
- Cosa fa: rifiuta se l'utente è in `ciak_admin`; cancella riscatti, tentativi codici, preset, sessioni, profilo; scollega `ciak_codici.creato_da`; cancella `auth.users` solo se l'utente non ha `thumb_clients` né oggetti nello storage (altrimenti «accesso mantenuto»); scrive in `ciak_audit` senza dati personali. Nessun trigger su `auth.users` (D1 rispettata: `thumb_*`, bucket e funzioni della vecchia app non toccati).
- Verificata in SQL con transazione annullata: utente normale (dati e accesso spariti), utente con dati della vecchia app (dati Ciak spariti, accesso intatto), titolare (rifiutato), `anon` senza permesso. Dopo la prova: 7 utenti, 0 righe di audit, 5 profili (nulla cambiato).
- App: `GDC_ACCT.eliminaAccount()`, azione `elimina-account`, bind `elimina-esito` e `elimina-in-corso`, avviso con l'esito sopra la schermata; dopo l'esito ok l'utente esce. Test 45 (7 controlli).

**Da provare:** con l'account 4 (gratis) dall'app vera; la conferma nella pagina è quella di Grafica. L'account va ricreato dopo la prova (o usarne uno di scarto).

**File consegnati/modificati:** `supabase/migrations/0019_ciak_elimina_account.sql`, `docs/account.js`, `docs/ui/ponte.js`, `docs/ui/CONTRATTO.md`, `tests/cases/45-account-elimina.mjs`, versioni r190.

---


### [2026-12-22 10:30] r189: «Continua senza audio» e «Tieni lo schermo acceso» collegati

**Riepilogo:** due placeholder della camera ora funzionano: con il microfono negato si può proseguire solo con il video, e dal menu si può richiedere/riprovare il blocco dello schermo con un avviso di esito.

**Cosa è stato fatto:**
- «Continua senza audio» (schermata 11): porta dalla fase `microfono` alla fase `pronta`; «Riprova con il microfono» e le altre richieste di permessi azzerano la scelta. La camera già registrava solo video quando il microfono mancava: ora l'utente può proseguire.
- «Tieni lo schermo acceso» (menu della camera): richiede di nuovo il blocco dello schermo (il blocco automatico all'apertura c'era già) e mostra un avviso di esito, anche per i browser che non lo supportano. Nuovo stato `schermo-acceso` (si/no) per Grafica.
- Avviso breve dell'app sopra la schermata (le schermate non hanno un campo messaggi).
- Nuovo test 44 (9 controlli). Quick set 177/177 dopo la correzione del test.

**Da provare su dispositivi veri:** negare il microfono e usare «Continua senza audio»; menu «Tieni lo schermo acceso» su iPhone (Safari può rifiutare il blocco fuori da un tocco).

**File consegnati/modificati:** `docs/ui/ponte-camera.js`, `docs/ui/CONTRATTO.md`, `tests/cases/44-camera-senza-audio-schermo.mjs`, `docs/dashboard.html`, `docs/camera.html`, versioni schermate.

---


### [2026-12-20 22:15] Aggiornamento del documento: stato dei lavori dal 15 al 20 dicembre

**Riepilogo:** Allineata la Pipeline allo stato reale dopo la serie di rilasci r163–r188 (codici e pass, schermate di salvataggio e trasferimenti, controllo di sicurezza con interventi sul progetto di prova).

**Cosa è stato fatto:** note di stato in Step 11 e Step 13 (riscatto e pass fatti, da provare con le camere vere); Step 14 già presente (sicurezza e passaggio). Controllato che il documento non fosse disallineato (versione 218, ultima voce del 2026-12-20 21:30 coerente). Le voci di lavoro del periodo (r164–r188, migrazioni 0015–0018, 0009) sono già nello storico qui sotto, una per rilascio.

**Decisioni prese:**
- Contesto: il documento sta nel repository pubblico.
- Decisione: resta com'è fino al passaggio al repository privato (già registrata alle 21:30).

**Problemi aperti (dal controllo):** Leaked password protection e avvisi di soglia su Cloudflare (utente); impostazioni di registrazione da leggere in Supabase; trasferimento automatico non partito da solo nell'ultimo test (causa non accertata); test 30 instabile; prove sui dispositivi veri delle ultime schermate; debiti tecnici dello Step 14 al passaggio.

**File consegnati/modificati:** documento-sessione-video-system-gdc-studio.md

**Impatto su Vision/Pipeline:** Pipeline aggiornata (Step 11, Step 13); Vision invariata.

---

### [2026-12-20 21:30] Report del controllo di sicurezza e decisione sul documento pubblico

**Riepilogo:** Completati i lavori di sicurezza sul progetto di prova (ultimo controllo: nessun nuovo problema, corsa completa dei test 626/627 con il solo test 30 instabile noto) e scritto il report (consegnato all'utente, volutamente fuori dal repository pubblico).

**Decisioni prese:**
- Contesto: il documento di sessione sta nel repository pubblico (GitHub Pages gratuito) e contiene id del progetto, vecchie email di prova e note interne.
- Decisione: lo teniamo com'è fino al passaggio al repository privato (Cloudflare Pages); nessuna voce passata viene riscritta.
- Alternative scartate: togliere ora i dati sensibili dalle parti modificabili (si perderebbe parte della storia senza un vantaggio reale: le password di prova sono già cambiate e le email sono alias).
- Da rivedere se: il repository diventa pubblico per più utenti prima del passaggio, o se si aggiungono dati davvero riservati al documento.

**Ancora aperto (Step 14):** Leaked password protection e avvisi di soglia Cloudflare (utente), controllo delle impostazioni di registrazione, prova della dashboard del titolare con un codice, debiti tecnici al passaggio.

**File consegnati/modificati:** documento-sessione-video-system-gdc-studio.md

---

### [2026-12-20 09:30] r188: email oscurate nei log, debiti tecnici nel documento, base del registro tecnico

**Riepilogo:** Chiusi i tre lavori del controllo di sicurezza concordati: email non più scritte per intero nei log (codice e righe esistenti), nuovo Step 14 con i debiti tecnici prima del lancio, migrazione di base di `gdc_dev_logs` per il progetto pulito.

**Cosa è stato fatto:** `dev.js` oscura gli indirizzi email (resta la prima lettera e il dominio, es. `g***@gmail.com`); 27 righe di `gdc_dev_logs` ripulite con UPDATE (verificato: 0 email intere); `0009_gdc_dev_logs_base.sql` (allineata alle colonne reali: ver, t_ms, lv, n ammettono null; NON da applicare su «GDC project 2»); Step 14 (D3, D5, limiti di frequenza, limiti dei piani, registrazione, repository pubblico, produzione Supabase, promemoria Cloudflare). Non ancora provato su dispositivo.

**File consegnati/modificati:** docs/dev.js, supabase/migrations/0009_gdc_dev_logs_base.sql, documento-sessione (Step 14)

---

### [2026-12-19 20:10] r187: pulsante «Avvia trasferimenti», diagnosi dell'automatico; pulizia permessi (migrazione 0018)

**Riepilogo:** Dopo il test dell'utente (tutto ok, log arrivati da regia e camere con i nuovi tetti): i trasferimenti automatici non partivano da soli; aggiunto un pulsante «Avvia trasferimenti (N)» sempre disponibile e la diagnosi del motivo; applicata la pulizia di permessi e indici del controllo di sicurezza.

**Cosa è stato fatto:**
**Bug: trasferimenti «automatici» non partiti**
**Sintomo:** a fine registrazione i file restavano sulle camere; sono partiti solo dopo «Termina sessione» → «Aspetta i trasferimenti».
**Causa:** NON accertata. Nei log non c'è né un avvio automatico né un avviso: `autoTick` usciva in silenzio (le condizioni possibili: impostazione spenta nel browser, camera ancora in registrazione/time-lapse, cartella con permesso scaduto dopo il ricaricamento). Il pulsante «Trasferisci tutto» c'era solo in modalità manuale.
**Fix applicato:** `autoTick` ora dice il motivo per cui non parte (una volta per motivo, `automatico fermo su …`), controllo periodico ogni 8 s oltre ai messaggi di stato, azione `avvia-trasferimenti` (toglie «sulle camere» e avvia tutto), bind `da-trasferire-n`; schermate di Grafica con «Avvia trasferimenti (N)» nella pagina File (ogni modalità) e nel pannello della regia («Riprova trasferimenti» se ci sono errori). Da verificare con una prova: se l'automatico non parte ancora, il log dirà perché.
- Migrazione 0018 (applicata, provata in transazione annullata con admin, utente, anonimo): tolti TRUNCATE/TRIGGER/REFERENCES su `ciak_preset`/`ciak_sessioni`, `ciak_admin_guard` non più chiamabile dall'API, policy dei riscatti con `(select auth.uid())`, indici su `ciak_riscatti(codice_id)` e `ciak_codice_tentativi(user_id, quando)`, chiavi primarie sulle tabelle dei tentativi.

**File consegnati/modificati:** docs/dashboard/07-trasferimento.js, docs/ui/ponte.js, docs/ui/09-file-trasferimenti.html, docs/ui/06-regia.html, supabase/migrations/0018_ciak_pulizia_permessi_indici.sql

---

### [2026-12-19 10:15] Tetto ai log tecnici (migrazione 0017)

**Riepilogo:** Applicata (con il via dell'utente) la migrazione `gdc_dev_logs_limiti`: i log tecnici non si possono più usare per riempire il database né per scrivere date false.

**Cosa è stato fatto:**
**Rischio: registro tecnico senza tetto (P2 del controllo di sicurezza)**
**Sintomo (rischio):** l'anonimo poteva inserire senza limite righe fino a 4.000 caratteri e impostare `ts`: con una data futura la riga non veniva mai cancellata dalla pulizia a 7 giorni.
**Causa:** `INSERT` a livello di tabella per `anon`/`authenticated`, pulizia solo per età, nessun tetto di righe o di dimensione. (`id` era già GENERATED ALWAYS: non scrivibile.)
**Fix applicato:** `INSERT` solo sulle colonne che l'app manda (`sess, n, role, dev, ver, t_ms, lv, msg`); data decisa dal server; messaggio tagliato a 1.500 caratteri; 20.000 righe per sessione e `n` obbligatorio; pulizia anche per numero (ultime 60.000 righe). Provato prima in una transazione annullata come utente anonimo: `ts` rifiutato, righe senza `n` o doppie scartate, messaggio da 3.000 caratteri tagliato a 1.500; dopo l'applicazione i permessi sono quelli attesi. DA FARE: verifica con camere vere (i log devono arrivare da regia e camere).

**File consegnati/modificati:** supabase/migrations/0017_gdc_dev_logs_limiti.sql

---

### [2026-12-18 22:30] r186: password di prova tolta dal repository, email di prova reali

**Riepilogo:** Dopo che l'utente ha cambiato le password dei quattro account di prova dall'app (nuova funzione), tolta la vecchia password dal test pubblico e allineate le email di prova.

**Cosa è stato fatto:** email degli account di prova portate a `gdciateam+ciak1…4@gmail.com` (alias della casella reale `gdciateam@gmail.com`; aggiornati `auth.users` e `auth.identities` dei soli 4 account; piani e ruolo invariati); verificato nei log (oggi alle 19:38) che il cambio password dell'account 3 non lascia password in chiaro e ha chiuso le altre sessioni; `tests/cases/42-account.mjs` ora usa una password finta; `mostra-password` è un'azione senza effetto (silenzia l'avviso). Spiegato il caso `giangino1@libero.it` (account già esistente dal vecchio generatore di miniature: la r124 mostrava «controlla la posta» senza email; corretto in r125 con il riconoscimento di `identities: []`). Resta nella storia di git la vecchia password di prova (già cambiata) e le vecchie email nel documento (voci passate non riscritte). Prossimo passo proposto, in attesa del via: tetto ai log (`gdc_dev_logs`).

**File consegnati/modificati:** tests/cases/42-account.mjs, docs/ui/ponte.js, docs/dashboard.html, docs/camera.html

---

### [2026-12-18 21:40] r185: cambio password ed email nelle Impostazioni

**Riepilogo:** Rilasciata la schermata di Grafica: in Impostazioni › Account le righe «Password» ed «Email» con pannelli di cambio (riconferma con la password attuale, indicatore di robustezza, esiti chiari, altri dispositivi scollegati dopo il cambio password; l'email cambia solo dopo conferma via link). Non provato su dispositivi né con email reali.

**File consegnati/modificati:** docs/ui/15-impostazioni.html, docs/ui/ponte.js, docs/dashboard.html, docs/camera.html

---

### [2026-12-18 21:00] Controllo di sicurezza e cambio password/email nell'app (lato app)

**Riepilogo:** Controllo di sicurezza in sola lettura del progetto Supabase condiviso (nessuna modifica al database); trovata la password di prova ricavabile dal repository pubblico; deciso di risolverla con la funzione «Cambia password» nell'app (più «Cambia email»), con riconferma della password attuale.

**Cosa è stato fatto:**
- Controllo incrociato su policy, permessi, funzioni, Edge Function `gdc-turn`, log, repository e storia git (vedi risposta all'utente): D2 sicuro; `gdc_dev_logs` senza tetto e con `ts`/`id` scrivibili dall'anonimo; password di prova `12345678` presente in `tests/cases/42-account.mjs` + email di prova nel documento di sessione (repository pubblico) → l'account titolare (3) è raggiungibile; permessi TRUNCATE/TRIGGER/REFERENCES inutili su `ciak_preset`/`ciak_sessioni`; `ciak_admin_guard` esposta; migrazioni di `gdc_dev_logs` solo nella cronologia Supabase.
- `account.js`: `cambiaPasswordAccount` (verifica password attuale con nuovo accesso, minimo 8 caratteri, diversa dalla vecchia, PUT `/auth/v1/user`, poi `logout?scope=others`) e `cambiaEmailAccount` (stessa riconferma, validazione, PUT con ritorno all'app; il cambio vale solo dopo la conferma via link; l'indirizzo in attesa è letto da `/auth/v1/user`).
- `ponte.js`: azioni `cambia-password-account`, `cambia-email-account`, `azzera-esito-account`; bind `password-esito`, `email-esito`, `*-in-corso`, `email-in-attesa`, `email-cambiata`. Le chiavi `attuale`/`nuova`/`ripeti` sono oscurate nei log.
- Test 43 (15 controlli, rete finta). Schermata chiesta a Grafica. Nessuna modifica al database.

**Decisione:** la password di prova si cambia dall'app (cambio password con la vecchia password, senza email), non da SQL. Da decidere: email reali per gli account di prova (vedi risposta all'utente).

**File consegnati/modificati:** docs/account.js, docs/ui/ponte.js, tests/cases/43-account-password-email.mjs

---

### [2026-12-18 19:10] r184: schede «Come funziona» integrate nella Home

**Riepilogo:** Le schede della Home hanno ora i contenuti che erano solo nella finestra (partire da un preset, controllo dei file prima di liberare lo spazio, frase su account/Pro/pass); la pagina 19 è tolta (schermata, generatore, contratto, file in docs/ui).

**File consegnati/modificati:** docs/ui/01-home.html, docs/ui/18-aiuto.html, docs/ui/19-come-funziona.html (eliminato), docs/dashboard.html, docs/camera.html

---

### [2026-12-18 09:20] r183: «Come funziona» senza finestra

**Riepilogo:** Su richiesta dell'utente il link «Come funziona» della Home non apre più la finestra (pagina 19): scorre solo alla sezione della Home.

**Cosa è stato fatto:** il link in Home mandava anche l'azione all'app, che dalla r137 apriva la 19 sopra la Home (doppione delle 3 schede, con in più il controllo dei file prima di liberare lo spazio, la partenza da preset e la frase sull'account). Ora `come-funziona` non fa nulla in app; `apri-come-funziona` (dall'Aiuto) chiude l'Aiuto e porta la Home alla sezione; sulla camera chiude e basta. Chiesto a Grafica di integrare i tre contenuti nelle schede della Home e di togliere la 19 dal generatore e dal contratto.

**Decisione:** Supera la decisione della r137 (pagina «Come funziona» come finestra a parte) — l'utente la considerava un doppione.

**File consegnati/modificati:** docs/ui/ponte.js, docs/ui/ponte-camera.js

---

### [2026-12-17 02:30] r182: pagina d'ingresso della camera (vecchia pagina al posto di «Entra con codice»)

**Riepilogo:** Trovata la causa del test 33 instabile e, con ogni probabilità, del tasto «Camera» dalla Home che non apriva la scansione del QR.

**Cosa è stato fatto:**
**Bug: la camera senza sessione mostrava la vecchia pagina d'ingresso**
**Sintomo:** test 33 fallito a volte (iframe di «Entra con codice» assente per 20 s); sul telefono: «non apre la fotocamera e non posso scansionare il QR».
**Causa:** `PubCam.sync()` gira al caricamento di `17-pubblica.js`, prima che `ponte-camera.js` (che definisce `CiakCam`) sia caricato (script `defer` in ordine). Senza `CiakCam` disegnava la vecchia pagina «Entra in una sessione» (senza scansione) e non riprovava finché non arrivava un altro evento di modalità: dipende dai tempi, quindi a volte sì a volte no. Riprodotto: 1 caso su ~12 prove in parallelo.
**Fix applicato:** se `CiakCam` non c'è ancora riprova ogni 150 ms (fino a 6 s) invece di disegnare la vecchia pagina. Verificato: 36 prove in parallelo senza errori (prima ~1/12). Non provato su iPhone.

**File consegnati/modificati:** docs/camera/17-pubblica.js

---

### [2026-12-17 02:05] r181: pannello File sulle camere

**Riepilogo:** Rilasciato il pannello File delle camere: pillola «File · N» nella schermata della camera in ripresa, pagina «Invio file» con 5 stati (non partito, in registrazione, in invio con percentuale, ricevuto dalla regia, salvato dalla regia) e frase completa della destinazione. Non provato su dispositivi.

**File consegnati/modificati:** docs/ui/12-camera-in-ripresa.html, docs/ui/13-invio-file.html, docs/ui/ponte-camera.js, docs/dashboard.html, docs/camera.html

---

### [2026-12-17 01:40] File: copia di sicurezza nel browser e stato dei file sulle camere (lato app)

**Riepilogo:** I file arrivati in memoria sulla regia (telefono/iPad) ora si copiano nel database del browser finché non sono salvati; le camere sanno cosa la regia ha ricevuto e salvato e lo mostrano con una frase chiara.

**Cosa è stato fatto:**
- **Regia:** `Persist` (IndexedDB «gdc-regia-file»): al termine del trasferimento in memoria il blob viene copiato; a salvataggio avvenuto la copia viene cancellata; all'avvio i file non salvati vengono ritrovati come «arrivati, da salvare». Se il browser rifiuta la copia (spazio) resta solo in memoria e lo logga.
- **Regia → camera:** comando `file_saved` {sid, dove, cartella} a ogni salvataggio; la camera lo registra nella clip (`saved`).
- **Camera:** stato di ogni clip in frase chiara (non partita / in registrazione / in trasferimento X% / ricevuta non salvata / ricevuta e salvata in galleria o cartella) sia nell'elenco della pagina Avanzata sia nella pagina 13 «Invio file» (nuova azione `apri-file`, aperta sopra la camera). Pulsante «File» nella 12 e stato `salvata` nella 13 chiesti a Grafica.
- Limite: se la camera è offline al momento del salvataggio non riceve `file_saved` (non rinviato).
- Test: 307/308 nella corsa lunga (il test 33 «indietro» è fallito sotto carico, passa da solo 3/3 con e senza le modifiche: temporizzazione). Non provato su dispositivi.

**File consegnati/modificati:** docs/dashboard/07-trasferimento.js, docs/camera/12-stato.js, docs/camera/15-comandi.js, docs/ui/ponte-camera.js

---

### [2026-12-17 01:00] r180: menu ⋯ per file e destinazioni distinte

**Riepilogo:** Rilasciate le schermate: menu «⋯» per ogni clip (salva in galleria / nella cartella della sessione / in un'altra cartella), frasi con destinazione («in galleria», «nella cartella “X”», entrambe), stato «Arrivato ma non salvato», segno di «già salvato» anche nel pannello Trasferimenti della regia.

**File consegnati/modificati:** docs/ui/09-file-trasferimenti.html, docs/ui/06-regia.html, docs/ui/ponte.js, docs/dashboard.html, docs/camera.html. Non provato su dispositivi; l'azione `scarica-di-nuovo` non ha test automatici dedicati.

---

### [2026-12-17 00:40] Rischio di perdere file in memoria, scarica di nuovo altrove (lato app)

**Riepilogo:** Ridotto il rischio di perdere i file arrivati in memoria (telefono/iPad) e preparato il «scarica di nuovo» in galleria, nella cartella della sessione o in un'altra cartella.

**Cosa è stato fatto:**
**Rischio: file in memoria persi se la pagina si ricarica**
**Sintomo (rischio):** su un dispositivo senza cartella il file arriva nella memoria della pagina; se la pagina si ricarica prima del salvataggio, la copia sulla regia si perde. Il pulsante «Salva in galleria» e l'avviso alla chiusura (`beforeunload`) riducono il rischio, ma non coprono ricariche del sistema.
**Causa:** i blob restano solo in RAM; inoltre «Elimina dal telefono dopo il trasferimento» cancellava la clip dal telefono anche con destinazione memoria.
**Fix applicato:** (1) con destinazione memoria o con «scarica di nuovo» la clip non viene mai eliminata dal telefono (`noDel`); (2) a pagina ricaricata un file arrivato e non salvato risulta `stato`=«da-riscaricare» (la camera conserva la clip) e si può riscaricare; (3) registro dei salvati ora con più destinazioni per clip («in galleria e nella cartella “X”»). Non risolto del tutto: salvare i blob su IndexedDB/OPFS per sopravvivere ai ricaricamenti — da valutare.

**Nuovo:** azione `scarica-di-nuovo` {id, dove: galleria|cartella|altra-cartella} (destinazione per singolo file: opzioni `dest`/`handle` in `Xfer.start`), bind `cartelle-disponibili`, `non-salvati-n`. Schermata (menu ⋯, frasi con destinazione, pannello regia) chiesta a Grafica. Test 254/254; non provato su dispositivi.

**File consegnati/modificati:** docs/dashboard/07-trasferimento.js, docs/ui/ponte.js

---

### [2026-12-17 00:10] r179: file già salvati e correzione della pagina File su telefono

**Riepilogo:** I file già salvati (in galleria o cartella, anche a metà sessione) non si riproppongono: registro persistente, icona con spunta e «Già salvato in …» al posto della spunta, contatore «N già salvati».

**Cosa è stato fatto:** registro `gdc.salvati` (camera:clip → galleria|cartella); campi `salvato`, `salvato-dove`, `salvato-testo`, bind `salvati-n`. Grafica ha anche corretto la 09 su telefono, che era rotta (colonna sinistra larga 0 e carte sovrapposte per il CSS del layout PC rimasto nei layout piccoli): errore delle schermate precedenti, non visto prima. Non provato in modo app reale. Il pannello Trasferimenti della regia non mostra «già salvato» (da decidere).

**File consegnati/modificati:** docs/ui/09-file-trasferimenti.html, docs/ui/ponte.js, docs/dashboard/07-trasferimento.js

---

### [2026-12-16 23:45] r178: pannello Trasferimenti nella regia

**Riepilogo:** Nella regia compare un pannello «Trasferimenti» (a destra da 1000 px di larghezza, comprimibile sotto le camere altrimenti) con REC, avanzamento complessivo, conteggi e ultime 12 clip.

**Cosa è stato fatto:** l'app fornisce i bind `camere-in-ripresa`, `trasferimenti-*` e la lista `trasferimenti` (stessa funzione `clipTrasf()` della pagina File). Schermata di Grafica. Nota di Grafica: su iPad orizzontale (1180×688) le anteprime partono sotto la barra di ripresa (più alta per la riga qualità) e si vedono scorrendo. Non provato su dispositivi.

**File consegnati/modificati:** docs/ui/06-regia.html, docs/ui/ponte.js, docs/dashboard.html, docs/camera.html

---

### [2026-12-16 23:15] r177: schermata di salvataggio in galleria

**Riepilogo:** Rilasciata la schermata di Grafica per i file in memoria: spunta per clip, «Seleziona/Deseleziona tutti», «Salva in galleria (N)».

**File consegnati/modificati:** docs/ui/09-file-trasferimenti.html, docs/dashboard.html, docs/camera.html. Non provato su iPad/iPhone.

---

### [2026-12-16 09:30] r176: salvataggio in galleria con selezione (lato app)

**Riepilogo:** Per i dispositivi senza cartella (telefoni, iPad) i file in memoria si salvano ora con un'unica finestra di condivisione, scegliendo quali con una spunta (di default tutti).

**Cosa è stato fatto:** prima il pulsante «Salva i file» apriva una finestra di condivisione per file (su iOS solo la prima ha il gesto dell'utente). Ora `Xfer.saveMany` condivide tutti i file selezionati in una sola `navigator.share({files})` (su iOS «Salva N elementi»; senza supporto, scarica uno a uno). Azioni `seleziona-file`, `seleziona-tutti`, `salva-file` (solo i selezionati); campi lista `salvabile`/`selezionato`; bind `selezionati-n`, `salvabili-n`. Chiesta a Grafica la schermata (spunte, «Salva in galleria (N)»). Non provato su iPad/iPhone.

**File consegnati/modificati:** docs/dashboard/07-trasferimento.js, docs/ui/ponte.js

---

### [2026-12-16 02:25] r175: video della camera coperto dalla schermata

**Riepilogo:** Sulla camera in Preview il video veniva nascosto dalla schermata di Grafica; ora sta sopra.

**Cosa è stato fatto:**
**Bug: camera in Preview mostra il segnaposto invece dell'immagine**
**Sintomo:** screenshot dell'utente (r174): «Camera 2 · Pronta» e «Sei pronto a riprendere» con il disegno finto, mai l'immagine reale; i log mostrano la camera aperta (2160×3840, traccia live).
**Causa:** il contenitore `#pubHome` (schermata) ha z-index 40, il video (`#stage`) 36: la schermata lo copriva. In più lo stage non riempiva lo slot (max-height 64vh e aspect-ratio 9/16 della vecchia pagina). Riprodotto in Chromium (elementFromPoint, screenshot).
**Fix applicato:** z-index 41, max-height e aspect-ratio azzerati, e lo stage ora segue lo slot anche nella schermata «permessi». Verificato in Chromium con camera finta; non su iPhone.

**Tasto «Camera» dalla Home:** nei log l'iPhone 15 riprendeva l'abbinamento memorizzato (canale …9d3c) e saltava l'ingresso col codice: è il comportamento di riconnessione. Per cambiare sessione serve la freccia ‹ nella pagina «Sei pronto a riprendere» (lascia la sessione). Aperto: se serve un modo più evidente (richiesta a Grafica).

**File consegnati/modificati:** docs/ui/ponte-camera.js

---

### [2026-12-16 02:00] r174: schermate Grafica (anteprima permessi, Regia compatta, qualità nella barra)

**Riepilogo:** Rilasciate le tre schermate richieste: slot video nella pagina permessi della camera (l'app ora ci mette sopra il video), Regia compatta su telefono (con «Sessione e comandi ▾») e correzione della scheda schiacciata nello scorrimento, selettore «Standard 1080p / Alta 4K» nella barra.

**Note:** Grafica ha trovato la causa vera dello scorrimento tagliato: la scheda veniva schiacciata a ~13–26 px nel contenitore a scorrimento (più del solo ingombro della barra: la mia diagnosi era incompleta). Un test della corsa (33) è fallito una volta e poi passato (temporizzazione). Non provato su dispositivi; il lucchetto Pro non è disegnato (l'app ignora `alta` senza Pro).

**File consegnati/modificati:** docs/ui/06-regia.html, docs/ui/11-collegamento-permessi.html, docs/ui/ponte-camera.js, docs/ui/ponte.js

---

### [2026-12-16 01:40] r173: verifica live r172, richieste a Grafica, qualità per tutte le camere

**Riepilogo:** La live ora arriva (log: immagine 202x360, ~16 fps, dopo la correzione r172). Restano tre problemi di schermata (anteprima nella pagina permessi della camera, scheda tagliata in Scorrimento su telefono, selettore di qualità nella barra), chiesti a Grafica.

**Cosa è stato fatto:**
**Bug: camera «placeholder» prima della ripresa**
**Sintomo:** sulla camera in Preview si vede l'immagine finta, non quello che inquadra.
**Causa:** la schermata 11 «Sei pronto a riprendere» ha un disegno finto senza `data-ciak-slot="video"`; l'app sovrappone il video solo dove lo slot esiste (12). Verificato con screenshot in Chromium.
**Fix applicato:** richiesto lo slot a Grafica.

**Bug: Scorrimento tagliato su telefono**
**Causa (screenshot Chromium 430x775):** la zona sopra la scheda è alta e la barra di ripresa copre la scheda; non è il video. Richiesto layout compatto a Grafica.

**App:** azione `qualita-tutte` e bind globale `qualita-tutte` (4K solo Pro, ignorata durante REC).

**File consegnati/modificati:** docs/ui/ponte.js

---

### [2026-12-16 01:10] r172: live assente dopo il cambio risoluzione; badge Titolare

**Riepilogo:** Con telefono come regia e iPad/iPhone come camera la live non arrivava; corretto l'aggancio dell'anteprima alla nuova traccia. Aggiunto il badge «Titolare» di Grafica.

**Cosa è stato fatto:**
**Bug: live vuota (0 byte inviati)**
**Sintomo:** la regia riceveva il flusso ma l'immagine restava 0×0, in tutte le viste; la camera loggava «inviati 0, bytes 0».
**Causa:** subito dopo l'ingresso la regia applica le impostazioni di sessione (1080p): la camera riapre il flusso (`openCam`, che ferma le vecchie tracce) ma l'anteprima WebRTC già creata restava sulla traccia vecchia.
**Fix applicato:** `rebindPreviews()` (replaceTrack) chiamata a fine `openCam`. Test automatici 283/283; non provato su dispositivo.

**Ancora aperto (non chiaro dai log):** tasto «Camera» dalla Home e «pagina preview della camera»: chiesti dettagli all'utente.

**File consegnati/modificati:** docs/camera/13-anteprima.js, docs/camera/07-fotocamera.js, docs/ui/01-home.html, docs/ui/15-impostazioni.html

---

### [2026-12-16 00:40] r171: fine sessione dopo l'attesa dei trasferimenti

**Riepilogo:** Dopo «Aspetta i trasferimenti» la schermata restava su «Terminare adesso? I trasferimenti non sono finiti» anche a file arrivati.

**Cosa è stato fatto:**
**Bug: avviso sbagliato a trasferimenti finiti**
**Sintomo:** attesa finita (0 clip rimaste, log delle 19:35) ma la schermata chiedeva ancora conferma; l'utente ha premuto «termina comunque».
**Causa:** a fine attesa il passo passava a «sicuro», che mostra «Terminare adesso?» (pensato per i trasferimenti interrotti).
**Fix applicato:** se non resta nulla sulle camere la sessione si chiude da sola; «sicuro» solo se restano clip e i trasferimenti sono fermi da più di 8 s. Non provato su dispositivo.

**Da chiarire:** il messaggio «il pass si spegne alla fine della sessione» non è nel codice né nelle schermate trovate: il pass dipende solo dall'orologio (ore dall'attivazione). Chiesto all'utente dove l'ha letto.

**File consegnati/modificati:** docs/ui/ponte.js

---

### [2026-12-16 00:10] r170: pulsante «Attiva pass» nella Home

**Riepilogo:** Rilasciato il pulsante «Attiva pass» nella Home («Il tuo spazio»), visibile solo con pass da attivare.

**File consegnati/modificati:** docs/ui/01-home.html, docs/dashboard.html, docs/camera.html

---

### [2026-12-15 23:55] r169: riquadro Pass nelle Impostazioni

**Riepilogo:** Rilasciato il riquadro «Pass» di Grafica (stato, tempo che manca, pulsante «Attiva pass»); l'app non manda più la riga `codice-attivo`.

**File consegnati/modificati:** docs/ui/15-impostazioni.html, docs/ui/ponte.js, docs/dashboard.html, docs/camera.html. Pulsante «Attiva pass» in Home: non richiesto, da decidere.

---

### [2026-12-15 23:40] r168: pass a ore da attivare

**Riepilogo:** Il codice a ore ora si riscatta e il pass parte solo quando l'utente lo attiva; aggiunti stato e conto alla rovescia.

**Cosa è stato fatto:** migrazione 0016: ciak_riscatti con ore / utilizzabile_fino / attivato_il; `ciak_attiva_pass()` (un pass alla volta); `ciak_pass_attivo()` con stato da-attivare | attivo. Pro solo a pass attivo. App: azione `attiva-pass`, bind `pass-stato`, `pass-testo`, `pass-ore`, `pass-mancano`, `codice-attivo`, `account-piano` («Pass attivo · mancano …»). Prova SQL con l'account 4: riscatto → da-attivare → attiva → attivo → seconda attivazione «gia-attivo». Pulsante «Attiva pass» e riquadro: chiesti a Grafica (finché non arrivano, lo stato appare solo come testo).

**Decisione:** i codici con 0 ore danno i permessi subito, senza attivazione.

**File consegnati/modificati:** supabase/migrations/0016_ciak_pass_da_attivare.sql, docs/account.js, docs/ui/ponte.js

---

### [2026-12-15 23:15] r167: codice invito anche dalle Impostazioni

**Riepilogo:** Con la schermata di Grafica (414ebf4) il codice invito si può usare anche dopo l'accesso, da Impostazioni › Account.

**Cosa è stato fatto:** merge schermate; l'app risponde a `usa-codice-invito` con riscatto immediato e bind `codice-esito` / `codice-attivo`. Non provato in modo app reale.

**File consegnati/modificati:** docs/ui/15-impostazioni.html, docs/ui/ponte.js, docs/dashboard.html, docs/camera.html

---

### [2026-12-15 22:50] r166: riscatto dei codici invito

**Riepilogo:** Collegato il riscatto dei codici invito (schermata Accesso) con funzioni nel database; provato in SQL con l'account 4.

**Cosa è stato fatto:** migrazione 0015 (tabelle `ciak_riscatti`, `ciak_codice_tentativi`; funzioni `ciak_usa_codice`, `ciak_pass_attivo`). Un codice vale una volta per account, rispetta scadenza, usi massimi e revoca, limite 8 errori al minuto per utente. I permessi valgono `ore` ore dal riscatto (0 = senza scadenza propria). Un pass attivo rende l'account «pro» nell'app. Se l'utente non è dentro, il codice resta da parte e viene riscattato dopo l'accesso. Prova SQL: codice errato → non-valido; giusto (anche in minuscolo) → valido; secondo uso → gia-usato; usi=1 (prova poi annullata).

**Limiti noti:** i permessi del codice (camere, qualità…) per ora si traducono solo in «Pro»; non provato nel browser con Supabase reale.

**File consegnati/modificati:** supabase/migrations/0015_ciak_riscatto_codici.sql, docs/account.js, docs/ui/ponte.js

---

### [2026-12-15 22:25] r165: ✓ del titolo in regia

**Riepilogo:** Rilasciata la correzione di Grafica: il ✓ «Salva il titolo» e le scelte del popup scatto perpetuo ora funzionano in modo app.

**Cosa è stato fatto:** merge di bbcdcd1 (data-ciak-locale su quei pulsanti), rigenerate le schermate, versione r165. Non provato su dispositivo.

**File consegnati/modificati:** docs/ui/06-regia.html, docs/dashboard.html, docs/camera.html

---

### [2026-12-15 22:10] r164: zoom più rapido, nome sessione nello storico

**Riepilogo:** Dai log della prova r161 lo zoom risultava lento (rampa di ~2 s) e sull'iPhone XR non funzionava: velocizzata la rampa, e il titolo cambiato in regia ora aggiorna anche «Le mie sessioni».

**Cosa è stato fatto:**
**Bug: zoom in ritardo**
**Sintomo:** zoom da 1× a 4,5× in ~2,1 s (150 passaggi).
**Causa:** rampa morbida troppo lenta (ZOOM_MAX_RATE 1,3). Sull'iPhone XR il browser non espone lo zoom nativo («zoom non disponibile»): limite del dispositivo, non un guasto.
**Fix applicato:** rampa 5 / costante 90 ms (~0,4 s). Da verificare sui dispositivi. L'XR resta senza zoom.

**Bug: nome sessione non compare nello storico**
**Sintomo:** titolo cambiato in regia, assente in «Le mie sessioni»; ✓ non chiude la modifica.
**Causa:** il titolo restava solo locale (nessun PATCH su ciak_sessioni); il pulsante ✓ della schermata 06 non ha data-ciak-locale, quindi in modo app il suo onClick locale è bloccato.
**Fix applicato:** `rinominaSessione` in account.js chiamata da `modifica-titolo`. Per il ✓ chiesto a Grafica data-ciak-locale (in attesa).

**File consegnati/modificati:** docs/camera/12-stato.js, docs/account.js, docs/ui/ponte.js

---

### [2026-12-15 21:30] Aggiornamento del documento: stato della pipeline

**Riepilogo:** Allineata la Pipeline allo stato reale (Base rimossa, Preview, account, dashboard titolare, Entra con codice) e aperto lo Step 13.

**Cosa è stato fatto:** nota di stato negli Step 10 (ora «Avanzata/Preview») e 11 (percorso per terzi costruito con le schermate di Grafica, elenco di ciò che resta aperto); nuovo Step 13 «Dashboard riservata al titolare e codici invito». Nessuna voce storica riscritta.

**Impatto su Vision/Pipeline:** Pipeline aggiornata (Step 10, 11, nuovo 13); Vision invariata.

**File consegnati/modificati:** documento-sessione-video-system-gdc-studio.md

---

### [2026-12-15 17:38] Grafica: tutte le pagine in formato vivo, schermi grandi, personalizzazione a 3 colori, nuova barra della regia, dashboard del titolare

*(Nota sugli orari: la sessione Grafica lavora con un orologio diverso da quello delle voci di Sistema qui sotto; per l'ordine fa fede il numero di versione.)*

**Riepilogo:** Dal 13 al 15 dicembre la sessione Grafica ha portato nel formato «codice vivo» tutte le pagine mancanti (07–10, Impostazioni/Profilo, Nuova password, Entra con codice, Le mie sessioni, Aiuto, Come funziona, Privacy e termini, Dashboard del titolare), ha sistemato gli schermi grandi con un layout XL della Home, ha costruito la personalizzazione a 3 colori, ridisegnato la barra «Tutte le camere» della regia su bozza di Gianluca e applicato una lunga serie di richieste dalle prove di Gianluca.

**Cosa è stato fatto:**
- **Pagine in formato vivo** (4 layout PC/wide/iPad/telefono, contratto in `CONTRATTO.md`, nessun dato d'esempio in modo app): 07 Aggiungi camera, 08 Dettagli camera (standby, rimuovi, zoom a passi), 09 File e trasferimenti (lista `clip`), 10 Fine sessione (passi `chiedi/attesa/sicuro/fatto`, «Torna alla Home», «Apri i trasferimenti»), 15 Impostazioni con la sezione Account/Profilo (nome modificabile, badge piano), 17 Nuova password, 05 Entra con codice (camera), 14 Le mie sessioni (lista `sessioni`, dettaglio = riga che si apre), 18 Aiuto, 19 Come funziona, 20 Privacy e termini (testo provvisorio dichiarato), 21 Dashboard riservata al titolare (bind `admin`, Base/Avanzata, `cerca`, `apri-risultato`, `filtra-eventi`, codici invito con `crea-codice`/`revoca-codice`; accesso da Impostazioni › Strumenti del titolare).
- **Header di tutte le pagine interne:** il logo ricompare al centro dopo la freccia e porta alla Home (azione `home`); il pallino del tema è sostituito dal pulsante profilo (azione `profilo`, bind `account-iniziale`; non su Accesso e Nuova password); il tema si cambia solo da Impostazioni › Aspetto.
- **Finestre** (`role="dialog"`): si chiudono anche toccando o cliccando fuori (non l'editor dei preset, per non perdere la bozza).
- **Accesso (02):** email e password sempre visibili, «Mandami il link» al posto di «Scegli password», poi Google/Apple con loghi ufficiali, codice invito, continua senza account; stesso ordine in «Crea account» con l'informativa in fondo. Azione locale `usa-password` rimossa. I preset restano nel piano gratuito (Gianluca li aveva confusi con i 3 colori).
- **Schermi grandi:** primo tentativo a zoom (scartato: «tutto enorme»), poi layout Home XL (1920, da 1700×720) e PC/wide a larghezza fluida a scala 1:1.
- **Home:** due righe di spiegazione sotto «Tocca un dispositivo: regia o camera» e tolta la riga «collegate ora».
- **Personalizzazione a 3 colori** (principale/secondario/terziario) nella scheda Aspetto delle Impostazioni, sotto il tema; motore in `ciak-ui.js` (bind `personalizzazione`, `colore-*`, azioni `colori` e `colori-ripristina`); sblocco da `piano:'pro'` se manca `personalizzazione`; testo bloccato che spiega che è del Pro.
- **Nuova sessione (05):** `piano:'pro'` toglie avvisi e €, «Dove arrivano i file?» con «Scegli cartella» e percorso accanto, secondo «Crea sessione» in fondo, modulo ricordato in `sessionStorage` (`ciak-nuova`), nome vuoto con la data come segnaposto, «posizione fissa» attiva di default.
- **Regia (06):** nuova barra «Tutte le camere» su bozza di Gianluca (4 sezioni separate: tempo + cartella · modi + REC + zoom · Foto + Scatto perpetuo · Segna + info + preset); zoom a ghiera d'obiettivo orizzontale in vetro; scatto perpetuo ▶ + «ogni … per …» in un'unica capsula; Segna a pallino con bandierina e «i» (mouse sopra su PC, finestrella al tocco); ordine REC/scatti dal preset (`modo-principale`); chip «Cartella: …»; modi bloccati mentre si registra (`aria-disabled` generico nel motore).
- **Rinomina** «Rallentatore 2×» → «Slow motion (0,5×)» in tutte le etichette; i nomi interni (azione/bind `rallentatore`, valore preset `main:'Rallentatore 2×'`) non cambiano.

**Bug: finestra Aggiungi camera fuori schermo e pagine con altezza sbagliata**
**Sintomo:** su wide e iPad la finestra stava in fondo, fuori dallo schermo; la dashboard su telefono mostrava la barra laterale.
**Causa:** la classe `.bg` collideva con la classe dei fondali del tema (diventava `position:relative`); il CSS di layout era quello del solo primo layout (valori fissati dal generatore PC).
**Fix applicato:** classe rinominata `.fnd`; per ogni pagina CSS specifico per layout con selettori sulla larghezza della radice. Verificato in Chromium.

**Bug: modulo di Nuova sessione non ripristinato dopo il ricaricamento**
**Sintomo:** salvataggio in `sessionStorage` presente ma i valori tornavano ai predefiniti.
**Causa:** il primo render salvava i valori di partenza prima del ripristino.
**Fix applicato:** il salvataggio parte solo dopo il ripristino. Verificato con ricarica in Chromium.

**Decisioni prese:**
- Contesto: richiesta «adattamento, non zoom» per i monitor grandi. Decisione: layout dedicato XL per la Home, niente ingrandimento oltre 1:1. Alternative scartate: zoom fino a 1,6/1,8 (rendeva tutto enorme). Da rivedere se: servono più camere o altro sui monitor molto larghi.
- Contesto: nomi interni di «Rallentatore 2×». Decisione: cambiare solo le etichette visibili, non i dati (preset già salvati). Da rivedere se: Sistema vuole rinominare anche azioni e valori.
- Contesto: l'ordine di REC e scatti nella barra. Decisione: lo decide il modo principale del preset (`modo-principale`).
- Preset: Gianluca aveva detto che sono del Pro, poi ha corretto: restano nel piano gratuito (la personalizzazione a 3 colori è la funzione Pro).

**File consegnati/modificati:** `design/mockup/ui-sorgenti/` (`ciak-ui.js`, `multi_ui.py`, `gen_ui.py`, `gen_*_ui.py` per ogni pagina, `CONTRATTO.md`), `design/mockup/07-regia-in-sessione/sorgenti/` (`gen_regia.py`, `barra.py`, `applica_barra.py`, `patch_zr.py`), `design/mockup/01-home/sorgenti/gen9.py` (+ layout XL), `design/mockup/02-accesso/sorgenti/` (`gen_accesso.py`, `backbtn.py`), sorgenti delle pagine 03, 05, 06, 10, 11, 15–18, `design/BRAND.md`, `design/PRESET.md`.

**Ancora da fare / non verificato:** nulla è stato visto su Safari, iPad e iPhone veri (solo Chromium); il canvas pubblicato (artifact «Grafica e mockup») non è stato riesportato dopo le pagine nuove; nei layout iPad e wide di Nuova sessione e Accesso a destra c'è il «?» e non il pulsante profilo; la personalizzazione colora l'app ma non i disegni dentro le anteprime; l'animazione di apertura della Home su XL ha il tracciato intermedio stimato, non tarato.

**Impatto su Vision/Pipeline:** nessuno.

---


### [2026-12-15 21:00] r163: «Entra con codice» collegato; titolare = account 3; nuovo account 4

**Riepilogo:** La camera entra in una sessione con codice breve, QR o collegamento incollato, dalla schermata di Grafica (05-entra-con-codice); account titolare spostato sul 3 (Pro); creato l'account 4 per provare i codici.

**Account (dati, non in repo):** `gdciateam.ciak3` ora piano **pro** e unico titolare (`ciak_admin`; tolto il 2); creato `gdciateam.ciak4@gmail.com` («Prova 4», piano gratis, stessa password di prova degli altri, email confermata) per le prove dei codici invito.

**Entra con codice:**
- DB (migrazione 0014, applicata): `ciak_canali` (codice breve → collegamento di abbinamento, solo parte pubblica), `ciak_tentativi`; funzioni `ciak_pubblica_canale`, `ciak_chiudi_canale`, `ciak_risolvi_codice` (anon; max 20 codici sbagliati al minuto in tutto il sistema → esito `troppi-tentativi`). Il codice breve è lo stesso mostrato nelle schermate (`Session.code()`, 8 caratteri).
- Regia: pubblica il codice ogni 10 min mentre la sessione è aperta; alla fine sessione lo chiude (esito «conclusa»).
- Camera (ponte-camera.js): senza abbinamento, in Preview, mostra la 05-entra-con-codice al posto della vecchia pagina; azioni `entra-con-codice` (entra subito), `entra-con-nome` (passo nome), `collegati {codice, nome}`, `cambia-codice`, `annulla-attesa`, `scansiona-qr` (fotocamera nello slot `scanner`; BarcodeDetector o jsQR incluso in docs/jsqr.js), `indietro`/`home` (Home). Accetta anche un collegamento gdc1… o un indirizzo con #gdc1…. Esiti: non-trovato, conclusa, troppi-tentativi. «al-completo»: non distinguibile prima dell'ingresso (la regia rifiuta dopo).
- Test nuovo 35 (rete finta) + 32/33 aggiornati; DB provato via SQL (pubblica → risolvi → chiudi).
- Non provato su dispositivi reale: scansione del QR con la fotocamera.

**File consegnati/modificati:** supabase/migrations/0014_ciak_canali_codice_breve.sql, docs/ui/ponte-camera.js, docs/ui/ponte.js, docs/dashboard/18-pubblica.js, docs/camera/17-pubblica.js, docs/camera.html, docs/jsqr.js (nuovo), tests/cases/32, 33, 35, dashboard/camera.html (r163)

---


### [2026-12-15 19:30] r162: dashboard riservata al titolare (pagina 21) collegata

**Riepilogo:** Grafica ha portato la Dashboard del titolare in formato vivo (21); collegata con dati veri tramite funzioni riservate su Supabase.

**Cosa è stato fatto:** migrazione 0013 (applicata su GDC project 2): tabelle `ciak_admin`, `ciak_audit`, `ciak_codici` (senza accesso diretto: RLS attiva e nessun permesso), funzioni `ciak_is_admin`, `ciak_admin_riepilogo`, `ciak_admin_cerca`, `ciak_admin_dettaglio`, `ciak_admin_codici`, `ciak_admin_crea_codice`, `ciak_admin_revoca_codice`; ogni chiamata controlla il ruolo e scrive in `ciak_audit` («ogni consultazione è registrata»: vero). Titolare provvisorio: `gdciateam.ciak2@gmail.com` (da sostituire: `insert into ciak_admin …`). App: `GDC_ACCT.admin` e `adm.*`; bind `admin` su ogni schermata; overlay 21 aperto da `apri-dashboard` (Impostazioni › Strumenti del titolare); azioni `cerca`, `apri-risultato`, `crea-codice`, `revoca-codice`; il codice creato si vede ~8 s. Limiti: i log non portano l'id dell'account, quindi gli eventi di una sessione/utente sono quelli nella finestra di tempo della sessione; «minuti registrati» = durata delle sessioni; l'uso dei codici (riscatto da «Usa codice invito») non è ancora collegato. Funzioni provate via SQL (simulando l'admin): riepilogo, cerca, dettaglio, crea codice. Test 153/153.

**File consegnati/modificati:** supabase/migrations/0013_ciak_admin.sql, docs/account.js, docs/ui/ponte.js, docs/ui/21-dashboard-titolare.html (generato), tests/cases/40, 42, dashboard/camera.html (r162)

---


### [2026-12-15 18:00] r161: password nei log mascherata; chiarimenti sulla «dashboard sviluppatore»

**Riepilogo:** Rispondendo a «dove trovo la dashboard da sviluppatore» si è scoperto che l'azione `accedi` scriveva la password in chiaro nel log tecnico (`gdc_dev_logs`): corretto e ripulito.

**Bug: password nel registro tecnico**
**Sintomo:** nelle righe `ui: azione accedi {…"password":…}` di `gdc_dev_logs` c'era la password (19 righe, solo account di prova).
**Causa:** il ponte delle schermate registrava il payload completo di ogni azione.
**Fix applicato:** il payload viene mascherato (chiavi pass/token/secret → ***) nel ponte regia e camera; in più `dev.js` maschera `"password":"…"` in qualunque messaggio prima dell'invio; le 19 righe già presenti sono state mascherate nel DB.

**Stato della «dashboard sviluppatore» (spiegato a Gianluca):** non esiste una pagina a parte. È la modalità **Avanzata** (barra «Avanzata | Preview» in alto in dashboard.html e camera.html, predefinita): mostra registro attività, collegamento, prove di rete/memoria, controlli camera, orologio, versione e l'interruttore «Invia i log a Claude» (acceso di default; i log vanno in `gdc_dev_logs`, tabella a sola scrittura per l'app, la leggo io via SQL). Non è legata agli account: funziona uguale con o senza accesso e non distingue gli utenti; i log non contengono l'id dell'account (solo sessione, ruolo, dispositivo, versione).

**File consegnati/modificati:** docs/ui/ponte.js, docs/ui/ponte-camera.js, docs/dev.js, dashboard/camera.html (r161)

---


### [2026-12-15 17:20] r160: schermate di Grafica (default, cartella, trasferimenti)

**Riepilogo:** Uniti i cambi di Grafica: spunta «posizione fissa» attiva di default (05), nome cartella accanto a «Scegli cartella», pulsanti Video/Slow motion/Time-lapse disattivati durante la registrazione (06), «Apri i trasferimenti» nella Fine sessione (10), testo chiaro per le clip da scaricare (14).

**File consegnati/modificati:** docs/ui (generati), dashboard/camera.html (r160)

---


### [2026-12-15 17:00] r159: barra bloccata, fine sessione sicura, impostazioni di sessione reali, riepilogo

**Riepilogo:** Dalla prova del 15/12 (3 camere) corretti: barra che non permette di fermare il time-lapse, fine sessione che lasciava file sui telefoni, impostazioni scelte alla creazione che non venivano applicate, storico senza dati.

**Bug: barra «bloccata», REC non riparte**
**Sintomo:** dopo un po' la barra non permetteva di cambiare né far ripartire REC.
**Causa (log 15:57-15:59):** scelto Time-lapse e premuto REC, le camere erano in time-lapse ma lo stato inviato alla schermata era `pronta` (solo `s.rec` contava, non `s.tl`): la barra mostrava ancora «REC», che non fa nulla con il time-lapse in corso; lo scatto perpetuo falliva («Time-lapse in corso: fermalo prima…»).
**Fix applicato:** `stato: rec` anche con time-lapse in corso. Inoltre non si cambia modo/slow motion durante la registrazione (azioni `modo`, `modo-tutte`, `rallentatore` ignorate se una camera registra/fa time-lapse; da chiedere a Grafica di disattivare i pulsanti con stato rec).

**Bug: fine sessione lascia i file sui telefoni**
**Sintomo:** «Termina» con camere in registrazione: sessione chiusa subito, 6 clip (60 MB) rimaste sui telefoni, avviso di scaricarle da una pagina non raggiungibile.
**Causa:** `termina-sessione` dal riquadro «registrando» finalizzava subito, dopo aver fermato le camere.
**Fix applicato:** `fineEsegui(forza)`: ferma le camere, aspetta, e se ci sono clip rimaste passa a «attesa» e avvia i trasferimenti; si conclude con conferma (`sicuro`) o «Termina comunque». Da «attesa/chiedi» `apri-trasferimenti` apre la pagina File.

**Impostazioni scelte alla creazione non applicate (scoperto nel log):** `crea-sessione` portava res, stat, pc, del, view ma l'app le ignorava. Ora: `pc`→destinazione (`gdc.dest`), `del`→elimina dopo controllo, `view`→vista, `res` (4K solo con account Pro, altrimenti 1080p) e `stat` (postazione fissa) inviati a ogni camera appena pronta; `cmd` già applicato.

**Storico:** alla chiusura si salva `riepilogo` {camere, durata, clip, segni, sospese} (colonna `ciak_sessioni.riepilogo`, migrazione 0012 applicata) e lo storico mostra durata, camere, clip e «N clip rimaste sui telefoni». `apri-cartella` e `scarica-file-mancanti` ora spiegano (il browser non può aprire cartelle; le clip rimaste si scaricano riaprendo una sessione con gli stessi telefoni). Il bind `nome-sessione` non viene più inviato vuoto (poteva azzerare il campo).

**File consegnati/modificati:** docs/ui/ponte.js, docs/account.js, docs/dashboard/18-pubblica.js, supabase/migrations/0012_ciak_sessioni_riepilogo.sql, tests/cases/40, dashboard/camera.html (r159)

---


### [2026-12-15 15:15] r158: capsula scatto perpetuo (solo aspetto)

**Riepilogo:** Unita la modifica di Grafica: ▶ dello scatto perpetuo e impostazioni «ogni … per …» in un'unica capsula con bordo rosso. Nessun cambio di contratto.

**File consegnati/modificati:** docs/ui (generati), dashboard/camera.html (r158)

---


### [2026-12-15 15:00] r157: ghiera zoom orizzontale (solo aspetto)

**Riepilogo:** Unita la nuova ghiera d'obiettivo orizzontale dello zoom nella barra della regia; stessa azione `zoom-tutte` e stesso bind `zoom`.

**File consegnati/modificati:** docs/ui (generati), dashboard/camera.html (r157)

---


### [2026-12-15 14:30] r156: nuova barra «Tutte le camere» collegata

**Riepilogo:** Collegata la nuova barra di ripresa di Grafica (06): zoom per tutte, scatto perpetuo con «ogni … per …», preset, ordine delle sezioni dal preset.

**Cosa è stato fatto:** azioni `zoom-tutte {valore}` (comando zoom a tutte le camere, valore in `gdc.zoomAll`), `scatto-perpetuo-impostazioni {ogni, per}` (Mode.ser.int/total, salvati in `gdc.serie`), `scatto-perpetuo-tutte {on, ogni, per}`, `apri-preset` (segnaposto), `azzera-preset`; binds `modo-principale` (da `impostazioni.main` alla creazione), `preset-nome`, `zoom`, `scatto-ogni`, `scatto-per`. «Rallentatore 2×» ora «Slow motion (0,5×)» nelle etichette (nomi interni invariati). Test 213/214: solo il test 30 noto.

**File consegnati/modificati:** docs/ui/ponte.js, docs/dashboard/18-pubblica.js, docs/ui (generati), tests/cases/40, dashboard/camera.html (r156)

---


### [2026-12-15 14:00] r155: QR senza sfarfallio (seconda correzione)

**Bug: QR che sfarfalla (persisteva dopo r150)**
**Sintomo:** il QR nella schermata alterna col segnaposto.
**Causa (provata in Chromium sulla pagina 05 vera):** la schermata non svuota lo slot ma ci mette un suo QR finto (un `<svg>`) a ogni aggiornamento; il controllo dell'app («c'è un svg?») lo riteneva il QR vero e non lo sostituiva, oppure lo faceva solo al giro successivo (700 ms) → lampeggio.
**Fix applicato:** il QR vero è marcato (`svg[data-ciak-qr]`); un MutationObserver (con sottoalbero) lo rimette subito se manca. Misura con la 05: frame senza QR vero 37/37 prima, 0/78 con il fix.

**File consegnati/modificati:** docs/ui/ponte.js, dashboard/camera.html (r155)

---


### [2026-12-15 13:30] r154: schermate di Grafica per Pro, cartella e Crea sessione

**Riepilogo:** Unite le schermate: 05 con messaggio Pro legato a `piano`, «Dove arrivano i file?» con «Scegli cartella», secondo «Crea sessione» in fondo, modulo salvato in sessionStorage; 06 con chip «Cartella: …» nella barra «Tutte le camere»; pulsante profilo anche nell'header della regia. Azioni `cambia-cartella` e `destinazione` già collegate in app.

**File consegnati/modificati:** docs/ui (generati), dashboard/camera.html (r154)

---


### [2026-12-15 13:00] r153: live in Preview trovata e corretta, logout, modo/rallentatore

**Riepilogo:** Dalla prova del 15/12 (PC regia in Preview + iPad e iPhone) trovate e corrette tre cause reali; il resto è lavoro di UI da chiedere a Grafica.

**Bug: live non visibile nella regia in Preview**
**Sintomo:** nella Preview le camere non mostravano l'immagine (in Avanzata sì).
**Causa (riprodotta in Chromium con camere finte):** per ogni camera esistevano DUE `<video data-vid>` nello strato della schermata: quando la scheda della griglia viene ridisegnata ne nasce uno nuovo che finisce nello strato; il flusso WebRTC veniva attaccato a quello sbagliato (il primo nel documento) mentre quello mostrato era vuoto.
**Fix applicato:** `vidOf(id)` (05-trasporto.js) preferisce il video nello strato `#pvVideo`; `slots()` (ponte.js) usa quello già nello strato. Test nuovo 34-preview-live. Il guardiano r152 resta.

**Bug: account scollegato senza accorgersene (piano Pro non riconosciuto, «Hai scelto funzioni Pro…»)**
**Sintomo:** nel PC l'account 2 (Pro) risultava senza account: il pulsante profilo apriva l'Accesso e il 4K era segnalato come bloccato.
**Causa:** nei log di Supabase alle 11:10Z `refresh_token_not_found` al caricamento; l'uscita da un altro dispositivo (`/logout` globale) revoca le sessioni di tutti i dispositivi dello stesso account (ci sono più logout di ciak2 e ciak1 sulle prove con iPad/iPhone).
**Fix applicato:** uscita con `scope=local` (solo il dispositivo corrente); rinnovo del token a una volta sola e con rilettura della sessione salvata prima di arrendersi; log «sessione scaduta o revocata». Su ogni schermata ora partono anche i bind `account` e `piano` (pro|gratuito) per i messaggi «funzioni Pro» della 05 (da usare lato Grafica).

**Bug: dalla barra di ripresa non si esce dal Rallentatore**
**Sintomo:** scelto Video (singola camera o tutte) restava Rallentatore.
**Causa:** `modo` imposta solo video/timelapse, ma il rallentatore è un altro interruttore (`slow_cfg`) che restava acceso; la 06 mostra il rallentatore se acceso.
**Fix applicato:** `modo` spegne il rallentatore; `modo-tutte` con «rallentatore» lo accende su tutte (modo video) e con le altre voci lo spegne.

**Altro:** nome sessione perso tornando dal profilo: non riprodotto (la 05 non si rimonta; non era loggato e il profilo apriva l'Accesso). Richieste di UI inviate a Grafica: cartella di destinazione nella 05 e nella regia (azioni `cambia-cartella`, `destinazione` già pronte, binds `destinazione`, `cartella-percorso`, `cartella-stato` ora su ogni schermata), secondo pulsante «Crea sessione» in fondo alla 05, messaggio Pro della 05 da legare a `piano`.

**File consegnati/modificati:** docs/account.js, docs/dashboard/05-trasporto.js, docs/ui/ponte.js, tests/cases/34-preview-live.mjs (nuovo), 42, dashboard/camera.html (r153)

---


### [2026-12-15 00:30] r152: guardiano dell'anteprima live

**Riepilogo:** Rendere robusta la live: se l'immagine di una camera resta ferma la regia rifà l'anteprima da sola.

**Bug: live ferma (anche tornando in Avanzata)**
**Sintomo:** con un dispositivo in Preview la live si blocca nella regia e non riparte.
**Causa (probabile, non provata):** l'anteprima WebRTC prende le tracce della camera una sola volta alla creazione; se la camera viene riaperta/fermata (la Preview avvia e rilancia l'apertura camera dalle schermate permessi/ripresa) o il video viene messo in pausa, la traccia inviata è morta e la regia non se ne accorge (stato «connected», 0 kbps, frame decodificati fermi: visto nei log della camera iPad `cam-l88szo`).
**Fix applicato:** guardiano in `Preview.stats` (regia): se i frame decodificati non aumentano, o il collegamento è `failed/closed`, per 3 controlli (~15 s) fermo e rifaccio l'anteprima della camera (la camera crea un nuovo collegamento con la traccia attuale). Più, da r151, ripartenza del `<video>` dopo lo spostamento dello stage e log «diagnosi camera». Da verificare sui dispositivi.

**File consegnati/modificati:** docs/dashboard/05-trasporto.js, dashboard/camera.html (r152)

---


### [2026-12-15 00:00] r151: segnalazioni da prova a 3 dispositivi (camera da Home, live in Preview)

**Riepilogo:** Gianluca ha segnalato (1) dalla Home, toccando «Camera», non si può aprire la fotocamera né inserire il codice della regia; (2) in Preview la camera non ha la live e se un dispositivo è in Preview la live si blocca nella regia, anche tornando in Avanzata. Prima misura: diagnosi e ripartenza del video.

**Bug: live bloccata con un dispositivo in Preview (da accertare)**
**Sintomo:** la live di una camera (iPad, Preview) si ferma nella regia (PC, Avanzata) e non riparte.
**Causa:** NON accertata. Dai log (19:50-19:59): la camera iPad `cam-l88szo` aveva frame decodificati fermi a 2505, 0 kbps, poi collegamento «disconnected»/«failed» e «ICE fallito» alle 19:58:31; l'iPhone nella stessa sessione era regolare (15 fps, 55-60 kbps). Ipotesi: nella Preview lo stage della camera viene spostato nel documento (`video()` in ponte-camera.js) e Safari mette il `<video>` in pausa.
**Fix applicato (parziale, da verificare):** dopo lo spostamento (e quando lo stage torna al suo posto) il video viene fatto ripartire; log «diagnosi camera» ogni 15 s (pausa, stato, traccia, visibilità pagina).

**Camera dalla Home:** la Home porta alla pagina camera in Preview, che usa la vecchia pagina «Entra in una sessione»; la pagina di Grafica «Entra con codice» (05-entra-con-codice: scansione QR + codice) non è ancora collegata. Da fare: collegarla (incolla codice/link gdc1 e scansione QR con la fotocamera; il codice breve richiede una tabella sul server).

**File consegnati/modificati:** docs/ui/ponte-camera.js, docs/camera/17-pubblica.js, dashboard/camera.html (r151)

---


### [2026-12-14 23:30] r150: niente popup QR in Preview, QR senza sfarfallio

**Riepilogo:** Tolto il popup «Aggiungi un dispositivo» in modalità Preview e sistemato lo sfarfallio del QR nella schermata di Grafica.

**Bug: QR con sfarfallio (torna il segnaposto)**
**Sintomo:** nella schermata (06/05) il QR lampeggiava col segnaposto precedente.
**Causa:** la schermata ridisegna il segnaposto a ogni aggiornamento di stato (ogni secondo); l'app rimetteva il QR solo al giro successivo (ogni 700 ms). Non verificato su dispositivo.
**Fix applicato:** `MutationObserver` sullo slot `qr`: se il segnaposto sostituisce il QR lo si rimette nello stesso istante (prima del disegno).

**Popup:** `body.pub #addModal{display:none}` e `Views.openAdd()` non fa nulla in Preview (il QR è nella schermata). Resta in Avanzata.

**File consegnati/modificati:** docs/ui/ponte.js, docs/dashboard/14a-viste-camere.js, docs/dashboard.html, dashboard/camera.html (r150)

---


### [2026-12-14 23:00] r149: pulsante Profilo nelle pagine interne, colori Pro

**Riepilogo:** Uniti i cambi di Grafica (pulsante Profilo al posto del pallino tema) e collegata l'azione `profilo`; indagato il caso «col profilo Pro vedo ancora la personalizzazione bloccata».

**Cosa è stato fatto:** azione `profilo` (con account apre Impostazioni/Profilo, senza account l'Accesso) e bind `account-iniziale` su ogni schermata. Impostazioni ora rilegge il profilo (`profile(true)`) all'apertura, così un piano cambiato dall'amministratore si vede subito. Nel DB: solo `gdciateam.ciak2` («Account 2») è `pro`; l'app invia `personalizzazione: si` solo con account Pro (gli altri tre account di prova sono gratis) → se si accede con «account 1» il blocco è corretto. Grafica ha reso più tollerante lo sblocco in 15 (accetta si/sì/true/1 e piano:'pro').

**File consegnati/modificati:** docs/ui/ponte.js, docs/ui (generati), tests/cases/40, dashboard/camera.html (r149)

---


### [2026-12-14 22:30] r148: pulsante «Torna alla Home» e nome sessione vuoto

**Riepilogo:** Uniti i due fix di Grafica: pulsante «Torna alla Home» nello stato finale della pagina 10 e campo nome della 05 sempre vuoto (l'app usa la data di oggi se vuoto).

**File consegnati/modificati:** docs/ui (generati), dashboard/camera.html (r148)

---


### [2026-12-14 22:00] r147: storico «Conclusa», analisi del secondo telefono

**Riepilogo:** Analizzati i log della prova con due telefoni e corretto lo storico che segnava «In corso» le sessioni già finite.

**Bug: sessione finita ma «In corso» nello storico**
**Sintomo:** nel profilo/storico la sessione appena terminata risultava ancora in corso.
**Causa:** `ciak_sessioni.stato` veniva creato `attiva` alla creazione e non veniva mai aggiornato alla fine.
**Fix applicato:** `GDC_ACCT.concludiSessione(codice)` (PATCH stato=conclusa, conclusa_il) chiamata da `PubUI.finish()` e dalla scadenza; la lista segna «In corso» solo se il codice coincide con la sessione aperta ora (le altre sono «Conclusa»); le 2 righe vecchie sono state chiuse via SQL. Test in 42. Azione `torna-alla-home` = `home`; chiesto a Grafica il pulsante «Torna alla Home» nello stato finale della pagina 10.

**Bug: il secondo telefono (iphone15) non si è collegato (prova delle 19:32)**
**Sintomo:** dei due telefoni solo «chicca iphone» (cam-4khnbt) è entrato e ha registrato; iphone15 no.
**Causa (dai log):** iphone15 aveva DUE schede aperte della camera nello stesso istante: una nuova (r146, aperta dal link/QR) e una vecchia rimasta aperta (r143, dalla prova precedente, ripartita con l'abbinamento nuovo). La protezione «un'altra scheda ha preso il controllo» ha fermato la nuova, e quella vecchia non è riuscita ad aprire l'archivio (IndexedDB: TypeError) né la camera. La regia aveva accettato iphone15 ma non è mai arrivato un ack di REC. Non è un problema di rete (la camera 4 ha funzionato host→host).
**Fix applicato:** nessuna modifica al codice; da evitare: chiudere le schede vecchie della camera (o usare «Usa questa scheda comunque»). Da valutare: far vincere sempre la scheda con la versione più recente / avvisare chiaramente a schermo.

**Altro dai log:** il nome sessione «Sessione del 9 dicembre» è il testo di esempio della 05 inviato come nome vero (segnalato a Grafica).

**File consegnati/modificati:** docs/account.js, docs/dashboard/18-pubblica.js, docs/ui/ponte.js, tests/cases/40, 42, dashboard/camera.html (r147)

---


### [2026-12-14 21:30] r146: personalizzazione a 3 colori (Pro) collegata

**Riepilogo:** Collegata la personalizzazione a 3 colori di Grafica: solo per account Pro, salvata sul profilo.

**Cosa è stato fatto:** migrazione 0011 (colonna `ciak_profili.colori jsonb`, grant update) applicata su GDC project 2; `GDC_ACCT.colori` e `salvaColori`; in `ponte.js` i bind `personalizzazione` (si solo con account Pro), `colore-principale/secondario/terziario` inviati a OGNI schermata; azioni `colori` (salva su account + browser) e `colori-ripristina`. Grafica ha inoltre introdotto la chiusura delle finestre toccando fuori (nessuna azione nuova). Nota: il vincolo Pro è solo lato app (la colonna è scrivibile da ogni utente col proprio profilo); da blindare lato server se serve. Camera (telefono): bind non inviati, colori originali. Test 145/145.

**File consegnati/modificati:** supabase/migrations/0011_ciak_colori.sql, docs/account.js, docs/ui/ponte.js, docs/ui (generati), tests/cases/40, dashboard/camera.html (r146)

---


### [2026-12-14 21:00] r145: anteprima live non visibile sull'iPad (diagnosi e tentativo di fix)

**Riepilogo:** Dopo la prova su iPad+iPhone l'anteprima video della camera non si vedeva nella regia di Grafica, anche se i log mostrano il flusso ricevuto: aggiunti riavvio del video e diagnosi.

**Bug: anteprima camera non visibile nella regia (06) su iPad**
**Sintomo:** nessuna immagine live nelle camere della regia (segnalato da Gianluca).
**Causa:** NON accertata. I log mostrano che la rete funziona: WebRTC connesso host→host, rtt 7-8 ms, video 202×360 a 15 fps decodificato (19:02:26, 19:02:30, 19:03:45). Un solo «ICE fallito» alle 19:03:19 (poi ripreso). Quindi il problema è nel disegno: il `<video>` viene spostato nello strato `#pvVideo` sopra la schermata; ipotesi: Safari/iPad mette in pausa il video quando lo si sposta (in Chromium non succede: provato).
**Fix applicato:** in `slots()` (ponte.js) se il video ha un flusso ed è in pausa lo si fa ripartire (muted, playsinline); in più un log di diagnosi ogni 15 s («diagnosi video …»: pausa, stato, dimensioni immagine e riquadro). Da confermare con la prossima prova su iPad.

**File consegnati/modificati:** docs/ui/ponte.js, dashboard/camera.html (r145)

---


### [2026-12-14 20:30] r144: lettura log della prova su iPad+iPhone

**Riepilogo:** Prova di Gianluca (iPad regia + iPhone camera, r143) letta dai log: il flusso sessione → camera → REC → Termina → Fine → Home funziona; sistemate azioni non gestite.

**Cosa è stato fatto:** dai log (`gdc_dev_logs`): camera iphone15 collegata (1080p posteriore), clip registrate e verificate ed eliminate dal telefono dopo il trasferimento, `termina-sessione` → pagina 10 → avviso di chiusura alla camera («La regia ha chiuso la sessione…»), `home` e `scegli-regia` funzionanti, `apri-cartella` segnaposto. Warning rilevati: **anteprima: ICE fallito** (candidati solo locali, nessuno remoto, TURN 1 configurato) → l'anteprima live iPad↔iPhone non si è collegata in quell'istante; un trasferimento interrotto e ripreso (tentativo 1/6); wake lock negato su iPhone (previsto). Azioni locali di Grafica (`logo`, `apri-il-mio-spazio`, `cambia-vista`, `modifica-titolo-apri`, azioni di 05…) non generano più il warning «sconosciuta»; `apri-sessione` (Home) apre «Le mie sessioni». Test 144/144.

**File consegnati/modificati:** docs/ui/ponte.js, tests/cases/40, dashboard/camera.html (r144)

---


### [2026-12-14 20:00] r143: logo → Home, Accesso riordinato, testi Home

**Riepilogo:** Unite le modifiche di Grafica (logo al centro dell'header con nuova azione `home`, Accesso con email+password sempre visibili e «Mandami il link» secondario, testi della Home) e collegata `home`.

**Cosa è stato fatto:** azione `home` nella regia (chiude tutti gli overlay, poi mostra la Home: se la sessione è aperta torna alla Home sopra la regia, se c'è il modulo lo chiude; da Fine sessione conclusa ricarica) e nella camera (lascia la sessione con conferma). Accesso: i payload `accedi`/`crea-account`/`manda-link` sono già compatibili. Confermato da Grafica (Gianluca): i preset restano nel piano gratuito; la personalizzazione a 3 colori è la cosa Pro, ancora da fare. Test 144/144.

**File consegnati/modificati:** docs/ui/ponte.js, docs/ui/ponte-camera.js, docs/ui (generati), tests/cases/40, dashboard/camera.html (r143)

---


### [2026-12-14 19:30] r142: giro completo di navigazione dopo la rimozione della Base

**Riepilogo:** Controllo sistematico (prova automatica degli overlay in Avanzata e Preview + suite completa) dei problemi lasciati dalla rimozione della modalità Base; corretti il Pro in Preview, «Nuova sessione» da Come funziona e 13 test obsoleti; suite completa 592/593.

**Cosa è stato fatto:**
- Prova in Chromium su regia, in Preview e Avanzata: Impostazioni, Le mie sessioni, Aiuto, Privacy, Come funziona e Accesso si aprono e si chiudono con «indietro»; File e Aggiungi camera richiedono una sessione (attesi).
- `pro()` (viste) ora riconosce anche l'account Pro (`GDC_ACCT.piano`), non solo Avanzata/interruttore.
- «Nuova sessione» dalla pagina Come funziona/Le mie sessioni apre il modulo Nuova sessione (prima ricaricava la Home).
- Test: 07, 16, 37 adattati (senza Avanzata = Preview senza Pro); 32 e 33-camera riscritti sulla Preview di Grafica (prima testavano la vecchia UI Pubblica, già sostituita, non la Base); `npm install` dei test con playwright 1.63 per jsqr.
- Residuo: il test 30 («camera già in elenco rientra con la sessione piena») fallisce ora anche sul commit di base (r128): non è causato dalla Base, probabile effetto ambiente/tempi; da indagare.
- Ancora segnaposto: continua-senza-audio, tieni-schermo-acceso (camera), vedi-piani, elimina-account, scarica-file-mancanti, Entra con codice (04, serve codice breve lato server), Google/Apple, apri-sessione.

**File consegnati/modificati:** docs/ui/ponte.js, docs/dashboard/14a-viste-camere.js, docs/dev.js (commenti), tests/cases/07, 16, 32, 33-camera, 37, dashboard/camera.html (r142)

---


### [2026-12-14 18:30] r141: collegamento camera ⇄ regia in Avanzata

**Riepilogo:** Dopo aver lasciato la sessione dalla camera in Avanzata si restava sul pannello di abbinamento senza vie d'uscita (tolta la Base, nessuna pagina collegava camera e regia).

**Bug: vicolo cieco nella pagina camera in Avanzata**
**Sintomo:** da PC, dopo «Hai lasciato la sessione», solo il pannello Abbinamento: nessun link verso la regia/home.
**Causa:** i collegamenti tra camera.html e dashboard.html erano solo nelle schermate Preview; in Avanzata la Base li offriva.
**Fix applicato:** `dev.js` aggiunge nella barra modalità il link «Vai alla regia ›» / «Vai alla camera ›». Verificato in Chromium (compare in entrambe le pagine); Preview già funzionava (pagina «Entra in una sessione» con «Sono la regia» e pulsante «‹ Avanzata»).

**File consegnati/modificati:** docs/dev.js, dashboard/camera.html (r141)

---


### [2026-12-14 18:00] r140: fix navigazione (Schermate non caricate, indietro della camera)

**Riepilogo:** Corretti due problemi di navigazione segnalati dall'utente da PC.

**Cosa è stato fatto:**

**Bug: «Schermate non caricate» cliccando Regia in Preview**
**Sintomo:** schermata nera col testo «Schermate non caricate»; tornando in Avanzata e di nuovo in Preview si apriva.
**Causa:** `18-pubblica.js` fa `PubUI.sync()` appena caricato, ma `ponte.js` (CiakBridge) viene caricato dopo (script defer in ordine): la prima resa trovava il ponte assente e non riprovava.
**Fix applicato:** `render` riprova ogni 150 ms finché il ponte c'è. Non verificato su dispositivo.

**Bug: freccia «indietro» della camera non funzionava**
**Sintomo:** su PC (senza fotocamera) la freccia della pagina permessi non faceva nulla.
**Causa:** nel ponte camera l'azione `indietro` era un segnaposto.
**Fix applicato:** `indietro` in permessi (non in registrazione) lascia la sessione e torna alla scansione QR; in ripresa chiede conferma (exitSession). `aiuto`/privacy/come funziona della camera aprono le pagine 18/19/20 in overlay. Nella regia, `indietro` ora chiude gli overlay dal più alto (nuova password, accesso, testi, sessioni, impostazioni, fine, dettagli, aggiungi, file).

**File consegnati/modificati:** docs/dashboard/18-pubblica.js, docs/ui/ponte.js, docs/ui/ponte-camera.js, dashboard/camera.html (r140)

---


### [2026-12-14 17:30] r139: correzione schermo grande (Home XL)

**Riepilogo:** Sostituito il fix r138: niente zoom oltre 1:1, PC/wide a larghezza fluida, nuovo layout XL della Home (1920, da 1700×720).

**File consegnati/modificati:** docs/ui (generati), dashboard/camera.html (r139)

---


### [2026-12-14 17:00] r138: fix schermi grandi di Grafica

**Riepilogo:** Unito il fix di Grafica per schermi grandi (27"): layout PC/wide fluidi, zoom fino a 1,8, wide scelto sui monitor larghi e bassi.

**File consegnati/modificati:** docs/ui/ciak-ui.js e pagine (generati), dashboard/camera.html (r138)

---


### [2026-12-14 16:30] r137: pagine di testo 18-20 collegate

**Riepilogo:** Aiuto (18), Come funziona (19), Privacy e Termini (20) aprono come overlay dalla Home e dalle Impostazioni.

**Cosa è stato fatto:** `openTesto/closeTesto` in ponte.js (z-index 49); azioni `apri-aiuto`, `apri-come-funziona`, `apri-privacy`, `apri-impostazioni`, e quelle della Home (aiuto, come-funziona, privacy, termini); `indietro` chiude. Test 143/143. Ancora da collegare: 05-entra-con-codice (camera), nuova-sessione per telefono.

**File consegnati/modificati:** docs/ui/ponte.js, docs/ui/18/19/20 (generati), tests/cases/40-ponte-schermate.mjs, dashboard/camera.html (r137)

---


### [2026-12-14 16:00] r136: pagina 14 Le mie sessioni collegata

**Riepilogo:** Collegata la pagina 14 (storico completo) alla tabella `ciak_sessioni`; aperta da «Vedi tutte le sessioni» della Home.

**Cosa è stato fatto:** overlay `#pvSes`, lista `sessioni` da `GDC_ACCT.sessioniLista` (titolo, quando, codice, stato; camere/durata/clip vuoti: non salvati nel DB), `elimina-sessione` (DELETE con conferma), `nuova-da-sessione`, `indietro`; `scarica-file-mancanti`, `apri-cartella`, `salva-come-preset` ancora segnaposto. Test 142/142.

**File consegnati/modificati:** docs/account.js, docs/ui/ponte.js, docs/ui/14-le-mie-sessioni.html (generato), tests/cases/40-ponte-schermate.mjs, dashboard/camera.html (r136)

---


### [2026-12-14 15:30] r135: pagina 17 Nuova password collegata

**Riepilogo:** Collegata la pagina 17 di Grafica: tornando dal link «Password dimenticata» si apre da sola la schermata per scegliere la nuova password.

**Cosa è stato fatto:** `account.js` riconosce `type=recovery` (form) o link scaduto (`otp_expired`) nel frammento dell'indirizzo; nuova `cambiaPassword` (PUT /auth/v1/user). `ponte.js`: overlay `#pvPw`, azioni `cambia-password`, `continua`, `chiedi-nuovo-link`, `indietro`. Non testato contro Supabase reale. Test 141/141. Unita anche la pagina 05-entra-con-codice di Grafica (lato camera): NON ancora collegata.

**File consegnati/modificati:** docs/account.js, docs/ui/ponte.js, docs/ui/17-nuova-password.html e 05-entra-con-codice.html (generati), tests/cases/40-ponte-schermate.mjs, dashboard/camera.html (r135)

---


### [2026-12-14 15:00] r134: pagina 15 Impostazioni/Profilo collegata

**Riepilogo:** Unita la pagina 15 di Grafica (Profilo + Impostazioni) e collegata come overlay sopra la Home/regia in Preview.

**Cosa è stato fatto:** azioni `impostazioni`, `scegli-tema`, `salva-nome` (aggiorna `ciak_profili.nome` via nuovo `GDC_ACCT.setNome`), `notifiche` (locale), `copia-codice {codice}`, `esci`, `indietro`; `elimina-account`, `vedi-piani`, `apri-privacy`, `apri-aiuto` sono segnaposto (elimina richiede funzione server). Binds da GDC_ACCT. Test 40: 140/140.

**File consegnati/modificati:** docs/account.js, docs/ui/ponte.js, docs/ui/15-impostazioni.html (generato), tests/cases/40-ponte-schermate.mjs, dashboard/camera.html (r134)

---


### [2026-12-14 14:00] r133: pagina 10 «Fine sessione» collegata (priorità 1 completa)

**Riepilogo:** Unita la pagina 10 di Grafica: «Termina sessione» nella regia (Preview) ora apre la pagina Fine sessione con i 4 passi (chiedi, attesa, sicuro, fatto) al posto delle finestre di conferma; con la pagina 07, 08 e 09 la priorità 1 delle pagine è completa.

**Cosa è stato fatto:** `ponte.js`: `openFine/closeFine`, `statoFine` (passo, situazione registrando|in-sospeso|pulito, durata, camere, clip, segnali, clip sospese, % trasferimento, account), azioni `aspetta-trasferimenti` (avvia i trasferimenti e passa a «sicuro» quando tutto è arrivato), `termina-comunque`, `conferma-termina-comunque`, `termina-sessione` (ferma le camere che registrano e termina), `torna-alla-regia`, `esporta-segnali`, `nuova-sessione` (torna alla Home), `crea-account` (apre la schermata di registrazione). `PubUI.finish()` (nuovo): termina la sessione senza ricaricare e senza chiedere conferma (la pagina mostra poi «Sessione conclusa»); `leave()` la usa. Test 40: 139/139; schermata verificata in Chromium con dati finti. Non provata con camere vere.
Da fare: `salva-come-preset` (segnaposto), `apri-cartella` (il browser non può aprire cartelle); la prova completa «registro → termino → file» con iPad e iPhone.

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/dashboard/18-pubblica.js`, `docs/ui/*`, `tests/cases/40-ponte-schermate.mjs`, `docs/dashboard.html`, `docs/camera.html`, `design/`.

---


### [2026-12-14 13:15] r132: pagina 09 «File e trasferimenti» collegata

**Riepilogo:** Unita la pagina 09 di Grafica e collegata a pagina intera in Preview (da «Vedi i file» nei Dettagli o dalle barre di trasferimento): elenco clip per camera con stato e avanzamento, destinazione (cartella/memoria), modo (automatico/manuale/sulle camere), percorso, pausa/riprendi, invia ora, esporta CSV.

**Cosa è stato fatto:** `ponte.js`: `openFile/closeFile`, `statoFile` (lista `clip` da `state[id].clips` e `Xfer.jobs`; stato fatto|in-corso|in-coda|in-pausa|sulla-camera|errore, `pct`; destinazione, modo, percorso, pausa, problema cartella, riepilogo), azioni `pausa-trasferimenti`, `riprendi-trasferimenti`, `trasferisci-tutto`, `invia-ora`, `riprova-cartella`, `cambia-cartella`, `destinazione`, `salva-file`, `modo-trasferimento`, `elimina-dopo-controllo`, `anteprima-durante`, `percorso-file` (ora accetta «automatico»), `esporta-csv`; `indietro` chiude la pagina. Test 40: 138/138; schermata verificata in Chromium con dati finti. Non provata con clip vere.
Da sapere: la «pausa» è fatta fermando i trasferimenti in corso e spegnendo l'automatico finché non si riprende (l'app non aveva una pausa vera); `riepilogo-eta` e `segnali-testo` non sono ancora calcolati.

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/ui/*`, `tests/cases/40-ponte-schermate.mjs`, `docs/dashboard.html`, `docs/camera.html`, `design/`.

---


### [2026-12-14 12:30] r131: pagina 08 «Dettagli camera» collegata

**Riepilogo:** Unita la pagina 08 di Grafica e collegata come finestra sopra la regia in Preview (tocco sul nome della camera): stato, REC/STOP, modo, intervallo time-lapse, qualità, zoom, comandi dal telefono, postazione fissa, standby, rinomina, rimuovi, apri trasferimenti; il video vivo si vede nella finestra.

**Cosa è stato fatto:** `ponte.js`: `openDet/closeDet`, `statoDettagli` (nome, numero, REC, modo, intervallo, qualità standard|alta, zoom, comandi telefono, postazione fissa, standby, batteria, spazio, collegamento, stato, nota trasferimento, `pro-attivo` dal piano dell'account), nuove azioni `intervallo-timelapse`, `qualita-camera` (4K solo con piano Pro), `zoom-camera`, `postazione-fissa`, `rinomina-camera`, `rimuovi` (senza la pagina vecchia); `chiudi` chiude prima i Dettagli poi Aggiungi camera. Video: con i Dettagli aperti il livello video passa sopra la finestra e i video della regia dietro si nascondono; la scelta di quali video mostrare ora è calcolata una volta per fotogramma su tutte le schermate. Test 40: 137/137. Verificata la schermata in Chromium con dati finti.
Da fare/da sapere: la schermata segna «Time-lapse» come funzione Pro, ma l'azione `modo` non blocca ancora i non-Pro; `file-titolo` resta vuoto finché non c'è la pagina 09; in Preview la Regia mostra ancora i comandi vecchi `modo-tutte` ecc. senza blocco Pro.

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/ui/*`, `tests/cases/40-ponte-schermate.mjs`, `docs/dashboard.html`, `docs/camera.html`, `design/`.

---


### [2026-12-14 11:40] r130: pagina 07 «Aggiungi camera» collegata

**Riepilogo:** Unita la pagina 07 di Grafica e collegata come finestra sopra la regia in Preview (da «Aggiungi camera»): QR vero, codice, conferma nuove camere, camere in attesa con Accetta/Rifiuta/Accetta tutte. Prove con il browser completo (test 32 ecc.): 14 controlli falliti su 555, da analizzare (vedi sotto).

**Cosa è stato fatto:** `ponte.js`: `openAdd/closeAdd`, `statoAggiungi` (codice, nome, camere-n/max, conferma, limite-raggiunto, lista `in-attesa`), azioni `chiudi`, `copia-codice`, `conferma-nuove-camere`, `accetta-tutte`, `vedi-pass` (segnaposto: i pass non sono attivi); test 40 aggiornato (136/136). Verificata la schermata in Chromium con dati finti (nessun errore).
**Test completi dopo la rimozione di Base (r129):** 541/555. Falliti: «QR: libreria jsqr presente» (manca `npm install` nella cartella tests in questo nuovo ambiente), controlli «in Base» (interfaccia che non esiste più), il test 32/33 sulla vecchia Pubblica (regia/home vecchie, già da aggiornare), «una camera già in elenco rientra anche con la sessione piena» e «camera in verticale: scheda 9:16» da verificare (non è ancora chiaro se dipendano da r129). Eseguita in parallelo la stessa serie sul commit precedente (r128) per confrontare.

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/ui/*`, `tests/cases/40-ponte-schermate.mjs`, `docs/dashboard.html`, `docs/camera.html`, `design/`.

---


### [2026-12-14 09:30] r129: via la modalità Base; Preview resta tra le pagine; pulsante «‹ Avanzata»

**Riepilogo:** Su proposta di Gianluca (la Base non la usa mai) rimossa la modalità Base: restano Avanzata (di partenza) e Preview; la scelta di Preview ora resta anche passando da Home a regia o camera; in Preview c'è sempre, fuori dalle schermate in basso a sinistra, il pulsante «‹ Avanzata».

**Cosa è stato fatto:**
**Bug: uscendo dalla Home si tornava ad Avanzata**
**Sintomo:** dalla Home alla regia o alla camera la modalità tornava ad Avanzata e bisognava rimettere Preview.
**Causa:** `dev.js` accettava Preview solo con una sessione aperta (o con l'indicatore `gdc.pubHome`), altrimenti ripiegava su Base.
**Fix applicato:** `dev.js`: niente più Base, la modalità salvata resta (default Avanzata), pulsante globale `#gdcBack` («‹ Avanzata», ricarica la pagina); tolti i tre vecchi pulsanti «‹ Modalità» (regia, camera, Home Preview). Test 00/40/41/42 passati; i test con il browser (32 e altri) erano in corso al momento del salvataggio: da riverificare.
Decisione: la parte di codice «base» (classi `.base-only`, ecc.) non è stata ripulita: è il comportamento normale fuori da Avanzata.

**File consegnati/modificati:** `docs/dev.js`, `docs/ui/ponte.js`, `docs/ui/ponte-camera.js`, `docs/dashboard/18-pubblica.js`, `tests/cases/32-modalita-pubblica.mjs`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 18:40] r128: dati d'esempio tolti dalle schermate (lato Grafica)

**Riepilogo:** Unito il commit di Grafica: in modo app le schermate tolgono i pulsanti `esempio-*`, le note `.mock` e i dati demo (storico, preset, nome account, camere); con elenchi vuoti compaiono gli stati vuoti. Tolta la regola CSS che li nascondeva dal ponte (r127). Formato reale di `salva-preset` aggiornato in CONTRATTO.md.

**File consegnati/modificati:** `docs/ui/*`, `docs/ui/ponte.js`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 18:20] r127: preset e storico veri, niente dati d'esempio; profilo 3 attivo

**Riepilogo:** Dopo il primo accesso con un profilo vero: i preset si salvano (prima non facevano niente), la Home mostra solo i dati dell'account (vuoto per un profilo nuovo), i pulsanti «Esempio: …» sono nascosti; il profilo di prova 3 è stato attivato (piano gratis) per i test con i codici.

**Cosa è stato fatto:**
**Bug: il preset non si salvava**
**Sintomo:** «Salva» nell'editor dei preset non faceva niente.
**Causa:** l'azione `salva-preset` era solo un segnaposto che scriveva nel registro.
**Fix applicato:** `GDC_ACCT.savePreset/deletePreset/duplicatePreset` su `ciak_preset` (accetta sia il formato del contratto {nome, info, valori} sia quello piatto che manda l'editor della Home {name, info, loc, res, …}); la lista `preset` della Home e della 05 viene dal database. Provato con rete finta (test 42, 135/135); non ancora provato dall'app con il Supabase vero.
**Bug: dati inventati nella Home** (storico di esempio, preset di esempio, nome «Chiara M.»)
**Causa:** la schermata usa i dati d'esempio quando l'app non manda le liste.
**Fix applicato:** l'app manda sempre `preset` e `storico` (vuoti per un profilo nuovo); lo storico si riempie dalle sessioni create da un account (`ciak_sessioni`, scritta alla creazione della sessione). I pulsanti «Esempio: …» (Home, 05, 06) sono nascosti dal ponte con una regola CSS iniettata; richiesto a Grafica di toglierli dall'app.
- Database: `ciak_preset` e `ciak_sessioni` verificate vuote (nessun dato inventato); profilo di prova 3 attivato (`banned_until` azzerato), piano gratis, per i test con i codici invito.
- `usa-preset` resta senza funzione (applicare il preset alla sessione).

**File consegnati/modificati:** `docs/account.js`, `docs/ui/ponte.js`, `docs/dashboard/18-pubblica.js`, `tests/cases/40-ponte-schermate.mjs`, `tests/cases/42-account.mjs`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 17:45] Creati i 3 profili di prova

**Riepilogo:** Creati direttamente nel database (già confermati, senza email) tre profili di prova: `gdciateam.ciak1@gmail.com` (piano gratis), `gdciateam.ciak2@gmail.com` (Pro), `gdciateam.ciak3@gmail.com` (pronto ma sospeso).

**Cosa è stato fatto:** inserimento in `auth.users`/`auth.identities` e riga in `ciak_profili` (nomi «Prova 1/2/3»). Il profilo 3 ha l'accesso bloccato fino al 2099 (`banned_until`): per attivarlo basta azzerare quel campo. La password è comunicata a Gianluca in chat e NON è scritta nel repository (pubblico). Accesso non provato dall'app: da questo ambiente il Supabase non è raggiungibile.
Nota: gli indirizzi con il punto non sono alias di gdciateam@gmail.com (per Gmail il punto non conta, quindi sono indirizzi diversi): le email di recupero password e di conferma NON arriverebbero a Gianluca.

**File consegnati/modificati:** nessun file di codice (solo database).

---


### [2026-12-13 17:25] r125: registrazione senza email (account già esistenti, limite email)

**Riepilogo:** Dai log di Supabase: le email usate nelle prove (gdciateam@gmail.com, giangino1@libero.it) erano già account dell'altra app (settembre); la registrazione ripetuta non manda email, e i link via email hanno superato il limite orario di Supabase (429 over_email_send_rate_limit). L'app ora lo dice chiaramente (r125).

**Cosa è stato fatto:**
**Bug: «non arriva la mail» e «Accedi» non funziona**
**Sintomo:** nessuna email dopo «Crea account» e dopo «Mandami il link»; accesso con password rifiutato.
**Causa (accertata dai log auth):** `user_repeated_signup` (account già esistente: Supabase non manda nulla e l'app mostrava «link inviato»); poi 429 sul limite di invio email del servizio email integrato di Supabase; l'account gdciateam@gmail.com non ha password (nato con link), quello libero.it ha una password impostata a settembre dall'altra app.
**Fix applicato:** `signUp` riconosce la risposta senza identità («esiste già un account»); messaggio del limite email più chiaro; test 42 (127→128 controlli). Da fare lato Gianluca: disattivare «Confirm email» per le prove o usare indirizzi mai usati.
Il servizio email integrato di Supabase ha un limite molto basso: per i profili veri serve un SMTP proprio (dopo dominio).

**File consegnati/modificati:** `docs/account.js`, `tests/cases/42-account.mjs`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 17:00] r124: link delle email di Supabase che non si aprivano

**Riepilogo:** Il link di conferma dell'email portava a un indirizzo non raggiungibile («Safari non può aprire la pagina»); l'app ora indica a Supabase la pagina a cui tornare, ma resta da impostare l'indirizzo del sito nel pannello Supabase.

**Cosa è stato fatto:**
**Bug: link di conferma email non apribile**
**Sintomo:** dopo la registrazione, il link nella email dà «connessione al server non riuscita» su Safari.
**Causa (probabile, non verificata dal pannello):** `account.js` non passava `redirect_to` e Supabase usa l'indirizzo di default del sito (localhost).
**Fix applicato:** r124: `redirect_to` = pagina dell'app su registrazione, link via email e password dimenticata (test 42). Da fare nel pannello Supabase (Authentication → URL Configuration): Site URL = `https://giandcdalcorso11-coder.github.io/Video-system-GDC-studio/` e in Redirect URLs `https://giandcdalcorso11-coder.github.io/Video-system-GDC-studio/**`. L'email è con ogni probabilità già confermata dal primo clic: basta accedere con la password.

**File consegnati/modificati:** `docs/account.js`, `tests/cases/42-account.mjs`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 16:40] r123: correzione scheda Accedi/Crea account nella 02

**Riepilogo:** Unito il fix di Grafica alla 02.

**Cosa è stato fatto:**
**Bug: toccando «Crea account» si tornava subito su «Accedi»**
**Sintomo:** la scheda non cambiava.
**Causa:** l'app mandava `scheda` a ogni aggiornamento e la schermata lo applicava sempre.
**Fix applicato:** lato Grafica: `scheda` vale solo come scheda iniziale e quando cambia valore. Nessuna modifica nostra. Da confermare a vista.
Per aprire direttamente «Crea account» basta impostare `ACC.scheda = "crea"` prima di montare (`openAcc("crea")`).

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 16:25] r122: tipo di account nel profilo (nessun selettore)

**Riepilogo:** Gianluca ha deciso che il selettore della tipologia di account non serve (il piano lo cambia Claude via SQL) e ha chiesto un badge nel profilo con il tipo di account; la Home di Grafica ha già il testo `account-piano` nei quattro layout, quindi l'app lo riempie con «Account gratuito» / «Account Pro» (rilasciata r122). Nessuna richiesta a Grafica.

**Decisioni prese:**
- Contesto: serviva distinguere i profili di prova.
- Decisione: nessun selettore nelle schermate; badge = `account-piano` della Home; piano cambiato via SQL su `ciak_profili.piano`.
- Da rivedere se: servono più tipi (es. Pass a ore attivo) nel badge.

**File consegnati/modificati:** `docs/ui/ponte.js`, `docs/dashboard.html`, `docs/camera.html`, `docs/ui/*`.

---


### [2026-12-13 16:10] r121: schermata 02 Accesso e modulo account (Preview)

**Riepilogo:** Unita la schermata 02 «Accesso e registrazione» di Grafica e scritto il modulo account dell'app (registrazione, accesso, link via email, password dimenticata, uscita, profilo) collegato al Supabase GDC project 2; rilasciata r121. Non provato con un account vero: da questo ambiente il Supabase non è raggiungibile.

**Cosa è stato fatto:**
- `docs/account.js` (`GDC_ACCT`): Supabase Auth via REST, sessione in localStorage con rinnovo del token, profilo letto da `ciak_profili` (creato con `ciak_crea_profilo` al primo accesso), piano `nessuno|gratis|pro`, errori in italiano, rientro dal link della email (`#access_token`).
- `docs/ui/ponte.js`: azioni `accedi`, `crea-account`, `manda-link`, `password-dimenticata`, `reinvia-link`, `continua-senza-account`, `indietro`; la schermata 02 si apre a tutto schermo da «Accedi»; la Home riceve `account`, `account-nome`, `account-iniziale`, `account-piano`, `colori-modificabili`; `esci` fa uscire dall'account se si è dentro.
- `accedi-google`, `accedi-apple`, `usa-codice-invito`: per ora mostrano «non ancora attivo» (provider non configurati; la funzione `redeem_code` della migrazione 0002 non è applicata).
- Test nuovo 42 (rete finta) e test 40 aggiornato: 126/126.
- Grafica ha anche cambiato i testi in «camere/regia/dispositivi»; sulle schermate 11/12/13 «questo dispositivo».

**Da fare / da verificare:**
- Gianluca crea 3/4 profili di prova dalla schermata; se Supabase chiede la conferma via email, disattivarla nel pannello (Authentication) per le prove.
- Per passare un profilo a «pro» lo cambio io via SQL (`ciak_profili.piano`).
- Salvataggio dei preset e delle sessioni su `ciak_preset`/`ciak_sessioni`; `ciak_diritti()` al posto di `Plan.max`.
- Selettore tipologia account (solo prove) richiesto a Grafica: non è nella 02 ricevuta.

**File consegnati/modificati:** `docs/account.js`, `docs/ui/ponte.js`, `docs/dashboard.html`, `docs/camera.html`, `docs/ui/*`, `tests/cases/40-ponte-schermate.mjs`, `tests/cases/42-account.mjs`.

---


### [2026-12-13 15:25] r120: testi «camere/regia/dispositivi»

**Riepilogo:** Unito il commit di Grafica solo di testi (Home e 05): «camere/regia/dispositivi» al posto di «telefoni/PC/iPad». Nessun cambio di contratto. Regola in `design/BRAND.md`; da allineare i testi generici dell'app (messaggi, etichette) dove compaiono «telefono»/«PC».

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`, `design/`.

---


### [2026-12-13 15:15] Profili: tabelle `ciak_*` nel progetto GDC project 2

**Riepilogo:** Decisione di Gianluca di partire dai profili sul progetto Supabase "GDC project 2" (`mjcnvpwjvwrucwjptgiu`) con prefisso `ciak_` a tutte le tabelle; applicata la prima migrazione (profili, preset, sessioni, funzioni) e verificata con il controllo di sicurezza.

**Decisioni prese:**
- Contesto: serviva sapere dove creare i profili. Il collegamento `supabase_GDC` punta a un altro progetto con dati di altre app (tabella `profiles` già usata), quindi scartato.
- Decisione: progetto GDC project 2, solo tabelle/funzioni `ciak_*`, nessun trigger su `auth.users` (l'auth è condiviso con l'app "thumb": il profilo Ciak si crea dall'app con `ciak_crea_profilo()` al primo accesso). Profili di prova: 3/4 account veri (email+password) creati dall'app come farebbero gli utenti reali. Tipologie di account: nessun account (nessuna riga), gratis, pro/pass (campo `piano` = gratis|pro).
- Alternative scartate: nuovo progetto vuoto (rimandato: si migra più avanti, quando ci saranno dominio e marchio); progetto `supabase_GDC` (dati di altre app).
- Da rivedere se: vogliamo auth separato dall'altra app (migrazione a progetto dedicato).

**Cosa è stato fatto:**
- Migrazione `supabase/migrations/0010_ciak_profili.sql`, applicata: `ciak_profili` (nome, lingua, tema, piano), `ciak_preset` (nome, info, valori jsonb), `ciak_sessioni`; sicurezza a livello di riga: ognuno vede solo le sue righe; l'utente può cambiare solo nome/lingua/tema, il piano solo l'amministratore via SQL; `ciak_crea_profilo(nome)` e `ciak_diritti()` (camere_max, res_max, colori) solo per utenti collegati.
- I limiti per piano in `ciak_diritti()` (nessuno 2 camere/720p, gratis 4/1080p, pro 16/4K con colori) sono valori PROVVISORI inventati, da decidere con Gianluca.
- Controllo di sicurezza Supabase: le nostre funzioni non sono eseguibili da utenti anonimi; restano avvisi preesistenti dell'altra app (`is_master`, `owns_client`, `owns_storage_path`) e la protezione password compromesse disattivata (impostazione del pannello Supabase).

**Da fare:** modulo account nell'app (registrazione, accesso, uscita, profilo) quando Grafica consegna la schermata di accesso con il selettore tipologia (nessun account / gratis / pro-pass, solo per le prove); controllare se la conferma email è attiva per i profili di prova; collegare `ciak_diritti()` al posto di `Plan.max`; salvare preset e sessioni.

**File consegnati/modificati:** `supabase/migrations/0010_ciak_profili.sql`.

---


### [2026-12-13 14:45] r119: qualità (res) al posto di hq/land e altezza pagine

**Riepilogo:** Unito il commit di Grafica: nei preset/impostazioni `hq` e `land` sono sostituiti da `res` ('720p'|'1080p'|'4K', il 4K è Pro); corretto il bug dell'altezza delle schermate multi-layout; rilasciata r119. Discussione con Gianluca sul nuovo Supabase: proposto di creare il progetto dedicato (UE, solo email) e partire dai profili con una migrazione da rivedere; in attesa della sua risposta.

**Cosa è stato fatto:**
**Bug: pagina tagliata a 688 px su iPad orizzontale / spazio vuoto in fondo**
**Sintomo:** quando il contenuto cresceva con una transizione CSS la pagina restava tagliata e non scorreva.
**Causa:** (Grafica) l'altezza `rh` veniva misurata una sola volta dopo il render.
**Fix applicato:** ResizeObserver lato Grafica; rigenerato `docs/ui`. Da confermare su iPad.
Contratto: `impostazioni` di `crea-sessione` = {main,res,cmd,conf,stat,pc,del,view,rec}; azione locale `scegli-qualita`. L'app per ora ignora `impostazioni`.

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 14:30] r118: preset visibili con l'esempio e «Personalizza prima» nella 05

**Riepilogo:** Unito il commit di Grafica: la scelta dell'esempio «con/senza account» ora vince sul bind dell'app (così si vedono i preset), e la 05 ha dentro «Personalizza prima» le impostazioni dell'editor preset; rilasciata r118.

**Cosa è stato fatto:**
**Bug: preset e «+ Nuovo preset» non visibili (r117)**
**Sintomo:** Gianluca non vedeva né i preset né il pulsante.
**Causa:** l'app passa `account`="no" (nessun account ancora) e la schermata nascondeva i preset; il bind dell'app vinceva sull'esempio.
**Fix applicato:** lato Grafica (`accSet`: la scelta locale vince). Nessuna modifica nostra: l'app resta `account`="no" finché non ci sono account veri. Da confermare a vista.
Contratto 05: `crea-sessione` porta anche `impostazioni {main,hq,land,cmd,conf,stat,pc,del,view,rec}` (l'app per ora le ignora); nuove azioni locali `spunta`, `scegli-modo`, `scegli-vista`; `salva-preset` = `{preset:{nome,info,valori}}`.

**Da fare:** applicare `impostazioni` alla sessione (modo di avvio, HQ, orizzontale, comandi, conferma, ecc.) quando si decide il modello preset.

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 14:05] r117: editor dei preset nella Home (modello nuovo)

**Riepilogo:** Unito il commit di Grafica con l'editor «I tuoi preset» nel menu account della Home; rilasciata r117. Nuovo modello dei preset (`nome`, `info`, `valori` con `loc/cam/col/main/hq/land/rec/conf/stat/pc/del/view`), bind `colori-modificabili`.

**Cosa è stato fatto:** merge, rigenerazione `docs/ui`, versioni r117, test 00/40/41. L'app non ha ancora funzioni per i preset (serve account/Supabase): la lista `preset` resta vuota e `colori-modificabili` non è passato. Il modello dati resta da definire con Gianluca (vedi `design/PRESET.md`). Idea futura: tre colori dell'app personalizzabili (Pro+account) tramite ruoli principale/secondario/terziario.

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`, `design/`.

---


### [2026-12-13 13:50] r116: 05 senza selettore camere (limite dal piano)

**Riepilogo:** Unito il commit di Grafica che toglie «camere previste» dalla 05; `crea-sessione` non porta più `camere`, quindi il numero massimo di camere ora è sempre quello del piano (`Plan.max`). Rilasciata r116.

**Cosa è stato fatto:** `PubUI.createFrom` salva `gdc.camsExpected = Plan.max` (prima `p.camere` o 3, che senza il campo sarebbe diventato 3 per errore). Grafica ha aggiunto `design/PRESET.md` (bozza delle voci di un preset, da decidere con Gianluca): serve per il futuro modello dati dei preset.

**File consegnati/modificati:** `docs/dashboard/18-pubblica.js`, `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`, `design/PRESET.md`.

---


### [2026-12-13 12:40] r115: preset base di Grafica e intro Home

**Riepilogo:** Unito il commit di Grafica (05 iPad + Home): i preset base Studio/Sport/Esperienze/Eventi stanno ora nella schermata, quindi l'app non li invia più come lista (evita doppioni) e usa gli stessi id; rilasciata r115.

**Cosa è stato fatto:** `GDC_PUB.PRESETS` rinominati (studio, sport, esperienze, eventi; default "studio" al posto di "generico"); `ponte.js`: lista `preset` vuota e bind `account`="no" (nascondendo «+ Nuovo preset» finché non c'è un account). Intro Home: ora solo alla prima volta per scheda (comportamento di Grafica, nessuna modifica nostra). `salva-preset` resta senza funzione (serve account).

**Decisioni prese:**
- Contesto: Grafica ha spostato i preset base nella schermata.
- Decisione: l'app passa solo i preset dell'account (nessuno per ora).
- Da rivedere se: i preset base devono avere valori di partenza veri (camere, comandi) letti dall'app.

**File consegnati/modificati:** `docs/pub.js`, `docs/dashboard/18-pubblica.js`, `docs/ui/ponte.js`, `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`.

---


### [2026-12-13 12:15] r114: ripristino stile campi/card e layout iPad della schermata 05

**Riepilogo:** Unito il ramo di Grafica che ripristina lo stile di `.inp` e `.card` (persi nelle schermate non Home da ~r105 perché `gen_ui.py` tagliava il CSS per numero di riga) e aggiunge il layout `wide` iPad alla schermata 05; rilasciata r114.

**Cosa è stato fatto:**
**Bug: campi di testo e card senza stile nelle schermate 05/06/11/12/13**
**Sintomo:** campi come "Nome della sessione" non arrotondati.
**Causa:** (indicata da Grafica) righe nuove dell'header Home hanno spostato le regole fuori dal taglio di `gen_ui.py`.
**Fix applicato:** riordino lato Grafica; ho rigenerato `docs/ui` e verificato che `.inp` sia di nuovo in `componenti.css`. Resta da confermare a vista su iPad.
Contratto 05: su layout iPad/wide non c'è più `cambia-tema`; `aiuto` anche dal pallino "?".

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`, `design/mockup/`.

---


### [2026-12-13 11:55] r113: ritocchi Home (freccia per camera) e verifica tema automatico

**Riepilogo:** Unito l'ultimo commit Home di Grafica (r113); verificato che l'app passa `tema=auto` quando l'utente ha "Auto" (solo se salvato "light"/"dark" passa chiaro/scuro), quindi il tema chiaro di notte non dipende dall'app.

**Cosa è stato fatto:** merge, rigenerazione `docs/ui`, versioni r113, test 00/40/41. Controllo di `ponte.js`/`ponte-camera.js`: nessun valore già risolto passato alla schermata.

**Decisioni prese:**
- Contesto: Grafica segnalava la Home chiara di notte con tema automatico.
- Decisione: nessuna modifica all'app; se persiste, controllare `gdc.pvTheme` salvato sul dispositivo (valore "light").

---


### [2026-12-13 11:35] r112: Home telefono (caricamento in ritardo / zone nere)

**Riepilogo:** Unito il commit di Grafica che sistema la scheda "Come funziona" in ritardo sull'iPhone; il motore condiviso `ciak-ui.js` non riscrive più style/data-e degli elementi `data-sc` a ogni render. Rilasciata r112.

**Cosa è stato fatto:** merge, rigenerazione `docs/ui`, versioni r112, test 00/40/41.

**File consegnati/modificati:** `docs/ui/*`, `docs/dashboard.html`, `docs/camera.html`, `design/mockup/ui-sorgenti/`.

---


### [2026-12-13 11:20] r111: ritocchi Home di Grafica (pulsante Impostazioni)

**Riepilogo:** Unito il commit di Grafica con il pulsante "Impostazioni" nell'header della Home (azione `impostazioni` già esistente) e l'altezza del formato live senza spazio vuoto; rilasciata r111.

**Cosa è stato fatto:** merge di `claude/grafica-mockup`, rigenerazione `docs/ui`, versioni portate a r111 (dashboard e camera), `versiona.py`, test 00/40/41 (114/114 OK).

**File consegnati/modificati:** `docs/ui/*.html`, `docs/dashboard.html`, `docs/camera.html`, sorgenti in `design/mockup/`.

---


### [2026-12-13 11:00] Punto della situazione: Preview con schermate di Grafica (r83–r110) e cosa resta aperto

**Riepilogo:** Dalla r83 alla r110 la Preview usa le schermate vere di Grafica (Home 01, Nuova sessione 05, Regia 06 e, sul telefono, Permessi 11 e Ripresa 12) collegate dal ponte; l'iPad+iPhone hanno provato il flusso completo (QR vero, REC/STOP, Termina sessione) con esito positivo; restano da verificare logo/flash su Safari, camera 11/12 su iPhone e da collegare la 13.

**Cosa è stato fatto (sintesi, dettagli nelle voci sopra):** schermate collegate via `ui/ponte.js` (regia) e `ui/ponte-camera.js` (camera); Termina sessione diretta (`PubUI.leave`); video live sopra le schermate con `object-fit: contain`; modulo Nuova sessione con canale e QR veri già prima di creare; Home 01 sempre più rifinita da Grafica (layout PC/largo/iPad/telefono, interruttore vista, logo con CIAK tracciato); anti-cache: `?v=` agli iframe e alle sottorisorse (`docs/ui/versiona.py`), etichetta "app rNN · schermata rNN" in Preview, test 41. Procedura di rilascio fissa (vedi voce r97). Nota: il contatore "Versione" del documento era stato incrementato in parallelo anche dall'altra sessione, per questo qui salta da 119 a 133.

**Problemi aperti:**
- Logo/flash su Safari: tre tentativi di Grafica (r95, r96, r98), non ancora confermati dall'utente.
- Camera 11/12 su iPhone: mai provate (nessun log di prova dopo la r91).
- Schermata 13 (invio file): non collegata; servono elenco clip e stato invio dopo la fine sessione.
- Placeholder senza funzione: aiuto, continua senza audio, tieni schermo acceso, indietro (camera); accedi, apri sessione, preset, impostazioni, ecc. (regia/Home: dipendono da account/Supabase dedicato).
- Test 32/33 (vecchia modalità Pubblica) e `piano-test-interno.md` da aggiornare.
- Da fare lato Grafica: schermate 07, 08, 09, 10; ritocchi Home raggruppati.
- Invariati: Supabase dedicato + dominio dopo consulto sul marchio; DaVinci con clip `_slow2x` quando c'è il PC; test multi-camera.

**File:** documento-sessione-video-system-gdc-studio.md

---

### [2026-12-13 10:00] Home da telefono: header e testi "Come funziona" (r110)

**Riepilogo:** Su richiesta dell'utente, unito il ramo di Grafica: header telefono con menu a sinistra e logo al centro, testi dei tre passi di "Come funziona" con il claim. Contratto invariato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 09:00] Home da telefono: ritocchi (r109)

**Riepilogo:** Su richiesta dell'utente, unito il ramo di Grafica: layout telefono con camere più in alto, titolo più piccolo, features a due colonne, reveal e margine nel carosello "Come funziona". Contratto invariato. Rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 08:00] Home da telefono: menu a tendina e stage (r108)

**Riepilogo:** Layout telefono della Home: header con menu a tendina, regia in alto e 2 camere casuali in basso (richiesta dell'utente dopo la prova su iPhone). Layout iPad/wide/PC non toccati; contratto invariato. Grafica ora raggruppa i ritocchi e passa alle schermate 07–10.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 07:00] Home: header con pillole concentriche (r107)

**Riepilogo:** Solo aspetto (header con pillole concentriche, CIAK e STUFF alla stessa altezza). Unito, rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 06:00] Home: testi delle camere e titoli più grandi (r106)

**Riepilogo:** Solo aspetto. Unito, rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 05:00] Home: titolo "Cosa fai in questa sessione?" (r105)

**Riepilogo:** Solo testo del titolo della Home. Unito, rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 04:00] Home: header con menu a sinistra e logo al centro (r104)

**Riepilogo:** Solo aspetto: "Come funziona" e "Aiuto" a sinistra, logo al centro, titoli Gira/Dirigi/Consegna più grandi. Unito, rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 03:00] Home: contorno azzurro ai pulsanti dell'header, movimento delle schede per blocchi (r103)

**Riepilogo:** Solo aspetto (nessuna nuova azione o dato): contorno azzurro ai pulsanti dell'header e movimento delle features per blocchi con zona ferma ampia. Unito, rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 02:00] Home: schede che sfarfallavano a fine scorrimento (r102)

**Bug: le schede della Home sfarfallavano tra posizione di riposo e di scorrimento**

**Sintomo:** a fine scorrimento (o al resize della barra di Safari) le schede saltavano.
**Causa (diagnosi di Grafica):** il motore `ciak-ui.js` a ogni render riscrive lo style e toglie gli attributi non nel template, azzerando le variabili impostate dallo scroll fino al ridisegno successivo.
**Fix applicato:** in `gen_home_ui.py` `dopo()` ridipinge subito dopo ogni render. Unito, rigenerato, versionato; da verificare su iPad. Regola per il futuro: stili scritti da JS su nodi del template vanno ridipinti in `dopo()`.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 01:00] Home: sezione "Pensato per girare" con 15 schede (r101)

**Riepilogo:** Grafica ha aggiunto alla Home la sezione "Pensato per girare" (15 funzioni in Gira/Dirigi/Consegna; Rallentatore 2× "In sviluppo", Cloud "In arrivo") e animazioni legate allo scorrimento della finestra; nell'iframe senza scroll proprio restano ferme e tutto è visibile (voluto). Nessuna nuova azione o dato. Unito, rigenerato, versionato.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-13 00:00] Home: camere senza numero, testi 12/13 (r100)

**Riepilogo:** Grafica: nella Home le camere si vedono senza numero; `scegli-camera {n}` significa solo "voglio fare la camera" (il numero lo assegna la regia; il ponte apre già camera.html senza usare n). Testo "Tieni il telefono fermo" nelle schermate 12/13. Unito, rigenerato, versionato.

**File:** docs/ui/* (rigenerati), docs/dashboard.html, docs/camera.html

---

### [2026-12-12 23:00] Tema a 3 icone e Home aggiornata (r99)

**Riepilogo:** Grafica: selettore del tema a 3 icone, azione locale `cambia-tema {tema: auto|light|dark}`; camere in posizioni casuali, testi Gira/Dirigi/Consegna, header con menu centrato. Unito, rigenerato, versionato. Il ponte (regia e camera) ora ricorda il tema scelto (`gdc.pvTheme`) per le schermate successive.

**File:** docs/ui/* (rigenerati), docs/ui/ponte.js, docs/ui/ponte-camera.js, docs/dashboard.html, docs/camera.html

---

### [2026-12-12 22:00] Logo: apertura delle lineette con transform; Home larga con telefoni sfalsati (r98)

**Riepilogo:** Grafica: le barre del logo si animavano con width/height/rx CSS (Safari non li anima); ora attributi finali + `transform: scale` (transform-box fill-box). Home larga: telefoni sfalsati (2+2 a diverse altezze), linee verso la regia senza incroci. Unito, rigenerato, versionato (procedura di rilascio). Nessun cambio ad azioni o dati.

**File:** docs/ui/01-home.html, docs/dashboard.html, docs/camera.html

---

### [2026-12-12 21:00] Controllo cache a ogni rilascio della Preview (r97)

**Riepilogo:** Su richiesta dell'utente, ogni aggiornamento della Preview ora verifica la cache: l'utente vede nell'angolo in basso a destra "app rNN · schermata rNN" (rosso con "⚠ vecchia: ricarica" se la schermata di Grafica è di una versione diversa dall'app), e un test controlla la coerenza delle versioni.

**Procedura di rilascio (da seguire sempre):** 1) merge del ramo di Grafica; 2) `gen_ui.py` con `USCITA=../../../docs/ui`; 3) bump `?v=` e PAGE_VERSION in dashboard.html e camera.html; 4) `python3 docs/ui/versiona.py`; 5) `node tests/run.mjs '^(00|40|41)'` (il test 41 fallisce se una versione non coincide); 6) commit e push; 7) dire all'utente la versione attesa e di controllare l'etichetta.

**File:** tests/cases/41-cache-versioni.mjs, docs/ui/ponte.js, docs/ui/ponte-camera.js, docs/dashboard.html, docs/camera.html, docs/ui/*.html

---

### [2026-12-12 20:00] Flash del logo con filtri SVG veri (r96)

**Riepilogo:** Terzo tentativo di Grafica sul lampo del logo: filtri SVG `<filter>` con feGaussianBlur (Safari li applica agli elementi SVG, a differenza dei filtri CSS) per bagliore ampio e stretto. Unito, rigenerato docs/ui. Nessun cambio ad azioni o dati. Da verificare su iPad.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-12 19:00] Home: layout largo con 4 telefoni, flash del logo senza filtri (r95)

**Riepilogo:** Grafica ha ridotto il layout largo a 4 telefoni (2 per lato), header più sottile, e rifatto il flash del logo con sole animazioni di fill/stroke/opacità (Safari non applica brightness+blur agli SVG). Unito, rigenerato docs/ui, rilanciato `versiona.py`. Nessun cambio ad azioni o dati.

**File:** docs/ui/01-home.html (rigenerato), docs/dashboard.html, docs/camera.html

---

### [2026-12-12 18:00] Le schermate non si aggiornavano: cache di Safari (r94)

**Bug: le modifiche di Grafica non comparivano nonostante la nuova versione**

**Sintomo:** l'utente vede r93 ma Home e interruttore come prima.
**Causa (probabile, non verificata su iPad):** l'iframe caricava `ui/01-home.html` e le sottorisorse (`tokens.css`, `componenti.css`, `ciak-ui.js`) senza numero di versione, quindi Safari riusava copie vecchie. Solo i moduli dell'app avevano `?v=`.
**Fix applicato:** gli iframe si aprono con `?v=rNN`; `docs/ui/versiona.py` aggiunge `?v=rNN` alle tre sottorisorse in ogni schermata. Va lanciato dopo ogni `gen_ui.py` e a ogni cambio di versione (la versione si legge da dashboard.html).

**File:** docs/ui/versiona.py, docs/ui/ponte.js, docs/ui/ponte-camera.js, docs/ui/*.html, dashboard.html, camera.html

---

### [2026-12-12 17:00] Home con layout "largo" per tablet orizzontale (r93)

**Riepilogo:** Grafica ha aggiunto alla Home un quarto layout (wide, 1180) per iPad in orizzontale e finestre larghe e basse; scelta col punteggio scala × larghezza usata. Unito, rigenerato docs/ui. Nessuna nuova azione o dato.

**File:** docs/ui/01-home.html, ciak-ui.js (rigenerati), docs/dashboard.html, docs/camera.html

---

### [2026-12-12 16:00] Grafica: flash logo, interruttore vista, scala in altezza (r92)

**Riepilogo:** Unito il ramo di Grafica e rigenerato docs/ui: flash del logo (stop-color via style, Safari non risolveva var() nell'attributo), interruttore a tre posizioni PC | Auto | Tablet, scala = min(larghezza, altezza) per 01, 05, 11, 13; a 1180×688 la Home sta intera. Nessuna nuova azione di servizio. Da verificare su iPad.

**File:** docs/ui/* (rigenerati), docs/dashboard.html, docs/camera.html

---

### [2026-12-12 15:00] Schermate camera 11 e 12 di Grafica collegate nella Preview (camera r91)

**Riepilogo:** Unito il ramo di Grafica (camera 11 permessi, 12 in ripresa, 13 invio file) e rigenerato docs/ui. Collegate 11 e 12 nella Preview della camera; la 13 non ancora.

**Cosa è stato fatto:** nuovo `docs/ui/ponte-camera.js` (`CiakCam`, stesso contratto della regia): 11 con fase ask/richiesta/pronta/negato/microfono ricavata dallo stato reale della camera, azioni richiedi/riprova permessi, vai-alla-camera, lascia-sessione; 12 con nome, tempo REC, batteria, collegamento, modo, spazio, clip, comandi sul telefono, REC/STOP/foto locali (solo se la regia lo permette), zoom, esci; il video della camera (`#stage`) è posizionato sopra lo slot "video". `17-pubblica.js` usa le schermate di Grafica al posto della vecchia grafica. Placeholder loggati: aiuto, continua-senza-audio, tieni-schermo-acceso, indietro. Da verificare su iPhone.

**Da fare:** schermata 13 (invio file: serve elenco clip e stato invio dopo la fine sessione); richieste dell'utente a Grafica: effetto flash dopo il battito delle lineette nel logo, interruttore a scorrimento per PC/dispositivo, dimensioni che non entrano sull'iPad.

**File:** docs/ui/ponte-camera.js, docs/camera/17-pubblica.js, docs/camera.html, docs/ui/11-13 (generati)

---

### [2026-12-12 14:00] Logo CIAK come tracciato nei sorgenti di Grafica (r90)

**Riepilogo:** Grafica ha convertito CIAK in tracciato nei sorgenti (stessa diagnosi); unito il ramo, rigenerato docs/ui, rimosso `post_logo.py` (non serve più). Se Safari mostra ancora problemi, il sospetto successivo di Grafica è il filtro brightness+blur dell'animazione "ck", da sostituire con una dissolvenza.

**File:** docs/ui/01-home.html (rigenerato), docs/ui/post_logo.py (rimosso), docs/dashboard.html

---

### [2026-12-12 13:00] Logo CIAK schiacciato su Safari: causa e correzione (r89)

**Bug: scritta CIAK schiacciata nell'animazione del logo (Home, iPad Safari)**

**Sintomo:** screenshot dell'utente: CIAK ridotta a una striscia piatta, STUFF visibile.
**Causa:** nel logo animato la parola CIAK era un `<text>` SVG con `textLength` + `lengthAdjust="spacingAndGlyphs"` e font Jost: Safari non lo gestisce bene (e il font in SVG può non essere ancora caricato). STUFF e GDC erano già tracciati.
**Fix applicato:** `docs/ui/post_logo.py` converte CIAK in tracciati vettoriali dalle lettere Jost 700, con la stessa larghezza (497). Va rilanciato dopo ogni `gen_ui.py` finché Grafica non lo fa nei sorgenti. Verificato in Chromium (lettere corrette); su Safari da confermare dall'utente.

**File:** docs/ui/post_logo.py, docs/ui/01-home.html, docs/dashboard.html

---

### [2026-12-12 12:00] Prova iPad+iPhone con QR vero: flusso ok, correzioni (r88)

**Riepilogo:** Dai log il flusso Home → Regia → crea sessione → Regia 06 → REC/STOP → Termina funziona; restano video tagliato, uscita dalla sessione e logo schiacciato.

**Cosa è stato fatto:** video live con `object-fit: contain` (prima `cover` lo tagliava); con la sessione aperta "Indietro" mostra la Home sopra la regia e "Regia" ci torna; "Termina sessione" ora crea un canale nuovo invece di cancellare l'abbinamento (prima la pagina ricaricata restava senza collegamento, nessun log e nessun modo di rientrare). Logo: in Chromium (unico browser qui) il logo è corretto, quindi il difetto è specifico di Safari: chiesto a Grafica un logo come grafica vettoriale invece che testo con font.

**Nota:** misure iPad Air: finestra 1180×688, dpr 2, schermo 820×1180, tocco sì → layout "ipad".

**File:** docs/ui/ponte.js, docs/dashboard/18-pubblica.js, docs/dashboard.html

---

### [2026-12-12 11:00] QR vero già nel modulo Nuova sessione (r87)

**Riepilogo:** Il video live nella Regia 06 funziona (conferma utente). Richiesta: nel modulo Nuova sessione il QR deve già essere quello giusto, per collegare le camere dalla pagina della Preview.

**Cosa è stato fatto:** `PubUI.openForm()` crea un canale nuovo, lo attiva con un ricaricamento e riapre il modulo (flag `gdc.pvForm`): il QR mostrato è quello vero e le camere si collegano prima di creare la sessione. `create()` mantiene quel canale (non ne crea un altro); `closeForm()` per "Indietro". Dopo "Crea sessione" le camere rientrano da sole (richieste di ingresso da accettare, se la conferma è attiva). Da verificare su iPad+iPhone.

**File:** docs/dashboard/18-pubblica.js, docs/ui/ponte.js, docs/dashboard.html

---

### [2026-12-12 10:00] Video live nella Regia 06 (r86)

**Riepilogo:** Dai log: Termina sessione ora funziona (session_end inviato, la camera esce); l'anteprima video arriva alla regia (15 fps, 360x202) ma non si vedeva nella Regia 06.

**Bug: nessun video live nella Regia 06**

**Sintomo:** camera collegata, anteprima WebRTC attiva nei log, ma riquadro vuoto.
**Causa:** il ponte spostava il `<video>` dentro l'iframe; l'app lo cerca nel documento principale (`[data-vid]`) e non lo trovava più, quindi non gli assegnava il flusso. Inoltre lo spostamento avveniva una volta sola.
**Fix applicato:** i video restano nel documento principale, in un livello `#pvVideo` sopra l'iframe, posizionato a ogni frame sui segnaposto (con ritaglio per le aree a scorrimento); restituiti alla griglia quando la schermata si smonta. Da verificare su iPad.

**QR:** nel form di Nuova sessione (prima di crearla) il QR è quello di esempio della schermata; quello vero compare solo nella fase "pronta", dopo Crea sessione.

**File:** docs/ui/ponte.js, docs/dashboard.html

---

### [2026-12-12 09:00] Termina sessione in Preview, vista-precedente/successiva, misure schermata (r85)

**Riepilogo:** Prova su iPad Air: "Termina sessione" della Regia 06 non faceva nulla; logo e dimensioni PC/iPad ancora sbagliati (da Grafica).

**Bug: Termina sessione non funzionava nella Preview**

**Sintomo:** nei log arriva `azione termina-sessione` ma nessuna conferma né "sessione terminata".
**Causa:** il ponte cliccava il pulsante `#sessEnd` della vecchia regia, che in Preview non è raggiungibile (causa esatta non accertata: nessun log successivo). Non era un problema delle pagine di Grafica.
**Fix applicato:** `PubUI.leave()` (controllo REC, conferma, notifica fine, torno alla Home) chiamato direttamente dal ponte; da verificare su iPad.

**Altro:** azioni `vista-precedente`/`vista-successiva` (erano "sconosciute") mappate su `Views.step`. Il ponte ora registra `misure <schermata>` (finestra, dpr, schermo, tocco, vista, layout, logo) per diagnosticare il layout senza chiedere screenshot.

**File:** docs/ui/ponte.js, docs/dashboard/18-pubblica.js, docs/dashboard.html

---

### [2026-12-12 08:00] Aggiornamento Home 01 e Nuova 05 da Grafica (r84)

**Riepilogo:** Unito il ramo grafica-mockup e rigenerato docs/ui: layout scelto anche per tocco/vista memorizzata, scala con transform (ipotesi sul logo schiacciato in Safari), nuove azioni locali sulla Home (logo, come-funziona, cambia-vista).

**Cosa è stato fatto:** merge, `gen_ui.py` rilanciato, versione r84. Nessuna nuova azione di servizio, quindi ponte invariato. Da verificare su iPad: logo non più schiacciato; altrimenti Grafica vuole iPad/iOS e larghezza CSS.

**File consegnati/modificati:** docs/ui/01-home.html, 05-nuova-sessione.html, ciak-ui.js, docs/dashboard.html

---

### [2026-12-12 07:00] Preview: "Nuova sessione" (05) di Grafica collegata (r83)

**Riepilogo:** Nella Preview, dalla Home "Regia" apre ora la schermata vera Nuova sessione (05) di Grafica; "Crea sessione" crea la sessione reale, mostra QR e camere in attesa, "Apri la regia" passa alla Regia 06.

**Cosa è stato fatto:** `18-pubblica.js`: `ui()`, `render()` (home→01, altro→05), `createFrom(p)` (imposta preset, conferma, camere previste, comandi, `gdc.pvPronta`). `ponte.js`: azioni crea-sessione, accetta/rifiuta-camera, apri-regia, copia-link, indietro; `statoNuova()` (fase form|pronta, nome, codice, camere-n/max, liste preset e camere collegate/in-attesa); riempimento slot QR; `syncRegia()` alterna 05 (pronta) e 06. Test 40 esteso (110/110; solo controlli statici, il browser qui non c'è). Versione r83.

**Da verificare su iPad:** Home → Regia → form → Crea sessione → QR/camere in attesa → Apri la regia → Regia 06.

**File consegnati/modificati:** docs/ui/ponte.js, docs/dashboard/18-pubblica.js, docs/dashboard.html, tests/cases/40-ponte-schermate.mjs

---

### [2026-12-12 06:00] Sessione Sistema — r82: la Home nuova compare davvero in Preview; tolte le anteprime

**Bug: la Preview mostrava ancora la Home vecchia**
**Sintomo:** dopo r81 Gianluca vedeva la Home di prima.
**Causa:** in `ponte.js` e `18-pubblica.js` controllavo `window.CiakBridge` e `window.PubUI`, ma sono dichiarati con `const` e quindi non sono proprietà di `window`: il controllo falliva sempre e si ripiegava sulla vecchia Home (e la Regia di Grafica non veniva mai montata). Lo stesso errore valeva per "scegli-regia" e "inizia-sessione".
**Fix applicato:** controlli con `typeof … !== "undefined"`. Da confermare sull'iPad.

**Decisione (Gianluca):** le pagine statiche `docs/anteprima/` e il collegamento "Schermate di riferimento" sono **rimossi del tutto**; le schermate nuove vivono solo nella Preview (`docs/ui/` collegato dal ponte). Eliminati anche la Home provvisoria r78 (con `?vecchia=1`) e `docs/preview.css`. Supera la decisione del 2026-12-11 23:30 (anteprime statiche collegate dalla webapp) e la voce 2026-12-11 sulle anteprime nella webapp.

**File:** docs/ui/ponte.js, dashboard/18-pubblica.js, pub.js, dev.js, camera.html, dashboard.html; cancellati docs/anteprima/*, docs/preview.css

---


### [2026-12-12 05:00] Sessione Sistema — r81: Home di Grafica (schermata 01) nella Preview

**Riepilogo:** unito il ramo Grafica e rigenerato `docs/ui/` (ciak-ui.js ora supporta più layout nello stesso file e `?disp=pc|ipad|tel`; nuova `01-home.html`). In Preview la Home è ora la schermata 01 di Grafica (hub con portatile e telefoni, storico e preset, tema), montata dal ponte dentro `#pubHome`; "scegli-regia" e "inizia-sessione" portano al passo "Che cosa riprendi?" (ancora vecchio), "scegli-camera" apre la camera. Le azioni che dipendono da account e Supabase (accedi, apri-sessione, vedi-tutte-le-sessioni, usa/salva/duplica/elimina-preset, impostazioni, entra-con-codice, come-funziona, aiuto, privacy, termini) sono segnaposto: si registrano nel log senza errore. Stato mandato alla Home: `account: "no"` (resta l'esempio dei mockup per storico e preset). La Home provvisoria r78 resta con `?vecchia=1`. Non provato su browser; test 40 aggiornato (109 controlli con il 00).

**Prossimo:** i passi dopo la Home (Che cosa riprendi → Nuova sessione, pagina 5) e la camera (11, 12, 13) quando Grafica li consegna nel nuovo formato.

**File:** docs/ui/* (rigenerati), docs/ui/ponte.js, dashboard/18-pubblica.js, camera.html, dashboard.html, tests/cases/40-ponte-schermate.mjs

---


### [2026-12-12 04:00] Sessione Sistema — r80: la Regia di Grafica (schermata 06) nella Preview

**Riepilogo:** Grafica ha consegnato la Regia nel nuovo formato (generatore `design/mockup/ui-sorgenti/gen_ui.py`, contratto `CONTRATTO.md`). Generati i file in `docs/ui/` (tokens.css, componenti.css, ciak-ui.js, font, 06-regia.html, CONTRATTO.md) lanciando il generatore con `USCITA=docs/ui` (la scrittura diretta di Grafica in docs/ui è bloccata). Il ponte `docs/ui/ponte.js` ora gestisce tutte le azioni della Regia (rec, stop, foto, modo, rallentatore, scatto-perpetuo, comandi-telefono, dettagli, apri-trasferimenti; rec-tutte, stop-tutte, segna, foto-tutte, aggiungi-camera, termina-sessione, scatto-perpetuo-tutte, modo-tutte, comandi-telefoni, modifica-titolo, vista, percorso-file) e manda nella lista camere anche modo, rallentatore, scatto-perpetuo e stato. In Preview, con una sessione aperta e nella pagina principale, la regia è la schermata 06 a tutto schermo (iframe) sopra la regia di sempre, che resta sotto nascosta e fa da motore; un pulsante "‹ Modalità" in basso a sinistra permette di tornare al selettore.

**Non provato su browser** (qui non c'è); test 40 senza browser: 108/108 controlli (con il test 00). Da verificare sull'iPad: che la schermata si carichi, "pronto" nel registro, anteprime video negli slot, REC, STOP, Segna, Termina sessione, tema, Aggiungi camera.

**Note:** Standby e Rimuovi non hanno pulsante nella Regia (stanno in Dettagli camera 08). I test 32/33 (Pubblica) controllano elementi della vecchia regia e andranno aggiornati. La Home resta la r78 provvisoria finché Grafica non consegna la 01.

**File:** docs/ui/* (nuovi), docs/ui/ponte.js, dashboard.html, camera.html, tests/cases/40-ponte-schermate.mjs; unito il ramo Grafica

---


### [2026-12-12 03:00] Sessione Sistema — contratto con Grafica adottato e ponte lato app (r79)

**Riepilogo:** Grafica ha adottato il contratto (tokens.css, componenti.css, ciak-ui.js, un file per schermata con più layout scelti dalla larghezza, `data-ciak-action/bind/list`, postMessage, modi "prova" e "in app", messaggio "pronto" all'apertura). Dal Sistema confermato con aggiunte: segnaposto `data-ciak-slot` per anteprime video e QR (lo stream non passa per postMessage; l'app inserisce il suo `<video>`, stesso dominio), `v: 1` in ogni messaggio, "stato" parziale che non cancella ciò che manca, elenco azioni e dati della Regia (rec, stop, standby, modo, dettagli, rimuovi, rallentatore, rec-tutte, stop-tutte, segna, aggiungi-camera, termina-sessione, comandi-telefoni, vista, percorso-file). Azioni della Home elencate da Grafica: scegli-regia, scegli-camera, accedi, apri-sessione, usa-preset…, solo aspetto: cambia-tema, rivedi-apertura. Ordine di consegna: prima la Regia, poi la Home. Il file CONTRATTO-bozza.md non era ancora sul ramo Grafica.

**Fatto lato app:** `docs/ui/ponte.js` (`CiakBridge`: mappa azione → funzione esistente, costruisce lo "stato" della regia da cameras/state, monta le schermate in iframe, riempie gli slot con i video, segnala nel log azioni sconosciute); test 40 senza browser (7 controlli); il test 00 ora conta solo i moduli della propria cartella.

**Da fare quando arrivano le schermate:** montare la Regia nella Preview, verificare "pronto" contro il ponte, Home.

**File:** docs/ui/ponte.js, dashboard.html, camera.html, tests/cases/40-ponte-schermate.mjs, 00-sintassi.mjs

---


### [2026-12-12 02:00] Sessione Sistema — la Home ricostruita a mano non somiglia al mockup: nuovo contratto con Grafica

**Riepilogo:** Gianluca ha confrontato la Home della Preview (r78) con il mockup e sono "completamente diverse": avevo ricostruito da descrizioni testuali invece che dal disegno vero (il mockup ha l'hub con il laptop della regia e i telefoni collegati). Problema di metodo, non di dettaglio: lo stesso accadrebbe con l'app vera.

**Decisione:** cambiare lo scambio con la sessione Grafica: Grafica consegna le schermate come **codice vivo e riusabile** (stile unico in `docs/ui/tokens.css` e `componenti.css`, un file responsivo per schermata, punti di aggancio `data-ciak-action` / `data-ciak-bind` / `data-ciak-list`, comunicazione con l'app via `postMessage`, contratto scritto in `docs/ui/CONTRATTO.md` con azioni, dati e stati di ogni schermata). Il Sistema collega le azioni alle funzioni esistenti senza ridisegnare; la Grafica non tocca la logica. Proposta inviata alla sessione Grafica (da confermare o correggere); si parte da Home (01) e Regia (06).
Alternative scartate: ricostruire le schermate a mano dal testo (fallito); usare le pagine `docs/anteprima/` così come sono (hanno un motore proprio, una versione per dispositivo e tema, nessuna azione esposta).
**Stato:** la Home r78 resta provvisoria finché non arriva la schermata nel nuovo formato.

---


### [2026-12-12 01:00] Sessione Sistema — r78: Preview, nuova Home (tappa 1)

**Riepilogo:** la Home della Preview è rifatta con lo stile nuovo (font Jost, palette calda, vetro e sfere di colore, tema Auto/Chiaro/Scuro con il pallino): "Gira · Dirigi · Consegna", "Cosa sei in questa sessione? Tocca un dispositivo.", due schede (Regia · Dirigi, Camera · Gira), "Come funziona" che si apre, "Accedi", "Aiuto" e "Hai un codice sessione? Entra" visibili ma disattivati (segnaposto: arrivano con gli account). Stile in `docs/preview.css`, schermata in `dashboard/18-pubblica.js`. I passi successivi della Preview (Che cosa riprendi, Nuova sessione, regia, camera) hanno ancora lo stile vecchio: si rifanno nelle tappe 2–5. Test 32 aggiornato al nome "Preview". Non provato su browser.

**File:** docs/preview.css (nuovo), pub.js, dashboard/18-pubblica.js, camera.html, dashboard.html, tests/cases/32-modalita-pubblica.mjs

---


### [2026-12-12 00:00] Sessione Sistema — r77: la sezione "Pubblica" diventa "Preview"

**Riepilogo:** Gianluca ha chiarito lo scopo: la sezione "Pubblica" si chiama ora **Preview** e deve mostrare **come funzionerà l'app che costruiremo**, con le schermate nuove disegnate da Grafica e lo stesso funzionamento di oggi (home, nuova sessione, ingresso camere, regia). Il pulsante è stato rinominato (nei file restano i nomi interni "pub"); il collegamento alle schermate statiche è ora "Schermate di riferimento".

**Decisione:** le pagine in `docs/anteprima/` sono mockup interattivi (motore proprio, una versione per dispositivo e tema), non utilizzabili come schermate vere. La Preview va quindi ricostruita schermata per schermata in HTML/CSS reale con il nuovo stile (font Jost, palette del brandbook), collegata alle funzioni esistenti. Ordine proposto: Home → Entra con codice e camera (11, 12, 13) → Nuova sessione (5) → Regia (6, 7, 8) → File e fine sessione (9, 10). Le funzioni che richiedono account o Supabase dedicato (2, 4 con codice) restano segnaposto.

**File:** docs/dev.js, camera.html, dashboard.html

---


### [2026-12-11 23:30] Sessione Sistema — r76: sezione Anteprima nella webapp

**Riepilogo:** unito il ramo Grafica (anteprime in `docs/anteprima/`: indice, font locale, 13 schermate più la dashboard del titolare, ognuna con selettore PC/iPad/telefono e scuro/chiaro, parametri `?disp=&tema=`). Aggiunto il collegamento "Anteprima delle schermate" accanto a Base/Avanzata/Pubblica (`docs/dev.js`, visibile in tutte le modalità, si apre in una nuova scheda). I mockup includono già Rallentatore 2× e il riquadro "Percorso dei file". Per rigenerare: `cd design/mockup/anteprima-sorgenti && USCITA=../../../docs/anteprima python3 esporta.py`.

**File:** docs/dev.js, camera.html, dashboard.html; unione di docs/anteprima/* e design/mockup/*

---


### [2026-12-11 23:00] Sessione Sistema — prova con iPad (regia) + iPhone 15 Plus (camera r74): lettura dei log

**Riepilogo:** letti dal database i log della prova (18:35–18:48 UTC, camera r74, regia r74): Prova 60 fps, slow motion, trasferimenti, scatto perpetuo, chip comandi, Termina sessione funzionano; il file slow motion è stato registrato, rattoppato e consegnato. Playback a 0,5× non verificabile dai log (serve l'occhio / DaVinci).

**Risultati:**
- **Prova 60 fps (iPhone 15 Plus, iOS 18.7):** 4K arriva a 30 fps; 720p e 1080p arrivano a 60 fps ma le due prove danno una misura sbagliata (20 fps) alla prima risoluzione dopo l'apertura della camera → corretto in r75 aspettando 1 s prima di misurare.
- **Slow motion:** REC 22 s, 49,5 MB, "tempi del file dimezzati (2 intestazioni)", nome `…_slow2x.mp4`, consegnato e verificato (51,9 MB). In REC la camera era a 60 fps (nessun avviso sotto 50). Da verificare a occhio: durata ~44 s e velocità 0,5×.
- **Trasferimenti:** tutti passati dal relay anche in Automatico (coppia srflx/relay): 4,2–5,7 Mbps (50 MB in 99 s, 58 MB in 86 s). Nessun candidato diretto trovato ("coppie provate 0") → probabile isolamento dei client sulla Wi-Fi o rete diversa tra iPad e telefono. Non provate "Solo diretto" né "Sempre tramite relay" (nessuna riga di log). Il relay conta nel traffico Cloudflare: 1000 GB/mese gratis.
- **Scatto perpetuo + REC:** serie avviata durante e dopo REC, fermata dalla regia (3 foto e 2 foto, 0 saltate); foto trasferita (0,3 MB).
- **Chip comandi:** perm_cfg true/false arriva e viene applicato dalla camera.
- **Termina sessione:** la camera riceve "La regia ha chiuso la sessione", la regia riparte vuota.
- **Anomalie:** microfono terminato dal sistema alle 18:47:58 fuori da un REC; wake lock negato (normale su iOS in Safari); la pagina della regia risulta "nascosta" per periodi (iPad in secondo piano) senza segnare offline le camere.
- **Cornice nera (segnalata da Gianluca, a volte sul telefono, a volte sulla regia):** i log mostrano misure giuste (video 1080×1920, riquadro 293×522, proporzione 0,563) anche quando succede: coerente con il problema di disegno di iOS già noto (r41–r54). All'apertura della camera il video passa brevemente da 1920×1080 a 1080×1920 (riquadro 376×212 per un istante). Servono: schermata e momento esatto (dopo cosa compare: ritorno da Safari, cambio impostazione, sblocco?).

**File:** docs/camera/10a-prova-fps.js, camera.html, dashboard.html

---


### [2026-12-11 22:30] Sessione Sistema — prove con iPad + un telefono

**Riepilogo:** Gianluca ha solo iPad (regia) e un telefono (camera): prove possibili con una camera (Prova 60 fps, slow motion, percorso dei file, scatto perpetuo + REC, regia, nuova sessione); non possibili sincronia, REC lungo multi-camera, carico a 8. I log si leggono direttamente dalla tabella `gdc_dev_logs` del Supabase condiviso (spunta "Invia automaticamente i log" in Avanzata): non serve copiarli. **Pendente:** aprire un clip `_slow2x` in DaVinci Resolve (serve un PC) per verificare 0,5× e durata doppia.

---


### [2026-12-11 22:00] Sessione Sistema — r74: percorso dei file (relay) e anteprima nella webapp

**Riepilogo:** in Avanzata, nelle impostazioni dei file, c'è "Percorso dei file" con tre scelte: **Automatico** (prima diretto, relay solo se serve; predefinito), **Solo diretto** (mai relay: se la rete blocca il diretto il trasferimento non parte, i file restano sul telefono), **Sempre tramite relay** (per le Wi-Fi che bloccano il diretto; più lento, consuma traffico del servizio). La scelta sta sulla regia e viaggia nel comando di trasferimento (`route`); `GDC_RT.iceConfig(route)` costruisce la configurazione (solo STUN, o `iceTransportPolicy: relay`). Non provato sui dispositivi.

**Anteprima (richiesta di Gianluca via Grafica):** non una pagina per tutti ma una sezione della webapp di prove, accanto a Base/Avanzata/Pubblica, con le schermate vere per farsi un'idea d'insieme. Risposta a Grafica: cartella `docs/anteprima/`, una pagina HTML per schermata con selettore tema e dispositivo, aperta intera dentro la webapp; il collegamento lo faccio io quando arrivano i file.

**File:** docs/rt.js, xfer.js, camera/14-trasferimento.js, dashboard/07-trasferimento.js

---


### [2026-12-11 21:00] Sessione Sistema — r73: pagina 7 (Aggiungi camera) e anteprima pubblica

**Riepilogo:** la finestra Aggiungi camera mostra "Camere collegate: N di max" (si aggiorna da sola); il resto della pagina 7 (QR, copia link, conferma nuovi telefoni, Accetta/Rifiuta/Accetta tutte, avviso quando si supera il limite) c'era già. Il codice a 8 caratteri per entrare NON è stato aggiunto: serve la ricerca del codice su Supabase dedicato (pagina 4), altrimenti mostrerebbe un codice che non funziona.

**Anteprima pubblica:** verificato che i mockup sono artifact privati su claude.ai e che `main` contiene solo "Initial commit": nulla dell'app è oggi sul ramo principale. Chiesto alla sessione Grafica di esportare ogni pagina in `docs/anteprima/NN-nome.html` con un indice; l'indice e il collegamento li faccio io quando arrivano. Da verificare quale ramo serve GitHub Pages (non leggibile da qui). Nota: repo pubblico, quindi anteprima visibile a tutti.

**File:** docs/dashboard/10-ingresso.js, camera.html, dashboard.html

---


### [2026-12-11 20:00] Sessione Sistema — r72: chip comandi e codice sessione

**Riepilogo:** su ogni scheda camera c'è il chip "Comandi sui telefoni: sì/no" (un tocco lo cambia, usa `Perm.setCam`); nella riga della sessione compare il codice di 8 caratteri (es. A3F9-0C2B) ricavato dal canale, da leggere a voce. Non provato su browser.

**Resta sulla pagina 6:** nascondere Base/Avanzata ai non titolari (serve l'accesso titolare) e lo stile Liquid Glass (con la sessione Grafica).

**File:** docs/dashboard/08-binding-stato.js, 10-ingresso.js (`Session.code`), 14-viste.js, dashboard.html, camera.html

---


### [2026-12-11 19:00] Sessione Sistema — r71: barra di trasferimento sulla scheda camera

**Riepilogo:** ogni scheda camera ha in fondo una barra sottile con l'avanzamento del trasferimento in corso ("Trasferimento 42% · 2 clip"), visibile solo mentre scarica. Il riquadro tratteggiato "Aggiungi dispositivo" esisteva già. Non provato su browser.

**Ancora da fare sulla pagina 6:** chip "Comandi sui telefoni sì/no" per scheda, codice sessione di 8 caratteri, nascondere Base/Avanzata ai non titolari, stile Liquid Glass.

**File:** docs/dashboard/07-trasferimento.js (`Xfer.cardBars`), 14-viste.js, dashboard.html, camera.html

---


### [2026-12-11 18:00] Sessione Sistema — r70: "Termina sessione" nella regia

**Riepilogo:** aggiunto il pulsante "Termina sessione" accanto a "Nuova sessione": rifiuta se ci sono camere in REC o time-lapse, chiede conferma, avvisa le camere e riparte pulito senza aprire il QR. Test 39 scritto (non eseguito, niente browser).

**Ancora da fare sulla pagina 6:** barra di avanzamento trasferimento in fondo alla scheda, chip "Comandi sui telefoni sì/no", tile tratteggiato "Aggiungi camera", codice sessione di 8 caratteri, nascondere Base/Avanzata ai non titolari, stile Liquid Glass.

**File:** docs/dashboard/10-ingresso.js, 14-viste.js, camera.html, dashboard.html, tests/cases/39-termina-sessione.mjs

---


### [2026-12-11 17:00] Sessione Sistema — r69: slow motion 2× già rallentato

**Riepilogo:** costruito lo slow motion 2×: registra solo video a 60 fps e a fine REC riscrive i tempi MP4 (mvhd/mdhd dimezzati) così il clip esce già a 0,5×, dura il doppio, senza audio, nome file `_slow2x`.

**Cosa è stato fatto:** `camera/08a-slowmo.js` (`SLOW.patch`, `SLOW.finish` sul primo pezzo); `cfg.slow` (casella in Avanzata + comando `slow_cfg` dalla regia, pulsante "Slow motion" in Avanzata); camera aperta a 60 fps ideali; MediaRecorder solo sulle tracce video; avviso se la camera dà meno di 50 fps; se il timescale è dispari o l'intestazione non si trova il clip resta a velocità normale con errore visibile. Test 38 (unitario, senza browser) superato; il test 00 passa 105/105.

**Da verificare sui dispositivi:** che Safari/Chrome producano MP4 frammentato con timescale pari, che il clip si riproduca a 0,5× in QuickTime/VLC e in DaVinci Resolve, la durata raddoppiata, la fluidità a 60 fps (dopo "Prova 60 fps").

**File consegnati/modificati:** docs/camera/08a-slowmo.js, 03-identita, 07, 08, 12, 15, 16, camera.html, dashboard 05/08/14, dashboard.html, tests/cases/38-slowmo-mp4.mjs

---


### [2026-12-11 16:00] Sessione Sistema — r68: vista "Singola" nella regia

**Riepilogo:** aggiunta la sola vista "Singola" (una camera grande, scelta con numeri o frecce ‹ ›) accanto ad Automatico/Scorrimento/Personalizzato, che restano invariati.

**Cosa è stato fatto:** `Views` con modo `single` (`sel`, `showSel`, `step`, `pick`), CSS `#homeGrid.v-single`, test `37-vista-singola.mjs` (non eseguito: niente browser qui), versione r68. Slow-mo: chiarito che un file a 60 fps NON esce rallentato da solo; proposta di registrare solo video a 60 fps e riscrivere i tempi MP4 così il file esce già a 0,5× (senza audio, durata doppia, da verificare sui dispositivi dopo "Prova 60 fps"). In attesa del via libera.

**File consegnati/modificati:** docs/dashboard/14a-viste-camere.js, docs/dashboard.html, docs/camera.html, tests/cases/37-vista-singola.mjs

---


### [2026-12-11 15:00] r67: pagina 6 (regia in sessione), prima parte

**Riepilogo:** Confrontato il mockup della regia in sessione (pagina 6) con la dashboard esistente: la maggior parte c'è già; portate nel codice la barra fissa in basso e il titolo modificabile; il resto è elencato come da fare.

**Cosa è stato fatto:**
- Unito il ramo Grafica (pagine 6-12).
- Barra fissa in basso con pallino di stato, tempo, Segna, scelta del modo, REC tutte e STOP tutte (`dashboard.html`, solo stile): sempre a portata di dito su iPad e telefono.
- Titolo della sessione modificabile con la matita ✎ e conferma ✓; il codice (canale) non cambia (`14-viste.js`, `10-ingresso.js`). Prova automatica `36-regia-barra-titolo` (non eseguibile qui). Versione r67; verificata la sintassi.

**Già presente nell'app (corrisponde al mockup):** viste Automatico, Scorrimento, Personalizzato (Pro in prova), schede camera con REC/STOP singolo, Video/Time-lapse/Foto, batteria, stato, REC tutte/STOP tutte, Segna, pannello "Comandi sui telefoni", pulsante Aggiungi dispositivo, trasferimenti con avanzamento.

**Differenze ancora da fare per la pagina 6:**
1. **Base/Avanzata nascosto agli utenti**: il mockup lo tiene solo nella Dashboard del titolare. Nell'app il selettore (e la modalità "Pubblica (test)") serve ancora a noi per i test, quindi resta finché non esiste l'accesso del titolare (account e Dashboard).
2. **Vista "Singola"** (una camera grande, scelta con numeri o frecce) distinta dallo Scorrimento a striscia: oggi lo "Scorrimento" mostra una camera alla volta.
3. **Barra di avanzamento dei trasferimenti in fondo a ogni scheda** (oggi c'è un pannello in alto) che apre la pagina 9.
4. **Pulsante "Termina sessione"** (pagina 10, non ancora costruita), chip "Comandi sui telefoni sì/no" su ogni scheda, riquadro tratteggiato "Aggiungi camera", stile (tema, Liquid Glass) e codice sessione di 8 caratteri.

**File consegnati/modificati:** `docs/dashboard.html`, `docs/dashboard/14-viste.js`, `docs/dashboard/10-ingresso.js`, `docs/camera.html`, `tests/cases/36-regia-barra-titolo.mjs`, documento di sessione.

---

### [2026-12-11 12:00] Slow motion: stato reale e prova 60 fps (r66)

**Riepilogo:** Lo slow motion non esiste nell'app (era solo una funzione Pro nei mockup e nei permessi della Dashboard); aggiunta la prova che misura a quali risoluzioni ogni dispositivo arriva davvero a 60 fps, per decidere dove offrire il rallentatore 2×.

**Cosa è stato fatto:**
- Verifica: la camera chiede sempre 30 fps (`07-fotocamera.js`); nessuna scelta di frame rate; voce del 2026-11-22: ralenti rimandato, dal browser non esistono 120/240 fps, solo 60 dove il telefono li dà (iPhone XR solo a 720p, Pixel 8 Pro fino a 60, iPhone 15 da misurare). Nessun dato sui dispositivi usati nelle prove di dicembre.
- Nuovo `camera/10a-prova-fps.js`: apre la camera a 720p, 1080p e 4K chiedendo 60 fps, legge fps dichiarati e massimi, misura i fotogrammi consegnati per 2 s, scrive il riassunto nel registro ("FPS …") e lo ricorda (`gdc.fpsProbe`); si rifiuta durante REC, time-lapse e scatto perpetuo; riapre la camera dopo. Pulsante "Prova 60 fps" sul telefono (Avanzata) e nei dettagli camera della regia (comando `fps_probe`). Prova automatica `35-prova-fps` (non eseguibile qui). Versione r66.

**Cosa manca per il rallentatore 2× (non fatto):** scelta 30/60 per camera solo dove la prova lo conferma; bitrate e calcolo dello spazio a 60 fps (file circa doppi); nome del file con fps e istruzioni per DaVinci (timeline a 30 fps); controllo fotogrammi persi e surriscaldamento; sincronizzazione di camere miste 30/60; collocazione nei piani (Pro/pass) e testi onesti nei mockup e nei reel; prova sul campo.

**Decisione (Sistema):** il "rallentatore" dell'app sarà 2× da ripresa a 60 fps dove il dispositivo lo permette; il vero 120/240 fps richiede app nativa e non si promette. Da rivedere se: la prova mostra 60 fps a 1080p su quasi tutti i dispositivi (allora si può offrire come funzione standard).

**File consegnati/modificati:** `docs/camera/10a-prova-fps.js` (nuovo), `docs/camera/15-comandi.js`, `docs/camera/16-interfaccia.js`, `docs/camera.html`, `docs/dashboard/05-trasporto.js`, `docs/dashboard/14-viste.js`, `docs/dashboard.html`, `tests/cases/35-prova-fps.mjs`, documento di sessione.

---

### [2026-12-10 22:00] Repository pubblico: rischi, decisione sui costi e difese a costo zero (r65)

**Riepilogo:** Verificato che il repository è pubblico (0 stelle, nessuna visita); i rischi concreti sono il costo del relay Cloudflare e lo spam sui log, non i segreti (nel codice c'è solo la chiave pubblica di Supabase). Gianluca esclude il repository privato per contenere i costi; preparate difese gratuite.

**Cosa è stato fatto:**
- Valutazione dei rischi: relay chiamabile da chiunque abbia la chiave pubblica (oltre 1.000 GB/mese costa circa 0,05 $/GB, carta inserita); tabella `gdc_dev_logs` aperta in scrittura nel Supabase condiviso (spazio pieno = problema anche per l'altra app); strategia, costi e documento sul marchio leggibili da tutti; nessuna licenza.
- `supabase/functions/gdc-turn/index.ts` (NON ancora pubblicata): 12 richieste all'ora per canale (o per indirizzo), 3000 al giorno in totale, credenziali da 4 ore, interruttore del titolare. `supabase/migrations/0004_limiti.sql`: tabella `turn_calls`, limiti sul registro tecnico (riga massima 2000 caratteri, 5000 righe all'ora per sessione).
- `docs/rt.js`: la richiesta invia il canale e rinnova le credenziali ogni 3 ore. Versione r65.
- `LICENSE`: tutti i diritti riservati; i nomi non sono marchi registrati.

**Decisioni prese:**
- Contesto: rischio di un repository pubblico. Decisione di Gianluca: **non** rendere privato il repository, per tenere i costi al minimo. Precisato che un repository privato su GitHub è gratuito e che solo GitHub Pages da un repository privato è a pagamento; Cloudflare Pages da repository privato sarebbe gratuito. Alternativa gratuita proposta: spostare i documenti riservati (strategia, marchio, costi) in un secondo repository privato. Da rivedere se: l'app cresce o la strategia diventa sensibile.

**Da fare:** ok di Gianluca per pubblicare la nuova `gdc-turn` nel progetto condiviso (richiede anche la tabella `turn_calls` lì, nome senza conflitti con l'altra app); avviso di spesa su Cloudflare (a cura di Gianluca); eventuale secondo repository privato per i documenti riservati.

**File consegnati/modificati:** `supabase/functions/gdc-turn/index.ts`, `supabase/migrations/0004_limiti.sql`, `supabase/README.md`, `docs/rt.js`, `docs/camera.html`, `docs/dashboard.html`, `LICENSE`, documento di sessione.

---

### [2026-12-10 20:30] Marchio e dominio: ricerca su TMview, decisione di mantenere i nomi, documento per il consulto

**Riepilogo:** Gianluca ha cercato su TMview "Ciak", "GDC", "Ciak stuff" e "GDC stuff": le frasi esatte non esistono, ma CIAK è già registrato in classi 9 e 41 (UE e Italia) e GDC in classi 9, 41 e 42 (UE); ha deciso di mantenere i nomi e di fare un consulto a Pescara.

**Cosa è stato fatto:**
- Lette le due ricerche PDF (Ciak 740 righe, GDC 695) e le schermate: "Ciak stuff" e "GDC stuff" (Contiene) senza risultati.
- Marchi rilevanti: CIAK identico, UE, Visibilia Editore (classi 9, 16, 38, 41); Italia Mondadori (9, 16, 38), Personal ora Visibilia (9), Ciao Web e Cuccia (41, 42), Società Ciak e DEA (41); WIPO C.I.A.K. d.o.o. (4, 9, 40, 11); CIAKI The Space Cinema (9, 42). GDC identico: UE GDC Technology (Shenzhen) (9, 35, 37, 38, 41, 42, tecnologia per il cinema digitale), UBM e Politico (41, 42), Horiba (9, WIPO).
- Dominio: spiegato come si sceglie e si compra (Cloudflare Registrar, `.com` come prima scelta; `.it` solo da registrar italiani); profilo social personale, sempre disponibile.
- Cercati studi e costi a Pescara (Camera di Commercio Chieti Pescara PatLib gratuito; studi Carriero, Lunati & Mazzoni, Coviello) e importi indicativi (UIBM circa 101 € + 34 € per classe aggiuntiva; EUIPO circa 850 € + 50 € + 150 €; parcelle da verificare).
- Scritto il documento `marchio/consulto-marchio-ciak-stuff-gdc-stuff.md` (anche .docx e .pdf) con progetto, ricerca, tabelle dei marchi, rischi, domande per il consulente, contatti, costi, passi.

**Decisioni prese:**
- Contesto: rischio di conflitto con marchi esistenti nelle classi 9/41/42. Decisione di Gianluca (2026-12-10): mantenere i nomi Ciak Stuff e GDC Stuff, rischio ritenuto basso perché brand piccoli, e fare un consulto. Alternative scartate: cambiare nome adesso. Da rivedere se: il consulente indica rischio alto, o se il prodotto cresce (pubblicità, incassi).
- Il dominio si compra dopo il consulto (più prudente, non obbligatorio).

**Aperti:** prenotare l'incontro gratuito alla Camera di Commercio; scegliere e comprare il dominio; il testo del reel 03 ("fino a 8 camere") e la pubblicazione dei reel restano dopo app finita; ricerche più approfondite (nomi simili, classi, logo) a cura del consulente.

**File consegnati/modificati:** `marchio/consulto-marchio-ciak-stuff-gdc-stuff.md`, `.docx`, `.pdf`, documento di sessione.

---

### [2026-12-10 17:00] Dashboard del titolare e tasto di emergenza: verifica e parte preparabile (r64)

**Riepilogo:** Verificato che la Dashboard del titolare (pagina 21) esiste solo come mockup e che nel codice non c'è alcun interruttore di emergenza; preparato tutto ciò che non richiede il Supabase dedicato (file SQL e funzioni non applicati, lettore degli interruttori nell'app).

**Cosa è stato fatto:**
- Verifica: nessun codice di Dashboard del titolare, codici invito o stop di emergenza in `docs/`; dati disponibili solo nel registro tecnico `gdc_dev_logs`; spese e guadagni non coperti dal mockup (mancano pagamenti e costi dei fornitori).
- Preparato in `supabase/` (NON applicato; attende il progetto dedicato, mai sul progetto condiviso): `0001_controllo.sql` (tabella `app_control` con `stop_all`, `block_new_sessions`, `block_new_cameras`, `relay_off`, `cloud_off`, `notice`, `reload_after`; `owners`; `control_log` con ogni cambio tracciato; lettura pubblica, scrittura solo titolari), `0002_codici_pass.sql` (`access_codes` con codice in hash, `passes`, `redeem_code` con 5 tentativi sbagliati in 10 minuti), `0003_registro_tecnico.sql` (`session_logs` per codice sessione, sola scrittura per tutti, lettura titolari, pulizia dopo N giorni), funzioni `gdc-turn` (rispetta `relay_off`/`stop_all`) e `redeem-code`, `README.md` con ordine di applicazione.
- App: `docs/control.js` legge `app_control` ogni 20 s con la chiave pubblica e fallisce aperto; mostra un avviso rosso, blocca le sessioni nuove e le camere nuove (regia) e spiega che le clip restano al sicuro; non ferma mai una registrazione. Prova automatica `34-interruttori-titolare`. Non eseguibile qui (manca il browser); controllata la sintassi.

**Decisioni prese:** aspettare il Supabase dedicato prima di creare le tabelle (richiesta di Gianluca). Limite dichiarato: l'app gira nel browser di ognuno; chi è offline o ha una versione vecchia non vede gli interruttori.

**Da fare:** Dashboard del titolare nel codice (interruttori, codici invito, ricerca per codice sessione, flussi di persone, spese e guadagni) quando ci saranno account, Supabase dedicato e pagamenti; decidere i giorni di conservazione del registro (proposta 30); funzione per creare i codici (solo titolari); decidere se lo stop deve anche chiudere le sessioni in corso.

**File consegnati/modificati:** `supabase/` (nuova cartella), `docs/control.js`, `docs/dashboard/10-ingresso.js`, `docs/camera.html`, `docs/dashboard.html`, `tests/cases/34-interruttori-titolare.mjs`, documento di sessione.

---

### [2026-12-10 15:00] r64: pagina Nuova sessione (pagina 5) e riga dei parametri della camera in Avanzata

**Riepilogo:** La pagina 5 dei mockup è nel codice (un tocco "Crea sessione", "Personalizza prima", "Sessione pronta" con QR e camere che arrivano, "Apri la regia"), e in Avanzata ogni camera mostra una riga piccola con i parametri.

**Cosa è stato fatto:**
- Unito il ramo Grafica (pagine 5-8 dei mockup, v80-81 della loro storia) nel ramo Sistema.
- Nuovo modulo `dashboard/10a-nuova-sessione.js`: il pulsante "Nuova sessione" della Home non apre più la finestra con il testo da scrivere ma la pagina `#/nuova`. Form: "Crea sessione" (nome vuoto = sessione senza nome), "Personalizza prima" con nome, camere previste (1 fino al massimo del piano, ora 8) e "Chiedi conferma ai nuovi telefoni". Dopo la creazione (stesso meccanismo di prima: nuovo canale, nuove chiavi, elenco camere azzerato) la pagina mostra QR, "Copia il link", elenco camere con "n di N previste" e "Apri la regia". Le richieste di ingresso compaiono nella barra in alto con Accetta e Rifiuta.
- Riga dei parametri per camera (solo in modalità Avanzata): qualità e Mbps, fps, dimensione reale, formato (H.264/HEVC/WebM), zoom, modo, minuti liberi. La camera ora invia anche `fps` e `mime`.
- Prove: `15-sessione` aggiornata al nuovo flusso, nuova `33-nuova-sessione-parametri`. Versione r64; solo sintassi e prova 00 (96/96) eseguite.

**Non ancora fatto (per mancanza di account e server):** codice a 8 caratteri (7F3K-92QD), preset salvati dell'account, "più di 4 camere è Pro" (ora c'è solo il tetto unico di 8), invio del nome della sessione ai telefoni.

**Aperto:** nel mockup della regia in sessione (pagina 6) la sessione Grafica ha tolto Base/Avanzata; la riga dei parametri segue la modalità attuale e andrà rivista quando la regia sarà rifatta come pagina 6.

**File consegnati/modificati:** `docs/dashboard/10a-nuova-sessione.js` (nuovo), `10-ingresso.js`, `15-router-rec.js`, `14-viste.js`, `08-binding-stato.js`, `05-trasporto.js`, `docs/camera/12-stato.js`, `docs/dashboard.html`, `docs/camera.html`, `tests/cases/15-sessione.mjs`, `tests/cases/33-nuova-sessione-parametri.mjs`, documento di sessione.

---

### [2026-12-10 12:00] r63: limite di camere per sessione e prove di carico; decisione sul "fino a 8 camere"

**Riepilogo:** Il numero di camere non aveva alcun tetto nel codice (e la prova più grande era con 3); ora esiste un limite configurabile (8 per ora; 4 gratis e 8 Pro quando ci saranno i piani) e due prove automatiche nuove per misurare il comportamento con molte camere. I reel escono ad app finita: "fino a 8 camere" deve essere reso vero e provato prima.

**Cosa è stato fatto:**
- Risposta all'utente: limite reale mai misurato; provato al massimo con 3 camere (2026-11-26 e 2026-12-08); 4/8 erano scelte di prodotto dei mockup.
- Dashboard: `Plan` (`dashboard/10-ingresso.js`): limite per sessione (8, o `?maxcams=N` per le prove); le camere nuove oltre il tetto sono rifiutate sia all'arrivo sia al clic su Accetta (`05-trasporto.js`, `Join.accept`); le camere già in elenco rientrano sempre; il rifiuto è nel registro. Camera: messaggio "NON accettata: la sessione ha già il numero massimo di camere (N)" (`03-identita.js`, `15-comandi.js`).
- Prove nuove (non eseguibili qui, manca il browser): `tests/cases/30-limite-camere.mjs` e `31-carico-molte-camere.mjs` (N camere finte, anteprime, REC contemporaneo, memoria e errori; `GDC_N=12 node run.mjs '^31'`).
- Versione r63; controllata la sintassi e la prova 00 (94/94).

**Decisioni prese:**
- Contesto: reel pubblicati solo ad app finita e funzionante (dichiarato dall'utente). Decisione: la sessione Sistema porta l'app al punto in cui "fino a 8 camere" è vero. Piano: (1) tetto per piano, (2) carico con camere finte, (3) anteprime adattive dopo la misura, (4) trasferimenti con molte camere (cloud, parallelo), (5) prova con 5–8 dispositivi veri prima del lancio. Da rivedere se: la misura mostra che 8 non regge su iPad o rete scarsa (si abbassa la promessa).

**Da fare:** lanciare `31` su un PC con browser e leggere la riga [carico]; collegare il tetto ai piani (4 gratis / 8 Pro) quando esistono account e pass; mostrare "n / max camere" nella pagina Aggiungi camera (pagina 7); r62 e r61 ancora da provare sui dispositivi.

**File consegnati/modificati:** `docs/dashboard/10-ingresso.js`, `docs/dashboard/05-trasporto.js`, `docs/camera/03-identita.js`, `docs/camera/15-comandi.js`, `docs/camera.html`, `docs/dashboard.html`, `tests/cases/30-limite-camere.mjs`, `tests/cases/31-carico-molte-camere.mjs`, documento di sessione.

---

### [2026-12-10 10:00] r62: scatto perpetuo utilizzabile durante il REC

**Riepilogo:** Su richiesta dell'utente lo scatto perpetuo è ora indipendente dal modo di ripresa: si può avviare prima o durante il REC, e il REC si ferma e riparte senza toccare la serie (e viceversa).

**Cosa è stato fatto:**
- Camera (`09a-foto.js`): la serie non si ferma più al cambio di modo (solo passando a Time-lapse); nuovo pulsante ⏱ in modo Video con contatore foto; il foglio impostazioni (⚙) è disponibile anche in Video con cadenza e durata; durante il REC le foto della serie sono JPEG a qualità 0,85 invece di 0,95 per alleggerire il telefono.
- Camera (`09-timelapse.js`): il time-lapse rifiuta di partire con una serie in corso.
- Regia (`13-permessi-modi.js`, `08-binding-stato.js`, `14-viste.js`): in modo Video, REC resta attivo anche con la serie in corso; STOP ferma il REC (la serie ha il suo pulsante "⏱ Scatto perpetuo / ■ Ferma scatti", con la cadenza e la durata impostate per lo scatto perpetuo della regia).
- Versione r62 in `camera.html` e `dashboard.html`. Solo controllo di sintassi: prove automatiche non eseguibili qui.

**Da verificare su dispositivi (con la prova 8):** serie accesa durante REC lungo su iPhone e iPad; fotogrammi persi nel video; foto saltate; STOP/REC dalla regia; r61 (stop a tempo dello scatto perpetuo) ancora non provata.

**File consegnati/modificati:** `docs/camera/09a-foto.js`, `docs/camera/09-timelapse.js`, `docs/dashboard/13-permessi-modi.js`, `docs/dashboard/08-binding-stato.js`, `docs/dashboard/14-viste.js`, `docs/camera.html`, `docs/dashboard.html`, documento di sessione.

---

### [2026-12-09 12:30] Chiusura delle prove con tablet e Android; unione con la sessione Grafica

**Riepilogo:** L'utente ha finito il tempo a disposizione con il tablet Android e il telefono Android; il bilancio delle prove su dispositivi veri è registrato, la r61 non è stata provata (nessun log dopo la r60) e le prove 8 e 9 restano da fare.

**Cosa è stato fatto:** unito il ramo `claude/grafica-mockup` (voce Grafica del 2026-12-08 13:30 e pagine 2 e 21 dei mockup: codice invito, Dashboard del titolare) al ramo `claude/friendly-feynman-0cmnp3`; il documento di sessione unisce le due storie (Grafica ha il proprio contatore, 73; Pubblicità è alla 66 e non ha novità). Controllati i log: l'ultimo dato è del 2026-12-08 21:58 (r60).

**Bilancio delle prove su dispositivi veri (r57-r60):**
- Verificato: comandi, REC e salvataggio sul dispositivo su iPad, iPhone, telefono Android e tablet Android; anteprime dal vivo con il relay Cloudflare (anche su rete d'hotel con isolamento); rotazione, schermo spento, riapertura, foto, time-lapse, fine sessione, spazio e batteria (prove 1-7).
- Corretto ma non verificato: scatto perpetuo che si ferma allo scadere del tempo; messaggio per schermo spento su iPhone e nuovo tentativo del blocco schermo (r61).
- Limiti noti: trasferimento clip molto lento su rete scarsa (0,03-0,26 Mbps; si risolve con il cloud); iPhone ferma la camera con lo schermo spento (limite di iOS).
- Da fare: prova 8 (REC lungo 15-20 minuti con tutte le camere), prova 9 (sincronizzazione battendo le mani), ripetizione dello scatto perpetuo con r61, controllo di "wake lock schermo: attivo" sull'iPhone. Il tablet e l'Android non sono più disponibili a breve: le prove future useranno iPad e iPhone.

**Altri punti aperti:** da confermare all'utente la durata di conservazione dei log per l'assistenza; spostamento di `gdc-turn` e del suo segreto nel Supabase dedicato; verificare quale ramo serve GitHub Pages; aggiornare `piano-test-interno.md` (fermo a r41).

**File consegnati/modificati:** documento di sessione (unito), `design/` (da Grafica, unito).

---

### [2026-12-09 01:30] Prove 1-7 su dispositivi veri (r60) e correzioni r61

**Riepilogo:** L'utente ha fatto le prove 1-7 (rotazione, schermo spento, riapertura, foto, time-lapse, fine sessione, spazio/batteria: spazio e batteria corrispondono); trovato che lo scatto perpetuo non si ferma allo scadere del tempo, e che su iPhone lo schermo spento ferma la camera.

**Cosa è stato fatto:**

**Bug: lo scatto perpetuo non si spegne quando finisce il tempo**

**Sintomo:** serie "una foto ogni 20 s, per 1 min" avviata alle 21:54:51; ancora attiva (e mostrata attiva nella regia) a 71 s, fermata a mano alle 21:56:02 con 4 foto.
**Causa (dal codice e dal log):** il controllo della durata stava dentro lo scatto successivo: dopo la foto a 60 s il prossimo giro era a 80 s, quindi la serie finiva fino a un'intera cadenza dopo il tempo (con cadenza 60 s fino a un minuto in ritardo).
**Fix applicato (r61, non verificato su dispositivo):** la fine è ora programmata allo scadere del tempo (`serieNext` in `camera/09a-foto.js`); la foto prevista proprio allo scadere viene ancora scattata.

**Limite noto: iPhone con schermo spento o Safari in secondo piano ferma la camera**
**Sintomo/log:** alle 21:53:01 pagina nascosta durante il REC, traccia video "muta"; alle 21:53:30 la regia segnalava "La registrazione si è bloccata (nessun dato da 10 s): fermata" e la camera riprendeva in un nuovo file al ritorno (quindi un buco nel girato e due file). Il blocco dello schermo veniva rifiutato dall'iPhone (`NotAllowedError`) all'apertura.
**Fix applicato (r61):** messaggio più chiaro quando la causa è lo schermo spento/secondo piano ("iPhone e iPad fermano la camera: tieni lo schermo acceso e Safari aperto"); nuovo tentativo di blocco dello schermo al primo tocco dell'utente. Non risolvibile del tutto: è un limite di iOS.

**Altri dati:** time-lapse e foto singole funzionano (foto da 0,2-0,47 MB); le foto della serie e il time-lapse manuale sono stati scattati da regia; sessione e cambi di modo regolari.

**File consegnati/modificati:** `docs/camera/09a-foto.js`, `docs/camera/02-registro.js`, `docs/camera/07-fotocamera.js`, `docs/camera/08-registrazione.js`, `docs/camera.html`, `docs/dashboard.html` (r61), documento di sessione. Le prove automatiche non sono state rieseguite (browser non disponibile); controllata la sintassi.

---

### [2026-12-09 00:40] r60: avviso "rete lenta" sui trasferimenti; decisioni su anteprime e parallelo

**Riepilogo:** Aggiunto nella regia l'avviso di rete lenta sui trasferimenti di file (tempo stimato e consiglio di rimandare); il trasferimento in parallelo viene rimandato al cloud.

**Cosa è stato fatto:** `dashboard/07-trasferimento.js`: durante un trasferimento, dopo 15 s, se mancano più di 10 minuti (o più di 5 passando dal relay) compare "⚠ rete lenta (passa da un relay) (N Mbps): meglio rimandare, le clip restano al sicuro sul telefono"; le stime oltre un'ora sono in ore. Controllata solo la sintassi (prove automatiche non eseguibili qui).

**Decisioni prese:** l'utente ha già tolto la spunta che teneva accese le anteprime durante i trasferimenti; il trasferimento in parallelo (più connessioni) non si fa ora e arriverà con la copia online (cloud). Da rivedere se: dopo il cloud i file diretti su rete locale restano lenti.

**File consegnati/modificati:** `docs/dashboard/07-trasferimento.js`, `docs/camera.html`, `docs/dashboard.html` (r60), documento di sessione.

---

### [2026-12-09 00:10] Secondo test (r59, relay Cloudflare): anteprime ok, trasferimento file molto lento

**Riepilogo:** Con il relay le anteprime delle tre camere arrivano (360p/640p, 15 fps, 0,2-1 Mbps), ma i trasferimenti di clip vanno a 0,03-0,26 Mbps e si bloccano ogni ~25 s; la causa più probabile è la rete dell'hotel (ritardo ~450 ms e perdita di pacchetti) combinata con il canale dati affidabile.

**Cosa è stato fatto:**

**Bug/limite: trasferimento file lentissimo via relay**

**Sintomo:** clip da 27 MB: 0,05-0,26 Mbps, ferma per 14-25 s, "nessuna risposta per 25 secondi", ripresa dal byte successivo (CRC ok) ma sempre con lo stesso andamento; 6+ tentativi; nessun file arrivato intero.
**Causa (probabile, non accertata):** percorso passa dal relay (`relay/prflx`, `relay/relay`), ritardo di andata e ritorno 420-530 ms, pacchetti persi nelle anteprime (centinaia). Un canale dati affidabile (SCTP) con ritardo alto e perdita scende a ~0,1-0,2 Mbps (stima di Mathis: ~150 kbps con 2% di perdita), valore coerente con le misure; il video in tempo reale regge meglio. Fermare le anteprime ha migliorato poco (0,06 → 0,23 Mbps). Rete dichiarata dall'Android: wifi, ~1,5 Mbps, 150 ms.
**Fix applicato:** nessuno ancora. Il relay funziona (percorsi `relay/*` presenti); gli errori ICE 701 su alcune porte TURN sono secondari.

**Decisioni prese (da confermare):** (1) con un percorso lento il trasferimento di file via relay non è adatto: mostrare un avviso con stima del tempo e proporre di rimandare (le clip restano sui telefoni) o di usare la copia online (R2); (2) fermare le anteprime durante i trasferimenti; (3) valutare più connessioni in parallelo per i file su reti con perdita. Da rivedere dopo una prova su rete normale.

**File consegnati/modificati:** documento di sessione (nessun cambio di codice in questa voce).

---

### [2026-12-08 23:30] Relay TURN Cloudflare collegato (r59), in attesa del segreto

**Riepilogo:** L'utente ha creato l'app TURN su Cloudflare (piano gratuito, id chiave `a3ab6db8…`); ho messo online la funzione `gdc-turn` che emette credenziali a scadenza (6 h) e le pagine r59 le richiedono all'avvio; manca solo che l'utente inserisca il token come segreto `TURN_API_TOKEN`.

**Cosa è stato fatto:** funzione Edge `gdc-turn` creata nel progetto GDC-project 2 (`mjcnvpwjvwrucwjptgiu`, versione 1, richiede la chiave pubblica del progetto, risponde solo all'origine github.io); `rt.js` richiede le credenziali (`loadTurn`) e le passa a camera, anteprima e trasferimento file tramite `GDC_TURN`; log "server di appoggio (TURN): N indirizzi" oppure l'errore.

**Decisioni prese:** il token API non passa dalla chat né dalle pagine: sta solo come segreto della funzione. Da ricordare per il passaggio al Supabase dedicato: spostare anche la funzione `gdc-turn` (e il suo segreto) e togliere quella dal progetto condiviso con l'altra app (le altre funzioni del progetto non sono di questo lavoro: non toccarle). Limite noto: le credenziali si rinnovano solo alla riconnessione (valgono 6 h).

**File consegnati/modificati:** `docs/rt.js`, `docs/camera.html`, `docs/dashboard.html` (r59), funzione `gdc-turn`, documento di sessione.

---

### [2026-12-08 22:45] Requisito: server di appoggio (TURN/relay) da prevedere fin dall'inizio

**Riepilogo:** Il test in hotel (Brasile) ha mostrato che su Wi-Fi con isolamento dei dispositivi la connessione diretta non si apre; l'utente non può usare né hotspot né relay per ora, quindi il relay viene messo in conto come requisito del prodotto, con costi noti.

**Cosa è stato fatto:** letti i prezzi ufficiali il 2026-12-08: Cloudflare Realtime TURN = 1.000 GB gratis al mese (condivisi con SFU), poi 0,05 $/GB (STUN di Cloudflare gratuito e illimitato); Metered = 50 GB/mese gratis secondo il blog ma non confermato dalla pagina prezzi (Open Relay 20 GB/mese). Stime: anteprima mini ~0,5 Mbps a camera (~1 GB/ora con 4 camere); clip 1080p a 20 Mbps ~1,5 GB ogni 10 minuti per camera. Il relay è usato solo quando il percorso diretto non c'è. L'utente sta creando l'account Cloudflare.

**Decisioni prese:**
- Contesto: reti d'hotel, eventi e sedi con Wi-Fi isolato sono casi comuni per i clienti.
- Decisione: usare Cloudflare Realtime TURN come relay; le credenziali a scadenza breve verranno emesse da una funzione sul server (non scritte nelle pagine); nei test, credenziali temporanee. Il costo del relay va incluso nei piani e nei limiti di Pro (vedi `docs/COSTI-E-PRICING.md`).
- Idea da valutare: le clip possono restare sulle camere e passare alla regia più tardi su una rete senza isolamento; il relay serve soprattutto per l'anteprima dal vivo.
- Alternative scartate: nessuna per ora (hotspot e relay non erano disponibili all'utente nel test).
- Nota: Cloudflare compare già in `docs/COSTI-E-PRICING.md` come R2 (spazio a consumo per la copia online), un servizio diverso dal TURN; il futuro account può servire a entrambi.
- Da rivedere se: il consumo reale del relay supera i 1.000 GB al mese o cambia il listino.

**Impatto:** estende la voce v73 (primo test su dispositivi). Prossimo passo: con le chiavi Cloudflare, configurare il TURN nell'r58 (`window.GDC_TURN`) e ripetere il test da una rete con isolamento.

**File consegnati/modificati:** documento di sessione.

---

### [2026-12-08 22:15] Primo test su dispositivi veri (r57): la connessione diretta tra regia e camere non si stabilisce

**Riepilogo:** Nel primo test (iPad regia + iPhone 15 Plus iOS 18.7 + Android 10 telefono + tablet Android, Chrome 158 sugli Android) comandi, REC e salvataggio sul dispositivo funzionano, ma ogni connessione WebRTC diretta camera ↔ regia fallisce, quindi niente anteprima dal vivo e niente trasferimento di clip e foto.

**Cosa è stato fatto:**

**Bug: anteprime non visibili e clip/foto non trasferite**

**Sintomo:** nella regia le anteprime sono nere; il trasferimento parte ("connecting") e dopo ~15 s va in errore ("connessione failed"), con 6 tentativi.
**Causa (probabile, non ancora accertata):** dai log di tutte e tre le camere la segnalazione via Supabase funziona (offerta, risposta e candidati ICE arrivano), poi lo stato ICE passa da "checking" a "failed" in 15 s, sia per l'anteprima sia per i file: il percorso diretto tra i dispositivi non si apre. Nelle pagine c'è solo un server STUN pubblico e nessun TURN (relay), quindi se i dispositivi non si vedono direttamente (isolamento dei client sul Wi-Fi, rete ospite, un dispositivo sui dati mobili, mDNS bloccato) non c'è alternativa. I log non dicevano il tipo di candidati, quindi la causa esatta non è distinguibile.
**Fix applicato:** r58: aggiunta diagnosi nei log (tipo di candidati locali e remoti, errori dei server STUN/TURN, coppie provate) e predisposto l'uso di un server TURN tramite `window.GDC_TURN`. Il TURN vero non è ancora configurato (serve un servizio con chiavi).

**Dati utili dai log:** i file non sono andati persi: i REC risultano chiusi senza errori sul telefono ("errori 0") e l'opzione "elimina dopo il trasferimento" non ha cancellato nulla perché la verifica non è mai partita. Rete dichiarata dal telefono Android: wifi, effettiva 4g, ~1,6 Mbps. Wake lock rifiutato sull'iPhone (NotAllowedError). Avviso "play(): AbortError" nell'anteprima della regia alla ricostruzione delle schede.

**Decisioni prese (da confermare):** aggiungere un servizio TURN (relay) come ultima strada per anteprima e file, con credenziali a scadenza breve emesse dal server (non scritte nelle pagine) quando ci sarà il Supabase dedicato; per i test usare credenziali temporanee. I file grandi passano dal relay solo se non c'è altra strada.

**File consegnati/modificati:** `docs/rt.js`, `docs/xfer.js`, `docs/camera/13-anteprima.js`, `docs/dashboard/05-trasporto.js`, `docs/camera.html`, `docs/dashboard.html` (r58), documento di sessione. Le prove automatiche non sono state rieseguite (browser di prova non disponibile qui); controllata solo la sintassi.

---

### [2026-12-08 14:00] Requisito: registro tecnico delle sessioni di tutti, anche senza account

**Riepilogo:** Per l'assistenza clienti il registro tecnico (log e stato delle sessioni) va salvato per tutti gli utenti, compresi quelli senza account (anonimi, codici invito, tester), non solo per chi si è registrato.

**Decisioni prese (da dettagliare alla costruzione):**
- Ogni sessione ha un identificativo proprio e salva solo dati tecnici: dispositivi, versioni, errori, eventi di connessione, esiti dei trasferimenti. Mai video, foto o file.
- Funziona anche per utenti anonimi e per chi entra con codice invito: l'identificativo di sessione è il filo conduttore, l'account è un'informazione in più quando c'è.
- Il cliente può dare all'assistenza il codice della sessione (o il link) e la Dashboard Avanzata (pagina 21) la ritrova; da stabilire come si identifica chi non ha account (codice sessione mostrato nell'app, in Impostazioni e nella schermata di errore).
- Conservazione limitata nel tempo (oggi i log di sviluppo sono cancellati dopo 7 giorni; per l'assistenza serve decidere un periodo più lungo ma definito) e dichiarata nella privacy; il consenso/informativa va nella pagina 18 anche per chi non si registra.
- Da rivedere se: la privacy o il volume di dati impongono di raccogliere meno.

**Impatto:** estende il requisito della Dashboard Base/Avanzata (v67); dipende da Supabase dedicato, privacy (pagina 18) e Dashboard (pagina 21).

**File consegnati/modificati:** documento di sessione.

---

### [2026-12-08 13:30] Sessione Grafica: logo animato, Home con apertura, Accesso con codice invito, Dashboard del titolare con permessi

**Riepilogo:** In due giorni di lavoro grafico: marchio e animazione del logo (GDC Stuff → Ciak Stuff, caricamenti a lineette, angoli lievi), Home rifatta con apertura dal logo, pagina Accesso con campo codice invito e tendina Pro, nuova Dashboard del titolare con creazione dei codici e permessi a interruttori; profili e preset passano all'account gratuito.

**Cosa è stato fatto:**
- **Schermi dei dispositivi nella Home:** sostituiti gli omini con tre disegni (Orizzonte, Ciak, Mirino), uno per camera, e il riquadro della regia mostra lo stesso disegno della camera collegata.
- **Logo (cartella `design/mockup/00-logo/`):** animazione da GDC Stuff (il file vero `gdc master.svg` del repo GDC-CNC-2D) a Ciak Stuff: GDC sparisce, le lineette salgono sopra STUFF e si allungano mentre STUFF si ingrandisce, la barra alta si alza con perno a sinistra, batte e CIAK si rivela con un lampo. Tinte unite, monogramma delle due lineette, due caricamenti (Si allungano e battono; Barra di caricamento a percentuale), angoli lievemente smussati su tutto. CIAK è ancora in Jost 700, solo per prova.
- **Home (pagina 1):** apertura che parte dal logo e si apre in header e pannello Come funziona; pallino unico per il tema (Auto/Chiaro/Scuro); pulsanti Regia e Camera trasparenti, resta il riquadro in vetro; claim e titolo più grandi; tolti i due pulsanti sotto l'animazione.
- **Bug: GDC e barre sovrapposti all'avvio dell'apertura.** Sintomo: nei primi secondi le barre larghe comparivano sopra GDC. Causa: la modalità di riempimento `both` applicava il primo fotogramma durante il ritardo dell'animazione. Fix applicato: passati a `forwards` e stato iniziale uguale a GDC Stuff; verificato nei fotogrammi.
- **Accesso e registrazione (pagina 2):** link magico, email e password, Google, Apple; riquadro "Con o senza account" con tendina delle funzioni Pro; campo "Hai un codice invito?" con sei stati (vuoto, valido, non valido, scaduto, già usato, troppi tentativi).
- **Dashboard riservata (pagina 21):** Base (iscritti, sessioni al giorno, camere per sessione, minuti registrati, errori principali) e Avanzata (ricerca utente o sessione, cronologia di eventi ed errori, browser e versione, stato di collegamenti e trasferimenti); sezione Codici invito con creazione (per chi, durata, scadenza, usi massimi) e permessi con profili Prova/Standard/Completo/Personalizzato e interruttori; elenco dei codici con revoca. Dati di esempio.
- Artifact diviso in pagine (ordine attuale dal 2026-12-08 sera): 1 Loghi, 2 Dashboard del titolare, 3 Home, 4 Accesso e registrazione.
- **Aggiornamenti successivi della stessa sessione (2026-12-08):**
  - **Accesso:** "Cosa ottieni" in due gruppi: *Gratis* (senza account; con account: preset salvati e storico delle sessioni) e *Funzioni Pro* con il solo simbolo della moneta; Pro mensile (9–12 €/mese, serve un account) e Pass a ore (pagamento singolo da 4,99 €, il primo gratis, anche senza account, acquistabile in ogni momento); tendina "Cosa include Pro". Tolti "nessun cloud" e "non costa nulla". "Inserisci la tua password" al posto di "Preferisco…". iPad con modulo e riquadro affiancati. Modifiche a mano di Gianluca (consenso per l'assistenza clienti; funzioni Pro: più di 4 camere, qualità fino a 4K, slow-mo/time-lapse/scatto perpetuo, cloud 7 giorni) portate su tutte le schede.
  - **Logo come pulsante indietro:** nelle pagine interne il logo ruota appena, le lineette si aprono in una freccia che punta indietro e la scritta si dissolve (`design/mockup/02-accesso/sorgenti/backbtn.py`, usato in Accesso e Dashboard).
  - **Home:** logo più veloce (5 s); apertura con barre sincronizzate alla pagina.
  - **Promemoria cloud:** le scritte "in arrivo" del cloud (Home, Accesso, Dashboard) hanno l'attributo `data-soon="cloud"`; promemoria in `design/PAGINE.md` per toglierle quando si fa la pagina 17.
  - **Requisito v72 (registro tecnico per tutti):** annotato in `design/PAGINE.md` (pagine 15, 18, 19, 21); nei mockup non ancora applicato, in attesa di conferma diretta di Gianluca.
- **Aggiornamenti del 2026-12-09 (stessa sessione Grafica):**
  - **Dashboard:** tolti i permessi "Dirigere come regia" e "Collegare camere" (il flusso base è sempre incluso) e "Salvare profili e preset" (già nell'account gratuito); testi dell'utente portati su tutte le schede (Numero camere, Slow-mo, time-lapse e scatto perpetuo). Avanzata: esempi di ricerca per email e per **codice sessione** (utente senza account, "registro tecnico conservato per il periodo stabilito": periodo non deciso).
  - **Pagina 3 "Scelta ruolo" assorbita dalla Home** (il ruolo si sceglie toccando i dispositivi). Nell'intestazione della Home: pulsante "Accedi" oppure, con account, il nome con il pannello **"Il tuo spazio"**: ultime sessioni (storico) e preset.
  - **Editor dei preset** nel pannello: nome, tipo di attività, testi (nome del locale, come si chiamano le camere), colore, modo di partenza, qualità, camere previste, dove restano i file, permesso REC dal telefono, vista di partenza; duplica ed elimina; massimo sei. Time-lapse, qualità alta e più di 4 camere sono Pro: il preset si salva, ma quelle voci restano bloccate senza pass a ore o Pro mensile.
  - **Pagina 4 "Entra con codice"** (6 schede): QR o codice a 8 caratteri (come 7F3K-92QD, senza O e I); **via veloce "Entra subito"** con un tocco (nome automatico "Camera N", cambiabile dopo); nome della camera facoltativo; attesa della regia (accettata o rifiutata); esiti: non trovato, conclusa, al completo, troppi tentativi. Il codice a 8 caratteri e la scadenza delle sessioni non esistono ancora nell'app.
  - Canvas dell'artifact: pagine 1 Loghi, 2 Dashboard del titolare, 3 Home, 4 Accesso e registrazione, 5 Entra con codice.
- **Aggiornamenti del 2026-12-10 (stessa sessione Grafica):**
  - **Pagina 5 "Nuova sessione"** (canvas 6): un tocco "Crea sessione"; personalizzazione facoltativa dietro "Personalizza prima" (nome della sessione, preset di partenza, camere previste, "Chiedi conferma ai nuovi telefoni"); poi QR, codice a 8 caratteri e camere che arrivano (Accetta/Rifiuta).
  - **Pagina 6 "Regia in sessione"** (canvas 7): schede delle camere con REC/STOP singolo e Video/Time-lapse per camera, barra fissa con tempo, "Segna" e REC tutte/STOP tutte; quattro viste (Automatico, **Singola**, Scorrimento a striscia, Personalizzato con spostamento e misura S/M/L); titolo della sessione modificabile con la matita (il codice resta). **Tolti Base/Avanzata** (tasto di debug, resta solo nella Dashboard riservata) e il riquadro "Aggiungi camera" duplicato. **Barra dei trasferimenti** su ogni scheda camera, che apre la pagina 9.
  - **Pagina 7 "Aggiungi camera"** (canvas 8): finestra con QR, codice, link, conferma dei telefoni nuovi, Accetta/Rifiuta/Accetta tutte; oltre 4 camere è Pro (avviso con "Vedi i pass").
  - **Pagina 8 "Dettagli camera"** (canvas 9): nome con matita, anteprima, stato, Video/Time-lapse con intervallo, qualità, zoom, permessi (REC dal telefono, postazione fissa), file della camera, scollega con conferma.
  - **Pagina 9 "File e trasferimenti"** (canvas 10): avanzamento totale e per clip, avviso se la cartella non risponde, destinazione (cartella o memoria del dispositivo), modo Automatico/Manuale/Tieni sui telefoni, eliminazione dal telefono, anteprima durante i trasferimenti, segnali per il montaggio.
  - Canvas dell'artifact: 10 pagine (1 Loghi, 2 Dashboard, 3 Home, 4 Accesso, 5 Entra con codice, 6 Nuova sessione, 7 Regia in sessione, 8 Aggiungi camera, 9 Dettagli camera, 10 File e trasferimenti).
- **Aggiornamenti del 2026-12-10/11 (stessa sessione Grafica):**
  - **Pagina 10 "Fine sessione"** (canvas 11): riepilogo (durata, camere, clip, punti segnati) e tre casi (trasferimenti in sospeso, camera ancora in registrazione, tutto già trasferito); **terminare a download non finiti è segnalato come non consigliato**: "Termina comunque (non consigliato)" apre una schermata di avviso (clip a rischio se il telefono si spegne o libera la memoria) e la schermata finale mostra un riquadro rosso; con account "Salvata nel tuo storico" e "Salva come preset". Pulsante "Termina sessione" nella regia.
  - **Pagina 11 "Collegamento e permessi"** (canvas 12, camera): richiesta di fotocamera e microfono, "Sei pronto a riprendere", permesso negato (come cambiarlo) e solo microfono negato ("Continua senza audio", proposta da confermare).
  - **Pagina 12 "Camera in ripresa"** (canvas 13): immagine a tutto schermo, REC con tempo, zoom, stato. **I comandi REC, STOP e foto si vedono solo se la regia li ha dati a quella camera.** Il permesso "Comandi sul telefono" si decide nella regia (riga "Spenti / Accesi per tutte" e chip su ogni camera), in Dettagli camera, in Nuova sessione e nei preset; spento di default; lo STOP della regia vale sempre. Senza permesso il telefono mostra solo stato e "In attesa della regia".
  - **Pagina 13 "Invio file e fine sessione"** (canvas 14, camera): avanzamento per clip, collegamento interrotto con ripresa (fino a 6 tentativi), file tenuti sul telefono, file consegnati, la regia termina la sessione (con avviso sulle clip rimaste solo sul telefono).
  - **Regia:** quattro viste funzionanti (Automatico, Singola, Scorrimento a striscia, Personalizzato con spostamento e misura); matita sul titolo; tolti Base/Avanzata; barre di trasferimento su ogni scheda camera, che portano alla pagina File e trasferimenti.
  - **Testi:** DaVinci Resolve non è più nominato nell'app né nella Home ("pronti per il montaggio"); resta solo l'esportazione CSV dei segnali.
  - Canvas dell'artifact: 14 pagine (1 Loghi, 2 Dashboard, 3 Home, 4 Accesso, 5 Entra con codice, 6 Nuova sessione, 7 Regia in sessione, 8 Aggiungi camera, 9 Dettagli camera, 10 File e trasferimenti, 11 Fine sessione, 12 Collegamento e permessi, 13 Camera in ripresa, 14 Invio file e fine sessione). Mancano i gruppi D (14–17), E (18–20) delle pagine dell'app.
- **Aggiornamenti del 2026-12-11 (pomeriggio/sera, stessa sessione Grafica):**
  - **Regia, comandi mancanti:** per ogni camera ora ci sono modo (Video / Rallentatore 2× / Time-lapse), Foto, Scatto perpetuo e REC/STOP; per tutte le camere gli stessi comandi stanno in una **pillola in basso al centro**, fissa e separata dallo scorrimento (la pagina ha altezza fissa e scorre solo l'area delle camere; anche la barra in alto resta ferma). Nella pillola: tempo, modo, Foto, Scatto perpetuo, Segna, REC tutte/STOP tutte. Lo scatto perpetuo si può accendere anche durante il REC (nota della sessione Sistema r62).
  - **Rallentatore:** dove c'era "Slow-mo" ora c'è "Rallentatore 2×" con etichetta Pro (Regia) e "(in sviluppo)" (Dashboard, tendina Pro dell'Accesso). Da browser non esiste il vero 120/240 fps: il rallentatore 2× è una ripresa a 60 fps da montare a 30, solo dove il dispositivo lo permette (indicazione della sessione Sistema).
  - **Percorso dei file (relay):** nella pagina File e trasferimenti nuovo riquadro "Percorso dei file" con tre scelte, valide per tutte le camere e scelte dalla regia: Automatico (diretto, relay solo se la rete lo blocca; consigliato), Solo diretto (se la rete blocca il diretto i file restano sul telefono), Sempre tramite relay (più lento, consuma traffico del servizio). La camera non sceglie: la pagina Invio file mostra "Percorso: diretto".
  - **Anteprime nella webapp (richiesta di Gianluca, via sessione Sistema):** esportate in `docs/anteprima/` 13 pagine come HTML autonomi (01 Home, 02 Accesso, 04 Entra con codice, 05 Nuova sessione, 06 Regia, 07 Aggiungi camera, 08 Dettagli camera, 09 File e trasferimenti, 10 Fine sessione, 11 Collegamento e permessi, 12 Camera in ripresa, 13 Invio file, 21 Dashboard del titolare) più `index.html` e font Jost locali; ognuna con selettore PC/iPad/telefono e chiaro/scuro e la scritta "Anteprima, non ancora funzionante". Servono per la sezione "pubblica" della webapp di prove di Gianluca (strumento suo, non una vetrina). Il collegamento nella webapp lo fa la sessione Sistema. Strumenti in `design/mockup/anteprima-sorgenti/` (`rt.js` motore minimo dei mockup, `esporta.py`); rigenerazione: `cd design/mockup/anteprima-sorgenti && USCITA=../../../docs/anteprima python3 esporta.py`. Le pagine nuove vanno esportate con lo stesso comando. Collaudo: 78 combinazioni (13 pagine × 3 dispositivi × 2 temi) caricate senza errori.
  - Canvas dell'artifact: ancora 14 pagine (versione pubblicata 111).
- **Aggiornamenti del 2026-12-11/12 (stessa sessione Grafica):**
  - **Regia 06:** aggiunti foto, scatto perpetuo e modo (Video / Rallentatore 2× Pro "in sviluppo" / Time-lapse) per ogni camera e per tutte le camere; i comandi generali stanno in una pillola fissa in basso al centro (la pagina ha altezza fissa e scorre solo l'area delle camere).
  - **Pagina 14 "Le mie sessioni"** (canvas 15): storico completo per mese, ricerca per nome o codice, filtro "Da scaricare", riga che si apre, azioni (scarica i file mancanti, salva come preset, elimina con conferma), sessione in corso, stato vuoto. Non indicata la durata di conservazione dello storico (da decidere, pagina 18).
  - **Pagina 15 "Impostazioni"** (canvas 16): ogni sezione è una riga che si apre con animazione e se ne possono aprire più insieme (Aspetto, Account o Senza account, Notifiche, Assistenza con codice sessione e "Copia il codice", Informazioni). Le tre notifiche sono una proposta.
  - **Percorso dei file (relay):** nella pagina File e trasferimenti riquadro "Percorso dei file": Automatico (consigliato), Solo diretto, Sempre tramite relay; la camera mostra solo "Percorso: diretto/relay".
  - **Anteprime e formato "codice vivo".** Prima esportate come pagine statiche in `docs/anteprima/`; poi (decisione di Gianluca, via sessione Sistema) rimosse del tutto e sostituite da schermate nel formato del contratto con la sessione Sistema: `design/mockup/ui-sorgenti/` (`gen_ui.py` genera `tokens.css`, `componenti.css`, `ciak-ui.js`, una pagina per schermata), documentate in `CONTRATTO.md`. Ogni schermata ha `data-ciak-action`, `data-ciak-bind`, liste, segnaposto per video e QR (`data-ciak-slot`), messaggi `{ciak:"pronto"|"azione"|"stato", v:1}`, modo "prova" (dati d'esempio) e modo "app". Consegnate: 01 Home, 05 Nuova sessione, 06 Regia, 11 Collegamento e permessi, 12 Camera in ripresa, 13 Invio file. `docs/ui/` è generata dalla sessione Sistema lanciando il mio generatore dopo il merge del mio ramo. `esporta.py` non scrive più in `docs/anteprima`.
  - **Adattamento allo schermo (prove di Gianluca su iPad Air, Safari):** scala = minimo tra larghezza e altezza, layout scelto per spazio usato (PC, largo, iPad, telefono); interruttore a scorrimento PC | Auto | Tablet nella Home; nuovo layout "largo" per tablet in orizzontale (hero compatto, 4 telefoni sfalsati, linee libere, header sottile, senza didascalia); scala con transform e non con zoom (Safari rendeva male gli SVG animati).
  - **Bug: logo animato schiacciato e senza lampo su Safari.** **Sintomo:** parola CIAK schiacciata e lampo assente sull'iPad. **Causa:** CIAK era un `<text>` SVG con `textLength`/`lengthAdjust="spacingAndGlyphs"`; il lampo usava filtri CSS (brightness, blur) che Safari non applica agli elementi SVG; l'apertura delle lineette animava `width/height/rx` CSS di `<rect>`. Causa per CIAK individuata con la sessione Sistema; per le altre è un'ipotesi non verificata in Safari (qui non c'è WebKit). **Fix applicato:** CIAK convertito in tracciato; lampo con filtri SVG (`feGaussianBlur`) e cambio di colore; lineette con `transform: scale`; colori dei gradienti con `style` e non con attributi `var()`. In Chromium l'animazione è identica a prima; **da confermare sull'iPad**.
  - Canvas dell'artifact: 16 pagine (versione pubblicata 119); la Home con il layout largo e il logo nuovo non è stata ripubblicata nell'artifact.

**Decisioni prese:**
- Contesto: la tendina Pro nella pagina Accesso ha fatto notare che profili e preset erano nel piano Pro (Vision del 19/11). Decisione (Gianluca, 2026-12-08): profili e preset sono dell'account gratuito; le funzioni Pro restano a parte. Supera la decisione del: 2026-11-19 — profilo nel piano Pro.
- Decisione: il pass dei codici invito parte dal primo uso (confermato da Gianluca); i codici hanno permessi a interruttori scelti dal titolare alla creazione.
- Decisione: tema con un solo pallino (Auto/Chiaro/Scuro); apertura dell'app dal logo; caricamento a lineette come barra di avanzamento dei trasferimenti.
- Alternative scartate: selettore a segmenti per il tema; pulsanti pieni Regia e Camera; filtro SVG per smussare gli angoli (seghettato a bassa risoluzione).
- Decisione (Gianluca, 2026-12-08): le funzioni Pro si usano senza account solo con il **pass a ore** (pagamento singolo, acquistabile in ogni momento); il **Pro mensile** richiede l'account. Account gratuito = preset salvati e storico delle sessioni.
- Decisione: la Dashboard del titolare è la pagina 2 dell'artifact, con creazione dei codici invito e permessi a interruttori scelti alla creazione.
- Decisione (Gianluca, 2026-12-09): il ruolo si sceglie solo dalla Home (pagina 3 tolta); lo storico delle sessioni e i preset stanno nel pannello "Il tuo spazio" dell'intestazione; i preset possono cambiare anche i testi; le voci Pro di un preset si salvano ma restano bloccate senza Pro.
- Decisione (Gianluca, 2026-12-09): l'app deve restare semplice: per entrare in una sessione come camera basta un tocco ("Entra subito"); nome e personalizzazione sono facoltativi.
- Decisione (Gianluca, 2026-12-10): Base/Avanzata non serve a chi usa l'app (strumento di debug del titolare): resta solo nella Dashboard riservata; nella regia un solo pulsante "Aggiungi camera", in alto; i trasferimenti sono visibili dalla regia con una barra su ogni camera, che porta alla pagina File e trasferimenti.
- Decisione (Gianluca, 2026-12-10): il titolo della sessione si modifica con una matita; il codice della sessione non cambia.
- Decisione (Gianluca, 2026-12-10): nell'app non si cita DaVinci Resolve; terminare la sessione con download non finiti è possibile ma va segnalato come scelta non consigliata.
- Decisione (Gianluca, 2026-12-11): i comandi generali (modo, foto, scatto perpetuo, REC) stanno in una pillola fissa in basso al centro della Regia, non nello scorrimento. Il repo è pubblico ma Gianluca non se ne preoccupa: le anteprime in `docs/anteprima/` sono uno strumento suo; la scrittura in `docs/` per questo scopo è stata autorizzata da lui (2026-12-11).
- Decisione (Gianluca, 2026-12-11/12): le anteprime statiche in `docs/anteprima/` non servono più; le schermate si provano direttamente nella Preview della webapp, nel formato del contratto con la sessione Sistema (`docs/ui/`, generata da `design/mockup/ui-sorgenti/`). La grafica non tocca la logica, la sessione Sistema non tocca l'aspetto; se serve una cosa nuova si scrive nel contratto.
- Regola (2026-12-12): nelle schermate niente testi SVG con font, `textLength`, filtri CSS su elementi SVG, `zoom` né animazione di width/height di `<rect>`: Safari li gestisce male. Per titoli spaziati si usa HTML o tracciati; per gli effetti, `transform`, `opacity`, `fill` e filtri SVG (`<filter>`).
- Decisione (Gianluca, 2026-12-11): la regia decide per camera (o per tutte) se il telefono può usare REC, STOP e foto; senza permesso il telefono non mostra i pulsanti. Scelta mia, da confermare: un solo permesso per REC, STOP e foto (non tre separati); zoom locale sempre disponibile, modo di ripresa solo dalla regia.
- (Risolto il 2026-12-09: permesso tolto dalla Dashboard; la ricerca per codice sessione è nella Dashboard Avanzata.) Era aperto: il permesso "Salvare profili e preset" nei pass della Dashboard ha meno senso ora che i preset sono dell'account gratuito (da togliere, lasciare o rinominare); ricerca per codice sessione nella Dashboard (v72) da applicare dopo conferma.
- Da rivedere se: la sessione di prova mostra che senza i pulsanti sotto l'animazione non si capisce cosa toccare.

**Limiti noti e da verificare (aggiunti il 2026-12-11):** come si scaricano le clip rimaste sul telefono dopo la fine della sessione non è deciso (oggi "chiedi alla regia"); il QR è disegnato a caso; i collegamenti tra pagine non sono attivi; "Continua senza audio" e i percorsi delle impostazioni di iPhone/Android sono indicativi. **Limiti precedenti (2026-12-10):** il limite di 4 camere gratuite nei mockup va confermato; il QR è disegnato a caso; i collegamenti tra pagine (apri la regia, vedi i file, vedi i pass) non sono ancora attivi; il trascinamento libero delle schede (Personalizzato) non è disegnato; sul telefono la pagina File e trasferimenti è molto lunga. **Limiti precedenti:** i mockup sono controllati con screenshot di un emulatore, non su dispositivi reali; le animazioni sono viste solo a fotogrammi; i pulsanti Google e Apple sono segnaposto; i dati della Dashboard sono di esempio; il marchio Ciak Stuff non è ancora verificato ufficialmente (EUIPO, UIBM, domini).

**File consegnati/modificati:** `design/BRAND.md`, `design/PAGINE.md`, `design/mockup/00-logo/` (README, gen_logo.py, gen_varianti.py, originali), `design/mockup/01-home/` (gen9.py, css9.css, project/), `design/mockup/02-accesso/`, `design/mockup/03-dashboard/`, `design/mockup/02-accesso/sorgenti/backbtn.py`, questo documento.

**Impatto su Vision/Pipeline:** Vision: profili e preset non più nel piano Pro (paragrafo Content creator). Pipeline invariata.

---

### [2026-12-08 01:20] Confermato: il pass a ore parte dal primo uso

**Riepilogo:** L'utente ha confermato il disegno dei codici di accesso a tempo con durata contata dal primo riscatto.

**Cosa è stato fatto:** registrata la conferma; il disegno della voce 2026-12-08 01:10 (v69) passa da "proposto" a **deciso** per la durata (dal primo uso, non finestra fissa). Avvisata la sessione Grafica di procedere con pagina 2 e pagina 21.

**Decisioni prese:** Decisione: durata del pass dal primo riscatto. Alternativa scartata: finestra fissa a orario. Da rivedere se: servono eventi con orario preciso per molti tester insieme.

**File consegnati/modificati:** documento di sessione.

---

### [2026-12-08 01:10] Requisito: codici di accesso a tempo (pass ad ore) nella pagina di login

**Riepilogo:** Registrato il requisito di poter inserire nella pagina di login un codice che dà un pass a ore (primi test di terzi), con il disegno proposto; nulla di costruito perché la pagina di login e il Supabase dedicato non esistono ancora.

**Cosa è stato fatto:** verificato che nell'app attuale non c'è alcun login (solo `auth.js` = chiave di firma della regia); il login è la pagina 2 dei mockup (sessione Grafica). Definito il disegno qui sotto.

**Decisioni prese (proposte, da confermare all'utente):**
- Campo "Hai un codice invito?" nella pagina 2, distinto dal codice di sessione a 8 caratteri della pagina 4 (prefisso o lunghezza diversi, es. `GDC-XXXX-XXXX`, senza caratteri ambigui 0/O/1/I).
- Tabella `access_codes` (codice salvato come hash, etichetta "per chi", durata in ore, scadenza entro cui va riscattato, usi massimi, revocato sì/no) e tabella `passes` (utente, inizio, fine). Il riscatto passa da una funzione sul server (non dal browser), con limite ai tentativi contro chi prova codici a caso.
- Il pass parte dal primo riscatto e dura le ore del codice. Allo scadere non si possono creare nuove sessioni; una sessione già avviata finisce alla sua scadenza (4/12/24 h). Il riscatto crea un utente anonimo Supabase, trasformabile in account vero senza perdere nulla.
- Creazione, elenco usi e revoca dei codici nella Dashboard riservata (pagina 21), solo per il titolare.
- Alternativa scartata: codici fissi scritti nell'app, perché visibili a chiunque apra la pagina.
- Da rivedere se: si decide di far registrare sempre un'email anche ai tester.

**Dipendenze:** Supabase dedicato, dominio, pagina 2 (Grafica), Dashboard (pagina 21). Ordine di costruzione: dopo "Pagine 1, 3, 4 e privacy" e insieme all'accesso e account.

**File consegnati/modificati:** documento di sessione, `design/PAGINE.md`.

---

### [2026-12-07 16:40] Piano di prova sui dispositivi veri (iPad regia, iPhone + 2 Android) e conferma della divisione in sessioni

**Riepilogo:** Preparato il piano di una prova unica con iPad come regia e tre camere (iPhone, telefono Android, tablet Android) sulla versione r57, dato il link da sviluppatore, e confermato che la sessione Grafica ha recepito la pagina 21; la prova è in attesa dell'utente.

**Cosa è stato fatto:**
- Piano di prova in 9 passi, in ordine di importanza: (1) collegamento delle tre camere; (2) orientamento durante REC (novità r57), con il tablet Android in orizzontale; (3) REC/STOP con tre camere; (4) trasferimento verso l'iPad e "Salva" (tetto 1,5 GB in memoria, nessun file doppio `_2`); (5) time-lapse con trasferimento automatico; (6) foto e scatto perpetuo; (7) sveglia e uscita da Safari su iPhone (immagine nera, ricollegamento, scheda doppia); (8) chiusura sessione con una camera in REC e una spenta; (9) video lungo con rete debole. Per l'Android: batteria dal browser, controlli zoom/torcia sul tablet, differenze di anteprima e orientamento. Il vecchio `piano-test-interno.md` è fermo a r41 e non è stato aggiornato.
- Link per l'iPad (regia): `https://giandcdalcorso11-coder.github.io/Video-system-GDC-studio/dashboard.html?dev=1`; le camere entrano dal QR di "+ Aggiungi camera".
- **Problema aperto: ramo pubblicato.** Il ramo principale `main` contiene solo il commit iniziale e l'app (r57) è sul ramo `claude/friendly-feynman-0cmnp3`. Da qui non si raggiunge GitHub Pages, quindi non è verificato da quale ramo viene pubblicato; l'utente deve controllare in Avanzata che compaia "camera r57" e "dashboard r57". Se non è così, va corretta la sorgente di GitHub Pages (o unito il ramo in `main`) prima della prova.
- Confermato dalla sessione Grafica: unito il ramo (v67), aggiunto in `design/PAGINE.md` il gruppo "F · Amministrazione" con la pagina 21 (stato da fare, priorità bassa).

**Decisioni prese:**
- Per le prove: una sola prova lunga, l'utente annota le stranezze e scrive "fatto" con il numero; i log (`?dev=1`) permettono di ricostruire il resto. Per leggere i log servono modelli e versioni di Chrome/Safari dei dispositivi (richiesti all'utente).

**Ancora da fare:** eseguire la prova e leggere i log; verificare la sorgente di GitHub Pages; aggiornare il piano di test interno; decidere il collegamento cliente-sessioni per il servizio clienti (insieme alla pagina 18).

**File consegnati/modificati:** `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-12-07 16:33] Requisito: pannello Dashboard con statistiche, in versione Base e Avanzata (servizio clienti)

**Riepilogo:** Deciso che la versione vera avrà una Dashboard riservata al titolare con le informazioni principali su profili e utilizzi, in due modalità (Base e Avanzata, quest'ultima anche come strumento di debug e di servizio clienti); da progettare dopo account e privacy.

**Cosa è stato fatto:**
- Chiarito che oggi non esiste nulla di simile: ci sono solo i log da sviluppatore (`?dev=1`), utili alla diagnosi ma senza vista d'insieme.
- Chiarito che i video non passano dal server, quindi le statistiche d'uso devono essere inviate dall'app come eventi.
- Indicata la sessione Sistema (questa) come quella in cui si costruisce l'app vera; la sessione Grafica fornisce i mockup in `design/`.

**Decisioni prese:**
- Contesto: serve capire come va l'app (iscritti e utilizzi) e poter assistere i clienti. Decisione: una Dashboard con le info principali, in due tipologie. **Base:** iscritti (totale, nuovi, ultimo accesso), sessioni al giorno, camere per sessione, minuti registrati, errori principali. **Avanzata:** strumento di debug e servizio clienti: ricerca di un utente o di una sessione, cronologia degli eventi e degli errori, browser e versione dell'app usati, stato dei collegamenti e dei trasferimenti, per capire cosa è successo a un cliente.
- Dati raccolti: solo conteggi ed eventi tecnici, mai il contenuto dei video; dichiarati nella pagina 18 (privacy e consenso); l'accesso ai dati degli utenti da parte del titolare va limitato e tracciato.
- Primi passi: usare il pannello di Supabase per l'elenco degli iscritti e una tabella di eventi; pagina riservata disegnata come nuova **pagina 21** nei mockup; per le visite alla home uno strumento esterno senza cookie (es. Plausible).
- Alternative scartate: dipendere solo dagli strumenti esterni (non vedono gli utilizzi dentro l'app); registrare i contenuti dei video o dati personali nei conteggi.
- Da rivedere se: il consenso e la privacy impongono di raccogliere meno dati, o il volume di eventi supera i limiti del piano di Supabase.

**File consegnati/modificati:** `documento-sessione-video-system-gdc-studio.md`.

**Impatto su Vision/Pipeline:** nessuna modifica a Vision; aggiunto un requisito per la versione vera (dopo account, privacy e Supabase dedicato).

---

### [2026-12-06 23:10] Nome Ciak Stuff, Home in stile Liquid Glass con i colori del marchio, riordino del repository e divisione in tre sessioni

**Riepilogo:** Scelto il nome Ciak Stuff e rifatta la Home (mockup 01) in stile Apple Liquid Glass con la palette del brandbook (blu Athlete come colore principale), con riquadri e pulsanti su ogni dispositivo; riordinato il repository in `design/` e `marketing/` e deciso di lavorare in tre sessioni (sistema, grafica, pubblicità).

**Cosa è stato fatto:**
- **Nome.** Prodotto **Ciak Stuff**, "by GDC Stuff", motto "Gira · Dirigi · Consegna" (vedi `design/BRAND.md`). Ricerca sul plagio fatta solo in modo superficiale: **da verificare ufficialmente** (EUIPO, UIBM, domini, store e social).
- **Mockup 01 Home**, ulteriori iterazioni (artifact https://claude.ai/artifact/8LP4up24sXP1sU2HxtNoq5, versione 1796597130-8f91): corrette le sovrapposizioni (la regia è ora un gruppo unico dispositivo + etichetta e il calcolo delle posizioni tiene conto dell'ingombro reale); QR nei telefoni più mobili e poi, su richiesta, con spostamenti più corti e più lenti (ciclo 4,6 s); stile Liquid Glass; testi: tolti titolo e sottotitolo vecchi, titolo "Cosa sei in questa sessione?" e sottotitolo "Tocca un dispositivo."; palette del brandbook, poi variante blu scelta come principale; pulsanti in vetro trasparente; ogni dispositivo ha un riquadro in vetro cliccabile e una pillola-pulsante "Camera N →"; tolta la pillola generica "CAMERA · Gira"; pillole delle camere ingrandite.
- **Riordino del repository:** nuove cartelle `design/` (marchio, elenco pagine, sorgenti e file dei mockup) e `marketing/` (strategia, reel, calendario, documenti); indice "Dove trovare cosa" nel `README.md`.
- **Divisione in tre sessioni** con messaggi di avvio: Sistema (questa), Grafica, Pubblicità.

**Decisioni prese:**
- Contesto: il nome doveva collegarsi a "GDC Stuff" senza metterci "GDC". Decisione: Ciak Stuff (ciak + stuff informale). Alternative scartate: nomi con GDC nel prodotto; "Cameras Stuff". Da rivedere se: la verifica del marchio dà esito negativo.
- Colore principale blu Athlete `#2B5F9E` (non il verde Maker, che resta secondario). Alternativa scartata: verde come principale.
- Home: ogni dispositivo è un riquadro in vetro cliccabile con una pillola-pulsante; la pillola generica "CAMERA · Gira" è stata tolta perché ridondante.
- Tema Auto/Chiaro/Scuro con selettore nell'header e nella pagina Impostazioni (pagina 15).
- Tre sessioni separate; il documento di sessione resta la memoria comune. Marketing fuori da `docs/` (che è pubblicata con GitHub Pages).

**Limiti noti e da verificare:**
- Mockup controllati solo con screenshot di un emulatore (PC scuro, iPad chiaro, telefono scuro): non controllate a occhio tutte le sei schede dopo l'ultima modifica, né le animazioni dal vivo.
- Con poche camere collegate resta spazio vuoto sopra la regia (si riempie con più camere).
- Su iPad e telefono le posizioni delle camere sono fisse, non sparse su un cerchio.
- Sempre da fare: verifica su iPhone/iPad dell'orientamento durante REC e la lista precedente di prove su dispositivi reali.

**File consegnati/modificati:** `README.md`, `documento-sessione-video-system-gdc-studio.md`, nuovi `design/README.md`, `design/BRAND.md`, `design/PAGINE.md`, `design/mockup/01-home/` (README, `sorgenti/gen9.py`, `css9.css`, `place.py`, `project/`), `marketing/README.md` e sottocartelle.

**Impatto su Vision/Pipeline:** nessuna modifica a Vision. Il prodotto pubblico si chiama Ciak Stuff (nome commerciale); la Pipeline tecnica resta invariata.

---

### [2026-12-05 18:19] Avvio della webapp pubblica vera: piano e mockup Home; orientamento orizzontale

**Riepilogo:** Concordato il piano della webapp pubblica (design e mockup prima di tutto, poi Supabase, dominio/account/pagamenti, cloud per ultimo), fatto e rifinito il mockup 01 della Home nei tre layout, e aggiunto nell'app l'orientamento orizzontale con schede della regia che si girano (camera r57, dashboard r57).

**Cosa è stato fatto:**
- Piano e elenco pagine concordato (20 pagine, ordine di creazione dei mockup): A Ingresso (1 Home, 2 Accesso/registrazione, 3 Scelta ruolo, 4 Entra con codice); B Regia (5 Nuova sessione, 6 Regia in sessione, 7 Aggiungi camera, 8 Dettagli camera/impostazioni, 9 File e trasferimenti, 10 Fine sessione); C Camera (11 Collegamento e permessi, 12 Camera in ripresa, 13 Invio file e fine sessione); D Account (14 Le mie sessioni, 15 Profilo, 16 Piani e pagamenti, 17 Cloud); E Servizio (18 Privacy/consenso/termini, 19 Errori e stati vuoti, 20 Aiuto/guida rapida). Ogni mockup ha tre layout (PC, iPad, telefono) nello stesso artifact.
- Ordine di costruzione del codice proposto (diverso da quello dei mockup): stile condiviso e pagine 5-13 sull'app esistente; poi nuovo Supabase; poi 1, 3, 4 e privacy; poi accesso/account; poi dominio; poi piani e pagamenti; infine cloud. Errori e stati vuoti si fanno insieme a ogni pagina.
- Mockup 01 Home (artifact https://claude.ai/artifact/8LP4up24sXP1sU2HxtNoq5), tre iterazioni: (1) versione base; (2) ridisegnata meno "IA": al centro un dispositivo-regia che si sfuma ogni ~4 s tra laptop, iPad e telefono, intorno telefoni-camera che compaiono uno alla volta; la scelta Regia/Camera si fa toccando i dispositivi nella grafica e sotto cambia il pannello (Inizia/Accedi oppure codice di 8 caratteri); font Jost per titoli e Times New Roman per i testi; mini tutorial a tre scene animate (QR sulla regia, telefono che inquadra, file verso DaVinci Resolve); punti di forza e riga Cloud "In arrivo" mantenuti; (3) collegamenti animati con puntini che viaggiano dalle camere alla regia, zona dei dispositivi resa centrale e ingrandita, il resto come accessorio.
- **Orientamento orizzontale (app).** Oggi la camera segue il telefono: ruotandolo passa a 16:9. La regia ora gira la scheda (`.view.land`, 16:9) in tutte le viste (elenco, compatta, scorrimento, libera, dettaglio), legge `vw/vh` dallo stato della camera, mostra "Orizzontale WxH" e annota nel registro il cambio. Durante REC il telefono ricorda l'orientamento di partenza (`recording.orient`); se viene ruotato avvisa sul telefono (`lastErr`) e in regia ("ruotata durante REC", registro) senza interrompere la registrazione.
- Nuova prova `37-orientamento.mjs` (8 controlli); suite completa 503/503. Commit 0ae4f9d su `claude/friendly-feynman-0cmnp3`.

**Decisioni prese:**
- Contesto: serviva stabilire come si sceglie l'orientamento. Decisione: automatico dal telefono (nessun nuovo comando), con orientamento di partenza segnalato se cambia durante REC. Alternative scartate: selettore Verticale/Orizzontale sul telefono (equivale a come si tiene il telefono) e comando dalla regia (richiederebbe ruotare/ritagliare il video via software, più pesante e rischioso). Da rivedere se: le prove su iPhone mostrano file rovinati o barre nere dopo una rotazione in REC (allora serve un blocco più forte o un comando esplicito).
- Piano: design e mockup prima, cloud per ultimo; dominio da scegliere prima di creare il nuovo Supabase (indirizzi di ritorno del login e mittente email), l'acquisto può aspettare; prima dei mockup di account e piani va deciso cosa è gratis e cosa a pagamento e se serve un account per usare Regia e Camera.
- Pagina 20 "Aiuto / guida rapida" aggiunta all'elenco su richiesta.
- Le skill citate (motion, anime.js, unslop, bklit ui, kokonut ui) non sono disponibili in sessione: animazioni fatte in CSS e principi "unslop" applicati a mano. anime.js si valuterà nell'app reale.

**Limiti noti e da verificare:**
- Il formato del file in REC non viene bloccato davvero (il browser non lo permette): è solo segnalata la rotazione. Da provare su iPhone/iPad: registrare ruotando il telefono, e vedere la regia che gira la scheda.
- Il mockup Home non è stato controllato a occhio con screenshot (animazioni e altezze dei riquadri stimate); l'altezza dei riquadri potrebbe richiedere ritocchi.
- La foto scattata resta un fotogramma del flusso: in orizzontale avrà le dimensioni del flusso orizzontale.

**File consegnati/modificati:** `docs/camera/08-registrazione.js`, `docs/camera/12-stato.js`, `docs/dashboard/05-trasporto.js`, `docs/dashboard/08-binding-stato.js`, `docs/dashboard/09-viste-base.js`, `docs/dashboard.html`, `docs/camera.html`, `tests/cases/37-orientamento.mjs`; artifact mockup (canvas con `Main.dc.html`, `Home-iPad.dc.html`, `Home-Telefono.dc.html`, sorgenti in scratchpad); questo documento.

**Impatto su Vision/Pipeline:** Vision: i reel non sono più solo verticali (9:16) ma anche orizzontali (16:9) dalla r57. Pipeline invariata; la nota sulle foto dello Step 11 resta da aggiornare alla prossima revisione.

---

### [2026-12-05 01:16] Pubblica: avvio e uscita, recupero dopo sveglia/Safari; Foto, scatto perpetuo e time-lapse nel selettore (camera r56, dashboard r56)

**Riepilogo:** Sistemato il flusso della modalità Pubblica (l'esperienza parte solo scegliendola, "Esci dalla sessione" riporta alla home), corretti i problemi emersi dalle prove con sveglia e uscita/rientro da Safari (camera silenziata, anteprima nera, scheda doppia, popup di chiusura sessione), e aggiunti il selettore Video / Foto / Time-lapse con foto singola e "scatto perpetuo" a cadenza regolare, con trasferimento durante lo scatto.

**Cosa è stato fatto:**
- **Pubblica (test): avvio.** La home Regia/Camera compare anche con un vecchio abbinamento (la sessione pubblica è marcata `gdc.session.pub`, r50); all'apertura si vede il selettore Base/Avanzata/Pubblica e l'esperienza Pubblica parte solo dopo aver cliccato "Pubblica (test)" (r51). Riaprendo la pagina non si finisce più direttamente in regia: la modalità pubblica salvata viene mantenuta solo se c'è una sessione pubblica viva, un flag una tantum `gdc.pubHome` o la pagina camera.
- **Pubblica (test): uscita.** Pulsanti "Esci dalla prova" (home) ed "Esci dalla sessione" (regia); l'uscita chiude la sessione, cancella l'abbinamento e riporta alla home Regia/Camera della Pubblica, anche a sessione scaduta (r52–r53).
- **Bug: "Esci dalla sessione" portava alla modalità Base.** Sintomo: l'uscita riportava a Base invece che al selettore Pubblica. Causa: la modalità salvata veniva rimessa a Base al ricaricamento. Fix: flag `gdc.pubHome` e pulizia della sessione; verificato nei test (32).
- **Bug: sveglia sull'iPhone 15, video non ricollegato.** Sintomo: dopo una sveglia la camera non riprendeva il video. Causa (dai log): sveglie e pagine nascoste silenziano le tracce e il sistema può non inviare mai l'evento di riattivazione. Fix: `MuteWatch` — se la cattura resta silenziata per 4 s con pagina visibile e senza registrazione, la camera si riapre da sola e rifà le anteprime (r52). Verificato solo in test simulati; da confermare sul telefono.
- **Bug: popup di chiusura sessione solo sull'iPad.** Sintomo: all'uscita dalla sessione solo l'iPad riceveva l'avviso. Causa: l'uscita non inviava `session_end` alle camere. Fix: `Session.notifyEnd()` invia `session_end` a tutte le camere e attende (r54). Da confermare su tutti i telefoni.
- **Bug: iPad "già aperta in un'altra scheda" / non si ricollegava.** Causa probabile: la scheda di una sessione vecchia teneva la concessione (lease) della stessa camera; su iPadOS Safari il QR apre una nuova scheda. Fix: la concessione è per canale (`gdc.cam.lease.`+ID + canale), quindi una scheda vecchia non blocca la nuova (r54). Da confermare sul campo.
- **Bug: anteprima nera / cornice nera su iPhone 15 dopo il ritorno da Safari.** Sintomo: video 0×0 senza evento di ridimensionamento dopo la sostituzione dell'elemento. Fix: `stageVerify` verifica che l'anteprima abbia dimensioni e, se serve, ricollega il flusso e poi riapre la camera (r54). Simulato nei test; da confermare sul telefono.
- **Non riprodotto: iPhone XR che non ferma e non scarica la registrazione** dopo uscita/rientro da Safari. Dai log non è emerso; serve l'ora in cui è successo.
- **Principio concordato:** quando si corregge un problema su un dispositivo, la correzione deve valere per tutti gli altri (stesso codice per ogni camera, test non legati a un solo telefono), altrimenti ogni telefono nuovo ripropone il problema.
- **Foto (r55–r56).** Selettore a scorrimento in stile iPhone (Video / Foto / Time-lapse) sulla pagina camera e pulsanti equivalenti in regia (cambiano tutte le camere insieme, ogni camera anche da sola). Foto singola: fotogramma preso dal video in diretta (es. 1080×1920, non la risoluzione massima del sensore), salvato come JPEG e trasferito come le clip (`Camera1_nome_<data>_fotoNNN.jpg`). Nuovi file: `camera/09a-foto.js`, `dashboard/13a-foto.js`; nuovi comandi `photo`, `set_mode`, `serie_start`, `serie_stop`.
- **Scatto perpetuo (dentro Foto).** Una foto ogni N secondi (1, 2, 5, 10, 30, 60 o valore libero, minimo 1 s), durata totale a scelta (infinito, 5, 15, 30, 60 minuti o valore libero); "Avvia scatto perpetuo" in regia, "STOP tutte" per fermare; i file della serie sono `..._serie_NNNN.jpg` in una cartella piatta. Il trasferimento durante lo scatto è attivo di default; in modalità Avanzata c'è l'interruttore "trasferisci le foto mentre scatta". Anche in Pubblica (barra con tre pulsanti e ingranaggio).
- **Bug trovati durante lo sviluppo:** lo scatto perpetuo non partiva perché i comandi `serie_start`/`serie_stop` mancavano dalla lista dei comandi ammessi in `05-trasporto.js`; il trasferimento durante lo scatto falliva perché la mappatura delle clip non portava il gruppo (`grp`); id duplicato `capGear` (intestazione e barra Pubblica) risolto con `capGear2`; i campi "Secondi/Minuti" comparivano sempre perché l'attributo `hidden` era annullato dallo stile (aggiunta regola `label[hidden]`).
- **Test:** nuovi 34 (silenzio di sistema), 35 (foto), 36 (scatto perpetuo); aggiornato 32. Suite completa 495/495 (462 s) sulla versione r56. Immagini di regia e camera consegnate in chat.
- **Consulenza (nessun codice):** per iniziare a contattare le attività a gennaio conviene rafforzare la modalità Pubblica, non riscrivere l'app; per ora si usa il link GitHub Pages, il dominio proprio è facoltativo e cambiarlo dopo è facile ma i dati legati all'origine (impostazioni, cartella scelta) non si portano dietro; niente volantini finché l'indirizzo non è definitivo.

**Decisioni prese:**
- Contesto: aggiungere foto, time-lapse e scatto perpetuo. Decisione: scatto perpetuo come sotto-modalità di Foto, cadenza minima 1 s, trasferimento durante lo scatto attivo di default e modificabile in Avanzata. Alternative scartate: sottocartelle per serie (il salvataggio nella cartella del PC è piatto) e foto a piena risoluzione del sensore (le foto sono fotogrammi del video). Da rivedere se: i fotogrammi risultano troppo poveri per l'uso reale, o servono le cartelle per serie.
- Decisione: usare il link GitHub Pages per i primi test con le attività. Da rivedere se: si vuole stampare materiale o un indirizzo più curato.

**Limiti noti:** lo scatto perpetuo richiede lo schermo acceso e si interrompe se la pagina viene ricaricata; il trasferimento automatico va solo verso una cartella sul PC; con durata "Infinito" prosegue finché non si preme STOP tutte o finisce lo spazio.

**Ancora da verificare su dispositivi veri:** sveglia su iPhone 15, cornice nera su iPhone 15, scheda doppia su iPad, popup di chiusura su tutte le camere, foto e scatto perpetuo, XR che non ferma/scarica, video lunghi, iPad come regia, time-lapse con trasferimento automatico, Android.

**Ancora aperto per la versione vera:** account Supabase dedicato (prima di cancellare gli oggetti `gdc_*` del progetto 2 o toccare `thumb_*`: elenco e conferma esplicita), pagina privacy e consenso, codice a 8 caratteri, pagina Dettagli come nel mockup.

**File consegnati/modificati:** docs/dev.js, docs/dashboard.html (r56), docs/camera.html (r56), docs/dashboard/05-trasporto.js, 07-trasferimento.js, 08-binding-stato.js, 10-ingresso.js, 13-permessi-modi.js, 13a-foto.js (nuovo), 14-viste.js, 18-pubblica.js; docs/camera/03-identita.js, 07-fotocamera.js, 09a-foto.js (nuovo), 12-stato.js, 13-anteprima.js, 15-comandi.js; tests/cases/32, 34, 35, 36; documento di sessione.

**Impatto su Vision/Pipeline:** nessuna modifica a Vision; la Vision menziona già time-lapse e registrazione, le foto sono una nuova funzione da citare nelle note dello Step 11 alla prossima revisione.

---

### [2026-11-26 20:55] Prove con 3 camere e PC come regia, correzioni, e modalità Pubblica (test)

**Riepilogo:** Dopo le prove del 25 e 26 novembre (3 iPhone, iPad, PC) sono state corrette la scheda doppia sull'iPad, il file `_2` sull'iPhone XR, la Calamita e l'avvio con camera silenziata, e si è costruita la modalità Pubblica (test) con le schermate del mockup, usando lo stesso motore.

**Cosa è stato fatto:**
- **Bug: seconda scheda della camera sull'iPad.** Sintomo: uscendo e rientrando da Safari si apriva una seconda scheda della stessa camera, che non si ricollegava. Causa: la seconda copia scambiava per bloccata la registrazione in corso della prima e la "recuperava" mentre la prima scriveva ancora (file vuoti, errori "nessun dato", camera già in uso); perché Safari apra la seconda scheda non è accertato. Fix: una sola scheda per camera (concessione scritta ogni 2 s; la seconda si ferma con "Camera già aperta in un'altra scheda" e il pulsante "Usa questa scheda comunque", che ferma la prima e ne salva la registrazione) — camera r47; da verificare sul campo.
- **Bug: doppione `_2` dall'iPhone XR.** Sintomo: stesso file arrivato due volte. Causa probabile: la regia chiudeva il canale subito dopo l'"ok" e l'XR lo perdeva, quindi non cancellava la clip e la regia la richiedeva. Fix: canale lasciato aperto 4 s dopo l'"ok" e nessuna nuova richiesta automatica per una clip già arrivata e verificata (r45); non si è ripresentato nelle prove successive.
- **Barre di trasferimento doppie:** una barra per clip e richieste doppie ignorate (dashboard r43). La causa della doppia richiesta non era chiara senza i log della regia: da questa sessione i log della regia arrivano.
- **Vista Personalizzata:** pulsante Calamita (le schede si scostano con movimento fluido) e ritorno delle schede spinte alla posizione di partenza quando c'è spazio (r42–r44).
- **Cornice nera dell'anteprima su iPhone dopo il ritorno da Safari:** le misure risultavano giuste, quindi è un problema di disegno di iOS; al ritorno il video viene sostituito con un nuovo elemento (r44–r46). Non si è ripresentata nella prova del 26 novembre.
- **AirPods:** su iPad collegate durante la ripresa non l'hanno interrotta; il giorno prima avevano silenziato audio e video insieme su iPad, XR e iPhone 15. Ora REC non parte se il sistema ha silenziato la camera: attende e riprende da sola (r46).
- **Pagina camera su iPad vecchio (Air):** il messaggio "Browser non supportato" compare correttamente; non può fare da camera (manca MediaRecorder).
- **Prova D (cartella che sparisce):** messaggio chiaro, nessun trasferimento avviato, ripresa dopo "Cambia cartella"; restano due file `.crswap` (scarti di Edge) da eliminare a mano.
- **Competitor:** documento `docs/COMPETITOR-E-NOTE-DISTINTIVE.md` (bozza 2, con le pagine ufficiali di Shot.video, Camerama e Blackmagic lette dagli screenshot dell'utente).
- **Modalità Pubblica (test):** terzo pulsante accanto a Base e Avanzata. Home, scelta del tipo di ripresa (4 tipi, locale, 5 colori, anteprima), nuova sessione (nome, durata 4/12/24 ore con scadenza applicata dalla regia, approvazione delle camere), regia con intestazione, schede camera con zoom, accettazione, QR, schermata File (cartella, interruttori, elenco clip con stato), camera Entra / Prepara questa camera / Ripresa. Nuove pagine `docs/pub.js`, `dashboard/18-pubblica.js`, `camera/17-pubblica.js`. Log tecnici accesi di default in tutte le modalità. Test 31 (scheda doppia), 32 e 33 (modalità Pubblica); suite a 446+ controlli.
- **Errore di impostazione riconosciuto:** le prime due versioni della modalità Pubblica usavano uno stile semplificato e non il mockup; l'utente l'ha segnalato due volte e la grafica è stata rifatta fedele.
- Verifiche rimaste da fare: prova sui video lunghi (regia in secondo piano per minuti), iPad come regia con "Misura memoria", time-lapse con trasferimento automatico, prova delle nuove schermate su dispositivi veri.

**Decisioni prese:**
- Contesto: aprire il test dell'esperienza d'uso senza avere ancora l'account Supabase dedicato. Decisione: modalità "Pubblica (test)" nelle stesse pagine (non un indirizzo nuovo), nome "Video System GDC Studio", versione senza profili, cloud e pagamenti; log sempre accesi di default in questa fase, con avviso fisso e consenso esplicito da rivedere per la versione vera. Alternative scartate: pagina `/app/` separata (due copie da mantenere). Da rivedere se: arrivano i primi utenti esterni (consenso ai log, account dedicato).
- Decisione: il tipo di attività resta per ora un'etichetta; i valori di partenza veri dopo le prove. Il codice a 8 caratteri e le sessioni con scadenza lato camera si fanno con l'account dedicato.

**File consegnati/modificati:** docs/pub.js (nuovo), docs/dev.js, docs/dashboard.html (r49), docs/camera.html (r50), docs/dashboard/18-pubblica.js (nuovo), 14-viste.js, 10-ingresso.js, 15-router-rec.js, 07-trasferimento.js, 14a-viste-camere.js; docs/camera/17-pubblica.js (nuovo), 02-registro.js, 03-identita.js, 07-fotocamera.js, 08-registrazione.js, 12-stato.js, 16-interfaccia.js; docs/xfer.js; tests/cases/16, 31, 32, 33; docs/COMPETITOR-E-NOTE-DISTINTIVE.md; documento di sessione.

**Impatto su Vision/Pipeline:** Step 11 aggiornato (stato e nota del 26 novembre).

---

### [2026-11-25 09:10] Competitor: pagine ufficiali lette (bozza 2)

**Riepilogo:** Dagli screenshot inviati dall'utente ho completato le schede di Shot.video, Camerama e Blackmagic Camera nel documento sui competitor.

**Cosa è stato fatto:** aggiornato `docs/COMPETITOR-E-NOTE-DISTINTIVE.md` alla versione 2: piani di Shot.video (Free, Creator 19 $, Pro 39 $, Studio 79 $ al mese con crediti), posizionamento diverso dal nostro (file montato dall'IA nel cloud contro clip originali in cartella per Resolve), nuove righe di confronto (telefoni in reti diverse, Apple Watch, clip originali, montaggio IA) e nuove note distintive. Prossimo passo: provare Shot.video, Blackmagic Camera e Unison a mano.

**File consegnati/modificati:** docs/COMPETITOR-E-NOTE-DISTINTIVE.md, documento-sessione-video-system-gdc-studio.md

---

### [2026-11-24 22:10] Ricerca sui competitor: bozza del documento

**Riepilogo:** Ricerca approfondita sui prodotti simili e prima bozza di `docs/COMPETITOR-E-NOTE-DISTINTIVE.md` con tabelle, note distintive, punti deboli e cosa resta da verificare.

**Cosa è stato fatto:**
- Recuperata la ricerca rapida di una sessione precedente (non era mai stata messa in un file) e rifatta con più fonti: app native (Blackmagic Camera 2.0/3.0, Final Cut Camera + Live Multicam, Unison, MultiCameraSync, SYNCAM, 1Take Pro, Camerama), web app (Shot.video, SplitCam, Use My Phone, Playout.video), dirette e registrazione remota (Switcher Studio, Mevo, Canon Live Switcher, Riverside, Zencastr, StreamYard, Descript).
- Non verificato: pagine ufficiali di Shot.video e Camerama (host non raggiungibili dalla sessione), prezzi regolari di Shot.video, export verso Resolve, mix iPhone/Android in Blackmagic Camera.

**Decisioni prese:** nessuna; la frase distintiva si sceglie dopo le prove a mano dei concorrenti.

**File consegnati/modificati:** docs/COMPETITOR-E-NOTE-DISTINTIVE.md (nuovo), documento-sessione-video-system-gdc-studio.md

**Impatto su Vision/Pipeline:** Step 12 passato a "in corso".

---

### [2026-11-24 20:30] Prima prova con 4 dispositivi e PC come regia: barre doppie, iPad vecchio, cornice nera, Calamita (camera r44, dashboard r43)

**Riepilogo:** Con PC come regia e tre camere funzionanti (iPhone 15, iPhone XR, iPad) i trasferimenti arrivano a 20–32 Mbps; trovate e corrette le barre duplicate, aggiunti avviso per browser vecchi, ridisegno del riquadro anteprima su iOS e la Calamita nella vista Personalizzata; aggiunto il nuovo Step 12 (competitor).

**Cosa è stato fatto:**
- **Calamita** (dashboard r42): nella vista Personalizzata, spostando o ridimensionando una scheda le altre si scostano a catena con transizione fluida (CSS, senza libreria); parte spenta, ricordata sul dispositivo.
- **Bug: barre di trasferimento con più camere del reale.** Sintomo: nella home le barre sembravano più delle camere. Causa: una barra per ogni tentativo e la regia chiedeva due volte la stessa clip (iPhone XR: primo tentativo fallito con "canale chiuso" dopo l'invio, secondo riuscito; iPhone 15: primo riuscito, secondo "registrazione non trovata" perché già cancellata). Il perché della doppia richiesta non è accertato (i log della regia del PC non arrivano). Fix: una barra per clip e richieste doppie ignorate (dashboard r43); da verificare.
- **Bug: iPad Air vecchio non funziona.** Sintomo: pagina con solo "Camera / non collegata". Causa: non accertata, nessun log arrivato; probabilmente il browser non supporta qualcosa. Fix: controllo all'avvio con avviso "Browser non supportato" e, se la pagina non parte, pannello con l'errore e lo user agent (camera r43); da verificare sul dispositivo.
- **Bug: cornice nera nell'anteprima dell'iPhone 15 dopo l'uscita da Safari.** Sintomo: immagine piccola centrata in un riquadro nero (dallo screenshot circa il 56% del riquadro). Causa probabile: il livello video iOS resta della misura vecchia dopo il ritorno in primo piano (i log danno il riquadro corretto). Fix: spegnere e riaccendere il video dopo ogni ritorno/cambio dimensioni (camera r44); da verificare.
- Trasferimento automatico: parte 0,2 s dopo lo STOP sulle riprese normali; il time-lapse resta da provare.
- Chiusura sessione: tutte le camere avvisate correttamente.

**Decisioni prese:**
- Contesto: richiesta dell'utente di un documento sui competitor. Decisione: inserito come Step 12 in pipeline, da fare prima di prezzi e lancio pubblico.

**File consegnati/modificati:** docs/dashboard.html, docs/dashboard/14a-viste-camere.js, docs/dashboard/07-trasferimento.js, docs/camera.html, docs/camera/12-stato.js, tests/cases/16-viste.mjs, documento-sessione-video-system-gdc-studio.md

**Impatto su Vision/Pipeline:** aggiunto Step 12.

---

### [2026-11-22 18:50] Cartella, audio interrotto, blocco schermo e riprese automatiche: cause trovate e correzioni (camera r41, dashboard r41)

**Riepilogo:** Le prove su wifi con PC come regia hanno chiarito perché i trasferimenti si fermavano (permesso della cartella dopo la riapertura della pagina) e perché la cattura si interrompe su iOS (schermo bloccato, AirPods che passano da un dispositivo all'altro); la camera ora salva la clip e riprende da sola in un nuovo file; spostato "Nuova sessione" in home; serie automatica 411/411.

**Cosa è stato fatto:**
- **Bug: trasferimenti che non partivano e barre di avanzamento assenti**
  - **Sintomo:** dopo la riapertura della regia (Edge sul PC) nessun trasferimento partiva, né automatico né manuale, e nessun messaggio spiegava perché; in home non comparivano barre (comparivano solo durante un trasferimento, quindi mancavano).
  - **Causa:** accertata dai log dopo la diagnostica: la richiesta di permesso sulla cartella ricordata restava appesa (nessun errore, nessun log) finché la cartella non veniva riselezionata con "Cambia cartella".
  - **Fix applicato:** controllo cartella con scadenza (6 s per il permesso, 15 s per la scrittura) e messaggio che spiega il rimedio ("Cambia cartella" e scegliere di nuovo la stessa, una volta dopo ogni riapertura); stato "Controllo della cartella in corso" nel riquadro; registrazione di ogni clic sui pulsanti di trasferimento con lo stato della cartella. Verificato sul campo: con la cartella riselezionata i trasferimenti sono ripartiti.
- **Home (dashboard r38–r41):** riquadro "Trasferimenti" con barre per tutte le camere; riquadro "File dei video · tutte le camere" con destinazione e opzioni; pulsante "Nuova sessione" in home (non più nella finestra "Aggiungi dispositivo") e finestra con il QR nuovo che si apre da sola dopo la creazione; "Misura memoria" della dashboard resta solo su iPad/iPhone (su PC rallentava Edge fino a bloccarlo).
- **Camera r38–r39:** fino a 40 clip per camera in regia, nome della sessione su ogni clip, avvisi sulle clip non trasferite; diagnosi completa quando l'audio termina da solo (visibilità, anteprime, età della camera, dispositivi audio, `audioSession`) e opzione `?as=1` per la sessione audio "play-and-record".
- **Bug: cattura interrotta durante il REC su iOS**
  - **Sintomo:** "traccia audio terminata" (3 volte) e, il 22/11 alle 18:02, video e audio silenziati su iPhone e iPad nello stesso istante, con ripresa senza più dati.
  - **Causa:** accertata per due casi: (a) **schermo bloccato** sull'iPhone (video silenziato, pagina nascosta, 18:31); (b) **AirPods che passano da un dispositivo Apple all'altro** (compaiono sull'iPad 7 s dopo l'interruzione): iOS interrompe la cattura di entrambi. Collegare le cuffie durante un REC da solo non interrompe nulla. Le tre interruzioni "senza cuffie" restano non confermate, probabilmente blocco schermo.
  - **Fix applicato (camera r40):** la clip viene salvata e, se la regia aveva chiesto il REC, la ripresa continua da sola in un nuovo file appena la camera torna disponibile (fino a 90 s); con STOP dalla regia non riparte. Verificato sul campo: dopo lo sblocco la ripresa è ripartita in 2 s. Il tempo di blocco resta senza immagini (limite di iOS). Consiglio operativo: schermo sempre acceso e Bluetooth spento sui telefoni-camera.
- **Camera r41:** il riquadro dell'anteprima locale segue la proporzione vera del video (la cornice nera comparsa dopo lo sblocco dell'iPhone era dovuta a bande laterali del riquadro con altezza massima); non riprodotta in simulazione con iOS, da riconfermare dall'utente; il log scrive dimensioni e motivo di ogni adattamento.
- **Esiti delle prove (da log e dalla cartella):** REC avviato durante i trasferimenti più volte, due camere in parallelo, tutti i trasferimenti riusciti e verificati (8–59 Mbps), senza interruzioni; la cartella contiene 13 file dall'iPhone e 12 dall'iPad, nessun doppione `_2`; regia in secondo piano per due periodi di 9 s senza problemi (prova R lunga non ancora fatta); spazio dell'iPad come camera misurato a 3686 MB (90% del tetto di prova di 4096 MB: il limite vero è almeno 4 GB).
- **Sessioni:** avviso di chiusura sessione ricevuto sul campo alle 11:57 e 17:28; le camere rientrano con il QR nuovo e il registro avvisa delle clip non trasferite.
- Test nuovi 28–30 (clic su Trasferisci tutte, cartella che non risponde e memoria solo iPad, diagnosi audio) e test 17, 15, 23 aggiornati; piano di test con prova S (audio) e R (regia in secondo piano).

**Decisioni prese:**
- Contesto: cosa fare quando iOS interrompe la cattura durante una ripresa. Decisione: salvare la clip e riprendere da soli in un nuovo file; non è possibile evitare il buco. Alternative scartate: lasciare la camera in attesa (si perde il resto della ripresa) o scollegarla. Da rivedere se: servono clip senza buchi (soluzione solo operativa: schermo acceso, Bluetooth spento).
- Contesto: misura della memoria. Decisione: la misura della dashboard serve solo su iPad/iPhone. Da rivedere se: si vuole misurare un computer con `&mem=1`.

**File consegnati/modificati:** `docs/camera.html` (camera r41), `docs/dashboard.html` (dashboard r41), `docs/camera/03-identita.js`, `07-fotocamera.js`, `08-registrazione.js`, `09-timelapse.js`, `12-stato.js`, `13-anteprima.js`, `15-comandi.js`, `16-interfaccia.js`, `02-registro.js`; `docs/dashboard/05-trasporto.js`, `06-destinazione.js`, `07-trasferimento.js`, `08-binding-stato.js`, `10-ingresso.js`, `14-viste.js`, `14a-viste-camere.js`, `15-router-rec.js`; test 15, 17, 23, 26–30; `piano-test-interno.md`; `documento-sessione-…md`. Commit sul ramo `claude/friendly-feynman-0cmnp3`.

**Impatto su Vision/Pipeline:** Step 4 (note aggiornate). Step 6 già aggiornato nella versione 58. Nessun cambio di Vision.

---

### [2026-11-22 16:20] Prove con PC come regia e wifi vero: correzioni a REC, sessioni, file e log (camera r38, dashboard r39)

**Riepilogo:** Con PC (Edge) come regia, iPad e iPhone come camere su wifi vero, le prove hanno mostrato 24–35 Mbps e il trasferimento automatico funzionante; trovati e corretti il contatore REC che non spariva, una registrazione bloccata dopo l'interruzione del microfono, camere segnate offline per errore e la gestione di "Nuova sessione"; aggiunti log di visibilità, impostazioni dei file dalla home, barre di avanzamento in home e informazioni sulle clip per sessione. Serie automatica: 383/383.

**Cosa è stato fatto:**
- **Bug: badge REC sull'anteprima non spariva dopo lo STOP (camera r34)**
  - **Sintomo:** sul telefono il contatore rosso restava con il tempo della ripresa precedente e si azzerava solo alla ripresa successiva.
  - **Causa:** lo stile `.stRec { display: flex }` annullava l'attributo `hidden`; il test 17 controllava l'attributo e non lo stile reale, quindi non lo vedeva.
  - **Fix applicato:** `.stRec[hidden] { display: none }`; il test 17 ora controlla lo stile calcolato. Verificato in simulazione; da riconfermare sul telefono dall'utente (non ancora detto esplicitamente).
- **Log nuovi (camera r35 / dashboard r35):** visibilità nascosta/di nuovo visibile con durata, focus, congelamento della pagina, timer in ritardo (con stato e durata in secondo piano), e nel messaggio "camera offline" lo stato della regia (visibile o nascosta, focus, rete, collegamento). Prova R aggiunta al piano (regia in secondo piano su Edge). Dai log reali: la regia sul PC ha avuto blocchi di 7–60 s anche in primo piano; l'iPhone ha avuto "timer in ritardo" di oltre 20 minuti in secondo piano.
- **Bug: camera registrante bloccata dopo l'interruzione dell'audio (camera r36)**
  - **Sintomo:** su iPhone, a 4–8 s dall'inizio del REC la traccia audio è terminata; il registratore non ha più consegnato dati (0 pezzi, 0 MB), non ha confermato lo stop e la camera è rimasta "in REC" oltre 5 minuti, mentre la regia la vedeva ferma; clip persa e nessun REC successivo possibile.
  - **Causa:** il MediaRecorder di Safari si blocca quando una traccia termina (probabili AirPods o cambio audio); mancava ogni controllo su stop non confermato e su assenza di dati. Causa precisa dell'interruzione audio non accertata.
  - **Fix applicato:** se il microfono termina durante il REC, la ripresa viene fermata e salvata con messaggio chiaro; se lo stop non è confermato in 4 s la registrazione viene chiusa a mano; se per 10 s non arrivano dati la ripresa viene fermata; al REC successivo, se il microfono era finito, la camera si riapre. Verificato in simulazione (test 23); da provare su iPhone con AirPods.
- **Bug: camere segnate offline per errore quando la regia si ferma (dashboard r36)**
  - **Sintomo:** la regia sul PC si è fermata per 12,8 s e ha segnato offline iPhone e iPad.
  - **Causa:** il controllo "nessuno stato da 8 s" contava anche il tempo in cui la pagina della regia era ferma.
  - **Fix applicato:** il tempo di blocco non conta contro le camere, con riga nel registro. Verificato in simulazione (test 24) e visto in uso reale più volte.
- **Altro (r36):** l'iPad si presentava come "Telefono · MacIntel"; ora la camera si riconosce come iPad/iPadOS (il tipo già salvato resta "Telefono" finché non si reimposta).
- **Impostazioni dei file dalla home (dashboard r36):** destinazione dei file (cartella del computer o dispositivo), scegli/verifica cartella, "Tieni i file", "Elimina dal telefono", automatico, anteprima durante i trasferimenti e "Trasferisci tutte le clip pronte di tutte le camere" sono ora anche in home. Erano già un'impostazione unica per tutte le camere, ma visibile solo dentro ogni camera. Una destinazione diversa per ogni telefono non esiste ancora.
- **Nuova sessione e camere senza regia (camera r37 / dashboard r37):** prima di cambiare canale la regia manda alle camere un avviso firmato (`session_end`); la camera ferma e salva l'eventuale ripresa, si scollega, mostra "inquadra il QR valido della nuova sessione". Una camera spenta in quel momento mostra dopo 90 s "Nessuna regia collegata" con pulsante di scollegamento (non si scollega da sola: una regia chiusa a lungo non deve far perdere il collegamento né fermare una ripresa). Provato su dispositivi reali alle 11:57: avviso ricevuto da entrambe le camere, rientro con QR nuovo riuscito. Il primo cambio (11:52) non aveva raggiunto camere ferme in secondo piano con pagine r36.
- **Barre di avanzamento in home (dashboard r38):** riquadro "Trasferimenti" con camera, file, barra, percentuale, MB, velocità e tempo residuo; resta 90 s dopo la fine.
- **Clip e sessioni (camera r38 / dashboard r39):** fino a 40 clip per camera in regia (prima 8) con indicazione "altre N"; ogni clip porta il nome della sessione in cui è stata registrata (le clip già presenti sui telefoni non lo hanno); "da “nome”" o "da una sessione precedente" nelle liste; avviso nel registro quando una camera rientra con clip non trasferite (una volta al minuto per camera) e riga di avviso in home sulle clip di sessioni precedenti.
- **Dai log delle prove su wifi:** 24–35 Mbps; trasferimento automatico con eliminazione riuscito; clip di sessioni precedenti recuperate automaticamente al rientro.
- **Problemi aperti dai log:**
  - **Bug: trasferimento rallentato da una ripresa avviata durante l'invio.** Sintomo: clip da 16 MB in 71 s con circa 12 interruzioni ("canale chiuso prima della fine", "sostituito o interrotto") e riprese. Causa: non accertata; ipotesi di regia e telefono che ritentano insieme, ognuno sostituendo l'invio dell'altro, sotto carico del telefono. Fix applicato: nessuno (nessun dato perso, CRC ok). Serve prova mirata con log dettagliati.
  - **Possibile file doppio:** sull'iPad un invio completo a 16,8 MB è stato dichiarato interrotto e ripetuto, producendo `..._2.mp4`; da verificare nella cartella se esiste anche il file senza `_2`.
  - **4K:** 43,4 MB in 10 s (circa 260 MB/min a 40 Mbps); stima spazio sui telefoni con il limite prudente di 700 MB ("circa 4 minuti") finché non si misura.
  - Caldo del telefono dopo trasferimenti lunghi (riferito dall'utente, non misurabile da Safari); interruzioni nel trasferimento 4K dovute al cambio di pagina fatto dall'utente su Safari (il recupero ha funzionato).
- **Spiegazioni date (nessun codice):** differenze tra Safari su iPhone e Edge sul PC per le pagine in secondo piano (consigli: finestra dedicata o app installata, non ridotta a icona, escludere il sito dalle schede in sospensione); recupero dei video rimasti sul telefono dopo una nuova sessione (restano sul telefono, si recuperano rientrando con il QR nuovo); storico di sessioni e account da progettare nella webapp con il cloud, non nella dashboard di prova.

**Decisioni prese:**
- Contesto: cosa fare di camere non più comandate da nessuna regia. Decisione: avviso esplicito di chiusura alla nuova sessione, e per le camere perse solo un avviso dopo 90 s con scollegamento a scelta dell'utente. Alternative scartate: scollegare da sole dopo un tempo fisso (una regia chiusa per qualche minuto farebbe perdere il collegamento). Da rivedere se: gli utenti lasciano camere orfane accese; l'utente preferisce lo scollegamento automatico dopo N minuti.
- Contesto: storico di sessioni per recuperare i video. Decisione: nel sistema attuale (senza account) non serve; i video sono sul telefono. Si migliorano elenco clip e avvisi; lo storico vero va nella webapp con il cloud. Da rivedere se: si decide il cloud a pagamento.
- Contesto: interfaccia complessa. Decisione: la dashboard attuale resta un banco di prova (Avanzata con tutto); il flusso della webapp si disegna a parte dopo le prove su wifi e più telefoni. Alternative scartate: rifinire ora la dashboard.
- Una destinazione dei file diversa per ogni telefono è rimandata alle prove con più telefoni (richiede cartelle separate per camera).

**File consegnati/modificati:** `docs/camera.html` (camera r38), `docs/dashboard.html` (dashboard r39), `docs/camera/03-identita.js`, `07-fotocamera.js`, `08-registrazione.js`, `09-timelapse.js`, `12-stato.js`, `15-comandi.js`, `16-interfaccia.js`, `02-registro.js`; `docs/dashboard/02-registro.js`, `05-trasporto.js`, `07-trasferimento.js`, `08-binding-stato.js`, `10-ingresso.js`, `14-viste.js`, `15-router-rec.js`; test nuovi 20–27 (contatore REC, controllo pagina, destinazione globale, registrazione bloccata, regia ferma, sessione chiusa, barre in home, clip e sessioni) e test 17 corretto; `piano-test-interno.md` (versioni, prova R, aggiunte alla prova P). Commit sul ramo `claude/friendly-feynman-0cmnp3`.

**Impatto su Vision/Pipeline:** Step 6 aggiornato (prove su wifi vero, esiti, caso aperto). Nessun cambio di Vision.

---

### [2026-11-21 16:10] Prime prove con iPad e iPhone 15: esiti, due difetti corretti, peso reale dei video

**Riepilogo:** Prime prove su dispositivi veri (iPad come regia, iPhone 15 come camera e hotspot): collegamento, REC/STOP, zoom, torcia, nome sessione, trasferimento e anteprima funzionano; trovati e corretti due difetti (chiavi di firma perse alla riapertura del link, nome camera non seguito dalla regia); misurato il peso reale dei video (137 MB/min).

**Cosa è stato fatto:**
- L'utente ha eseguito le prove (da lui dichiarate fatte) con iPad su hotspot del telefono; le ho controllate nei log (`gdc_dev_logs`, progetto GDC-project 2). Link da sviluppatore della dashboard consegnato in chat (canale nuovo).
- **Bug: chiavi di firma perse riaprendo il link della dashboard**
  - **Sintomo:** dopo che la pagina della dashboard su iPad veniva scaricata dal sistema (secondo piano) e si riapriva, la camera rifiutava tutti i comandi ("firma non valida") e la regia scriveva "NON RIUSCITO"; l'anteprima locale sul telefono restava visibile.
  - **Causa:** riaprire il link da sviluppatore (che non contiene le chiavi) sostituiva la coppia di chiavi già creata dalla regia con una nuova; le camere già collegate avevano ancora la vecchia chiave pubblica.
  - **Fix applicato:** `Pair.fromHash` in `rt.js` tiene le chiavi se il link ha lo stesso canale e nessuna chiave (un link con la sola parte pubblica, quello della camera, non dà mai la privata); un canale diverso crea chiavi nuove. Camera r33 e dashboard r33. Prova nuova `18-link-riaperto`. Verificato in simulazione e confermato dall'utente (nuova sessione e rientro con il QR riusciti).
- **Bug: nome della camera cambiato sul telefono non aggiornato dalla regia**
  - **Sintomo:** il nome restava quello vecchio fino a una nuova sessione.
  - **Causa:** la regia leggeva il nome solo alla prima comparsa della camera.
  - **Fix applicato:** la regia segue il nome quando cambia sul telefono; se è la regia a rinominare, non lo rimette indietro prima che il telefono lo applichi (campi `renamed`/`rep` nel record della camera). Dashboard r34, prova nuova `19-nome-live` (7 controlli). Serie completa 322/322.
- **Dai log (esiti reali):** REC di 45 s riuscito (102,7 MB, 0 errori di scrittura); zoom da 1× a oltre 4× senza errori; torcia funzionante (dichiarato dall'utente); permessi REC dal telefono applicati; orologio del telefono avanti di 100–124 ms (nomi dei file corretti). Trasferimento verso l'iPad riuscito e verificato (CRC) dopo due interruzioni con ripresa corretta; velocità medie 3–4 Mbps con picchi 10–13 Mbps, percorso srflx/srflx (con l'hotspot i due dispositivi passano dalla rete dell'operatore: non rappresentativo di un wifi vero).
- **Peso reale dei video:** 137 MB/min a 1080p e 20 Mbps (era stimato 100). Modello costi aggiornato (`docs/costi/ipotesi.json`, `RISULTATI.md`, `docs/COSTI-E-PRICING.md`): evento da 3 camere per 1 ora = 24,7 GB; costo cloud circa 4–8% dell'incasso netto; 1 TB tenuto con circa 43 iscritti Pro.
- Segnalazioni non risolte: "traccia audio terminata (camera interrotta?)" alle 15:48 (AirPods presenti nei dispositivi: forse microfono scollegato); la camera risulta offline a tratti (10–28 s) quando le pagine vanno in secondo piano su iOS; dopo "Nuova sessione" il primo tentativo di collegamento era scaduto (TIMED_OUT) e la prima volta la camera non risultava visibile alla regia: causa non accertata (la regia era in secondo piano), poi funzionato.

**Decisioni prese:**
- Contesto: la regia su iPad perde il collegamento in secondo piano e va riaperta con lo stesso link.
- Decisione: riaprire il link da sviluppatore non deve mai cancellare le chiavi esistenti; il nome della camera segue quello scelto sul telefono.
- Da rivedere se: si vuole un recupero automatico delle chiavi (sincronizzare le chiavi del canale tra regia e camera) invece di conservarle nel dispositivo.

**File consegnati/modificati:** `docs/rt.js`, `docs/dashboard/05-trasporto.js`, `14-viste.js`, `dashboard.html` (r34), `camera.html` (r33), `tests/cases/18-link-riaperto.mjs`, `19-nome-live.mjs`, `docs/costi/*`, `docs/COSTI-E-PRICING.md`.

**Impatto su Vision/Pipeline:** Pipeline: verificati su dispositivi veri REC/STOP/zoom/torcia da regia, nuova sessione, trasferimento con ripresa su iPhone 15; da fare ancora con wifi vero, più camere e disco su computer.

---

### [2026-11-19 23:21] Cloud, costi e pricing: modello di calcolo

**Riepilogo:** Spiegato il cloud (cosa comporta, costi, sicurezza, gestione), costruito un modello di costi e pricing a consumo con ipotesi e script di calcolo nel repo (`docs/COSTI-E-PRICING.md`), e fissata la direzione: cloud solo nei piani a pagamento, spazio a consumo, budget cloud al 10% dell'incasso.

**Cosa è stato fatto:**
- Spiegazione per principianti del cloud: caricamento in sottofondo, vantaggi (backup, montatore a distanza, niente limite di memoria dell'iPad, condivisione) e costi (salita di rete, server e account).
- Prezzi letti il 2026-11-19: Cloudflare R2 circa 0,015 $/GB-mese, scaricamento gratis, scritture 4,50 $ per milione; Backblaze B2 6,95 $/TB-mese, scaricamento gratis fino a 3 volte lo spazio, scritture gratis; Supabase Pro 25 $/mese con quote incluse e 0,09 $/GB oltre. I prezzi sono **a consumo** per B2 e R2 (non abbonamenti); Supabase ha un abbonamento fisso più eccedenze.
- Modello (con ipotesi: 18 GB a evento da 3 camere per 1 ora, Pro con 4 eventi al mese, conservazione 7 giorni): costo dello spazio circa 0,15–0,37 centesimi per GB caricato; cloud circa 2–6% dell'incasso netto; circa 60 iscritti Pro per arrivare a 1 TB tenuto; costi fissi circa 61 €/mese; 7–15 abbonati (a seconda di 12 € o 6 €) o 12–22 pass al mese per coprire i fissi.
- Creati `docs/COSTI-E-PRICING.md` (documento vivo), `docs/costi/ipotesi.json` (ipotesi con stato "stima"/"verificato"), `docs/costi/calcola.mjs` (genera `docs/costi/RISULTATI.md`).

**Decisioni prese:**
- Contesto: l'utente vuole capire se il cloud è sostenibile per una startup e come scala.
- Decisione: nessuno spazio comprato in anticipo, conto a consumo (B2 o R2); cloud solo nei piani a pagamento con conservazione di 4 o 7 giorni e tetto di utilizzo equo per cliente (circa 120–250 GB caricati al mese, da calibrare); budget cloud non oltre il 10% dell'incasso netto; caricamento a blocchi grandi (8–10 MB) per non pagare le scritture; mai chiavi del cloud nella pagina (servizio che dà permessi temporanei, legato agli account). Il flusso di base resta gratis.
- Alternative scartate: spazio incluso senza tetto; scritture a pezzi da 60 kB (costerebbero più dello spazio); per ora Supabase Storage (più caro per GB oltre la quota).
- Da rivedere se: la prova C dà un peso diverso dei video; i clienti caricano molto più del previsto; cambiano i prezzi dei provider.
- Aperti: primo pagante, prezzi, limite di connessioni in tempo reale per piano (da verificare, probabile collo di bottiglia prima dello spazio), commissioni e IVA con un commercialista, upload reale dei posti di ripresa, prezzi dei concorrenti.
- Rimandato (molto più avanti): una dashboard per l'utente con costi, GB, utenti, incassi e avvisi.

**File consegnati/modificati:** `docs/COSTI-E-PRICING.md`, `docs/costi/ipotesi.json`, `docs/costi/calcola.mjs`, `docs/costi/RISULTATI.md`.

**Impatto su Vision/Pipeline:** nessuno sul codice. Il cloud resta 💤 "più avanti" nella Pipeline.

---

### [2026-11-18 22:14] Piano di test aggiornato e chiarimento sui link di collegamento

**Riepilogo:** Piano di test interno rivisto (camera r32, dashboard r32, nuove prove P e Q) e consegnato anche in chat; chiarito all'utente che i link sono due ma se ne gestisce uno solo.

**Cosa è stato fatto:**
- Serie completa di prove automatiche: 306/306 (camera r32, dashboard r32).
- `piano-test-interno.md` riscritto in testa: versioni r32, ordine consigliato (A, P, O, B, C; poi N, Q, D, E), prova A con la finestra "Aggiungi camera", nuova **P** (nome sessione e Nuova sessione), nuova **Q** (anteprima sulla pagina camera), **M** con la finestra Aggiungi. Testo consegnato per intero in chat.
- Domanda dell'utente sui link: verificato nel codice (`Pair.link` in `rt.js`). Il **link della dashboard** contiene canale e chiave privata (serve per aprire la regia su un altro dispositivo); il **link della camera** contiene canale e chiave pubblica ed è quello nel QR, generato dalla dashboard. Il QR non cambia a ogni telefono né a ogni apertura: cambia solo con "Nuova sessione" (nuovo canale) o scollegando la regia. Se non si può inquadrare il QR c'è "Copia link" nella finestra Aggiungi camera (la conferma Accetta/Rifiuta resta il filtro).
- Limiti dichiarati: il primo avvio della regia passa ancora dal link da sviluppatore; il codice a 8 caratteri non c'è (serve il nuovo account Supabase).

**File consegnati/modificati:** `piano-test-interno.md`.

---

### [2026-11-18 21:30] Viste delle camere nella regia e anteprima nella pagina camera

**Riepilogo:** Costruite nella dashboard le viste Automatico, Scorrimento e Personalizzato (Pro in prova) con finestra "Aggiungi camera", e nella pagina camera l'anteprima a tutto campo con REC, tempo e zoom; 300+ controlli automatici superati (serie completa da riconfermare).

**Cosa è stato fatto:**
- Chiarimento con l'utente: non si costruisce un sito separato; la dashboard attuale e la pagina camera sono la base della webapp pubblica. Mantenuta la divisione **Base / Avanzata**: Base più simile alla webapp (come nel mockup), Avanzata grezza con tutti i settaggi; **log sempre attivi** in entrambe.
- Dashboard r32 (nuovo modulo `14a-viste-camere.js`): barra delle viste in Base e Avanzata; Automatico (griglia, compatta oltre 4 camere), Scorrimento (una camera alla volta, ↔ o ↕, tessere numerate con pallino e "x di N"), Personalizzato (spostare dalla testata, ridimensionare dall'angolo, posizione salvata sul dispositivo, Ripristina disposizione). Su telefono in verticale si parte da Scorrimento. Finestra "Aggiungi camera" (QR, nome sessione, richieste di ingresso, Esc/Chiudi) al posto del pannello inline; la finestra resta aperta se la home si ridisegna.
- Interruttore **Funzioni Pro (prova)** solo in Base (in Avanzata Personalizzato è già sbloccato). Nessun pagamento, profilo o cloud.
- Camera r32: anteprima locale a tutto campo con griglia, badge REC con tempo, zoom e "Anteprima in diretta · qualità".
- Prove: nuove `16-viste` (25 controlli) e `17-anteprima-camera` (6); adattate 06 e 15 (aprono la finestra Aggiungi). Piano di test: nuova sezione **O** (viste). Documenti ARCHITETTURA e PIPELINE aggiornati.
- Mockup dell'uso pubblico rifatto per telefono, iPad e PC con schede 3 e 10 camere (vedi voce precedente).

**Decisioni prese:**
- Contesto: vista Pro da provare senza sistema di pagamento.
- Decisione: un interruttore "Funzioni Pro (prova)" solo in Base sblocca Personalizzato; nessun cloud né profilo per ora.
- Alternative scartate: sito pubblico separato dalla dashboard (la dashboard attuale è la base); sostituire la Avanzata con il nuovo layout (si perderebbero pannelli e prove).
- Da rivedere se: i test su telefoni/iPad mostrano trascinamento scomodo o anteprime troppo piccole con tante camere.

**File consegnati/modificati:** `docs/dashboard/14a-viste-camere.js` (nuovo), `14-viste.js`, `10-ingresso.js`, `dashboard.html` (r32), `docs/camera.html` e `camera/12-stato.js` (r32), `tests/cases/16-viste.mjs`, `17-anteprima-camera.mjs` (nuovi), `06`, `15`, `piano-test-interno.md`, `docs/ARCHITETTURA.md`, `docs/PIPELINE.md`.

**Impatto su Vision/Pipeline:** Step 11 e Pipeline: viste e anteprima camera in "in corso" (verificate in simulazione, da provare sui dispositivi veri).

---

### [2026-11-18 19:50] Nome della sessione, nuova sessione e idee sul pricing

**Riepilogo:** La regia ha ora il nome della sessione e "Nuova sessione" (nuovo QR, nuove chiavi, elenco camere vuoto, dashboard r32, 272/272 prove); impostata inoltre la direzione sul pricing (abbonamento Pro e one shot a ore).

**Cosa è stato fatto:**
- Domanda dell'utente: la logica "QR nuovo a ogni sessione" esiste? Verificato: esisteva solo `Pair.newChannel()` e il pulsante `#newCh` in Avanzata (canale nuovo a mano); nessun concetto di sessione, scadenza o nome.
- Decisione dell'utente di aspettare prove e test per la parte grossa; costruiti solo nome sessione e "Nuova sessione" (lato regia, senza server).
- Implementato in `dashboard/10-ingresso.js` (oggetto `Session`): nome nel pannello "Aggiungi un telefono" e in intestazione (senza caratteri di markup, max 60); "Nuova sessione" con avviso (prompt) crea nuovo canale, azzera chiavi (rifatte al riavvio), elenco camere e rifiuti; annullando non cambia nulla. Il nome non è ancora mandato ai telefoni, non c'è scadenza.
- Nuova prova `tests/cases/15-sessione.mjs` (11 controlli); serie completa 272/272. Documenti aggiornati (ARCHITETTURA, PIPELINE).

**Decisioni prese:**
- Contesto: pensare al pricing in anticipo.
- Decisione: due strade insieme. **Abbonamento mensile Pro** (richiede account) e **one shot a ore** (pass a blocchi di ore, per esempio 4/12/24, senza account). Il pass parte da un'**attivazione esplicita** (da rivedere dopo i primi test). **Regola fissa:** mai perdere materiale per colpa del pagamento; alla scadenza la registrazione in corso e i trasferimenti continuano, si bloccano solo le funzioni Pro; i file restano sul telefono. La scadenza è un dato della sessione (ora di fine) separato da come è stata pagata.
- Alternative scartate: one shot a sessione/evento con N camere (preferito il conteggio a ore).
- Da rivedere se: i test o i primi clienti indicano un'altra unità di prezzo.
- Aperti, non decisi: chi è il primo pagante (locale/struttura o creator: dipende da test e clienti), i prezzi, quante camere gratis, cosa mettere nel Pro oltre a preset, vista Personalizzata, più camere, scadenza più lunga, cloud.

**File consegnati/modificati:** `docs/dashboard/10-ingresso.js`, `17-avvio.js`, `dashboard.html` (r32), `tests/cases/15-sessione.mjs`, `docs/ARCHITETTURA.md`, `docs/PIPELINE.md`.

**Impatto su Vision/Pipeline:** Step 11: nome della sessione e "Nuova sessione" fatti (in simulazione, non provati sui telefoni); aggiunta la nota sul pricing.

---

### [2026-11-18 15:26] Mockup rifatto per telefono, iPad e PC; viste con 3 e 10 camere

**Riepilogo:** Il mockup dell'uso pubblico è stato rifatto da zero con un disegno proprio per telefono, iPad e PC, con strumento "Aggiungi dispositivo", anteprima nella camera collegata e viste regia con 3 e 10 camere.

**Cosa è stato fatto:**
- Segnalazioni dell'utente sul primo rifacimento: layout telefono della regia sbagliati, pulsante "Aggiungi camera" non visibile (la barra era troppo stretta e lo schiacciava), layout PC e camera da ridisegnare, anteprima mancante nella camera collegata.
- Tela riorganizzata: Home in alto, due rami (Camera a sinistra, Regia a destra), ogni pagina su una riga con tre schermi (Telefono 390, iPad 1024, PC 1440). 42 schede generate da un unico generatore (non in repo, nella cartella di lavoro), controllate renderizzandole a dimensione reale (nessun testo tagliato).
- Camera: anteprima in diretta a tutto schermo con griglia nella schermata di ripresa, anteprima anche nella schermata di preparazione; su iPad/PC due colonne.
- Regia: barra a due righe (selettore viste, Aggiungi camera, STOP/REC tutte), riquadro tratteggiato "Aggiungi dispositivo". Il pulsante apre una finestra sopra la sessione con QR, codice e richiesta "Camera 4 vuole entrare" (scheda 3.4a-2); il mockup è statico e non aggiunge davvero la camera.
- Nuove schede: sessione automatica con 10 camere (3.4a-3) e vista a scorrimento con 10 camere (3.4b-2), con tessere numerate sul telefono.

**Decisioni prese:**
- Contesto: serviva capire il comportamento della regia con molte camere.
- Decisione: mostrare l'aggiunta di un dispositivo come finestra sopra la sessione; con 10 camere automatico = griglia compatta senza barra dello zoom (zoom da Dettagli), scorrimento = una camera grande più lista delle altre.
- Alternative scartate: far partire il pulsante verso la pagina "Nuova sessione" (confondeva il flusso).
- Da rivedere se: le anteprime con 10 camere risultano troppo piccole nei test reali.

**File consegnati/modificati:** mockup pubblicato (42 schede, canvas.json); nessun codice del prodotto toccato.

**Impatto su Vision/Pipeline:** nessuno. Restano aperti i valori di partenza dei preset (Sport: REC dal telefono e file sui telefoni? serve "Creator / studio"?) e la vista Personalizzata Pro con 10 camere (non disegnata).

---

### [2026-11-18 14:21] Viste delle camere nella regia (mockup)

**Riepilogo:** Aggiunte al mockup tre viste delle camere nella regia (Automatico, Scorrimento, Personalizzato Pro) con le scelte sui valori di partenza.

**Cosa è stato fatto:** nel mockup il selettore di vista in alto accanto a REC tutte; schede 8a (automatico), 8b (scorrimento, una camera in primo piano e fila laterale), 8c (personalizzato: camere libere da spostare e ridimensionare).

**Decisioni prese:**
- Contesto: la regia deve mostrare più camere su schermi di dimensioni diverse.
- Decisione: tre viste. **Automatico** (tutte visibili, si adattano allo schermo; predefinita su iPad e computer), **Scorrimento** (una camera in primo piano, le altre si scorrono su/giù o destra/sinistra; predefinita su telefono in verticale, con scorrimento orizzontale), **Personalizzato** (piano Pro: spostare e ridimensionare, disposizione salvata).
- Alternative scartate: nessuna.
- Da rivedere se: i primi test mostrano che con molte camere l'automatico è illeggibile.

**File consegnati/modificati:** mockup (Regia-Sessione, Regia-Vista-Scorrimento, Regia-Vista-Libera, canvas.json) pubblicato; nessun codice toccato.

**Impatto su Vision/Pipeline:** nessuno (da costruire dopo il flusso di base).

---

### [2026-11-18 14:05] Mockup del flusso pubblico aggiornato

**Riepilogo:** aggiunta al mockup la schermata facoltativa "Che cosa riprendi?" (tipo di attività, nome del locale, colore) tra la Home e il QR, in coerenza con le scelte del flusso "pronto all'uso".

**Cosa è stato fatto:** nuova scheda `Regia-Tipo.dc.html` (preset Generico, Sport, Go-kart ed escape room, Locali ed eventi, con una riga su ciò che ciascuno imposta; nome del locale; cinque colori; anteprima; nota "con il piano Pro preset e personalizzazione restano salvati"; pulsanti Continua e "Salta: parti subito"); la Home ora porta a questa scheda; le schede della regia sono rinumerate (da 6 a 9). Pubblicato sulla tela esistente: https://claude.ai/artifact/YEpShwhckdTS8tYVcoMpGe (la tela risulta visibile a chiunque abbia il link: contiene solo schermate generiche).

**Decisioni prese:** nessuna nuova; resta aperta la scelta dei valori di partenza dei preset (vedi nota in Step 11).

**Discrepanza di date da segnalare:** le voci dalla v30 in poi (da "2026-11-18 16:00" a "2026-11-19 11:00") hanno orari stimati e non letti dall'orologio di sistema, che segna ora 2026-11-18 14:05. Le voci non sono state riscritte; l'ordine cronologico delle sessioni è quello in cui compaiono. Dalle voci successive si usa l'orologio di sistema.

**File consegnati/modificati:** tela di mockup (Regia-Tipo.dc.html nuova, Home.dc.html, canvas.json); documento v50.

**Impatto su Vision/Pipeline:** Step 11: stato aggiornato da "da fare" a "in corso" con l'elenco di ciò che è fatto e di ciò che manca.

---

### [2026-11-19 11:00] Impostazione del flusso pubblico di base

**Riepilogo:** discussione e scelte sul flusso pubblico: "pronto all'uso" con personalizzazione leggera, profilo nel piano Pro, nuovo pubblico (content creator) in Vision.

**Decisioni prese:**
- Contesto: serviva decidere se partire da una profilazione iniziale o da un uso immediato. Decisione: **pronto all'uso**, senza registrazione; personalizzazione leggera salvata sul dispositivo della regia (tipo di attività con pochi preset, nome del locale, colore); la **profilazione** (preset, impostazioni e personalizzazione da non rifare ogni volta) rientra nel **piano Pro**, insieme a cloud e storico. Alternative scartate: profilo obbligatorio all'inizio (attrito prima della prima ripresa, e oggi non c'è un server per gli account). Da rivedere se: i primi utenti chiedono di ritrovare le impostazioni su altri dispositivi anche nel piano base.
- **Logo rimandato** (solo nome del locale e colore nella prima versione; il logo non passa dal QR e dal canale verso i telefoni).
- Preset iniziali proposti: Generico, Sport, Go-kart ed escape room, Locali ed eventi. Un preset sceglie colori e testi, impostazioni di partenza (per esempio "file sui telefoni", trasferimento automatico, permesso REC dal telefono) e le diciture ("Pista 1" al posto di "Camera 1").
- Nessun primo uso concreto esterno ancora: il primo test sarà interno, nello studio dell'autore, con la prospettiva dei content creator.

**Impatto su Vision/Pipeline:** Vision: aggiunto il pubblico dei content creator e il profilo nel piano Pro; Step 11: nota sull'impostazione del flusso.

**File consegnati/modificati:** documento v49.

---

### [2026-11-19 09:40] Clip vuote dopo una registrazione brevissima

**Riepilogo:** la suite ha mostrato che una registrazione fermata dopo una frazione di secondo lasciava una clip "pronta" senza dati (camera r31).

**Bug: clip "pronta" senza dati dopo una registrazione brevissima**

**Sintomo:** il trasferimento di quella clip falliva con "nessun dato nella registrazione".
**Causa:** con il formato mp4 il registratore consegna i dati solo dopo un po' (in Chromium allo stop, e se lo stop arriva subito non c'è nulla); la clip veniva comunque marcata pronta.
**Fix applicato:** se allo stop non c'è nessun dato la clip viene scartata e la camera scrive "Registrazione troppo breve: nessun dato salvato". Prova nuova nel gruppo 14; la prova della chiave ora aspetta una ripresa vera prima di trasferire. Verificato in simulazione.

**File consegnati/modificati:** docs/camera/08-registrazione.js, docs/camera.html (r31), tests/cases/13 e 14; documento v48.

---

### [2026-11-19 09:00] Permesso REC/STOP del telefono e modo di ripresa per camera

**Riepilogo:** la regia decide se ogni telefono può avviare e fermare la registrazione da solo (per camera o per tutte) e assegna a ogni camera un modo di ripresa (Video o Time-lapse); "REC tutte" rispetta il modo di ciascuna (camera r30, dashboard r31).

**Cosa è stato fatto:**
- Permesso: comando firmato `perm_cfg`; sul telefono compare un pulsante grande REC/STOP solo se il permesso è dato (default spento); spunta per camera nel dettaglio e spunta "tutte" nella home (vale anche per i telefoni nuovi); il valore voluto sta nel record della camera e viene riallineato se il telefono dice altro; il STOP della regia vale sempre; un intruso non può cambiarlo.
- Modo per camera: selettore "Modo" (Video / Time-lapse) nel dettaglio, modo mostrato nella scheda in home; "REC tutte", "STOP tutte" e i pulsanti REC/STOP di ogni camera avviano e fermano nel modo scelto; impostazioni del time-lapse ricordate per camera; STOP attivo anche per time-lapse in corso.
- Riordino: aggiunto il modulo `13-permessi-modi.js` (la regia ora ha 17 moduli, rinumerati).
- Prove: gruppo 14 (23 controlli): permesso per camera e per tutte, camera che entra dopo, riallineamento, intruso, REC dal telefono, STOP della regia, modi misti con video time-lapse prodotto.

**Decisioni prese:**
- Contesto: l'utente vuole poter scegliere sempre, per camera o per tutte. Decisione: scelta sempre disponibile dalla regia; default spento. Il ralenti è rimandato ("più avanti"): dal browser non esistono 120/240 fps, solo 60 dove il telefono li dà (iPhone XR solo a 720p, Pixel 8 Pro fino a 60, iPhone 15 da misurare).

**File consegnati/modificati:** docs/dashboard/13-permessi-modi.js (nuovo) e moduli 14-17 rinumerati, 05, 08, 14 (viste), 15 (router); docs/camera/12-stato.js, 15-comandi.js, 16-interfaccia.js; docs/camera.html, docs/dashboard.html; docs/ARCHITETTURA.md, docs/PIPELINE.md, piano-test-interno.md; tests/cases/14-permessi-modi.mjs; documento v47.

---

### [2026-11-19 07:00] Chiave della regia: solo la regia può comandare le camere

**Riepilogo:** i comandi della regia sono ora firmati e le camere con link nuovo eseguono solo comandi firmati (camera r29, dashboard r30, nuovo `docs/auth.js`).

**Cosa è stato fatto:**
- Coppia di chiavi ECDSA P-256 generata dalla regia al primo avvio. Chiave pubblica nei link delle camere e nel QR; chiave privata solo nel link della dashboard ("Copia link dashboard"). Il link della camera non contiene mai la chiave privata.
- Ogni comando (anche anteprima) parte firmato con numero progressivo (`an`), ora (`at`) e id di sessione (`as`); la camera verifica firma, ripetizione (ultimi 64 numeri per sessione, 20 sessioni ricordate) ed età (massimo 10 minuti); altrimenti ignora e risponde "non autorizzato" (al massimo una volta ogni 10 s). I link vecchi senza chiave funzionano come prima.
- Interfaccia: riga "Protezione" sulla camera (Avanzata) e stato della chiave nel pannello Collegamento della regia; "Nuovo canale" rifà anche le chiavi.
- Prove (13 gruppi → 14): link con e senza chiave privata, comando firmato eseguito, intruso senza firma / con firma falsa / con un'altra chiave / con un comando già usato rimandato, seconda regia con il link della dashboard (funziona) e con quello della camera (non comanda), collegamento senza chiave invariato. Senza la difesa 6 controlli falliscono.

**Decisioni prese:**
- Contesto: per cambiare regia (iPad poi computer) serve condividere la chiave. Decisione: la chiave privata viaggia nel link della dashboard, che resta segreto come già era il canale. Alternative scartate: chiave scambiata alla prima accettazione del telefono (il primo che arriva vince, un intruso potrebbe prendere la camera) e firma con segreto condiviso (la camera potrebbe falsificare comandi e il segreto starebbe nel link della camera).
- **Bug: trasferimenti falliti con la chiave** — **Sintomo:** la suite completa mostrava tutti i trasferimenti in errore. **Causa:** i campi della firma (`sid`, `n`, `ts`) si scontravano con quelli dei comandi (`sid` = clip da trasferire). **Fix applicato:** campi propri `as`, `an`, `at`; prova nuova che trasferisce una clip con la chiave attiva. Verificato.
- Limiti dichiarati: il canale non è cifrato (chi ha il link legge stato e comandi firmati), una camera finta può ancora presentarsi (la conferma resta il filtro), i telefoni con orologio sfasato di oltre 10 minuti rifiutano i comandi.

**File consegnati/modificati:** docs/auth.js (nuovo), docs/rt.js, docs/camera.html, docs/dashboard.html, docs/camera/12-stato.js, 15-comandi.js, 16-interfaccia.js, docs/dashboard/04-camere.js, 05-trasporto.js, 09-viste-base.js, 13-viste.js, docs/ARCHITETTURA.md, docs/PIPELINE.md, piano-test-interno.md, tests/lib.mjs e cases/13-chiave-regia.mjs; documento v46.

---

### [2026-11-19 05:00] Riordino in moduli e rinforzo della sicurezza dei messaggi

**Riepilogo:** camera e dashboard divisi in 16 moduli ciascuno (stesso comportamento), avvii spostati a fine caricamento, messaggi del canale ripuliti prima di arrivare alle pagine (camera r28, dashboard r29).

**Cosa è stato fatto:**
- **Riordino:** `docs/camera/` e `docs/dashboard/` con 16 moduli numerati, caricati in ordine con `defer` e `?v=<versione>` (anche rt.js, dev.js, xfer.js, qr.js). Le pagine HTML restano con struttura e stile. Nessuna modifica di logica nello spostamento.
- **Bug: errore se la pagina si riapre dopo una prova di memoria interrotta**
  **Sintomo:** dopo il riordino, la riapertura della regia con una prova di memoria "in corso" dava "renderLogs is not defined" (trovato dalla suite).
  **Causa:** codice eseguito all'apertura (nel modulo 06) chiamava funzioni definite in un modulo successivo; nel file unico di prima le funzioni erano disponibili subito.
  **Fix applicato:** tutti gli avvii (ripristino della cartella e della prova di memoria, timer dell'ingresso, timer della postazione fissa sulla camera) sono ora funzioni lanciate dall'ultimo modulo. Regola nuova: un modulo definisce, non avvia. Prova nuova con caricamento lento e stati salvati. Verificato.
- **Sicurezza:** `rt.js` ripulisce stato, comandi, risposte, esiti e batteria in arrivo (niente `<`, `>`, `&`, virgolette e caratteri di controllo; testi max 400 caratteri, liste max 40, chiavi semplici, messaggi oltre 40 kB ignorati); la regia scarta id camera non validi; i nomi dei file in arrivo sono resi sicuri. Prova con un intruso che manda testo con codice, comandi non previsti, id strani e un messaggio enorme: senza le difese 6 controlli falliscono, con le difese passano tutti.
- Prove: 13 gruppi, circa 200 controlli; la suite ora segnala anche richieste fallite e errori di console della pagina.

**Limite noto:** chi ha il link può ancora mandare comandi (REC, STOP, rinomina, "non accettata"). Per impedirlo serve una chiave della regia scambiata all'accettazione: non ancora fatta.

**Da rivedere se:** si volesse limitare ulteriormente (CSP, controllo di integrità della libreria Supabase dal CDN).

**File consegnati/modificati:** docs/camera.html, docs/dashboard.html, docs/camera/*.js, docs/dashboard/*.js, docs/rt.js, docs/xfer.js, docs/ARCHITETTURA.md, docs/PIPELINE.md, tests/ (lib, run, cases 00, 11, 12), documento v45.

---

### [2026-11-19 03:00] Prove salvate nel repository, controllo di sicurezza del database, documenti tecnici aggiornati

**Riepilogo:** le prove automatiche ora vivono in `tests/` (11 gruppi, comando unico); controllato il database Supabase (ben protetto, ma il progetto ospita anche un'altra app); riscritti i documenti tecnici in `docs/`; la nuova suite ha trovato e fatto correggere un bug.

**Cosa è stato fatto:**
- `tests/`: libreria comune, runner (`npm test` o `node run.mjs <filtro>`) e 11 gruppi di prove con controlli espliciti: sintassi, trasferimento con caduta (memoria e cartella, SHA-256), spazio, automatico e anteprima, cartella scollegata/piena, memoria, ingresso e QR, nomi e orologio e Base/Avanzata, segnali, recupero e postazione fissa, controlli avanzati. README in italiano.
- **Bug trovato dalle prove:** dopo "Accetta" la camera non riceveva il proprio numero (la regia lo mandava prima di creare la camera). Corretto (dashboard r28): la camera viene creata, poi riceve ingresso e numero.
- Controllo di sicurezza di GDC-project 2 (sola lettura): su `gdc_dev_logs` protezione di riga attiva, solo inserimento per i client (nessuna lettura), limiti di lunghezza, ruoli controllati, cancellazione a 7 giorni, anti-duplicati. Rischio residuo: inserimenti illimitati con la chiave pubblica fino alla pulizia; per il pubblico i log sono spenti di default e servirà informativa e consenso. Gli avvisi di Supabase riguardano l'altra app (funzioni `is_master`, `owns_client`, `owns_storage_path` eseguibili da utenti non autenticati, protezione contro le password trapelate spenta), non il nostro codice: da segnalare al proprietario di quell'app.
- GDC-WEBAPP (`pnzabwfsgkvejnrtrjcp`, sola lettura): nessun oggetto di questo progetto rimasto (nessuna tabella, funzione, regola o trigger `gdc*`).
- Documenti: `docs/ARCHITETTURA.md` riscritto, `docs/PIPELINE.md` aggiornato, `docs/RISULTATI-TEST.md` con iPhone 15, Pixel 8 Pro e revisione del database.

**Decisioni prese:**
- Contesto: l'utente ha rimandato la precisione degli avvii sincronizzati ("REC alle hh:mm:ss") a più avanti: prima funzionamento sicuro e buona struttura. Decisione: nessun REC sincronizzato per ora.
- Contesto: GDC-project 2 contiene un'altra app. Decisione: la pulizia futura toccherà solo gli oggetti `gdc_*` (elenco nel promemoria dello Step 11).

**File consegnati/modificati:** tests/ (nuova cartella: package.json, README, lib.mjs, run.mjs, cases/*), docs/ARCHITETTURA.md, docs/PIPELINE.md, docs/RISULTATI-TEST.md, docs/dashboard.html (r28); documento v44.

---

### [2026-11-19 01:30] Controlli avanzati della fotocamera

**Riepilogo:** pannello "Controlli camera" (dashboard r27, solo Avanzata; camera r27) con torcia, fuoco, bilanciamento del bianco ed esposizione, mostrati solo se il telefono li dichiara.

**Cosa è stato fatto:** la camera legge le capacità della traccia video (torcia, modo e distanza di fuoco, modo e temperatura del bianco, modo, correzione, ISO e otturatore dell'esposizione) e le invia nello stato; la dashboard costruisce il pannello solo con ciò che esiste. Comando `pro` con validazione dei valori, applicati uno alla volta; i valori manuali (non la torcia) si riapplicano quando la camera si riavvia; "Tutto automatico" riporta modi in automatico, correzione 0 e torcia spenta. Provato in Chromium con capacità simulate: torcia, modo e distanza di fuoco, correzione di esposizione, riapplicazione dopo il riavvio della camera e reset.

**Limiti noti:** non provato su telefoni reali. Le unità dell'otturatore variano tra browser (assunte 100 µs come in Chrome). Su iOS i controlli disponibili dipendono dalla versione di Safari: iPhone 15 con Safari 27.2 espone torcia, distanza di fuoco e bianco manuale; l'iPhone XR probabilmente quasi nulla. Il pannello è in Avanzata: si sposta in Base se serve.

**File consegnati/modificati:** docs/camera.html (r27), docs/dashboard.html (r27); documento v43.

---

### [2026-11-19 00:30] Recupero delle registrazioni dopo un blocco e postazione fissa

**Riepilogo:** corretto un buco serio (una registrazione interrotta dalla chiusura della pagina andava persa) e aggiunta la "postazione fissa" che riprende da sola dopo blocchi (camera r26, dashboard r26).

**Bug: registrazione persa se la pagina viene chiusa durante la ripresa**

**Sintomo:** se il sistema chiudeva la pagina camera mentre registrava (memoria, blocco, riavvio), i pezzi restavano nell'archivio ma la clip non compariva mai.
**Causa:** il registro della clip veniva scritto solo allo STOP.
**Fix applicato:** al REC si scrive subito un registro "in corso", aggiornato ogni 10 s; all'apertura della pagina `recoverOrphans` ricostruisce le clip "in corso" e anche i pezzi senza registro (anche quelli di blocchi passati), durata stimata a un pezzo al secondo, e avvisa "recuperata dopo un blocco: la fine potrebbe mancare". Verificato in Chromium con webm (6 pezzi recuperati, 6 s). Su Safari i pezzi arrivano in continuazione (iPhone 15: 8 pezzi in 10 s), quindi il recupero dovrebbe funzionare; **da provare** sul telefono (chiudere la pagina durante la ripresa). In Chromium con mp4 i pezzi sono arrivati solo allo STOP (osservato in prova con camera finta): su Android va verificato se il recupero è efficace.

**Cosa è stato fatto (postazione fissa):**
- Controllo periodico: se la camera si spegne da sola (traccia interrotta) e non è stata fermata a mano, la camera prova a riaccendersi, con intervalli crescenti fino a 60 s.
- Collegamento: se resta giù oltre 60 s lo ricrea; lo ricrea anche al ritorno della rete.
- Spunta in dettaglio camera: "Postazione fissa: se la camera si blocca o la pagina si chiude, riprende da sola a registrare" (comando `station_cfg`). La volontà di registrare è salvata sul telefono: nasce con REC dalla regia e si cancella con STOP o "Ferma camera" (non con arresti automatici). Nuova clip a ogni ripresa (le parti sono file separati). Se il riavvio fallisce per lo spazio, rinuncia.
- Provato in Chromium: REC con spunta attiva, pagina camera chiusa durante la ripresa, riaperta: clip recuperata e registrazione ripartita da sola; dopo STOP e ricarica non registra.

**File consegnati/modificati:** docs/camera.html (r26), docs/dashboard.html (r26); documento v42.

---

### [2026-11-18 23:50] Idea: comando da orologio smart e scenario partita di padel

**Riepilogo:** idea dell'utente di gestire le riprese e i segnali da un orologio smart (scenario: partita di padel, 4 telefoni in 4 angolazioni); valutata la fattibilità senza app native e il possibile primo test esterno senza orologio.

**Valutazione (non ancora implementata):**
- Apple Watch non ha un browser per pagine web: una pagina come la dashboard non gira. Strada senza scaricare nulla: Comandi (Shortcuts) sull'orologio che invia una richiesta HTTP al canale (come già previsto per la batteria su iPhone): un tocco per "Segna", "REC tutte", "STOP tutte". Le camere accettano già comandi indirizzati a tutte (`to: "*"`). Mancano: evento `mark` ricevuto dalle camere (e dalla regia), che registrano la posizione dentro la clip in autonomia; ritardo previsto 1-3 s (Comandi parte lento), da compensare con un'impostazione.
- Alternativa: pagina "telecomando" con pulsanti grandi (Segna, REC, STOP) per qualsiasi schermo piccolo.
- Partita di padel: 4 telefoni fissi da 60-90 minuti; con 1080p a 8-10 Mbps circa 5-7 GB a telefono: è necessario tenere i file sui telefoni e scaricarli dopo. Idea da verificare: registrazione a segmenti e trasferimento solo dei momenti segnati (±15-30 s), per ridurre molto i tempi; richiede una prova sulla compatibilità dei frammenti MP4 con DaVinci Resolve.
- Destinazione dei file: cloud (piano Pro), file sui telefoni, oppure un telefono/computer di destinazione scelto.
- Senza orologio lo scenario è un buon candidato per il primo test esterno (4 telefoni, QR, conferma, segnali, file sui telefoni), dopo il nuovo account Supabase.

**Decisioni prese:** nessuna ancora (solo idea).

**File consegnati/modificati:** documento v41.

---

### [2026-11-18 23:30] Revisione del codice e segnali per il montaggio

**Riepilogo:** rilettura del codice aggiunto oggi con quattro correzioni (dashboard r24, camera r24), poi nuova funzione "Segna" per ritrovare i momenti nel montaggio (dashboard r25, camera r25).

**Cosa è stato fatto:**
- Revisione, correzioni: (1) con più dashboard sullo stesso canale (iPad poi PC) ogni camera riparte da zero e chiedeva di nuovo l'ingresso, con numeri diversi: ora la camera ricorda il suo numero (`Camera N`) e lo comunica, la regia lo riusa se libero; aggiunto "Accetta tutte" quando le richieste sono più di una. (2) Se durante l'attesa della cartella si cambia destinazione, il trasferimento si ferma con un messaggio invece di restare in attesa all'infinito. (3) Benvenuto: tolto il doppio avvio della camera (race tra avvio automatico e avvio manuale). (4) Nome file nello stato con estensione corretta (mp4 o webm).
- Segnali: pulsante "⚑ Segna" nell'intestazione della regia (anche tasto M). Un tocco registra l'istante su tutte le camere che stanno registrando, come posizione dentro la clip (la camera ora comunica l'id della registrazione in corso). Pannello "Segnali" in home con elenco, note modificabili, "Esporta segnali" e "Cancella". Esportazione: un CSV (segnale, ora della regia, nota, camera, file, posizione hh:mm:ss:ff a 30 fps e secondi) e, per ogni camera, un file dei marcatori per DaVinci Resolve (formato EDL dei marcatori, tempo che parte da 01:00:00:00: **da provare in Resolve**). I file vanno nella cartella dei file se disponibile, altrimenti si scaricano.
- Precisione: circa mezzo secondo (ritardo del canale). Non dipende dagli orologi dei telefoni.
- Provato in Chromium: segnali con e senza registrazione, scorciatoia M, note, CSV ed EDL corretti, regressioni join/QR/nomi ok.

**Limiti noti:** l'EDL dei marcatori non è stato provato in DaVinci Resolve; se non si importa, si usa il CSV. I segnali sono salvati nel browser della regia (ultimi 500).

**File consegnati/modificati:** docs/dashboard.html (r25), docs/camera.html (r25); documento v40.

---

### [2026-11-18 22:45] Correzione del promemoria: project 2 si pulisce, non si elimina

**Riepilogo:** corretto il promemoria Supabase: GDC-project 2 non va eliminato, va solo ripulito da tutto ciò che questo progetto vi ha messo.

**Decisioni prese:**
- Supera la decisione del: 2026-11-18 22:30 (eliminare project 2) — l'utente ha precisato che il progetto deve restare e va solo pulito. Il controllo di GDC-project (l'altra app) resta com'era: solo verifica che non siano rimasti resti, senza toccare ciò che appartiene all'altra app.

**File consegnati/modificati:** documento v39 (nota in Step 11).

---

### [2026-11-18 22:30] Promemoria: pulizia dei progetti Supabase

**Riepilogo:** registrato nel documento il promemoria per il passaggio al nuovo account Supabase: spostare tutto da GDC-project 2, eliminarlo (con conferma) e controllare GDC-project per eventuali resti.

**Decisioni prese:**
- Contesto: l'utente creerà un nuovo account Supabase dedicato per il primo test esterno. Decisione: in quel momento si sposta tutto da GDC-project 2, lo si elimina e si controlla anche GDC-project (l'altra app) per sicurezza, senza toccare ciò che non è di questo progetto. L'eliminazione richiede conferma esplicita dell'utente.

**File consegnati/modificati:** documento v38 (nota in Step 11).

---

### [2026-11-18 22:00] Nomi dei file, orologio, nomi unici, "file sui telefoni", benvenuto e Base/Avanzata

**Riepilogo:** preparazione del test interno con più telefoni: file con nome completo (Camera N + nome scelto dal telefono + data e ora di inizio corrette), misura dello scarto degli orologi, camere con numero unico, modalità "i file restano sui telefoni", benvenuto della camera (nome e permessi), pulizia delle camere vecchie e separazione Base/Avanzata (dashboard r23, camera r24).

**Cosa è stato fatto:**
- Nome file: `Camera2_Davanti_2026-11-18_14-03-22.mp4` (numero assegnato dalla regia + nome scelto sul telefono, senza spazi né accenti + data e ora di inizio; i time-lapse hanno `_timelapse`). L'ora di inizio è corretta con lo scarto dell'orologio rispetto alla regia (si presume lo stesso fuso orario).
- Orologio: la regia manda 6 ping a distanza di 0,7 s, tiene la misura con il tempo di andata e ritorno più breve, comunica lo scarto alla camera (comando `clock`) e lo scrive nel registro; si ripete ogni 10 minuti. In Avanzata, nel dettaglio camera, riga "Orologio". Provato con un orologio sfasato di 5 s: misurato +5,00 s (±1 ms in simulazione).
- Numeri unici: ogni camera nuova prende il numero libero più basso ("Camera 1 · Telefono · nome"), assegnato anche alle camere già note; il numero è mostrato sul telefono nella riga "Regia".
- Pulizia: avviso in home per le camere non collegate da più di un giorno, con "Rimuovi dall'elenco".
- Modalità "Tieni i file sui telefoni": spunta nel pannello File; blocca il trasferimento automatico e l'eliminazione dal telefono; il trasferimento a mano resta.
- Benvenuto della camera (solo alla prima apertura): nome della camera, spiegazione di permessi, schermo acceso e dove restano i video; la camera si collega alla regia solo dopo, così la richiesta di ingresso mostra già il nome scelto. Chi aveva già usato la camera o usa `?name=` salta la schermata.
- Base/Avanzata: in Base la camera mostra solo nome, avvio/stop, regia, camera, trasferimento, registrazione, spazio e batteria; in Avanzata dispositivo, qualità e bitrate, buffer, archivio, time-lapse, schermo nero, collegamento e ID. Sulla dashboard in Avanzata anche schermo del telefono, orientamento, "Camera reale" e "Copia link di questa camera".

**Decisioni prese:**
- Contesto: il montatore deve avere tutte le informazioni nel nome del file. Decisione: nome = numero assegnato dalla regia + nome scelto dal telefono + data e ora. Alternative scartate: solo nome del telefono (duplicati) o solo numero (si perde l'informazione scelta sul telefono).
- Contesto: codice a 8 caratteri. Decisione dell'utente: rimandato al primo test esterno, con un nuovo account Supabase dedicato (da ricordargli quando sarà il momento).

**File consegnati/modificati:** docs/dashboard.html (r23), docs/camera.html (r24); documento v37.

---

### [2026-11-18 21:00] QR per aggiungere un telefono e conferma accetta/rifiuta

**Riepilogo:** la dashboard (r22) mostra un QR che apre la pagina camera già collegata e, con una spunta decisa dalla regia, chiede conferma (Accetta / Rifiuta) prima di far entrare un telefono nuovo; camera r23 mostra l'esito.

**Cosa è stato fatto:**
- Libreria `docs/qr.js` (qrcode-generator, MIT, copiata nel repository). Pannello "Aggiungi un telefono" in home: pulsante Mostra/Nascondi QR (340 px, correzione errori bassa), "Copia link", spunta "Chiedi conferma prima di far entrare un telefono nuovo" (accesa di default, salvata nel browser). Il link include `?dev=1` se la dashboard è aperta con `?dev=1`.
- Conferma: un telefono sconosciuto non entra nell'elenco ma compare in una barra "“nome” vuole entrare" (modello, sistema, batteria, spazio) con Accetta e Rifiuta. Se la spunta è spenta, entra subito; spegnendola le richieste in attesa sono accettate. I telefoni già conosciuti rientrano da soli.
- Rifiuto: il telefono è ricordato come rifiutato (salvato nel browser), la camera mostra "NON accettata dalla regia", sospende l'invio dello stato (un segnale ogni 5 s) e la regia lo ignora; "Dimentica i rifiutati" permette di riprovare.
- Comando `join_result` regia → camera; riga "Regia" nello stato della camera (collegamento…, accettata, in attesa, non accettata).
- Prove in Chromium (camera e dashboard simulate): richiesta → Accetta → camera in elenco; richiesta → Rifiuta → non in elenco e non ricompare; Dimentica rifiutati → ricompare e si accetta; conferma spenta → entra subito; QR decodificato con una libreria di lettura (link da 143 e da 652 caratteri), identico. Regressione del trasferimento ok.

**Limiti noti:** il rifiuto è lato regia (chi ha il link può ancora inviare messaggi sul canale; la regia li ignora). La sicurezza vera è il canale segreto nel link. Il codice a 8 caratteri non c'è ancora: serve una tabella e la scelta del progetto Supabase.

**File consegnati/modificati:** docs/dashboard.html (r22), docs/camera.html (r23), docs/qr.js (nuovo); documento v36.

**Impatto su Pipeline:** Step 11 (uso pubblico): iniziato con QR e conferma; mancano codice a 8 caratteri, nome e permessi nella camera, sessioni con scadenza.

---

### [2026-11-18 20:00] Misura della memoria dell'iPad e verso il test interno

**Riepilogo:** aggiunto il pulsante "Misura memoria di questo dispositivo" (dashboard r21, solo Avanzata) e impostata la direzione del test interno con dashboard e camere da sviluppatore: strumenti di precauzione in Avanzata, strumenti utili al test in Base, log sempre attivi.

**Cosa è stato fatto:** il pulsante tiene in memoria blocchi da 256 MB fino a 4 GB, come i file ricevuti senza cartella, rilegge un pezzo per ogni passo e scrive un log (inviato prima del passo successivo). Se la pagina viene chiusa dal sistema, alla riapertura il registro riporta l'ultimo valore retto ("la prova di memoria precedente si è interrotta dopo X MB"). Provata in Chromium con tetto ridotto.

**Decisioni prese:**
- Contesto: per i test interni servono tutti gli strumenti disponibili, per il pubblico solo quelli utili. Decisione: link da sviluppatore con log sempre attivi (`?dev=1`, invio anche in Base); separare gli strumenti di precauzione (Avanzata) da quelli realmente utili al test (Base). Il tetto di 1,5 GB di memoria resta una stima: si imposta dopo la misura reale sull'iPad.

**File consegnati/modificati:** docs/dashboard.html (r21); documento v35.

---

### [2026-11-18 19:00] Protezione della regia, punti 2 e 3: disco pieno e memoria dell'iPad

**Riepilogo:** la dashboard (r20) gestisce il disco pieno (pausa, scelta di un'altra cartella, ripartenza da sola) e mette un tetto di 1,5 GB ai file che sull'iPad restano in memoria in attesa di Salva.

**Cosa è stato fatto:**
- Disco pieno (QuotaExceededError in scrittura): il trasferimento passa a "interrotto" con la nota "Libera spazio o scegli un'altra cartella (Cambia cartella): riparto da solo"; se nel frattempo si cambia cartella il trasferimento usa la nuova e riparte da solo. Il file resta sul telefono.
- Memoria (modalità "questo dispositivo"): tetto `MEMMAX` 1,5 GB sui file arrivati e non ancora salvati; un nuovo trasferimento che lo supererebbe non parte ("tocca Salva sui file arrivati, poi riprova"; i file restano sul telefono); riga "In memoria da salvare: X su Y" nel pannello File, in rosso oltre il 70%; avviso per un singolo file più grande del tetto. Stima della dimensione di una clip arrotondata per eccesso a 1 MB (la camera invia i MB interi).
- Prove in Chromium (tetto ridotto per il test): il secondo file non parte finché il primo non è salvato, poi parte; disco pieno → pausa → cambio cartella → file arrivato nella nuova, nulla nella vecchia. Regressioni t26 e t33 ok.

**Decisioni prese:**
- Contesto: lo spazio libero di una cartella su disco esterno non è leggibile dal browser (la stima del browser riguarda il profilo, non il disco). Decisione: niente controllo preventivo sullo spazio del disco, si rileva il disco pieno alla scrittura e si gestisce con pausa e cambio cartella. Alternative scartate: usare navigator.storage.estimate (darebbe falsi allarmi o falsa sicurezza). Da rivedere se: un browser espone lo spazio libero delle cartelle scelte.

**File consegnati/modificati:** docs/dashboard.html (r20); documento v34. Camera invariata (r22).

**Impatto su Pipeline:** Step 6, parte D: fatti i punti 1, 2 e 3; resta la modalità "i file restano sui telefoni" (4).

---

### [2026-11-18 18:00] Protezione della regia, punto 1: cartella non raggiungibile

**Riepilogo:** la dashboard (r19) verifica con una scrittura reale che la cartella dei file sia raggiungibile e, se il disco sparisce o si riempie, mette in pausa i trasferimenti e riparte da sola al ritorno, senza perdere nulla.

**Cosa è stato fatto:**
- `Dest.check()`: scrive e cancella un piccolo file di prova nella cartella (permesso, disco scollegato, disco pieno); eseguita al caricamento, alla scelta della cartella, ogni 15 s (non durante un trasferimento in corso) e prima di ogni trasferimento.
- Prima di iniziare: se la cartella non risponde nessun trasferimento parte, il registro lo dice e i file restano sui telefoni; anche l'automatico non parte.
- Durante il trasferimento: gli errori della destinazione (marcati `err.sink` in xfer.js) non contano come errori di rete; il file parziale viene scartato, il trasferimento passa a "interrotto" con nota ("Riconnettila: riparto da solo. Il file resta sul telefono"), controlla la cartella ogni 4 s e ricomincia da capo appena torna (la clip è ancora sul telefono, eliminata solo dopo la verifica).
- Interfaccia: riga di stato sotto la cartella (✓ raggiungibile / ⚠ motivo), pulsante "Verifica cartella" (serve anche per rinnovare il permesso con un tocco), riga sulla cartella nel "Controllo prima di iniziare".
- Prove in Chromium con cartella finta: disco scollegato prima di iniziare (nessun job, clip intatte); disco che sparisce a metà (stato interrotto, clip sul telefono, poi file identico per byte e clip eliminata solo dopo l'arrivo). Regressioni t26 e t31 ok.

**Limiti noti:** lo spazio libero di un disco esterno non è leggibile dal browser: il disco pieno si scopre solo scrivendo. Un guasto lungo fa solo ricominciare il file da zero (non riprende a metà), perché il file parziale va scartato.

**File consegnati/modificati:** docs/dashboard.html (r19), docs/xfer.js (errori di destinazione marcati); documento v33. Camera invariata (r22).

**Impatto su Pipeline:** Step 6: parte D, punto 1 fatto; restano spazio sulla regia (2), memoria iPad (3), modalità "i file restano sui telefoni" (4), riga regia nel controllo iniziale (5, in parte fatta per la cartella).

---

### [2026-11-18 17:00] Avviso anteprima: nessun file perso

**Riepilogo:** l'avviso della spunta sull'anteprima (dashboard r18) ora dice che i file non si perdono: restano sul telefono finché non sono arrivati e verificati e il trasferimento riprende da dove si era fermato.

**File consegnati/modificati:** docs/dashboard.html (r18); documento v32.

---

### [2026-11-18 16:40] Anteprima durante i trasferimenti: scelta con avviso

**Riepilogo:** la sospensione dell'anteprima durante i trasferimenti, prima fissa, ora è una spunta decisa dall'utente (dashboard r17), accesa di default con avviso sul rischio per la rete.

**Cosa è stato fatto:** spunta "Tieni l'anteprima accesa durante i trasferimenti" nel pannello File di ogni camera; accesa = anteprima sempre attiva con avviso "con rete debole il trasferimento può rallentare o interrompersi"; spenta = comportamento precedente (anteprima sospesa e ripresa a fine trasferimento). Scelta salvata nel browser (gdc.xprev). Provata in simulazione.

**Decisioni prese:**
- Contesto: l'utente considera un problema perdere l'anteprima durante i trasferimenti. Decisione: decidibile, default acceso con avviso. Supera la decisione del: 2026-11-17 (anteprima sospesa durante i trasferimenti, fissa). Da rivedere se: i test su rete debole mostrano trasferimenti che falliscono con l'anteprima accesa (allora default spento).

**File consegnati/modificati:** docs/dashboard.html (r17); documento v31.

---

### [2026-11-18 16:00] Misura spazio iPhone 15 e trasferimento automatico con buffer a rotazione

**Riepilogo:** la misura sull'iPhone 15 ha scritto 4 GB senza errori (quota dichiarata 39 GB) e la camera è passata da 700 MB prudenti a 3642 MB; la dashboard (r16) ora trasferisce da sola ogni clip pronta nella cartella scelta e, con "elimina dal telefono", tiene sul telefono solo ciò che non è ancora arrivato.

**Cosa è stato fatto:**
- Letti i log della misura (camera r22, iPhone 15, Safari 27.2): 4096 MB scritti in 32 s, quota 39322 MB, usato tornato a 0 dopo la pulizia; livello spazio da "crit" (circa 4 min) a "ok" (circa 25 min). Il tetto del test (4 GB) è un minimo, non il limite reale.
- Dashboard r16: spunta "Trasferisci da solo ogni clip appena fermo la registrazione" (spenta di default, richiede una cartella di questo computer, non attiva in modalità "questo dispositivo"). Parte la clip più vecchia pronta quando la camera non registra e non ha un time-lapse in corso; al massimo 2 camere in parallelo, una clip per volta per camera; dopo un errore riprova dopo 1, poi 2 minuti, poi si ferma (3 tentativi) e lascia il pulsante manuale; se la cartella perde il permesso lo segnala nel registro senza insistere; un annullamento manuale non viene ritentato.
- Buffer a rotazione = automatico + "Elimina dal telefono dopo il trasferimento verificato": il telefono tiene solo le clip non ancora arrivate.
- Prove in Chromium (camera e dashboard simulate, cartella finta): con automatico spento non parte nulla; acceso, le clip arrivano, sono eliminate dal telefono e finiscono nella cartella; durante una ripresa non parte nessun trasferimento; a ripresa finita partono. Regressione del trasferimento con ripresa dopo caduta (t26) ok, byte identici.

**Decisioni prese:**
- Contesto: serviva decidere dove far partire l'automatico. Decisione: sulla dashboard (che ha la cartella e il permesso), non sulla camera. Alternative scartate: automatico verso la memoria dell'iPad (riempirebbe la memoria e richiede un tocco per salvare). Da rivedere se: si implementa il salvataggio automatico su iPad o il cloud.

**File consegnati/modificati:** docs/dashboard.html (r16); documento-sessione-video-system-gdc-studio.md (v30). Camera invariata (r22).

**Impatto su Vision/Pipeline:** Step 6 (trasferimento): aggiunta nelle note la parte automatica; restano da fare invio durante la ripresa (C), protezioni della regia (D), cloud per Pro (E).

---

### [2026-11-18 14:00] Gestione dello spazio: minuti rimasti, controllo prima di iniziare, arresto sicuro, liberazione facoltativa (camera r22, dashboard r15)

**Riepilogo:** il titolare ha posto il problema dello spazio (telefoni pieni, dispositivo di controllo pieno) per l'uso da parte di terzi; implementato il primo blocco: ogni camera sa quanto può ancora registrare, la regia lo mostra con avvisi e un "Controllo prima di iniziare", la camera si ferma in modo sicuro prima di finire lo spazio e una spunta (spenta di default) permette di liberare spazio eliminando solo clip già trasferite e verificate.

**Decisioni prese:**
- Contesto: i video pesano molto (1080p: circa 60 MB/min a 8 Mbps, 150 MB/min a 20 Mbps, 300 MB/min a 40 Mbps) e su web lo spazio disponibile è la quota del browser, non il disco del telefono (iPhone XR: circa 0,78 GB; Android Chrome: circa 10 GB stimati; iPhone 15: da misurare).
- Decisione: principio fisso "mai eliminare dal telefono un video non ancora arrivato e verificato"; comportamento predefinito quando lo spazio finisce = fermarsi in modo sicuro e avvisare; la liberazione automatica delle clip più vecchie già verificate è una spunta per camera, spenta di default.
- Alternative scartate: eliminare in automatico di default (perde la copia sul telefono); fermarsi senza margine (rischio di file danneggiati).
- Da rivedere se: la misura reale sull'iPhone 15 mostra una quota molto più ampia (alzare il limite) o il web risulta insufficiente (app nativa).

**Cosa è stato fatto:**
- Camera r22: calcolo dello spazio disponibile = minimo tra quota del browser meno una riserva di 200 MB e il limite (misurato o prudente di 700 MB su iOS e dove manca la stima), conteggiando anche le clip già trasferite che occupano ancora spazio; livelli ok/attenzione/critico (sotto 15 e 5 minuti, oppure 80% e 95% del disponibile); controllo ogni 8 s; arresto sicuro di REC e time-lapse sotto 30 MB; rifiuto di avviare REC con meno di 1 minuto disponibile; comando `space_cfg` per la spunta; pulsante in Avanzata "Misura spazio reale" (scrive fino a 4 GB in un archivio di prova, poi lo elimina e ricorda il valore).
- Dashboard r15: minuti rimasti nelle schede, nel riepilogo ("Spazio minimo") e nel dettaglio con colore, spunta "elimina le clip più vecchie già trasferite e verificate", pannello "Controllo prima di iniziare" (collegamento, batteria, spazio, verdetto) in home, voci nel registro quando lo spazio scende.
- Provato in Chromium con camera e dashboard simulate e con la stima della quota sostituita da valori di prova: livelli corretti; REC rifiutato con poco spazio; con la spunta spenta non si elimina nulla, con la spunta accesa si eliminano solo le clip "inviata" e resta la "pronta"; arresto sicuro in registrazione con file salvato; misura con tetto ridotto completata.

**Da fare:** misurare lo spazio reale sull'iPhone 15 (pulsante in Avanzata); trasferimento automatico dopo ogni clip e buffer a rotazione; invio durante la ripresa per sessioni lunghe; protezione della regia (cartella piena, memoria iPad); modalità "i file restano sui telefoni".

**File consegnati/modificati:** `docs/camera.html` (r22), `docs/dashboard.html` (r15), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-18 12:30] Uso da parte di terzi: separazione developer/pubblico, mockup e primi utenti

**Riepilogo:** impostata la separazione tra link developer e uso pubblico, disegnati 8 mockup del flusso (telefono e regia) e fissate le prime decisioni; individuati i primi utenti reali (attività di esperienze) e le implicazioni per il prodotto.

**Decisioni prese:**
- Contesto: aprire il sistema a terzi senza esporre strumenti da sviluppatore né le chiavi nei link.
- Decisione: nuovo percorso pubblico (scelta ruolo, sessione con QR e codice, accettazione dalla regia a scelta con interruttore, scadenza della sessione); il link attuale resta developer. QR e codice scritto insieme.
- Alternative scartate: account obbligatorio fin dall'inizio (rimandato alla fase Pro); codice breve non indovinabile solo se lungo e con scadenza.
- Da rivedere se: servono limiti Gratis/Pro applicabili (servono account e controlli lato server), o la sicurezza dei canali pubblici non basta (canali privati con autenticazione).

**Implicazioni emerse per i primi utenti (da valutare nei test):** postazioni fisse sempre accese (escape room, locali): collegamento permanente senza scadenza, riconnessione automatica, alimentazione, schermo sempre acceso; preset per attività (go-kart POV al petto in 9:16, panoramiche fisse, bar e discoteche con luce scarsa e torcia/bilanciamento); marcatura dei momenti durante la ripresa per ritrovare i migliori; personalizzazione con logo e colori dell'attività; consenso e privacy dei clienti ripresi.

**File consegnati/modificati:** tela di lavoro con i mockup (8 schermate); `documento-sessione-video-system-gdc-studio.md`.

**Impatto su Vision/Pipeline:** Vision con i primi utenti terzi; nuovo Step 11.

---

### [2026-11-18 10:30] Prova su Android (Pixel 8 Pro): batteria dal browser, controlli completi della camera, anteprima ok

**Riepilogo:** il telefono Android si è collegato con il link di prova (sessione `261117-1529-fpf3`, camera r21): batteria letta dal browser e visibile sulla dashboard, anteprima a 31 fps su rete mobile, e la sonda mostra controlli molto più ampi di iPhone (zoom 1-30×, messa a fuoco manuale, ISO, tempo di posa, bilanciamento del bianco, torcia).

**Cosa è stato fatto (risultati della sonda):**
- **Dispositivo:** Pixel 8 Pro, Chrome 157 (Chromium 157.0.8103.78), sistema indicato dal browser 17.0.0 (lo User-Agent ridotto dice Android 10), 9 core, 8 GB, schermo 448×998@2,25, italiano. Rete: mobile 4G, stima 1,45 Mbps, RTT 300 ms.
- **Batteria:** `getBattery` presente: 77%, in carica; sulla dashboard `batt=77`.
- **Funzioni:** Wake Lock (attivo, rilasciato dal sistema e riottenuto), condivisione file, `showDirectoryPicker` e `showSaveFilePicker`, Bluetooth, vibrazione, WebRTC, `requestVideoFrameCallback`, `captureStream`, IndexedDB; quota di archivio stimata 10 GB.
- **Registrazione:** MediaRecorder con mp4 (avc1 + AAC), webm vp9/vp8/h264; codec WebRTC VP8, H264, AV1, VP9, H265.
- **Camera posteriore ("camera 0, facing back"):** zoom 1-30× (passo 0,1), torcia, messa a fuoco manuale/singola/continua con distanza 0,105-5,9, tempo di posa 0,26-160000 (unità del browser), ISO 21-10666, compensazione esposizione ±4, esposizione manuale, bilanciamento del bianco manuale con temperatura 2850-7000 K, frame rate fino a 60, risoluzione fino a 4080×3072; anche camera anteriore e tre ingressi audio (mono, 48 kHz).
- **Anteprima verso l'iPad:** connessione diretta (prflx→srflx), 406×720 a 31 fps, 270-630 kbps, RTT 130-240 ms, nessun pacchetto perso; apertura della camera 14,4 s la prima volta (permessi), 0,4-1,9 s dopo. 4K aperto senza errori (non misurati fps in ripresa).
- Durante la prova qualcuno ha cambiato qualità (4K e 1080p) e fermato/riavviato la camera dalla pagina.

**Cosa è emerso per il prodotto:**
- Android con Chrome dà la batteria senza Comandi; iPhone no (Safari non espone `getBattery`).
- Il pannello Zoom della dashboard dovrebbe funzionare su Android da 1× a 30× (non provato dal vivo); i controlli manuali (fuoco, ISO, posa, bilanciamento, torcia) aprono la strada a un pannello "Controlli pro" generato dalle capacità del dispositivo (iPhone 15 con Safari 27.2 espone torcia, distanza di fuoco, bilanciamento manuale e zoom).
- Non ancora provati su Android: REC, trasferimento file, zoom da dashboard.

**File consegnati/modificati:** `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-18 10:00] Link di prova per un telefono Android (camera r21)

**Riepilogo:** preparato un link che, aperto su un telefono Android altrui, invia da solo i log tecnici con una sonda completa del dispositivo (modello, browser, rete, funzioni disponibili, controlli della camera, formati di registrazione, batteria dal browser), perché c'è una sola prova a disposizione.

**Cosa è stato fatto:**
- `dev.js`: parametro `?dev=1` nel link = invio dei log anche in modalità Base (nessuna scelta da fare sul telefono), con avviso "Modalità prova" sulla pagina.
- Camera r21: parametri `?name=` e `?device=` per nominare la camera dal link; sonda all'avvio in 4 righe (identità e schermo con User-Agent Client Hints, rete, funzioni del browser, formati del registratore/codec WebRTC/quota di archivio) e sonda dopo l'apertura della camera (capacità e impostazioni della traccia video e audio, dispositivi multimediali), chiusa dalla riga "=== SONDA DISPOSITIVO COMPLETATA ==="; Wake Lock dello schermo quando disponibile (anche su iPhone con Safari recente) con log; ricerca batteria dal browser già in r20.
- Provato in Chromium con profilo Pixel 7: le righe di sonda arrivano alla tabella dei log, camera chiamata "Android" con id `android1`, API batteria presente.

**File consegnati/modificati:** `docs/camera.html` (r21), `docs/dev.js`, `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-17 18:20] Verificato: niente API batteria su Safari 27.2 (iPhone 15)

**Riepilogo:** la sonda della camera r20 ha registrato `navigator.getBattery` assente su iPhone 15 (Safari 27.2, iOS 18.7); la batteria su iPhone resta affidata a Comandi. Il titolare proverà più avanti ad aprire la camera da un altro browser.

**Cosa è stato fatto:**
- Lettura del log: `API batteria del browser (navigator.getBattery): assente {"versione":"Version/27.2","os":"iOS 18.7"}`.
- Registrato come test da fare: camera aperta da Chrome su Android (API attesa presente). Nota: su iPhone tutti i browser usano il motore di Safari, quindi Chrome iOS non dovrebbe cambiare il risultato.

**File consegnati/modificati:** `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-17 18:00] Chiarito il test batteria: sonda sull'API del browser (camera r20)

**Riepilogo:** il titolare voleva sapere se Safari più recente (iPhone 15) invia la batteria da solo rispetto all'iPhone con Safari vecchio; la scorciatoia di Comandi non è ancora stata creata. Il pulsante "Prova invio batteria" non leggeva la batteria (provava solo il canale). Aggiunta una sonda che registra se `navigator.getBattery` esiste e, se c'è, la usa.

**Cosa è stato fatto:**
- Ricerca: `navigator.getBattery()` non è supportata da Safari né da Safari su iOS (nessuna novità trovata per il 2026, fonti non datate 2026); Chrome sì dal 38, Firefox no.
- Camera r20: all'avvio registra "API batteria del browser: presente/assente" con versione di Safari e iOS; se presente legge livello e carica e li aggiorna con gli eventi `levelchange` e `chargingchange` (sorgente "browser"). Provato in Chromium (livello 100, in carica). Da verificare sull'iPhone 15: se l'API è assente, resta Comandi.

**File consegnati/modificati:** `docs/camera.html` (r20), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-17 17:40] Batteria "50" sulla dashboard: era il valore di prova del pulsante, non Comandi (camera r19)

**Riepilogo:** la dashboard mostrava 50% con il telefono al 69%; il 50 era un valore segnaposto inviato dal pulsante "Prova invio batteria", mentre dalla scorciatoia di Comandi non è ancora arrivata nessuna richiesta.

**Bug: batteria 50% finta salvata dal pulsante di prova**

**Sintomo:** dashboard a 50% con batteria reale 69%.
**Causa:** il pulsante "Prova invio batteria" inviava `bat.level ?? 50` come se fosse una misura di Comandi, e la camera lo salvava e lo ripubblicava (log 15:11-15:12: "batteria da Comandi: 50%", HTTP 202). Il percorso browser → Supabase → camera → dashboard funziona, ma il valore era finto. Nei registri Supabase non risulta ancora nessuna richiesta da Comandi/Shortcuts.
**Fix applicato:** il pulsante ora invia un evento con `test: true` che la camera riceve e registra senza salvarlo; ripristino una tantum del livello salvato sul telefono (chiave `gdc.batfix1`). Provato in Chromium con camera e dashboard simulate: evento di prova ignorato, evento reale (69) salvato e mostrato sulla dashboard. Da verificare con la scorciatoia vera.

**File consegnati/modificati:** `docs/camera.html` (r19), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-17 17:10] Trasferimento riuscito su hardware reale; batteria da Comandi: nessuna richiesta arrivata

**Riepilogo:** il trasferimento con ripresa funziona sull'iPhone 15 e sull'iPad anche con rete pessima (file verificato, qualità ottima); per la batteria dai log e dai registri di Supabase non risulta alcuna richiesta di Comandi, né sul progetto nuovo né sul vecchio.

**Cosa è stato fatto:**
- Log del trasferimento (camera r18, dashboard r13): 6 interruzioni per "nessun dato / nessuna risposta per 25-30 secondi", riprese a 1 140 000, 2 640 000 e 4 440 000 byte con controllo CRC ok; i 6 tentativi automatici sono finiti alle 14:54:26, il titolare ha premuto "Riprendi" e alle 14:55:00 il file da 6 577 081 byte era completo e verificato. Nessun "già in corso".
- Modifica: i tentativi automatici si azzerano ogni volta che si avanza (dashboard r14): il limite di 6 vale per tentativi consecutivi senza progresso.
- Batteria: nei log delle pagine nessuna riga di batteria (`rx battery`, `setBat`, "Prova invio batteria"); nei registri `edge_logs` del progetto GDC-project 2 tutte le richieste a `/realtime/v1/api/broadcast` (274 POST, 3 OPTIONS tra 13:16 e 13:54 UTC) vengono dal browser dell'iPhone (messaggi di stato inviati via REST quando il WebSocket è giù, 202), nessuna da Comandi/Shortcuts; nessuna richiesta nemmeno sul progetto GDC-WEBAPP.
- Possibili cause da verificare: scorciatoia non eseguita o fallita prima dell'invio, URL o chiave del vecchio progetto (i dati per Comandi vanno ricopiati dal pulsante "Dati per Comandi (batteria)" della camera, perché il canale e il progetto sono cambiati), ritardo dei registri.

**File consegnati/modificati:** `docs/dashboard.html` (r14), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-17 16:20] "Un altro trasferimento è già in corso" a ogni ripresa: invio rimasto appeso (camera r18, dashboard r13)

**Riepilogo:** durante una caduta di rete la camera lasciava un vecchio invio "appeso" e rifiutava tutti i tentativi di ripresa con "un altro trasferimento è già in corso"; corretto il ciclo di invio, la classificazione degli errori e i doppioni nei log.

**Bug: tentativi di ripresa rifiutati dalla camera**

**Sintomo:** dopo la caduta della connessione (14:34:01-09 `disconnected` → `failed`) i 6 tentativi automatici della dashboard ricevevano tutti "un altro trasferimento è già in corso" dalla camera, nonostante fosse la stessa registrazione.
**Causa:** su iOS (Safari 27.2) il canale dati risultava ancora "open" dopo la caduta della connessione ICE; il vecchio invio continuava ad accodare dati (log 14:35:11: "0,4 MB consegnati in 80 s, in coda 2057 KB") e il ciclo di invio non controllava mai l'interruzione richiesta dal nuovo tentativo, quindi `xferBusy` restava impostato. Contributo minore: gli errori segnalati dalla camera (anche quelli di rete) erano trattati come definitivi.
**Fix applicato:** ogni interruzione ora sveglia e ferma il ciclo di invio (flag `dead` e `wake`), la camera attende fino a 8 s la fine del vecchio invio, e solo gli errori sulla registrazione (non trovata, senza dati, ancora in registrazione) sono definitivi. Provato in Chromium con un canale che resta aperto ma non consegna più nulla: il vecchio invio termina, la ripresa parte dal byte 121 222 con CRC ok, file identico (SHA-256). Da verificare sull'iPhone.

**Altro:**
- Righe di log duplicate (identiche allo stesso millisecondo) da invii ripetuti dopo una risposta persa: aggiunto un numero di riga per sessione (`n`) e un controllo nel database (`gdc_dev_logs_dedupe`, scarta le righe già presenti; la chiave pubblica non può leggere nulla). Migrazioni applicate a GDC-project 2.
- Dai log: la camera segnala "traccia video silenziata dal sistema" (14:34:53 e 14:36:08): iOS ha sospeso o silenziato la camera durante il trasferimento, probabile effetto del carico e della rete debole; da tenere d'occhio.
- Velocità osservate: 0,2-0,5 Mbps nei primi secondi, poi caduta; rete del telefono insufficiente per il test.

**File consegnati/modificati:** `docs/xfer.js`, `docs/camera.html` (r18), `docs/dashboard.html` (r13), `docs/dev.js`, `documento-sessione-video-system-gdc-studio.md`; database GDC-project 2 (colonna `n`, indice univoco, trigger di deduplica).

---

### [2026-11-17 15:00] Trasferimento su rete molto lenta: funziona e verifica, ora con ripresa automatica (camera r17, dashboard r12)

**Riepilogo:** sul telefono con connessione molto debole il trasferimento funziona (5 MB della prova verificati con CRC a 0,5 Mbps) ma la clip da 28 MB si è fermata quando la camera ha perso il collegamento; aggiunta la ripresa automatica dal punto raggiunto e una coda più piccola per misurare la velocità reale.

**Cosa è stato fatto:**
- Lettura dei log (ora vera `t_ms`; iPad ancora su dashboard r10 per la cache): prova di velocità consegnata e verificata, 5 242 880 byte in 90 s = 0,5 Mbps; l'avanzamento sul ricevente mostrava 0,85 → 0,47 Mbps. Il mittente dichiarava 5,2 Mbps perché misurava i byte accodati (coda 4 MB), non quelli arrivati.
- Clip reale da 28,4 MB: canale aperto dopo 17 s (segnalazione lenta), 0,05-0,07 Mbps iniziali, poi la camera ha perso il collegamento a Supabase (`invio state: timed out/error`) e i log si interrompono: nessun errore di software, caduta di rete.
- Nuove funzioni: ripresa automatica con controllo CRC32 (fino a 6 tentativi, poi "Riprendi da X MB"), coda di invio da 1 MB, velocità misurata sui byte consegnati, nuovo tentativo per la stessa registrazione che sostituisce quello rimasto appeso sulla camera.
- Provato in Chromium simulando la caduta del canale a metà file: SHA-256 identico in memoria e verso cartella simulata.

**Decisioni prese:**
- Contesto: la rete del telefono cade durante i trasferimenti.
- Decisione: riprendere dal byte raggiunto invece di ricominciare, con verifica CRC32 del tratto già ricevuto.
- Alternative scartate: ricominciare da zero a ogni caduta; nessuna ripresa.
- Da rivedere se: la ripresa dopo la chiusura della pagina dashboard diventa necessaria (oggi lo stato vive solo finché la pagina resta aperta).

**File consegnati/modificati:** `docs/xfer.js`, `docs/camera.html` (r17), `docs/dashboard.html` (r12), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-16 15:10] Prima prova del trasferimento su rete lenta; avanzamento nei log, prova a tempo, anteprima sospesa

**Riepilogo:** la prova di velocità da 30 MB su un telefono con connessione molto lenta è stata annullata dal titolare; nei log il collegamento diretto si stabilisce bene ma mancava il conteggio dei byte, quindi ho aggiunto l'avanzamento nei log, reso la prova a tempo e sospeso l'anteprima video durante i trasferimenti (camera r16, dashboard r11).

**Cosa è stato fatto:**
- Verificato che il Realtime funziona sul nuovo progetto "GDC-project 2" (sessioni camera e dashboard nella tabella dei log).
- Lettura dei log con l'ora vera dell'evento (`t_ms`; `ts` è l'ora di arrivo nel database e con un telefono lento inganna sull'ordine): comando `xfer_test` inviato 14:35:37.997, ricevuto dalla camera 14:35:40.076 (circa 2 s); canale dati aperto in 670 ms; percorso `srflx/prflx udp` (diretto, non relay, reti diverse); intestazione ricevuta dalla dashboard; nessun errore di trasferimento. Il trasferimento è finito per l'annullamento manuale a 14:36:37 ("canale chiuso durante l'invio").
- Contemporaneamente l'anteprima video verso la dashboard si disconnetteva più volte (RTT 130-1314 ms), la camera ci ha messo 24 s ad aprirsi, e la dashboard ha segnato la camera offline per mancanza di stato: collegamento del telefono molto debole.
- Non è possibile dire quanti byte siano passati: mancavano righe di avanzamento.
- Modifiche: avanzamento ogni 5 s nei log di mittente e ricevente (MB, Mbps, coda), prova di velocità limitata a 8 secondi (o 30 MB), anteprima sospesa mentre un trasferimento è attivo e ripresa alla fine.

**Bug: prova di rete troppo pesante su collegamento lento**

**Sintomo:** 30 MB non finiscono in tempo ragionevole su un telefono con rete lenta e instabile; l'utente annulla.
**Causa:** la prova inviava sempre 30 MB mentre l'anteprima video usava la stessa banda in uscita; collegamento debole (RTT fino a 1,3 s, ICE "disconnected").
**Fix applicato:** prova a tempo (8 s), anteprima sospesa durante i trasferimenti, avanzamento nei log. Da verificare con una rete migliore.

**File consegnati/modificati:** `docs/xfer.js`, `docs/camera.html` (r16), `docs/dashboard.html` (r11), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 18:40] Spostamento di tutto su Supabase "GDC-project 2"

**Riepilogo:** il canale in tempo reale e la tabella dei log passano dal progetto Supabase GDC-WEBAPP (`pnzabwfsgkvejnrtrjcp`, che contiene un'altra web app) al progetto "GDC-project 2" (`mjcnvpwjvwrucwjptgiu`), come chiesto dal titolare.

**Cosa è stato fatto:**
- Chiarito dove si usava Supabase: (1) canale Realtime (comandi, stato, segnali del trasferimento) scritto nei link di abbinamento; (2) tabella `gdc_dev_logs`. Nel codice non ci sono indirizzi o chiavi scritti a mano.
- Nel progetto "GDC-project 2" (contiene solo tabelle `thumb_*`): creata `gdc_dev_logs` con RLS (solo scrittura dalla chiave pubblica, nessuna lettura), pulizia automatica a 7 giorni; verificata con il ruolo anon.
- Dal progetto GDC-WEBAPP: rimossa soltanto `gdc_dev_logs` con la sua funzione di pulizia (4.951 righe di log di prova, 17 sessioni), senza toccare le altre tabelle. Le righe non sono state copiate: i risultati utili sono già nel documento.
- Rigenerati i link di abbinamento (canale nuovo, URL e chiave del nuovo progetto). I dispositivi devono aprire i nuovi link, che sostituiscono l'abbinamento memorizzato.
- Da verificare sui dispositivi: che il Realtime pubblico funzioni sul nuovo progetto (se compare un errore di canale, controllare nelle impostazioni Realtime del progetto che l'accesso pubblico sia consentito).

**Decisioni prese:**
- Contesto: il progetto GDC-WEBAPP è dedicato a un'altra web app.
- Decisione: tutto il sistema multicamera vive su "GDC-project 2".
- Da rivedere se: il progetto viene usato per altri scopi o il sistema diventa pubblico (servono account per utente e policy più strette).

**File consegnati/modificati:** `documento-sessione-video-system-gdc-studio.md`; database: tabella e funzione `gdc_dev_logs` create su GDC-project 2 e rimosse da GDC-WEBAPP.

---

### [2026-11-15 18:00] Trasferimento file: prima versione (camera r15, dashboard r10)

**Riepilogo:** i file registrati sul telefono si possono trasferire alla dashboard in diretta, con progress bar, verifica di integrità, destinazione a scelta (cartella del computer o memoria + Salva) e prova di velocità della rete.

**Cosa è stato fatto:**
- Nuovo `docs/xfer.js` (invio e ricezione con WebRTC data channel, CRC32, destinazioni cartella/memoria/nulla), integrato in camera r15 (comandi `xfer_start` e `xfer_test`, lettura dei pezzi dall'archivio uno alla volta, stato "inviata" o eliminazione dopo la verifica) e dashboard r10 (pannello File, coda "tutte le clip", Salva, Annulla, avvisi di chiusura).
- Test in Chromium con camera e dashboard simulate: due clip trasferite, SHA-256 identico alla copia sul telefono sia in memoria sia verso una cartella simulata; eliminazione dopo la verifica; prova di velocità 30 MB (37 Mbps nel test locale, percorso host/host).

**Decisioni prese:**
- Contesto: serviva un percorso per portare i file sul dispositivo madre senza passare da cloud.
- Decisione: trasferimento diretto sulla stessa rete (WebRTC), controllo di dimensione e CRC32 (WebCrypto non offre SHA incrementale), la cancellazione dal telefono solo dopo conferma e solo se l'utente lo sceglie.
- Alternative scartate: passare i file da Supabase o da un cloud (costo e lentezza); ripresa del trasferimento nella prima versione.
- Da rivedere se: la rete reale è lenta o isola i dispositivi (serve TURN o un relay), o i file diventano molto grandi per la memoria di iPad (serve scrittura su disco o suddivisione).

**File consegnati/modificati:** `docs/xfer.js` (nuovo), `docs/camera.html` (r15), `docs/dashboard.html` (r10), `documento-sessione-video-system-gdc-studio.md`.

**Impatto su Vision/Pipeline:** Step 6 passa a "in corso".

---

### [2026-11-15 16:30] Zoom ancora a scatti: la camera non era aggiornata; versione visibile in Avanzata

**Riepilogo:** nei log l'ultima prova di zoom risulta fatta con camera r12 (non r13): l'iPhone non aveva caricato la versione con l'interpolazione; addolcita ancora la curva (camera r14) e resa visibile la versione di ogni pagina in modalità Avanzata.

**Cosa è stato fatto:**
- Verifica dai log: sessione camera 15:11-15:13 con `camera r12` e dashboard r8; nessuna riga "zoom arrivato" (che scrive solo r13+). Il telefono usava ancora la pagina in cache.
- Camera r14: velocità massima 1,3 ln/s e costante di tempo 260 ms (da 1× a 5× in circa 1,3 s). Provato in Chromium con zoom simulato (salto massimo 7%).
- `dev.js`: in modalità Avanzata appare accanto all'interruttore il numero di versione della pagina (es. "camera r14"), per capire subito se la cache è stata aggiornata. Dashboard r9.

**File consegnati/modificati:** `docs/camera.html` (r14), `docs/dashboard.html` (r9), `docs/dev.js`, `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 13:50] Zoom a scatti: interpolazione morbida sulla camera

**Riepilogo:** la prova dello zoom nativo sull'iPhone 15 conferma video corretto, zoom e audio presenti, ma con scatti; aggiunta sulla camera un'interpolazione morbida verso il valore richiesto (camera r13, dashboard r8).

**Bug: zoom a scatti**

**Sintomo:** durante il movimento dello slider (e con i pulsanti) lo zoom procede a gradini visibili nel video registrato.
**Causa:** i log mostrano comandi di zoom a salti di 0,3-0,9× ogni circa 150 ms (2,2 → 2,7 → 2,9 → 3,3…), applicati di colpo dalla camera. Possibile contributo non verificato: cambio di obiettivo fisico dell'iPhone alle soglie di zoom.
**Fix applicato:** la camera tiene un obiettivo di zoom e lo raggiunge con un passo in scala logaritmica (costante di tempo 140 ms, velocità massima 1,8 ln/s, circa da 1× a 5× in 0,9 s), applicando i valori in sequenza; la dashboard invia ogni 100 ms. Provato in Chromium con zoom simulato (salto massimo 7,5% per passo); da verificare sull'iPhone 15 (il registro scrive "zoom arrivato a N× in X ms (K passaggi)").

**File consegnati/modificati:** `docs/camera.html` (r13), `docs/dashboard.html` (r8), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 13:20] Registrazione diretta, REC ripetuta e zoom nativo dalla dashboard

**Riepilogo:** il test r11 sull'iPhone 15 conferma che il 4K diretto (senza canvas) regge 30 fps e che lo zoom nativo funziona anche a 4K e con l'anteprima; la REC normale registra bene due volte di fila, quindi il difetto riguarda solo il test; integrato il comando di zoom nativo nella dashboard (camera r12, dashboard r7).

**Cosa è stato fatto:**
- Test r11 (iPhone 15): 4K diretto fisso 30 fps / 20 Mbps, 2160×3840 con audio; zoom nativo 1→3× a 4K 30 fps (con WebRTC 29 fps); la seconda registrazione sullo stesso flusso nel test è vuota.
- Prova della REC normale dalla dashboard: due registrazioni consecutive valide (17,1 MB in 8 s e 19,5 MB in 9 s, nessun errore). La REC usa il tipo `video/mp4;codecs=avc1`, il test `...avc1,mp4a.40.2`: differenza possibile ma non verificata.
- Camera r12: comando `zoom` (nativo, clamp a min/max della traccia), stato con `zoom {native, min, max, cur}`, ripristino dello zoom dopo la riapertura della camera. Dashboard r7: pannello Zoom (slider + 0,5×, 1×, 2×, 3×, 5×), attivo solo se la camera lo espone. Provato in Chromium con zoom simulato (camera + dashboard in simulazione locale): comandi e stato corretti.

**Decisioni prese:**
- Contesto: serviva decidere come fornire lo zoom.
- Decisione: zoom nativo dove il browser lo offre (iPhone con Safari recente: 0,5-10×); sull'XR e dove manca il pannello resta disattivato con un avviso.
- Alternative scartate: zoom digitale su canvas a 4K (19-20 fps, non regge); registrare via canvas (richiede un percorso di registrazione diverso).
- Da rivedere se: serve lo zoom anche sull'XR (iOS 16): andrebbe fatto digitale e solo a 1080p, con un percorso di registrazione su canvas.

**File consegnati/modificati:** `docs/camera.html` (r12), `docs/dashboard.html` (r7), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 12:40] Test zoom r10 su iPhone 15: causa probabile del registratore vuoto e limite del 4K

**Riepilogo:** con un flusso della camera nuovo per ogni prova tutte le registrazioni sono valide; il ritaglio digitale regge a 30 fps in 1080p ma non in 4K (19-20 fps), lo zoom nativo a 1080p è perfetto; preparato il test r11 con registrazione diretta (senza canvas) anche in 4K.

**Cosa è stato fatto:**
- Risultati r10 (iPhone 15, iOS 18.7, Safari 27.2): 1080p 1×, 2× digitale e NATIVO 1→3×: 30 fps, file validi (13,9 / 5,8 / 17,7 Mbps). 4K con canvas: 19,7 / 19,1 / 18,6 fps (disegno 18-19 ms), file validi 13-17 Mbps. Due prove sullo stesso flusso di seguito, la seconda senza audio: file valido.
- **Bug (registratore senza dati sulla seconda prova con audio sullo stesso flusso):** la causa più probabile è l'audio del microfono già usato da un registratore precedente sullo stesso flusso; con flusso nuovo, o senza audio, funziona. Non ancora provata la seconda registrazione con audio sullo stesso flusso in modalità diretta (come la REC normale): è nel test r11.
- **Decisione provvisoria:** per lo zoom dalla dashboard sull'iPhone 15 si usa lo zoom nativo; il digitale a 4K non regge i 30 fps e resta solo un ripiego a 1080p (XR).

**File consegnati/modificati:** `docs/camera.html` (r11), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 12:10] Test zoom su iPhone 15: causa del blocco e dati su zoom nativo e 4K

**Riepilogo:** letti i log del test zoom (camera r9) sull'iPhone 15: lo zoom nativo funziona a 30 fps, ma il registratore produce file vuoti dalla seconda prova sullo stesso flusso della camera; il 4K con ritaglio su canvas si ferma a circa 22 fps. Preparata la camera r10 per isolare la causa.

**Cosa è stato fatto:**
- **Zoom nativo (Safari 27.2, iOS 18.7):** accettato e seguito durante la ripresa: da 1× a 3× in 6 s, zoom finale 2,96×, 29,9 fps, nessun fotogramma scartato. Intervallo zoom 0,5-10×.
- **1080p con ritaglio digitale:** 30 fps stabili, disegno 3,4 ms, 20-28 Mbps; la prova 1× è registrata e riproducibile.
- **4K con ritaglio digitale (canvas):** solo circa 22 fps (sorgente 22 fps, disegno 17 ms, intervalli p95 55 ms) anche a 1×: sull'iPhone 15 il ritaglio su canvas a 4K non regge i 30 fps. 4K 1× registrato: 9 MB in 6 s (12,6 Mbps).
- WebRTC: nella prova 4K + anteprima il registratore non ha prodotto dati e le statistiche in invio sono a zero (limitazione "bandwidth"), coerente con il registratore fermo.

**Bug: registratore senza dati dalla seconda prova sullo stesso flusso**

**Sintomo:** la prima prova dopo ogni apertura della camera registra bene; le successive sullo stesso flusso hanno file vuoto e `stop` che non arriva (timeout a 6 s), pur disegnando 30 fps.
**Causa:** non accertata. Sospetti: audio del microfono già usato da un registratore precedente (r8 senza clone e r9 con clone danno lo stesso esito), oppure stato del flusso della camera dopo la prima registrazione.
**Fix applicato:** nessuno definitivo. Camera r10: ogni prova apre un flusso nuovo, e due prove finali sullo stesso flusso (con audio, poi senza audio) per isolare la causa. Da verificare sull'iPhone 15.

**Impatto sul prodotto:** zoom comandato dalla dashboard = nativo dove il browser lo offre (iPhone con Safari recente), digitale su 1080p come ripiego (XR). A 4K il digitale non regge a 30 fps. Se la registrazione ripetuta sullo stesso flusso fallisce anche fuori dal test, serve capire come lo evita la REC normale (che registra direttamente il flusso della camera).

**File consegnati/modificati:** `docs/camera.html` (r10), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 11:50] Primo test sull'iPhone 15: log arrivati, zoom nativo, test zoom bloccato

**Riepilogo:** i log dell'iPhone 15 e dell'iPad arrivano nella tabella `gdc_dev_logs` e li leggo direttamente; sull'iPhone 15 (iOS 18.7, Safari 27.2) il browser offre zoom nativo, torcia e fuoco; il test zoom si è bloccato alla seconda prova e ho aggiunto una diagnosi per fase (camera r9).

**Cosa è stato fatto:**
- Verificata la scrittura vera dei log: sessioni di camera (iphone15) e dashboard presenti in tabella, lette con SQL.
- **Scoperta:** su iPhone 15 con Safari 27.2 le capacità della traccia includono `zoom` da 0,5 a 10, `torch`, `focusDistance` (min 0,15) e `whiteBalanceMode` manuale; `applyConstraints({advanced:[{zoom:2}]})` accettato e riportato nelle impostazioni. Non vale per l'XR (iOS 16, nessuno di questi controlli): lì resta lo zoom digitale.
- Prova 1 del test zoom (1080p, 1×): OK, 30 fps, intervalli p95 34 ms, 14,2 MB per 6 s (19,8 Mbps), file mp4 riproducibile con audio.

**Bug: test zoom fermo alla seconda prova**

**Sintomo:** dopo la prima prova nessuna riga per oltre 7 minuti; la pagina resta viva (stato inviato ogni 30 s).
**Causa:** non accertata. Sospetti: `play()` della seconda sorgente o `stop` del registratore che non si risolvono, oppure la traccia audio riusata dal registratore precedente.
**Fix applicato:** camera r9 con fasi registrate, timeout su play, stop e riproduzione, limite di durata per prova, traccia audio clonata per ogni prova, e nuova prova "zoom NATIVO 1×→3×". Provato solo in Chromium di prova (non riproduce il blocco): da verificare sull'iPhone 15.

**File consegnati/modificati:** `docs/camera.html` (r9), `documento-sessione-video-system-gdc-studio.md`.

---

### [2026-11-15 10:30] Direzione di prodotto, limiti di rete, modalità Base/Avanzata e log su Supabase

**Riepilogo:** valutato il mercato e il valore dell'idea (punti di forza: nessuna installazione, multi-dispositivo, file sul dispositivo madre con cartella a scelta), definiti i limiti di rete da affrontare e realizzata la modalità Base/Avanzata con invio facoltativo dei log a una tabella Supabase letta da Claude.

**Cosa è stato fatto:**
- Ricerca di app esistenti: Final Cut Camera + Live Multicam su iPad (gratis, fino a 4 angoli, richiede Final Cut Pro per iPad), Blackmagic Camera (gratis, multi-telefono Android), Unison (Apple, gratuita con acquisti in-app), MultiCameraSync (solo iPhone), Switcher Studio, Mevo Multicam, Camerama, Canon Live Switcher, 1Take Pro in beta. Prezzi e limiti non verificati.
- Valutazione di fattibilità e limiti: Safari non dà fuoco/zoom/esposizione reali; il Pro (4K, slow-mo) richiede probabilmente app nativa; il cloud e il TURN sono costi reali. Consigliato un confronto di 1-2 giorni con Unison e Final Cut Camera prima di investire in grafica/prodotto.
- Analisi dei limiti di rete: comandi via Supabase ok su qualsiasi rete; anteprima tra reti diverse richiede un server TURN (oggi solo STUN); i file voluminosi viaggiano meglio in diretta sulla stessa rete; Wi-Fi con isolamento dei client; iPad Safari non sceglie cartelle. Action cam (GoPro/Insta) da browser solo su PC Chrome/Edge, rimandate.
- Rigenerati i link di abbinamento (canale nuovo) per la prova con iPad (dashboard) e iPhone 15 (camera), perché il file con i vecchi link era andato perso. Non verificato quale versione serve GitHub Pages: il ramo `main` contiene solo il commit iniziale.
- Creata la tabella `gdc_dev_logs` (RLS: solo insert per la chiave pubblica; pulizia a 7 giorni); verificato con ruolo anon. Nuovo `docs/dev.js` con interruttore Base/Avanzata e invio a lotti; camera r8 e dashboard r6 lo usano. Test in browser di prova ok.

**Decisioni prese:**
- Contesto: evitare il giro "aggiorno, apro, provo, copio i log, incollo".
- Decisione: modalità Base/Avanzata unica per tutta la web app; in Avanzata i log possono andare in `gdc_dev_logs` e li leggo con gli strumenti Supabase. Resta a carico dell'utente premere i pulsanti sui dispositivi e ricaricare la pagina.
- Alternative scartate: nessun canale diretto verso i dispositivi (non possibile dalla sandbox); nessun invio automatico dei log in modalità Base.
- Da rivedere se: il prodotto diventa pubblico (servono account per utente al posto della chiave pubblica condivisa) o il progetto Supabase viene usato per altro.

**File consegnati/modificati:** `docs/dev.js` (nuovo), `docs/camera.html` (r8), `docs/dashboard.html` (r6), `documento-sessione-video-system-gdc-studio.md`; tabella `gdc_dev_logs` nel progetto Supabase.

**Impatto su Vision/Pipeline:** aggiunta la direzione di prodotto alla Vision; nuovo Step 10; note su Step 6.

---

### [2026-10-16 09:00] Test dello zoom digitale

**Riepilogo:** richiesto uno zoom comandabile dalla dashboard; sull'XR non esiste zoom nativo nel browser, quindi si valuta lo zoom digitale (ritaglio su canvas) con un pulsante di test sulla camera (r7) che scrive tutto nel registro avanzato.

**Cosa è stato fatto:**
- Risposta all'utente: zoom ottico non disponibile (già verificato: nessun vincolo zoom in Safari 16.3); possibile zoom digitale; in 4K un ritaglio 2× resta 1080p reale; costi: prestazioni, calore, audio da verificare.
- Camera r7: pulsante "Test zoom digitale". Controlla lo zoom nativo, poi registra 6 prove da 6 s (1080p 1×/2×; 4K 1×/2×/2× con anteprima WebRTC locale/zoom animato 1×→3×) misurando fps, tempi di disegno, regolarità, longtask, dimensione e riproducibilità del file, tracce audio. Riapre la camera alla fine.
- Verificato in Chromium (camera finta a 20 fps): il test gira e riapre la camera. Soglie di esito: fps ≥ 27, p95 intervalli ≤ 70 ms.

**Decisioni prese:**
- Contesto: l'utente vuole lo zoom dalla dashboard.
- Decisione: prima un test sull'XR, poi l'integrazione solo se regge.
- Da rivedere se: il test mostra fps bassi, surriscaldamento o audio non sincronizzato.

**File consegnati/modificati:** `docs/camera.html` (r7), `documento-sessione-video-system-gdc-studio.md` (versione 9).

---

### [2026-10-15 17:40] Batteria reale tramite Comandi

**Riepilogo:** la batteria arriva alla dashboard da Comandi (POST REST a Supabase Realtime), con ora della misura; aggiunta l'automazione all'apertura di Safari come lettura iniziale (camera r6).

**Cosa è stato fatto:**
- Camera r6: evento `battery` ricevuto dal canale (solo se l'id coincide), valore salvato in localStorage con l'ora e inviato nello stato; pulsanti per copiare i dati del comando e per provare l'invio dal browser.
- Dashboard: mostra "misurata alle HH:MM" accanto allo stato di carica.
- Verificato in simulazione locale: evento accettato per l'id giusto, ignorato per un altro id.

**Decisioni prese:**
- Contesto: la pagina non può leggere la batteria (nessuna API in Safari 16.3).
- Decisione: lettura iniziale con un'automazione "all'apertura di Safari" invece di un'icona che apre il link con il livello; stesso comando delle soglie.
- Alternative scartate: link con parametro `bat` (richiede aprire la camera da quell'icona).
- Da rivedere se: l'automazione all'apertura di Safari chiede conferma su iOS 16.3.1.

**File consegnati/modificati:** `docs/camera.html` (r6), `docs/dashboard.html`, `documento-sessione-video-system-gdc-studio.md` (versione 8).

---

### [2026-10-15 17:10] Time-lapse scattoso: nuova creazione del video

**Riepilogo:** il video del time-lapse web risultava più scattoso del nativo; corretta la cadenza di creazione del video (camera r5).

**Cosa è stato fatto:**

**Bug: video time-lapse scattoso**

**Sintomo:** rispetto al nativo il movimento appare a scatti.
**Causa:** nella creazione del video ogni immagine veniva letta, decodificata e disegnata, e solo dopo si attendeva 1/30 s. La creazione è durata circa 9 s per 145 immagini (attesi 4,8 s), con tempi tra fotogrammi irregolari. Causa dedotta dai tempi del registro, non misurata fotogramma per fotogramma.
**Fix applicato:** immagini decodificate 6 in anticipo; ogni fotogramma disegnato alla scadenza esatta e inviato al video con `requestFrame` (se disponibile). Se una scadenza è mancata, il video aspetta quella immagine invece di saltarla. Verificato in Chromium (80 immagini, video creato); da verificare sull'XR.

**File consegnati/modificati:** `docs/camera.html` (r5), `documento-sessione-video-system-gdc-studio.md` (versione 7).

---

### [2026-10-15 16:20] Prova del time-lapse sull'XR e specifiche

**Riepilogo:** il time-lapse automatico è stato provato sull'XR con esito positivo (video creato e salvato in Foto) e sono state ricavate dal registro le specifiche per scegliere il ritmo nelle riprese successive.

**Cosa è stato fatto:**
- Analisi del registro avanzato: modalità automatica, fps 30, JPEG 0,92, 1080×1920; 145 immagini in 72 s (una ogni 0,5 s, nessuna saltata, nessun errore); video di 4,8 s (×15), 19 MB, creazione in 9 s.
- Formula per regolarsi: velocità = intervallo × fps; intervallo = durata reale ÷ (durata video voluta × fps). Tabella di riferimento fornita all'utente (0,5 s ×15, 1 s ×30, 2 s ×60, 5 s ×150).
- Confermato dal registro che l'anteprima 720p dell'XR ora applica i parametri (fix r4) e che REC di tre telefoni insieme funziona.
- Osservazioni aperte: la pagina camera in background silenzia la camera e il telefono risulta offline (serve primo piano e blocco automatico "Mai"); i tre telefoni partono tutti con il nome "cam1" (da rendere unici); il PC risulta circa 0,67 s indietro rispetto ai telefoni.

**Decisioni prese:**
- Contesto: l'utente ritiene possibile che il ritmo di scatto fosse troppo alto.
- Decisione: nessuna modifica al codice; per ritmi più lenti si usa la modalità manuale. L'automatica resta com'è (emula iPhone: raddoppio dopo 10 minuti).
- Da rivedere se: i time-lapse lunghi riempiono il buffer o l'aspetto non convince (valutare qualità "Normale" o app nativa).

**File consegnati/modificati:** `documento-sessione-video-system-gdc-studio.md` (versione 6).

---

### [2026-10-15 15:35] Time-lapse e anteprime live nella home

**Riepilogo:** dal registro avanzato della seconda prova (anteprima, REC, schermo nero e avvio automatico funzionano) si passa al time-lapse integrato in dashboard e camera e alle anteprime live nella home.

**Cosa è stato fatto:**
- Analisi del registro avanzato inviato dall'utente: anteprima in WebRTC diretta (host→host, RTT 5-15 ms, circa 20 fps, circa 2,4 Mbps), REC da 17 s con 16 pezzi e 41,9 MB (20 Mbps), schermo nero attivo e disattivato con conferma, avvio automatico della camera riuscito (2,5 s).
- Camera r4 e dashboard r4: time-lapse (automatico come iPhone e manuale), anteprime "mini" e "full", campionamento dei messaggi di stato nel registro (1 su 15), archivio IndexedDB v2 con le immagini del time-lapse.

**Bug: Anteprima senza limite di banda**

**Sintomo:** nel registro della camera: "setParameters: parameters are not valid"; l'anteprima viaggiava a circa 2,4 Mbps in 1080p invece di 720p a 1,5 Mbps.
**Causa:** non accertata; probabilmente i parametri venivano impostati prima della negoziazione WebRTC.
**Fix applicato:** parametri applicati dopo la creazione dell'offerta, con riprova senza frame rate massimo; da verificare nel prossimo registro.

**Decisioni prese:**
- Contesto: il time-lapse è la modalità più usata ma non era ancora in dashboard (solo nella pagina di test). Decisione: anticiparlo rispetto al trasferimento dei file. Alternative scartate: lasciarlo dopo il trasferimento. Da rivedere se: la creazione del video sul telefono non funziona su iOS 16.3.
- Contesto: anteprime nella home. Decisione: qualità "mini" (360p, 500 kbps) in home e "full" (720p, 1,5 Mbps) nel dettaglio, con interruttore per spegnerle.

**Osservazione:** l'orologio del telefono risulta circa 0,6 s avanti rispetto a quello del PC (età dei messaggi di stato negativa): da tenere presente per sincronizzare le camere.

**File consegnati/modificati:**
- `docs/camera.html`, `docs/dashboard.html`, `docs/rt.js`
- `docs/PIPELINE.md`, `documento-sessione-video-system-gdc-studio.md`

**Impatto su Vision/Pipeline:** Step 7 (time-lapse) in corso; il trasferimento dei file (Step 6) resta il prossimo passo.

---

### [2026-10-15 14:42] Prova con dispositivi veri, correzioni e registro attività avanzato

**Riepilogo:** la prova con XR e telefono personale conferma comandi, stato e salvataggio in galleria; corretti identità e archivio della camera e aggiunto un registro attività avanzato (dashboard e camera) per il debug.

**Cosa è stato fatto:**
- Esito della prova: REC/STOP dalla dashboard ok, file salvato nella galleria dell'XR, stato e impostazioni ok, anche con un secondo telefono (quello personale).
- Camera r2: archivio IndexedDB con riapertura automatica e ripiego in memoria; identità da link (`~id`), memoria locale e cookie; registro attività con copia; conferma (ack) dei comandi; messaggi sullo stato delle tracce e di WebRTC; schermo nero più robusto, con stato visibile in dashboard.
- Dashboard r3: registro attività avanzato (nascosto, con Copia e Svuota) che include anche il registro della camera; pulsante Copia nel registro base; banner "Stesso telefono?" con unione; pulsante "Copia link di questa camera".
- `rt.js`: link con id camera fisso e registro del traffico (tx/rx, presenza, stato).

**Bug: Camera duplicata alla riapertura del link**

**Sintomo:** riaprendo il link la dashboard crea una nuova camera invece di riconoscere lo stesso telefono.
**Causa:** non accertata. Ipotesi: il link viene aperto in un browser interno di un'app (Messaggi/WhatsApp ecc.) con memoria separata da Safari, oppure la memoria locale non è persistente.
**Fix applicato:** identità fissabile dal link (per camera), copia nel cookie, banner di unione in dashboard; da verificare con il registro avanzato.

**Bug: "Archivio non disponibile: InvalidStateError"**

**Sintomo:** sulla camera riaperta l'archivio risulta non disponibile.
**Causa:** non accertata. Ipotesi: connessione IndexedDB chiusa da Safari (sfondo, ripristino pagina) oppure contesto senza archivio.
**Fix applicato:** riapertura automatica e nuovi tentativi, ripiego in memoria con avviso; da verificare.

**Bug: Tasto schermo nero non funzionante**

**Sintomo:** dalla dashboard lo schermo del telefono non diventava nero.
**Causa:** non accertata (nel test simulato funzionava).
**Fix applicato:** overlay forzato con stile diretto, ack del comando con dettagli (dimensioni e stile calcolato), stato visibile in dashboard; da verificare.

**Decisioni prese:**
- Contesto: ordine dei prossimi passi. Decisione: prima i fix, poi il trasferimento dei file al PC, poi il time-lapse (confermato valido: il time-lapse userà lo stesso invio dei pezzi).
- Contesto: duplicati di camere. Decisione: proporre l'unione (impronta del dispositivo + camera offline) invece di unire in automatico. Alternative scartate: unione automatica (rischio con telefoni dello stesso modello). Da rivedere se: l'impronta risulta troppo debole.

**File consegnati/modificati:**
- `docs/camera.html`, `docs/dashboard.html`, `docs/rt.js`
- `documento-sessione-video-system-gdc-studio.md`, `docs/PIPELINE.md`

**Impatto su Vision/Pipeline:** Step 5 (canale) segnato come completato; note aggiunte agli Step 3 e 4.

---

### [2026-10-15 14:20] Dall'idea ESP32 alla dashboard con camere reali via Supabase

**Riepilogo:** dall'idea iniziale di cinque camere ESP32 si è arrivati a un sistema con iPhone XR come camera dal browser, test completi sul telefono e una dashboard collegata alle camere con Supabase Realtime, in attesa della prova con i dispositivi veri.

**Cosa è stato fatto:**
- Ricerca di componenti e prezzi; valutazione di ESP32-CAM, camere IP PoE, schede IP, moduli USB, Raspberry Pi, Android.
- Dashboard simulata (home, dettaglio camera, rinomina, REC).
- Pagina di test `docs/camera-test.html` con test completo, test approfondito, report copiabile, time-lapse automatico e manuale.
- Due test sull'XR (iOS 16.3.1) e analisi dei report.
- Pagina camera `docs/camera.html`, canale `docs/rt.js`, dashboard collegata con Supabase (progetto GDC-thumbnail-generator), anteprima WebRTC, comandi, impostazioni e schermo nero. Prova con simulazione locale riuscita.
- GitHub Pages attivato dall'utente (branch `claude/friendly-feynman-0cmnp3`, cartella `/docs`).

**Bug: Pagine in Claude senza fotocamera**

**Sintomo:** una pagina pubblicata come Artifact non può usare la fotocamera.
**Causa:** la finestra in cui gira la pagina blocca fotocamera e microfono per tutti gli spettatori.
**Fix applicato:** le pagine sono state pubblicate con GitHub Pages (verificato).

**Bug: Limite di scrittura circa 0,78 GB sull'XR**

**Sintomo:** nel secondo test la scrittura su IndexedDB si è fermata a 0,78 GB con "An internal error was encountered in the Indexed Database server".
**Causa:** non accertata (quota di Safari o pressione di memoria).
**Fix applicato:** tetto di sicurezza di 700 MB nella pagina camera; scarico continuo verso il PC ancora da implementare.

**Bug: Bitrate 4K di 9,6 Mbps invece di 40**

**Sintomo:** nella ripresa lunga a 4K il bitrate reale era 9,6 Mbps (nella prova breve era 40,3).
**Causa:** non accertata; probabilmente il bitrate è un tetto e con scena ferma scende.
**Fix applicato:** nessuno — da confermare con una scena in movimento. Da controllare anche il possibile frame rate variabile (riproduzione misurata a 28 fps).

**Decisioni prese:**
- Contesto: serviva scegliere la camera. Decisione: usare i telefoni (iPhone XR) come camere, registrando dal browser. Alternative scartate: ESP32-CAM (qualità), camere IP PoE (costo di circa 300 € per le 4K e non adatte alla dashboard), moduli CSI (non compatibili con ESP32), Raspberry Pi (non preferito dall'utente), Android con scrcpy (non disponibile). Da rivedere se: la qualità del browser non basta o serve il 1080p a 60 fps.
- Contesto: ruolo dell'ESP32. Decisione: opzionale e rimandato. Alternative scartate: ESP32 come cervello obbligatorio. Da rivedere se: servono servo, pulsante fisico o telecomando per l'app Fotocamera.
- Contesto: come far comunicare le pagine. Decisione: Supabase Realtime, canale segreto, video e file direttamente tra telefono e PC. Alternative scartate: programma sul PC con HTTPS locale (certificato da installare sull'iPhone), PeerJS (poca affidabilità), scambio manuale. Da rivedere se: si vuole evitare servizi esterni.
- Contesto: dove vanno i file. Decisione: cartella del PC (Edge) come destinazione principale, con barra di avanzamento e "sicuro da chiudere"; galleria iPad e telefono con un tocco; cloud come segnaposto.
- Contesto: batteria. Decisione: app Comandi con automazioni alle soglie indicate.
- Contesto: controllare l'XR dall'iPad (Control Nearby Devices). Decisione: accantonato (impostazione non trovata). Da rivedere se: serve cambiare modalità dell'app nativa da remoto.
- Contesto: progetto Supabase. Decisione: GDC-thumbnail-generator per ora (esiste anche GDC-DASHBOARD). Da rivedere se: si preferisce un progetto dedicato.

**File consegnati/modificati:**
- `README.md`, `documento-sessione-video-system-gdc-studio.md`
- `docs/dashboard.html`, `docs/camera.html`, `docs/rt.js`, `docs/camera-test.html`
- `docs/ARCHITETTURA.md`, `docs/PIPELINE.md`, `docs/RISULTATI-TEST.md`

**Impatto su Vision/Pipeline:** documento creato con Vision e Pipeline a step. `docs/PIPELINE.md` allineato (stati aggiornati) e il Pipeline di `docs/ARCHITETTURA.md` sostituito da un rimando.

---
