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
 ('Dicembre 2026','Sessione del 9 dicembre','Oggi · dalle 17:58','4 camere · 1 h 05','5 clip','lv','In corso','7F3K-92QD'),
 ('','Intervista in cantina','Ieri · 18:20','3 camere · 41 min','4 clip','ok','Tutto trasferito','3KQ8-W4MD'),
 ('','Sessione del 5 dicembre','Sab 5 dicembre · 15:05','2 camere · 1 h 05','2 clip','wr','1 clip sulla camera','R9TX-62HB'),
 ('','Sessione del 4 dicembre','Ven 4 dicembre · 10:40','4 camere · 28 min','4 clip','ok','Tutto trasferito','5HDN-7XPA'),
 ('','Sessione del 3 dicembre','Gio 3 dicembre · 21:10','1 camera · 12 min','1 clip','ok','Tutto trasferito','K2WM-84CY'),
 ('Novembre 2026','Sessione del 28 novembre','Sab 28 novembre · 16:30','3 camere · 54 min','6 clip','ok','Tutto trasferito','W6ZC-31PE'),
 ('','Sessione del 24 novembre','Mar 24 novembre · 09:15','2 camere · 20 min','2 clip','ok','Tutto trasferito','H8NB-47TL'),
]
CV='<svg class="mcv {{v@I@}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def row(i):
    g,t,w,m,cl,cs,stt,code=DATA[i]
    hdr='<p class="mmo {{g@I@}}">%s</p>'%g if g else ''
    live=cs=='lv'
    acts=('<button class="btn p" onClick="{{noop}}">Torna alla regia</button>' if live else
          ('<button class="btn p" onClick="{{noop}}">Scarica i file mancanti</button>' if cs=='wr' else '<button class="btn s" onClick="{{noop}}">Apri la cartella</button>')
          +'<button class="btn s" onClick="{{pr@I@}}">Salva come preset</button><button class="btn s" style="color:var(--rec)" onClick="{{ask@I@}}">Elimina dallo storico</button>')
    if cs=='wr': acts+= ''
    extra=('<dl class="mdl"><div><dt>Codice</dt><dd>%s</dd></div><div><dt>Durata</dt><dd>%s</dd></div><div><dt>Clip</dt><dd>%s</dd></div><div><dt>Punti segnati</dt><dd>%d</dd></div></dl>'%(code,m.split(' · ')[1],cl,(i*2)%5))
    note={'lv':'La sessione è ancora aperta: i file e le altre azioni arrivano dopo la fine.','wr':'Una clip è ancora sulla camera. Tieni la camera accesa e scaricala dalla pagina File e trasferimenti.'}.get(cs,'')
    s=(hdr+'<article class="msr gl {{h@I@}}"><button class="msh" aria-expanded="{{x@I@}}" aria-controls="det@I@" onClick="{{tg@I@}}"><span class="mst"><b>%s</b><span>%s · %s</span></span><span class="mch %s">%s</span>'%(t,w,m,cs,stt)+CV
       +'</button><div id="det@I@" class="mdt {{d@I@}}">'+extra+('<p class="mnote">%s</p>'%note if note else '')+'<div class="mact">'+acts+'</div><div class="mcf {{cf@I@}}" role="alert"><span><strong>Eliminare questa sessione dallo storico?</strong> I file già sulla tua regia non vengono toccati.</span><div class="mact"><button class="btn p" onClick="{{yes@I@}}">Sì, elimina</button><button class="btn s" onClick="{{no@I@}}">Annulla</button></div></div></div></article>')
    return s.replace('@I@',str(i))
def build(name,W,H,theme,px,hm,h1):
    rows=''.join(row(i) for i in range(len(DATA)))
    live=DATA[0]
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
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px"><button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>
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
const D = @DJSON@;
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.q = s.q; o.inQ = (e) => this.setState({ q: e.target.value, open: -1, ask: -1 });
o.fAll = s.f === 'all' ? 'on' : ''; o.fPend = s.f === 'pend' ? 'on' : ''; o.afAll = String(s.f === 'all'); o.afPend = String(s.f === 'pend');
o.setAll = () => st({ f: 'all', open: -1, ask: -1 }); o.setPend = () => st({ f: 'pend', open: -1, ask: -1 });
const qq = s.q.trim().toLowerCase(); let shown = 0; const vis = [];
D.forEach((d, i) => { const hid = s.empty || s.gone.indexOf(i) >= 0 || (qq && (d.t + ' ' + d.c).toLowerCase().indexOf(qq) < 0) || (s.f === 'pend' && d.k !== 'wr'); vis.push(!hid); if (!hid) shown++;
 o['h' + i] = hid ? 'hd0' : ''; o['x' + i] = String(s.open === i); o['v' + i] = s.open === i ? 'up' : ''; o['d' + i] = s.open === i ? '' : 'hd0'; o['cf' + i] = s.ask === i ? '' : 'hd0';
 o['tg' + i] = () => st({ open: s.open === i ? -1 : i, ask: -1, msg: '' }); o['ask' + i] = () => st({ ask: i });
 o['yes' + i] = () => st({ gone: s.gone.concat([i]), open: -1, ask: -1, msg: 'Sessione tolta dallo storico. I file sulla regia sono rimasti dove sono.' }); o['no' + i] = () => st({ ask: -1 });
 o['pr' + i] = () => st({ msg: 'Preset creato da «' + d.t + '». Lo trovi in Il tuo spazio, nella Home.' }); });
o.g0 = vis.slice(0, 5).some(Boolean) ? '' : 'hd0'; o.g5 = vis.slice(5).some(Boolean) ? '' : 'hd0';
o.count = s.empty ? '' : shown === 1 ? '1 sessione' : shown + ' sessioni';
const none = shown === 0; o.emCls = none ? '' : 'hd0';
o.emTitle = s.empty ? 'Non hai ancora sessioni' : s.f === 'pend' && !qq ? 'Niente da scaricare' : 'Nessun risultato';
o.emText = s.empty ? 'Quando fai una sessione con il tuo account, la trovi qui.' : s.f === 'pend' && !qq ? 'Tutte le clip delle tue sessioni sono arrivate alla regia.' : 'Prova con un altro nome o un altro codice.';
o.msg = s.msg; o.emptyText = s.empty ? 'Esempio: con le sessioni' : 'Esempio: nessuna sessione'; o.toggleEmpty = () => st({ empty: !s.empty, open: -1, ask: -1, msg: '' });
return o;
}
}
</script>
</body>
</html>
'''
    dj=json.dumps([{'t':d[1],'c':d[7],'k':d[5]} for d in DATA],ensure_ascii=False)
    # intestazioni dei mesi: g0 e g5
    rows=rows.replace('{{g0}}','{{g0}}')
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@ROWS@':rows,'@DJSON@':dj}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1100,48,24,40),('iPad',820,1200,24,20,34),('Telefono',390,1500,16,14,28)]
boards={}
for th,row_ in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,h1 in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Sessioni-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Le mie sessioni · {lay} · {thn.lower()}',W,H,th,px,hm,h1))
        boards[fn]={"page":"sessioni","x":x,"y":row_*(1500+120),"w":W,"h":H,"title":f'Le mie sessioni · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
