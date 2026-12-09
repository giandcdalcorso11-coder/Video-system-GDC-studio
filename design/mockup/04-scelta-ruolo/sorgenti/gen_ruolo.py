# Pagina 3 dell'app: Scelta ruolo. Tre layout x due temi, interattiva (stato account, selezione della scheda).
# Uscita: ../../01-home/sorgenti/project/Ruolo-*.dc.html, registrate nel canvas da gen9.py (pagina "ruolo").
import os,json,sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
EXTRA=BACK_CSS+'''
.hd{display:flex;align-items:center;justify-content:space-between;gap:12px;height:64px;margin:14px var(--hm) 0;padding:0 16px 0 22px;border-radius:999px}
.pg{padding:0 var(--px) 56px;max-width:1240px;margin:0 auto;box-sizing:content-box}
.top{margin-top:var(--mt);display:flex;flex-direction:column;gap:10px}.top h1{font-size:var(--h1);line-height:1.06;letter-spacing:-.01em;font-weight:600}.top p{font-size:var(--sb);line-height:1.4;max-width:820px}
.who{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-top:6px}
.chip{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 18px;border-radius:999px;font:600 17px Jost,sans-serif}.chip i{width:10px;height:10px;border-radius:50%;background:var(--ok);flex:none}.chip.no i{background:var(--mu)}.chip.ps i{background:var(--acl)}
.es{display:inline-flex;gap:4px;padding:4px;border-radius:999px}.es button{min-height:44px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 15px Jost,sans-serif;padding:0 16px;cursor:pointer}.es button.on{background:var(--ac);color:#fff}
.tiles{display:grid;grid-template-columns:var(--tc);gap:var(--gp);margin-top:var(--tm)}
.tile{appearance:none;font:inherit;width:100%;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;gap:14px;padding:var(--tp);border-radius:36px;min-height:44px;text-align:left;color:var(--tx);transition:transform .25s ease,box-shadow .25s ease,border-color .25s ease}
.tile:hover{transform:translateY(-4px)}.tile:focus-visible{outline:3px solid var(--acl);outline-offset:4px}
.tile.sel{border-color:var(--acl);box-shadow:0 0 0 2px var(--acl),0 18px 44px var(--sh)}
.tile h2{font-size:var(--h2);line-height:1.1;font-weight:600}.tile p{font-size:19px;line-height:1.45;color:var(--mu)}
.tile .ill{height:var(--ih);display:flex;align-items:center;justify-content:center}.tile .ill svg{height:100%;width:auto;max-width:100%}
.tile .go2{display:inline-flex;align-items:center;gap:8px;font:700 18px Jost,sans-serif;color:var(--acl);margin-top:auto;min-height:44px}
.tile .rec{display:inline-flex;align-items:center;gap:8px;font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}
.tag2{align-self:flex-start;font:700 13px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:5px 12px;border:1px solid var(--ln2);color:var(--acl)}
.note{margin-top:18px;font:600 18px Jost,sans-serif;min-height:28px;color:var(--tx)}
.mine{margin-top:var(--tm);display:grid;grid-template-columns:var(--mc);gap:var(--gp)}
.mc{display:flex;flex-direction:column;gap:6px;padding:22px 24px;border-radius:28px;text-decoration:none;color:var(--tx);min-height:44px}.mc b{font:600 20px Jost,sans-serif}.mc span{font-size:17px;line-height:1.4;color:var(--mu)}
.mc.sg2{border-style:dashed}
.th-dark{--ok:#8FD0A5}.th-light{--ok:#2F6B45}
.fine{margin-top:26px;font-size:16px;color:var(--mu)}
.sw1{width:100%;border-collapse:collapse}
'''
# SVG: regia (monitor con 4 riquadri) e camera (telefono con REC)
REG='''<svg viewBox="0 0 300 190" role="img" aria-label="Schermo della regia con quattro camere" style="color:var(--tx)"><rect x="6" y="6" width="288" height="164" rx="16" fill="none" stroke="currentColor" stroke-width="3" opacity=".8"/><g fill="var(--acl)" opacity=".85"><rect x="22" y="22" width="124" height="68" rx="8" opacity=".55"/><rect x="154" y="22" width="124" height="68" rx="8"/><rect x="22" y="98" width="124" height="56" rx="8"/><rect x="154" y="98" width="124" height="56" rx="8" opacity=".55"/></g><circle cx="262" cy="34" r="6" fill="var(--rec)"/><rect x="100" y="176" width="100" height="8" rx="4" fill="currentColor" opacity=".6"/></svg>'''
CAM='''<svg viewBox="0 0 130 230" role="img" aria-label="Telefono usato come camera" style="color:var(--tx)"><rect x="6" y="6" width="118" height="218" rx="22" fill="none" stroke="currentColor" stroke-width="3" opacity=".8"/><rect x="18" y="26" width="94" height="150" rx="10" fill="var(--acl)" opacity=".6"/><circle cx="65" cy="200" r="11" fill="none" stroke="var(--rec)" stroke-width="3"/><circle cx="65" cy="200" r="5" fill="var(--rec)"/><circle cx="30" cy="40" r="5" fill="var(--rec)"/></svg>'''
ARR='<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M3 9h11M10 4l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def build(name,W,H,theme,px,hm,mt,h1,sb,h2,tc,gp,tm,tp,ih,mc,help_):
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
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--mt:@MT@px;--h1:@H1@px;--sb:@SB@px;--h2:@H2@px;--tc:@TC@;--gp:@GP@px;--tm:@TM@px;--tp:@TP@px;--ih:@IH@px;--mc:@MC@">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px">@HELP@<button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>
<main class="pg">
<div class="top">
<h1>Cosa fai in questa sessione?</h1>
<p class="mut">Scegli il ruolo di questo dispositivo. Puoi cambiarlo quando vuoi: tocca il dispositivo.</p>
<div class="who"><span class="chip gl {{chipCls}}"><i></i>{{chipText}}</span><div class="es gl" role="group" aria-label="Esempio di accesso (solo mockup)"><button class="{{eNo}}" onClick="{{setNo}}">Senza account</button><button class="{{eFree}}" onClick="{{setFree}}">Account</button><button class="{{ePass}}" onClick="{{setPass}}">Con pass</button></div></div>
</div>
<div class="tiles">
<button class="tile gl {{selReg}}" aria-pressed="{{pReg}}" onClick="{{pickReg}}"><span class="tag2">{{regTag}}</span><div class="ill">@REG@</div><h2>Sono la regia</h2><p>Dirigi la sessione dal PC o dall’iPad: vedi tutte le camere, avvii la registrazione e porti i file sul computer.</p><span class="go2">Crea la sessione @ARR@</span></button>
<button class="tile gl {{selCam}}" aria-pressed="{{pCam}}" onClick="{{pickCam}}"><span class="tag2">{{camTag}}</span><div class="ill">@CAM@</div><h2>Sono una camera</h2><p>Usa questo telefono come camera. Ti serve il codice della sessione, o la scansione del codice QR della regia.</p><span class="go2">Entra con il codice @ARR@</span></button>
</div>
<p class="note" role="status" aria-live="polite">{{note}}</p>
<sc-if value="{{hasAcc}}" hint-placeholder-val="{{ true }}"><div class="mine"><a class="mc gl" href="#"><b>I tuoi preset</b><span>3 salvati. Applicali alla regia con un tocco.</span></a><a class="mc gl" href="#"><b>Ultime sessioni</b><span>5 sessioni, l’ultima ieri alle 18:20.</span></a></div></sc-if>
<sc-if value="{{noAcc}}" hint-placeholder-val="{{ false }}"><div class="mine"><a class="mc gl sg2" href="#"><b>Crea un account gratuito</b><span>Ti dà i preset salvati e lo storico delle sessioni. Per girare non serve.</span></a></div></sc-if>
<p class="fine">Il ruolo vale solo per questa sessione. Gli altri dispositivi scelgono il loro.</p>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { acc: 'free', pick: '', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th;
const chip = { no: ['Senza account', 'no'], free: ['Chiara M. · account gratuito', ''], pass: ['Pass attivo · ancora 5 h 12 min', 'ps'] }[s.acc];
const notes = { '': '', reg: 'Si apre la creazione della sessione: codice e QR da far leggere alle camere.', cam: 'Si apre l’inserimento del codice della sessione.' };
return {
cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => this.setState({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }),
chipText: chip[0], chipCls: chip[1],
eNo: s.acc === 'no' ? 'on' : '', eFree: s.acc === 'free' ? 'on' : '', ePass: s.acc === 'pass' ? 'on' : '',
setNo: () => this.setState({ acc: 'no' }), setFree: () => this.setState({ acc: 'free' }), setPass: () => this.setState({ acc: 'pass' }),
hasAcc: s.acc === 'free', noAcc: s.acc !== 'free',
selReg: s.pick === 'reg' ? 'sel' : '', selCam: s.pick === 'cam' ? 'sel' : '', pReg: String(s.pick === 'reg'), pCam: String(s.pick === 'cam'),
pickReg: () => this.setState({ pick: 'reg' }), pickCam: () => this.setState({ pick: 'cam' }),
regTag: 'PC · iPad', camTag: 'Telefono', note: notes[s.pick]
};
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@H1@':str(h1),'@SB@':str(sb),'@H2@':str(h2),'@TC@':tc,'@GP@':str(gp),'@TM@':str(tm),'@TP@':str(tp),'@IH@':str(ih),'@MC@':mc,'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if help_ else ''),'@THEME@':theme,'@REG@':REG,'@CAM@':CAM,'@ARR@':ARR}.items():
        page=page.replace(k,v)
    return page
# nome, W, H, px, hm, mt, h1, sb, h2, tc, gp, tm, tp, ih, mc, help
LAY=[('PC',1440,900,48,24,64,56,24,34,'1fr 1fr',32,40,36,'250','1fr 1fr',True),
     ('iPad',820,1060,24,20,40,44,22,30,'1fr 1fr',20,32,26,'210','1fr',True),
     ('Telefono',390,1180,16,14,28,34,19,28,'1fr',16,24,24,'170','1fr',False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,h1,sb,h2,tc,gp,tm,tp,ih,mc,help_ in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Ruolo-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Scelta ruolo · {lay} · {thn.lower()}',W,H,th,px,hm,mt,h1,sb,h2,tc,gp,tm,tp,ih,mc,help_))
        boards[fn]={"page":"ruolo","x":x,"y":row*1200,"w":W,"h":H,"title":f'Scelta ruolo · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
