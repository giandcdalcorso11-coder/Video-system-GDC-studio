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

Dalla schermata all'app:
- `{ciak:"pronto", schermata:"06-regia", azioni:[...], bind:[...], liste:[...]}` appena caricata, con l'elenco di ciò che sa fare.
- `{ciak:"azione", action:"rec-tutte", payload:{...}}` a ogni tocco.

Dall'app alla schermata:
- `{ciak:"stato", bind:{...}, liste:{camere:[...]}, tema, dispositivo}`. Si può rimandare in qualsiasi momento: la schermata aggiorna solo ciò che c'è.

**Due modi.** Finché non arriva il primo `stato`, la schermata è in *prova*: tutto funziona da solo con dati d'esempio (come i mockup). Dal primo `stato` è in *app*: le azioni «di servizio» (REC, termina, aggiungi…) non fanno più nulla in locale, mandano solo il messaggio e l'aspetto cambia solo con `stato`. Le azioni «solo aspetto» (cambio tema, aprire un pannello, scegliere la vista) restano locali e vengono comunque segnalate.

## 01 · Home

Azioni
- `scegli-regia` tocco sul portatile al centro (hub).
- `scegli-camera` tocco su un telefono. Payload `{n}`.
- `accedi` (se non c'è un account).
- `apri-il-mio-spazio` pulsante con il nome dell'account (solo aspetto).
- `apri-sessione` riga dello storico. Payload `{id}`.
- `usa-preset` Payload `{id}`.
- `nuovo-preset`, `salva-preset` Payload `{preset}`, `duplica-preset` `{id}`, `elimina-preset` `{id}`.
- `vedi-tutte-le-sessioni`, `impostazioni`, `esci`.
- `come-funziona`, `aiuto`, `privacy`, `termini`.
- Solo aspetto: `cambia-tema`, `rivedi-apertura`.

Bind: `account-nome`, `account-iniziale`, `account-piano`, `account` (`si` o `no`).
Liste: `storico` (`id`, `titolo`, `quando`, `dettaglio`), `preset` (`id`, `nome`, `attivita`, …).
Stati: apertura animata, senza account, con account, spazio aperto, editor del preset.

## 06 · Regia in sessione

Azioni
- Tutte le camere: `rec-tutte`, `stop-tutte`, `segna`, `foto-tutte`, `scatto-perpetuo-tutte` `{attivo}`, `modo-tutte` `{modo: video|rallentatore|timelapse}`, `comandi-telefoni-tutti` `{attivo}`.
- Sessione: `aggiungi-camera`, `termina-sessione`, `modifica-titolo` `{titolo}`.
- Camera: `rec-camera`, `stop-camera`, `foto-camera`, `scatto-perpetuo-camera` `{id, attivo}`, `modo-camera` `{id, modo}`, `comandi-telefono-camera` `{id, attivo}`, `apri-trasferimenti` `{id}`.
- Solo aspetto: `vista` `{vista: auto|singola|scorrimento|personalizzato}`, `cambia-tema`, `modifica-titolo-apri`, `vista-camera` `{id}`, `vista-precedente`, `vista-successiva`, `sposta-camera`, `ridimensiona-camera`, `ripristina-disposizione`, `indietro`.
- Il pulsante grande manda `rec-tutte` quando è fermo e `stop-tutte` quando registra; il pulsante di ogni camera manda `rec-camera` o `stop-camera`.

Bind (testi che si sostituiscono): `titolo-sessione`, `codice-sessione`, `camere-n`, `tempo`, `messaggio`.
Bind (solo letto dalla logica, non mostrato): `stato-registrazione` (`pronto` o `registrazione`): decide se il pulsante grande è REC tutte o STOP tutte.
Lista `camere`: `id`, `nome`, `stato`, `batteria`, `registra` (si/no), `modo`, `comandi` (si/no), `foto` (numero), `scatto-perpetuo` (si/no), `trasferimento-percentuale`, `trasferimento-testo`, `perso` (si/no).
Stati: pronto, in registrazione, camera senza collegamento, nessuna camera.

## Segnaposto

Dati d'esempio: nome «Chiara M.», sessione «7F3K-92QD», codici e storico. `accedi` e i collegamenti a Privacy, Termini, Aiuto non portano da nessuna parte.
