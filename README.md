# Video System GDC Studio

Sistema multicamera per riprese di progetti (reel verticali 9:16): più punti di vista,
start/stop REC da remoto, dashboard di controllo. Il montaggio resta su DaVinci Resolve.

## Dove trovare cosa (tre sessioni di lavoro)
Il progetto è seguito in **tre sessioni**, ciascuna con la sua cartella. Il **documento di sessione** è la memoria comune: va letto all'inizio di ogni sessione e aggiornato alla fine.

| Sessione | Di cosa si occupa | Dove |
|---|---|---|
| **Sistema** (codice e funzionamento) | App, dashboard, camera, Supabase, test, architettura | `docs/` (app e note tecniche: `ARCHITETTURA.md`, `PIPELINE.md`, `RISULTATI-TEST.md`, `COSTI-E-PRICING.md`, `COMPETITOR-E-NOTE-DISTINTIVE.md`), `tests/`, `piano-test-interno.md` |
| **Grafica** | Mockup delle 20 pagine, marchio, stile | `design/` (`BRAND.md`, `PAGINE.md`, `mockup/`) |
| **Pubblicità** | Reel, video, strategia e documenti per Instagram | `marketing/` |

- **Documento di sessione (memoria comune):** `documento-sessione-video-system-gdc-studio.md`
- Attenzione: la cartella `docs/` è anche quella pubblicata con GitHub Pages (contiene l'app): i documenti di grafica e pubblicità vanno in `design/` e `marketing/`, non in `docs/`.
- Ogni sessione lavora sul proprio ramo e inserisce nel documento di sessione una voce con le decisioni prese.

## Stato
- `docs/dashboard.html` — dashboard (home con tutte le camere + pagina dettaglio per camera, rinominabili; camere **simulate**). Online con GitHub Pages: `/dashboard.html`.
- `docs/ARCHITETTURA.md` — come comunicano dashboard, telefoni ed ESP32.

## Obiettivi
- 2 camere iniziali (iPhone XR + secondo telefono), estendibile.
- Stato di ogni camera (offline / pronta / in REC), anteprima, REC singolo e globale.
- Movimento pan/tilt (segnaposto, servo in una fase successiva).
- ESP32 come cervello/telecomando (Bluetooth verso i telefoni, servo).

## Test sull'iPhone XR
`docs/camera-test.html` — pagina di prova da aprire in Safari sul telefono (fotocamera, risoluzioni, fps,
formati di registrazione, blocco schermo, batteria). Pubblicabile con GitHub Pages dalla cartella `/docs`
(serve HTTPS per usare la fotocamera).
