# Pagina 6 · Regia in sessione

La console della regia durante la sessione: intestazione con tema, nome e codice della sessione, "Aggiungi camera", barra delle viste (Automatico, Scorrimento, Personalizzato), schede delle camere (anteprima, numero, REC, batteria, stato, Video/Time-lapse per camera, REC/STOP singolo), riquadro tratteggiato "Aggiungi camera" e, in basso, la barra fissa con il tempo, "Segna" e **REC tutte / STOP tutte**.

- **Sorgente:** `sorgenti/gen_regia.py` (scrive `Regia-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "7 · Regia in sessione").
- **Viste (2026-12-09):** Automatico (griglia), **Singola** (una camera grande, si sceglie quale con i numeri o le frecce), **Scorrimento** (striscia orizzontale con tutte le camere, si scorre a destra e a sinistra), **Personalizzato** (ogni scheda ha ‹ › per spostarla e S/M/L per la misura, più "Ripristina disposizione"; il trascinamento libero resta da disegnare).
- **Come da docs/ARCHITETTURA.md:** su telefono si parte da Scorrimento (una camera alla volta, chip numerati con pallino rosso/verde), altrove da Automatico; "Personalizzato" qui mostra la griglia (spostare e ridimensionare le schede è da disegnare).
- **Niente Base/Avanzata (2026-12-09):** è un tasto di debug del titolare, non serve a chi usa l'app; resta solo nella Dashboard riservata (pagina 21), per uso interno. Un solo pulsante "Aggiungi camera", in alto. Il dettaglio per camera è la pagina 8.
- **Titolo modificabile (2026-12-09):** la matita accanto al titolo lo trasforma in un campo; la spunta lo salva. Il codice della sessione non cambia.
- **Mockup:** "Esempio: la camera 3 perde il segnale" mostra lo stato di collegamento perso e ripresa automatica. Il tempo parte con REC tutte. Anteprime disegnate, non vere.

- **Trasferimenti (2026-12-10):** ogni scheda camera ha in basso una barra di avanzamento dei trasferimenti (in coda, percentuale, "Tutto trasferito"; "In ripresa: i file partono dopo lo STOP" mentre registra). Toccandola si apre la pagina 9, File e trasferimenti.
- **Termina sessione (2026-12-10):** pulsante accanto ad "Aggiungi camera", apre la pagina 10, Fine sessione.
- **Comandi sui telefoni (2026-12-11):** riga "Comandi sui telefoni: Spenti / Accesi per tutte" sopra le schede e chip su ogni scheda camera (sì/no). Decide se il telefono ha i pulsanti REC, STOP e foto (pagina 12).
