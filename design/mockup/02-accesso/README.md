# Mockup 02 — Accesso e registrazione (pagina 3 dell'artifact, pagina 2 dell'app)

- **Artifact:** https://claude.ai/artifact/8LP4up24sXP1sU2HxtNoq5 — pagina "3 · Accesso e registrazione" (6 schede: PC, iPad, telefono × scuro, chiaro; interattive).
- **Contenuto:** schede Accedi / Crea account; Continua con Google e con Apple; email con **link magico** (predefinito) oppure **password** ("Preferisco usare una password" / "Password dimenticata?"); consenso a privacy e termini (pagina 18) nella registrazione; stato "Controlla la posta" dopo l'invio del link; "Continua senza account" in evidenza; riquadro "Cosa cambia con un account": senza account (gratis), con account (gratis), pass a ore (da 4,99 €), Pro (9–12 €/mese), prezzi indicativi da `docs/COSTI-E-PRICING.md`.
- **Scelte di Gianluca (2026-12-07):** tutti e quattro i modi di accesso (link magico, email e password, Google, Apple); piani del documento come segnaposto.
- **Sorgenti:** `sorgenti/gen_accesso.py` (scrive le 6 schede in `../01-home/sorgenti/project/` e `boards.json`, che `gen9.py` registra nel canvas, pagina `accesso`). Le icone di Google e Apple sono segnaposto neutri: in app servono i pulsanti ufficiali.
- **Da verificare:** i pulsanti Google e Apple sono solo grafica, l'accesso vero va costruito (Supabase, dominio e indirizzi di ritorno: vedi ordine di costruzione in `design/PAGINE.md`).
