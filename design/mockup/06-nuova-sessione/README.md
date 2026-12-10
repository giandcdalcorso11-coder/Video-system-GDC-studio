# Pagina 5 · Nuova sessione

La regia crea la sessione. **Un tocco: "Crea sessione"**; tutto il resto è facoltativo dietro "Personalizza prima" (nome della sessione, preset di partenza, camere previste, "Chiedi conferma ai nuovi telefoni"). Poi **Sessione pronta**: QR, codice a 8 caratteri (7F3K-92QD), copia codice e link, elenco delle camere che arrivano (Accetta / Rifiuta) e "Apri la regia" (pagina 6).

- **Sorgente:** `sorgenti/gen_nuova.py` (scrive `Nuova-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "6 · Nuova sessione").
- **Preset:** con account compaiono i preset salvati (Intervista, Concerto, Escape room); senza account un invito ad accedere. Più di 4 camere è Pro: si sceglie, ma resta bloccato senza pass a ore o Pro mensile.
- **Mockup:** "Esempio: arriva una camera" e "Esempio: senza account" servono solo a vedere gli stati.
- **Aperti:** codice a 8 caratteri e QR reale non esistono ancora; il nome della sessione oggi non viene mandato ai telefoni (docs/ARCHITETTURA.md).
