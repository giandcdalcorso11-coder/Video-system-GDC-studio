# Pagina 11 · Collegamento e permessi (camera)

Il telefono, dopo che la regia lo ha accettato (seguito della pagina 4): "Ultimo passo: i permessi" con la conferma del collegamento ("Collegato a Sessione del 9 dicembre", "accettato come Camera 3"); "Consenti fotocamera e microfono" apre la richiesta del telefono (mockup); poi **Sei pronto a riprendere** (anteprima, fotocamera e microfono pronti, collegamento diretto, spazio per riprendere, batteria, "Vai alla camera"). Casi: **permesso negato** (come cambiarlo su iPhone/iPad e su Android, "Riprova", "Lascia la sessione") e **solo il microfono negato** (i video non avranno l'audio; "Continua senza audio").

- **Sorgente:** `sorgenti/gen_permessi.py` (scrive `Permessi-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "12 · Collegamento e permessi").
- **Da confermare:** "Continua senza audio" è una proposta (non descritta in docs/ARCHITETTURA.md); i percorsi delle impostazioni di iPhone e Android sono indicativi e cambiano con la versione del sistema.
- **Mockup:** "Esempio: solo il microfono negato" e "Ricomincia" in fondo alla scheda.
