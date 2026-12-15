# Preset: cosa può contenere (bozza di lavoro)

**Versione 2 · 2026-12-13.** Decisioni di Gianluca (v2): (1) molte voci sono **spunte**, non selettori; (2) i modi di ripresa non si escludono: il preset sceglie solo il **pulsante principale di avvio** (gerarchia dei pulsanti), gli altri restano disponibili; (3) identità = campi di testo (nome e, facoltativo, info aggiuntive); (4) il **colore** del preset segue l'app: senza account+Pro/pass è quello dell'app e non si cambia, con account+Pro/pass si può scegliere; (5) tipo di attività e numero di camere non sono più voci del preset. Già nel mockup Home (editor dei preset).

**Versione 1 · 2026-12-13.** Elenco ricavato dalle pagine dei mockup (Home, Nuova sessione, Regia, Dettagli camera, File e trasferimenti, Impostazioni) e dal prototipo (`docs/`). Serve a decidere cosa mettere in un preset «degno di essere salvato, tenuto e riutilizzato». Regole già decise: i preset sono dell'account gratuito; le funzioni Pro si salvano comunque ma restano bloccate senza Pro o pass; il numero di camere NON è un'impostazione (è un limite del piano: 4 gratis, 8 con Pro o pass).

Legenda: ✅ già presente nei mockup · 🧩 nel prototipo ma non ancora nei mockup · 💡 proposta nuova · 💰 funzione Pro.

## A. Identità del preset
| Voce | Stato | Note |
|---|---|---|
| Nome del preset | ✅ | |
| Tipo di attività (Studio, Sport, Esperienze, Eventi) | ✅ | Oggi nel mockup Home ci sono ancora i vecchi nomi (Generico, Sport, Go-kart ed escape room, Locali ed eventi): da allineare ai quattro nuovi. |
| Nome del locale / progetto | ✅ | Compare nelle schermate e nei nomi dei file. |
| Colore del preset | ✅ | |
| Descrizione breve (una riga) | 💡 | È la «nota» che si vede quando lo scegli. |

## B. Ripresa (valori di partenza per tutte le camere)
| Voce | Stato | Note |
|---|---|---|
| Modo di partenza: Video / Foto / Time-lapse 💰 | ✅ (Video, Time-lapse) | Manca Foto. |
| Qualità: Standard / Alta 💰 (720p, 1080p, 4K dove il telefono lo dà) | ✅ Standard/Alta · 🧩 risoluzione | La risoluzione esatta è nel prototipo (`res`). |
| Orientamento: verticale / orizzontale | 💡 | Ora che c'è anche l'orizzontale. |
| Camera: posteriore / frontale | 🧩 (`facing`) | |
| Time-lapse: intervallo, fps, qualità, automatico/manuale 💰 | 🧩 | Nel mockup «restano ricordate per camera». |
| Scatto perpetuo: ogni quanto, per quanto tempo (anche senza limite) 💰 | ✅ nella Regia | |
| Slow motion (0,5×) 💰 (in sviluppo; valore interno «Rallentatore 2×») | ✅ nella Regia | |
| Zoom, torcia, fuoco ed esposizione di partenza | 💡 | Solo dove il telefono li offre. |

## C. Le camere (la parte che dà più valore a un preset)
| Voce | Stato | Note |
|---|---|---|
| «Scaletta» delle camere: per ogni posto un nome e un colore (es. Panoramica, Dettaglio, Volto) | 💡 | Quando un telefono entra prende il primo posto libero con quel nome. |
| Come chiami le camere (Camera, Pista, Stanza…) | ✅ | Si può tenere come regola semplice se non si vuole la scaletta. |
| Impostazioni diverse per posto (es. la camera «Dettaglio» in Alta con zoom 2×) | 💡 | Versione avanzata della scaletta. |

## D. Regia
| Voce | Stato | Note |
|---|---|---|
| Vista di partenza: Automatico / Singola / Scorrimento / Personalizzato | ✅ (in parte) | Nel mockup Home mancano Singola e Personalizzato. |
| Disposizione delle schede (Personalizzato: posizioni e misure) | 💡 | Si salva l'ultima disposizione. |
| Anteprima durante i trasferimenti: sì / no | ✅ | |
| Segni «Segna»: nomi dei segni pronti (es. Taglio, Highlight, Errore) | 💡 | Utile per montare. |

## E. Ingresso e permessi
| Voce | Stato | Note |
|---|---|---|
| Il telefono può usare REC, STOP e foto | ✅ | |
| Chiedi conferma ai nuovi telefoni | ✅ | |
| Postazione fissa (riprende da sola dopo un blocco) | ✅ | Per camere fisse (Esperienze, Eventi). |
| Camera sempre accesa / riapertura automatica | 🧩 (`autoCam`) | |

## F. File e consegna
| Voce | Stato | Note |
|---|---|---|
| Dove restano i file: sui telefoni / al PC in automatico | ✅ | |
| Cartella di destinazione e sottocartella (es. per sessione) | ✅ nella pagina File | Il percorso dipende dal dispositivo: nel preset solo la regola (cartella per data / per nome). |
| Quando partono i trasferimenti: automatico / manuale | ✅ | |
| Elimina dal telefono dopo il controllo | ✅ | |
| Percorso dei file: automatico / solo diretto / sempre tramite relay | ✅ | |
| Schema dei nomi dei file (es. Camera1_Nome_data_ora) | 💡 | Oggi fisso. |
| Libera spazio sul telefono in automatico | 🧩 (`autoFree`) | |

## G. Dopo la sessione
| Voce | Stato | Note |
|---|---|---|
| Copia nel cloud 💰 (in arrivo) | 💡 | Da mostrare solo quando il cloud esiste. |
| Esporta i segni per il montaggio (CSV) | ✅ | Solo come preferenza. |

## H. Cose che NON vanno nel preset
Tema chiaro/scuro/auto, notifiche, account, piano, lingua, codice per l'assistenza (sono impostazioni dell'utente o del dispositivo, non della sessione), numero di camere (limite del piano), nome della sessione (cambia ogni volta; si può proporre uno schema, ad esempio «Studio · data»).

## Proposta: tre livelli
1. **Base (si vede subito):** nome, tipo di attività, nome del locale, colore, modo di partenza, qualità, vista della regia, comandi sui telefoni, conferma nuovi telefoni, dove restano i file.
2. **Avanzato (aperto con «Altre impostazioni»):** orientamento, scaletta delle camere con nome e colore, scatto perpetuo e time-lapse, postazione fissa, percorso dei file, trasferimenti, nomi dei file, segni pronti.
3. **Futuro:** cloud, risoluzioni per posto, disposizione personalizzata della regia.
