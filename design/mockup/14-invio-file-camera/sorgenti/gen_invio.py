# Pagina 13 dell'app: Invio file e fine sessione (il dispositivo manda i file alla regia; la regia termina la sessione).
# Uscita: ../../01-home/sorgenti/project/Invio-*.dc.html, registrate nel canvas da gen9.py (pagina "invio").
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
.bar4{height:10px;border-radius:5px;background:var(--ln2);overflow:hidden}.bar4 i{display:block;height:100%;border-radius:5px;background:var(--acl);transition:width .5s}.bar4.ok i{background:var(--ok)}
@media (prefers-reduced-motion:reduce){.bar4 i{transition:none}}
.ckb{flex:none;width:44px;height:44px;margin:-10px 0 -10px -10px;border:0;background:none;cursor:pointer;position:relative;vertical-align:middle}.ckb::before{content:"";position:absolute;left:10px;top:10px;width:24px;height:24px;border-radius:8px;border:2px solid var(--ln2);box-sizing:border-box}.ckb.on::before{background:var(--acl);border-color:var(--acl)}.ckb.on::after{content:"";position:absolute;left:18px;top:14px;width:6px;height:12px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}.selbar{display:flex;flex-direction:column;gap:8px}.selbar.hd0{display:none}.acts3{display:flex;gap:8px;flex-wrap:wrap}.acts3 .btn{flex:1;min-height:48px}.btn[aria-disabled=true]{opacity:.5;cursor:not-allowed}.fic{flex:none;vertical-align:-4px;margin-right:8px;color:var(--mu)}.fic .ck{display:none}.fic.ok{color:var(--ok)}.fic.ok .ck{display:inline}.lb{display:inline-block;font:600 13px Jost,sans-serif;letter-spacing:.05em;text-transform:uppercase;border:1.5px solid currentColor;border-radius:999px;padding:2px 10px;white-space:nowrap}.lb.st-tel{color:var(--mu)}.lb.st-coda,.lb.st-pausa{color:#B7791F}.lb.st-invio{color:var(--acl)}.lb.st-ric{color:var(--tx)}.lb.st-sal{color:var(--ok)}.cl2 .sf{margin:0;font-size:16px;color:var(--mu)}.cl2 .sf.ok{color:var(--ok)}
.cl2{display:flex;flex-direction:column;border-radius:22px;overflow:hidden}.cl2>div{padding:12px 16px;display:flex;flex-direction:column;gap:6px}.cl2>div+div{border-top:1px solid var(--ln)}.cl2 .n{font:600 16px Jost,sans-serif;word-break:break-all}.cl2 .s{display:flex;justify-content:space-between;gap:10px;font-size:16px;color:var(--mu)}.cl2 .s.ok{color:var(--ok)}
.sum2{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font:600 18px Jost,sans-serif}.sum2 span:last-child{color:var(--mu);font-weight:500}
.ban2{border:1px solid var(--rec);border-radius:18px;padding:12px 14px;font-size:17px;line-height:1.4;display:flex;flex-direction:column;gap:8px}
.chs2{display:flex;gap:8px;flex-wrap:wrap}.chs2 span{padding:6px 12px;border-radius:999px;border:1px solid var(--ln2);font:600 14px Jost,sans-serif;color:var(--mu)}
.th-dark{--ok:#8FD0A5;--rec:#E5484D}.th-light{--ok:#2F6B45;--rec:#C62A2F}
'''
TICK='<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><path d="M6 14.5l5.5 5.5L22 9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
IC='<svg class="fic {{ic%d}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path class="ck" d="M9 14l2.2 2.2L15.5 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CK='<sc-if value="{{sv#}}" hint-placeholder-val="{{ false }}"><button class="ckb {{ck#}}" role="checkbox" aria-checked="{{ak#}}" aria-label="Seleziona il file" onClick="{{tk#}}"></button></sc-if>'
def rows():
    o=''
    for i in range(3):
        o+=('<div><span class="n">@CK@@IC@{{fn%d}}</span><div class="s {{sc%d}}"><span class="lb {{lc%d}}">{{lt%d}}</span><span>{{sz%d}}</span></div><p class="sf {{sc%d}}">{{ss%d}}</p><sc-if value="{{r%d}}" hint-placeholder-val="{{ false }}"><div class="bar4"><i style="width:{{w%d}}%%"></i></div></sc-if></div>').replace('@CK@',CK.replace('#',str(i))).replace('@IC@',IC)%(i,i,i,i,i,i,i,i,i,i)
    return o
ROWS=rows()
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520):
    right='''<div class="bn"><h2>Cosa succede</h2>
<ol class="nr pl gl"><li><div><b>I file partono da soli</b><span>Quando la camera non registra, ogni clip pronta viene mandata alla regia, una alla volta.</span></div></li>
<li><div><b>Se il collegamento salta</b><span>Riprende da dove era arrivato, fino a 6 tentativi. Poi compare “Riprendi”.</span></div></li>
<li><div><b>Non cancellare niente</b><span>Finché la regia non li ha ricevuti e controllati, i file esistono solo su questo dispositivo.</span></div></li></ol>
<small>Tieni la pagina aperta e il dispositivo acceso e in carica, se puoi.</small></div>'''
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
<section class="fc gl" aria-label="Invio file">
<p class="step">{{stepText}}</p>
<h1>{{title}}</h1>
<p class="sub mut">{{sub}}</p>
<sc-if value="{{isSend}}" hint-placeholder-val="{{ true }}">
<div class="sum2"><span>{{doneT}}</span><span>{{gbT}}</span></div>
<div class="bar4" role="progressbar" aria-label="Avanzamento totale" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{{pct}}"><i style="width:{{pct}}%%"></i></div>
<sc-if value="{{paused}}" hint-placeholder-val="{{ false }}"><div class="ban2" role="alert"><span><strong>Collegamento interrotto.</strong> Riprendo da solo da dove ero arrivato (tentativo {{tries}} di 6).</span><button class="btn p" onClick="{{resume}}">Riprendi adesso</button></div></sc-if>
<sc-if value="{{keepMode}}" hint-placeholder-val="{{ false }}"><p class="mut" style="font-size:18px;margin:0">La regia ha scelto di tenere i file sulle camere: restano qui e li scarica dopo. Non cancellarli.</p></sc-if>
<div class="cl2 gl">@ROWS@</div>
<div class="selbar {{selCls}}"><button class="lk" onClick="{{togAll}}">{{selAllT}}</button><div class="acts3"><button class="btn p" aria-disabled="{{invDis}}" onClick="{{noop}}">Invia alla regia</button><button class="btn s" style="color:var(--rec)" aria-disabled="{{elDis2}}" onClick="{{noop}}">Elimina</button></div></div>
<div class="chs2"><span>{{net}}</span><span>Batteria 64%</span><span>Schermo acceso</span></div>
<sc-if value="{{left}}" hint-placeholder-val="{{ true }}"><button class="btn s" style="color:var(--rec)" onClick="{{noop}}">Elimina i file non trasferiti</button></sc-if>
</sc-if>
<sc-if value="{{isDone}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="tk" aria-hidden="true">@TICK@</div><p class="big">Tutti i file sono arrivati e controllati.</p><div class="cl2 gl">@ROWS@</div><p class="mut" style="font-size:18px;margin:0">{{delNote}}</p><button class="btn p w" onClick="{{noop}}">Esci dalla sessione</button></div></sc-if>
<sc-if value="{{isEnd}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="tk" aria-hidden="true">@TICK@</div>
<sc-if value="{{left}}" hint-placeholder-val="{{ false }}"><p class="ban2" role="alert" style="margin:0"><strong>Attenzione: 2 clip (1,1 GB) sono ancora solo su questo dispositivo.</strong> Non cancellare i dati del sito e non svuotare la memoria. Chiedi alla regia come scaricarle.</p></sc-if>
<sc-if value="{{noLeft}}" hint-placeholder-val="{{ false }}"><p class="mut" style="font-size:18px;margin:0">Tutte le tue clip sono arrivate e controllate. Puoi chiudere la pagina.</p></sc-if>
<button class="btn p w" onClick="{{noop}}">Torna alla Home</button><button class="lk" onClick="{{restart}}">Ricomincia (mockup)</button></div></sc-if>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{cut}}">Esempio: il collegamento si interrompe</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{keep}}">{{keepText}}</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{endIt}}">Esempio: la regia termina la sessione</button></p>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
CL = [{ n: 'Camera3_Intervista_2026-12-09_18-02-12.mp4', g: 0.6 }, { n: 'Camera3_Intervista_2026-12-09_18-21-40.mp4', g: 0.5 }, { n: 'Camera3_Intervista_2026-12-09_18-40-05.mp4', g: 0.6 }];
state = { sel: [], step: 'send', p: [100, 62, 0], paused: false, tries: 1, keep: false, theme: '@THEME@', sys: 'dark' };
timer = null;
componentWillUnmount() { if (this.timer) clearInterval(this.timer); }
componentDidMount() { this.timer = setInterval(() => this.tick(), 800); try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
tick() { const s = this.state; if (s.step !== 'send' || s.paused || s.keep) return; const p = s.p.slice(); const i = p.findIndex((v) => v < 100); if (i < 0) return; p[i] = Math.min(100, p[i] + 5); this.setState(p.every((v) => v >= 100) ? { p, step: 'done' } : { p }); }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u), CL = this.CL, f = (x) => x.toFixed(1).replace('.', ',');
const gb = CL.reduce((a, c, i) => a + c.g * s.p[i] / 100, 0), tot = CL.reduce((a, c) => a + c.g, 0), done = s.p.filter((v) => v >= 100).length, pct = Math.round(gb / tot * 100);
const T = { send: ['Invio dei file', 'Sto mandando i file alla regia', 'Tieni aperta questa pagina e il dispositivo acceso. Percorso: diretto.'], done: ['Fatto', 'File consegnati', 'La regia ha ricevuto tutto.'], end: ['Sessione terminata', 'La regia ha terminato la sessione', 'Il codice non è più valido.'] }[s.step];
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.stepText = T[0]; o.title = T[1]; o.sub = T[2];
o.isSend = s.step === 'send'; o.isDone = s.step === 'done'; o.isEnd = s.step === 'end';
o.doneT = done + ' di ' + CL.length + ' clip consegnate'; o.gbT = f(gb) + ' GB di ' + f(tot) + ' GB'; o.pct = pct;
o.paused = s.paused; o.tries = s.tries; o.resume = () => st({ paused: false }); o.cut = () => st({ paused: true, tries: Math.min(6, s.tries + 1), step: 'send' });
o.keepMode = s.keep; o.keepText = s.keep ? 'Esempio: la regia riattiva l’invio' : 'Esempio: la regia tiene i file sulle camere'; o.keep = () => st({ keep: !s.keep });
o.net = s.paused ? 'Collegamento perso' : 'Diretto · 88 ms';
for (let i = 0; i < 3; i++) { const v = s.p[i], act = s.p.findIndex((x) => x < 100) === i; o['fn' + i] = CL[i].n; o['sz' + i] = f(CL[i].g) + ' GB'; o['sv' + i] = v < 100; o['ck' + i] = s.sel.indexOf(i) >= 0 ? 'on' : ''; o['ak' + i] = String(s.sel.indexOf(i) >= 0); o['tk' + i] = () => st({ sel: s.sel.indexOf(i) >= 0 ? s.sel.filter((x) => x !== i) : s.sel.concat([i]) }); const sv = v >= 100 && i % 2 === 0, stt = v >= 100 ? (sv ? 'st-sal' : 'st-ric') : s.keep ? 'st-tel' : s.paused && act ? 'st-pausa' : act ? 'st-invio' : 'st-coda'; o['lc' + i] = stt; o['lt' + i] = ({ 'st-sal': 'Salvato dalla regia', 'st-ric': 'Ricevuto dalla regia', 'st-tel': 'Non ancora partito', 'st-pausa': 'In pausa', 'st-invio': 'In invio', 'st-coda': 'In registrazione' })[stt]; o['ic' + i] = sv ? 'ok' : ''; o['ss' + i] = v >= 100 ? (sv ? 'Ricevuto e salvato dalla regia in galleria' : 'Ricevuto dalla regia · non ancora salvato') : s.keep ? 'Non ancora partito: è sul telefono' : s.paused && act ? 'In pausa · ' + v + '%' : act ? 'Invio · ' + v + '%' : 'In registrazione'; o['sc' + i] = v >= 100 && sv ? 'ok' : ''; o['r' + i] = v > 0 && v < 100; o['w' + i] = v; }
o.delNote = 'La regia ha scelto di tenere i file anche sul dispositivo: puoi cancellarli quando vuoi.';
const selable = [0, 1, 2].filter((i) => s.p[i] < 100); o.selCls = selable.length ? '' : 'hd0'; o.selAllT = selable.every((i) => s.sel.indexOf(i) >= 0) ? 'Deseleziona tutti' : 'Seleziona tutti'; o.togAll = () => st({ sel: selable.every((i) => s.sel.indexOf(i) >= 0) ? [] : selable.slice() }); const selOk = s.sel.filter((i) => s.p[i] < 100); o.invDis = String(selOk.length === 0); o.elDis2 = String(selOk.length === 0); o.invPay = JSON.stringify({ ids: selOk }); o.elPay = JSON.stringify({ ids: selOk }); o.endIt = () => st({ step: 'end' }); o.left = s.p.some((v) => v < 100); o.noLeft = !o.left; o.restart = () => st({ step: 'send', p: [100, 62, 0], paused: false, tries: 1, keep: false });
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@THEME@':theme,'@FCW@':str(fcw),'@TICK@':TICK,'@ROWS@':ROWS}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1000,48,24,72,36,52,True,True),('iPad',820,1300,24,20,44,28,44,True,True,424),('Telefono',390,1300,16,14,28,24,34,False,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Invio-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Invio file e fine sessione · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520])))
        boards[fn]={"page":"invio","x":x,"y":row*(1300+120),"w":W,"h":H,"title":f'Invio file e fine sessione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
