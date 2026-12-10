# Supabase dedicato di Ciak Stuff: cosa è pronto (NON ancora applicato)

Questi file sono preparati in attesa del progetto Supabase dedicato. **Non vanno applicati al progetto condiviso "GDC-project 2"** (contiene tabelle e funzioni di un'altra app).

Ordine di applicazione sul progetto nuovo:
1. `migrations/0001_controllo.sql` — interruttori di emergenza e titolari (`app_control`, `owners`, `control_log`).
2. `migrations/0002_codici_pass.sql` — codici invito e pass a ore (`access_codes`, `passes`) e funzione di riscatto.
3. `migrations/0003_registro_tecnico.sql` — registro tecnico per tutti (con codice sessione) e pulizia dopo N giorni.
3b. `migrations/0004_limiti.sql` — limiti contro gli abusi: chiamate al relay (12 all'ora per canale, 3000 al giorno in totale) e dimensione del registro tecnico.
4. Funzioni: `functions/gdc-turn` (relay Cloudflare, rispetta lo stop), `functions/redeem-code` (riscatto codice con limite di tentativi). Segreti da impostare: `TURN_API_TOKEN` (Cloudflare), eventualmente `TURN_KEY_ID`.
5. Dopo aver creato il tuo utente (accesso Google), inserire il suo id in `owners`: `insert into owners(user_id) values ('<uuid>');`
6. Nell'app: `docs/control.js` legge `app_control` con la chiave pubblica (fallisce in modo "aperto": se la tabella non c'è o la rete cade, l'app continua).

Da decidere prima di applicare: giorni di conservazione del registro tecnico (proposta 30), dominio (indirizzi di ritorno del login), nome del progetto.

## Interruttori di emergenza (`app_control`, una sola riga)
| Campo | Effetto nell'app |
|---|---|
| `stop_all` | avviso a tutta pagina, niente nuove sessioni né nuove camere né relay; le clip già registrate restano al sicuro sul telefono |
| `block_new_sessions` | la regia non può creare sessioni nuove |
| `block_new_cameras` | la regia rifiuta le camere nuove (quelle già in elenco rientrano) |
| `relay_off` | `gdc-turn` non dà credenziali: le anteprime passano solo in diretta |
| `cloud_off` | copia online disattivata (quando esisterà) |
| `notice` | messaggio mostrato a tutti in alto |
| `reload_after` | data/ora: le pagine aperte prima di quel momento chiedono di ricaricare |

Limite: l'app gira nel browser di ognuno; chi è offline o ha una versione senza `control.js` non vede gli interruttori. Lo stop non cancella mai le clip.
