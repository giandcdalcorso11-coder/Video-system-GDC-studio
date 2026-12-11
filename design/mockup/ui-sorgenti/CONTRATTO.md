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

## 01 · Home

Tre layout (PC, iPad, telefono) nello stesso file, scelti dalla larghezza, con la stessa logica. La pagina si adatta alla larghezza con un ingrandimento proporzionale.

Azioni di servizio (l'app le gestisce)
- `scegli-regia`: tocco sul portatile al centro. `scegli-camera` `{n}`: tocco su un telefono.
- `inizia-sessione`, `entra-con-codice`, `accedi`.
- `apri-sessione` `{id}`: riga dello storico. `vedi-tutte-le-sessioni`.
- `usa-preset` `{id}`, `salva-preset` `{preset}`, `duplica-preset` `{id}`, `elimina-preset` `{id}`.
- `impostazioni`, `esci`, `come-funziona`, `aiuto`, `privacy`, `termini`.

Azioni solo aspetto (restano locali, segnalate): `apri-il-mio-spazio`, `chiudi-il-mio-spazio`, `apri-preset` `{id}`, `nuovo-preset`, `indietro-preset`, `preset-campo`, `cambia-tema`, `rivedi-apertura`, `esempio-account`.

Bind: `account-nome`, `account-iniziale`, `account-piano`, `account` (`si` o `no`, decide se la schermata mostra l'account o «Accedi»).
Liste: `storico` (`id`, `titolo`, `quando`, `dettaglio`; senza `titolo` la riga mostra `quando` e `dettaglio`); `preset` (`id`, `nome`, `attivita`, `valori`: oggetto con gli altri campi dell'editor).
Stati: apertura animata, senza account, con account, pannello «Il tuo spazio», editor del preset, nessun dispositivo scelto, regia scelta, camera scelta.
Dati d'esempio che compaiono finché l'app non manda lo stato: «Chiara M.», tre preset, quattro sessioni nello storico.

## 05 · Nuova sessione

Tre layout nello stesso file. Due fasi: `form` (crea) e `pronta` (QR e codice, camere che entrano).

Azioni di servizio
- `crea-sessione` `{nome, preset, camere, comandi, conferma}` (`preset` è l'`id` del preset o `null`).
- `accetta-camera` `{id}`, `rifiuta-camera` `{id}`, `apri-regia`, `copia-link`.
- `accedi`, `aiuto`, `indietro`.

Solo aspetto (locali, segnalate): `personalizza`, `scegli-preset` `{id}`, `camere-previste`, `comandi-telefoni`, `chiedi-conferma`, `copia-codice` `{codice}`, `cambia-tema`, `esempio-account`, `esempio-arriva-camera`, `esempio-indietro`.

Bind: `fase` (`form` o `pronta`, decide quale parte si vede), `nome-sessione` (campo di testo), `codice-sessione`, `camere-n`, `camere-max`.
Liste: `preset` (`id`, `nome`, `nota`, `camere`: l'elenco «Parti da un preset», si aggiunge «Nessuno» in testa), `camere` (`id`, `nome`, `stato`: `collegata` o `in-attesa`).
Slot: `data-ciak-slot="qr"` (l'app svuota lo slot e ci mette il suo QR; finché non lo fa si vede un QR d'esempio).
Stati: modulo semplice, modulo personalizzato, sessione pronta senza camere, con camere in attesa, con camere collegate; senza account (i preset sono proposti solo a chi ha un account).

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
Bind letto dalla logica e non mostrato: `stato-registrazione` (`pronto` o `registrazione`). Se manca, si deduce da `rec` delle camere.

Lista `camere` (ogni elemento): `id`, `num`, `nome`, `online`, `rec`, `tempo`, `batteria`, `carica`, `spazio-min`, `qualita`, `trasferimento-pct`, `comandi-telefono`. Facoltativi: `modo` (`video`|`timelapse`), `rallentatore` (si/no), `foto` (numero di foto), `scatto-perpetuo` (si/no), `trasferimento-testo`, `stato`.
Stati: pronto, in registrazione, camera senza collegamento (`online:false`), nessuna camera, vista a scheda singola o a striscia.

Anteprime video: in ogni scheda camera c'è `<div data-ciak-slot="anteprima" data-id="{id}">`. L'app ci mette il suo `<video>`; se non lo fa resta l'immagine d'esempio.

## Slot per il video e il QR

Il video non passa per i messaggi. Dove serve c'è un segnaposto `<div data-ciak-slot="anteprima" data-id="…">` (anteprime) o `data-ciak-slot="qr"` (QR). L'app, sullo stesso dominio, ci inserisce il suo elemento.

## Segnaposto

Dati d'esempio: nome «Chiara M.», sessione «7F3K-92QD», codici e storico. `accedi` e i collegamenti a Privacy, Termini, Aiuto non portano da nessuna parte.
