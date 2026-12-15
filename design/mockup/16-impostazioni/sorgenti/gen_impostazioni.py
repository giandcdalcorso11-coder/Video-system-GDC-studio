# Pagina 15 dell'app: Impostazioni (tema, account, notifiche, codice sessione per l'assistenza, informazioni).
# Uscita: ../../01-home/sorgenti/project/Impostazioni-*.dc.html, registrate nel canvas da gen9.py (pagina "impostazioni").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.ist{padding:18px var(--px) 60px;display:flex;flex-direction:column;gap:16px;max-width:760px;width:100%;box-sizing:border-box;margin:0 auto}
.ist h1{font-size:var(--h1);font-weight:600;line-height:1.1;margin:0}.ist .sub{margin:0}
.icd{border-radius:28px;padding:6px;display:flex;flex-direction:column}.ihd{display:flex;align-items:center;gap:12px;width:100%;min-height:68px;padding:10px 16px;border:0;background:none;color:var(--tx);cursor:pointer;text-align:left;border-radius:22px}.ihd:focus-visible{outline:2px solid var(--acl)}.ihd>span{display:flex;flex-direction:column;flex:1;min-width:0}.ihd b{font:600 22px Jost,sans-serif}.ihd small{font:400 16px "Times New Roman",serif;color:var(--mu);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.icv{flex:none;color:var(--mu);transition:transform .2s}.icv.up{transform:rotate(180deg)}@media (prefers-reduced-motion:reduce){.icv{transition:none}}.ibw{display:grid;grid-template-rows:0fr;opacity:0;visibility:hidden;transition:grid-template-rows .32s ease,opacity .25s ease,visibility 0s linear .32s}.ibw.open{grid-template-rows:1fr;opacity:1;visibility:visible;transition:grid-template-rows .32s ease,opacity .25s ease .05s,visibility 0s}.ibd{overflow:hidden;min-height:0}.ibi{display:flex;flex-direction:column;gap:12px;padding:4px 16px 16px}
@media (prefers-reduced-motion:reduce){.ibw,.ibw.open{transition:none}}
.ip3{display:flex;padding:4px;border-radius:999px;gap:4px;flex-wrap:wrap;border:1px solid var(--ln2);align-self:flex-start}.ip3 button{min-height:44px;padding:0 18px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 16px Jost,sans-serif;cursor:pointer}.ip3 button.on{background:var(--ac);color:#fff}
.irw{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:44px}.irw>span{display:flex;flex-direction:column;flex:1;min-width:0;font:600 17px Jost,sans-serif}.irw .btn{flex:none}.irw small{font:400 16px "Times New Roman",serif;color:var(--mu)}
.iac{display:flex;gap:8px;flex-wrap:wrap}.iac .btn{min-height:48px;padding:0 20px;font-size:16px}
.icode{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;border:1px solid var(--ln2);border-radius:20px;padding:10px 14px}.icode b{font:600 28px Jost,sans-serif;letter-spacing:.12em}.icode span{font-size:15px;color:var(--mu)}
.icf{border:1px solid var(--rec);border-radius:16px;padding:10px 14px;display:flex;flex-direction:column;gap:8px;font-size:17px}
.ilk{display:flex;flex-direction:column}.ilk a{display:flex;align-items:center;justify-content:space-between;min-height:48px;color:var(--tx);text-decoration:none;font:600 17px Jost,sans-serif;border-bottom:1px solid var(--ln)}.ilk a:last-child{border-bottom:0}.ilk a:focus-visible{outline:2px solid var(--acl)}
.sw{position:relative;flex:none;width:56px;height:44px;border:0;background:none;cursor:pointer;padding:0}.sw::before{content:"";position:absolute;left:0;top:7px;width:56px;height:30px;border-radius:999px;background:var(--ln2);border:1px solid var(--ln3);transition:background .2s}.sw::after{content:"";position:absolute;left:4px;top:11px;width:22px;height:22px;border-radius:50%;background:var(--tx);transition:transform .2s}.sw.on::before{background:var(--ac);border-color:transparent}.sw.on::after{transform:translateX(26px);background:#fff}
@media (prefers-reduced-motion:reduce){.sw::before,.sw::after{transition:none}}
.swt{width:44px;height:44px;border-radius:50%;border:2px solid var(--ln3);background:var(--c);cursor:pointer;padding:0;flex:none}.swt.on{outline:3px solid var(--tx);outline-offset:2px}.swt:focus-visible{outline:2px solid var(--acl);outline-offset:3px}
.cro{display:flex;flex-direction:column;gap:8px}.cro b{font:600 18px Jost,sans-serif}.cro small{font:400 16px "Times New Roman",serif;color:var(--mu)}.crw{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.swc{display:inline-flex;align-items:center;gap:8px;min-height:44px;font:600 15px Jost,sans-serif;color:var(--mu)}.swc input{width:44px;height:44px;border:1px solid var(--ln3);border-radius:50%;padding:0;background:none;cursor:pointer}
.cprev{border-radius:22px;padding:14px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:var(--ps);border:1px solid var(--ln2)}.cprev .pb{min-height:44px;padding:0 18px;border-radius:999px;background:var(--pp);color:var(--pc);font:600 16px Jost,sans-serif;display:inline-flex;align-items:center}.cprev .pt{border:2px solid var(--pt);border-radius:999px;padding:4px 12px;font:700 13px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--px2)}.cprev span.l{font:600 16px Jost,sans-serif;color:var(--px2)}
.ish{font:600 19px Jost,sans-serif;margin:0}.sep{height:1px;background:var(--ln);margin:6px 0}
.hd0{display:none!important}.attv:empty{display:none}.psb{border:1.5px solid var(--ln2);border-radius:18px;padding:14px 16px;background:rgba(255,255,255,.08)}.pbd{display:inline-block;font:600 13px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;border:1.5px solid var(--ln2);border-radius:999px;padding:3px 10px;color:var(--mu)}.pbd.on{color:var(--ok);border-color:var(--ok)}.pst{font:600 17px Jost,sans-serif;margin:8px 0 10px}.msg{font:600 16px Jost,sans-serif;min-height:24px;color:var(--mu)}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
'''
def sw(k,t,sm):
    return '<div class="irw"><span>%s<small>%s</small></span><button class="sw {{s%s}}" role="switch" aria-checked="{{a%s}}" aria-label="%s" onClick="{{t%s}}"></button></div>'%(t,sm,k,k,t,k)
def build(name,W,H,theme,px,hm,h1):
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
<main class="ist">
<div><h1>Impostazioni</h1><p class="sub mut">Tocca una riga per aprire le sue impostazioni. Puoi aprirne più di una.</p></div>
<section class="icd gl" aria-label="Aspetto"><button class="ihd" aria-expanded="{{xap}}" aria-controls="ibap" onClick="{{tgap}}"><span><b>Aspetto</b><small>{{sumAp}}</small></span><svg class="icv {{vap}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bap}}"><div id="ibap" class="ibd"><div class="ibi">
<h3 class="ish">Tema chiaro o scuro</h3>
<div class="ip3" role="group" aria-label="Tema"><button class="{{tAuto}}" aria-pressed="{{atAuto}}" onClick="{{setAuto}}">Automatico</button><button class="{{tLight}}" aria-pressed="{{atLight}}" onClick="{{setLight}}">Chiaro</button><button class="{{tDark}}" aria-pressed="{{atDark}}" onClick="{{setDark}}">Scuro</button></div>
<p class="mut" style="margin:0;font-size:16px">Automatico segue il tema del tuo dispositivo. Vale anche per il pallino in alto.</p>
<div class="sep"></div><h3 class="ish">Personalizzazione app</h3>
<sc-if value="{{colLocked}}" hint-placeholder-val="{{ false }}"><p class="mut" style="margin:0"><strong style="color:var(--tx)">È una funzione del piano Pro.</strong> Scegli tre colori e l’app si ricolora da sola. Si sblocca con il Pro mensile (serve un account) oppure con un pass a ore. REC, errori e avvisi restano sempre uguali, per non confondersi.</p><div class="iac"><a class="btn p" href="#" style="min-height:48px">Vedi i piani</a></div></sc-if>
<sc-if value="{{colOpen}}" hint-placeholder-val="{{ true }}"><p class="mut" style="margin:0">Scegli tre colori: l’app si ricolora da sola. REC, errori e avvisi restano sempre uguali, per non confondersi.</p>
<div class="cro"><b>Principale</b><small>Pulsanti, scelte e selezioni.</small><div class="crw" role="radiogroup" aria-label="Colore principale"><sc-for list="{{swp}}" as="s"><button class="swt {{s.on}}" style="--c:{{s.c}}" role="radio" aria-checked="{{s.a}}" aria-label="{{s.n}}" title="{{s.n}}" onClick="{{s.h}}"></button></sc-for><label class="swc"><input type="color" value="{{cvp}}" aria-label="Altro colore, principale" onInput="{{cip}}">Altro</label></div></div>
<div class="cro"><b>Secondario</b><small>Sfondi morbidi e superfici.</small><div class="crw" role="radiogroup" aria-label="Colore secondario"><sc-for list="{{sws}}" as="s"><button class="swt {{s.on}}" style="--c:{{s.c}}" role="radio" aria-checked="{{s.a}}" aria-label="{{s.n}}" title="{{s.n}}" onClick="{{s.h}}"></button></sc-for><label class="swc"><input type="color" value="{{cvs}}" aria-label="Altro colore, secondario" onInput="{{cis}}">Altro</label></div></div>
<div class="cro"><b>Terziario</b><small>Etichette e dettagli.</small><div class="crw" role="radiogroup" aria-label="Colore terziario"><sc-for list="{{swt}}" as="s"><button class="swt {{s.on}}" style="--c:{{s.c}}" role="radio" aria-checked="{{s.a}}" aria-label="{{s.n}}" title="{{s.n}}" onClick="{{s.h}}"></button></sc-for><label class="swc"><input type="color" value="{{cvt}}" aria-label="Altro colore, terziario" onInput="{{cit}}">Altro</label></div></div>

<div class="cprev" style="{{prevStyle}}" aria-label="Anteprima dei colori"><span class="pb">Pulsante</span><span class="pt">Etichetta</span><span class="l">Sfondo morbido</span></div>
<p class="mut" style="margin:0;font-size:16px">{{ensNote}}</p>
<div class="iac"><button class="btn s" onClick="{{reset}}">Ripristina i colori originali</button></div></sc-if></div></div></div></section>
<section class="icd gl {{accCls}}" aria-label="Account"><button class="ihd" aria-expanded="{{xac}}" aria-controls="ibac" onClick="{{tgac}}"><span><b>Account</b><small>{{sumAc}}</small></span><svg class="icv {{vac}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bac}}"><div id="ibac" class="ibd"><div class="ibi">
<div class="irw"><span>{{email}}<small>{{planTxt}} · profili e preset salvati</small></span></div>
<div class="irw"><span>Il tuo nome<small>Come compari alla regia e nello storico.</small></span></div>
<div class="iac" style="align-items:center"><input class="inp" type="text" maxlength="40" value="{{nm}}" aria-label="Il tuo nome" onInput="{{inNm}}" style="flex:1;min-width:160px"><button class="btn s" onClick="{{saveNm}}">Salva il nome</button></div>
<p class="msg" role="status">{{nmMsg}}</p>
<div class="irw"><span>Piano <i class="adb {{admCls}}" style="display:inline-block;font:600 12px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;border:1.5px solid var(--acl,#2B5F9E);color:var(--acl,#2B5F9E);border-radius:999px;padding:2px 9px;margin-left:4px;font-style:normal;vertical-align:middle">Titolare</i><small>{{planNote}}</small></span><a class="btn s" href="#" style="min-height:48px">Vedi i piani</a></div>
<p class="cs2 attv" role="status" data-ciak-bind="codice-attivo" style="margin:-4px 0 0">{{att}}</p>
<div class="psb {{psCls}}" role="status" aria-label="Pass a ore"><span class="pbd {{psBd}}">Pass</span><p class="pst" data-ciak-bind="pass-testo">{{psTxt}}</p><div class="{{psWarnCls}}"><p class="cs2" style="margin:0 0 10px">Dopo l’attivazione il tempo scorre e non si può fermare.</p><button class="btn p" data-ciak-action="attiva-pass" onClick="{{actPass}}">Attiva pass</button></div></div>
<div class="fld"><label for="inv">Hai un codice invito?</label><div class="cr2"><input id="inv" class="inp" type="text" autocomplete="off" placeholder="GDC-XXXX-XXXX" value="{{inv}}" onInput="{{inInv}}"><button class="btn p" data-ciak-action="usa-codice-invito" data-ciak-payload='{{codPay}}' onClick="{{useCode}}">Usa codice</button></div><p class="cm {{cTone}}" role="status" aria-live="polite">{{cMsg}}</p><p class="cs2">{{cSub}}</p><p class="mock">Solo per il mockup: ogni tocco su Usa codice mostra l’esito successivo.</p></div>
<div class="iac"><button class="btn s" onClick="{{noop}}">Esci</button><button class="btn s" style="color:var(--rec)" onClick="{{askDel}}">Elimina il mio account</button></div>
<div class="icf {{cfCls}}" role="alert"><span><strong>Eliminare l'account?</strong> Si perdono lo storico delle sessioni e i preset. I file già sulla tua regia non vengono toccati.</span><div class="iac"><button class="btn p" onClick="{{yesDel}}">Sì, elimina</button><button class="btn s" onClick="{{noDel}}">Annulla</button></div></div></div></div></div></section>
<section class="icd gl {{noAccCls}}" aria-label="Senza account"><button class="ihd" aria-expanded="{{xna}}" aria-controls="ibna" onClick="{{tgna}}"><span><b>Senza account</b><small>Stai usando l'app senza account</small></span><svg class="icv {{vna}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bna}}"><div id="ibna" class="ibd"><div class="ibi"><p class="mut" style="margin:0">Stai usando Ciak Stuff senza account. Le sessioni restano solo sulla tua regia. Con un account gratuito tieni lo storico e i preset.</p><div class="iac"><button class="btn p" onClick="{{noop}}">Crea un account gratuito</button><button class="btn s" onClick="{{noop}}">Accedi</button></div></div></div></div></section>
<section class="icd gl" aria-label="Notifiche"><button class="ihd" aria-expanded="{{xno}}" aria-controls="ibno" onClick="{{tgno}}"><span><b>Notifiche</b><small>{{sumNo}}</small></span><svg class="icv {{vno}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bno}}"><div id="ibno" class="ibd"><div class="ibi">
@SW1@@SW2@@SW3@
<p class="mut" style="margin:0;font-size:16px">Le notifiche arrivano dal browser, che chiede il permesso la prima volta.</p></div></div></div></section>
<section class="icd gl" aria-label="Assistenza"><button class="ihd" aria-expanded="{{xas}}" aria-controls="ibas" onClick="{{tgas}}"><span><b>Assistenza</b><small>{{sumAs}}</small></span><svg class="icv {{vas}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bas}}"><div id="ibas" class="ibd"><div class="ibi">
<p class="mut" style="margin:0">Se qualcosa non funziona, comunica questo codice all'assistenza: aiuta a ritrovare cosa è successo. Vale anche senza account.</p>
<div class="icode"><div><span>{{codeLabel}}</span><br><b>{{code}}</b></div><button class="btn s" onClick="{{copy}}">Copia il codice</button></div>
<p class="msg" role="status">{{msg}}</p></div></div></div></section>
<sc-if value="{{admOn}}" hint-placeholder-val="{{ false }}"><section class="icd gl" aria-label="Strumenti del titolare"><div style="padding:14px 16px;display:flex;flex-direction:column;gap:10px"><b class="ish">Strumenti del titolare</b><p class="mut" style="margin:0">La dashboard con i numeri dell’app, i codici invito e gli strumenti di assistenza. Solo per te.</p><div class="iac"><button class="btn p" onClick="{{noop}}">Apri la dashboard</button></div></div></section></sc-if>
<section class="icd gl" aria-label="Informazioni"><button class="ihd" aria-expanded="{{xin}}" aria-controls="ibin" onClick="{{tgin}}"><span><b>Informazioni</b><small>Privacy, termini e aiuto</small></span><svg class="icv {{vin}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="ibw {{bin}}"><div id="ibin" class="ibd"><div class="ibi"><div class="ilk"><a href="#"><span>Privacy e termini</span><span aria-hidden="true">›</span></a><a href="#"><span>Aiuto e guida rapida</span><span aria-hidden="true">›</span></a></div></div></div></div></section>
<p class="mock">Mockup: <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleProCol}}">{{proColText}}</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleAdm}}">{{admText}}</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleAcc}}">{{accText}}</button> · <button class="lk" style="padding:0;min-height:44px;display:inline" onClick="{{toggleSess}}">{{sessText}}</button></p>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { adm: false, cp: '#2B5F9E', cs: '#C8A96E', ct: '#FFFFFF', pro: true, nm: 'Marta', nmMsg: '', open: {}, acc: true, sess: true, del: false, n1: true, n2: true, n3: false, msg: '', inv: '', cx: 0, pa: false, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.tAuto = th === 'auto' ? 'on' : ''; o.tLight = th === 'light' ? 'on' : ''; o.tDark = th === 'dark' ? 'on' : ''; o.atAuto = String(th === 'auto'); o.atLight = String(th === 'light'); o.atDark = String(th === 'dark');
o.setAuto = () => st({ theme: 'auto' }); o.setLight = () => st({ theme: 'light' }); o.setDark = () => st({ theme: 'dark' });
o.email = 'tu@esempio.it'; o.planTxt = 'Account gratuito'; o.planNote = 'Gratuito. Le funzioni Pro si possono provare con un pass a ore, in ogni momento.'; o.nm = s.nm; o.nmMsg = s.nmMsg; o.inNm = (e) => this.setState({ nm: e.target.value, nmMsg: '' }); o.saveNm = () => st({ nmMsg: 'Nome salvato.' }); const MS = [['', 'Se qualcuno ti ha dato un codice, scrivilo qui. Non serve per girare.', ''], ['Pass attivo per 6 ore.', 'Parte adesso e finisce alle 18:40. Poi continui con il tuo piano.', 'ok'], ['Codice non valido.', 'Controlla di averlo scritto giusto: tre gruppi, come GDC-XXXX-XXXX.', 'er'], ['Codice scaduto.', 'Chiedi un nuovo codice a chi ti ha invitato.', 'er'], ['Codice già usato.', 'Questo codice è arrivato al numero massimo di usi. Se l’hai usato tu, il pass è già nel tuo account.', 'wr'], ['Troppi tentativi.', 'Per sicurezza riprova tra 10 minuti.', 'er']]; const cx = s.cx; o.inv = s.inv; o.inInv = (e) => this.setState({ inv: e.target.value }); o.codPay = JSON.stringify({ codice: (s.inv || '').trim() }); o.useCode = () => st({ cx: (s.cx + 1) % 6 }); o.cMsg = MS[cx][0]; o.cSub = MS[cx][1]; o.cTone = MS[cx][2]; o.admCls = s.adm ? '' : 'hd0'; const ps = cx === 1 ? (s.pa ? 'attivo' : 'da-attivare') : 'nessuno'; o.psCls = ps === 'nessuno' ? 'hd0' : ''; o.psBd = ps === 'attivo' ? 'on' : ''; o.psTxt = ps === 'attivo' ? 'Pass attivo per 24 ore · mancano 23 h 40 min' : 'Pass di 24 ore da attivare · utilizzabile fino al 20 dicembre, 23:59'; o.psWarnCls = ps === 'da-attivare' ? '' : 'hd0'; o.actPass = () => st({ pa: true }); o.att = cx === 1 ? 'Pass attivo fino alle 18:40' : '';
o.accCls = s.acc ? '' : 'hd0'; o.noAccCls = s.acc ? 'hd0' : '';
['ap', 'ac', 'na', 'no', 'as', 'in'].forEach((k) => { const on = !!s.open[k]; o['x' + k] = String(on); o['v' + k] = on ? 'up' : ''; o['b' + k] = on ? 'open' : ''; o['tg' + k] = () => st({ open: Object.assign({}, s.open, { [k]: !on }), del: k === 'ac' ? false : s.del }); });
const nn = [s.n1, s.n2, s.n3].filter(Boolean).length;
o.sumAp = (th === 'auto' ? 'Automatico' : th === 'light' ? 'Chiaro' : 'Scuro') + (s.pro && (s.cp.toLowerCase() !== '#2b5f9e' || s.cs.toLowerCase() !== '#c8a96e' || s.ct.toLowerCase() !== '#ffffff') ? ' · colori tuoi' : ''); o.sumAc = o.email + ' · Gratuito'; o.sumNo = nn === 0 ? 'Tutte spente' : nn === 3 ? 'Tutte accese' : nn + ' accese su 3'; o.sumAs = s.sess ? 'Codice della sessione in corso' : "Codice dell'ultima sessione"; o.cfCls = s.del ? '' : 'hd0'; o.askDel = () => st({ del: true }); o.noDel = () => st({ del: false }); o.yesDel = () => st({ del: false, acc: false, msg: '' });
['1', '2', '3'].forEach((k) => { o['s' + k] = s['n' + k] ? 'on' : ''; o['a' + k] = String(s['n' + k]); o['t' + k] = () => st({ ['n' + k]: !s['n' + k] }); });
o.code = s.sess ? '7F3K-92QD' : '3KQ8-W4MD'; o.codeLabel = s.sess ? 'Sessione in corso' : 'Ultima sessione, ieri';
o.copy = () => st({ msg: 'Codice copiato.' }); o.msg = s.msg;
o.accText = s.acc ? 'Esempio: senza account' : 'Esempio: con account'; o.toggleAcc = () => st({ acc: !s.acc, del: false });
o.sessText = s.sess ? 'Esempio: senza sessione in corso' : 'Esempio: con sessione in corso'; o.toggleSess = () => st({ sess: !s.sess, msg: '' });
const PAL = { p: [['#2B5F9E', 'Blu'], ['#3E7C59', 'Verde'], ['#6B4FA3', 'Viola'], ['#B5493A', 'Mattone'], ['#C9701F', 'Arancio'], ['#4B5A6B', 'Ardesia']], s: [['#C8A96E', 'Sabbia'], ['#E4A5B5', 'Rosa'], ['#8FC6A8', 'Menta'], ['#8FB1DA', 'Cielo'], ['#B9A5E0', 'Lavanda'], ['#E8C547', 'Giallo']], t: [['#FFFFFF', 'Bianco'], ['#E8C547', 'Giallo'], ['#F08A6B', 'Corallo'], ['#3FB5A8', 'Turchese'], ['#E87CA0', 'Rosa'], ['#1C1713', 'Nero caldo']] };
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), lum = (h) => { const [r, g, b] = rgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const hex = (a) => '#' + a.map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('');
const ens = (h) => { let c = h, n = 0; while ((1.05 / (lum(c) + 0.05)) < 4.5 && n < 12) { c = hex(rgb(c).map((v) => v * 0.9)); n++; } return c; };
const col = { p: s.cp, s: s.cs, t: s.ct }, mk = (k, v) => JSON.stringify({ principale: k === 'p' ? v : col.p, secondario: k === 's' ? v : col.s, terziario: k === 't' ? v : col.t });
['p', 's', 't'].forEach((k) => { o['sw' + k] = PAL[k].map(([c, n]) => ({ c, n, a: String(col[k].toLowerCase() === c.toLowerCase()), on: col[k].toLowerCase() === c.toLowerCase() ? 'on' : '', pay: mk(k, c), h: () => st({ ['c' + k]: c }) })); o['cv' + k] = col[k]; o['ci' + k] = (e) => st({ ['c' + k]: e.target.value }); });
o.colPay = mk('p', col.p); o.resetPay = JSON.stringify({}); o.reset = () => st({ cp: '#2B5F9E', cs: '#C8A96E', ct: '#FFFFFF' });
const pe = ens(col.p); o.ensNote = pe.toLowerCase() !== col.p.toLowerCase() ? 'Il colore principale è stato scurito, per tenere leggibili i testi sui pulsanti.' : '';
o.prevStyle = '--pp:' + pe + ';--ps:' + col.s + ';--pt:' + col.t + ';--pc:#fff;--px2:' + (lum(col.s) > 0.4 ? '#1C1713' : '#fff');
o.admOn = s.adm; o.admText = s.adm ? 'Esempio: senza strumenti del titolare' : 'Esempio: con strumenti del titolare'; o.toggleAdm = () => st({ adm: !s.adm });
o.colLocked = !s.pro; o.colOpen = s.pro; o.sumPe = s.pro ? 'Tre colori scelti da te' : 'Con il Pro e un account'; o.proColText = s.pro ? 'Esempio: colori senza Pro' : 'Esempio: colori con Pro'; o.toggleProCol = () => st({ pro: !s.pro });
return o;
}
}
</script>
</body>
</html>
'''
    sws=[sw('1','Trasferimenti finiti','Ti avvisa quando tutti i file sono arrivati alla regia.'),sw('2','Camera senza collegamento','Ti avvisa se una camera perde il segnale durante la sessione.'),sw('3','Sessione terminata','Ti avvisa quando la regia termina la sessione.')]
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@SW1@':sws[0],'@SW2@':sws[1],'@SW3@':sws[2]}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,860,48,24,40),('Wide',1180,688,36,22,38),('iPad',820,960,24,20,34),('Telefono',390,1150,16,14,28)]
boards={}
for th,row_ in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,h1 in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Impostazioni-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Impostazioni · {lay} · {thn.lower()}',W,H,th,px,hm,h1))
        if lay=='Wide': continue
        boards[fn]={"page":"impostazioni","x":x,"y":row_*(1200+120),"w":W,"h":H,"title":f'Impostazioni · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
