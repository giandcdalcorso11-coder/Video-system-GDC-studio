# Pagina 9 · File e trasferimenti

Dove la regia vede e controlla i file: avanzamento totale (clip trasferite, GB, tempo stimato, Pausa/Riprendi), avviso se la cartella non risponde (pausa e ripartenza da sole), elenco delle clip per camera con stato (in coda, in trasferimento con barra, trasferita e controllata, sul telefono, in pausa) e "Invia ora"; a lato: destinazione (cartella del computer con prova riuscita, oppure memoria del dispositivo con "Salva", tetto 1,5 GB su iPad), quando partono (Automatico, Manuale, Tieni sui telefoni), "Elimina dal telefono dopo il controllo", anteprima durante i trasferimenti, segnali per il montaggio (CSV e marcatori DaVinci Resolve).

- **Sorgente:** `sorgenti/gen_file.py` (scrive `File-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "10 · File e trasferimenti").
- **Regola dell'app:** una clip per camera e al massimo due camere insieme (simulato dal mockup).
- **Dalla regia (pagina 6):** ogni scheda camera ha una barra di avanzamento dei trasferimenti (o "In ripresa: i file partono dopo lo STOP"); toccandola si apre questa pagina.
- **Mockup:** "Esempio: disco pieno" mostra l'avviso; i nomi dei file seguono `Camera<N>_<nome>_<data>_<ora>.mp4`.
