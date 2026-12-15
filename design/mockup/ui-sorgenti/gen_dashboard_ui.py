# Schermata 21 · Dashboard riservata al titolare in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
def J(**k):
    import json
    return "data-ciak-payload='%s'"%json.dumps(k,separators=(',',':'),ensure_ascii=False)
RULES=[('class="bk"','data-ciak-action="indietro"',True)]
for t,sc in (('goPan','panoramica'),('goCod','codici'),('goUte','utenti')):
    RULES.append(('onClick="{{%s}}"'%t,'data-ciak-action="dash-scheda" data-ciak-locale '+J(scheda=sc)))
RULES+= [
 ('onClick="{{setBase}}"','data-ciak-action="dash-modo" data-ciak-locale '+J(modo='base')),
 ('onClick="{{setAdv}}"','data-ciak-action="dash-modo" data-ciak-locale '+J(modo='avanzata')),
 ('onClick="{{doSearch}}"',"data-ciak-action=\"cerca\" data-ciak-payload='{{searchPay}}' data-ciak-locale"),
 ('onClick="{{setQU}}"','data-ciak-action="dash-tipo" data-ciak-locale '+J(tipo='utente')),
 ('onClick="{{setQS}}"','data-ciak-action="dash-tipo" data-ciak-locale '+J(tipo='sessione')),
 ('onClick="{{setQC}}"','data-ciak-action="dash-tipo" data-ciak-locale '+J(tipo='codice')),
 ('onClick="{{r.open}}"',"data-ciak-action=\"apri-risultato\" data-ciak-payload='{{r.pa}}' data-ciak-locale"),
 ('onClick="{{setFT}}"','data-ciak-action="filtra-eventi" data-ciak-locale '+J(livello='tutti')),
 ('onClick="{{setFE}}"','data-ciak-action="filtra-eventi" data-ciak-locale '+J(livello='errore')),
 ('onClick="{{setFA}}"','data-ciak-action="filtra-eventi" data-ciak-locale '+J(livello='avviso')),
 ('onClick="{{setFI}}"','data-ciak-action="filtra-eventi" data-ciak-locale '+J(livello='info')),
 ('onClick="{{create}}"',"data-ciak-action=\"crea-codice\" data-ciak-payload='{{createPay}}'"),
 ('onClick="{{copyCode}}"','data-ciak-action="copia-codice-creato" data-ciak-locale'),
 ('onClick="{{c.yes}}"',"data-ciak-action=\"revoca-codice\" data-ciak-payload='{{c.pa}}' data-ciak-locale"),
]

def LCSS():
    def blk(w,sbd,td,hd,mp,h1,kc,cc,rc):
        r='.r[style*="width:%dpx"] '%w
        return (r+'.sb{display:%s}'%sbd+r+'.tabs{display:%s}'%td+r+'.hd{display:%s}'%hd+r+'.mn{padding:%s}'%mp+r+'.tp h1{font-size:%dpx}'%h1+r+'.tiles{grid-template-columns:repeat(%d,1fr)}'%kc+r+'.cps{grid-template-columns:repeat(%d,1fr)}'%kc+r+'.cd{grid-template-columns:%s}'%cc+r+'.tb2 .rw{grid-template-columns:%s}'%rc)
    return '.db{min-height:0!important}\n'+blk(1180,'flex','none','none','24px 28px 48px',30,3,'minmax(0,1fr)','1fr 1fr')+'\n'+blk(820,'none','flex','flex','20px 28px 48px',30,3,'minmax(0,1fr)','1fr 1fr')+'\n'+blk(390,'none','flex','flex','16px 16px 40px',26,2,'minmax(0,1fr)','1fr')
def build(page):
    return M.build(page,'21-dashboard-titolare','Dashboard del titolare','Dashboard',RULES,[],[],override="{}",fith={'pc':900,'wide':688,'ipad':1100},extra_css=LCSS())
