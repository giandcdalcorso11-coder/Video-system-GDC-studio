# Reel 04 — "Come puoi riprendere" (tipologie di ripresa)

**Versione 4 · 2026-12-10** (aggiunto "anche durante una ripresa": confermato da Gianluca, implementato nella r62; la v3 è approvata e salvata in `../assets/video-finiti/reel-04-v3.mp4`, la v4, approvata il 2026-12-10, la sostituisce in `assets`) (foto sotto la scritta; torcia con cono di luce reale) — v2:  (Slow Motion senza "in arrivo", pillole dello scatto perpetuo, torcia più lenta e separata dal fuoco) · 9:16, 24,8 s, motion graphics, 120 BPM, musica ed effetti sintetici · **Stato:** video prodotto (`reel-04-v4.mp4`, in chat). Primo dei due reel "overview" (decisione di Gianluca: due reel da ~20 s, un filone sulle **tipologie di riprese**, l'altro sulle **modifiche e le impostazioni**).
Un telefono al centro cambia modo capitolo dopo capitolo; il testo grande dice il nome del modo, una riga sotto lo spiega.

## Storyboard
| Tempo | Capitolo | Immagine | Testo | Stato reale |
|---|---|---|---|---|
| 0,3–1,8 | hook | testo | "Come puoi **riprendere**?" | — |
| 1,8–4,2 | **Video** | REC con timecode | "REC e STOP, da una camera o da tutte." | prototipo |
| 4,2–6,6 | **Time-lapse** | scena velocissima, chip ×24 | "Ore compresse in pochi secondi." | prototipo |
| 6,6–9,0 | **Slow Motion** | scena lentissima, chip ×0,25 | "Ogni dettaglio, al rallentatore." | **da implementare** (decisione 2026-12-10: i reel si pubblicano a app finita: niente "in arrivo") |
| 9,0–11,4 | **Foto** | flash + scatto, la foto esce come polaroid e si ferma sotto la scritta | "Uno scatto, quando vuoi." | prototipo |
| 11,4–14,6 | **Scatto perpetuo** | 6 foto in fila; pillole "ogni 20 s" e "per 10 minuti" che poi cambiano (ogni 30 s, per 20 minuti) con un lampo giallo | "Foto a cadenza regolare, anche durante una ripresa. Tutto modificabile secondo le tue esigenze." | prototipo (fix r61 da verificare); **"anche durante una ripresa": implementato nella r62 (2026-12-10), da provare su dispositivi; poi aggiungere la frase al capitolo** |
| 14,6–16,0 | **Zoom** | l'immagine si avvicina, chip ×1,0 → ×2,2 | "Avvicini senza muoverti." | prototipo |
| 16,0–18,4 | **Torcia** (2,4 s, solo torcia) | la scena è al buio, compare una torcia di lato rivolta verso il telefono, si accende (click, bagliore) e un cono di luce che parte dalla lente illumina la scena | "Accende la luce quando c'è buio." | prototipo, solo se il telefono la offre |
| 18,4–20,4 | **Fuoco ed esposizione** (capitolo separato) | l'immagine è sfocata, il riquadro del fuoco si aggancia (giallo), uno slider a lato cambia l'esposizione | "Tocca per mettere a fuoco, regola la luce come vuoi." | prototipo, solo se il telefono li offre |
| 20,4–24,8 | chiusura | barre → bacchetta batte → logo Ciak Stuff | "Un progetto by GDC Stuff · ● IN COSTRUZIONE · @giandcdalcorso" | — |

## Audio (sintetico, `sorgenti-motion/audio-reel-04.py`)
Beat a 120 BPM; whoosh + tick a ogni capitolo; beep e scatto sul REC (2,2 s); pellicola veloce sul time-lapse; swell grave sullo slow motion; flash + scatto sulla foto (9,5 s); uno scatto per ogni foto dello scatto perpetuo e un tick quando le pillole cambiano valore (13,2 e 13,7 s); sweep che sale sullo zoom; sulla torcia drone nel buio, **click e luce a 16,95 s**; sul fuoco beep di aggancio a 19,2 s e tick dello slider; ciak a 21,1 s e scatto sul logo a 21,5 s. Audio non ascoltato da me.

## Credibilità
- **Slow Motion** compare come funzione esistente (decisione di Gianluca, 2026-12-10, come il cloud): **non pubblicare il reel finché non esiste** (vedi `../documenti/checklist-prima-di-pubblicare.md`). Nota tecnica: nel prototipo il ralenti era rimandato perché dal browser non esistono i 120/240 fps (solo 60 dove il telefono li dà): il reel va allineato a ciò che l'app farà davvero.
- Il telefono mostrato è una ricreazione del mockup (scene del mockup Home), non l'app.
- Scatto perpetuo: fix della fine del tempo (r61) non ancora verificato su dispositivo; i valori mostrati (20 s, 10 minuti, 30 s, 20 minuti) sono esempi di impostazioni modificabili.
- Il riquadro del fuoco e lo slider dell'esposizione dipendono da ciò che il telefono dichiara (controlli avanzati "solo se il telefono li offre").

## Didascalia (bozza)
> Come puoi riprendere con Ciak Stuff? Video, time-lapse, slow motion, foto, scatto perpetuo, zoom, torcia, fuoco ed esposizione… slow motion.
> Un progetto by GDC Stuff, ancora in costruzione. Qual è la modalità che useresti di più? 👇

## Hashtag
`#GDCStuff #CiakStuff #maker #videomaker #contentcreator #timelapse #multicamera #behindthescenes #reel`
