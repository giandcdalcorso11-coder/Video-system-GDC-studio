# Pagina 10 dell'app: Fine sessione (la regia termina la sessione: riepilogo, trasferimenti in sospeso, conclusione).
# Uscita: ../../01-home/sorgenti/project/Fine-*.dc.html, registrate nel canvas da gen9.py (pagina "fine").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
_cod=open(os.path.join(HERE,'../../05-entra-con-codice/sorgenti/gen_codice.py')).read()
COD_CSS=re.search(r"EXTRA=BACK_CSS\+ACC_CSS\+'''(.*?)'''",_cod,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+COD_CSS+'''
.stt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.stt div{border-radius:16px;padding:10px 14px;display:flex;flex-direction:column;gap:2px;border:1px solid var(--ln2)}.stt b{font:600 20px Jost,sans-serif}.stt div>span{font:600 13px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}
.warn{border:1px solid var(--rec);border-radius:18px;padding:12px 14px;font-size:17px;line-height:1.4}
.warn.nt{border-color:var(--ln2)}
.bar3{height:10px;border-radius:5px;background:var(--ln2);overflow:hidden}.bar3 i{display:block;height:100%;border-radius:5px;background:var(--acl);transition:width .5s}
@media (prefers-reduced-motion:reduce){.bar3 i{transition:none}}
.mk2{display:flex;gap:10px;flex-wrap:wrap;margin:0}.mk2 .lk{padding:0;min-height:44px}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
.pth{font:600 17px Jost,sans-serif;word-break:break-word}
'''
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520):
    right='''<div class="bn"><h2>Cosa succede</h2>
<ol class="nr pl gl"><li><div><b>Il codice smette di funzionare</b><span>Il QR e il codice non fanno più entrare nessuno. Una nuova sessione ha un QR nuovo.</span></div></li>
<li><div><b>Le camere escono</b><span>Le camere tornano alla pagina iniziale. I loro file restano sulla camera finché non arrivano alla regia e vengono controllati.</span></div></li>
<li><div><b>La sessione si salva</b><span>Con un account gratuito resta nello storico, con i suoi dati. Senza account resta solo la cartella sulla regia.</span></div></li></ol>
<small>Puoi sempre riaprire la pagina File e trasferimenti per scaricare ciò che manca.</small></div>'''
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
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--mt:@MT@px;--cp:@CP@px;--h1:@H1@px;--fcw:@FCW@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px">@HELP@<button class="pfb gl" data-ciak-action="profilo" aria-label="Il tuo profilo" title="Il tuo profilo"><span class="pin" data-ciak-bind="account-iniziale"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-6 7.5-6s6.5 2 7.5 6"/></svg></span></button></div></header>
<main class="acc"><div class="cols" style="flex-direction:@DIR@">
<section class="fc gl" aria-label="Fine sessione">
<p class="step">{{stepText}}</p>
<h1>{{title}}</h1>
<p class="sub mut">{{sub}}</p>
<div class="stt"><div><b>1 h 05</b><span>Durata</span></div><div><b>4</b><span>Camere</span></div><div><b>5</b><span>Clip registrate</span></div><div><b>3</b><span>Punti segnati</span></div></div>
<sc-if value="{{isAsk}}" hint-placeholder-val="{{ true }}">
<sc-if value="{{recNow}}" hint-placeholder-val="{{ false }}"><p class="warn" role="alert"><strong>Una camera sta ancora registrando.</strong> Terminando, tutte le camere si fermano e la clip in corso viene chiusa e salvata.</p><button class="btn p w" onClick="{{endNow}}">Ferma tutto e termina</button><button class="btn s w" onClick="{{noop}}">Apri i trasferimenti</button></sc-if>
<sc-if value="{{pendNow}}" hint-placeholder-val="{{ false }}"><p class="warn nt" role="status"><strong>Ci sono clip ancora sulle camere</strong> (<span class="sus">2 clip · 1,1 GB</span>). Se aspetti, arrivano e vengono controllate prima di chiudere.</p><button class="btn p w" onClick="{{waitEnd}}">Aspetta i trasferimenti, poi termina</button><button class="btn s w" onClick="{{noop}}">Apri i trasferimenti</button><button class="btn s w" style="color:var(--rec)" onClick="{{askSure}}">Termina comunque (non consigliato)</button></sc-if>
<sc-if value="{{cleanNow}}" hint-placeholder-val="{{ false }}"><p class="warn nt" role="status">Tutte le clip sono già arrivate e controllate sulla regia.</p><button class="btn p w" onClick="{{endNow}}">Termina la sessione</button></sc-if>
<div class="row2" style="justify-content:center"><button class="lk" onClick="{{noop}}">Torna alla regia</button></div>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{cycleCase}}">Esempio: {{caseText}}</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleAcc}}">{{accText}}</button></p>
</sc-if>
<sc-if value="{{isSure}}" hint-placeholder-val="{{ false }}"><div class="wait"><p class="warn" role="alert"><strong>Non è una buona idea.</strong> Se termini adesso, le clip ancora sulle camere (<span class="sus">2 clip · 1,1 GB</span>) restano solo lì. Se una camera si spegne, si blocca o libera la memoria, quelle clip si possono perdere. Dopo la fine il codice non è più valido: per scaricarle dovrai farlo dalla pagina File e trasferimenti, con le camere accese e vicine.</p><button class="btn p w" onClick="{{waitEnd}}">Aspetta i trasferimenti</button><button class="btn s w" style="color:var(--rec)" onClick="{{endLeft}}">Sì, termina comunque</button></div></sc-if>
<sc-if value="{{isWait}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="bar3" role="progressbar" aria-label="Trasferimenti in corso" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{{pct}}"><i style="width:{{pct}}%%"></i></div><p class="big">Trasferimento {{pct}}%</p><p class="mut" style="font-size:18px">Tieni aperta la pagina. Quando tutto è arrivato e controllato, la sessione si chiude da sola.</p><button class="lk" onClick="{{endNow}}">Termina adesso senza aspettare</button></div></sc-if>
<sc-if value="{{isDone}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="tk" aria-hidden="true">@TICK@</div>
<span class="pth">Documenti › Ciak › 9 dicembre</span>
<sc-if value="{{leftover}}" hint-placeholder-val="{{ false }}"><p class="warn" role="alert"><strong>Attenzione:</strong> alcune clip (<span class="sus">2 clip · 1,1 GB</span>) sono solo sulle camere. Tieni le camere accese e scaricale appena puoi dalla pagina File e trasferimenti.</p><button class="btn s w" onClick="{{noop}}">Apri i trasferimenti</button></sc-if>
<sc-if value="{{hasAcc}}" hint-placeholder-val="{{ true }}"><p class="mut" style="font-size:18px;margin:0">Salvata nel tuo storico.</p><button class="btn s w" onClick="{{noop}}">Salva queste impostazioni come preset</button></sc-if>
<sc-if value="{{noAcc}}" hint-placeholder-val="{{ false }}"><p class="mut" style="font-size:18px;margin:0">Senza account resta solo la cartella sulla regia. <a href="#" style="color:var(--acl)">Crea un account gratuito</a> per tenere lo storico delle sessioni.</p></sc-if>
<button class="btn s w" onClick="{{noop}}">Apri la cartella</button>
<p class="mk2"><button class="lk" onClick="{{noop}}">Esporta i segnali (CSV)</button></p>
<button class="btn p w" onClick="{{again}}">Nuova sessione</button>
<button class="btn s w" onClick="{{noop}}">Torna alla Home</button>
</div></sc-if>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { step: 'ask', cas: 0, acc: true, pct: 62, left: false, theme: '@THEME@', sys: 'dark' };
timer = null;
componentWillUnmount() { if (this.timer) clearInterval(this.timer); }
componentDidMount() { this.timer = setInterval(() => { const s = this.state; if (s.step !== 'wait') return; const n = Math.min(100, s.pct + 6); this.setState(n >= 100 ? { pct: 100, step: 'done', left: false } : { pct: n }); }, 600); try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u), CAS = ['ci sono ancora trasferimenti', 'sta ancora registrando', 'tutto già trasferito'];
const T = { ask: ['Fine sessione', 'Terminare la sessione?', 'Sessione del 9 dicembre. Il codice 7F3K-92QD smetterà di funzionare.'], wait: ['Quasi fatto', 'Aspetto i file', 'La sessione si chiude appena tutto è arrivato.'], sure: ['Attenzione', 'Terminare adesso?', 'I trasferimenti non sono finiti.'], done: ['Fatto', 'Sessione conclusa', 'Il codice non è più valido.'] }[s.step];
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.stepText = T[0]; o.title = T[1]; o.sub = T[2];
o.isAsk = s.step === 'ask'; o.isSure = s.step === 'sure'; o.askSure = () => st({ step: 'sure' }); o.endLeft = () => st({ step: 'done', left: true }); o.isWait = s.step === 'wait'; o.isDone = s.step === 'done';
o.pendNow = s.cas === 0; o.recNow = s.cas === 1; o.cleanNow = s.cas === 2;
o.caseText = CAS[(s.cas + 1) % 3]; o.cycleCase = () => st({ cas: (s.cas + 1) % 3 });
o.hasAcc = s.acc; o.noAcc = !s.acc; o.accText = s.acc ? 'senza account' : 'con account'; o.toggleAcc = () => st({ acc: !s.acc });
o.pct = s.pct; o.leftover = s.left;
o.waitEnd = () => st({ step: 'wait', pct: 62 });
o.endNow = () => st({ step: 'done', left: s.step === 'wait' });
o.again = () => st({ step: 'ask', cas: 0, pct: 62, left: false });
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@THEME@':theme,'@FCW@':str(fcw),'@TICK@':'<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><path d="M6 14.5l5.5 5.5L22 9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1000,48,24,72,36,52,True,True),('Wide',1180,688,36,22,40,26,40,True,True,460),('iPad',820,1200,24,20,44,28,44,True,True,424),('Telefono',390,1700,16,14,28,24,34,False,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Fine-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Fine sessione · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520])))
        if lay=='Wide': continue
        boards[fn]={"page":"fine","x":x,"y":row*(1700+120),"w":W,"h":H,"title":f'Fine sessione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
