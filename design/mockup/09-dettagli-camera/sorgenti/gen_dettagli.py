# Pagina 8 dell'app: Dettagli camera e impostazioni (finestra aperta toccando una camera nella regia).
# Uscita: ../../01-home/sorgenti/project/Dettagli-*.dc.html, registrate nel canvas da gen9.py (pagina "dettagli").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_a=open(os.path.join(HERE,'../../08-aggiungi-camera/sorgenti/gen_aggiungi.py')).read()
BASE=re.search(r"EXTRA='''(.*?)'''",_a,re.S).group(1)
COIN='<span class="cn" role="img" aria-label="Funzione Pro" title="Funzione Pro"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="13" font-weight="700" fill="currentColor">€</text></svg></span>'
EXTRA=BASE+'''
.pv2{position:relative;aspect-ratio:16/9;border-radius:20px;overflow:hidden;background:radial-gradient(circle at 72% 28%,#fff 0 7%,transparent 7.5%),radial-gradient(ellipse 90% 60% at 25% 112%,#355C41 0 60%,transparent 61%),linear-gradient(#4A7C59,#BFD9C6)}
.pv2 .num{position:absolute;left:10px;top:10px;min-width:28px;height:28px;border-radius:8px;background:rgba(0,0,0,.55);color:#fff;font:700 15px Jost,sans-serif;display:flex;align-items:center;justify-content:center}
.pv2 .rc{position:absolute;right:10px;top:10px;display:none;align-items:center;gap:6px;height:28px;padding:0 10px;border-radius:14px;background:rgba(0,0,0,.6);color:#fff;font:700 13px Jost,sans-serif;letter-spacing:.06em}.pv2 .rc.on{display:flex}.pv2 .rc i{width:10px;height:10px;border-radius:50%;background:var(--rec)}
.pv2 .rb{position:absolute;right:12px;bottom:12px;min-height:44px;padding:0 20px;border-radius:999px;border:0;background:var(--rec);color:#fff;font:700 16px Jost,sans-serif;cursor:pointer}
.stg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.stg div{border-radius:16px;padding:10px 14px;display:flex;flex-direction:column;gap:2px;border:1px solid var(--ln2)}.stg b{font:600 19px Jost,sans-serif}.stg div>span{font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:var(--mu);font-family:Jost,sans-serif}
.h3{font:700 14px Jost,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mu);margin:8px 0 0}
.pl2{display:flex;padding:4px;border-radius:999px;gap:4px;flex-wrap:wrap;border:1px solid var(--ln2)}.pl2 button{min-height:44px;padding:0 16px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 16px Jost,sans-serif;cursor:pointer;display:inline-flex;align-items:center}.pl2 button.on{background:var(--ac);color:#fff}.pl2 button.on .cn{color:#fff}
.rngr{display:flex;align-items:center;gap:12px;font:600 17px Jost,sans-serif}.rngr output{min-width:48px;text-align:right;font:700 18px Jost,sans-serif}
.pen{width:44px;height:44px;border-radius:50%;border:0;background:none;color:var(--mu);cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.pen.ok{background:var(--ac);color:#fff}
.ttl{display:flex;align-items:center;gap:6px;flex:1;min-width:0}.tin{letter-spacing:0;font:600 26px/1.1 Jost,sans-serif;height:52px;min-width:0;width:100%;flex:1}
.fl2{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;border-radius:18px;padding:12px 14px;border:1px solid var(--ln2)}.fl2 span{font:600 17px Jost,sans-serif}.fl2 small{display:block;font:500 15px "Times New Roman",serif;color:var(--mu)}
.dg{min-height:48px;border-radius:999px;border:1px solid var(--rec);background:none;color:var(--rec);font:700 16px Jost,sans-serif;cursor:pointer;padding:0 20px}.dg.sure{background:var(--rec);color:#fff}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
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
<div class="stage"><section class="sheet gl" role="dialog" aria-label="Dettagli della camera 2">
<div class="sht"><sc-if value="{{isView}}" hint-placeholder-val="{{ true }}"><div class="ttl"><h1>{{name}}</h1><button class="pen" aria-label="Cambia il nome della camera" title="Cambia il nome" onClick="{{startEdit}}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1-4L16.5 4.5a2 2 0 012.8 0l.2.2a2 2 0 010 2.8L8 19l-4 1z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7l3 3" stroke="currentColor" stroke-width="2"/></svg></button></div></sc-if><sc-if value="{{isEdit}}" hint-placeholder-val="{{ false }}"><div class="ttl"><label for="cn" style="position:absolute;left:-9999px">Nome della camera</label><input id="cn" class="inp tin" type="text" value="{{name}}" maxlength="40" onInput="{{inName}}"><button class="pen ok" aria-label="Salva il nome" title="Salva" onClick="{{saveName}}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></sc-if><button class="spx" aria-label="Chiudi" onClick="{{noop}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 4l10 10M14 4L4 14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>
<div class="pv2"><span class="num">2</span><span class="rc {{rcOn}}"><i></i>REC</span><button class="rb" onClick="{{toggleRec}}">{{recBtn}}</button></div>
<div class="stg"><div><b>64%</b><span>Batteria</span></div><div><b>2 h 10 min</b><span>Spazio per riprendere</span></div><div><b>Diretto · 88 ms</b><span>Collegamento</span></div><div><b>{{stato}}</b><span>Stato</span></div></div>
<p class="h3">Ripresa</p>
<div class="pl2" role="group" aria-label="Modo di ripresa"><button class="{{mV}}" aria-pressed="{{aV}}" onClick="{{setV}}">Video</button><button class="{{mT}}" aria-pressed="{{aT}}" onClick="{{setT}}">Time-lapse@COIN@</button></div>
<sc-if value="{{isT}}" hint-placeholder-val="{{ false }}"><div class="pl2" role="group" aria-label="Intervallo del time-lapse"><button class="{{i0}}" onClick="{{si0}}">1 s</button><button class="{{i1}}" onClick="{{si1}}">2 s</button><button class="{{i2}}" onClick="{{si2}}">5 s</button><button class="{{i3}}" onClick="{{si3}}">10 s</button><button class="{{i4}}" onClick="{{si4}}">30 s</button></div><p class="hint" style="margin:0;font-size:16px;color:var(--mu)">Una foto ogni intervallo. Le impostazioni del time-lapse restano ricordate per questa camera.</p></sc-if>
<div class="pl2" role="group" aria-label="Qualità"><button class="{{qS}}" aria-pressed="{{aqS}}" onClick="{{setQS}}">Standard</button><button class="{{qA}}" aria-pressed="{{aqA}}" onClick="{{setQA}}">Alta@COIN@</button></div>
<sc-if value="{{proNote}}" hint-placeholder-val="{{ false }}"><p class="pnote" role="status">Hai scelto funzioni Pro. Si salvano, ma restano bloccate finché non hai un pass a ore o il Pro mensile. <a href="#" style="color:var(--acl)">Vedi i pass</a></p></sc-if>
<div class="rngr"><span style="flex:1">Zoom</span><button class="pen" aria-label="Meno zoom" onClick="{{zMeno}}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button><output>{{zoomT}}</output><button class="pen" aria-label="Più zoom" onClick="{{zPiu}}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M12 5v14" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button></div>
<sc-if value="{{torOk}}" hint-placeholder-val="{{ true }}"><div class="fl2"><span>Torcia<small>Accende la luce della camera.</small></span><button class="sw {{sTor}}" role="switch" aria-checked="{{aTor}}" aria-label="Torcia" onClick="{{tTor}}" data-ciak-action="torcia" data-ciak-payload='{{pTor}}'></button></div></sc-if>
<sc-if value="{{wbOk}}" hint-placeholder-val="{{ true }}"><p class="hint" style="margin:6px 0 0">Bilanciamento del bianco</p><div class="pl2" role="group" aria-label="Bilanciamento del bianco"><button class="{{w0}}" aria-pressed="{{aw0}}" onClick="{{sw0}}" data-ciak-action="bianco" data-ciak-payload='{{pw0}}'>Auto</button><button class="{{w1}}" aria-pressed="{{aw1}}" onClick="{{sw1}}" data-ciak-action="bianco" data-ciak-payload='{{pw1}}'>Caldo</button><button class="{{w2}}" aria-pressed="{{aw2}}" onClick="{{sw2}}" data-ciak-action="bianco" data-ciak-payload='{{pw2}}'>Freddo</button></div></sc-if>
<p class="h3">Permessi e sicurezza</p>
<div class="fl2"><span>La camera può usare REC, STOP e foto<small>Spento: sulla camera non ci sono i pulsanti REC e foto. Il tuo STOP ferma sempre.</small></span><button class="sw {{sRec}}" role="switch" aria-checked="{{aRec}}" aria-label="La camera può usare REC, STOP e foto" onClick="{{tRec}}"></button></div>
<div class="fl2"><span>Postazione fissa<small>Se si blocca, riprende da sola a registrare in un nuovo file.</small></span><button class="sw {{sFix}}" role="switch" aria-checked="{{aFix}}" aria-label="Postazione fissa" onClick="{{tFix}}"></button></div>
<div class="fl2"><span>Standby<small>La camera risparmia batteria e resta collegata. Per riprendere, riattivala.</small></span><button class="sw {{sSb}}" role="switch" aria-checked="{{aSb}}" aria-label="Standby" onClick="{{tSb}}"></button></div>
<p class="h3">File di questa camera</p>
<div class="fl2"><span>3 clip · 1,2 GB<small>2 trasferite e verificate · 1 sulla camera</small></span><button class="btn s" onClick="{{noop}}">Vedi i file</button></div>
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:6px"><button class="dg {{sure}}" onClick="{{disc}}">{{discText}}</button><sc-if value="{{asking}}" hint-placeholder-val="{{ false }}"><button class="lk" onClick="{{cancel}}">Annulla</button></sc-if></div>
<sc-if value="{{gone}}" hint-placeholder-val="{{ false }}"><p class="pnote" role="status">Camera rimossa dalla sessione. Se rientra, ritrova il suo numero (Camera 2).</p></sc-if>
<p class="mock">Mockup: i valori (batteria, spazio, 88 ms) sono d’esempio.</p>
</section></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { tor: false, wb: 'auto', name: 'Camera 2', ed: false, rec: false, m: 'V', iv: 2, q: 'S', zoom: 10, perm: false, fix: false, sb: false, ask: false, gone: false, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const o = { cls: 'th-' + res, noop: () => {} };
o.name = s.name; o.isView = !s.ed; o.isEdit = s.ed; o.startEdit = () => st({ ed: true }); o.inName = (e) => this.setState({ name: e.target.value }); o.saveName = () => st({ ed: false, name: (s.name || '').trim() || 'Camera 2' });
o.rcOn = s.rec ? 'on' : ''; o.recBtn = s.rec ? 'STOP' : 'REC'; o.toggleRec = () => st({ rec: !s.rec }); o.stato = s.gone ? 'Scollegata' : s.rec ? (s.m === 'T' ? 'Time-lapse' : 'In ripresa') : 'Pronta';
o.mV = s.m === 'V' ? 'on' : ''; o.mT = s.m === 'T' ? 'on' : ''; o.aV = String(s.m === 'V'); o.aT = String(s.m === 'T'); o.setV = () => st({ m: 'V' }); o.setT = () => st({ m: 'T' }); o.isT = s.m === 'T';
for (let i = 0; i < 5; i++) { o['i' + i] = s.iv === i ? 'on' : ''; o['si' + i] = () => st({ iv: i }); }
o.qS = s.q === 'S' ? 'on' : ''; o.qA = s.q === 'A' ? 'on' : ''; o.aqS = String(s.q === 'S'); o.aqA = String(s.q === 'A'); o.setQS = () => st({ q: 'S' }); o.setQA = () => st({ q: 'A' });
o.proNote = s.m === 'T' || s.q === 'A';
const IDX = 2, TO = s.tor, WB = s.wb, TOK = true, WOK = true; o.torOk = TOK; o.wbOk = WOK; o.sTor = TO ? 'on' : ''; o.aTor = String(TO); o.tTor = () => st({ tor: !TO }); o.pTor = JSON.stringify({ id: IDX, on: !TO }); ['auto', 'caldo', 'freddo'].forEach((v, k) => { o['w' + k] = WB === v ? 'on' : ''; o['aw' + k] = String(WB === v); o['sw' + k] = () => st({ wb: v }); o['pw' + k] = JSON.stringify({ id: IDX, valore: v }); });
const ZMN = 5; o.zoom = s.zoom; o.zoomT = (s.zoom / 10).toFixed(1).replace('.', ',') + '×'; o.zMeno = () => st({ zoom: Math.max(ZMN, s.zoom - 5) }); o.zPiu = () => st({ zoom: Math.min(50, s.zoom + 5) }); o.zMenoPay = JSON.stringify({ valore: Math.max(ZMN, s.zoom - 5) / 10 }); o.zPiuPay = JSON.stringify({ valore: Math.min(50, s.zoom + 5) / 10 });
o.sRec = s.perm ? 'on' : ''; o.aRec = String(s.perm); o.tRec = () => st({ perm: !s.perm }); o.sSb = s.sb ? 'on' : ''; o.aSb = String(!!s.sb); o.tSb = () => st({ sb: !s.sb }); o.sFix = s.fix ? 'on' : ''; o.aFix = String(s.fix); o.tFix = () => st({ fix: !s.fix });
o.asking = s.ask; o.sure = s.ask ? 'sure' : ''; o.discText = s.ask ? 'Sì, rimuovi' : 'Rimuovi dalla sessione'; o.disc = () => { if (s.ask) st({ ask: false, gone: true }); else st({ ask: true }); }; o.cancel = () => st({ ask: false }); o.gone = s.gone;
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA.replace('@AL@',al).replace('@H@',str(H)).replace('@SP@',sp).replace('@SW@',str(sw)).replace('@SR@',sr).replace('@SPD@',str(spd)),'@W@':str(W),'@H@':str(H),'@THEME@':theme,'@COIN@':COIN}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1500,'flex-start','40px',640,'32px',28),('Wide',1180,688,'flex-start','24px',640,'32px',26),('iPad',820,1560,'flex-start','32px',640,'32px',26),('Telefono',390,1700,'flex-end','0',390,'32px 32px 0 0',20)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,al,sp,sw,sr,spd in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Dettagli-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Dettagli camera · {lay} · {thn.lower()}',W,H,th,al,sp,sw,sr,spd))
        if lay=='Wide': continue
        boards[fn]={"page":"dettagli","x":x,"y":row*(1700+120),"w":W,"h":H,"title":f'Dettagli camera · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
