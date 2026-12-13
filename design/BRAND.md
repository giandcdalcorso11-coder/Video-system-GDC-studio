# Marchio e stile — Ciak Stuff

## Nome
- **Prodotto:** Ciak Stuff — "by GDC Stuff" (marchio dell'autore). Motto: **Gira · Dirigi · Consegna**.
- Scelto il 2026-12-06 dopo aver valutato altri nomi (es. "Cameras Stuff"). Il nome del prodotto **non contiene "GDC"**; "stuff" resta informale perché fa parte del marchio dell'autore. Priorità: costruire prima la credibilità del marchio.
- Ispirazione: il ciak del "ciak, si gira".
- **Ricerca su marchi e plagio:** fatta solo in modo superficiale sul web, **nessuna verifica ufficiale**. Da verificare a cura dell'autore: banca dati EUIPO, UIBM, disponibilità dei domini e dei nomi sugli store/social. Non considerare il nome libero finché non è verificato.
- Loghi: li disegna Gianluca. Simbolo del marchio GDC Stuff: due trattini; il logo provvisorio nei mockup è un ciak stilizzato con due barre.

## Palette (brandbook GDC Stuff)
| Nome | Valore | Uso |
|---|---|---|
| Nero caldo | `#1C1713` | sfondo tema scuro, testo tema chiaro |
| Carta | `#F5F0E8` | sfondo tema chiaro, testo tema scuro |
| Athlete blue | `#2B5F9E` | **colore principale** (pulsanti, collegamenti, accenti) — scelto il 2026-12-06 |
| Maker green | `#4A7C59` | colore secondario (macchie di luce, schermi dei telefoni) |
| Life red | `#C41E3A` (scuro: `#E04560`) | REC e avvisi |
| Sabbia | `#C8A96E` | accento caldo |
| Giallo | `#E8C547` | accento caldo |
| Legno | `#8B7355` | schermi dei telefoni nei mockup |

Accento blu leggibile: tema scuro `#8DB4E8`, tema chiaro `#2B5F9E`.

## Font
- Titoli e interfaccia: **Jost**. Testi: **Times New Roman**. (Dal brandbook anche Helvetica Neue per l'interfaccia.)
- Valutata, e per ora non adottata, un'alternativa tipo San Francisco per un aspetto più "Apple".

## Stile: Apple "Liquid Glass"
- Vetro smerigliato: sfondo semitrasparente, sfocatura (`backdrop-filter`), bordo chiaro da 1 px, riflesso interno in alto, ombra morbida.
- Macchie di colore sfocate e in lento movimento dietro il vetro.
- Header a capsula fluttuante. Pulsanti principali in vetro blu trasparente (`--pill`).
- Rispetto di `prefers-reduced-motion`.

## Tema
- **Auto / Chiaro / Scuro.** Di default segue il sistema; nell'header c'è il selettore (a segmenti su PC e iPad, un pulsante che cicla sul telefono).
- La scelta va anche nella pagina **Impostazioni** (pagina 15), insieme a notifiche, account e altro.

## Principi di interfaccia emersi
- **Dispositivi cliccabili:** ogni dispositivo (regia al centro, camere intorno) ha un riquadro in vetro che è tutto un pulsante, più una pillola-pulsante con l'etichetta. Si può cliccare sia il dispositivo sia la pillola.
- **Coerenza:** il numero di camere mostrate sul monitor della regia coincide con i telefoni "collegati" (da 2 fino a 6/8, con arrivi e distacchi casuali).
- **Arrivo di una camera:** compare il telefono con un QR semplificato che si muove come se l'utente cercasse di inquadrarlo; quando è agganciato compare la linea di collegamento e inizia il passaggio dei dati (linea animata).
- **Meno "aspetto IA":** niente testi generici; titolo-domanda ("Cosa fai in questa sessione?") e istruzione ("Tocca un dispositivo.").
- Distanze e dimensioni dei pulsanti con bersagli di almeno 44 px.
- **Schermi dei dispositivi (2026-12-07):** niente più omini. Ogni camera ha uno dei tre disegni scelti da Gianluca tra le varianti A, C ed E (`mockup/01-home/varianti-schermi/`): **A Orizzonte** (cielo, sole e colline con griglia dei terzi), **C Ciak** (il ciak che batte), **E Mirino** (interfaccia della camera su sfumatura). Il disegno è fisso per camera (camera 1 = A, 2 = C, 3 = E, poi si ripete) e il riquadro della regia mostra lo stesso disegno della camera collegata. I colori (blu, verde, legno) cambiano da camera a camera.
- **Logo (2026-12-07):** animazione da GDC Stuff a Ciak Stuff in `mockup/00-logo/`: il logo GDC Stuff vero è `GDC-CNC-2D/gdc master.svg`; le lineette ai lati di STUFF salgono, si allungano e fanno il ciak; CIAK si rivela con un lampo. Finale: CIAK, due barre e STUFF della stessa larghezza, con pesi coerenti (CIAK Jost 700 solo provvisorio, il disegno è di Gianluca).
- **Logo — angoli (2026-12-07):** angoli lievemente smussati su tutto il logo Ciak Stuff, lineette e monogramma compresi. Tinte unite previste: nero, carta, blu Athlete, verde Maker, giallo, sabbia. Caricamenti dell'app: *Si allungano e battono* (pagine) e *Barra di caricamento* a lineette (download e invii).

- **Nell'app non si nomina DaVinci Resolve** (2026-12-10, Gianluca): niente riferimenti a software di montaggio specifici nei testi dell'app e della Home; si dice "pronti per il montaggio". Restano solo l'esportazione CSV dei segnali.


## Personalizzazione dei colori (idea, 2026-12-13)
Sezione «Personalizzazione» nelle Impostazioni, solo con account e Pro/pass: l'utente sceglie **3 colori** (principale, secondario, terziario). Oggi: blu, sabbia e bianco. Il resto dell'app si ricalcola da ruoli, non da colori fissi per sezione. Dettagli e ruoli in discussione (vedi sessione Grafica): principale = azioni e selezione, secondario = superfici e sfondi morbidi, terziario = accenti (badge, evidenziazioni); restano fissi i colori di sistema (REC rosso, ok verde, avvisi, errori) e i neutri dei temi chiaro/scuro.

## Linguaggio generico: camere e regia (2026-12-13)
Le camere non sono solo telefoni (in futuro anche orologi e altri dispositivi) e la regia non è solo un PC. Nei testi si scrive «camera/camere», «regia», «dispositivo/dispositivi»; «telefono», «PC» e «iPad» si usano solo dove descrivono una cosa vera e specifica (per esempio una guida di sistema operativo). Eccezione: i nomi interni di azioni e campi (`comandi-telefoni`, `pc`, ecc.) non si vedono e restano. Passate già fatte: Home, Nuova sessione. Da fare: Regia, Aggiungi camera, Dettagli camera, File, Fine sessione, Collegamento, Camera in ripresa, Invio file, Le mie sessioni, Impostazioni, Accesso.
