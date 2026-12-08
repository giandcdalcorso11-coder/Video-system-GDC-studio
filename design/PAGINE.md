# Le 20 pagine della webapp Ciak Stuff

Ordine di creazione dei mockup. Stato: ✅ fatto · 🟡 in corso · ⬜ da fare.
Ogni pagina: tre layout (PC, iPad, telefono) × due temi (scuro, chiaro).

## A · Ingresso
| # | Pagina | Stato |
|---|---|---|
| 1 | Home pubblica — scelta del ruolo dai dispositivi nella grafica | ✅ v. 2026-12-06 (da rifinire se serve) |
| 2 | Accesso e registrazione (con campo "codice invito": pass a ore per i tester, vedi sessione v69) | ⬜ **prossima** |
| 3 | Scelta ruolo | ⬜ |
| 4 | Entra con codice | ⬜ |

## B · Regia
| # | Pagina | Stato |
|---|---|---|
| 5 | Nuova sessione | ⬜ |
| 6 | Regia in sessione | ⬜ |
| 7 | Aggiungi camera | ⬜ |
| 8 | Dettagli camera e impostazioni | ⬜ |
| 9 | File e trasferimenti | ⬜ |
| 10 | Fine sessione | ⬜ |

## C · Camera
| # | Pagina | Stato |
|---|---|---|
| 11 | Collegamento e permessi | ⬜ |
| 12 | Camera in ripresa | ⬜ |
| 13 | Invio file e fine sessione | ⬜ |

## D · Account
| # | Pagina | Stato |
|---|---|---|
| 14 | Le mie sessioni | ⬜ |
| 15 | **Impostazioni** (tema Auto/Chiaro/Scuro, notifiche, account, altro da decidere) | ⬜ |
| 16 | Piani e pagamenti (prima va deciso cosa è gratis e cosa a pagamento) | ⬜ |
| 17 | Cloud (in arrivo, per ultimo) | ⬜ |

## E · Servizio
| # | Pagina | Stato |
|---|---|---|
| 18 | Privacy, consenso e termini | ⬜ |
| 19 | Errori e stati vuoti | ⬜ |
| 20 | Aiuto e guida rapida | ⬜ |

## Ordine di costruzione del codice (diverso da quello dei mockup)
1. Stile condiviso e pagine 5–13 sull'app esistente. 2. Nuovo Supabase dedicato. 3. Pagine 1, 3, 4 e privacy. 4. Accesso e account. 5. Dominio. 6. Piani e pagamenti. 7. Cloud.
Il dominio va scelto prima di creare il nuovo Supabase (indirizzi di ritorno del login e mittente email); l'acquisto può aspettare.
