# Pagina 2 dell'app: Accesso e registrazione. Tre layout x due temi, interattiva (schede, link/password, "link inviato").
# Uscita: ../../01-home/sorgenti/project/Accesso-*.dc.html, registrate nel canvas da gen9.py (pagina "accesso").
import os,json,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from backbtn import BACK_HTML,BACK_CSS
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true" style="color:var(--tx)"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1.2"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg>'
EXTRA=BACK_CSS+'''
.acc{padding:0 var(--px) 56px}
.hd{display:flex;align-items:center;justify-content:space-between;gap:12px;height:64px;margin:14px var(--hm) 0;padding:0 16px 0 22px;border-radius:999px}
.hd a.lg{display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 19px Jost,sans-serif;letter-spacing:.14em}.hd a.lg span{font-weight:500;color:var(--mu)}
.cols{display:flex;gap:32px;align-items:flex-start;justify-content:center;margin-top:var(--mt)}
.fc{width:100%;max-width:var(--fcw);border-radius:32px;padding:var(--cp);display:flex;flex-direction:column;gap:18px;flex:none}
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
.gp{display:flex;flex-direction:column;gap:8px}.gh{display:flex;align-items:center;justify-content:space-between;gap:10px}.gh b{font:700 15px Jost,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mu)}
.tg{font:700 13px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:5px 12px;border:1px solid var(--ln2)}.tg.ok{color:var(--ok)}.tg.pro{color:var(--acl)}.tg.coin{padding:4px 8px;display:inline-flex;align-items:center}
.pl strong{color:var(--tx);font-weight:700}.pl>div{grid-template-columns:minmax(0,1fr)}.pl span,.pl .mr,.pl .dr{grid-column:auto}
.soon{display:inline-block;font:700 12px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--acl);border:1px solid var(--ln2);border-radius:999px;padding:2px 9px;margin-left:6px;white-space:nowrap}
.bn small{font-size:15px;color:var(--mu)}
.sent{display:flex;flex-direction:column;gap:16px}.sent .big{font:600 20px Jost,sans-serif;word-break:break-word}
.mk{display:flex;gap:6px;flex-direction:column;width:44px}.mk i{display:block;height:6px;border-radius:2px;background:var(--acl)}.mk i+i{background:var(--tx)}
.th-dark{--ok:#8FD0A5}.th-light{--ok:#2F6B45}
.cinv{display:flex;flex-direction:column;border-top:1px solid var(--ln);padding-top:2px}
.cr2{display:flex;gap:10px;align-items:stretch}.cr2 .inp{flex:1!important;width:auto!important;text-transform:uppercase;letter-spacing:.08em!important}.cr2 .btn{flex:none;padding:0 20px}
.cm{font:600 17px Jost,sans-serif;margin:12px 0 0}.cm.ok{color:var(--ok)}.cm.er{color:var(--rec)}.cm.wr{color:var(--tx)}
.cs2{font-size:16px;line-height:1.45;color:var(--mu);margin:4px 0 0}.mock{font:500 13px Jost,sans-serif;letter-spacing:.04em;color:var(--mu);opacity:.8;margin:12px 0 0;border:1px dashed var(--ln2);border-radius:12px;padding:8px 10px}
.ov{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;padding:40px 48px}.ov .fc{max-width:none;gap:10px}.ov h2{font-size:22px}
.tl{margin:0}
.hd2{display:grid;grid-template-columns:1fr auto 1fr;height:60px;padding:0 8px;gap:8px}.hd2 .bk{justify-self:start}
.hd2 .lgc{justify-self:center;display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 20px Jost,sans-serif;letter-spacing:.14em;white-space:nowrap}.hd2 .lgc span{font-weight:500;font-size:1em;color:var(--mu)}
.hd2 .hlp{justify-self:end;width:44px;height:44px;border:1.5px solid var(--acl);border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 21px Jost,sans-serif;color:var(--tx);text-decoration:none;background:none}.hd2 .hlp:hover{background:color-mix(in srgb,var(--acl) 16%,transparent)}
@media (prefers-reduced-motion:no-preference){.hd2 .lgc{opacity:0;animation:lgin .9s ease 1.5s forwards}}@keyframes lgin{to{opacity:1}}
.h2l .cols{align-items:flex-start}.h2l .fc,.h2l .bnc{min-height:var(--mh)}.h2l .bnc{border-radius:32px;padding:var(--cp);gap:14px;max-width:none;flex:1;min-width:0;display:flex;flex-direction:column}.h2l .bnc h2{margin:0}.h2l .bnc .pl{border-radius:0;overflow:visible}.h2l .bnc .pl>div{padding:12px 0}
.wd .cols{gap:36px}.wd .fc{gap:16px}.wd .fc .sub{font-size:20px}.wd .btn{min-height:56px;font-size:18px}.wd .bn h2{font-size:30px}.wd .pl b{font-size:20px}.wd .pl span{font-size:18px}
.cm.er[role=alert]{margin:0}
'''
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520,hd2=False,wd=False,mh=0):
    right='''<div class="bn"><h2>Cosa ottieni</h2>
<div class="gp"><div class="gh"><b>Gratis</b><span class="tg ok">Sempre</span></div><div class="pl gl">
<div><b>Senza account</b><span>Regia e camere funzionano subito. I file restano sul tuo dispositivo.</span></div>
<div><b>Con un account</b><span>Tutto questo, più i <strong>preset salvati</strong> e lo <strong>storico delle sessioni</strong>.</span></div>
</div></div>
<div class="gp"><div class="gh"><b>Funzioni Pro</b><span class="tg pro coin" role="img" aria-label="A pagamento" title="A pagamento"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="13" font-weight="700" fill="currentColor">€</text></svg></span></div><div class="pl gl">
<div><b>Pro mensile</b><span>9–12 € al mese. Serve un account.</span></div>
<div><b>Pass a ore</b><span>Pagamento singolo, da 4,99 €: il primo è gratis. Anche senza account. Acquistabile in ogni momento.</span></div>
<div><button class="lk mr" aria-expanded="{{expanded}}" aria-controls="pro" data-ciak-action="cosa-include-pro" data-ciak-locale onClick="{{toggleMore}}">{{moreText}}<svg class="chev" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<div class="dr {{openCls}}" id="pro"><div class="dri"><h3>Le funzioni Pro</h3><ul><li>Più di 4 camere nella stessa sessione</li><li>Qualità di registrazione alta fino a 4K</li><li>Modalità rallentatore 2× (in sviluppo), time-lapse e scatto perpetuo utilizzabili</li><li data-soon="cloud">Cloud online per 7 giorni di tutti i tuoi video <span class="soon">in arrivo</span></li></ul></div></div>
</div></div></div>
<small>Prezzi indicativi, ancora da definire.</small></div>'''
    gsvg='<svg width="22" height="22" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'
    asvg='<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>'
    HDR1='<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px">@HELP@<button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>'
    HDR2='<header class="hd gl hd2">@BACK@<a class="lgc" href="#" data-ciak-action="home" aria-label="Ciak Stuff">'+LOGO+'<span class="j">CIAK <span>STUFF</span></span></a><a class="hlp" href="#" aria-label="Aiuto" title="Aiuto" data-ciak-action="aiuto">?</a></header>'
    if hd2: right=right.replace('<div class="bn">','<aside class="bn bnc gl">',1).replace('<small>Prezzi indicativi, ancora da definire.</small></div>','<small>Prezzi indicativi, ancora da definire.</small></aside>').replace(' class="pl gl"',' class="pl"')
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
<div class="r {{cls}}@WD@" style="width:@W@px;min-height:@H@px;--px:@PX@px;--hm:@HM@px;--mt:@MT@px;--cp:@CP@px;--h1:@H1@px;--fcw:@FCW@px;--mh:@MH@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
@HEADER@
<main class="acc"><div class="cols" style="flex-direction:@DIR@">
<section class="fc gl" aria-label="Accesso e registrazione">
<div class="seg2 gl" role="group" aria-label="Accedi o crea un account"><button class="{{onIn}}" data-ciak-action="scheda" data-ciak-payload='{"scheda":"accedi"}' data-ciak-locale onClick="{{goIn}}">Accedi</button><button class="{{onReg}}" data-ciak-action="scheda" data-ciak-payload='{"scheda":"crea"}' data-ciak-locale onClick="{{goReg}}">Crea account</button></div>
<h1>{{title}}</h1>
<p class="sub mut">{{sub}}</p>
<sc-if value="{{isForm}}" hint-placeholder-val="{{ true }}">
<div class="fld"><label for="em">Email</label><input id="em" class="inp" type="email" autocomplete="email" placeholder="nome@esempio.it" value="{{email}}" onInput="{{inEmail}}" data-ciak-bind="email"></div>
<sc-if value="{{isPwd}}" hint-placeholder-val="{{ false }}"><div class="fld"><label for="pw">Password</label><input id="pw" class="inp" type="password" autocomplete="current-password" placeholder="Almeno 8 caratteri" value="{{pw}}" onInput="{{inPw}}"></div></sc-if>

<sc-if value="{{hasErr}}" hint-placeholder-val="{{ false }}"><p class="cm er" role="alert" data-ciak-bind="errore">{{errTxt}}</p></sc-if>
<button class="btn p w" data-ciak-action="{{ctaAct}}" data-ciak-payload="{{ctaPay}}" onClick="{{send}}">{{cta}}</button>
<button class="btn s w" data-ciak-action="manda-link" data-ciak-payload="{{linkPay}}" onClick="{{sendLink}}">Mandami il link</button>
<sc-if value="{{showForgot}}" hint-placeholder-val="{{ false }}"><div class="row2"><button class="lk" data-ciak-action="password-dimenticata" data-ciak-payload="{{emailPay}}">Password dimenticata?</button></div></sc-if>
<div class="dv">oppure continua con</div>
<div class="soc"><button class="btn s" data-ciak-action="accedi-google">@G@Continua con Google</button><button class="btn s" data-ciak-action="accedi-apple">@A@Continua con Apple</button></div>
</sc-if>
<sc-if value="{{isSent}}" hint-placeholder-val="{{ false }}"><div class="sent"><div class="mk" aria-hidden="true"><i></i><i></i></div><p class="big">Abbiamo mandato un link a <span data-ciak-bind="email">{{emailShown}}</span></p><p class="mut" style="font-size:18px">Aprilo da questo dispositivo. Vale 15 minuti. Se non lo trovi, guarda anche tra la posta indesiderata.</p><div class="row2"><button class="btn s" data-ciak-action="reinvia-link" data-ciak-payload="{{emailPay}}">Reinvia tra 30 s</button><button class="lk" data-ciak-action="cambia-email" data-ciak-locale onClick="{{back}}">Cambia email</button></div></div></sc-if>
<div class="cinv"><button class="lk mr" aria-expanded="{{cexp}}" aria-controls="cod" data-ciak-action="apri-codice" data-ciak-locale onClick="{{toggleCode}}">Hai un codice invito?<svg class="chev" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="dr {{codeCls}}" id="cod"><div class="dri"><div class="fld"><label for="inv">Codice invito</label><div class="cr2"><input id="inv" class="inp" type="text" autocomplete="off" placeholder="GDC-XXXX-XXXX" value="{{inv}}" onInput="{{inInv}}"><button class="btn p" data-ciak-action="usa-codice-invito" data-ciak-payload="{{codePay}}" onClick="{{useCode}}">Usa il codice</button></div></div><p class="cm {{tone}}" role="status" aria-live="polite">{{cmsg}}</p><p class="cs2">{{csub}}</p><p class="mock">Solo per il mockup: ogni tocco su Usa il codice mostra lo stato successivo.</p></div></div></div>
<div class="free"><a href="#" data-ciak-action="continua-senza-account">Continua senza account →</a></div>
<sc-if value="{{showCons}}" hint-placeholder-val="{{ false }}"><label class="ck" for="cons"><input id="cons" type="checkbox" onClick="{{tCons}}"><span>Ho letto la privacy e i termini. Raccogliamo solo conteggi ed eventi tecnici per l’assistenza clienti, mai il contenuto dei tuoi video.</span></label></sc-if>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { tab: 'in', pwd: false, sent: false, open: false, cop: false, cs: 0, email: '', pw: '', cons: false, inv: '', err: '', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const MS = [['', 'Il codice te lo dà chi ti ha invitato. Non serve per girare.', ''], ['Pass attivo per 6 ore.', 'Parte adesso e finisce alle 18:40. Poi continui gratis o crei un account.', 'ok'], ['Codice non valido.', 'Controlla di averlo scritto giusto: tre gruppi, come GDC-XXXX-XXXX.', 'er'], ['Codice scaduto.', 'Chiedi un nuovo codice a chi ti ha invitato.', 'er'], ['Codice già usato.', 'Questo codice è arrivato al numero massimo di usi. Se l’hai usato tu, entra con il tuo account.', 'wr'], ['Troppi tentativi.', 'Per sicurezza riprova tra 10 minuti.', 'er']];
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, reg = s.tab === 'reg';
const o = { cls: 'th-' + res,
themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => this.setState({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }),
onIn: reg ? '' : 'on', onReg: reg ? 'on' : '',
goIn: () => this.setState({ tab: 'in', sent: false }), goReg: () => this.setState({ tab: 'reg', sent: false }),
title: s.sent ? 'Controlla la posta' : reg ? 'Crea il tuo account' : 'Accedi',
sub: s.sent ? 'Manca un solo passo.' : reg ? 'È gratis. Ti dà i preset salvati e lo storico delle sessioni. Per girare non serve.' : 'Ritrovi i tuoi preset e il tuo storico delle sessioni.',
showCons: reg && !s.sent, isForm: !s.sent, isSent: s.sent, isPwd: true, isReg: reg, showForgot: !reg,
cta: reg ? 'Crea account' : 'Accedi',
sendLink: () => this.setState({ sent: true }), linkPay: JSON.stringify({ email: s.email, modo: reg ? 'crea' : 'accedi', consenso: reg ? s.cons : undefined }),
send: () => this.setState({ sent: false }), inEmail: (e) => this.setState({ email: e.target.value }), inPw: (e) => this.setState({ pw: e.target.value }), inInv: (e) => this.setState({ inv: e.target.value }), tCons: () => this.setState({ cons: !s.cons }), hasErr: !!s.err, errTxt: s.err, email: s.email, pw: s.pw, inv: s.inv, emailShown: s.email || 'nome@esempio.it', emailPay: JSON.stringify({ email: s.email }), codePay: JSON.stringify({ codice: s.inv }), ctaAct: reg ? 'crea-account' : 'accedi', ctaPay: JSON.stringify(reg ? { email: s.email, password: s.pw, consenso: s.cons, modo: 'crea' } : { email: s.email, password: s.pw, modo: 'accedi' }),
back: () => this.setState({ sent: false }),
codeCls: s.cop ? 'op' : '', cexp: s.cop ? 'true' : 'false', toggleCode: () => this.setState({ cop: !s.cop }), useCode: () => this.setState({ cs: (s.cs + 1) % 6 }), tone: MS[s.cs][2], cmsg: MS[s.cs][0], csub: MS[s.cs][1],
openCls: s.open ? 'op' : '', expanded: s.open ? 'true' : 'false', moreText: s.open ? 'Nascondi' : 'Cosa include Pro', toggleMore: () => this.setState({ open: !s.open })
};
return o;
}
}
</script>
</body>
</html>
'''
    page=page.replace('@HEADER@',HDR2 if hd2 else HDR1).replace('@WD@',(' wd' if wd else '')+(' h2l' if hd2 else '')).replace('@MH@',str(mh))
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@LOGO@':LOGO,'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@G@':gsvg,'@A@':asvg,'@THEME@':theme,'@FCW@':str(fcw)}.items():
        page=page.replace(k,v)
    return page
def overview(theme):
    items=[('1 · Campo vuoto','','Il codice te lo dà chi ti ha invitato. Non serve per girare.',''),('2 · Codice valido','Pass attivo per 6 ore.','Parte adesso e finisce alle 18:40. Poi continui gratis o crei un account.','ok'),('3 · Codice non valido','Codice non valido.','Controlla di averlo scritto giusto: tre gruppi, come GDC-XXXX-XXXX.','er'),('4 · Codice scaduto','Codice scaduto.','Chiedi un nuovo codice a chi ti ha invitato.','er'),('5 · Codice già usato','Codice già usato.','Questo codice è arrivato al numero massimo di usi. Se l’hai usato tu, entra con il tuo account.','wr'),('6 · Troppi tentativi','Troppi tentativi.','Per sicurezza riprova tra 10 minuti.','er')]
    cards=''.join(f'<section class="fc gl"><h2 class="j">{t}</h2><div class="fld"><label>Codice invito</label><div class="cr2"><input class="inp" type="text" value="{"GDC-4K7M-P9XT" if i else ""}" placeholder="GDC-XXXX-XXXX" aria-label="Codice invito"><button class="btn p">Usa il codice</button></div></div><p class="cm {tn}">{m}</p><p class="cs2">{sb}</p></section>' for i,(t,m,sb,tn) in enumerate(items))
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>Accesso · codice invito · stati</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{CSS}
<style>{EXTRA}</style>
</helmet>
<div class="r th-{theme}" style="width:1440px;min-height:760px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<div style="padding:40px 48px 0"><h1 style="font-size:34px;font-weight:600">Hai un codice invito? · i sei stati</h1><p class="mut" style="font-size:19px;margin-top:6px;max-width:900px">Il campo si apre dalla pagina Accesso. Il pass parte dal primo uso del codice e dura le ore indicate sul codice.</p></div>
<div class="ov">{cards}</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":760}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
LAY=[('PC',1440,980,48,24,72,36,52,True,True),('Wide',1180,688,32,20,30,28,46,True,False,590),('iPad',820,1000,24,20,44,28,44,True,True,424),('Telefono',390,1640,16,14,28,24,34,False,False)]
boards={}
x=0
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        hd2=lay in ('iPad','Wide'); wd=lay=='Wide'; mh={'Wide':0,'iPad':0}.get(lay,0)
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Accesso-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Accesso · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520]),hd2=hd2,wd=wd,mh=mh))
        if lay=='Wide': continue
        boards[fn]={"page":"accesso","x":x,"y":row*(1640+120),"w":W,"h":H,"title":f'Accesso e registrazione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
fo='Accesso-Codice-Stati.dc.html'
open(os.path.join(PROJ,fo),'w').write(overview('dark'))
boards[fo]={"page":"accesso","x":0,"y":2*(1640+120),"w":1440,"h":760,"title":"Accesso e registrazione · codice invito · sei stati","is_interactive":False}
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
