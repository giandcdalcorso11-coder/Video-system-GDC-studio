# Pagina 11 dell'app: Collegamento e permessi (la camera, dopo l'accettazione della regia: permessi di fotocamera e microfono, controlli, pronta).
# Uscita: ../../01-home/sorgenti/project/Permessi-*.dc.html, registrate nel canvas da gen9.py (pagina "permessi").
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
.vf2{position:relative;width:100%;aspect-ratio:3/4;max-height:340px;border-radius:24px;overflow:hidden;background:radial-gradient(circle at 70% 28%,#fff 0 6%,transparent 6.5%),radial-gradient(ellipse 90% 55% at 25% 112%,#355C41 0 60%,transparent 61%),linear-gradient(#4A7C59,#BFD9C6)}
.vf2::before,.vf2::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent 33%,rgba(255,255,255,.25) 33% calc(33% + 1px),transparent calc(33% + 1px) 66%,rgba(255,255,255,.25) 66% calc(66% + 1px),transparent calc(66% + 1px))}
.vf2::after{background:linear-gradient(transparent 33%,rgba(255,255,255,.25) 33% calc(33% + 1px),transparent calc(33% + 1px) 66%,rgba(255,255,255,.25) 66% calc(66% + 1px),transparent calc(66% + 1px))}
.vf2 span{position:absolute;left:12px;top:12px;height:28px;padding:0 10px;border-radius:14px;background:rgba(0,0,0,.55);color:#fff;font:700 14px Jost,sans-serif;display:flex;align-items:center;z-index:1}
.chk{display:flex;flex-direction:column;border-radius:22px;overflow:hidden}.chk>div{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 16px;min-height:44px;font:600 17px Jost,sans-serif}.chk>div+div{border-top:1px solid var(--ln)}.chk em{font:500 16px "Times New Roman",serif;font-style:normal;color:var(--mu)}.chk .ok{color:var(--ok)}.chk .no{color:var(--rec)}
.sysd{border-radius:22px;padding:18px;display:flex;flex-direction:column;gap:12px;border:1px solid var(--ln2);background:var(--pn)}.sysd b{font:600 19px Jost,sans-serif;line-height:1.3}.sysd .bb{display:flex;gap:8px}.sysd .bb button{flex:1;min-height:48px;border-radius:14px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 17px Jost,sans-serif;cursor:pointer}.sysd .bb button.y{background:var(--ac);color:#fff;border-color:transparent}
.tip{font-size:16px;line-height:1.45;color:var(--mu);margin:0}
.hows{display:flex;flex-direction:column;gap:8px;font-size:17px;line-height:1.45}.hows b{font:600 17px Jost,sans-serif}
.th-dark{--ok:#8FD0A5;--rec:#E5484D}.th-light{--ok:#2F6B45;--rec:#C62A2F}
'''
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520):
    right='''<div class="bn"><h2>Perché serve</h2>
<ol class="nr pl gl"><li><div><b>Fotocamera e microfono</b><span>Servono per riprendere. Il dispositivo te li chiede una volta sola.</span></div></li>
<li><div><b>I video restano sul dispositivo</b><span>Non vengono mandati a nessun server. Arrivano alla regia solo quando lo decidi tu.</span></div></li>
<li><div><b>Puoi cambiare idea</b><span>Il permesso si toglie quando vuoi dalle impostazioni del dispositivo.</span></div></li></ol>
<small>Tieni il dispositivo fermo e lo schermo acceso mentre riprendi.</small></div>'''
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
<section class="fc gl" aria-label="Collegamento e permessi">
<p class="step">{{stepText}}</p>
<h1>{{title}}</h1>
<p class="sub mut">{{sub}}</p>
<sc-if value="{{isAsk}}" hint-placeholder-val="{{ true }}"><div class="chk gl"><div><span>Collegato a “Sessione del 9 dicembre”</span><span class="ok">✓</span></div><div><span>La regia ti ha accettato come Camera 3</span><span class="ok">✓</span></div></div>
<button class="btn p w" onClick="{{ask}}">Consenti fotocamera e microfono</button>
<p class="tip">Il dispositivo ti mostrerà una richiesta. Tocca “Consenti”.</p></sc-if>
<sc-if value="{{isSys}}" hint-placeholder-val="{{ false }}"><div class="sysd" role="alertdialog" aria-label="Richiesta di permesso del dispositivo"><b>“Ciak Stuff” vorrebbe usare la fotocamera e il microfono.</b><div class="bb"><button onClick="{{deny}}">Non consentire</button><button class="y" onClick="{{allow}}">Consenti</button></div></div><p class="tip">Mockup della richiesta del sistema: sul dispositivo vero l’aspetto cambia secondo il sistema.</p></sc-if>
<sc-if value="{{isReady}}" hint-placeholder-val="{{ false }}"><div class="vf2" role="img" aria-label="Anteprima della fotocamera"><div data-ciak-slot="video" style="position:absolute;inset:0"></div><span>Camera 3</span></div>
<div class="chk gl"><div><span>Fotocamera</span><span class="ok">✓ Pronta</span></div><div><span>Microfono</span><span class="ok">✓ Pronto</span></div><div><span>Collegamento</span><em>Diretto · 88 ms</em></div><div><span>Spazio per riprendere</span><em>2 h 10 min</em></div><div><span>Batteria</span><em>64%</em></div></div>
<p class="tip">Tutto pronto. La regia può far partire la registrazione quando vuole. Tieni il dispositivo fermo e lo schermo acceso.</p>
<button class="btn p w" onClick="{{noop}}">Vai alla camera</button></sc-if>
<sc-if value="{{isDeny}}" hint-placeholder-val="{{ false }}"><p class="warn" role="alert" style="border:1px solid var(--rec);border-radius:18px;padding:12px 14px;font-size:17px;line-height:1.4"><strong>Senza il permesso la camera non può riprendere.</strong> Puoi cambiarlo adesso dalle impostazioni del dispositivo.</p>
<div class="hows"><div><b>iPhone e iPad</b><br>Impostazioni › Safari › Fotocamera e Microfono › Consenti.</div><div><b>Android</b><br>Tocca il lucchetto accanto all’indirizzo › Autorizzazioni › Fotocamera e Microfono › Consenti.</div></div>
<button class="btn p w" onClick="{{ask}}">Riprova</button><div class="row2" style="justify-content:center"><button class="lk" onClick="{{noop}}">Lascia la sessione</button></div></sc-if>
<sc-if value="{{isMic}}" hint-placeholder-val="{{ false }}"><div class="vf2" role="img" aria-label="Anteprima della fotocamera"><div data-ciak-slot="video" style="position:absolute;inset:0"></div><span>Camera 3</span></div>
<div class="chk gl"><div><span>Fotocamera</span><span class="ok">✓ Pronta</span></div><div><span>Microfono</span><span class="no">Non consentito</span></div></div>
<p class="tip"><strong>I video non avranno l’audio.</strong> Se non ti serve, puoi continuare. Altrimenti consenti il microfono dalle impostazioni del dispositivo.</p>
<button class="btn p w" onClick="{{noop}}">Continua senza audio</button><button class="btn s w" onClick="{{ask}}">Riprova con il microfono</button></sc-if>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{micCase}}">Esempio: solo il microfono negato</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{restart}}">Ricomincia</button></p>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { step: 'ask', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const T = { ask: ['Camera 3', 'Ultimo passo: i permessi', 'La regia ti ha accettato. Ora serve il permesso per riprendere.'], sys: ['Camera 3', 'Ultimo passo: i permessi', 'Rispondi alla richiesta del dispositivo.'], ready: ['Pronta', 'Sei pronto a riprendere', 'Questo dispositivo è una camera della sessione.'], deny: ['Permesso negato', 'Serve il permesso', 'Puoi riprovare quando vuoi.'], mic: ['Quasi pronta', 'Manca il microfono', 'La fotocamera funziona, il microfono no.'] }[s.step];
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.stepText = T[0]; o.title = T[1]; o.sub = T[2];
o.isAsk = s.step === 'ask'; o.isSys = s.step === 'sys'; o.isReady = s.step === 'ready'; o.isDeny = s.step === 'deny'; o.isMic = s.step === 'mic';
o.ask = () => st({ step: 'sys' }); o.allow = () => st({ step: 'ready' }); o.deny = () => st({ step: 'deny' }); o.micCase = () => st({ step: 'mic' }); o.restart = () => st({ step: 'ask' });
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@THEME@':theme,'@FCW@':str(fcw)}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1000,48,24,72,36,52,True,True),('iPad',820,1200,24,20,44,28,44,True,True,424),('Telefono',390,1500,16,14,28,24,34,False,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Permessi-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Collegamento e permessi · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520])))
        boards[fn]={"page":"permessi","x":x,"y":row*(1500+120),"w":W,"h":H,"title":f'Collegamento e permessi · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
