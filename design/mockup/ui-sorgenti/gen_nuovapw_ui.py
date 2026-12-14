# Schermata · Nuova password in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('onClick="{{toggleShow}}"','data-ciak-action="mostra-password" data-ciak-locale'),
 ('onClick="{{cont}}"','data-ciak-action="continua"'),
 ('onClick="{{again}}"','data-ciak-action="chiedi-nuovo-link"'),
 ('onClick="{{cyclePhase}}"','data-ciak-action="esempio-fase" data-ciak-locale'),
]
REPL=[
 ('<button class="btn p w" onClick="{{save}}">{{btnText}}</button>','<sc-if value="{{canSave}}" hint-placeholder-val="{{ true }}"><button class="btn p w" data-ciak-action="cambia-password" data-ciak-payload=\'{{payload}}\' data-ciak-locale onClick="{{save}}">{{btnText}}</button></sc-if><sc-if value="{{noSave}}" hint-placeholder-val="{{ false }}"><button class="btn p w" data-ciak-locale onClick="{{save}}">{{btnText}}</button></sc-if>'),
]
OVERRIDE="{ fase: B.fase ? B.fase : this.state.fase, busy: B['in-corso'] ? B['in-corso'] === 'si' : this.state.busy }"
LREPL=[
 ("o.errText = s.err; o.hasErr = !!s.err;","o.canSave = !loc && !s.busy; o.noSave = !o.canSave; o.errText = s.err || B.errore || ''; o.hasErr = !!o.errText;"),
 ("setTimeout(() => st({ busy: false, fase: 'fatto' }), 500);","if (window.CIAK.modo !== 'app') setTimeout(() => st({ busy: false, fase: 'fatto' }), 500);"),
 ("st({ busy: true });","if (window.CIAK.modo !== 'app') st({ busy: true });"),
]
def build(page):
    return M.build(page,'17-nuova-password','Nuova password','NuovaPassword',RULES,REPL,LREPL,override=OVERRIDE,fith={'wide':688})
