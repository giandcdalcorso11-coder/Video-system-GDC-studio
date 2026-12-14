# Schermata 05 · Entra con codice (la camera entra in una sessione) in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('>Aiuto<','data-ciak-action="aiuto"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('>Scansiona il QR<','data-ciak-action="scansiona-qr" data-ciak-locale'),
 ('>Entra subito<',"data-ciak-action=\"entra-con-codice\" data-ciak-payload='{{codePay}}'"),
 ('>Prima voglio dare un nome alla camera<',"data-ciak-action=\"entra-con-nome\" data-ciak-payload='{{codePay}}'"),
 ('>Collegati<',"data-ciak-action=\"collegati\" data-ciak-payload='{{joinPay}}'"),
 ('>Riprova<',"data-ciak-action=\"collegati\" data-ciak-payload='{{joinPay}}'"),
 ('>Cambia codice<','data-ciak-action="cambia-codice" data-ciak-locale'),
 ('>Scrivo il codice<','data-ciak-action="cambia-codice" data-ciak-locale'),
 ('>Annulla<','data-ciak-action="annulla-attesa" data-ciak-locale'),
 ('>Esempio: QR letto, entri subito<','data-ciak-action="esempio-qr-letto" data-ciak-locale'),
 ('>Esempio: accettata<','data-ciak-action="esempio-accettata" data-ciak-locale'),
 ('>Esempio: rifiutata<','data-ciak-action="esempio-rifiutata" data-ciak-locale'),
]
REPL=[
 ('<input id="nm" class="inp"','<input id="nm" data-ciak-bind="nome-camera" placeholder="Camera" class="inp"'),
 ('<div class="vf" role="img"','<div class="vf" data-ciak-slot="scanner" role="img"'),
 ('<button class="lk" onClick="{{backCode}}">Ricomincia (mockup)</button>',''),
]
OVERRIDE="{ step: B.fase && this.hf !== B.fase ? (this.hf = B.fase, this.state.step = ({ codice: 'code', scansione: 'scan', nome: 'name', attesa: 'wait', collegato: 'ok', rifiutata: 'no' })[B.fase] || 'code') : this.state.step, cs: B.esito ? ['', 'non-trovato', 'conclusa', 'al-completo', 'troppi-tentativi'].indexOf(B.esito) : this.state.cs }"
LREPL=[
 ("sessione di Studio Rossi","sessione di Studio Rossi",True),
 ("'Sessione di Studio Rossi'","(window.CIAK.modo === 'app' ? (B['nome-sessione'] || 'Sessione') : 'Sessione di Studio Rossi')"),
 ("o.camName = s.nm || 'Camera 3';","o.camName = B['nome-camera'] || s.nm || (window.CIAK.modo === 'app' ? '' : 'Camera 3');"),
 ("state = { step: 'code', cs: 0, code: '', nm: 'Camera 3',","state = { step: 'code', cs: 0, code: '', nm: '',"),
]
def build(page):
    return M.build(page,'05-entra-con-codice','Entra con codice','Codice',RULES,REPL,LREPL,override=OVERRIDE,fith={'wide':688})
