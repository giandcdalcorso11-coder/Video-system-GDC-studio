# Pagina 2 dell'app: Accesso e registrazione. Tre layout x due temi, interattiva (schede, link/password, "link inviato").
# Uscita: ../../01-home/sorgenti/project/Accesso-*.dc.html, registrate nel canvas da gen9.py (pagina "accesso").
import os,json
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true" style="color:var(--tx)"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1.2"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg>'
EXTRA='''
.acc{padding:0 var(--px) 56px}
.hd{display:flex;align-items:center;justify-content:space-between;gap:12px;height:64px;margin:14px var(--hm) 0;padding:0 16px 0 22px;border-radius:999px}
.hd a.lg{display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 19px Jost,sans-serif;letter-spacing:.14em}.hd a.lg span{font-weight:500;color:var(--mu)}
.cols{display:flex;gap:32px;align-items:flex-start;justify-content:center;margin-top:var(--mt)}
.fc{width:100%;max-width:520px;border-radius:32px;padding:var(--cp);display:flex;flex-direction:column;gap:18px;flex:none}
.seg2{display:flex;padding:4px;border-radius:999px;gap:4px}.seg2 button{flex:1;min-height:44px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 17px Jost,sans-serif;cursor:pointer}.seg2 button.on{background:var(--ac);color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.35)}
.fc h1{font-size:var(--h1);line-height:1.08;letter-spacing:-.01em;font-weight:600}.fc .sub{font-size:19px;line-height:1.4}
.fld{display:flex;flex-direction:column;gap:8px}.fld label{font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}
.fc .inp{letter-spacing:0;font-size:18px;flex:none;width:100%;box-sizing:border-box}
.dv{display:flex;align-items:center;gap:14px;color:var(--mu);font:500 15px Jost,sans-serif}.dv::before,.dv::after{content:"";height:1px;flex:1;background:var(--ln2)}
.soc{display:flex;flex-direction:column;gap:10px}.soc .btn{width:100%;justify-content:center;gap:12px}.soc svg{flex:none}
.btn.w{width:100%}
.ck{display:flex;gap:12px;align-items:flex-start;font-size:17px;line-height:1.4;color:var(--mu);cursor:pointer}.ck input{width:24px;height:24px;margin:0;flex:none;accent-color:#2B5F9E}
.row2{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center}
.lk{background:none;border:0;padding:10px 0;color:var(--acl);font:600 16px Jost,sans-serif;cursor:pointer;min-height:44px;text-align:left}.lk:hover{text-decoration:underline}
.free{display:flex;flex-direction:column;gap:2px;padding-top:6px;border-top:1px solid var(--ln)}.free a{font:600 17px Jost,sans-serif;color:var(--tx);text-decoration:none;min-height:44px;display:flex;align-items:center}.free p{font-size:16px;color:var(--mu)}
.bn{display:flex;flex-direction:column;gap:14px;flex:1;min-width:0;max-width:520px;padding-top:6px}.bn h2{font-size:26px;line-height:1.15}
.pl{display:flex;flex-direction:column;gap:0;border-radius:28px;overflow:hidden}.pl>div{padding:18px 22px;display:grid;grid-template-columns:1fr auto;gap:2px 16px;align-items:baseline}.pl>div+div{border-top:1px solid var(--ln)}.pl b{font:600 19px Jost,sans-serif}.pl i{font:600 15px Jost,sans-serif;font-style:normal;color:var(--acl);white-space:nowrap}.pl span{grid-column:1/3;font-size:17px;line-height:1.4;color:var(--mu)}
.mr{grid-column:1/3;display:inline-flex;align-items:center;gap:8px;margin-top:4px}.chev{transition:transform .3s}.mr[aria-expanded=true] .chev{transform:rotate(180deg)}
.dr{grid-column:1/3;display:grid;grid-template-rows:0fr;transition:grid-template-rows .35s ease}.dr.op{grid-template-rows:1fr}.dr>.dri{overflow:hidden;min-height:0}
.dri h3{font-size:19px;margin:10px 0 8px}.dri ul{margin:0 0 12px;padding:0 0 0 22px;font-size:17px;line-height:1.5;color:var(--mu)}.dri li{margin:2px 0}.dri p{font-size:16px;line-height:1.45;color:var(--mu)}.dri b{color:var(--tx);font-family:Jost,sans-serif}
@media (prefers-reduced-motion:reduce){.dr,.chev{transition:none}}
.bn small{font-size:15px;color:var(--mu)}
.sent{display:flex;flex-direction:column;gap:16px}.sent .big{font:600 20px Jost,sans-serif;word-break:break-word}
.mk{display:flex;gap:6px;flex-direction:column;width:44px}.mk i{display:block;height:6px;border-radius:2px;background:var(--acl)}.mk i+i{background:var(--tx)}
.tl{margin:0}
'''
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help):
    right='''<div class="bn"><h2>Con o senza account</h2><div class="pl gl">
<div><b>Senza account</b><i>Gratis</i><span>Regia e camere funzionano subito. I file restano sul tuo dispositivo, nessun cloud.</span></div>
<div><b>Con un account</b><i>Gratis e Pro</i><span>Profili e preset salvati, cronologia delle sessioni e funzioni Pro.</span>
<button class="lk mr" aria-expanded="{{expanded}}" aria-controls="pro" onClick="{{toggleMore}}">{{moreText}}<svg class="chev" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<div class="dr {{openCls}}" id="pro"><div class="dri"><h3>Le funzioni Pro</h3><ul><li>Più camere nella stessa sessione</li><li>Qualità di registrazione alta</li><li>Slow-mo e time-lapse</li><li>Copia online per 7 giorni (in arrivo)</li></ul><p><b>Pro</b> 9–12 € al mese. <b>Pass a ore</b> da 4,99 €, senza account: il primo è gratis.</p></div></div>
</div>
</div><small>Prezzi indicativi, ancora da definire.</small></div>'''
    gsvg='<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 12h8" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
    asvg='<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6.5c1.5-1.8 4-1.6 5 .1-2 1-2.6 3.8-.6 5.4-.5 2.4-2.2 5.5-4.4 5.5-1 0-1.4-.6-2.4-.6s-1.4.6-2.4.6c-2.2 0-4.6-3.4-4.6-6.7 0-3 2-4.6 4-4.6 1.2 0 2 .7 2.7.7.4 0 .9-.4 1.7-.4z" fill="currentColor"/></svg>'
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
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--mt:@MT@px;--cp:@CP@px;--h1:@H1@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl"><a class="lg" href="#">@LOGO@CIAK <span>STUFF</span></a><div style="display:flex;align-items:center;gap:12px">@HELP@<button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>
<main class="acc"><div class="cols" style="flex-direction:@DIR@">
<section class="fc gl" aria-label="Accesso e registrazione">
<div class="seg2 gl" role="group" aria-label="Accedi o crea un account"><button class="{{onIn}}" onClick="{{goIn}}">Accedi</button><button class="{{onReg}}" onClick="{{goReg}}">Crea account</button></div>
<h1>{{title}}</h1>
<p class="sub mut">{{sub}}</p>
<sc-if value="{{isForm}}" hint-placeholder-val="{{ true }}">
<div class="soc"><button class="btn s">@G@Continua con Google</button><button class="btn s">@A@Continua con Apple</button></div>
<div class="dv">oppure con l’email</div>
<div class="fld"><label for="em">Email</label><input id="em" class="inp" type="email" autocomplete="email" placeholder="nome@esempio.it"></div>
<sc-if value="{{isPwd}}" hint-placeholder-val="{{ false }}"><div class="fld"><label for="pw">Password</label><input id="pw" class="inp" type="password" autocomplete="current-password" placeholder="Almeno 8 caratteri"></div></sc-if>
<sc-if value="{{isReg}}" hint-placeholder-val="{{ false }}"><label class="ck" for="cons"><input id="cons" type="checkbox"><span>Ho letto la privacy e i termini. Raccogliamo solo conteggi ed eventi tecnici, mai il contenuto dei video.</span></label></sc-if>
<button class="btn p w" onClick="{{send}}">{{cta}}</button>
<div class="row2"><button class="lk" onClick="{{swap}}">{{swapText}}</button><sc-if value="{{showForgot}}" hint-placeholder-val="{{ false }}"><button class="lk">Password dimenticata?</button></sc-if></div>
</sc-if>
<sc-if value="{{isSent}}" hint-placeholder-val="{{ false }}"><div class="sent"><div class="mk" aria-hidden="true"><i></i><i></i></div><p class="big">Abbiamo mandato un link a nome@esempio.it</p><p class="mut" style="font-size:18px">Aprilo da questo dispositivo. Vale 15 minuti. Se non lo trovi, guarda anche tra la posta indesiderata.</p><div class="row2"><button class="btn s">Reinvia tra 30 s</button><button class="lk" onClick="{{back}}">Cambia email</button></div></div></sc-if>
<div class="free"><a href="#">Continua senza account →</a><p>Regia e camere funzionano subito. Un account serve per i profili salvati e per Pro.</p></div>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { tab: 'in', pwd: false, sent: false, open: false, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, reg = s.tab === 'reg';
return {
cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => this.setState({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }),
onIn: reg ? '' : 'on', onReg: reg ? 'on' : '',
goIn: () => this.setState({ tab: 'in', sent: false }), goReg: () => this.setState({ tab: 'reg', sent: false }),
title: s.sent ? 'Controlla la posta' : reg ? 'Crea il tuo account' : 'Accedi',
sub: s.sent ? 'Manca un solo passo.' : reg ? 'Serve per i profili salvati e per Pro. Per girare non serve.' : 'Ritrovi i tuoi profili e le tue sessioni.',
isForm: !s.sent, isSent: s.sent, isPwd: s.pwd, isReg: reg, showForgot: s.pwd && !reg,
cta: s.pwd ? (reg ? 'Crea account' : 'Accedi') : 'Mandami il link',
swapText: s.pwd ? 'Preferisco il link via email' : 'Preferisco usare una password',
swap: () => this.setState({ pwd: !s.pwd }),
send: () => this.setState({ sent: !s.pwd }),
back: () => this.setState({ sent: false }),
openCls: s.open ? 'op' : '', expanded: s.open ? 'true' : 'false', moreText: s.open ? 'Nascondi' : 'Cosa include Pro', toggleMore: () => this.setState({ open: !s.open })
};
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@LOGO@':LOGO,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@G@':gsvg,'@A@':asvg,'@THEME@':theme}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,980,48,24,72,36,52,True,True),('iPad',820,1280,32,20,56,32,46,False,True),('Telefono',390,1640,16,14,28,24,34,False,False)]
boards={}
x=0
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_ in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Accesso-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Accesso · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_))
        boards[fn]={"page":"accesso","x":x,"y":row*(1640+120),"w":W,"h":H,"title":f'Accesso e registrazione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
