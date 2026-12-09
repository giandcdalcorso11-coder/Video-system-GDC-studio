# Pagina 3 · Scelta ruolo

> **Non più nel canvas (2026-12-09):** la scelta del ruolo si fa dalla Home (vedi `design/PAGINE.md`, riga 3). Questa pagina resta qui solo come bozza; per ripubblicarla basta riaggiungere `boards.json` in `gen9.py`.

Dopo l'accesso (o "Continua senza account") si sceglie il ruolo del dispositivo: **regia** (PC/iPad) o **camera** (telefono). Ogni ruolo è una scheda di vetro cliccabile con il disegno del dispositivo.

- **Sorgente:** `sorgenti/gen_ruolo.py` (scrive `Ruolo-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "5 · Scelta ruolo").
- **Interattiva:** il selettore "Senza account / Account / Con pass" è solo per il mockup e mostra la riga di stato (chip) e le schede sotto (preset e sessioni con account, invito a crearlo senza).
- **Collegamenti:** "Sono la regia" porta alla creazione della sessione (codice e QR); "Sono una camera" porta alla pagina 4, Entra con codice.
- Nessuna scritta "in arrivo", nessun prezzo.
