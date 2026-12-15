# Pagina 14 dell'app: Le mie sessioni (storico completo dell'account gratuito; il pannello "Il tuo spazio" della Home mostra solo le ultime 4).
# Uscita: ../../01-home/sorgenti/project/Sessioni-*.dc.html, registrate nel canvas da gen9.py (pagina "sessioni").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.msc{padding:18px var(--px) 60px;display:flex;flex-direction:column;gap:16px;max-width:980px;width:100%%;box-sizing:border-box;margin:0 auto}
.msc h1{font-size:var(--h1);font-weight:600;line-height:1.1;margin:0}.msc .sub{margin:0}
.mflt{display:flex;gap:10px;flex-wrap:wrap;align-items:center}.mflt .inp{max-width:420px;flex:1 1 240px}
.mchs{display:flex;padding:4px;border-radius:999px;gap:4px;flex-wrap:wrap}.mchs button{min-height:44px;padding:0 16px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 16px Jost,sans-serif;cursor:pointer}.mchs button.on{background:var(--ac);color:#fff}
.mcnt{font:600 16px Jost,sans-serif;color:var(--mu)}
.mmo{font:600 14px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mu);margin:8px 4px 0}
.msr{border-radius:24px;padding:4px}
.msh{display:flex;align-items:center;gap:12px;width:100%%;min-height:72px;padding:10px 14px;border:0;background:none;color:var(--tx);cursor:pointer;text-align:left;border-radius:20px}.msh:focus-visible{outline:2px solid var(--acl)}
.mst{display:flex;flex-direction:column;gap:2px;flex:1;min-width:0}.mst b{font:600 20px Jost,sans-serif}.mst span{font-size:16px;color:var(--mu)}
.mch{font:600 14px Jost,sans-serif;padding:6px 12px;border-radius:999px;border:1px solid var(--ln2);white-space:nowrap}.mch.ok{border-color:var(--ok);color:var(--ok)}.mch.wr{border-color:var(--rec);color:var(--rec)}.mch.lv{background:var(--rec);border-color:transparent;color:#fff}
.mcv{flex:none;transition:transform .2s;color:var(--mu)}.mcv.up{transform:rotate(180deg)}
@media (prefers-reduced-motion:reduce){.mcv{transition:none}}
.mdt{padding:2px 14px 14px;display:flex;flex-direction:column;gap:10px}
.mdl{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:0}.mdl div{border-radius:14px;padding:8px 12px;border:1px solid var(--ln2);display:flex;flex-direction:column}.mdl dt{font:600 13px Jost,sans-serif;color:var(--mu);letter-spacing:.06em;text-transform:uppercase}.mdl dd{margin:0;font:600 18px Jost,sans-serif}
.mact{display:flex;gap:8px;flex-wrap:wrap}.mact .btn{min-height:48px;padding:0 20px;font-size:16px}
.mcf{border:1px solid var(--rec);border-radius:16px;padding:10px 14px;display:flex;flex-direction:column;gap:8px;font-size:17px}
.mem{border-radius:24px;padding:28px 20px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.mnote{font-size:16px;color:var(--mu);margin:0}.mlive{border-radius:24px;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;border:1px solid var(--rec)}.mlive b{font:600 20px Jost,sans-serif;display:block}.mlive span{font-size:16px;color:var(--mu)}
.hd0{display:none!important}.msg{font:600 16px Jost,sans-serif;min-height:24px;color:var(--mu)}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
'''.replace('%%','%')
# giorno, titolo, quando, camere, durata, clip, stato (ok/wr/lv), codice

DATA=[
 dict(g='Dicembre 2026',t='Sessione del 9 dicembre',w='Oggi · dalle 17:58',m='4 camere',dur='1 h 05',clip='5',cs='lv',stt='In corso',code='7F3K-92QD',seg='3'),
 dict(g='',t='Intervista in cantina',w='Ieri · 18:20',m='3 camere',dur='41 min',clip='4',cs='ok',stt='Tutto trasferito',code='3KQ8-W4MD',seg='1'),
 dict(g='',t='Sessione del 5 dicembre',w='Sab 5 dicembre · 15:05',m='2 camere',dur='1 h 05',clip='2',cs='wr',stt='1 clip sulla camera',code='R9TX-62HB',seg='0'),
 dict(g='',t='Sessione del 4 dicembre',w='Ven 4 dicembre · 10:40',m='4 camere',dur='28 min',clip='4',cs='ok',stt='Tutto trasferito',code='5HDN-7XPA',seg='2'),
 dict(g='',t='Sessione del 3 dicembre',w='Gio 3 dicembre · 21:10',m='1 camera',dur='12 min',clip='1',cs='ok',stt='Tutto trasferito',code='K2WM-84CY',seg='0'),
 dict(g='Novembre 2026',t='Sessione del 28 novembre',w='Sab 28 novembre · 16:30',m='3 camere',dur='54 min',clip='6',cs='ok',stt='Tutto trasferito',code='W6ZC-31PE',seg='4'),
 dict(g='',t='Sessione del 24 novembre',w='Mar 24 novembre · 09:15',m='2 camere',dur='20 min',clip='2',cs='ok',stt='Tutto trasferito',code='H8NB-47TL',seg='0'),
]
CV='<svg class="mcv {{r.v}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ROWS='''<sc-for list="{{items}}" as="r"><sc-if value="{{r.gh}}" hint-placeholder-val="{{ false }}"><p class="mmo">{{r.g}}</p></sc-if><article class="msr gl" data-ciak-sessione="{{r.id}}"><button class="msh" aria-expanded="{{r.x}}" aria-controls="det{{r.id}}" onClick="{{r.tg}}"><span class="mst"><b>{{r.t}}</b><span>{{r.w}} · {{r.m}}</span></span><span class="mch {{r.cs}}">{{r.stt}}</span>'''+CV+'''</button>
<sc-if value="{{r.open}}" hint-placeholder-val="{{ false }}"><div id="det{{r.id}}" class="mdt"><dl class="mdl"><div><dt>Codice</dt><dd>{{r.code}}</dd></div><div><dt>Durata</dt><dd>{{r.dur}}</dd></div><div><dt>Clip</dt><dd>{{r.clip}}</dd></div><div><dt>Punti segnati</dt><dd>{{r.seg}}</dd></div></dl>
<sc-if value="{{r.note}}" hint-placeholder-val="{{ false }}"><p class="mnote">{{r.note}}</p></sc-if>
<div class="mact"><sc-if value="{{r.live}}" hint-placeholder-val="{{ false }}"><button class="btn p" onClick="{{r.go}}">Torna alla regia</button></sc-if><sc-if value="{{r.wr}}" hint-placeholder-val="{{ false }}"><button class="btn p" onClick="{{r.go}}">Scarica i file mancanti</button></sc-if><sc-if value="{{r.ok}}" hint-placeholder-val="{{ false }}"><button class="btn s" onClick="{{r.go}}">Apri la cartella</button></sc-if><sc-if value="{{r.past}}" hint-placeholder-val="{{ false }}"><button class="btn s" onClick="{{r.same}}">Nuova sessione così</button><button class="btn s" onClick="{{r.pr}}">Salva come preset</button><button class="btn s" style="color:var(--rec)" onClick="{{r.ask}}">Elimina dallo storico</button></sc-if></div>
<sc-if value="{{r.asking}}" hint-placeholder-val="{{ false }}"><div class="mcf" role="alert"><span><strong>Eliminare questa sessione dallo storico?</strong> I file già sulla tua regia non vengono toccati.</span><div class="mact"><button class="btn p" onClick="{{r.yes}}">Sì, elimina</button><button class="btn s" onClick="{{r.no}}">Annulla</button></div></div></sc-if></div></sc-if></article></sc-for>'''

def build(name,W,H,theme,px,hm,h1):
    rows=ROWS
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
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--h1:@H1@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px"><button class="pfb gl" data-ciak-action="profilo" aria-label="Il tuo profilo" title="Il tuo profilo"><span class="pin" data-ciak-bind="account-iniziale"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-6 7.5-6s6.5 2 7.5 6"/></svg></span></button></div></header>
<main class="msc">
<div><h1>Le mie sessioni</h1><p class="sub mut">Tutte le sessioni fatte con il tuo account. Nella Home vedi solo le ultime quattro.</p></div>
<div class="mflt"><label for="q" style="position:absolute;left:-9999px">Cerca per nome o codice</label><input id="q" class="inp" type="search" placeholder="Cerca per nome o codice" value="{{q}}" onInput="{{inQ}}"><div class="mchs gl" role="group" aria-label="Filtro"><button class="{{fAll}}" aria-pressed="{{afAll}}" onClick="{{setAll}}">Tutte</button><button class="{{fPend}}" aria-pressed="{{afPend}}" onClick="{{setPend}}">Da scaricare</button></div></div>
<p class="mcnt" role="status">{{count}}</p>
<div class="mem gl {{emCls}}"><b style="font:600 22px Jost,sans-serif">{{emTitle}}</b><span class="mut">{{emText}}</span><button class="btn p" onClick="{{noop}}">Nuova sessione</button></div>
@ROWS@
<p class="msg" role="status">{{msg}}</p>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleEmpty}}">{{emptyText}}</button></p>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { q: '', f: 'all', open: -1, ask: -1, gone: [], msg: '', empty: false, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const D = (this.hostD && this.hostD()) || @DJSON@; const EMP = s.empty || !D.length;
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.q = s.q; o.inQ = (e) => this.setState({ q: e.target.value, open: -1, ask: -1 });
o.fAll = s.f === 'all' ? 'on' : ''; o.fPend = s.f === 'pend' ? 'on' : ''; o.afAll = String(s.f === 'all'); o.afPend = String(s.f === 'pend');
o.setAll = () => st({ f: 'all', open: -1, ask: -1 }); o.setPend = () => st({ f: 'pend', open: -1, ask: -1 });
const qq = s.q.trim().toLowerCase(); const items = []; let lastG = '';
D.forEach((d, i) => { if (EMP || s.gone.indexOf(d.id) >= 0 || (qq && (d.t + ' ' + d.code).toLowerCase().indexOf(qq) < 0) || (s.f === 'pend' && d.cs !== 'wr')) return;
 const gh = !!d.g && d.g !== lastG; if (d.g) lastG = d.g; const op = s.open === d.id;
 items.push({ id: d.id, gh, g: d.g, t: d.t, w: d.w, m: d.m, cs: d.cs, stt: d.stt, code: d.code, dur: d.dur, clip: d.clip, seg: d.seg, x: String(op), v: op ? 'up' : '', open: op, live: d.cs === 'lv', wr: d.cs === 'wr', ok: d.cs === 'ok', past: d.cs !== 'lv', asking: s.ask === d.id,
  note: d.cs === 'lv' ? 'La sessione è ancora aperta: i file e le altre azioni arrivano dopo la fine.' : d.cs === 'wr' ? 'Alcune clip sono ancora sulle camere. Per scaricarle riapri una sessione con gli stessi dispositivi, accesi e vicini, e usa File e trasferimenti.' : '',
  tg: () => st({ open: op ? -1 : d.id, ask: -1, msg: '' }), go: () => {}, same: () => {}, ask: () => st({ ask: d.id }), no: () => st({ ask: -1 }),
  yes: () => st({ gone: s.gone.concat([d.id]), open: -1, ask: -1, msg: 'Sessione tolta dallo storico. I file sulla regia sono rimasti dove sono.' }), pr: () => st({ msg: 'Preset creato da «' + d.t + '». Lo trovi in Il tuo spazio, nella Home.' }), pa: JSON.stringify({ id: d.id }) }); });
o.items = items; const shown = items.length;
o.count = EMP ? '' : shown === 1 ? '1 sessione' : shown + ' sessioni';
const none = shown === 0; o.emCls = none ? '' : 'hd0';
o.emTitle = EMP ? 'Non hai ancora sessioni' : s.f === 'pend' && !qq ? 'Niente da scaricare' : 'Nessun risultato';
o.emText = EMP ? 'Quando fai una sessione con il tuo account, la trovi qui.' : s.f === 'pend' && !qq ? 'Tutte le clip delle tue sessioni sono arrivate alla regia.' : 'Prova con un altro nome o un altro codice.';
o.msg = s.msg; o.emptyText = s.empty ? 'Esempio: con le sessioni' : 'Esempio: nessuna sessione'; o.toggleEmpty = () => st({ empty: !s.empty, open: -1, ask: -1, msg: '' });
return o;
}
}
</script>
</body>
</html>
'''
    dj=json.dumps([dict(d,id=i+1) for i,d in enumerate(DATA)],ensure_ascii=False)
    # intestazioni dei mesi: g0 e g5
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@ROWS@':rows,'@DJSON@':dj}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1100,48,24,40),('Wide',1180,688,36,22,38),('iPad',820,1200,24,20,34),('Telefono',390,1500,16,14,28)]
boards={}
for th,row_ in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,h1 in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Sessioni-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Le mie sessioni · {lay} · {thn.lower()}',W,H,th,px,hm,h1))
        if lay=='Wide': continue
        boards[fn]={"page":"sessioni","x":x,"y":row_*(1500+120),"w":W,"h":H,"title":f'Le mie sessioni · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
