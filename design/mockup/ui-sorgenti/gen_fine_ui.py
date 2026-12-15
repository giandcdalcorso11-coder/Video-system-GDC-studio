# Schermata 10 · Fine sessione in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('>Aiuto<','data-ciak-action="aiuto"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('onClick="{{endNow}}"','data-ciak-action="termina-sessione"'),
 ('onClick="{{waitEnd}}"','data-ciak-action="aspetta-trasferimenti"'),
 ('onClick="{{askSure}}"','data-ciak-action="termina-comunque"'),
 ('onClick="{{endLeft}}"','data-ciak-action="conferma-termina-comunque"'),
 ('>Torna alla regia<','data-ciak-action="torna-alla-regia"'),
 ('>Salva queste impostazioni come preset<','data-ciak-action="salva-come-preset"'),
 ('>Crea un account gratuito<','data-ciak-action="crea-account"'),
 ('>Apri la cartella<','data-ciak-action="apri-cartella"'),
 ('>Esporta i segnali (CSV)<','data-ciak-action="esporta-segnali"'),
 ('onClick="{{again}}"','data-ciak-action="nuova-sessione"'),
 ('>Apri i trasferimenti<','data-ciak-action="apri-trasferimenti"'),
 ('>Torna alla Home<','data-ciak-action="torna-alla-home"'),
 ('onClick="{{cycleCase}}"','data-ciak-action="esempio-situazione" data-ciak-locale'),
 ('onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale'),
]
REPL=[
 ('<b>1 h 05</b>','<b data-ciak-bind="durata" data-ciak-demo>1 h 05</b>'),
 ('<div><b>4</b><span>Camere</span>','<div><b data-ciak-bind="camere-n" data-ciak-demo>4</b><span>Camere</span>'),
 ('<div><b>5</b><span>Clip registrate</span>','<div><b data-ciak-bind="clip-n" data-ciak-demo>5</b><span>Clip registrate</span>'),
 ('<div><b>3</b><span>Punti segnati</span>','<div><b data-ciak-bind="segni-n" data-ciak-demo>3</b><span>Punti segnati</span>'),
 ('<span class="sus">2 clip · 1,1 GB</span>','<span class="sus" data-ciak-bind="clip-sospese" data-ciak-demo>2 clip · 1,1 GB</span>'),
 ('<span class="pth">Documenti › Ciak › 9 dicembre</span>','<span class="pth" data-ciak-bind="cartella-percorso" data-ciak-demo>Documenti › Ciak › 9 dicembre</span>'),
]
OVERRIDE="{ step: B.passo ? ({ chiedi: 'ask', attesa: 'wait', sicuro: 'sure', fatto: 'done' })[B.passo] || 'ask' : this.state.step, cas: B.situazione ? ['in-sospeso', 'registrando', 'pulito'].indexOf(B.situazione) : this.state.cas, acc: B.account ? B.account === 'si' : this.state.acc, pct: B['trasferimento-pct'] != null ? Number(B['trasferimento-pct']) : this.state.pct, left: B['rimaste-sulle-camere'] ? B['rimaste-sulle-camere'] === 'si' : this.state.left }"
LREPL=[
 ("this.timer = setInterval(() => { const s = this.state;","this.timer = setInterval(() => { if (window.CIAK.modo === 'app') return; const s = this.state;"),
 ("'Sessione del 9 dicembre. Il codice 7F3K-92QD smetterà di funzionare.'","(window.CIAK.modo === 'app' ? ((((window.CIAK.host || {}).bind || {})['titolo-sessione'] || '') + (((window.CIAK.host || {}).bind || {})['codice-sessione'] ? '. Il codice ' + ((window.CIAK.host || {}).bind || {})['codice-sessione'] + ' smetterà di funzionare.' : '')) : 'Sessione del 9 dicembre. Il codice 7F3K-92QD smetterà di funzionare.')"),
]
CSSX='.sus{font-weight:600}'
def build(page):
    return M.build(page,'10-fine-sessione','Fine sessione','Fine',RULES,REPL,LREPL,extra_css=CSSX,override=OVERRIDE,fith={'wide':688})
