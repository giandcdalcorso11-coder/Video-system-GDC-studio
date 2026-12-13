# Schermata 02 · Accesso e registrazione in formato "codice vivo" (PC, wide per iPad orizzontale, iPad, telefono).
import multi_ui as M
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('>Aiuto<','data-ciak-action="aiuto"',True),
]
REPL=[]
LREPL=[]
# `scheda` dall'app vale solo quando cambia (altrimenti ricevere sempre 'accedi' impedirebbe di aprire «Crea account» toccando la scheda).
# Il modulo può essere guidato dall'app con i bind: fase (form|link-inviato), scheda (accedi|crea), errore, codice-esito.
OVERRIDE="{ cs: B['codice-esito'] ? ['', 'valido', 'non-valido', 'scaduto', 'gia-usato', 'troppi-tentativi'].indexOf(B['codice-esito']) : this.state.cs, cop: B['codice-esito'] ? true : this.state.cop, sent: B.fase ? B.fase === 'link-inviato' : this.state.sent, tab: (B.scheda && this.hs !== B.scheda ? (this.hs = B.scheda, this.state.tab = B.scheda === 'crea' ? 'reg' : 'in') : this.state.tab), err: B.errore || this.state.err }"
def build(page):
    return M.build(page,'02-accesso','Accesso e registrazione','Accesso',RULES,REPL,LREPL,override=OVERRIDE)
