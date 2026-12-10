# Pagina 10 · Fine sessione

La regia termina la sessione (pulsante "Termina sessione" in alto nella regia). Riepilogo (durata, camere, clip, punti segnati) e tre casi: **ci sono ancora trasferimenti** ("Aspetta i trasferimenti, poi termina" oppure "Termina adesso: i file restano sui telefoni"), **una camera sta ancora registrando** ("Ferma tutto e termina"), **tutto già trasferito** ("Termina la sessione"). Attesa con barra di avanzamento, poi **Sessione conclusa**: cartella sul PC, "Apri la cartella", esporta i segnali (CSV, DaVinci Resolve), "Nuova sessione". Con account: "Salvata nel tuo storico" e "Salva queste impostazioni come preset"; senza account: resta solo la cartella, con invito a creare l'account gratuito.

- **Sorgente:** `sorgenti/gen_fine.py` (scrive `Fine-*.dc.html` in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`, pagina del canvas "11 · Fine sessione").
- **Coerenza con l'app (docs/ARCHITETTURA.md):** "Nuova sessione" crea un canale e un QR nuovi; i telefoni collegati prima non rispondono più e le loro clip restano sul telefono.
- **Mockup:** i due "Esempio" in fondo cambiano caso e account.
