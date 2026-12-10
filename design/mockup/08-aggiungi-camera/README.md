# Pagina 7 · Aggiungi camera

Finestra aperta dal pulsante "Aggiungi camera" della regia (un solo pulsante, in alto): sopra la regia sfocata, con QR, codice a 8 caratteri (7F3K-92QD), "Copia il codice" e "Copia il link", interruttore "Chiedi conferma ai nuovi telefoni" (acceso di default) ed elenco "Camere collegate: N di 4" con i telefoni in attesa (Accetta / Rifiuta, **Accetta tutte** se sono più di uno). Su telefono è un foglio che sale dal basso.

- **Sorgente:** `sorgenti/gen_aggiungi.py` (scrive `Aggiungi-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "8 · Aggiungi camera").
- **Pro:** oltre 4 camere è Pro: accettando il quinto telefono compare l'avviso con "Vedi i pass" (pass a ore o Pro mensile). Il limite di 4 è quello usato nei mockup; da confermare.
- **Mockup:** "Esempio: arriva un telefono" simula gli arrivi. I telefoni già noti rientrano da soli (come in docs/ARCHITETTURA.md).
