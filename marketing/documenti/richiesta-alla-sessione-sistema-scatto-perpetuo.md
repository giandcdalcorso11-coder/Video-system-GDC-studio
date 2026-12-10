# Richiesta alla sessione Sistema — scatto perpetuo anche durante una ripresa

**ESITO (2026-12-10): fatta.** La sessione Sistema ha implementato la r62 (scatto perpetuo utilizzabile durante il REC); resta da provare su dispositivi (prova 8). Il testo sotto resta come riferimento.

**Data:** 2026-12-10 · da incollare nella sessione Sistema (codice e funzionamento)

> Ciao, dalla sessione Pubblicità: servirebbe poter avviare lo **scatto perpetuo anche mentre si sta registrando un video**, come già succede per la **foto singola** (che si può scattare durante la ripresa). Oggi in `docs/camera/09a-foto.js` lo scatto perpetuo non parte se c'è una ripresa in corso (e viceversa il time-lapse blocca lo scatto perpetuo). Obiettivo: durante un REC si può far partire una serie "una foto ogni N secondi per X minuti" senza interrompere la registrazione, con la regia che vede entrambe le attività attive e con le foto salvate/trasferite come le altre. Vanno considerati peso sul telefono (memoria e spazio), eventuali scatti che rallentano il video e come fermare la serie senza fermare il REC. Ci serve per poter scrivere "anche durante una ripresa" nel reel sulle tipologie di ripresa (da pubblicare quando l'app è finita). Grazie!
>
> Contesto: i reel sono preparati per quando l'app sarà completa; nei reel compaiono già come esistenti il cloud e la **Slow Motion** (oggi rimandata perché dal browser non esistono 120/240 fps): se non è prevista in app, dimmelo così il capitolo si toglie.
