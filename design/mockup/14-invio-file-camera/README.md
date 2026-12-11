# Pagina 13 · Invio file e fine sessione (camera)

Il telefono manda i file alla regia e vede cosa succede alla fine. **Invio:** "Sto mandando i file alla regia" con avanzamento totale e per clip (consegnata e controllata, in invio con barra, in coda), rete, batteria, schermo acceso; se il collegamento salta compare "Collegamento interrotto. Riprendo da solo (tentativo N di 6)" con "Riprendi adesso"; se la regia ha scelto di tenere i file sui telefoni lo dice ("restano qui, non cancellarli"). **File consegnati:** tutto arrivato e controllato, "Esci dalla sessione". **La regia ha terminato la sessione:** se restano clip solo sul telefono, avviso "Attenzione: 2 clip (1,1 GB) sono ancora solo su questo telefono. Non cancellare i dati del sito e non svuotare la memoria"; altrimenti "Puoi chiudere la pagina"; "Torna alla Home".

- **Sorgente:** `sorgenti/gen_invio.py` (scrive `Invio-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "14 · Invio file e fine sessione").
- **Coerenza con l'app (docs/ARCHITETTURA.md):** una clip per camera alla volta, ripresa dopo interruzioni con fino a 6 tentativi e poi "Riprendi", file sempre sul telefono finché non sono arrivati e verificati.
- **Mockup:** tre "Esempio" in fondo alla scheda (collegamento interrotto, file tenuti sui telefoni, la regia termina la sessione).
- **Da decidere:** come si scaricano le clip rimaste sul telefono dopo la fine (oggi: chiedere alla regia).
