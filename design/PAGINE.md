# Le 20 pagine della webapp Ciak Stuff

Ordine di creazione dei mockup. Stato: ✅ fatto · 🟡 in corso · ⬜ da fare.
Ogni pagina: tre layout (PC, iPad, telefono) × due temi (scuro, chiaro).

## A · Ingresso
| # | Pagina | Stato |
|---|---|---|
| 1 | Home pubblica — scelta del ruolo dai dispositivi nella grafica | ✅ v. 2026-12-06 (da rifinire se serve) |
| 2 | Accesso e registrazione | ✅ v. 2026-12-08 (6 schede, interattive; da rifinire se serve). **Campo "Hai un codice invito?" disegnato il 2026-12-08** (il pass parte dal primo uso, confermato secondo il documento v70) (pass a ore per i primi test di terzi) con stati vuoto, valido ("Pass attivo per 6 ore"), non valido, scaduto, già usato, troppi tentativi |
| 3 | ~~Scelta ruolo~~ — **assorbita dalla Home** (2026-12-09): il ruolo si sceglie toccando i dispositivi nella Home. Lo **storico delle sessioni e i preset** dell'account stanno nell'intestazione della Home (pulsante col nome → pannello "Il tuo spazio"; senza account resta "Accedi"). **Editor dei preset** (2026-12-09), nello stesso pannello: nome, tipo di attività, testi (nome del locale, come si chiamano le camere), colore, modo di partenza, qualità, camere previste, dove restano i file, permesso REC dal telefono, vista di partenza; time-lapse, qualità alta e più di 4 camere sono Pro (il preset si salva, quelle voci restano bloccate finché non c'è un pass o il Pro mensile); si può duplicare ed eliminare. La schermata completa dello storico non è ancora una pagina: si decide con la 15 (Impostazioni) | ✅ |
| 4 | Entra con codice | ✅ prima versione 2026-12-09 (6 schede interattive: QR o codice, **via veloce "Entra subito" con un tocco**, nome della camera facoltativo, attesa della regia, 4 esiti d'errore) |

## B · Regia
| # | Pagina | Stato |
|---|---|---|
| 5 | Nuova sessione | ✅ prima versione 2026-12-09 (6 schede interattive: un tocco "Crea sessione", personalizzazione facoltativa, QR e codice, camere che arrivano con Accetta/Rifiuta) |
| 6 | Regia in sessione | ✅ prima versione 2026-12-09 (6 schede interattive: 4 viste (Automatico, Singola, Scorrimento, Personalizzato), schede camera, REC tutte/STOP tutte, Segna, collegamento perso). **Niente Base/Avanzata nell'app pubblica** (strumento di debug del titolare: resta solo nella Dashboard riservata, pagina 21); un solo pulsante "Aggiungi camera", in alto) |
| 7 | Aggiungi camera | ✅ prima versione 2026-12-09 (6 schede interattive: QR, codice, link, conferma dei telefoni nuovi, Accetta/Rifiuta/Accetta tutte, avviso Pro oltre 4 camere) |
| 8 | Dettagli camera e impostazioni | ✅ prima versione 2026-12-10 (6 schede interattive: nome, anteprima REC/STOP, stato, Video/Time-lapse con intervallo, qualità, zoom, permessi, file della camera, scollega con conferma) |
| 9 | File e trasferimenti | ✅ prima versione 2026-12-10 (6 schede interattive: avanzamento, clip per camera, destinazione, modo automatico/manuale/sui telefoni, disco pieno, segnali per il montaggio). **Dalla regia (6):** barra di trasferimento su ogni scheda camera, che apre questa pagina |
| 10 | Fine sessione | ✅ prima versione 2026-12-10 (6 schede interattive: riepilogo, trasferimenti in sospeso / camera in registrazione / tutto trasferito, attesa, sessione conclusa, account o senza). Terminare a trasferimenti non finiti: pulsante "Termina comunque (non consigliato)" e schermata di avviso (clip a rischio). Il pulsante "Termina sessione" è in alto nella regia (6) |

## C · Camera
| # | Pagina | Stato |
|---|---|---|
| 11 | Collegamento e permessi | ✅ prima versione 2026-12-11 (6 schede interattive: permessi fotocamera e microfono, pronta a riprendere, permesso negato, solo microfono negato) |
| 12 | Camera in ripresa | ✅ prima versione 2026-12-11 (6 schede interattive). **I comandi REC, STOP e foto si vedono solo se la regia li ha dati a quella camera** (permesso "Comandi sul telefono", per tutte o per camera: regia 6, dettagli 8, nuova sessione 5, preset); senza permesso il telefono mostra solo lo stato |
| 13 | Invio file e fine sessione | ✅ prima versione 2026-12-11 (6 schede interattive: invio con avanzamento, collegamento interrotto e ripresa, file tenuti sul telefono, file consegnati, la regia termina la sessione con o senza clip rimaste) |

## D · Account
| # | Pagina | Stato |
|---|---|---|
| 14 | Le mie sessioni | ✅ prima versione 2026-12-11 (6 schede interattive: storico completo per mese con ricerca per nome o codice, filtro "Da scaricare", riga che si apre con codice, durata, clip, punti segnati; "Scarica i file mancanti", "Salva come preset", "Elimina dallo storico" con conferma; sessione in corso; stato vuoto. Nella Home restano solo le ultime 4) |
| 15 | ✅ prima versione 2026-12-11 (6 schede interattive) — **Impostazioni**: tema Automatico/Chiaro/Scuro, account (piano, esci, elimina con conferma) o "senza account", notifiche (3 interruttori), **codice sessione per l'assistenza con "Copia il codice"** (richiesto v72; vale anche senza account; sessione in corso o ultima sessione), link a Privacy e Aiuto |
| 16 | Piani e pagamenti (prima va deciso cosa è gratis e cosa a pagamento) | ⬜ |
| 17 | Cloud (in arrivo, per ultimo) — **a fine lavoro togliere le scritte "in arrivo" (vedi Promemoria in fondo)** | ⬜ |

## E · Servizio
| # | Pagina | Stato |
|---|---|---|
| 18 | Privacy, consenso e termini — **Richiesto (v72):** informativa sul registro tecnico delle sessioni per tutti, anche senza account, con periodo di conservazione | ⬜ |
| 19 | Errori e stati vuoti — **Richiesto (v72):** la schermata di errore mostra il **codice sessione** | ⬜ |
| 20 | Aiuto e guida rapida | ⬜ |

## F · Amministrazione (solo titolare, non per gli utenti)
| # | Pagina | Stato |
|---|---|---|
| 21 | ✅ prima versione 2026-12-08 (6 schede interattive; codici invito con permessi a interruttori) — **Dashboard riservata al titolare** — modalità **Base**: iscritti (totale, nuovi, ultimo accesso), sessioni al giorno, camere per sessione, minuti registrati, errori principali. Modalità **Avanzata** (debug e servizio clienti): ricerca di un utente o di una sessione, cronologia di eventi ed errori, browser e versione dell'app, stato dei collegamenti e dei trasferimenti. Solo conteggi ed eventi tecnici, mai il contenuto dei video. Richiesta dalla sessione Sistema (documento di sessione, voce 2026-12-07 16:33). Sezione codici invito: per chi, durata in ore, scadenza, usi massimi, permessi a interruttori (regia, camere e quante, qualità alta, slow-mo e time-lapse, trasferimento file, copia online, profili e preset), elenco con revoca — **Richiesto (v72):** ricerca di una sessione per codice sessione, anche per utenti anonimi | ⬜ |

## Ordine di costruzione del codice (diverso da quello dei mockup)
1. Stile condiviso e pagine 5–13 sull'app esistente. 2. Nuovo Supabase dedicato. 3. Pagine 1, 3, 4 e privacy. 4. Accesso e account. 5. Dominio. 6. Piani e pagamenti. 7. Cloud.
Il dominio va scelto prima di creare il nuovo Supabase (indirizzi di ritorno del login e mittente email); l'acquisto può aspettare.

## Promemoria: scritte "in arrivo" del cloud
Finché il cloud non esiste, i mockup lo dicono "in arrivo" in tre punti: la Home (riquadro Cloud), la pagina Accesso (funzioni Pro, "Cloud online per 7 giorni…") e la Dashboard (permesso "Copia online"). Ogni punto ha l'attributo `data-soon="cloud"` nei sorgenti (`gen9.py`, `gen_accesso.py`, `gen_dashboard.py`).
**Quando si disegna o si costruisce la pagina 17 (Cloud), cerca `grep -rn 'data-soon' design/` e togli tutte le scritte "in arrivo".** La riga 17 qui sopra rimanda a questo promemoria.
