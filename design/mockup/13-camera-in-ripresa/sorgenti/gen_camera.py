# Pagina 12 dell'app: Camera in ripresa (il dispositivo mentre riprende). I comandi (REC, STOP, foto) si vedono solo se la regia li ha dati a quella camera.
# Uscita: ../../01-home/sorgenti/project/Camera-*.dc.html, registrate nel canvas da gen9.py (pagina "camera").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
EXTRA='''
.stg0{position:relative;display:flex;justify-content:center;align-items:center;min-height:@H@px}
.cam{position:relative;width:@CW@px;height:@CH@px;border-radius:@CR@;overflow:hidden;background:radial-gradient(circle at 72% 26%,#fff 0 5%,transparent 5.5%),radial-gradient(ellipse 100% 45% at 20% 108%,#355C41 0 60%,transparent 61%),linear-gradient(#4A7C59,#BFD9C6);box-shadow:0 20px 60px rgba(0,0,0,.45);border:1px solid var(--ln2)}
.cam::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent calc(33.3% - .5px),rgba(255,255,255,.22) calc(33.3% - .5px) calc(33.3% + .5px),transparent calc(33.3% + .5px) calc(66.6% - .5px),rgba(255,255,255,.22) calc(66.6% - .5px) calc(66.6% + .5px),transparent calc(66.6% + .5px)),linear-gradient(transparent calc(33.3% - .5px),rgba(255,255,255,.22) calc(33.3% - .5px) calc(33.3% + .5px),transparent calc(33.3% + .5px) calc(66.6% - .5px),rgba(255,255,255,.22) calc(66.6% - .5px) calc(66.6% + .5px),transparent calc(66.6% + .5px))}
.fl3{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}.fl3.go{animation:fl3 .35s ease-out}
@keyframes fl3{0%{opacity:.85}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.fl3.go{animation:none;opacity:.5}}
.tp{position:absolute;left:12px;right:12px;top:12px;display:flex;align-items:flex-start;justify-content:space-between;gap:8px;z-index:2}
.pil{display:inline-flex;align-items:center;gap:8px;min-height:36px;padding:0 12px;border-radius:18px;background:rgba(10,12,16,.62);color:#fff;font:600 15px Jost,sans-serif;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
.tq,.mq{min-height:44px;border:0;cursor:pointer}.tq.on,.mq.on{background:#fff;color:#111}.mqr{gap:10px;margin-bottom:4px}.fbr{display:flex;justify-content:center}.fbig{display:flex;flex-direction:column;align-items:flex-start;gap:0;padding:6px 18px;min-height:50px;line-height:1.2}.fbig b{font-size:16px}.fbig span{font-size:13px;opacity:.85}.fbt{min-height:44px;border:0;cursor:pointer;padding:0 14px}.pil i{width:10px;height:10px;border-radius:50%;background:#E5484D}.pil.pilrec{background:rgba(180,30,35,.82)}
@media (prefers-reduced-motion:no-preference){.pil.pilrec i{animation:bk3 1.2s steps(2) infinite}}@keyframes bk3{50%{opacity:.25}}
.col{display:flex;flex-direction:column;gap:6px;align-items:flex-start}.col2{display:flex;flex-direction:column;gap:6px;align-items:flex-end}
.dots{width:44px;height:44px;border-radius:50%;border:0;background:rgba(10,12,16,.62);color:#fff;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}
.zm{position:static;display:flex;justify-content:center;gap:8px;z-index:2;margin-bottom:6px}.zm button{min-width:44px;height:44px;border-radius:22px;border:0;background:rgba(10,12,16,.62);color:#fff;font:700 16px Jost,sans-serif;cursor:pointer}.zm button.on{background:#fff;color:#111}
.ctl2{position:absolute;left:0;right:0;bottom:0;padding:12px 16px 18px;background:linear-gradient(transparent,rgba(5,7,10,.78));display:flex;flex-direction:column;gap:10px;z-index:2;color:#fff}
.row3{display:flex;align-items:center;justify-content:center;gap:28px}
.sh{width:56px;height:56px;border-radius:50%;border:3px solid #fff;background:none;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.sh::after{content:"";width:40px;height:40px;border-radius:50%;background:#fff}
.rb2{width:76px;height:76px;border-radius:50%;border:4px solid #fff;background:none;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.rb2::after{content:"";width:56px;height:56px;border-radius:50%;background:#E5484D;transition:all .2s}.rb2.stp::after{width:32px;height:32px;border-radius:8px}
.lab{font:600 12px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.85;text-align:center}
.wait2{border-radius:18px;padding:12px 14px;background:rgba(10,12,16,.62);font:500 16px/1.4 "Times New Roman",serif;text-align:center}
.wait2 b{font:600 17px Jost,sans-serif;display:block;margin-bottom:2px}
.stt2{display:flex;justify-content:center;gap:16px;font:600 14px Jost,sans-serif;opacity:.9;flex-wrap:wrap}
.toast{position:absolute;left:50%;transform:translateX(-50%);bottom:230px;z-index:3;max-width:90%;text-align:center}
.side0{position:absolute;right:48px;top:50%;transform:translateY(-50%);width:360px;display:flex;flex-direction:column;gap:12px}
.side0 .gl{border-radius:24px;padding:18px;display:flex;flex-direction:column;gap:8px}.side0 h2{font-size:22px}.side0 p{margin:0;font-size:17px;line-height:1.45;color:var(--mu)}
.mockb{display:flex;flex-direction:column;gap:2px;margin-top:6px}.mockb button{background:none;border:0;padding:0;min-height:44px;text-align:left;color:var(--acl);font:600 16px Jost,sans-serif;cursor:pointer}
.th-dark{--ok:#8FD0A5}.th-light{--ok:#2F6B45}
'''
MENU='<sc-if value="{{menu}}" hint-placeholder-val="{{ false }}"><div class="sheet2 gl" role="dialog" aria-label="Menu della camera" style="position:absolute;right:12px;top:60px;z-index:4;border-radius:20px;padding:8px;display:flex;flex-direction:column;min-width:210px"><button class="mi" onClick="{{noop}}">Cambia il nome</button><button class="mi" onClick="{{noop}}">Tieni lo schermo acceso</button><button class="mi dg" onClick="{{noop}}">Esci dalla sessione</button></div></sc-if>'
def build(name,W,H,theme,cw,ch,cr,zb,side):
    sidehtml='''<div class="side0"><div class="gl"><h2>Cosa vede chi riprende</h2><p><strong>Comandi sulla camera: sì</strong> → compaiono REC, STOP e foto.</p><p><strong>Comandi sulla camera: no</strong> → il dispositivo non ha pulsanti: mostra la ripresa e lo stato, e comanda la regia.</p><p>Lo STOP della regia ferma sempre la camera.</p><div class="mockb"><button onClick="{{togglePerm}}">{{permText}}</button><button onClick="{{regiaRec}}">{{regiaText}}</button></div></div></div>''' if side else ''
    mock='' if side else '<div class="mockb" style="position:absolute;left:16px;top:@MT@px;z-index:3;background:rgba(10,12,16,.55);border-radius:12px;padding:4px 10px"><button style="color:#fff" onClick="{{togglePerm}}">{{permText}}</button></div>'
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
<style>@EXTRA@.mi{min-height:48px;border:0;background:none;color:var(--tx);font:600 17px Jost,sans-serif;text-align:left;padding:0 14px;border-radius:12px;cursor:pointer}.mi.dg{color:#E5484D}</style>
</helmet>
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<div class="stg0"><section class="cam" aria-label="Camera 3 in ripresa">
<div class="fl3 {{flash}}" aria-hidden="true"></div>
<div class="tp"><div class="col"><button class="dots" aria-label="Indietro"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button><span class="pil">Camera 3</span><span class="pil pilrec" style="display:{{recDisp}}"><i></i>REC {{tc}}</span><span class="pil" style="display:{{idleDisp}}">Pronta</span></div><div class="col2"><button class="dots" aria-label="Menu della camera" aria-expanded="{{menuExp}}" onClick="{{toggleMenu}}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="2" fill="currentColor"/><circle cx="12" cy="12" r="2" fill="currentColor"/><circle cx="19" cy="12" r="2" fill="currentColor"/></svg></button><span class="pil">Batteria 64%</span><span class="pil">Diretto · 88 ms</span><sc-if value="{{torOk}}" hint-placeholder-val="{{ true }}"><button class="pil tq {{torCls}}" role="switch" aria-checked="{{torA}}" aria-label="Torcia" onClick="{{togTor}}"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6v3l-1.5 3v3h-3V9L9 6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M10.5 15h3v6h-3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>Torcia</button></sc-if></div></div>
@MENU@
<sc-if value="{{hasToast}}" hint-placeholder-val="{{ false }}"><span class="pil toast" role="status">{{toast}}</span></sc-if>

<div class="ctl2">
<sc-if value="{{zmOn}}" hint-placeholder-val="{{ true }}"><div class="zm" role="group" aria-label="Zoom"><sc-if value="{{z05}}" hint-placeholder-val="{{ true }}"><button class="{{z0}}" onClick="{{sz0}}">0,5×</button></sc-if><button class="{{z1}}" onClick="{{sz1}}">1×</button><button class="{{z2}}" onClick="{{sz2}}">2×</button><button class="{{z3}}" onClick="{{sz3}}">3×</button></div></sc-if>
<sc-if value="{{canCmd}}" hint-placeholder-val="{{ true }}"><div class="row3 mqr"><button class="pil mq {{tlCls}}" role="switch" aria-checked="{{tlA}}" onClick="{{togTl}}">Time-lapse</button><button class="pil mq {{bpCls}}" role="switch" aria-checked="{{bpA}}" onClick="{{togBp}}">Scatto perpetuo</button></div><div class="row3"><button class="sh" aria-label="Scatta una foto" onClick="{{shot}}"></button><button class="rb2 {{stpCls}}" aria-label="{{recLabel}}" onClick="{{toggleRec}}"></button><span style="width:56px"></span></div><div class="row3" style="gap:0;justify-content:space-around;margin-top:-4px"><span class="lab">Foto</span><span class="lab">{{recLabel}}</span><span style="width:56px"></span></div></sc-if>
<sc-if value="{{noCmd}}" hint-placeholder-val="{{ false }}"><div class="wait2"><b>{{waitTitle}}</b>{{waitSub}}</div></sc-if>
<div class="stt2"><span>{{modeText}}</span><span>{{qualText}}</span><span>Spazio 2 h 10 min</span></div><div class="fbr"><button class="pil fbt fbig" aria-label="File e trasferimenti: {{clips}} clip, {{toSend}} da inviare"><b>File e trasferimenti</b><span>{{clips}} clip · {{toSend}} da inviare</span></button></div>
</div>
</section>@SIDE@@MOCK@</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { tor: false, tl: false, bp: false, perm: true, rec: false, t: 0, z: 1, menu: false, photos: 0, flash: 0, toast: '', clips: 2, theme: '@THEME@', sys: 'dark' };
timer = null; tt = null;
componentWillUnmount() { if (this.timer) clearInterval(this.timer); if (this.tt) clearTimeout(this.tt); }
componentDidMount() { this.timer = setInterval(() => { if (this.state.rec) this.setState({ t: this.state.t + 1 }); }, 1000); try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
say(m) { this.setState({ toast: m }); if (this.tt) clearTimeout(this.tt); this.tt = setTimeout(() => this.setState({ toast: '' }), 2400); }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u), pd = (x) => String(x).padStart(2, '0');
const o = { cls: 'th-' + res, noop: () => {} };
o.tc = pd(Math.floor(s.t / 3600)) + ':' + pd(Math.floor(s.t / 60) % 60) + ':' + pd(s.t % 60);
o.recDisp = s.rec ? 'inline-flex' : 'none'; o.idleDisp = s.rec ? 'none' : 'inline-flex';
o.menu = s.menu; o.menuExp = String(s.menu); o.toggleMenu = () => st({ menu: !s.menu });
o.hasToast = s.toast !== ''; o.toast = s.toast; o.flash = s.flash % 2 === 1 ? 'go' : '';
const ZV = s.z; o.zmOn = true; o.z05 = true; [0, 1, 2, 3].forEach((z) => { const v = z === 0 ? 0.5 : z; o['z' + z] = Math.abs(ZV - v) < 0.05 ? 'on' : ''; o['sz' + z] = () => st({ z: v }); });
o.canCmd = s.perm; o.noCmd = !s.perm; const TOR = s.tor, TL = s.tl, BP = s.bp; o.torOk = true; o.torCls = TOR ? 'on' : ''; o.torA = String(TOR); o.togTor = () => st({ tor: !TOR }); o.tlCls = TL ? 'on' : ''; o.tlA = String(TL); o.togTl = () => st({ tl: !TL }); o.bpCls = BP ? 'on' : ''; o.bpA = String(BP); o.togBp = () => st({ bp: !BP }); o.torPay = JSON.stringify({ on: !TOR }); o.tlPay = JSON.stringify({ on: !TL }); o.bpPay = JSON.stringify({ on: !BP }); o.qualText = 'Standard 1080p'; o.toSend = 1;
o.stpCls = s.rec ? 'stp' : ''; o.recLabel = s.rec ? 'STOP' : 'REC';
o.toggleRec = () => { if (s.rec) { st({ rec: false, clips: s.clips + 1 }); this.say('Registrazione fermata'); } else { st({ rec: true, t: 0 }); this.say('Registrazione avviata'); } };
o.shot = () => { st({ photos: s.photos + 1, flash: s.flash + 1 }); this.say('Foto salvata sul dispositivo (' + (s.photos + 1) + ')'); setTimeout(() => this.setState({ flash: this.state.flash + 1 }), 400); };
o.waitTitle = s.rec ? 'Sta registrando' : 'In attesa della regia'; o.waitSub = s.rec ? 'La regia ha avviato la ripresa. Lo STOP lo dà la regia.' : 'I comandi li dà la regia: qui non servono pulsanti. Tieni il dispositivo fermo.';
o.modeText = 'Video · scelto dalla regia'; o.clips = s.clips;
o.permText = s.perm ? 'Esempio: la regia toglie i comandi' : 'Esempio: la regia dà i comandi'; o.togglePerm = () => st({ perm: !s.perm });
o.regiaText = s.rec ? 'Esempio: la regia ferma la ripresa' : 'Esempio: la regia avvia la ripresa'; o.regiaRec = () => { if (s.rec) { st({ rec: false, clips: s.clips + 1 }); this.say('La regia ha fermato la registrazione'); } else { st({ rec: true, t: 0 }); this.say('La regia ha avviato la registrazione'); } };
return o;
}
}
</script>
</body>
</html>
'''
    ex=EXTRA.replace('@H@',str(H)).replace('@CW@',str(cw)).replace('@CH@',str(ch)).replace('@CR@',cr).replace('@ZB@',str(zb))
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':ex,'@W@':str(W),'@H@':str(H),'@THEME@':theme,'@MENU@':MENU,'@SIDE@':sidehtml,'@MOCK@':mock.replace('@MT@','236')}.items():
        page=page.replace(k,v)
    return page
# nome, W, H, larghezza camera, altezza camera, raggio, distanza zoom dal basso, pannello laterale
LAY=[('PC',1440,900,390,800,'44px',170,True),('iPad',820,1100,820,1100,'0',170,False),('Telefono',390,844,390,844,'0',170,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,cw,ch,cr,zb,side in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Camera-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Camera in ripresa · {lay} · {thn.lower()}',W,H,th,cw,ch,cr,zb,side))
        boards[fn]={"page":"camera","x":x,"y":row*(1100+120),"w":W,"h":H,"title":f'Camera in ripresa · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
