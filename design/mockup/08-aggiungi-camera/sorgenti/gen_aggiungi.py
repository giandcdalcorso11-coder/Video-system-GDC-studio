# Pagina 7 dell'app: Aggiungi camera (finestra aperta dalla regia: QR, codice, link, conferma delle camere nuove).
# Uscita: ../../01-home/sorgenti/project/Aggiungi-*.dc.html, registrate nel canvas da gen9.py (pagina "aggiungi").
import os,json,sys,re,importlib.util
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_n=open(os.path.join(HERE,'../../06-nuova-sessione/sorgenti/gen_nuova.py')).read()
QRFN=re.search(r"def qr\(\):.*?\n(?=QR=)",_n,re.S).group(0)
exec("import random\n"+QRFN)
QR=qr()
COIN='<span class="cn" role="img" aria-label="Funzione Pro" title="Funzione Pro"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="13" font-weight="700" fill="currentColor">€</text></svg></span>'
EXTRA='''
.fnd{position:absolute;inset:0;padding:28px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;align-content:start;filter:blur(2px)}
.fnd i{display:block;aspect-ratio:16/10;border-radius:24px;background:linear-gradient(160deg,var(--pn),transparent);border:1px solid var(--ln2)}
.dim{position:absolute;inset:0;background:rgba(8,10,14,.55)}.th-light .dim{background:rgba(240,240,245,.55)}
.stage{position:relative;z-index:2;display:flex;justify-content:center;align-items:@AL@;min-height:@H@px;padding:@SP@}
.sheet{width:100%;max-width:@SW@px;border-radius:@SR@;padding:@SPD@px;display:flex;flex-direction:column;gap:14px;box-sizing:border-box}
.sht{display:flex;align-items:center;justify-content:space-between;gap:10px}.sht h1{font:600 30px Jost,sans-serif;line-height:1.1}
.spx{width:44px;height:44px;border:0;border-radius:50%;background:none;color:var(--mu);cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.spx:hover{color:var(--tx)}
.sub2{font-size:18px;color:var(--mu);margin:0;line-height:1.4}
.qrw{display:flex;gap:20px;align-items:center;flex-wrap:wrap}.qrw .cd{display:flex;flex-direction:column;gap:10px;flex:1;min-width:200px}.cod{font:700 28px Jost,sans-serif;letter-spacing:.08em;white-space:nowrap}.hint{font-size:16px;color:var(--mu)}
.swr{display:flex;align-items:center;justify-content:space-between;gap:12px;font:600 17px Jost,sans-serif;min-height:44px}
.sw{position:relative;flex:none;width:56px;height:44px;border:0;background:none;cursor:pointer;padding:0}.sw::before{content:"";position:absolute;left:0;top:7px;width:56px;height:30px;border-radius:999px;background:var(--ln2);border:1px solid var(--ln3);transition:background .2s}.sw::after{content:"";position:absolute;left:4px;top:11px;width:22px;height:22px;border-radius:50%;background:var(--tx);transition:transform .2s}.sw.on::before{background:var(--ac);border-color:transparent}.sw.on::after{transform:translateX(26px);background:#fff}
.gh2{display:flex;align-items:center;justify-content:space-between;gap:10px;font:700 14px Jost,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)}
.cams{display:flex;flex-direction:column;border-radius:22px;overflow:hidden}.cams>div{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 16px;min-height:44px;font:600 18px Jost,sans-serif}.cams>div+div{border-top:1px solid var(--ln)}
.bt{display:flex;gap:8px}.bt button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 15px Jost,sans-serif;cursor:pointer}.bt button.ok{background:var(--ac);color:#fff;border-color:transparent}
.cn{display:inline-flex;color:var(--acl);margin-left:6px}
.pnote{font-size:16px;line-height:1.45;border:1px dashed var(--ln2);border-radius:16px;padding:10px 14px;margin:0}
.th-dark{--ok:#8FD0A5}.th-light{--ok:#2F6B45}
.mock{font:500 13px Jost,sans-serif;letter-spacing:.04em;color:var(--mu);opacity:.8;margin:0;border:1px dashed var(--ln2);border-radius:12px;padding:8px 10px}
.lk{background:none;border:0;padding:10px 0;color:var(--acl);font:600 16px Jost,sans-serif;cursor:pointer;min-height:44px;text-align:left}
@media (prefers-reduced-motion:reduce){.sw::before,.sw::after{transition:none}}
'''
def build(name,W,H,theme,al,sp,sw,sr,spd):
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
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<div class="fnd" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="dim" aria-hidden="true"></div>
<div class="stage"><section class="sheet gl" role="dialog" aria-label="Aggiungi camera">
<div class="sht"><h1>Aggiungi camera</h1><button class="spx" aria-label="Chiudi" onClick="{{noop}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 4l10 10M14 4L4 14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>
<p class="sub2">Fai leggere il QR al dispositivo, oppure dai il codice. La sessione è “Sessione del 9 dicembre”.</p>
<div class="qrw"><div style="flex:none;width:190px;max-width:100%">@QR@</div><div class="cd"><span class="hint">Codice della sessione</span><span class="cod">7F3K-92QD</span><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn s" onClick="{{copyCode}}">{{copyText}}</button><button class="btn s" onClick="{{noop}}">Copia il link</button></div></div></div>
<div class="swr"><span>Chiedi conferma alle nuove camere</span><button class="sw {{sConf}}" role="switch" aria-checked="{{aConf}}" aria-label="Chiedi conferma alle nuove camere" onClick="{{tConf}}"></button></div>
<div class="gh2"><span>Camere collegate: {{conn}} di {{lim}}@COIN@</span></div>
<div class="cams gl">
<sc-if value="{{noPend}}" hint-placeholder-val="{{ true }}"><div><span class="hint">{{emptyText}}</span></div></sc-if>
<sc-if value="{{p0}}" hint-placeholder-val="{{ false }}"><div><span>Camera nuova · {{nm0}}</span><span class="bt"><button onClick="{{rej}}">Rifiuta</button><button class="ok" onClick="{{acc}}">Accetta</button></span></div></sc-if>
<sc-if value="{{p1}}" hint-placeholder-val="{{ false }}"><div><span>Camera nuova · {{nm1}}</span><span class="bt"><button onClick="{{rej}}">Rifiuta</button><button class="ok" onClick="{{acc}}">Accetta</button></span></div></sc-if>
<sc-if value="{{p2}}" hint-placeholder-val="{{ false }}"><div><span>Camera nuova · {{nm2}}</span><span class="bt"><button onClick="{{rej}}">Rifiuta</button><button class="ok" onClick="{{acc}}">Accetta</button></span></div></sc-if>
</div>
<sc-if value="{{many}}" hint-placeholder-val="{{ false }}"><button class="btn p" onClick="{{accAll}}">Accetta tutte</button></sc-if>
<sc-if value="{{proMsg}}" hint-placeholder-val="{{ false }}"><p class="pnote" role="status">Più di 4 camere è una funzione Pro. Con un pass a ore o il Pro mensile puoi accettare anche questa camera. <a href="#" style="color:var(--acl)">Vedi i pass</a></p></sc-if>
<p class="hint" style="margin:0">Le camere già note rientrano da sole, senza conferma.</p>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{arrive}}">Esempio: arriva una camera</button></p>
</section></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { conn: 3, pend: 0, conf: true, cp: false, pro: false, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u), LIM = 4;
const o = { cls: 'th-' + res, noop: () => {} };
o.sConf = s.conf ? 'on' : ''; o.aConf = String(s.conf); o.tConf = () => st({ conf: !s.conf });
o.conn = s.conn; o.lim = LIM; o.noPend = s.pend === 0; o.emptyText = s.conf ? 'Nessuna camera in attesa. Appena una entra, compare qui.' : 'Con la conferma spenta le camere nuove entrano subito.';
for (let i = 0; i < 3; i++) { o['p' + i] = i < s.pend; o['nm' + i] = 'Camera ' + (s.conn + 1 + i); }
o.many = s.pend > 1;
o.arrive = () => { if (s.pend < 3) st({ pend: s.pend + 1 }); };
o.acc = () => { if (s.conn >= LIM) st({ pro: true }); else st({ conn: s.conn + 1, pend: s.pend - 1, pro: false }); };
o.rej = () => st({ pend: s.pend - 1, pro: false });
o.accAll = () => { const free = LIM - s.conn, take = Math.min(free, s.pend); st({ conn: s.conn + take, pend: s.pend - take, pro: s.pend > free }); };
o.proMsg = s.pro; o.copyText = s.cp ? 'Copiato' : 'Copia il codice'; o.copyCode = () => st({ cp: true });
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA.replace('@AL@',al).replace('@H@',str(H)).replace('@SP@',sp).replace('@SW@',str(sw)).replace('@SR@',sr).replace('@SPD@',str(spd)),'@W@':str(W),'@H@':str(H),'@THEME@':theme,'@QR@':QR,'@COIN@':COIN}.items():
        page=page.replace(k,v)
    return page
# nome, W, H, align, padding stage, max sheet, radius, padding sheet
LAY=[('PC',1440,980,'center','40px',600,'32px',28),('Wide',1180,688,'center','24px',620,'32px',26),('iPad',820,1060,'center','32px',600,'32px',26),('Telefono',390,1300,'flex-end','0',390,'32px 32px 0 0',20)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,al,sp,sw,sr,spd in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Aggiungi-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Aggiungi camera · {lay} · {thn.lower()}',W,H,th,al,sp,sw,sr,spd))
        if lay=='Wide': continue
        boards[fn]={"page":"aggiungi","x":x,"y":row*(1300+120),"w":W,"h":H,"title":f'Aggiungi camera · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
