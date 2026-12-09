# Pagina 4 · Entra con codice

La camera (telefono) entra in una sessione: **scansiona il QR** della regia oppure **scrive il codice** a otto caratteri (come `7F3K-92QD`, senza le lettere O e I). Poi dà un nome alla camera, vede cosa chiede il telefono (fotocamera, microfono; i video restano sul telefono) e aspetta che la regia lo accetti.

- **Sorgente:** `sorgenti/gen_codice.py` (scrive `Codice-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "5 · Entra con codice").
- **Via veloce (2026-12-09):** "Entra subito" (o QR letto) porta direttamente all'attesa della regia, con nome automatico "Camera N" (si cambia dopo dalle impostazioni della camera). Un solo tocco. Il nome facoltativo resta dietro "Prima voglio dare un nome alla camera".
- **Passi:** 1 codice o QR · (facoltativo) nome della camera · attesa della regia (accettata / rifiutata).
- **Esiti del codice** (nel mockup "Entra" li mostra uno dopo l'altro): sessione trovata, codice non trovato, sessione conclusa, sessione al completo, troppi tentativi.
- **Aperti:** codice a 8 caratteri e scadenza delle sessioni non esistono ancora nell'app (docs/ARCHITETTURA.md); la schermata della camera in sessione (pagina 7) segue.
