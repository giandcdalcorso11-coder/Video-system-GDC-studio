# Pagina 4 dell'app: Entra con codice (la camera, dal telefono, entra in una sessione).
# Uscita: ../../01-home/sorgenti/project/Codice-*.dc.html, registrate nel canvas da gen9.py (pagina "codice").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.cr3{display:flex;gap:10px;align-items:stretch}.cr3 .inp{flex:1!important;width:auto!important;text-transform:uppercase;letter-spacing:.2em!important;font-size:26px!important;text-align:center}
.scan{display:flex;flex-direction:column;align-items:center;gap:14px}
.vf{position:relative;width:100%;aspect-ratio:1/1;max-width:340px;border-radius:28px;background:linear-gradient(160deg,rgba(43,95,158,.45),rgba(20,20,20,.55));overflow:hidden}
.vf i{position:absolute;width:44px;height:44px;border:4px solid var(--tx);opacity:.9}.vf i:nth-child(1){left:18px;top:18px;border-right:0;border-bottom:0;border-radius:14px 0 0 0}.vf i:nth-child(2){right:18px;top:18px;border-left:0;border-bottom:0;border-radius:0 14px 0 0}.vf i:nth-child(3){left:18px;bottom:18px;border-right:0;border-top:0;border-radius:0 0 0 14px}.vf i:nth-child(4){right:18px;bottom:18px;border-left:0;border-top:0;border-radius:0 0 14px 0}
.vf b{position:absolute;left:18px;right:18px;top:20%;height:3px;border-radius:2px;background:var(--acl)}
@media (prefers-reduced-motion:no-preference){.vf b{animation:sw 2.4s ease-in-out infinite alternate}}@keyframes sw{to{top:78%}}
.step{font:700 13px Jost,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)}
.perm{display:flex;flex-direction:column;border-radius:22px;overflow:hidden}.perm>div{padding:14px 18px;display:flex;flex-direction:column;gap:2px}.perm>div+div{border-top:1px solid var(--ln)}.perm b{font:600 18px Jost,sans-serif}.perm span{font-size:16px;line-height:1.4;color:var(--mu)}
.wait{display:flex;flex-direction:column;gap:16px}.wait .big{font:600 22px Jost,sans-serif}
.ld{height:6px;border-radius:3px;background:var(--ln2);overflow:hidden;position:relative}.ld::after{content:"";position:absolute;left:0;top:0;bottom:0;width:30%;border-radius:3px;background:var(--acl)}
@media (prefers-reduced-motion:no-preference){.ld::after{animation:ldm 1.6s ease-in-out infinite alternate}}@keyframes ldm{to{left:70%}}
.tk{width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:2px solid var(--ok);color:var(--ok)}.tk.er{border-color:var(--rec);color:var(--rec)}
.sm{display:inline-block;font-size:15px;color:var(--mu)}
.nr{counter-reset:n}.nr li{counter-increment:n;list-style:none;display:grid;grid-template-columns:36px 1fr;gap:10px;padding:14px 22px}.nr li::before{content:counter(n);width:32px;height:32px;border-radius:50%;border:1px solid var(--ln2);display:flex;align-items:center;justify-content:center;font:700 16px Jost,sans-serif;color:var(--acl)}.nr li+li{border-top:1px solid var(--ln)}.nr b{font:600 19px Jost,sans-serif;display:block}.nr span{font-size:17px;line-height:1.4;color:var(--mu)}
.nr{margin:0;padding:0}
'''
TICK='<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><path d="M6 14.5l5.5 5.5L22 9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS='<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><path d="M6 6l14 14M20 6L6 20" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>'
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520):
    right='''<div class="bn"><h2>Dove trovo il codice?</h2>
<ol class="nr pl gl"><li><div><b>Sul dispositivo della regia</b><span>È sotto il QR: otto caratteri, come <strong style="color:var(--tx)">7F3K-92QD</strong>.</span></div></li>
<li><div><b>Con il QR</b><span>Tocca “Scansiona il QR” e inquadra lo schermo della regia. Entri subito, senza scrivere niente.</span></div></li>
<li><div><b>Dal link</b><span>Se la regia ti ha mandato un link, aprilo da questo dispositivo: non serve scrivere niente.</span></div></li></ol>
<small>La regia può chiederti conferma prima di accettare il dispositivo. È normale.</small></div>'''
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
<section class="fc gl" aria-label="Entra con codice">
<p class="step">{{stepText}}</p>
<h1>{{title}}</h1>
<p class="sub mut">{{sub}}</p>
<sc-if value="{{isCode}}" hint-placeholder-val="{{ true }}">
<button class="btn s w" onClick="{{goScan}}">Scansiona il QR</button>
<div class="dv">oppure scrivi il codice</div>
<div class="fld"><label for="cd">Codice della sessione</label><div class="cr3"><input id="cd" class="inp" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="9" placeholder="7F3K-92QD" value="{{code}}" onInput="{{inCode}}" aria-describedby="cmsg"></div></div>
<button class="btn p w" onClick="{{tryNow}}">Entra subito</button>
<div class="row2" style="justify-content:center"><button class="lk" onClick="{{tryCustom}}">Prima voglio dare un nome alla camera</button></div>
<sc-if value="{{hasMsg}}" hint-placeholder-val="{{ false }}"><div id="cmsg" role="status"><p class="cm {{tone}}">{{cmsg}}</p><p class="cs2">{{csub}}</p></div></sc-if>
<p class="mock">Mockup: ogni tocco su “Entra subito” mostra un esito diverso (entri nella sessione, codice non trovato, conclusa, al completo, troppi tentativi).</p>
</sc-if>
<sc-if value="{{isScan}}" hint-placeholder-val="{{ false }}"><div class="scan"><div class="vf" role="img" aria-label="Inquadratura della fotocamera"><i></i><i></i><i></i><i></i><b></b></div><p class="mut" style="font-size:18px;text-align:center">Inquadra il QR sullo schermo della regia.</p><div class="row2" style="justify-content:center"><button class="btn p" onClick="{{foundQr}}">Esempio: QR letto, entri subito</button><button class="lk" onClick="{{backCode}}">Scrivo il codice</button></div></div></sc-if>
<sc-if value="{{isName}}" hint-placeholder-val="{{ false }}">
<div class="fld"><label for="nm">Nome di questa camera</label><input id="nm" class="inp" type="text" autocomplete="off" value="{{nm}}" onInput="{{inNm}}" style="letter-spacing:0"></div>
<div class="perm gl"><div><b>Fotocamera e microfono</b><span>Servono per riprendere. Il dispositivo te li chiede una volta.</span></div><div><b>I video restano qui</b><span>Sul dispositivo, finché non li trasferisci alla regia.</span></div></div>
<button class="btn p w" onClick="{{join}}">Collegati</button>
<div class="row2"><button class="lk" onClick="{{backCode}}">Cambia codice</button></div>
</sc-if>
<sc-if value="{{isWait}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="ld" role="progressbar" aria-label="In attesa della regia"></div><p class="big">Aspetta che la regia ti accetti.</p><p class="mut" style="font-size:18px">Di solito basta qualche secondo. Tieni aperta questa pagina.</p><div class="row2"><button class="btn s" onClick="{{accept}}">Esempio: accettata</button><button class="btn s" onClick="{{refuse}}">Esempio: rifiutata</button></div><button class="lk" onClick="{{backCode}}">Annulla</button></div></sc-if>
<sc-if value="{{isOk}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="tk" aria-hidden="true">@TICK@</div><p class="big">Sei collegato come {{camName}}.</p><p class="mut" style="font-size:18px">Ora si apre la camera: il dispositivo ti chiede il permesso per fotocamera e microfono. Il nome lo cambi quando vuoi, dalle impostazioni della camera.</p><button class="lk" onClick="{{backCode}}">Ricomincia (mockup)</button></div></sc-if>
<sc-if value="{{isNo}}" hint-placeholder-val="{{ false }}"><div class="wait"><div class="tk er" aria-hidden="true">@CROSS@</div><p class="big">La regia non ti ha accettato.</p><p class="mut" style="font-size:18px">Può essere stato un errore. Chiedi alla regia di accettarti, poi riprova con lo stesso codice.</p><button class="btn p w" onClick="{{join}}">Riprova</button><button class="lk" onClick="{{backCode}}">Cambia codice</button></div></sc-if>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { step: 'code', cs: 0, code: '', nm: 'Camera 3', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const MS = [['', '', ''], ['Codice non trovato.', 'Controllalo: sono otto caratteri, come 7F3K-92QD. Le lettere O e I non si usano.', 'er'], ['Sessione conclusa.', 'La regia ha chiuso questa sessione. Chiedi un nuovo codice o un nuovo QR.', 'er'], ['Sessione al completo.', 'Ha già tutte le camere che può avere. Chiedi alla regia di fare posto.', 'wr'], ['Troppi tentativi.', 'Per sicurezza riprova tra 10 minuti.', 'er']];
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, m = MS[s.cs];
const T = { code: ['Camera', 'Entra in una sessione', 'Scrivi il codice o scansiona il QR. Il nome della camera lo scegli dopo, se vuoi.'], scan: ['Camera', 'Scansiona il QR', 'Appena legge il QR, entri nella sessione.'], name: ['Facoltativo', 'Sessione di Studio Rossi', 'Regia trovata. Dai un nome a questa camera, oppure entra con quello proposto.'], wait: ['Quasi fatto', 'Quasi fatto', 'La regia sta controllando.'], ok: ['Fatto', 'Collegato', 'Questo dispositivo è una camera della sessione.'], no: ['Non accettato', 'Non accettato', 'La regia ha rifiutato questo dispositivo.'] }[s.step];
const o = { cls: 'th-' + res, noop: () => {}, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => this.setState({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }),
stepText: T[0], title: T[1], sub: T[2],
isCode: s.step === 'code', isScan: s.step === 'scan', isName: s.step === 'name', isWait: s.step === 'wait', isOk: s.step === 'ok', isNo: s.step === 'no',
hasMsg: s.cs > 0, tone: m[2], cmsg: m[0], csub: m[1],
goScan: () => this.setState({ step: 'scan' }), backCode: () => this.setState({ step: 'code' }),
foundQr: () => this.setState({ step: 'wait', cs: 0 }),
tryNow: () => { const n = (s.cs + 1) % 5; this.setState(n === 0 ? { step: 'wait', cs: 0 } : { cs: n }); },
tryCustom: () => { const n = (s.cs + 1) % 5; this.setState(n === 0 ? { step: 'name', cs: 0 } : { cs: n }); },
join: () => this.setState({ step: 'wait' }), accept: () => this.setState({ step: 'ok' }), refuse: () => this.setState({ step: 'no' })
};
o.code = s.code; o.inCode = (e) => this.setState({ code: e.target.value.toUpperCase() }); o.nm = s.nm; o.inNm = (e) => this.setState({ nm: e.target.value }); o.codePay = JSON.stringify({ codice: s.code }); o.joinPay = JSON.stringify({ codice: s.code, nome: s.nm }); o.camName = s.nm || 'Camera 3';
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@THEME@':theme,'@FCW@':str(fcw),'@TICK@':TICK,'@CROSS@':CROSS}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,900,48,24,72,36,52,True,True),('Wide',1180,688,36,22,40,26,40,True,True,460),('iPad',820,1040,24,20,44,28,44,True,True,424),('Telefono',390,1200,16,14,28,24,34,False,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Codice-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Entra con codice · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520])))
        if lay=='Wide': continue
        boards[fn]={"page":"codice","x":x,"y":row*(1500+120),"w":W,"h":H,"title":f'Entra con codice · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
