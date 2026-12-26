# Contratto delle schermate (versione 0.1, sessione Grafica)

Versione di lavoro del contratto proposto dalla sessione Sistema. Da confermare. Quando è confermato va in `docs/ui/CONTRATTO.md`.

## Regole generali

1. **File.** `docs/ui/tokens.css` (colori, font, raggi, vetro, sfere, temi), `docs/ui/componenti.css` (pulsanti, interruttori, campi, intestazione), `docs/ui/ciak-ui.js` (motore e ponte con l'app, uguale per tutte le schermate), e un file per schermata `docs/ui/NN-nome.html`. Lo stile che è solo di una schermata resta nella schermata.
2. **Una schermata, un file, una sola logica.** Il file contiene i layout per PC, iPad e telefono e ne mostra uno in base alla larghezza (media query). Non sono tre file e non c'è logica duplicata. Gli attributi `data-ciak-*` sono uguali in tutti i layout, quindi l'app non deve sapere quale è visibile.
3. **Tema.** `?tema=scuro|chiaro|auto` oppure classe `th-dark` / `th-light` sul `body`. Il dispositivo si può forzare con `?disp=pc|ipad|telefono` (serve solo per le prove).
4. **Nessuna dipendenza esterna.** Solo `tokens.css`, `componenti.css`, `ciak-ui.js` e i font Jost in `docs/ui/font/`.

## Aggancio

- `data-ciak-action="nome"`: ogni elemento che l'utente tocca. Il payload sta in `data-ciak-payload='{"id":2}'` oppure lo scrive la schermata.
- `data-ciak-bind="nome"`: ogni testo o numero che l'app può cambiare. Il valore va nel testo dell'elemento.
- Liste: l'app manda un elenco (`liste.camere = [{...}, ...]`) e la schermata disegna una scheda per ogni elemento, con il proprio aspetto. L'elemento che contiene la lista ha `data-ciak-list="camere"`. I campi di ogni elemento sono documentati sotto.

## Messaggi (postMessage, stesso dominio)

Il messaggio dell'app ha `ciak:"stato"`. L'app scarta i messaggi senza `ciak`.

Dalla schermata all'app:
- `{ciak:"pronto", schermata:"06-regia", azioni:[...], bind:[...], liste:[...]}` appena caricata, con l'elenco di ciò che sa fare.
- `{ciak:"azione", action:"rec-tutte", payload:{...}}` a ogni tocco.
- Ogni messaggio ha `v: 1` (versione del contratto).

Dall'app alla schermata:
- `{ciak:"stato", bind:{...}, liste:{camere:[...]}, tema, dispositivo}`. Si può rimandare in qualsiasi momento: la schermata aggiorna solo ciò che c'è. Un bind mancante non cancella il testo; una lista mancante non cambia la lista.

**Due modi.** Finché non arriva il primo `stato`, la schermata è in *prova*: tutto funziona da solo con dati d'esempio (come i mockup). Dal primo `stato` è in *app*: le azioni «di servizio» (REC, termina, aggiungi…) non fanno più nulla in locale, mandano solo il messaggio e l'aspetto cambia solo con `stato`. Le azioni «solo aspetto» (cambio tema, aprire un pannello, scegliere la vista) restano locali e vengono comunque segnalate.

## Pulsante profilo nell'header (al posto del pallino del tema)
In tutte le pagine interne, in alto a destra, il pallino del tema è sostituito dal **pulsante del profilo**: azione `profilo` (l'app decide: con account apre il profilo/«Il tuo spazio», senza account porta all'accesso). Bind facoltativo `account-iniziale` (una lettera, mostrata nel cerchio; senza bind c'è l'icona della persona). Non c'è nelle pagine di accesso e nuova password. Il tema si cambia solo da Impostazioni › Aspetto (`scegli-tema`); l'azione `cambia-tema` non esiste più nelle pagine interne (resta solo nella Home).

## Logo al centro dell'header (tutte le pagine interne)
In ogni pagina interna il logo diventa la freccia «indietro» a sinistra e dopo l'animazione ricompare al centro dell'header: azione `home` (porta alla Home). Sta in tutti i layout, anche nell'header con «?» (iPad e wide).

## Finestre: si chiudono anche toccando fuori
Ogni finestra (`role="dialog"`: «Il tuo spazio», Aggiungi camera, Dettagli camera, menu della camera) si chiude toccando o cliccando fuori. Il motore tocca il «Chiudi» della finestra (quindi parte la stessa azione `chiudi`, o il pulsante locale), oppure il pulsante che l'ha aperta. Nell'editor dei preset non succede (non c'è «Chiudi»), per non perdere la bozza. Nessuna azione nuova: se l'app apre le finestre da sé deve solo gestire `chiudi` come già fa.

## 01 · Home

Tre layout (PC, iPad, telefono) nello stesso file, scelti dalla larghezza, con la stessa logica. La pagina si adatta alla larghezza con un ingrandimento proporzionale.

Azioni di servizio (l'app le gestisce)
- `scegli-regia`: tocco sul portatile al centro. `scegli-camera` `{n}`: tocco su un telefono.
- `inizia-sessione`, `entra-con-codice`, `accedi`.
- `apri-sessione` `{id}`: riga dello storico. `vedi-tutte-le-sessioni`.
- `usa-preset` `{id}`, `salva-preset` `{preset}` (dall'editor della Home: `preset` è la bozza piatta `{id?, name, info, loc, cam, col, main, res, rec, conf, stat, pc, del, view}`; dalla schermata 05: `{preset:{nome, info, valori}}`, l'app accetta entrambe), `duplica-preset` `{id}`, `elimina-preset` `{id}`.
- `impostazioni`, `esci`, `come-funziona`, `aiuto`, `privacy`, `termini`.

Azioni solo aspetto (restano locali, segnalate): `apri-il-mio-spazio`, `chiudi-il-mio-spazio`, `apri-preset` `{id}`, `nuovo-preset`, `indietro-preset`, `preset-campo`, `cambia-tema` `{tema:auto|light|dark}` (selettore a tre posizioni con icone), `rivedi-apertura`, `esempio-account`.

Con il bind globale `admin` = `si` compare un secondo badge «Titolare» accanto al piano (Home › «Il tuo spazio»; Impostazioni › Account, riga «Piano»); con `no` o assente sparisce. Nessun indicatore sull'avatar.

Nel pannello «Il tuo spazio», sotto la riga del piano (`account-piano`), con il bind `pass-stato` = `da-attivare` compaiono il pulsante «Attiva pass» (azione `attiva-pass`, senza payload, non locale) e l'avviso che il tempo non si può fermare; con `attivo` o `nessuno` non compare nulla (il tempo che manca lo scrivi tu in `account-piano`).

Bind: `account-nome`, `account-iniziale`, `account-piano`, `account` (`si` o `no`, decide se la schermata mostra l'account o «Accedi»), `colori-modificabili` (`si` se ha account e Pro/pass: nell'editor dei preset si può scegliere il colore, altrimenti è quello dell'app).
Liste: `storico` (`id`, `titolo`, `quando`, `dettaglio`; senza `titolo` la riga mostra `quando` e `dettaglio`); `preset` (`id`, `nome`, `info` (testo facoltativo), `valori`: oggetto con gli altri campi dell'editor: `loc`, `cam`, `col` (indice del colore), `main` (`Video`|`Foto`|`Time-lapse`|`Rallentatore 2×`: il pulsante di avvio in primo piano, gli altri modi restano disponibili), `res` (`720p`|`1080p`|`4K`), `rec`, `conf`, `stat`, `pc`, `del` (spunte vere/false), `view` (`Automatico`|`Singola`|`Scorrimento`|`Personalizzato`)).
Stati: apertura animata, senza account, con account, pannello «Il tuo spazio», editor del preset, nessun dispositivo scelto, regia scelta, camera scelta.
Dati d'esempio che compaiono finché l'app non manda lo stato: «Chiara M.», tre preset, quattro sessioni nello storico.

## 02 · Accesso e registrazione

File `02-accesso.html`. Quattro layout (PC, wide per iPad orizzontale, iPad, telefono). Due schede («Accedi» e «Crea account»), email e password nello stesso modulo, «Mandami il link» (accesso senza password), poi accesso con Google e Apple, campo «Hai un codice invito?» con i sei esiti e «Continua senza account».

Azioni di servizio (l'app le gestisce)
- `accedi` `{email, password, modo:'accedi'}`: con email e password (i due campi sono sempre visibili). `crea-account` `{email, password, consenso, modo:'crea'}`: con la password, `consenso` = spunta di privacy e termini (obbligatoria per creare).
- `manda-link` `{email, modo:'accedi'|'crea', consenso}`: link via email (senza password); è il pulsante «Mandami il link» sotto «Accedi»/«Crea account». Nella scheda «Crea account» il `consenso` va controllato.
- `accedi-google`, `accedi-apple`.
- `password-dimenticata` `{email}`, `reinvia-link` `{email}`.
- `usa-codice-invito` `{codice}`.
- `continua-senza-account`, `aiuto` (anche il pallino «?» dell'header iPad), `indietro`.

Solo aspetto (locali, segnalate): `scheda` `{scheda:'accedi'|'crea'}`, `cambia-email`, `apri-codice`, `cosa-include-pro`, `cambia-tema` (solo PC e telefono).

Bind (l'app guida la schermata, tutti facoltativi): `fase` (`form` o `link-inviato`), `scheda` (`accedi` o `crea`: vale come scheda iniziale e ogni volta che l'app cambia valore; se l'app lo manda uguale a ogni stato, la scelta dell'utente non viene sovrascritta), `errore` (testo rosso sopra il pulsante: password sbagliata, email non valida…), `codice-esito` (`valido`, `non-valido`, `scaduto`, `gia-usato`, `troppi-tentativi`; apre il campo del codice e mostra il messaggio e la riga di spiegazione standard), `email` (valore del campo e testo di «Abbiamo mandato un link a…»).
Stati: modulo (email + password + link), «Crea account» (con la spunta del consenso), link inviato, errore, i sei esiti del codice invito.

## 05 · Nuova sessione

Quattro layout nello stesso file (PC, wide per iPad orizzontale, iPad, telefono). Due fasi: `form` (crea) e `pronta` (QR e codice, camere che entrano).

Azioni di servizio
- `crea-sessione` `{nome, preset, comandi, conferma, impostazioni}` (`preset` è l'`id` del preset o `null`; `impostazioni` = `{main, res (720p|1080p|4K), cmd, conf, stat, pc, del, view, rec}`, stessi nomi dei `valori` dei preset; `rec` = `cmd`).
- `accetta-camera` `{id}`, `rifiuta-camera` `{id}`, `apri-regia`, `copia-link`.
- `salva-preset` `{preset:{nome, info, valori}}` (`valori` come nei preset della Home): «+ Nuovo preset» (solo con account): l'app lo salva nell'account e lo rimanda nella lista `preset`.
- `accedi`, `aiuto` (anche il pallino «?» dell'header iPad), `indietro`.

Solo aspetto (locali, segnalate): `personalizza`, `spunta` `{voce}` (cmd, conf, stat, pc, del), `scegli-modo` `{modo}`, `scegli-qualita` `{qualita}`, `scegli-vista` `{vista}`, `nuovo-preset` (apre il mini-modulo), `annulla-preset`, `scegli-preset` `{id}`, `camere-previste`, `comandi-telefoni`, `chiedi-conferma`, `copia-codice` `{codice}`, `cambia-tema`, `esempio-account`, `esempio-arriva-camera`, `esempio-indietro`.

Bind: `fase` (`form` o `pronta`, decide quale parte si vede), `nome-sessione` (campo di testo), `codice-sessione`, `camere-n`, `camere-max`.
Bind aggiuntivo: `account` (`si`/`no`: mostra i preset e «+ Nuovo preset» solo con `si`).
Liste: `preset` (`id`, `nome`, `nota`, `camere`: i preset dell'account; la schermata mostra sempre «Nessuno» e i quattro base `studio`, `sport`, `esperienze`, `eventi`, poi questi), `camere` (`id`, `nome`, `stato`: `collegata` o `in-attesa`).
Slot: `data-ciak-slot="qr"` (l'app svuota lo slot e ci mette il suo QR; finché non lo fa si vede un QR d'esempio).
Stati: modulo semplice, modulo personalizzato, sessione pronta senza camere, con camere in attesa, con camere collegate; senza account (i preset sono proposti solo a chi ha un account).

## Apertura della Home (animazione del logo)
Per non rifare l'apertura quando si torna indietro, la Home riproduce l'animazione solo la prima volta per scheda del browser (sessionStorage `ciak-intro`). `?intro=no` la salta sempre, `?intro=si` la forza; il clic sul logo la fa rivedere.

## 04 · Entra con codice (la camera entra in una sessione)
Layout: pc, wide, ipad, tel. Non è la pagina del codice invito/pass a ore (quella sta in Accesso, `usa-codice-invito`).
- Passi guidati dal bind `fase` (vale quando cambia): `codice` · `scansione` · `nome` (regia trovata, nome facoltativo) · `attesa` (aspetta la regia) · `collegato` · `rifiutata`.
- Azioni: `scansiona-qr` (locale: apre la scansione; l'app avvia la fotocamera nello slot `scanner`); `entra-con-codice {codice}`; `entra-con-nome {codice}`; `collegati {codice, nome}` (anche «Riprova»); `cambia-codice` (locale); `annulla-attesa` (locale); `aiuto`, `indietro`; locale `cambia-tema`.
- Bind `esito` (messaggio sotto il campo): `non-trovato` · `conclusa` · `al-completo` · `troppi-tentativi`; vuoto = nessun messaggio.
- Altri binds: `nome-sessione` (titolo del passo `nome`), `nome-camera` (campo e frase «Sei collegato come …»).
- Slot `scanner` per il video della fotocamera. «Esempio: …» solo in modo prova.

## 18 · Aiuto · 20 · Privacy e termini
(La pagina 19 «Come funziona» è stata tolta il 18/12: il link «Come funziona» della Home scorre alla sezione `#come`, senza finestra; le informazioni in più sono ora nelle schede della Home.)
Pagine di testo, layout pc, wide, ipad, tel; i testi sono nella pagina (provvisori per Privacy e termini: la pagina lo dice, da rivedere prima della pubblicazione). Nessun bind.
- Tutte: `indietro`; locale `cambia-tema`.
- 18 Aiuto (domande a fisarmonica, locali): `apri-impostazioni`, `apri-come-funziona` (l'app chiude l'Aiuto e fa scorrere la Home a `#come`; sulla camera chiude e basta).
- 20 Privacy e termini: nessuna azione oltre `indietro`.

## 05 · nota sul nome
Il campo «Nome della sessione» parte sempre vuoto: il testo «Sessione del <data di oggi>» è solo il segnaposto. `crea-sessione` manda `nome:""` se l'utente non scrive nulla (l'app mette la data di oggi).

## 05 · Nuova sessione: novità del 15/12
- La spunta «La camera è in una posizione fissa… riprende da sola» (`stat`) è attiva di default (anche nei preset base). Il percorso della cartella (`cartella-percorso`) sta accanto al pulsante «Scegli cartella»; senza bind dice «Nessuna cartella scelta».
- Bind `piano` (`pro`|`gratuito`): con `pro` niente avviso «Hai scelto funzioni Pro…», niente simbolo € sulle voci Pro e nota «Con il tuo piano puoi collegare fino a 8 camere». Con `gratuito` come prima.
- Nuova scelta «Dove arrivano i file?» nella sezione «I file»: due voci (`destinazione {dest:'cartella'|'memoria'}`, locale e segnalata) e, con la cartella, il pulsante «Scegli cartella» (`cambia-cartella`). Binds: `destinazione`, `cartella-percorso`, `cartella-stato` (testi mostrati sotto le voci).
- Secondo pulsante «Crea sessione» in fondo alla personalizzazione (stessa azione `crea-sessione`).
- Il modulo ricorda nome, preset, qualità, spunte, vista, destinazione e se «Personalizza» è aperto in `sessionStorage` (chiave `ciak-nuova`) e li ripristina al ricaricamento; si cancella quando parte `crea-sessione`.

## 06 · Regia: nuova barra «Tutte le camere» (15/12)
- **Prova r203 (26/12):**
  - **05 Nuova sessione:** «File sul computer» e «Elimina dalla camera dopo il controllo» sono spuntati di default (anche scegliendo un preset che non dice il contrario). Bind `cartella-avviso` (testo, vuoto = nascosto): riga di avviso ambra in cima alla 05 e subito sotto l'intestazione della 01 Home.
  - **12 Camera:** il tasto zoom acceso segue il bind `zoom`; l'intera riga sparisce con `zoom-disponibile` = `no`.
  - **Niente dati d'esempio in app:** 11 usa i bind `batteria`, `spazio`, `collegamento`, `nome-sessione`, `camera-nome`; 12 e 13 usano `batteria`, `spazio`, `collegamento`, `schermo` (testo facoltativo; nascosto se non arriva); i numeri e i testi senza bind restano vuoti finché l'app non li manda. `batteria` e `spazio` si possono mandare con o senza l'etichetta («64%» o «Batteria 64%»): la pagina toglie l'etichetta se c'è. In app senza lista `clip` la 13 non mostra clip d'esempio. 06/07: titolo, codice e nome sessione vuoti finché non arrivano i bind; 08: nome camera vuoto finché non arriva `nome-camera`.
  - **09, menu ⋯ di una clip:** per le clip `sulla-camera` o `errore` le voci sono «Trasferisci ora» → `trasferisci-clip {id}` e «Elimina dalla camera» → `elimina-clip {id}` (la conferma la fa l'app); per `fatto` e `da-riscaricare` restano le voci di salvataggio.
  - **13 Invio file (camera):** per le clip con `inviabile` o `eliminabile` = `si` una spunta di selezione (locale), «Seleziona tutti / Deseleziona tutti» e in fondo «Invia alla regia» → `invia-file {ids}` (solo le selezionate `inviabile`; disattivato senza selezione o con `regia-collegata` = `no`) e «Elimina» → `elimina-file {ids}` (solo le selezionate `eliminabile`).
  - **06 Regia, scheda camera:** ogni scheda ha tutti i comandi della camera: dettagli (nome), comandi sulla camera, modo (video/slow motion/time-lapse → `modo`/`rallentatore`), foto, scatto perpetuo, REC/STOP, torcia, qualità (Standard / Alta 4K → `qualita-camera {id, qualita}`), zoom (`zoom-camera`), trasferimenti. I tasti vanno a capo secondo la larghezza del riquadro.
- **Prova r201 (24/12):**
  - **Zoom per camera:** su ogni scheda una riga di tasti 0,5× / 1× / 2× / 3× → `zoom-camera {id, valore}`; il 0,5× compare solo con `zoom-min` ≤ 0,5 nella lista `camere`; il tasto acceso è quello vicino a `zoom`; la riga sparisce con `zoom-disponibile` = `no`. La ghiera di «tutte» parte da 0,5 con il bind `zoom-tutte-min` = 0.5 (compare il tick «0,5»). Dettagli (08): i passi scendono fino a `zoom-min` (bind). Camera (12): tasto 0,5× accanto a 1/2/3 con il bind `zoom-min` ≤ 0,5 → `zoom {valore:0.5}`.
  - **Popup della barra** (impostazioni di sessione, scatto perpetuo, info): fondo chiaro/scuro del tema con testo a contrasto; il pannello impostazioni è ancorato sopra il pulsante «Impostazioni» a destra, scorrevole se alto; sotto i 1200 px (iPad, telefono) è un foglio dal basso sopra la barra.
  - **Segnale «Foto ✓»:** il tasto Foto della barra diventa verde con una spunta e un breve alone per ~1,4 s (si annuncia anche ai lettori di schermo); è locale, parte insieme a `foto-tutte`.
- **Aggiunte del 24/12 (r193):**
  - **Torcia:** su ogni scheda camera, pulsante «Torcia» (interruttore) → `torcia {id, on}`, visibile solo se la camera ha `torcia-disponibile` = `si`, stato da `torcia` (`si`|`no`). Nella barra, accanto al selettore Standard 1080p / Alta 4K, pulsante tondo «Torcia di tutte le camere» → `torcia-tutte {on}`, visibile solo con il bind globale `torcia-tutte-disponibile` = `si`, acceso con `torcia-tutte` = `si`.
  - **Scatto perpetuo:** se almeno una camera sta scattando (`scatto-perpetuo` = `si` in una camera) il pulsante della barra diventa «stop» (quadrato) e manda `scatto-perpetuo-tutte {on:false}`; altrimenti è il ▶ che manda `{on:true}`.
  - **Zoom:** la ghiera manda `zoom-tutte {valore}` anche durante il trascinamento (al massimo una volta ogni 120 ms, con l'ultimo valore) e alla fine.
  - **Impostazioni della sessione:** pulsante (icona a cursori) nella sezione «Altro» della barra: azione `impostazioni-sessione` (locale, apre/chiude il pannello; si chiude anche toccando fuori). Il pannello usa le azioni già esistenti: `modo-trasferimento {modo: automatico|manuale|sulle-camere}`, `destinazione {dest: cartella|memoria}`, `elimina-dopo-controllo {on}`, `qualita-tutte {qualita}`; legge i bind `modo-trasferimento`, `destinazione`, `elimina-dopo-controllo`, `qualita-tutte`. «Chiudi» è locale.
  - **Annulla trasferimenti:** nel pannello Trasferimenti, pulsante «Annulla trasferimenti» (visibile con trasferimenti in corso/in coda o errori) → riquadro di conferma in pagina («Annullare i trasferimenti? I file non ancora arrivati restano sulle camere.»); «Sì, annulla» → `annulla-trasferimenti` (senza payload), «No» chiude. Apertura/chiusura locali (`chiedi-annulla-trasferimenti`).
  - **Clip di una sessione precedente:** con `vecchia` = `si` la riga della lista `trasferimenti` mostra l'etichetta «sessione precedente».
- **Pannello Trasferimenti, «Avvia trasferimenti (N)» (19/12):** accanto ad «Apri trasferimenti», azione `avvia-trasferimenti`; N = `trasferimenti-sulle-camere`. Con `trasferimenti-errori` > 0 dice «Riprova trasferimenti (N)» con N = sulle camere + errori. Disattivato se non c'è nulla da avviare.
- **Avviso di stato dei trasferimenti (24/12):** riga ben visibile nel pannello (e nella 09, sotto il riepilogo) dal bind `trasferimenti-avviso` (testo pronto; vuoto = nascosta): verde con `trasferimenti-completati` = `si`, ambra altrimenti. `trasferimenti-mancanti` non è mostrato (basta il testo).
- **Pannello «Trasferimenti» (16/12):** a destra delle camere con larghezza da 1000 px in su (PC, iPad orizzontale); sotto le camere, comprimibile (azione `trasferimenti-pannello`, solo aspetto, locale), sotto i 1000 px. «Apri trasferimenti» → azione `apri-trasferimenti` (senza payload). Bind (numeri): `camere-in-ripresa` (>0: indicatore rosso «Registrando su N camere»), `trasferimenti-in-corso`, `trasferimenti-in-coda`, `trasferimenti-fatti`, `trasferimenti-totale`, `trasferimenti-sulle-camere`, `trasferimenti-errori` (>0: evidenziato in rosso), `trasferimenti-pct` (barra complessiva). Se un bind manca, il numero si ricava dalla lista. Lista `trasferimenti` (le ultime 12, più recenti prima): `{id, camera, nome, dimensione?, stato: fatto|in-corso|in-coda|in-pausa|errore|sulla-camera, pct?}`; vuota → «Nessun file in arrivo». Con il pannello le camere stanno su 2 colonne fino a ~1640 px di larghezza, 3 colonne oltre.
- **Qualità video (aggiunta):** sotto i modi di ripresa, due pulsanti «Standard 1080p» e «Alta 4K» (con il tag Pro). Azione `qualita-tutte {qualita: standard|alta}` (non locale). Bind `qualita-tutte` = `standard` | `alta` | `misto` (con `misto` nessuno dei due è premuto). Bloccata durante REC come i modi. Il blocco per il piano non è disegnato: se l'utente non ha Pro, l'app risponde all'azione `alta` come in Dettagli camera.
- **Telefono, viste «Singola» e «Scorrimento» (compatte):** titolo, selettore vista e frecce restano; «Aggiungi camera», «Termina sessione», codice, stato e «Comandi sulle camere» stanno dietro «Sessione e comandi ▾» (azione `altro-sessione`, solo aspetto, locale). La scheda della camera parte a circa metà dell'altezza sopra la barra. Corretto anche lo schiacciamento della scheda nelle viste a scheda singola.
- **Modi bloccati in registrazione:** se una qualunque camera registra (`rec:true` o `stato:'rec'`; anche `stato-registrazione:'registrazione'`) i pulsanti Video | Slow motion | Time-lapse della barra sono grigi e non cliccabili; nelle schede lo stesso, per la sola camera che registra. Regola generale del motore: un contenitore con `aria-disabled="true"` non reagisce al tocco e non manda azioni.
Quattro sezioni separate da linee verticali: **1** tempo + chip cartella · **2** modi (Video | Slow motion (0,5×) Pro | Time-lapse) + REC grande + **ghiera dello zoom** · **3** Foto e Scatto perpetuo (con «ogni … per …») · **4** Segna, info e preset. Su telefono la barra scorre di lato.
- **Ordine di 2 e 3 dal preset:** bind `modo-principale` (`video`|`foto`|`timelapse`|`slowmotion`; anche il vecchio `rallentatore`): con `foto` la sezione Foto/Scatto perpetuo passa prima di REC, altrimenti REC è primo. Senza bind: REC primo.
- REC: stesse azioni `rec-tutte` / `stop-tutte` (il pulsante dice solo «REC» o «STOP»).
- Zoom (ghiera d'obiettivo orizzontale, in vetro: fascia zigrinata che scorre sotto un indice centrale con il valore; 1,0×–5,0× a passi di 0,5; si trascina di lato, rotella o frecce): azione `zoom-tutte {valore}` a gesto finito; bind `zoom` (numero) per mostrarlo.
- Foto: `foto-tutte`. Scatto perpetuo (pulsante ▶, interruttore): `scatto-perpetuo-tutte {on, ogni, per}` (secondi; `per:0` = finché non fermo). Pulsante ingranaggio «ogni … per …»: finestrella con Ogni 1/2/5/10/30 s e Per 1/5/10 min/finché non fermo; ogni scelta manda `scatto-perpetuo-impostazioni {ogni, per}`; bind `scatto-ogni`, `scatto-per`. Il time-lapse resta solo REC (intervallo nella scheda della camera).
- Segna: pallino con bandierina, azione `segna`, contatore `segni-n`. Pulsante «i»: su PC testo al passaggio del mouse, su iPad/telefono finestrella al tocco (si chiude toccando fuori).
- Preset: testo «Preset: NOME» o «Nessun preset» (bind `preset-nome`, vuoto = nessuno); pulsanti `apri-preset` («Modifica» o «Scegli preset») e `azzera-preset` (✕, solo se c'è un preset).
- **Rinomina «Rallentatore 2×» → «Slow motion (0,5×)»** in tutte le etichette visibili. Nomi interni invariati: azioni/payload `rallentatore`, valore preset `main:'Rallentatore 2×'`, bind `rallentatore`.

## 06 · Regia in sessione

Azioni per camera (payload `{id}` più quanto indicato)
- `rec`, `stop`, `foto`.
- `modo` `{id, modo: video|timelapse}`.
- `rallentatore` `{id, on}` (Rallentatore 2×, funzione Pro in sviluppo).
- `scatto-perpetuo` `{id, on}`.
- `comandi-telefono` `{id, on}`: la camera può usare REC, STOP e foto dal telefono.
- `dettagli` (tocco sul nome della camera) e `apri-trasferimenti` (tocco sulla barra del trasferimento).
- `standby` e `rimuovi` non hanno un pulsante nella Regia (stanno nella pagina Dettagli camera, 08).

Azioni globali
- `rec-tutte` (quando è ferma), `stop-tutte` (quando registra), `segna`, `foto-tutte`, `aggiungi-camera`, `termina-sessione`.
- `scatto-perpetuo-tutte` `{on}`, `modo-tutte` `{modo: video|timelapse|rallentatore}`.
- `comandi-telefoni` `{on}`: per tutte le camere.
- `modifica-titolo` `{titolo}`.
- `vista` `{vista: auto|singola|scorrimento|libera}` (solo aspetto, ma segnalata).
- Solo aspetto: `cambia-tema`, `modifica-titolo-apri`, `vista-camera` `{id}`, `vista-precedente`, `vista-successiva`, `sposta-camera`, `ridimensiona-camera`, `ripristina-disposizione`, `indietro`.

Bind (testi): `titolo-sessione`, `codice-sessione`, `camere-n`, `camere-max`, `tempo-sessione`, `segni-n`, `messaggio`.
Cartella dei file nella barra «Tutte le camere»: chip con l'azione `cambia-cartella`; testo da `destinazione` (`memoria` → «Memoria del dispositivo») e `cartella-percorso` («Cartella: …», «da scegliere» se manca).
Barra «Video | Rallentatore 2× | Time-lapse»: la voce si evidenzia solo se TUTTE le camere sono in quel modo (da `modo` e `rallentatore` di ogni camera); se sono miste nessuna voce è evidenziata.
Bind letto dalla logica e non mostrato: `stato-registrazione` (`pronto` o `registrazione`). Se manca, si deduce da `rec` delle camere.

Lista `camere` (ogni elemento): `id`, `num`, `nome`, `online`, `rec`, `tempo`, `batteria`, `carica`, `spazio-min`, `qualita`, `trasferimento-pct`, `comandi-telefono`. Facoltativi: `modo` (`video`|`timelapse`), `rallentatore` (si/no), `foto` (numero di foto), `scatto-perpetuo` (si/no), `trasferimento-testo`, `stato`.
Stati: pronto, in registrazione, camera senza collegamento (`online:false`), nessuna camera, vista a scheda singola o a striscia.

Anteprime video: in ogni scheda camera c'è `<div data-ciak-slot="anteprima" data-id="{id}">`. L'app ci mette il suo `<video>`; se non lo fa resta l'immagine d'esempio.

## 07 · Aggiungi camera (finestra sopra la regia)
Layout: pc, wide, ipad, tel (su telefono la finestra sale dal basso). Il fondo sfocato è solo decorazione: l'app mostra la regia vera dietro.
- Azioni: `chiudi`; `copia-codice` `{codice}`; `copia-link`; `conferma-nuove-camere` `{on:boolean}` (chiedi conferma alle nuove camere); `accetta-camera` / `rifiuta-camera` `{id}`; `accetta-tutte`; `vedi-pass` (compare solo se il limite è raggiunto).
- Binds: `codice-sessione`, `nome-sessione`, `camere-n`, `camere-max`, `conferma` (`si`/`no`), `limite-raggiunto` (`si`/`no`).
- Lista `in-attesa`: `[{id, nome}]`. Vuota = «Nessuna camera in attesa…» (nessun dato d'esempio). Slot `qr` per il QR vero.
- Il comando «Esempio: arriva una camera» esiste solo in modo prova.

## 08 · Dettagli camera (finestra sopra la regia)
Layout: pc, wide, ipad, tel. Si apre dalla Regia con l'azione `dettagli {id}`. Tutte le azioni portano `{id}` = bind `camera-id`.
- Azioni: `chiudi`; `rec` / `stop` (il pulsante cambia con `registrando`); `modo` `{id, modo: video|timelapse}`; `intervallo-timelapse` `{id, secondi: 1|2|5|10|30}` (solo se modo time-lapse); `qualita-camera` `{id, qualita: standard|alta}` (Alta = Pro); `zoom-camera` `{id, valore}` (1,0–5,0 a passi di 0,5, bottoni − e +); `comandi-telefono` `{id, on}`; `postazione-fissa` `{id, on}`; `standby` `{id, on}`; `rinomina-camera` `{id, nome}` (il campo del nome è locale, parte solo al salvataggio); `apri-trasferimenti {id}` («Vedi i file»); `rimuovi {id}` (solo al secondo tocco, dopo «Rimuovi dalla sessione»); `vedi-pass` (solo se si è scelta una funzione Pro e non c'è `pro-attivo`).
- Torcia e bianco (24/12): interruttore «Torcia» → `torcia {id, on}` (visibile con `torcia-disponibile` = `si`, stato `torcia`); «Bilanciamento del bianco» Auto/Caldo/Freddo → `bianco {id, valore: auto|caldo|freddo}` (visibile con `bianco-disponibile` = `si`, stato `bianco`). Lo zoom resta a passi (+/−): ogni tocco manda `zoom-camera`.
- Binds di stato (letti dalla logica): `camera-id`, `nome-camera`, `registrando` (si/no), `modo` (video|timelapse), `intervallo` (secondi), `qualita` (standard|alta), `zoom` (numero), `comandi-telefono`, `postazione-fissa`, `standby` (si/no), `rimossa` (si/no), `pro-attivo` (si/no).
- Binds (testi): `numero`, `batteria`, `spazio`, `collegamento`, `stato`, `file-titolo`, `file-nota`.
- Slot `anteprima` (data-id = camera-id) per il video vivo.
- Senza i bind i testi restano vuoti in app (nessun dato d'esempio).

## 09 · File e trasferimenti
Layout: pc, wide, ipad, tel. Pagina intera (non una finestra); si apre da `apri-trasferimenti {id}` (Regia/Dettagli) o dalla fine sessione.
- Azioni: `indietro`; `pausa-trasferimenti` / `riprendi-trasferimenti` (il pulsante cambia con `in-pausa`); `trasferisci-tutto` (solo in modo manuale); `invia-ora {id}` (id della clip); `riprova-cartella`; `destinazione {dest: cartella|memoria}`; `cambia-cartella`; `salva-file` (solo destinazione «memoria»); `modo-trasferimento {modo: automatico|manuale|sulle-camere}`; `elimina-dopo-controllo {on}`; `anteprima-durante {on}`; `percorso-file {percorso: automatico|diretto|relay}`; `esporta-csv`.
- **Destinazione del «già salvato» (aggiornamento):** `salvato-dove` = `galleria` | `cartella` | `entrambi` sceglie l'icona (foto, cartella, o tutte e due) al posto dell'icona file; la frase `salvato-testo` si mostra sempre intera, a capo se serve.
- **Menu «⋯» su ogni clip** (solo `stato` = `fatto`, `sulla-camera` o `da-riscaricare`; non per in coda/in corso; disponibile anche per le già salvate). Apri/chiudi è locale (`menu-clip`; si chiude anche toccando fuori). Le voci mandano `scarica-di-nuovo {id, dove}`: «Salva in galleria» (`galleria`), «Salva nella cartella della sessione» (`cartella`), «Salva in un'altra cartella…» (`altra-cartella`); per le già salvate la voce dice «Scarica di nuovo in …». Le due voci cartella spariscono se il bind globale `cartelle-disponibili` = `no`. Dopo la scelta il menu si chiude da solo e l'azione parte all'app.
- **Stato `da-riscaricare`:** la riga dice «Arrivato ma non salvato» in colore di avviso, senza spunta, con il menu ⋯. Bind `non-salvati-n`: se > 0 compare in cima al blocco «Dove vanno i file» un avviso («N file sono arrivati ma non sono stati salvati…»).
- **Pannello Trasferimenti (06):** le righe con `salvato`=`si` mostrano l'icona (galleria/cartella/entrambe) e la frase breve «Salvato in galleria» / «Salvato in cartella» / «Salvato in galleria e in cartella» al posto dello stato; `da-riscaricare` → «Non salvato» in colore di avviso.
- **Annulla trasferimenti e sessione precedente (24/12):** accanto ad «Avvia trasferimenti», «Annulla trasferimenti» con conferma in pagina (come nella Regia): «Sì, annulla» → `annulla-trasferimenti` (senza payload); apertura/chiusura locali. Le clip con `vecchia` = `si` hanno l'etichetta «sessione precedente».
- **«Elimina i file non trasferiti» (24/12):** pulsante secondario di pericolo (testo rosso) nella 09, nel pannello Trasferimenti della 06 e nella 13 Invio file della camera: azione `elimina-non-trasferiti`, senza payload e senza riquadro di conferma nella pagina (la doppia conferma la fa l'app). Nella 09 è disattivato se non ci sono file da eliminare; nella 13 compare solo se ci sono clip non ancora consegnate.
- **«Avvia trasferimenti (N)» (19/12):** sempre visibile in tutte le modalità (sostituisce «Trasferisci tutto», che non c'è più): azione `avvia-trasferimenti` senza payload, non locale. N = bind `da-trasferire-n` (clip ancora sulle camere); a 0 il pulsante è disattivato. In modalità «sulle camere» compare la riga che spiega che l'azione toglie la modalità e fa partire i file.
- **File già salvati:** con `salvato`=`si` la clip mostra al posto della spunta l'icona del file con la spunta (verde) e, nella riga di stato, `salvato-testo` (se manca: «Già salvato»). Non è selezionabile, non conta in `selezionati-n` e «Seleziona tutti» la ignora. Sopra i controlli compare «N già salvati» (bind `salvati-n`, altrimenti si conta dalla lista); resta visibile anche quando il blocco delle spunte è nascosto.
- **Salvataggio in galleria (destinazione «memoria»):** ogni clip con `stato`=`fatto` e `salvabile`=`si` ha una spunta (selezionata se `selezionato`=`si`) → azione `seleziona-file {id}` (non locale: l'app risponde con la lista aggiornata). In cima al blocco «Seleziona tutti» / «Deseleziona tutti» → `seleziona-tutti {selezionato: true|false}` (manda il valore che si otterrebbe: se non sono tutti selezionati, `true`). Il pulsante «Salva in galleria (N)» (N = bind `selezionati-n`) manda `salva-file`, disattivato con N=0. Bind `salvabili-n`: se 0 (o destinazione cartella) il blocco spunte/pulsante sparisce. Riga di spiegazione sulla finestra di condivisione unica (singolare/plurale automatico). Nelle liste `clip` i campi `salvabile` e `selezionato` valgono `si`|`no`.
- Binds di stato: `destinazione`, `modo-trasferimento`, `percorso`, `in-pausa` (si/no), `cartella-problema` (si/no: mostra l'avviso «La cartella non risponde»), `elimina-dopo-controllo`, `anteprima-durante`.
- Binds (testi): `titolo-sessione`, `riepilogo-clip` («2 di 5 clip trasferite»), `riepilogo-gb`, `riepilogo-eta`, `cartella-percorso`, `cartella-stato`, `memoria-stato`, `percorso-ora`, `segnali-testo`. Se mancano `riepilogo-*` il riepilogo si calcola dalla lista.
- Lista `clip`: `id`, `camera` (numero), `nome`, `dimensione` (testo), `stato` (`fatto`|`in-corso`|`in-coda`|`in-pausa`|`sulla-camera`|`errore`), `pct` (solo in corso). Raggruppata per camera. Vuota = «Nessun file ancora…».
- «Esempio: disco pieno» e l'avanzamento finto esistono solo in modo prova.

## 10 · Fine sessione
Layout: pc, wide, ipad, tel. Pagina intera con 4 passi guidati dal bind `passo`.
- `passo`: `chiedi` (Terminare la sessione?) · `attesa` (aspetto i file, barra) · `sicuro` (conferma «Terminare adesso?») · `fatto` (Sessione conclusa).
- In `chiedi` il bind `situazione` sceglie il riquadro: `registrando` (una camera registra ancora), `in-sospeso` (clip ancora sulle camere), `pulito` (tutto già arrivato).
- Azioni: `termina-sessione` (ferma tutto e termina / termina adesso / termina la sessione); `aspetta-trasferimenti`; `termina-comunque` (l'app risponde con `passo: sicuro`); `conferma-termina-comunque`; `torna-alla-regia`; `salva-come-preset` (solo con account); `crea-account` (solo senza account); `apri-cartella`; `esporta-segnali`; `nuova-sessione`; `torna-alla-home` (stato «Sessione conclusa»: porta alla Home, come `home`); `aiuto`, `indietro`; locale `cambia-tema`.
- Pulsante «Apri i trasferimenti» (azione `apri-trasferimenti`) nel riquadro «in-sospeso», in quello «registrando» e nell'avviso `rimaste-sulle-camere`.
- Altri binds di stato: `account` (si/no), `trasferimento-pct` (0–100, in attesa), `rimaste-sulle-camere` (si/no, in fatto: avviso).
- Binds (testi): `titolo-sessione`, `codice-sessione`, `durata`, `camere-n`, `clip-n`, `segni-n`, `clip-sospese` («2 clip · 1,1 GB»), `cartella-percorso`.
- «Esempio: …» e l'avanzamento finto esistono solo in modo prova.

## 14 · Le mie sessioni (storico completo e dettaglio)
Layout: pc, wide, ipad, tel. Il dettaglio di una sessione è la riga che si apre (fisarmonica, locale); ricerca per nome o codice e filtro «Da scaricare» sono locali.
- Lista `sessioni` (ogni elemento): `id`, `titolo`, `quando`, `camere` (testo «3 camere»), `durata`, `clip`, `stato` (`in-corso`|`ok`|`da-scaricare`), `stato-testo`, `codice`; facoltativi `mese` (intestazione, solo sulla prima sessione del mese), `segni`. Lista vuota = «Non hai ancora sessioni».
- Azioni (payload `{id}`): `torna-alla-regia` (in corso), `scarica-file-mancanti` (da scaricare), `apri-cartella` (ok), `nuova-da-sessione` (riparte con le stesse impostazioni), `salva-come-preset`, `elimina-sessione` (dopo la conferma nella pagina). Globali: `nuova-sessione` (dallo stato vuoto), `indietro`; locale `cambia-tema`.
- Bind: `messaggio` (conferma mostrata in fondo).
- «Esempio: …» solo in modo prova.

## Personalizzazione dei tre colori (tutte le schermate + Impostazioni)
In Impostazioni sta nella stessa scheda dell'«Aspetto», sotto il tema: due blocchi, «Tema chiaro o scuro» e «Personalizzazione app» (i 3 colori).
Funzione per chi ha **account + Pro (o pass a ore)**. Il motore delle schermate ricolora tutta l'app da tre ruoli; REC, ok, avvisi, errori e i neutri dei temi chiaro/scuro non cambiano mai.
- Ruoli: **principale** (pulsanti, selezioni, link, interruttori; sempre scurito se serve per tenere il testo bianco leggibile, contrasto ≥ 4,5), **secondario** (sfondi morbidi e sfere colorate), **terziario** (etichette, bordi e riflessi del vetro). Predefiniti: blu `#2B5F9E`, sabbia `#C8A96E`, bianco `#FFFFFF` (con i predefiniti non cambia nulla).
- **Binds validi su OGNI schermata** (l'app li manda come tutti gli altri): `personalizzazione` (`si`|`no`: `no` = funzione bloccata, i colori tornano quelli originali; in Impostazioni, se manca, vale `piano:'pro'` con `account` diverso da `no`), `colore-principale`, `colore-secondario`, `colore-terziario` (esadecimali `#RRGGBB`). Se `personalizzazione` è `si` e manca un colore vale il predefinito.
- Azioni (Impostazioni › Personalizzazione, parte a ogni scelta; già applicata subito in locale): `colori {principale, secondario, terziario}` (sempre tutti e tre; il selettore libero la manda a scelta fatta, non mentre si trascina), `colori-ripristina` (torna ai predefiniti: l'app deve salvare i tre predefiniti o cancellare i valori). Senza Pro il pannello mostra la spiegazione e `vedi-piani`.
- Salvataggio: lo fa l'app (account). In modo prova i colori restano nel browser (`localStorage`), così si vedono su tutte le pagine.
- Limite attuale: restano fissi i colori dei disegni dentro le anteprime (cielo, colline, ciak) e il verde/rosso di stato.

## 15 · Impostazioni (con Account/Profilo)
Layout: pc, wide, ipad, tel. Righe a fisarmonica (aprire/chiudere è locale): Aspetto, Account (o «Senza account»), Notifiche, Assistenza, Informazioni. La sezione Account fa anche da pagina Profilo (nome, email, piano, esci, elimina).
- Azioni: `indietro`; `scegli-tema {tema: auto|chiaro|scuro}` (locale, applica subito; segnalata); `salva-nome {nome}`; `vedi-piani`; `esci`; `elimina-account` (dopo la conferma nella pagina); `crea-account`, `accedi` (senza account); `notifiche {tipo: trasferimenti|camera|fine, on}`; `copia-codice {codice}` (locale); `apri-privacy`, `apri-aiuto`.
- Con `admin:'si'` compare «Strumenti del titolare» con `apri-dashboard` (vedi 21).
- Scheda «Aspetto»: tema chiaro/scuro + «Personalizzazione app» (vedi il capitolo dei tre colori).
- Binds di stato: `account` (si/no), `piano` (gratuito|pro), `sessione-in-corso` (si/no), `notifica-trasferimenti`, `notifica-camera`, `notifica-fine` (si/no).
- Binds (testi): `email`, `nome-account` (campo), `codice-assistenza`, `codice-assistenza-etichetta`.
- **Cambio password e cambio email (Account, solo con account; 18/12):** due righe «Password» e «Email» (con il bind `email`), ognuna apre un pannello in pagina (apri/chiudi locale, azione `azzera-esito-account` senza payload a ogni apertura/chiusura; «Annulla» chiude e svuota i campi). Pannello password: «Password attuale» (`current-password`), «Nuova password» e «Ripeti» (`new-password`), «Mostra/Nascondi le password» (locale `mostra-password`), regola «Almeno 8 caratteri» e indicatore di robustezza (4 livelli, solo grafico); «Cambia password» → `cambia-password-account {attuale, nuova, ripeti}` (non locale); testo: gli altri dispositivi verranno scollegati. Pannello email: «Nuova email» (`email`), «Password attuale»; «Cambia email» → `cambia-email-account {email, password}`; testo sul link di conferma. Bind: `password-in-corso` / `email-in-corso` (`si`: pulsante disattivato con «Un momento…»); `password-esito` = `ok`|`errata`|`corta`|`uguale`|`non-coincidono`|`debole`|`troppi-tentativi`|`rete`|`errore`; `email-esito` = `inviata`|`non-valida`|`uguale`|`errata`|`usata`|`troppi-tentativi`|`rete`|`errore` (messaggi sotto la riga, con le frasi concordate; `inviata` dice «Link di conferma inviato a …»); `email-in-attesa` (testo: se non vuoto, sotto l'email compare «In attesa di conferma: …»); `email-cambiata` = `si` → «Email aggiornata.». Con `ok` / `inviata` il pannello si chiude da solo e i campi si svuotano. Le password stanno solo nei campi e nel payload dell'azione, mai nei bind. In modo prova i pulsanti mostrano gli esiti a rotazione.
- **Codice invito (sezione Account, sotto il piano, solo con account):** campo «Hai un codice invito?» + pulsante «Usa codice» → azione `usa-codice-invito {codice}` (il pulsante non è locale: la risposta la decide l'app). Bind `codice-esito` (`valido`|`non-valido`|`scaduto`|`gia-usato`|`troppi-tentativi`, vuoto = nessun esito) con le stesse frasi standard di Accesso (la frase «già usato» dice che il pass è già nel tuo account). Bind `codice-attivo` (testo, es. «Pass attivo fino al 16 dicembre alle 19:47»): se non vuoto compare sotto il piano, se vuoto la riga sparisce.
- **Riquadro «Pass» (Account, sotto il piano):** bind `pass-stato` (`nessuno`|`da-attivare`|`attivo`; con `nessuno` o assente il riquadro è nascosto), `pass-testo` (frase già pronta, mostrata così com'è), `pass-ore`, `pass-mancano` (usati solo per comporre una frase se manca `pass-testo`). Con `da-attivare`: riga di avviso («Dopo l'attivazione il tempo scorre e non si può fermare») e pulsante «Attiva pass» → azione `attiva-pass` (senza payload, non locale). Con `attivo`: solo il badge «Pass» verde e la frase col tempo che manca, nessun pulsante. In modo prova il riquadro compare dopo un codice valido. La riga `codice-attivo` resta, ma se c'è il riquadro conviene non mandarla.
- Gli «Esempio: …» esistono solo in modo prova.

## 21 · Dashboard riservata al titolare
File `21-dashboard-titolare.html`; layout pc, wide, ipad, tel. **Accesso:** solo con il bind `admin` = `si` (in modo app senza `admin:'si'` la pagina mostra «Pagina riservata al titolare»); si apre da Impostazioni › «Strumenti del titolare» › «Apri la dashboard» (azione `apri-dashboard`, la riga compare solo con `admin:'si'`).
Schede e modo sono locali (`dash-scheda {scheda: panoramica|codici|utenti}`, `dash-modo {modo: base|avanzata}`): «Utenti e sessioni» e «Ultimo accesso» solo in Avanzata.
- **Panoramica (Base):** binds di testo `iscritti-totale`, `iscritti-nuovi`, `sessioni-oggi`, `camere-medie`, `minuti-registrati`, `ultimo-accesso` (solo Avanzata); liste `sessioni-giorno` `[{giorno, n}]` (ultimi 14 giorni, barre) e `errori` `[{messaggio, n}]`. Senza dati: «—», «Ancora nessun dato.», «Nessun errore registrato.».
- **Utenti e sessioni (Avanzata):** tipo di ricerca locale (`dash-tipo {tipo: utente|sessione|codice}`); azione `cerca {testo, tipo}` → lista `risultati` `[{id, titolo, dettaglio, quando}]`; azione `apri-risultato {id}` → binds `browser`, `versione-app`, `stato-collegamenti`, `stato-trasferimenti` e lista `eventi` `[{quando, ruolo, livello: info|avviso|errore, messaggio}]`; filtro `filtra-eventi {livello: tutti|errore|avviso|info}` (locale e segnalato).
- **Codici invito:** form locale; azione `crea-codice {per, ore, scadenza, 'usi-max', permessi: {camere, 'qualita-alta', 'slow-motion-time-lapse', 'trasferimento-file', 'copia-online'}}`; il codice appena creato arriva dal bind `codice-creato` (si vede una sola volta: l'app lo toglie dopo); lista `codici-invito` `[{id, per, ore, scadenza, usi, usi-max, permessi (testo o elenco), stato: attivo|esaurito|scaduto|revocato}]`; azione `revoca-codice {id}` (dopo la conferma nella riga, `Revoca` → `Sì, revoca`); locale `copia-codice-creato`.
- Anche `indietro`, `home`, `profilo`. Nessun dato d'esempio in modo app.

## 17 · Nuova password
Layout: pc, wide, ipad, tel. Si apre dal link «Password dimenticata» ricevuto per email.
- Azioni: `cambia-password {password}` (parte solo se la password ha ≥ 8 caratteri e le due coincidono: i controlli base sono locali); `continua` (dopo il cambio); `chiedi-nuovo-link` (link scaduto); `indietro`; locali `mostra-password`, `cambia-tema`.
- Binds di stato: `fase` (`form`|`fatto`|`scaduto`), `in-corso` (si/no: il pulsante mostra «Salvo…»), `errore` (testo mostrato sopra il pulsante, es. password già usata o troppo debole).
- Nessun dato d'esempio in app; «Esempio: …» solo in modo prova.

## 11 · Collegamento e permessi (telefono)

Azioni di servizio: `richiedi-permessi` (consenti fotocamera e microfono), `riprova-permessi`, `riprova-microfono`, `continua-senza-audio`, `vai-alla-camera`, `lascia-sessione`, `aiuto`, `indietro`.
Solo aspetto: `cambia-tema`, e gli «esempio-*» del mockup (la finta richiesta del sistema, che in modo app non compare).
Bind: `fase` (`ask`, `richiesta`, `pronta`, `negato`, `microfono`), `camera-nome` (la riga sopra il titolo).
Stati: richiesta iniziale, richiesta del sistema in corso, pronta, permesso negato, solo microfono mancante.

## 12 · Camera in ripresa (telefono)

Una sola schermata (lo schermo del telefono), adattata alla finestra: su tablet o PC resta una colonna centrata.
Azioni di servizio: `rec` e `stop` (un solo pulsante: `rec` da ferma, `stop` se registra, visibile solo se la regia ha dato i comandi), `foto` (idem), `zoom` `{valore: 1|2|3}`, `cambia-nome`, `tieni-schermo-acceso`, `esci-sessione`.
Solo aspetto: `menu-camera`, `cambia-tema`, `esempio-comandi`.
Bind: `camera-nome`, `tempo` (durata della registrazione), `batteria`, `collegamento`, `modo-testo`, `spazio`, `clip-n`; letti ma non mostrati: `comandi` (`si`/`no`: mostra o nasconde REC e Foto, come deciso dalla regia), `registra` (`si`/`no`).
Slot: `data-ciak-slot="video"` a tutto schermo: l'app ci mette il video della camera del telefono.
Stati: pronta, in ripresa, senza comandi (in attesa della regia), con comandi.
Revisione 24/12 (r202), il video sta dietro e la schermata è trasparente: in alto nome, stato/REC, batteria, collegamento e (con `torcia-disponibile` = `si`) il pulsante «Torcia» → `torcia {on}` (stato `torcia`); zoom 0,5× (con `zoom-min` ≤ 0,5) / 1× / 2× / 3× → `zoom {valore}`; solo con `comandi` = `si`: «Time-lapse» → `timelapse {on}` (bind `timelapse`), «Scatto perpetuo» → `scatto-perpetuo {on}` (bind `scatto-perpetuo`), Foto, REC/STOP; con `comandi` = `no` nessun pulsante di ripresa. Riga informazioni: `modo-testo`, `qualita-testo`, `spazio`. Pulsante grande «File e trasferimenti» (azione `apri-file`) con «`clip-n` clip · `da-trasferire-n` da inviare». Nessun fondo opaco a tutto schermo. Gli elementi «Esempio» non compaiono in modo app.
Freccia «Indietro» in alto a sinistra (24/12): azione `indietro`; la logica (uscire dalla sessione con conferma, o tornare alla 11) la decide l'app. Pillola «File · N» (bind `clip-n`) nella riga sotto il pulsante REC: azione `apri-file` (senza payload). Non c'è nella 11.

## 13 · Invio file e fine sessione (telefono)

Azioni di servizio: `riprendi-invio`, `torna-alla-home`, `aiuto`, `indietro`. Solo aspetto: `cambia-tema` e gli «esempio-*».
Bind: `fase` (`invio`, `interrotto`, `consegnati`, `terminata`), `clip-testo` («2 di 3 clip consegnate»), `gb-testo`, `collegamento`, `tentativo`, `nota-file`, `clip-rimaste` («2 clip (1,1 GB)»); letti ma non mostrati: `avanzamento-pct` (0-100), `clip-rimaste-n`.
Lista `clip`: `nome`, `dimensione`, `stato`, `percentuale`, `testo` (la frase completa, sempre mostrata per intero). Stati e etichetta colorata: `sul-telefono` «Non ancora partito» (grigio), `in-coda` «In registrazione» (ambra), `in-invio` «In invio» (blu, con barra e `percentuale`), `in-pausa` «In pausa» (ambra), `consegnata` «Ricevuto dalla regia» (neutro, icona file senza spunta: ricevuta ma non salvata), `salvata` «Salvato dalla regia» (verde, icona file con spunta). Se manca `testo` c'è una frase di riserva per ogni stato. La pagina è anche il pannello «File» aperto dalla camera (azione `apri-file` nella 12; `indietro` la chiude).
Stati: invio in corso, collegamento interrotto con ripresa (fino a 6 tentativi), file tenuti sul telefono, consegnati, sessione terminata (con o senza clip rimaste).

Nota generale: gli elementi «Mockup / Esempio» spariscono in modo app.

## Slot per il video e il QR

Il video non passa per i messaggi. Dove serve c'è un segnaposto `<div data-ciak-slot="anteprima" data-id="…">` (anteprime) o `data-ciak-slot="qr"` (QR). L'app, sullo stesso dominio, ci inserisce il suo elemento.

## Segnaposto

Dati d'esempio: nome «Chiara M.», sessione «7F3K-92QD», codici e storico. `accedi` e i collegamenti a Privacy, Termini, Aiuto non portano da nessuna parte.

## Dati d'esempio e comandi «Esempio»
Quando la schermata gira nell'app (ha ricevuto almeno uno `stato`) non mostra mai dati inventati: storico, preset, nome e piano dell'account, camere della regia arrivano solo da bind e liste dell'app (anche vuote: la Home mostra «Nessuna sessione ancora» e «Non hai ancora preset…»; la 05 mostra «Nessuno» e i quattro preset base). I comandi «Esempio: …» (azioni `esempio-*`) e le note «Mockup» non compaiono e non sono più elencati nel messaggio `pronto`.
