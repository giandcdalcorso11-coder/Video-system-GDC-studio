# Pagina 5 dell'app: Nuova sessione (la regia crea la sessione: un tocco, oppure personalizza). Poi QR, codice e camere che arrivano.
# Uscita: ../../01-home/sorgenti/project/Nuova-*.dc.html, registrate nel canvas da gen9.py (pagina "nuova").
import os,json,sys,re,random
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
def qr():
    r=random.Random(7); n=25; cells=[]
    def fin(x,y): return (x<7 and y<7) or (x>=n-7 and y<7) or (x<7 and y>=n-7)
    for y in range(n):
        for x in range(n):
            if fin(x,y):
                ox=0 if x<7 else n-7; oy=0 if y<7 else n-7; dx,dy=x-ox,y-oy
                on = dx in (0,6) or dy in (0,6) or (2<=dx<=4 and 2<=dy<=4)
            else: on=r.random()<.5
            if on: cells.append(f'M{x} {y}h1v1h-1z')
    return f'<svg viewBox="-2 -2 {n+4} {n+4}" width="100%" role="img" aria-label="Codice QR della sessione" style="max-width:240px;background:#fff;border-radius:18px;display:block"><path d="{"".join(cells)}" fill="#141414"/></svg>'
QR=qr()
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true" style="color:var(--tx)"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg>'
EXTRA=BACK_CSS+ACC_CSS+'''
.hd2{display:grid;grid-template-columns:1fr auto 1fr;height:60px;padding:0 8px;gap:8px}.hd2 .bk{justify-self:start}
.hd2 .lgc{justify-self:center;display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 20px Jost,sans-serif;letter-spacing:.14em;white-space:nowrap}.hd2 .lgc span{font-weight:500;font-size:1em;color:var(--mu)}
.hd2 .hlp{justify-self:end;width:44px;height:44px;border:1.5px solid var(--acl);border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 21px Jost,sans-serif;color:var(--tx);text-decoration:none;background:none}.hd2 .hlp:hover{background:color-mix(in srgb,var(--acl) 16%,transparent)}
@media (prefers-reduced-motion:no-preference){.hd2 .lgc{opacity:0;animation:lgin .9s ease 1.5s forwards}}@keyframes lgin{to{opacity:1}}
.wd .cols{align-items:flex-start;gap:36px}.wd .live{gap:12px}.wd .live h1{font-size:46px}.wd .qrw>div:first-child{width:172px!important}.wd .qrw{gap:20px}.wd .fc{gap:20px}.wd .fc .sub{font-size:21px}.wd .btn{min-height:60px;font-size:19px}.wd .lk{font-size:18px}.wd .swr{font-size:18px}.wd .pp{min-height:48px;font-size:17px}
.wd .bn{max-width:none;gap:18px}.wd .bn h2{font-size:30px}.wd .nr li{padding:20px 26px;grid-template-columns:40px 1fr}.wd .nr b{font-size:21px}.wd .nr span{font-size:18px}.wd .bn small{font-size:17px}
.wd .cams>div{min-height:52px;font-size:19px}.wd .cod{font-size:32px}

.nr{counter-reset:n;margin:0;padding:0}.nr li{counter-increment:n;list-style:none;display:grid;grid-template-columns:36px 1fr;gap:10px;padding:14px 22px}.nr li::before{content:counter(n);width:32px;height:32px;border-radius:50%;border:1px solid var(--ln2);display:flex;align-items:center;justify-content:center;font:700 16px Jost,sans-serif;color:var(--acl)}.nr li+li{border-top:1px solid var(--ln)}.nr b{font:600 19px Jost,sans-serif;display:block}.nr span{font-size:17px;line-height:1.4;color:var(--mu)}
.pp{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 16px Jost,sans-serif;cursor:pointer}.pp.on{background:var(--ac);color:#fff;border-color:transparent}
.chs{display:flex;flex-wrap:wrap;gap:8px}.pp.new{border-style:dashed;color:var(--acl)}.pp.pro::after{content:"€";display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;margin-left:8px;border:1.5px solid currentColor;border-radius:50%;font:700 11px Jost,sans-serif;opacity:.8}.pp.on.pro::after{opacity:1}
.gh2{font:700 14px Jost,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--acl);margin:10px 0 -4px}.opt{display:flex;flex-direction:column;gap:7px;padding:12px 0;border-top:1px solid var(--ln)}.opt b{font:600 17px Jost,sans-serif;line-height:1.3}.opt .sm2{font-size:15px}
.tks{display:flex;flex-direction:column;gap:2px}.tk{display:flex;align-items:center;gap:12px;min-height:44px;padding:0;background:none;border:0;color:var(--tx);font:600 17px Jost,sans-serif;text-align:left;cursor:pointer}.tk .bx{flex:none;width:26px;height:26px;border-radius:8px;border:1.5px solid var(--ln3);display:flex;align-items:center;justify-content:center;color:#fff;transition:background .15s,border-color .15s}.tk .bx svg{opacity:0}.tk.on .bx{background:var(--ac);border-color:transparent}.tk.on .bx svg{opacity:1}.tk:focus-visible .bx{outline:2px solid var(--acl);outline-offset:2px}.npf{display:flex;flex-direction:column;gap:10px;padding:14px;border:1px dashed var(--ln2);border-radius:18px}
.h2l .cols{align-items:flex-start}.h2l .fc,.h2l .bnc{min-height:var(--mh)}.h2l .bnc{border-radius:32px;padding:var(--cp);gap:14px;max-width:none;flex:1;min-width:0;display:flex;flex-direction:column}.h2l .bnc h2{margin:0}.h2l .bnc .nr{flex:none;display:flex;flex-direction:column}.h2l .bnc .nr li{padding:16px 0}.h2l .bnc .nr li+li{border-top:1px solid var(--ln)}.h2l .bnc small{color:var(--mu);margin-top:auto}
.swr{display:flex;align-items:center;justify-content:space-between;gap:12px;font:600 17px Jost,sans-serif;min-height:44px}
.sw{position:relative;flex:none;width:56px;height:44px;border:0;background:none;cursor:pointer;padding:0}.sw::before{content:"";position:absolute;left:0;top:7px;width:56px;height:30px;border-radius:999px;background:var(--ln2);border:1px solid var(--ln3);transition:background .2s}.sw::after{content:"";position:absolute;left:4px;top:11px;width:22px;height:22px;border-radius:50%;background:var(--tx);transition:transform .2s}.sw.on::before{background:var(--ac);border-color:transparent}.sw.on::after{transform:translateX(26px);background:#fff}
.stp{display:inline-flex;align-items:center;gap:6px}.stp button{width:44px;height:44px;border-radius:50%;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 22px Jost,sans-serif;cursor:pointer}.stp output{min-width:28px;text-align:center;font:700 20px Jost,sans-serif}
.cn{display:inline-flex;color:var(--acl);margin-left:6px}
.sm2{font-size:16px;line-height:1.45;color:var(--mu);margin:0}
.fprow{display:flex;gap:12px;align-items:center;flex-wrap:wrap}.fpath{display:flex;flex-direction:column;gap:6px;align-items:flex-start;margin-top:8px}.fpath .pth{font:600 17px Jost,sans-serif;word-break:break-word}
.live{display:flex;flex-direction:column;gap:16px;align-items:stretch}
.qrw{display:flex;gap:22px;align-items:center;flex-wrap:wrap}.qrw .cd{display:flex;flex-direction:column;gap:10px;flex:1;min-width:200px}.cod{font:700 28px Jost,sans-serif;letter-spacing:.08em;white-space:nowrap}
.cams{display:flex;flex-direction:column;border-radius:22px;overflow:hidden}.cams>div{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 16px;min-height:44px;font:600 18px Jost,sans-serif}.cams>div+div{border-top:1px solid var(--ln)}
.cams .bt{display:flex;gap:8px}.cams .bt button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 15px Jost,sans-serif;cursor:pointer}.cams .bt button.ok{background:var(--ac);color:#fff;border-color:transparent}
.st{font:600 15px Jost,sans-serif;color:var(--ok)}
.hint{font-size:16px;color:var(--mu)}
.sml{margin-top:4px;display:flex;gap:10px;flex-wrap:wrap}
@media (prefers-reduced-motion:reduce){.sw::before,.sw::after{transition:none}}
'''
COIN='<span class="cn" role="img" aria-label="Funzione Pro" title="Funzione Pro"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="13" font-weight="700" fill="currentColor">€</text></svg></span>'
def build(name,W,H,theme,px,hm,mt,cp,h1,cols,hdr_help,fcw=520,hd2=False,wd=False):
    right='''<div class="bn"><h2>Cosa succede dopo</h2>
<ol class="nr pl gl"><li><div><b>Le camere si collegano</b><span>Fai leggere il QR ai dispositivi che vuoi usare, oppure dai il codice. Ogni dispositivo diventa una camera.</span></div></li>
<li><div><b>Tu accetti</b><span>Se “Chiedi conferma” è acceso, ogni camera nuova aspetta il tuo OK. Le camere già note rientrano da sole.</span></div></li>
<li><div><b>Giri e consegni</b><span>REC e STOP per tutte le camere insieme. I file vengono consegnati alla regia, nella cartella che scegli.</span></div></li></ol>
<small>Il nome, il preset e le impostazioni si cambiano anche dopo, dalla regia.</small></div>'''
    right2='''<aside class="bn bnc gl"><h2>Cosa succede dopo</h2>
<ol class="nr"><li><div><b>Le camere si collegano</b><span>Fai leggere il QR ai dispositivi che vuoi usare, oppure dai il codice. Ogni dispositivo diventa una camera.</span></div></li>
<li><div><b>Tu accetti</b><span>Se “Chiedi conferma” è acceso, ogni camera nuova aspetta il tuo OK. Le camere già note rientrano da sole.</span></div></li>
<li><div><b>Giri e consegni</b><span>REC e STOP per tutte le camere insieme. I file vengono consegnati alla regia, nella cartella che scegli.</span></div></li></ol>
<small>Il nome, il preset e le impostazioni si cambiano anche dopo, dalla regia.</small></aside>'''
    if hd2: right=right2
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
<section class="fc gl" aria-label="Nuova sessione">
<sc-if value="{{isForm}}" hint-placeholder-val="{{ true }}">
<h1>Nuova sessione</h1>
<p class="cav" role="alert" data-ciak-bind="cartella-avviso" data-ciak-demo>La cartella scelta non risponde: scegline un’altra.</p>
<p class="sub mut">Un tocco e sei pronto. Il resto lo puoi cambiare dopo.</p>
<button class="btn p w" onClick="{{create}}">Crea sessione</button>
<div class="cinv"><button class="lk mr" aria-expanded="{{pexp}}" aria-controls="pers" onClick="{{togglePers}}">Personalizza prima<svg class="chev" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 6l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<div class="dr {{persCls}}" id="pers"><div class="dri"><div style="display:flex;flex-direction:column;gap:16px;padding:6px 2px 2px">
<div class="fld"><label for="sn">Nome della sessione</label><input id="sn" class="inp" type="text" value="Sessione del 9 dicembre" style="letter-spacing:0"></div>
<div class="fld"><span class="lb" style="font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)">Parti da un preset</span>
<sc-if value="{{hasAcc}}" hint-placeholder-val="{{ true }}"><div class="chs" role="group" aria-label="Preset"><sc-for list="{{presets}}" as="h"><button class="pp {{h.on}}" aria-pressed="{{h.a}}" onClick="{{h.go}}">{{h.nome}}</button></sc-for><button class="pp new" onClick="{{openNew}}">+ Nuovo preset</button></div><p class="sm2">{{presetNote}}</p>
<sc-if value="{{newP}}" hint-placeholder-val="{{ false }}"><div class="npf"><label for="np" style="font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)">Nome del nuovo preset</label><input id="np" class="inp" type="text" value="{{npName}}" placeholder="Es. Intervista" style="letter-spacing:0" onInput="{{inNp}}"><label for="npi" style="font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)">Info aggiuntive (facoltativo)</label><input id="npi" class="inp" type="text" value="{{npInfo}}" placeholder="Es. Due camere fisse, voce in primo piano" style="letter-spacing:0" onInput="{{inNpInfo}}"><p class="sm2">Il preset salva tutte le impostazioni che vedi qui sopra.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn p" style="min-height:48px" onClick="{{saveNew}}">Salva preset</button><button class="btn s" style="min-height:48px" onClick="{{cancelNew}}">Annulla</button></div></div></sc-if></sc-if>
<sc-if value="{{noAcc}}" hint-placeholder-val="{{ false }}"><p class="sm2">I preset salvati ti aspettano con un account gratuito. <a href="#" style="color:var(--acl)">Accedi o crea un account</a></p></sc-if></div>
<p class="sm2 pronote" role="note">@COIN@ {{camNote}}</p>
<h3 class="gh2">Come inizi</h3>
<div class="opt"><b>Cosa riprendi di solito?</b><span class="sm2">Il pulsante grande della regia avvia questo modo. Gli altri restano sempre disponibili, solo più piccoli.</span><div class="chs" role="group" aria-label="Pulsante principale di avvio"><sc-for list="{{mains}}" as="h"><button class="pp {{h.on}} {{h.pro}}" aria-pressed="{{h.a}}" data-ciak-action="scegli-modo" data-ciak-payload="{{h.p}}" data-ciak-locale onClick="{{h.go}}">{{h.nome}}</button></sc-for></div></div>
<div class="opt"><b>Inizia a riprendere in</b><span class="sm2">Più alta è la qualità, più spazio occupano i file. Il 4K c’è solo dove la camera lo permette.</span><div class="chs" role="group" aria-label="Qualità di partenza"><sc-for list="{{ress}}" as="h"><button class="pp {{h.on}} {{h.pro}}" aria-pressed="{{h.a}}" data-ciak-action="scegli-qualita" data-ciak-payload="{{h.p}}" data-ciak-locale onClick="{{h.go}}">{{h.nome}}</button></sc-for></div></div>
<div class="opt"><b>La camera è in una posizione fissa o difficile da raggiungere?</b><span class="sm2">Se si blocca o si riavvia, riprende da sola a registrare in un nuovo file.</span><button class="tk {{k_stat}}" role="checkbox" aria-checked="{{a_stat}}" data-ciak-action="spunta" data-ciak-payload='{"voce":"stat"}' data-ciak-locale onClick="{{t_stat}}"><i class="bx"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>Riprendi in automatico</span></button></div>
<h3 class="gh2">Le camere</h3>
<div class="opt"><b>Chi può avviare e fermare?</b><span class="sm2">Di solito comanda solo la regia: il tuo STOP ferma sempre.</span><button class="tk {{k_cmd}}" role="checkbox" aria-checked="{{a_cmd}}" data-ciak-action="spunta" data-ciak-payload='{"voce":"cmd"}' data-ciak-locale onClick="{{t_cmd}}"><i class="bx"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>Anche dalla camera (REC, STOP e foto)</span></button></div>
<div class="opt"><b>Chi può entrare?</b><span class="sm2">Le camere già note rientrano da sole, senza conferma.</span><button class="tk {{k_conf}}" role="checkbox" aria-checked="{{a_conf}}" data-ciak-action="spunta" data-ciak-payload='{"voce":"conf"}' data-ciak-locale onClick="{{t_conf}}"><i class="bx"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>Chiedi conferma alle nuove camere</span></button></div>
<h3 class="gh2">I file</h3>
<div class="opt"><b>Dove vanno i file?</b><span class="sm2">Altrimenti restano sulla camera finché non li chiedi.</span><button class="tk {{k_pc}}" role="checkbox" aria-checked="{{a_pc}}" data-ciak-action="spunta" data-ciak-payload='{"voce":"pc"}' data-ciak-locale onClick="{{t_pc}}"><i class="bx"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>Portali alla regia in automatico</span></button></div>
<div class="opt"><b>Dove arrivano i file?</b><span class="sm2">Nella cartella di questa regia, oppure nella memoria del dispositivo.</span><div class="chs" role="group" aria-label="Dove arrivano i file"><button class="pp {{dC}}" aria-pressed="{{adC}}" onClick="{{setDC}}">Cartella della regia</button><button class="pp {{dM}}" aria-pressed="{{adM}}" onClick="{{setDM}}">Memoria del dispositivo</button></div><sc-if value="{{isFold}}" hint-placeholder-val="{{ true }}"><div class="fpath"><div class="fprow"><button class="btn s" onClick="{{noop}}">Scegli cartella</button><span class="pth">{{fpath}}</span></div><span class="sm2">{{fstat}}</span></div></sc-if></div>
<div class="opt"><b>Spazio sulla camera</b><span class="sm2">I file restano sulla camera finché non sono arrivati e controllati.</span><button class="tk {{k_del}}" role="checkbox" aria-checked="{{a_del}}" data-ciak-action="spunta" data-ciak-payload='{"voce":"del"}' data-ciak-locale onClick="{{t_del}}"><i class="bx"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>Elimina dalla camera dopo il trasferimento e il controllo</span></button></div>
<h3 class="gh2">La regia</h3>
<div class="opt"><b>Come vedi le camere?</b><span class="sm2">Si può cambiare in qualsiasi momento.</span><div class="chs" role="group" aria-label="Vista di partenza"><sc-for list="{{views}}" as="h"><button class="pp {{h.on}} {{h.pro}}" aria-pressed="{{h.a}}" data-ciak-action="scegli-vista" data-ciak-payload="{{h.p}}" data-ciak-locale onClick="{{h.go}}">{{h.nome}}</button></sc-for></div></div>
<sc-if value="{{hasPro}}" hint-placeholder-val="{{ false }}"><p class="sm2" role="status">{{proWhy}} Puoi sceglierle, ma restano bloccate finché non hai un pass a ore o il Pro mensile.</p></sc-if>
<div style="padding:4px 4px 16px"><button class="btn p w" onClick="{{create}}">Crea sessione</button></div>
</div></div></div></div>
<p class="mock">Mockup: “Esempio” cambia lo stato dell’account.</p>
<div class="sml"><button class="lk" onClick="{{toggleAcc}}">{{accText}}</button></div>
</sc-if>
<sc-if value="{{isLive}}" hint-placeholder-val="{{ false }}">
<div class="live">
<h1>Sessione pronta</h1>
<p class="sub mut">Fai leggere il QR ai dispositivi, oppure dai il codice.</p>
<div class="qrw"><div style="flex:none;width:200px;max-width:100%">@QR@</div><div class="cd"><span class="hint">Codice della sessione</span><span class="cod">7F3K-92QD</span><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn s" onClick="{{copyCode}}">{{copyText}}</button><button class="btn s">Copia il link</button></div></div></div>
<div class="gh"><b>{{camsTitle}}</b><span class="tg ok">{{confTag}}</span></div>
<div class="cams gl">
<sc-if value="{{noCam}}" hint-placeholder-val="{{ true }}"><div><span class="hint">Nessuna camera ancora. Appena un dispositivo entra, compare qui.</span></div></sc-if>
<sc-if value="{{c1}}" hint-placeholder-val="{{ false }}"><div><span>Camera 1</span><sc-if value="{{c1ok}}" hint-placeholder-val="{{ false }}"><span class="st">Collegata</span></sc-if><sc-if value="{{c1wait}}" hint-placeholder-val="{{ false }}"><span class="bt"><button onClick="{{no1}}">Rifiuta</button><button class="ok" onClick="{{ok1}}">Accetta</button></span></sc-if></div></sc-if>
<sc-if value="{{c2}}" hint-placeholder-val="{{ false }}"><div><span>Camera 2</span><sc-if value="{{c2ok}}" hint-placeholder-val="{{ false }}"><span class="st">Collegata</span></sc-if><sc-if value="{{c2wait}}" hint-placeholder-val="{{ false }}"><span class="bt"><button onClick="{{no2}}">Rifiuta</button><button class="ok" onClick="{{ok2}}">Accetta</button></span></sc-if></div></sc-if>
</div>
<button class="btn p w" onClick="{{noop}}">Apri la regia</button>
<div class="row2"><button class="lk" onClick="{{addCam}}">Esempio: arriva una camera</button><button class="lk" onClick="{{back}}">Indietro (mockup)</button></div>
</div>
</sc-if>
</section>
@RIGHT@
</div></main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { dest: 'cartella', live: false, pers: false, acc: true, preset: 0, cams: 4, conf: true, cmd: false, cp: false, c1: 0, c2: 0, custom: [], newP: false, npName: '', npInfo: '', main: 'Video', res: '1080p', stat: true, pc: true, del: true, view: 'Automatico', theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const NT = ['', 'Studio: REC solo dalla regia, conferma alle nuove camere, vista automatica.', 'Sport: file alla regia in automatico, vista a scorrimento, le camere entrano subito.', 'Esperienze: REC anche dalla camera, riprese automatiche, le camere entrano subito.', 'Eventi: file alla regia e poi eliminati dalla camera, riprese automatiche, vista a scorrimento.'];
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }) };
o.isForm = !s.live; o.isLive = s.live; o.pexp = String(s.pers); o.persCls = s.pers ? 'op' : '';
o.togglePers = () => st({ pers: !s.pers }); o.create = () => st({ live: true, c1: 0, c2: 0, cp: false });
o.hasAcc = s.acc; o.noAcc = !s.acc; o.toggleAcc = () => st({ acc: !s.acc, accSet: true }); o.accText = s.acc ? 'Esempio: senza account' : 'Esempio: con account';
o.camNote = 'Fino a 4 camere sono gratis. Da 5 in su (fino a 8) serve il Pro o un pass a ore.'; o.dC = s.dest === 'cartella' ? 'on' : ''; o.dM = s.dest === 'memoria' ? 'on' : ''; o.adC = String(s.dest === 'cartella'); o.adM = String(s.dest === 'memoria'); o.setDC = () => st({ dest: 'cartella' }); o.setDM = () => st({ dest: 'memoria' }); o.isFold = s.dest === 'cartella'; o.fpath = 'Documenti › Ciak'; o.fstat = 'Raggiungibile e scrivibile';
const CF = (c) => Object.assign({ main: 'Video', res: '1080p', cmd: false, conf: true, stat: true, pc: true, del: true, view: 'Automatico' }, c || {});
const PL = [{ id: null, nome: 'Nessuno', nota: '', cfg: CF() }, { id: 'studio', nome: 'Studio', nota: NT[1], cfg: CF() }, { id: 'sport', nome: 'Sport', nota: NT[2], cfg: CF({ pc: true, conf: false, view: 'Scorrimento' }) }, { id: 'esperienze', nome: 'Esperienze', nota: NT[3], cfg: CF({ cmd: true, conf: false, stat: true }) }, { id: 'eventi', nome: 'Eventi', nota: NT[4], cfg: CF({ pc: true, del: true, stat: true, view: 'Scorrimento' }) }].concat(s.custom);
const CUR = { main: s.main, res: s.res, cmd: s.cmd, conf: s.conf, stat: s.stat, pc: s.pc, del: s.del, view: s.view };
o.presets = PL.map((h, i) => ({ nome: h.nome, on: s.preset === i ? 'on' : '', a: String(s.preset === i), go: () => st(Object.assign({ preset: i }, CF(h.cfg))) })); o.presetNote = (PL[s.preset] && PL[s.preset].nota) || '';
o.mains = ['Video', 'Foto', 'Time-lapse', 'Rallentatore 2×'].map((m, i) => ({ nome: m === 'Rallentatore 2×' ? 'Slow motion (0,5×)' : m, pro: i > 1 ? 'pro' : '', on: s.main === m ? 'on' : '', a: String(s.main === m), p: JSON.stringify({ modo: m }), go: () => st({ main: m }) }));
o.ress = ['720p', '1080p', '4K'].map((m, i) => ({ nome: m, pro: i > 1 ? 'pro' : '', on: s.res === m ? 'on' : '', a: String(s.res === m), p: JSON.stringify({ qualita: m }), go: () => st({ res: m }) }));
o.views = ['Automatico', 'Singola', 'Scorrimento', 'Personalizzato'].map((m) => ({ nome: m, on: s.view === m ? 'on' : '', a: String(s.view === m), p: JSON.stringify({ vista: m }), go: () => st({ view: m }) }));
['cmd', 'conf', 'stat', 'pc', 'del'].forEach((k) => { o['k_' + k] = s[k] ? 'on' : ''; o['a_' + k] = String(!!s[k]); o['t_' + k] = () => st({ [k]: !s[k] }); });
const why = []; if (s.main === 'Time-lapse') why.push('il time-lapse'); if (s.main === 'Rallentatore 2×') why.push('la slow motion'); if (s.res === '4K') why.push('il 4K'); o.hasPro = why.length > 0; o.proWhy = 'Hai scelto funzioni Pro: ' + why.join(', ') + '.';
o.newP = s.newP; o.npName = s.npName; o.npInfo = s.npInfo; o.openNew = () => st({ newP: true, npName: '', npInfo: '' }); o.cancelNew = () => st({ newP: false }); o.inNp = (e) => this.setState({ npName: e.target.value }); o.inNpInfo = (e) => this.setState({ npInfo: e.target.value });
o.saveNew = () => { const nm = (s.npName || '').trim(); if (!nm) return; st({ custom: s.custom.concat([{ id: 'nuovo-' + s.custom.length, nome: nm, nota: (s.npInfo || '').trim() || (nm + ': le impostazioni di questa sessione.'), cfg: CUR }]), preset: 5 + s.custom.length, newP: false }); };
o.newPay = JSON.stringify({ preset: { nome: (s.npName || '').trim(), info: (s.npInfo || '').trim(), valori: CUR } });
o.cams = s.cams;
const k = (c) => c !== 0;
o.c1 = k(s.c1); o.c2 = k(s.c2); o.c1ok = s.c1 === 2; o.c1wait = s.c1 === 1; o.c2ok = s.c2 === 2; o.c2wait = s.c2 === 1; o.noCam = s.c1 === 0 && s.c2 === 0;
const n = (s.c1 === 2 ? 1 : 0) + (s.c2 === 2 ? 1 : 0);
o.camsTitle = 'Camere collegate: ' + n + ' di ' + s.cams; o.confTag = s.conf ? 'Conferma accesa' : 'Entrano subito';
o.addCam = () => { if (s.c1 === 0) st({ c1: s.conf ? 1 : 2 }); else if (s.c2 === 0) st({ c2: s.conf ? 1 : 2 }); };
o.ok1 = () => st({ c1: 2 }); o.no1 = () => st({ c1: 0 }); o.ok2 = () => st({ c2: 2 }); o.no2 = () => st({ c2: 0 });
o.back = () => st({ live: false }); o.noop = () => {};
const cc = this.cc = this.cc || {}; o.copyText = s.cp ? 'Copiato' : 'Copia il codice'; o.copyCode = () => st({ cp: true });
return o;
}
}
</script>
</body>
</html>
'''
    HDR1='<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px">@HELP@<button class="pfb gl" data-ciak-action="profilo" aria-label="Il tuo profilo" title="Il tuo profilo"><span class="pin" data-ciak-bind="account-iniziale"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-6 7.5-6s6.5 2 7.5 6"/></svg></span></button></div></header>'
    HDR2='<header class="hd gl hd2">@BACK@<a class="lgc" href="#" data-ciak-action="home" aria-label="Ciak Stuff">'+LOGO+'<span class="j">CIAK <span>STUFF</span></span></a><a class="hlp" href="#" aria-label="Aiuto" title="Aiuto">?</a></header>'
    page=page.replace('@HEADER@',HDR2 if hd2 else HDR1).replace('@WD@',(' wd' if wd else '')+(' h2l' if hd2 else ''))
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@MT@':str(mt),'@CP@':str(cp),'@H1@':str(h1),'@BACK@':BACK_HTML,'@HELP@':('<a class="fl" href="#">Aiuto</a>' if hdr_help else ''),'@DIR@':('row' if cols else 'column'),'@RIGHT@':right,'@THEME@':theme,'@FCW@':str(fcw),'@MH@':str({'Wide':512,'iPad':580}.get(name.split(' · ')[1] if ' · ' in name else '',0)),'@COIN@':COIN,'@QR@':QR}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1000,48,24,72,36,52,True,True),('Wide',1180,688,32,20,30,28,50,True,False,590),('iPad',820,1100,24,20,44,28,44,True,True,424),('Telefono',390,1500,16,14,28,24,34,False,False)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,mt,cp,h1,cols,help_,*fc in LAY:
        hd2=lay in ('iPad','Wide'); wd=lay=='Wide'
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Nuova-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Nuova sessione · {lay} · {thn.lower()}',W,H,th,px,hm,mt,cp,h1,cols,help_,*(fc or [520]),hd2=hd2,wd=wd))
        if lay=='Wide': continue
        boards[fn]={"page":"nuova","x":x,"y":row*(1500+120),"w":W,"h":H,"title":f'Nuova sessione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
