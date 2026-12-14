# Pagina 15 dell'app: Impostazioni (tema, account, notifiche, codice sessione per l'assistenza, informazioni).
# Uscita: ../../01-home/sorgenti/project/Impostazioni-*.dc.html, registrate nel canvas da gen9.py (pagina "impostazioni").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.ist{padding:18px var(--px) 60px;display:flex;flex-direction:column;gap:16px;max-width:760px;width:100%;box-sizing:border-box;margin:0 auto}
.ist h1{font-size:var(--h1);font-weight:600;line-height:1.1;margin:0}.ist .sub{margin:0}
.icd{border-radius:28px;padding:6px;display:flex;flex-direction:column}.ihd{display:flex;align-items:center;gap:12px;width:100%;min-height:68px;padding:10px 16px;border:0;background:none;color:var(--tx);cursor:pointer;text-align:left;border-radius:22px}.ihd:focus-visible{outline:2px solid var(--acl)}.ihd>span{display:flex;flex-direction:column;flex:1;min-width:0}.ihd b{font:600 22px Jost,sans-serif}.ihd small{font:400 16px "Times New Roman",serif;color:var(--mu);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.icv{flex:none;color:var(--mu);transition:transform .2s}.icv.up{transform:rotate(180deg)}@media (prefers-reduced-motion:reduce){.icv{transition:none}}.ibw{display:grid;grid-template-rows:0fr;opacity:0;visibility:hidden;transition:grid-template-rows .32s ease,opacity .25s ease,visibility 0s linear .32s}.ibw.open{grid-template-rows:1fr;opacity:1;visibility:visible;transition:grid-template-rows .32s ease,opacity .25s ease .05s,visibility 0s}.ibd{overflow:hidden;min-height:0}.ibi{display:flex;flex-direction:column;gap:12px;padding:4px 16px 16px}
@media (prefers-reduced-motion:reduce){.ibw,.ibw.open{transition:none}}
.ip3{display:flex;padding:4px;border-radius:999px;gap:4px;flex-wrap:wrap;border:1px solid var(--ln2);align-self:flex-start}.ip3 button{min-height:44px;padding:0 18px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 16px Jost,sans-serif;cursor:pointer}.ip3 button.on{background:var(--ac);color:#fff}
.irw{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:44px}.irw>span{display:flex;flex-direction:column;flex:1;min-width:0;font:600 17px Jost,sans-serif}.irw .btn{flex:none}.irw small{font:400 16px "Times New Roman",serif;color:var(--mu)}
.iac{display:flex;gap:8px;flex-wrap:wrap}.iac .btn{min-height:48px;padding:0 20px;font-size:16px}
.icode{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;border:1px solid var(--ln2);border-radius:20px;padding:10px 14px}.icode b{font:600 28px Jost,sans-serif;letter-spacing:.12em}.icode span{font-size:15px;color:var(--mu)}
.icf{border:1px solid var(--rec);border-radius:16px;padding:10px 14px;display:flex;flex-direction:column;gap:8px;font-size:17px}
.ilk{display:flex;flex-direction:column}.ilk a{display:flex;align-items:center;justify-content:space-between;min-height:48px;color:var(--tx);text-decoration:none;font:600 17px Jost,sans-serif;border-bottom:1px solid var(--ln)}.ilk a:last-child{border-bottom:0}.ilk a:focus-visible{outline:2px solid var(--acl)}
.sw{position:relative;flex:none;width:56px;height:44px;border:0;background:none;cursor:pointer;padding:0}.sw::before{content:"";position:absolute;left:0;top:7px;width:56px;height:30px;border-radius:999px;background:var(--ln2);border:1px solid var(--ln3);transition:background .2s}.sw::after{content:"";position:absolute;left:4px;top:11px;width:22px;height:22px;border-radius:50%;background:var(--tx);transition:transform .2s}.sw.on::before{background:var(--ac);border-color:transparent}.sw.on::after{transform:translateX(26px);background:#fff}
@media (prefers-reduced-motion:reduce){.sw::before,.sw::after{transition:none}}
.hd0{display:none!important}.msg{font:600 16px Jost,sans-serif;min-height:24px;color:var(--mu)}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
'''
def sw(k,t,sm):
    return '<div class="irw"><span>%s<small>%s</small></span><button class="sw {{s%s}}" role="switch" aria-checked="{{a%s}}" aria-label="%s" onClick="{{t%s}}"></button></div>'%(t,sm,k,k,t,k)
def build(name,W,H,theme,px,hm,h1):
    page='''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>@NAME@</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
@CSS@
<style>@EXTRA@</style>
</helmet>
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--h1:@H1@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px"><button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>
<main class="ist">
<div><h1>Impostazioni</h1><p class="sub mut">Tocca una riga per aprire le sue impostazioni. Puoi aprirne più di una.</p></div>
<section class="icd gl" aria-label="Aspetto"><button class="ihd" aria-expanded="{{xap}}" aria-controls="ibap" onClick="{{tgap}}"><span><b>Aspetto</b><small>{{sumAp}}</small></span><svg class="icv {{vap}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bap}}"><div id="ibap" class="ibd"><div class="ibi">
<div class="ip3" role="group" aria-label="Tema"><button class="{{tAuto}}" aria-pressed="{{atAuto}}" onClick="{{setAuto}}">Automatico</button><button class="{{tLight}}" aria-pressed="{{atLight}}" onClick="{{setLight}}">Chiaro</button><button class="{{tDark}}" aria-pressed="{{atDark}}" onClick="{{setDark}}">Scuro</button></div>
<p class="mut" style="margin:0;font-size:16px">Automatico segue il tema del tuo dispositivo. Vale anche per il pallino in alto.</p></div></div></div></section>
<section class="icd gl {{accCls}}" aria-label="Account"><button class="ihd" aria-expanded="{{xac}}" aria-controls="ibac" onClick="{{tgac}}"><span><b>Account</b><small>{{sumAc}}</small></span><svg class="icv {{vac}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bac}}"><div id="ibac" class="ibd"><div class="ibi">
<div class="irw"><span>{{email}}<small>{{planTxt}} · profili e preset salvati</small></span></div>
<div class="irw"><span>Il tuo nome<small>Come compari alla regia e nello storico.</small></span></div>
<div class="iac" style="align-items:center"><input class="inp" type="text" maxlength="40" value="{{nm}}" aria-label="Il tuo nome" onInput="{{inNm}}" style="flex:1;min-width:160px"><button class="btn s" onClick="{{saveNm}}">Salva il nome</button></div>
<p class="msg" role="status">{{nmMsg}}</p>
<div class="irw"><span>Piano<small>{{planNote}}</small></span><a class="btn s" href="#" style="min-height:48px">Vedi i piani</a></div>
<div class="iac"><button class="btn s" onClick="{{noop}}">Esci</button><button class="btn s" style="color:var(--rec)" onClick="{{askDel}}">Elimina il mio account</button></div>
<div class="icf {{cfCls}}" role="alert"><span><strong>Eliminare l'account?</strong> Si perdono lo storico delle sessioni e i preset. I file già sulla tua regia non vengono toccati.</span><div class="iac"><button class="btn p" onClick="{{yesDel}}">Sì, elimina</button><button class="btn s" onClick="{{noDel}}">Annulla</button></div></div></div></div></div></section>
<section class="icd gl {{noAccCls}}" aria-label="Senza account"><button class="ihd" aria-expanded="{{xna}}" aria-controls="ibna" onClick="{{tgna}}"><span><b>Senza account</b><small>Stai usando l'app senza account</small></span><svg class="icv {{vna}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bna}}"><div id="ibna" class="ibd"><div class="ibi"><p class="mut" style="margin:0">Stai usando Ciak Stuff senza account. Le sessioni restano solo sulla tua regia. Con un account gratuito tieni lo storico e i preset.</p><div class="iac"><button class="btn p" onClick="{{noop}}">Crea un account gratuito</button><button class="btn s" onClick="{{noop}}">Accedi</button></div></div></div></div></section>
<section class="icd gl" aria-label="Notifiche"><button class="ihd" aria-expanded="{{xno}}" aria-controls="ibno" onClick="{{tgno}}"><span><b>Notifiche</b><small>{{sumNo}}</small></span><svg class="icv {{vno}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bno}}"><div id="ibno" class="ibd"><div class="ibi">
@SW1@@SW2@@SW3@
<p class="mut" style="margin:0;font-size:16px">Le notifiche arrivano dal browser, che chiede il permesso la prima volta.</p></div></div></div></section>
<section class="icd gl" aria-label="Assistenza"><button class="ihd" aria-expanded="{{xas}}" aria-controls="ibas" onClick="{{tgas}}"><span><b>Assistenza</b><small>{{sumAs}}</small></span><svg class="icv {{vas}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bas}}"><div id="ibas" class="ibd"><div class="ibi">
<p class="mut" style="margin:0">Se qualcosa non funziona, comunica questo codice all'assistenza: aiuta a ritrovare cosa è successo. Vale anche senza account.</p>
<div class="icode"><div><span>{{codeLabel}}</span><br><b>{{code}}</b></div><button class="btn s" onClick="{{copy}}">Copia il codice</button></div>
<p class="msg" role="status">{{msg}}</p></div></div></div></section>
<section class="icd gl" aria-label="Informazioni"><button class="ihd" aria-expanded="{{xin}}" aria-controls="ibin" onClick="{{tgin}}"><span><b>Informazioni</b><small>Privacy, termini e aiuto</small></span><svg class="icv {{vin}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bin}}"><div id="ibin" class="ibd"><div class="ibi"><div class="ilk"><a href="#"><span>Privacy e termini</span><span aria-hidden="true">›</span></a><a href="#"><span>Aiuto e guida rapida</span><span aria-hidden="true">›</span></a></div></div></div></div></section>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleAcc}}">{{accText}}</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleSess}}">{{sessText}}</button></p>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { nm: 'Marta', nmMsg: '', open: {}, acc: true, sess: true, del: false, n1: true, n2: true, n3: false, msg: '', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.tAuto = th === 'auto' ? 'on' : ''; o.tLight = th === 'light' ? 'on' : ''; o.tDark = th === 'dark' ? 'on' : ''; o.atAuto = String(th === 'auto'); o.atLight = String(th === 'light'); o.atDark = String(th === 'dark');
o.setAuto = () => st({ theme: 'auto' }); o.setLight = () => st({ theme: 'light' }); o.setDark = () => st({ theme: 'dark' });
o.email = 'tu@esempio.it'; o.planTxt = 'Account gratuito'; o.planNote = 'Gratuito. Le funzioni Pro si possono provare con un pass a ore, in ogni momento.'; o.nm = s.nm; o.nmMsg = s.nmMsg; o.inNm = (e) => this.setState({ nm: e.target.value, nmMsg: '' }); o.saveNm = () => st({ nmMsg: 'Nome salvato.' });
o.accCls = s.acc ? '' : 'hd0'; o.noAccCls = s.acc ? 'hd0' : '';
['ap', 'ac', 'na', 'no', 'as', 'in'].forEach((k) => { const on = !!s.open[k]; o['x' + k] = String(on); o['v' + k] = on ? 'up' : ''; o['b' + k] = on ? 'open' : ''; o['tg' + k] = () => st({ open: Object.assign({}, s.open, { [k]: !on }), del: k === 'ac' ? false : s.del }); });
const nn = [s.n1, s.n2, s.n3].filter(Boolean).length;
o.sumAp = th === 'auto' ? 'Automatico' : th === 'light' ? 'Chiaro' : 'Scuro'; o.sumAc = o.email + ' · Gratuito'; o.sumNo = nn === 0 ? 'Tutte spente' : nn === 3 ? 'Tutte accese' : nn + ' accese su 3'; o.sumAs = s.sess ? 'Codice della sessione in corso' : "Codice dell'ultima sessione"; o.cfCls = s.del ? '' : 'hd0'; o.askDel = () => st({ del: true }); o.noDel = () => st({ del: false }); o.yesDel = () => st({ del: false, acc: false, msg: '' });
['1', '2', '3'].forEach((k) => { o['s' + k] = s['n' + k] ? 'on' : ''; o['a' + k] = String(s['n' + k]); o['t' + k] = () => st({ ['n' + k]: !s['n' + k] }); });
o.code = s.sess ? '7F3K-92QD' : '3KQ8-W4MD'; o.codeLabel = s.sess ? 'Sessione in corso' : 'Ultima sessione, ieri';
o.copy = () => st({ msg: 'Codice copiato.' }); o.msg = s.msg;
o.accText = s.acc ? 'Esempio: senza account' : 'Esempio: con account'; o.toggleAcc = () => st({ acc: !s.acc, del: false });
o.sessText = s.sess ? 'Esempio: senza sessione in corso' : 'Esempio: con sessione in corso'; o.toggleSess = () => st({ sess: !s.sess, msg: '' });
return o;
}
}
</script>
</body>
</html>
'''
    sws=[sw('1','Trasferimenti finiti','Ti avvisa quando tutti i file sono arrivati alla regia.'),sw('2','Camera senza collegamento','Ti avvisa se una camera perde il segnale durante la sessione.'),sw('3','Sessione terminata','Ti avvisa quando la regia termina la sessione.')]
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@SW1@':sws[0],'@SW2@':sws[1],'@SW3@':sws[2]}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,860,48,24,40),('Wide',1180,688,36,22,38),('iPad',820,960,24,20,34),('Telefono',390,1150,16,14,28)]
boards={}
for th,row_ in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,h1 in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Impostazioni-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Impostazioni · {lay} · {thn.lower()}',W,H,th,px,hm,h1))
        if lay=='Wide': continue
        boards[fn]={"page":"impostazioni","x":x,"y":row_*(1200+120),"w":W,"h":H,"title":f'Impostazioni · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
