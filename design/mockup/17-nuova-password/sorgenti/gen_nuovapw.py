# Pagina: Nuova password (si arriva dal link «Password dimenticata» ricevuto per email).
# Uscita: ../../01-home/sorgenti/project/NuovaPassword-*.dc.html (non registrate nel canvas: pagina senza scheda dedicata).
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.npw{padding:28px var(--px) 60px;display:flex;justify-content:center}
.npc{width:100%;max-width:520px;border-radius:32px;padding:28px;display:flex;flex-direction:column;gap:14px;box-sizing:border-box}
.npc h1{font-size:var(--h1);font-weight:600;line-height:1.1;margin:0}.npc p{margin:0}
.fld{display:flex;flex-direction:column;gap:6px}.fld label{font:600 17px Jost,sans-serif}
.fr2{display:flex;gap:8px;align-items:center}.fr2 .inp{flex:1;min-width:0}.shw{min-height:48px;padding:0 14px;border:1px solid var(--ln2);border-radius:999px;background:none;color:var(--tx);font:600 15px Jost,sans-serif;cursor:pointer}
.err{border:1px solid var(--rec);border-radius:16px;padding:10px 14px;font-size:17px}
.okb{display:flex;align-items:center;gap:12px}.okb .tk{width:48px;height:48px;border-radius:50%;background:var(--ac);color:#fff;display:flex;align-items:center;justify-content:center;flex:none}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
'''
TICK='<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><path d="M6 14.5l5.5 5.5L22 9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def build(name,W,H,theme,px,h1):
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
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--h1:@H1@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px"><button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>
<main class="npw"><section class="npc gl" aria-label="Nuova password">
<sc-if value="{{isForm}}" hint-placeholder-val="{{ true }}">
<h1>Scegli una nuova password</h1>
<p class="mut">Scrivila due volte. Almeno 8 caratteri.</p>
<div class="fld"><label for="p1">Nuova password</label><div class="fr2"><input id="p1" class="inp" type="{{ftype}}" autocomplete="new-password" value="{{p1}}" onInput="{{in1}}"><button class="shw" onClick="{{toggleShow}}" aria-pressed="{{showA}}">{{showT}}</button></div></div>
<div class="fld"><label for="p2">Ripetila</label><input id="p2" class="inp" type="{{ftype}}" autocomplete="new-password" value="{{p2}}" onInput="{{in2}}"></div>
<sc-if value="{{hasErr}}" hint-placeholder-val="{{ false }}"><p class="err" role="alert">{{errText}}</p></sc-if>
<button class="btn p w" onClick="{{save}}">{{btnText}}</button>
</sc-if>
<sc-if value="{{isDone}}" hint-placeholder-val="{{ false }}">
<div class="okb"><span class="tk" aria-hidden="true">@TICK@</span><h1>Password cambiata</h1></div>
<p class="mut">Da ora entri con la nuova password. Su tutti gli altri dispositivi dovrai accedere di nuovo.</p>
<button class="btn p w" onClick="{{cont}}">Continua</button>
</sc-if>
<sc-if value="{{isOld}}" hint-placeholder-val="{{ false }}">
<h1>Il link non vale più</h1>
<p class="mut">Il link per cambiare la password è scaduto o è già stato usato. Chiedine uno nuovo: arriva per email.</p>
<button class="btn p w" onClick="{{again}}">Chiedi un nuovo link</button>
</sc-if>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{cyclePhase}}">Esempio: {{phaseText}}</button></p>
</section></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { fase: 'form', p1: '', p2: '', show: false, err: '', busy: false, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.isForm = s.fase === 'form'; o.isDone = s.fase === 'fatto'; o.isOld = s.fase === 'scaduto';
o.ftype = s.show ? 'text' : 'password'; o.showT = s.show ? 'Nascondi' : 'Mostra'; o.showA = String(s.show); o.toggleShow = () => st({ show: !s.show });
o.p1 = s.p1; o.p2 = s.p2; o.in1 = (e) => st({ p1: e.target.value, err: '' }); o.in2 = (e) => st({ p2: e.target.value, err: '' });
const loc = s.p1.length < 8 ? 'La password è troppo corta: servono almeno 8 caratteri.' : s.p1 !== s.p2 ? 'Le due password sono diverse.' : '';
o.errText = s.err; o.hasErr = !!s.err; o.btnText = s.busy ? 'Salvo…' : 'Cambia password'; o.payload = JSON.stringify({ password: s.p1 });
o.save = () => { if (loc) { st({ err: loc }); return; } st({ busy: true }); setTimeout(() => st({ busy: false, fase: 'fatto' }), 500); };
o.cont = () => st({ fase: 'form', p1: '', p2: '' }); o.again = () => st({ fase: 'form', p1: '', p2: '' });
o.phaseText = s.fase === 'form' ? 'link scaduto' : s.fase === 'scaduto' ? 'password cambiata' : 'il modulo'; o.cyclePhase = () => st({ fase: s.fase === 'form' ? 'scaduto' : s.fase === 'scaduto' ? 'fatto' : 'form', err: '' });
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@TICK@':TICK}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,860,48,40),('Wide',1180,688,36,36),('iPad',820,960,24,34),('Telefono',390,844,16,28)]
for th in ('dark','light'):
    for lay,W,H,px,h1 in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        open(os.path.join(PROJ,f'NuovaPassword-{lay}-{thn}.dc.html'),'w').write(build(f'Nuova password · {lay} · {thn.lower()}',W,H,th,px,h1))
