# Mockup 03 — Dashboard riservata al titolare (pagina 21; pagina 2 dell'artifact)

- **Artifact:** https://claude.ai/artifact/8LP4up24sXP1sU2HxtNoq5 — pagina "2 · Dashboard del titolare" (6 schede interattive: PC, iPad, telefono × scuro, chiaro).
- **Modalità Base:** Panoramica (iscritti, nuovi, sessioni oggi, camere per sessione, minuti registrati, sessioni al giorno, errori principali) e Codici invito.
- **Modalità Avanzata:** in più "Utenti e sessioni" (ricerca, cronologia di eventi ed errori, browser e versione, stato di collegamenti e trasferimenti) e "Ultimo accesso" nella Panoramica.
- **Codici invito:** per chi, durata del pass (6/12/24/48 h), da usare entro, usi massimi, **permessi a interruttori** con profili Prova / Standard / Completo / Personalizzato (regia, collegare camere e quante, qualità alta, slow-mo e time-lapse, trasferire i file, copia online, salvare profili e preset), riepilogo "Il pass darà…", creazione con codice mostrato una sola volta, elenco con revoca.
- **Dati:** solo di esempio; solo conteggi ed eventi tecnici, mai il contenuto dei video.
- **Sorgente:** `sorgenti/gen_dashboard.py` (scrive le schede in `../01-home/sorgenti/project/` e `boards.json`, registrato da `gen9.py`).
