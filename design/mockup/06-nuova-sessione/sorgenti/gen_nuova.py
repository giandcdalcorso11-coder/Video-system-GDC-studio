# Pagina 5 dell'app: Nuova sessione (la regia crea la sessione: un tocco, oppure personalizza). Poi QR, codice e camere che arrivano.
# Uscita: ../../01-home/sorgenti/project/Nuova-*.dc.html, registrate nel canvas da gen9.py (pagina "nuova").
import os,json,sys,re,random
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
def qr():
    r=random.Random(7); n=25; cells=[]
    def fin(x,y): return (x<7 and y<7) or (x>=n-7 and y<7) or (x<7 and y>=n-7)
    for y in range(n):
        for x in range(n):
            if fin(x,y):
                ox=0 if x<7 else n-7; oy=0 if y<7 else n-7; dx,dy=x-ox,y-oy
                on = dx in (0,6) or dy in (0,6) or (2<=dx<=4 and 2<=dy<=4)
            else: on=r.random()<.5
            if on: cells.append(f'M{x} {y}h1v1h-1z')
    return f'<svg viewBox="-2 -2 {n+4} {n+4}" width="100%" role="img" aria-label="Codice QR della sessione" style="max-width:240px;background:#fff;border-radius:18px;display:block"><path d="{"".join(cells)}" fill="#141414"/></svg>'
QR=qr()
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true" style="color:var(--tx)"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg>'
EXTRA=BACK_CSS+ACC_CSS+'''
.hd2{display:grid;grid-template-columns:1fr auto 1fr;height:60px;padding:0 8px;gap:8px}.hd2 .bk{justify-self:start}
.hd2 .lgc{justify-self:center;display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 20px Jost,sans-serif;letter-spacing:.14em;white-space:nowrap}.hd2 .lgc span{font-weight:500;font-size:1em;color:var(--mu)}
.hd2 .hlp{justify-self:end;width:44px;height:44px;border:1.5px solid var(--acl);border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 21px Jost,sans-serif;color:var(--tx);text-decoration:none;background:none}.hd2 .hlp:hover{background:color-mix(in srgb,var(--acl) 16%,transparent)}
@media (prefers-reduced-motion:no-preference){.hd2 .lgc{opacity:0;animation:lgin .9s ease 1.5s forwards}}@keyframes lgin{to{opacity:1}}
.wd .cols{align-items:flex-start;gap:36px}.wd .live{gap:12px}.wd .live h1{font-size:46px}.wd .qrw>div:first-child{width:172px!important}.wd .qrw{gap:20px}.wd .fc{gap:20px}.wd .fc .sub{font-size:21px}.wd .btn{min-height:60px;font-size:19px}.wd .lk{font-size:18px}.wd .swr{font-size:18px}.wd .pp{min-height:48px;font-size:17px}
.wd .bn{max-width:none;gap:18px}.wd .bn h2{font-size:30px}.wd .nr li{padding:20px 26px;grid-template-columns:40px 1fr}.wd .nr b{font-size:21px}.wd .nr span{font-size:18px}.wd .bn small{font-size:17px}
.wd .cams>div{min-height:52px;font-size:19px}.wd .cod{font-size:32px}

.nr{counter-reset:n;margin:0;padding:0}.nr li{counter-increment:n;list-style:none;display:grid;grid-template-columns:36px 1fr;gap:10px;padding:14px 22px}.nr li::before{content:counter(n);width:32px;height:32px;border-radius:50%;border:1px solid var(--ln2);display:flex;align-items:center;justify-content:center;font:700 16px Jost,sans-serif;color:var(--acl)}.nr li+li{border-top:1px solid var(--ln)}.nr b{font:600 19px Jost,sans-serif;display:block}.nr span{font-size:17px;line-height:1.4;color:var(--mu)}
.pp{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 16px Jost,sans-serif;cursor:pointer}.pp.on{background:var(--ac);color:#fff;border-color:transparent}
.chs{display:flex;flex-wrap:wrap;gap:8px}.pp.new{border-style:dashed;color:var(--acl)}.npf{display:flex;flex-direction:column;gap:10px;padding:14px;border:1px dashed var(--ln2);border-radius:18px}
.h2l .cols{align-items:stretch}.h2l .bnc{border-radius:32px;padding:var(--cp);gap:14px;max-width:none;flex:1;min-width:0;display:flex;flex-direction:column}.h2l .bnc h2{margin:0}.h2l .bnc .nr{flex:none;display:flex;flex-direction:column}.h2l .bnc .nr li{padding:16px 0}.h2l .bnc .nr li+li{border-top:1px solid var(--ln)}.h2l .bnc small{color:var(--mu);margin-top:auto}
.swr{display:flex;align-items:center;justify-content:space-between;gap:12px;font:600 17px Jost,sans-serif;min-height:44px}
.sw{position:relative;flex:none;width:56px;height:44px;border:0;background:none;cursor:pointer;padding:0}.sw::before{content:"";position:absolute;left:0;top:7px;width:56px;height:30px;border-radius:999px;background:var(--ln2);border:1px solid var(--ln3);transition:background .2s}.sw::after{content:"";position:absolute;left:4px;top:11px;width:22px;height:22px;border-radius:50%;background:var(--tx);transition:transform .2s}.sw.on::before{background:var(--ac);border-color:transparent}.sw.on::after{transform:translateX(26px);background:#fff}
.stp{display:inline-flex;align-items:center;gap:6px}.stp button{width:44px;height:44px;border-radius:50%;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 22px Jost,sans-serif;cursor:pointer}.stp output{min-width:28px;text-align:center;font:700 20px Jost,sans-serif}
.cn{display:inline-flex;color:var(--acl);margin-left:6px}
.sm2{font-size:16px;line-height:1.45;color:var(--mu);margin:0}
.live{display:flex;flex-direction:column;gap:16px;align-items:stretch}
.qrw{display:flex;gap:22px;align-items:center;flex-wrap:wrap}.qrw .cd{display:flex;flex-direction:column;gap:10px;flex:1;min-width:200px}.cod{font:700 28px Jost,sans-serif;letter-spacing:.08em;white-space:nowrap}
.cams{display:flex;flex-direction:column;border-radius:22px;overflow:hidden}.cams>div{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 16px;min-height:44px;font:600 18px Jost,sans-serif}.cams>div+div{border-top:1px solid var(--ln)}
.cams .bt{display:flex;gap:8px}.cams .bt button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 15px Jost,sans-serif;cursor:pointer}.cams .bt button.ok{background:var(--ac);color:#fff;border-color:transparent}
.st{font:600 15px Jost,sans-serif;color:var(--ok)}
.hint{font-size:16px;color:var(--mu)}
.sml{margin-top:4px;display:flex;gap:10px;flex-wrap:wrap}
@media (prefers-reduced-motion:reduce){.sw::before,.sw::after{transition:none}}
'''
COIN='<span class="cn" role="img" aria-label="Funzione Pro" title="Funzione Pro"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="13" font-weight="700" fill="currentColor">€</text></svg></span>'
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520,hd2=False,wd=False):
    right='''<div class="bn"><h2>Cosa succede dopo</h2>
<ol class="nr pl gl"><li><div><b>Le camere si collegano</b><span>Fai leggere il QR ai telefoni, oppure dai il codice. Ogni telefono diventa una camera.</span></div></li>
<li><div><b>Tu accetti</b><span>Se “Chiedi conferma” è acceso, ogni telefono nuovo aspetta il tuo OK. I telefoni già noti rientrano da soli.</span></div></li>
<li><div><b>Giri e consegni</b><span>REC e STOP per tutte le camere insieme. I file si portano nella cartella del PC.</span></div></li></ol>
<small>Il nome, il preset e le camere previste si cambiano anche dopo, dalla regia.</small></div>'''
    right2='''<aside class="bn bnc gl"><h2>Cosa succede dopo</h2>
<ol class="nr"><li><div><b>Le camere si collegano</b><span>Fai leggere il QR ai telefoni, oppure dai il codice. Ogni telefono diventa una camera.</span></div></li>
<li><div><b>Tu accetti</b><span>Se “Chiedi conferma” è acceso, ogni telefono nuovo aspetta il tuo OK. I telefoni già noti rientrano da soli.</span></div></li>
<li><div><b>Giri e consegni</b><span>REC e STOP per tutte le camere insieme. I file si portano nella cartella del PC.</span></div></li></ol>
<small>Il nome, il preset e le camere previste si cambiano anche dopo, dalla regia.</small></aside>'''
    if hd2: right=right2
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
<div class="r {{cls}}@WD@" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--mt:@MT@px;--cp:@CP@px;--h1:@H1@px;--fcw:@FCW@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
@HEADER@
<main class="acc"><div class="cols" style="flex-direction:@DIR@">
<section class="fc gl" aria-label="Nuova sessione">
<sc-if value="{{isForm}}" hint-placeholder-val="{{ true }}">
<h1>Nuova sessione</h1>
<p class="sub mut">Un tocco e sei pronto. Il resto lo puoi cambiare dopo.</p>
<button class="btn p w" onClick="{{create}}">Crea sessione</button>
<div class="cinv"><button class="lk mr" aria-expanded="{{pexp}}" aria-controls="pers" onClick="{{togglePers}}">Personalizza prima<svg class="chev" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<div class="dr {{persCls}}" id="pers"><div class="dri"><div style="display:flex;flex-direction:column;gap:16px;padding:6px 2px 2px">
<div class="fld"><label for="sn">Nome della sessione</label><input id="sn" class="inp" type="text" value="Sessione del 9 dicembre" style="letter-spacing:0"></div>
<div class="fld"><span class="lb" style="font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)">Parti da un preset</span>
<sc-if value="{{hasAcc}}" hint-placeholder-val="{{ true }}"><div class="chs" role="group" aria-label="Preset"><sc-for list="{{presets}}" as="h"><button class="pp {{h.on}}" aria-pressed="{{h.a}}" onClick="{{h.go}}">{{h.nome}}</button></sc-for><button class="pp new" onClick="{{openNew}}">+ Nuovo preset</button></div><p class="sm2">{{presetNote}}</p>
<sc-if value="{{newP}}" hint-placeholder-val="{{ false }}"><div class="npf"><label for="np" style="font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)">Nome del nuovo preset</label><input id="np" class="inp" type="text" value="{{npName}}" placeholder="Es. Intervista" style="letter-spacing:0" onInput="{{inNp}}"><p class="sm2">Il preset salva le impostazioni di adesso: camere previste, comandi sui telefoni e conferma ai nuovi telefoni.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn p" style="min-height:48px" onClick="{{saveNew}}">Salva preset</button><button class="btn s" style="min-height:48px" onClick="{{cancelNew}}">Annulla</button></div></div></sc-if></sc-if>
<sc-if value="{{noAcc}}" hint-placeholder-val="{{ false }}"><p class="sm2">I preset salvati ti aspettano con un account gratuito. <a href="#" style="color:var(--acl)">Accedi o crea un account</a></p></sc-if></div>
<div class="swr"><span>Camere previste@COIN@</span><div class="stp"><button aria-label="Meno camere" onClick="{{camDown}}">−</button><output>{{cams}}</output><button aria-label="Più camere" onClick="{{camUp}}">+</button></div></div>
<sc-if value="{{camPro}}" hint-placeholder-val="{{ false }}"><p class="sm2" role="status">Più di 4 camere è una funzione Pro: puoi sceglierle, ma restano bloccate finché non hai un pass a ore o il Pro mensile.</p></sc-if>
<div class="swr"><span>Comandi sui telefoni (REC, STOP e foto)</span><button class="sw {{sCmd}}" role="switch" aria-checked="{{aCmd}}" aria-label="Comandi sui telefoni: REC, STOP e foto" onClick="{{tCmd}}"></button></div>
<div class="swr"><span>Chiedi conferma ai nuovi telefoni</span><button class="sw {{sConf}}" role="switch" aria-checked="{{aConf}}" aria-label="Chiedi conferma ai nuovi telefoni" onClick="{{tConf}}"></button></div>
</div></div></div></div>
<p class="mock">Mockup: “Esempio” cambia lo stato dell’account.</p>
<div class="sml"><button class="lk" onClick="{{toggleAcc}}">{{accText}}</button></div>
</sc-if>
<sc-if value="{{isLive}}" hint-placeholder-val="{{ false }}">
<div class="live">
<h1>Sessione pronta</h1>
<p class="sub mut">Fai leggere il QR ai telefoni, oppure dai il codice.</p>
<div class="qrw"><div style="flex:none;width:200px;max-width:100%">@QR@</div><div class="cd"><span class="hint">Codice della sessione</span><span class="cod">7F3K-92QD</span><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn s" onClick="{{copyCode}}">{{copyText}}</button><button class="btn s">Copia il link</button></div></div></div>
<div class="gh"><b>{{camsTitle}}</b><span class="tg ok">{{confTag}}</span></div>
<div class="cams gl">
<sc-if value="{{noCam}}" hint-placeholder-val="{{ true }}"><div><span class="hint">Nessuna camera ancora. Appena un telefono entra, compare qui.</span></div></sc-if>
<sc-if value="{{c1}}" hint-placeholder-val="{{ false }}"><div><span>Camera 1</span><sc-if value="{{c1ok}}" hint-placeholder-val="{{ false }}"><span class="st">Collegata</span></sc-if><sc-if value="{{c1wait}}" hint-placeholder-val="{{ false }}"><span class="bt"><button onClick="{{no1}}">Rifiuta</button><button class="ok" onClick="{{ok1}}">Accetta</button></span></sc-if></div></sc-if>
<sc-if value="{{c2}}" hint-placeholder-val="{{ false }}"><div><span>Camera 2</span><sc-if value="{{c2ok}}" hint-placeholder-val="{{ false }}"><span class="st">Collegata</span></sc-if><sc-if value="{{c2wait}}" hint-placeholder-val="{{ false }}"><span class="bt"><button onClick="{{no2}}">Rifiuta</button><button class="ok" onClick="{{ok2}}">Accetta</button></span></sc-if></div></sc-if>
</div>
<button class="btn p w" onClick="{{noop}}">Apri la regia</button>
<div class="row2"><button class="lk" onClick="{{addCam}}">Esempio: arriva una camera</button><button class="lk" onClick="{{back}}">Indietro (mockup)</button></div>
</div>
</sc-if>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { live: false, pers: false, acc: true, preset: 0, cams: 3, conf: true, cmd: false, cp: false, c1: 0, c2: 0, custom: [], newP: false, npName: '', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const NT = ['', 'Studio: 3 camere, file sui telefoni, REC solo dalla regia.', 'Sport: 4 camere, file al PC in automatico, vista a scorrimento.', 'Esperienze: 4 camere, file sui telefoni, REC anche dal telefono.', 'Eventi: 4 camere, file al PC in automatico, vista a scorrimento.'];
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }) };
o.isForm = !s.live; o.isLive = s.live; o.pexp = String(s.pers); o.persCls = s.pers ? 'op' : '';
o.togglePers = () => st({ pers: !s.pers }); o.create = () => st({ live: true, c1: 0, c2: 0, cp: false });
o.hasAcc = s.acc; o.noAcc = !s.acc; o.toggleAcc = () => st({ acc: !s.acc }); o.accText = s.acc ? 'Esempio: senza account' : 'Esempio: con account';
const PL = [{ id: null, nome: 'Nessuno', nota: '', camere: 0 }, { id: 'studio', nome: 'Studio', nota: NT[1], camere: 3 }, { id: 'sport', nome: 'Sport', nota: NT[2], camere: 4 }, { id: 'esperienze', nome: 'Esperienze', nota: NT[3], camere: 4 }, { id: 'eventi', nome: 'Eventi', nota: NT[4], camere: 4 }].concat(s.custom);
o.presets = PL.map((h, i) => ({ nome: h.nome, on: s.preset === i ? 'on' : '', a: String(s.preset === i), go: () => st({ preset: i, cams: i === 0 ? s.cams : (h.camere || s.cams) }) })); o.presetNote = (PL[s.preset] && PL[s.preset].nota) || '';
o.newP = s.newP; o.npName = s.npName; o.openNew = () => st({ newP: true, npName: '' }); o.cancelNew = () => st({ newP: false }); o.inNp = (e) => this.setState({ npName: e.target.value });
o.saveNew = () => { const nm = (s.npName || '').trim(); if (!nm) return; st({ custom: s.custom.concat([{ id: 'nuovo-' + s.custom.length, nome: nm, nota: nm + ': ' + s.cams + ' camere' + (s.cmd ? ', REC anche dal telefono' : ', REC solo dalla regia') + (s.conf ? ', conferma ai nuovi telefoni' : ', entrano subito') + '.', camere: s.cams }]), preset: 5 + s.custom.length, newP: false }); };
o.newPay = JSON.stringify({ preset: { nome: (s.npName || '').trim(), camere: s.cams, comandi: s.cmd, conferma: s.conf } });
o.cams = s.cams; o.camUp = () => st({ cams: Math.min(8, s.cams + 1) }); o.camDown = () => st({ cams: Math.max(1, s.cams - 1) }); o.camPro = s.cams > 4;
o.sCmd = s.cmd ? 'on' : ''; o.aCmd = String(s.cmd); o.tCmd = () => st({ cmd: !s.cmd }); o.sConf = s.conf ? 'on' : ''; o.aConf = String(s.conf); o.tConf = () => st({ conf: !s.conf });
const k = (c) => c !== 0;
o.c1 = k(s.c1); o.c2 = k(s.c2); o.c1ok = s.c1 === 2; o.c1wait = s.c1 === 1; o.c2ok = s.c2 === 2; o.c2wait = s.c2 === 1; o.noCam = s.c1 === 0 && s.c2 === 0;
const n = (s.c1 === 2 ? 1 : 0) + (s.c2 === 2 ? 1 : 0);
o.camsTitle = 'Camere collegate: ' + n + ' di ' + s.cams; o.confTag = s.conf ? 'Conferma accesa' : 'Entrano subito';
o.addCam = () => { if (s.c1 === 0) st({ c1: s.conf ? 1 : 2 }); else if (s.c2 === 0) st({ c2: s.conf ? 1 : 2 }); };
o.ok1 = () => st({ c1: 2 }); o.no1 = () => st({ c1: 0 }); o.ok2 = () => st({ c2: 2 }); o.no2 = () => st({ c2: 0 });
o.back = () => st({ live: false }); o.noop = () => {};
const cc = this.cc = this.cc || {}; o.copyText = s.cp ? 'Copiato' : 'Copia il codice'; o.copyCode = () => st({ cp: true });
return o;
}
}
</script>
</body>
</html>
'''
    HDR1='<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px">@HELP@<button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>'
    HDR2='<header class="hd gl hd2">@BACK@<a class="lgc" href="#" aria-label="Ciak Stuff">'+LOGO+'<span class="j">CIAK <span>STUFF</span></span></a><a class="hlp" href="#" aria-label="Aiuto" title="Aiuto">?</a></header>'
    page=page.replace('@HEADER@',HDR2 if hd2 else HDR1).replace('@WD@',(' wd' if wd else '')+(' h2l' if hd2 else ''))
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@THEME@':theme,'@FCW@':str(fcw),'@COIN@':COIN,'@QR@':QR}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1000,48,24,72,36,52,True,True),('Wide',1180,688,32,20,30,28,50,True,False,590),('iPad',820,1100,24,20,44,28,44,True,True,424),('Telefono',390,1500,16,14,28,24,34,False,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        hd2=lay in ('iPad','Wide'); wd=lay=='Wide'
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Nuova-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Nuova sessione · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520]),hd2=hd2,wd=wd))
        if lay=='Wide': continue
        boards[fn]={"page":"nuova","x":x,"y":row*(1500+120),"w":W,"h":H,"title":f'Nuova sessione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
