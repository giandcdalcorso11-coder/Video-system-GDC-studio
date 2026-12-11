# Pagina 12 · Camera in ripresa

Il telefono mentre riprende: immagine a tutto schermo con griglia dei terzi; in alto nome (Camera 3), badge REC con tempo, batteria e collegamento, menu "…" (cambia nome, schermo acceso, esci dalla sessione); zoom 1×, 2×, 3×; in basso modo di ripresa (scelto dalla regia), spazio e numero di clip. Su PC il telefono è mostrato in una cornice, con un riquadro che spiega i due casi.

**I comandi dipendono dalla regia (permesso "Comandi sul telefono"):**
- **Sì:** compaiono il pulsante **REC / STOP** e il pulsante **Foto**.
- **No:** nessun pulsante; il telefono mostra "In attesa della regia" o "Sta registrando" e lo stato. Lo STOP della regia ferma sempre la camera.
- Il permesso si dà dalla regia (pagina 6): per tutte le camere ("Spenti" / "Accesi per tutte") o per ogni camera (chip sulla scheda); si imposta anche in "Dettagli camera" (pagina 8), in "Nuova sessione" (pagina 5) e nei preset. Vale anche per i telefoni che entreranno. Spento di default.

- **Sorgente:** `sorgenti/gen_camera.py` (scrive `Camera-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "13 · Camera in ripresa").
- **Mockup:** "Esempio: la regia toglie / dà i comandi" e "Esempio: la regia avvia / ferma la ripresa". Lo zoom è locale e sempre disponibile; il modo (Video, Time-lapse) lo sceglie la regia.
