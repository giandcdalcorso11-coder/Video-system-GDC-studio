# Pagina 21 dell'app: Dashboard riservata al titolare (Base / Avanzata) con creazione dei codici invito e permessi a interruttori.
# Uscita: ../../01-home/sorgenti/project/Dashboard-*.dc.html, registrate nel canvas da gen9.py (pagina "dashboard").
import os,json,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
LOGO='<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true" style="color:var(--tx)"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1.2"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg>'
EXTRA=BACK_CSS+'''
.db{display:flex;min-height:@H@px}
.sb{width:240px;flex:none;padding:20px 16px;display:@SBD@;flex-direction:column;gap:6px;border-right:1px solid var(--ln)}
.sb a.lg{display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 18px Jost,sans-serif;letter-spacing:.14em;padding:6px 10px 18px}.sb a.lg span{font-weight:500;color:var(--mu)}
.nv{display:flex;align-items:center;gap:10px;min-height:48px;padding:0 14px;border:0;border-radius:16px;background:none;color:var(--mu);font:600 17px Jost,sans-serif;cursor:pointer;text-align:left}.nv.on{background:var(--pn2);color:var(--tx);box-shadow:inset 0 1px 0 var(--hi)}.nv:hover{color:var(--tx)}
.sb small{margin-top:auto;font-size:15px;line-height:1.4;color:var(--mu);padding:14px 10px 0}
.mn{flex:1;min-width:0;padding:@MP@}
.tp{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;margin-bottom:20px}
.tp h1{font-size:@H1@px;line-height:1.1;font-weight:600}
.tools{display:flex;align-items:center;gap:10px}
.sg{display:flex;padding:4px;border-radius:999px;gap:4px}.sg button{min-height:44px;padding:0 18px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 16px Jost,sans-serif;cursor:pointer}.sg button.on{background:var(--ac);color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.35)}
.tabs{display:@TD@;gap:6px;overflow-x:auto;margin-bottom:18px;padding-bottom:4px}.tabs .nv{flex:none}
.lead{font-size:19px;line-height:1.45;color:var(--mu);max-width:760px;margin-bottom:20px}
.tiles{display:grid;grid-template-columns:repeat(@KC@,1fr);gap:14px}
.tile{border-radius:24px;padding:18px 20px;display:flex;flex-direction:column;gap:4px}.tile b{font:600 34px Jost,sans-serif;font-variant-numeric:tabular-nums}.tile span{font-size:16px;color:var(--mu)}
.pn2{border-radius:28px;padding:22px 24px;margin-top:14px}.pn2 h2{font-size:21px;margin-bottom:12px}
.bars{display:flex;align-items:flex-end;gap:6px;height:120px}.bars i{flex:1;background:var(--acl);opacity:.85;border-radius:5px 5px 2px 2px}
.ls{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}.ls li{display:flex;justify-content:space-between;gap:14px;padding:12px 0;border-top:1px solid var(--ln);font-size:18px}.ls li:first-child{border-top:0}.ls b{font:600 17px Jost,sans-serif;font-variant-numeric:tabular-nums}
.ex{font:500 13px Jost,sans-serif;letter-spacing:.05em;color:var(--mu);margin-top:14px}
.cd{display:grid;grid-template-columns:@CC@;gap:18px;align-items:start}
.fm{border-radius:28px;padding:24px;display:flex;flex-direction:column;gap:16px}.fm h2{font-size:23px}
.fl2{display:flex;flex-direction:column;gap:8px}.fl2>label,.fl2>.lb{font:600 15px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}
.fm .inp,.fm input[type=date],.fm select{letter-spacing:0;width:100%;box-sizing:border-box;flex:none;font-size:18px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}.fm,.perm,.pn2{min-width:0}.fm .inp,.fm input[type=date]{min-width:0}.fm input[type=date]{font-size:16px;padding:0 12px}
.stp{display:flex;align-items:center;gap:8px}.stp button{width:44px;height:44px;border-radius:50%;border:1px solid var(--ln2);background:var(--pn);color:var(--tx);font:600 22px Jost,sans-serif;cursor:pointer}.stp output{min-width:40px;text-align:center;font:600 22px Jost,sans-serif;font-variant-numeric:tabular-nums}
.hrs{display:flex;gap:8px;flex-wrap:wrap}.hrs button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--ln2);background:var(--pn);color:var(--tx);font:600 16px Jost,sans-serif;cursor:pointer}.hrs button.on{background:var(--ac);color:#fff;border-color:transparent}
.perm{border-radius:24px;padding:6px 18px}.perm .pr{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:12px 0;border-top:1px solid var(--ln)}.perm .pr:first-of-type{border-top:0}.pr div{min-width:0}.pr b{display:block;font:600 18px Jost,sans-serif}.pr span{display:block;font-size:15px;line-height:1.35;color:var(--mu)}
.sw{position:relative;flex:none;width:56px;height:44px;border:0;background:none;cursor:pointer;padding:0}.sw::before{content:"";position:absolute;left:0;top:7px;width:56px;height:30px;border-radius:999px;background:var(--ln2);border:1px solid var(--ln3);transition:background .2s}.sw::after{content:"";position:absolute;left:4px;top:11px;width:22px;height:22px;border-radius:50%;background:var(--tx);transition:transform .2s}.sw.on::before{background:var(--ac);border-color:transparent}.sw.on::after{transform:translateX(26px);background:#fff}
.sum{border-radius:22px;padding:14px 18px;font-size:17px;line-height:1.45}.sum b{font-family:Jost,sans-serif}
.cres{border-radius:22px;padding:16px 18px;display:flex;flex-direction:column;gap:10px}.code{font:700 26px Jost,sans-serif;letter-spacing:.1em;word-break:break-all}
.tb2{display:flex;flex-direction:column;gap:0}.tb2 .rw{display:grid;grid-template-columns:@RC@;gap:6px 14px;align-items:center;padding:14px 0;border-top:1px solid var(--ln)}.tb2 .rw:first-child{border-top:0}
.tb2 b{font:600 18px Jost,sans-serif}.tb2 small{display:block;font-size:15px;color:var(--mu)}
.chip{display:inline-block;font:600 14px Jost,sans-serif;border-radius:999px;padding:4px 11px;border:1px solid var(--ln2);background:var(--pn);margin:2px 4px 2px 0}.chip.ok{color:var(--ok)}.chip.er{color:var(--rec)}
.th-dark{--ok:#8FD0A5}.th-light{--ok:#2F6B45}
.rv{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.rv button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--ln2);background:var(--pn);color:var(--tx);font:600 15px Jost,sans-serif;cursor:pointer}.rv button.dg{color:var(--rec);border-color:var(--rec)}
.srch{display:flex;gap:10px}.srch .inp{letter-spacing:0;flex:1;font-size:18px}
.tm{list-style:none;margin:0;padding:0 0 0 18px;border-left:2px solid var(--ln2);display:flex;flex-direction:column;gap:12px}.tm li{position:relative;font-size:17px;line-height:1.4}.tm li::before{content:"";position:absolute;left:-25px;top:7px;width:10px;height:10px;border-radius:50%;background:var(--acl)}.tm li.er::before{background:var(--rec)}.tm time{font:600 15px Jost,sans-serif;color:var(--mu);margin-right:8px;font-variant-numeric:tabular-nums}
.cps{display:grid;grid-template-columns:repeat(@KC@,1fr);gap:10px}.cps div{border:1px solid var(--ln2);border-radius:16px;padding:10px 12px;background:var(--pn)}.cps b{display:block;font:600 16px Jost,sans-serif}.cps span{font-size:15px;color:var(--mu)}
.hd{display:@HD@;align-items:center;justify-content:space-between;gap:12px;height:60px;margin:14px 14px 0;padding:0 14px 0 20px;border-radius:999px}.hd a.lg{display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;font:700 17px Jost,sans-serif;letter-spacing:.14em}.hd a.lg span{font-weight:500;color:var(--mu)}
'''
def build(name,W,H,theme,lay):
    cfg={'PC':dict(SBD='flex',TD='none',HD='none',MP='28px 36px 56px',H1=34,KC=5,CC='minmax(0,540px) minmax(0,1fr)',RC='1.3fr 1fr 1fr 1.4fr'),
         'iPad':dict(SBD='none',TD='flex',HD='flex',MP='20px 28px 48px',H1=30,KC=3,CC='minmax(0,1fr)',RC='1fr 1fr'),
         'Telefono':dict(SBD='none',TD='flex',HD='flex',MP='16px 16px 40px',H1=26,KC=2,CC='minmax(0,1fr)',RC='1fr')}[lay]
    gl='<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><rect x="3" y="3" width="6" height="14" rx="1.5" fill="currentColor"/><rect x="11" y="3" width="6" height="8" rx="1.5" fill="currentColor"/></svg>'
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
<header class="hd gl">@BACK@<div class="tools"><button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></header>
<div class="db">
<nav class="sb gl" aria-label="Sezioni" style="margin:14px 0 14px 14px;border-radius:28px;border:1px solid var(--ln2)">@BACK@
<button class="nv {{nPan}}" onClick="{{goPan}}">Panoramica</button><button class="nv {{nCod}}" onClick="{{goCod}}">Codici invito</button><sc-if value="{{isAdv}}" hint-placeholder-val="{{ false }}"><button class="nv {{nUte}}" onClick="{{goUte}}">Utenti e sessioni</button></sc-if>
<small>Solo conteggi ed eventi tecnici. Mai il contenuto dei video. Ogni consultazione è registrata.</small></nav>
<main class="mn">
<div class="tp"><h1>{{h1}}</h1><div class="tools"><div class="sg gl" role="group" aria-label="Modalità"><button class="{{mBase}}" onClick="{{setBase}}">Base</button><button class="{{mAdv}}" onClick="{{setAdv}}">Avanzata</button></div><button class="tdot gl {{themeDot}}" style="display:@SBD@" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button></div></div>
<div class="tabs" role="tablist"><button class="nv {{nPan}}" onClick="{{goPan}}">Panoramica</button><button class="nv {{nCod}}" onClick="{{goCod}}">Codici invito</button><sc-if value="{{isAdv}}" hint-placeholder-val="{{ false }}"><button class="nv {{nUte}}" onClick="{{goUte}}">Utenti e sessioni</button></sc-if></div>

<sc-if value="{{tPan}}" hint-placeholder-val="{{ false }}">
<p class="lead">Come va l’app, in numeri. Solo conteggi: nessun contenuto dei video e nessun dato personale oltre all’email di chi si iscrive.</p>
<div class="tiles"><div class="tile gl"><b>128</b><span>Iscritti in totale</span></div><div class="tile gl"><b>14</b><span>Nuovi negli ultimi 7 giorni</span></div><div class="tile gl"><b>23</b><span>Sessioni oggi</span></div><div class="tile gl"><b>2,8</b><span>Camere per sessione, in media</span></div><div class="tile gl"><b>1.940</b><span>Minuti registrati in 7 giorni</span></div></div>
<div class="pn2 gl"><h2>Sessioni al giorno, ultimi 14 giorni</h2><div class="bars" role="img" aria-label="Sessioni al giorno: da 6 a 31"><i style="height:30%"></i><i style="height:42%"></i><i style="height:38%"></i><i style="height:55%"></i><i style="height:48%"></i><i style="height:26%"></i><i style="height:22%"></i><i style="height:60%"></i><i style="height:72%"></i><i style="height:66%"></i><i style="height:84%"></i><i style="height:90%"></i><i style="height:58%"></i><i style="height:74%"></i></div></div>
<div class="pn2 gl"><h2>Errori principali</h2><ul class="ls"><li><span>Collegamento di una camera perso</span><b>12</b></li><li><span>Trasferimento interrotto</span><b>5</b></li><li><span>Permesso della fotocamera negato</span><b>4</b></li></ul></div>
<sc-if value="{{isAdv}}" hint-placeholder-val="{{ false }}"><div class="pn2 gl"><h2>Ultimo accesso</h2><ul class="ls"><li><span>Chiara M.</span><b>2 ore fa</b></li><li><span>Pass ospite (escape room)</span><b>ieri</b></li><li><span>Luca B.</span><b>3 giorni fa</b></li></ul></div></sc-if>
<p class="ex">Dati di esempio, solo per il mockup.</p>
</sc-if>

<sc-if value="{{tCod}}" hint-placeholder-val="{{ true }}">
<p class="lead">Crea un codice invito: chi lo inserisce in “Hai un codice invito?” ottiene un pass a ore. Il pass parte dal primo uso del codice e può fare solo quello che attivi qui sotto.</p>
<div class="cd">
<section class="fm gl" aria-label="Nuovo codice">
<h2 class="j">Nuovo codice</h2>
<div class="fl2"><label for="lab">Per chi</label><input id="lab" class="inp" type="text" placeholder="Es. escape room di prova"></div>
<div class="fl2"><span class="lb">Durata del pass</span><div class="hrs" role="group" aria-label="Durata del pass"><button class="{{h6}}" onClick="{{set6}}">6 ore</button><button class="{{h12}}" onClick="{{set12}}">12 ore</button><button class="{{h24}}" onClick="{{set24}}">24 ore</button><button class="{{h48}}" onClick="{{set48}}">48 ore</button></div></div>
<div class="two"><div class="fl2"><label for="exp">Da usare entro</label><input id="exp" class="inp" type="date" value="2026-12-22"></div><div class="fl2"><span class="lb">Usi massimi</span><div class="stp"><button aria-label="Meno usi" onClick="{{usesDown}}">−</button><output>{{uses}}</output><button aria-label="Più usi" onClick="{{usesUp}}">+</button></div></div></div>
<div class="fl2"><span class="lb">Cosa può fare chi lo usa</span>
<div class="sg gl" role="group" aria-label="Profilo dei permessi" style="flex-wrap:wrap"><button class="{{pr1}}" onClick="{{setProva}}">Prova</button><button class="{{pr2}}" onClick="{{setStd}}">Standard</button><button class="{{pr3}}" onClick="{{setFull}}">Completo</button><button class="{{pr4}}" onClick="{{noop}}">Personalizzato</button></div>
<div class="perm gl">
<div class="pr"><div><b>Numero camere</b><span>Quante camere al massimo nella stessa sessione.</span></div><div class="stp"><button aria-label="Meno camere" onClick="{{camDown}}">−</button><output>{{cams}}</output><button aria-label="Più camere" onClick="{{camUp}}">+</button></div></div>
<div class="pr"><div><b>Qualità alta</b><span>Risoluzione e bitrate massimi.</span></div><button class="sw {{sQual}}" role="switch" aria-checked="{{aQual}}" aria-label="Qualità alta" onClick="{{tQual}}"></button></div>
<div class="pr"><div><b>Rallentatore 2× (in sviluppo), time-lapse e scatto perpetuo</b><span>Modalità speciali di ripresa.</span></div><button class="sw {{sSlow}}" role="switch" aria-checked="{{aSlow}}" aria-label="Slow-mo e time-lapse" onClick="{{tSlow}}"></button></div>
<div class="pr"><div><b>Trasferire i file</b><span>Portare i file nella cartella del PC.</span></div><button class="sw {{sFile}}" role="switch" aria-checked="{{aFile}}" aria-label="Trasferire i file" onClick="{{tFile}}"></button></div>
<div class="pr" data-soon="cloud"><div><b>Copia online</b><span>Cloud per 7 giorni (in arrivo).</span></div><button class="sw {{sCloud}}" role="switch" aria-checked="{{aCloud}}" aria-label="Copia online" onClick="{{tCloud}}"></button></div>
</div></div>
<div class="sum gl"><b>Il pass darà:</b> {{summary}}</div>
<button class="btn p" onClick="{{create}}">Crea codice</button>
<sc-if value="{{created}}" hint-placeholder-val="{{ false }}"><div class="cres gl" role="status"><span class="mut" style="font-size:16px">Codice creato. Si vede solo adesso: poi resta salvato in forma protetta.</span><div class="code">{{newCode}}</div><div class="rv"><button onClick="{{copyCode}}">{{copyText}}</button></div></div></sc-if>
</section>
<section class="fm gl" aria-label="Codici creati"><h2 class="j">Codici creati</h2>
<div class="tb2">
<div class="rw"><div><b>Escape room di prova</b><small>GDC-••••-•• · 12 ore · usi 2 di 5</small></div><div><span class="chip {{stCls}}">{{stText}}</span></div><div><span class="chip">Regia</span><span class="chip">4 camere</span><span class="chip">Qualità alta</span></div><div class="rv"><sc-if value="{{canAsk}}" hint-placeholder-val="{{ true }}"><button class="dg" onClick="{{ask}}">Revoca</button></sc-if><sc-if value="{{asking}}" hint-placeholder-val="{{ false }}"><button class="dg" onClick="{{yes}}">Sì, revoca</button><button onClick="{{no}}">No</button></sc-if></div></div>
<div class="rw"><div><b>Go-kart, giornata test</b><small>GDC-••••-•• · 24 ore · usi 5 di 5</small></div><div><span class="chip">Esaurito</span></div><div><span class="chip">Regia</span><span class="chip">8 camere</span><span class="chip">Tutto</span></div><div></div></div>
<div class="rw"><div><b>Bar, serata</b><small>GDC-••••-•• · 6 ore · scaduto il 1 dic</small></div><div><span class="chip er">Scaduto</span></div><div><span class="chip">Camere</span><span class="chip">2 camere</span></div><div></div></div>
</div>
<p class="ex">Dati di esempio. La revoca ferma i nuovi usi; i pass già partiti finiscono alla loro scadenza.</p>
</section>
</div>
</sc-if>

<sc-if value="{{tUte}}" hint-placeholder-val="{{ false }}">
<p class="lead">Strumento di assistenza: cerca un utente o una sessione e guarda cosa è successo. Vedi solo eventi tecnici.</p>
<div class="srch"><label for="q" style="position:absolute;left:-9999px">Cerca</label><input id="q" class="inp" type="search" placeholder="Email dell’utente o codice della sessione"><button class="btn p">Cerca</button></div>
<div class="sg gl" role="group" aria-label="Esempio di ricerca" style="margin-bottom:12px;flex-wrap:wrap"><button class="{{qAcc}}" onClick="{{setAcc}}">Esempio: email</button><button class="{{qAnon}}" onClick="{{setAnon}}">Esempio: codice sessione</button></div>
<sc-if value="{{isAcc}}" hint-placeholder-val="{{ true }}"><div class="pn2 gl"><h2>Chiara M.</h2><ul class="ls"><li><span>Iscritta il</span><b>3 dicembre</b></li><li><span>Ultimo accesso</span><b>2 ore fa</b></li><li><span>Browser e app</span><b>Chrome 131 su Windows · app r58</b></li><li><span>Pass</span><b>Nessuno attivo</b></li></ul></div></sc-if>
<sc-if value="{{isAnon}}" hint-placeholder-val="{{ false }}"><div class="pn2 gl"><h2>Utente senza account</h2><ul class="ls"><li><span>Chi è</span><b>Anonimo: nessuna email, trovato dal codice sessione</b></li><li><span>Browser e app</span><b>Safari 18 su iPhone · app r58</b></li><li><span>Pass</span><b>Pass a ore da 12 ore, in corso</b></li><li><span>Registro tecnico</span><b>Conservato per il periodo stabilito, poi cancellato</b></li></ul></div></sc-if>
<div class="pn2 gl"><h2>Sessione 7F3K-92QD · 41 minuti</h2><h3 class="j" style="font-size:16px;margin:4px 0 8px;color:var(--mu)">Collegamenti e trasferimenti</h3><div class="cps"><div><b>Camera 1</b><span>collegata · 62 ms</span></div><div><b>Camera 2</b><span>collegata · 88 ms</span></div><div><b>Camera 3</b><span>persa e ripresa</span></div><div><b>Trasferimenti</b><span>3 di 3 completati</span></div></div></div>
<div class="pn2 gl"><h2>Cronologia</h2><ul class="tm"><li><time>14:02</time>Camera 2 collegata</li><li><time>14:07</time>REC avviato su 3 camere</li><li class="er"><time>14:19</time>Camera 3: nessun dato per 25 secondi</li><li><time>14:19</time>Ripresa automatica in un nuovo file</li><li><time>14:43</time>Trasferimento della camera 2 completato, controllo CRC riuscito</li></ul></div>
<p class="ex">Dati di esempio, solo per il mockup.</p>
</sc-if>
</main></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { theme: '@THEME@', sys: 'dark', adv: false, tab: 'cod', hrs: 6, uses: 5, regia: true, cam: true, cams: 4, qual: true, slow: false, file: true, cloud: false, prof: false, created: false, code: '', copied: false, rev: 0, anon: false };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, on = (b) => b ? 'on' : '';
const T = (k) => () => this.setState({ [k]: !s[k], created: false });
const P = { regia: true, cam: true, cams: 2, qual: false, slow: false, file: true, cloud: false, prof: false };
const preset = (o) => () => this.setState({ ...o, created: false });
const is = (o) => Object.keys(o).every((k) => s[k] === o[k]);
const PS = { regia: true, cam: true, cams: 4, qual: true, slow: false, file: true, cloud: false, prof: false }, PF = { regia: true, cam: true, cams: 8, qual: true, slow: true, file: true, cloud: true, prof: true };
const p1 = is(P), p2 = is(PS), p3 = is(PF), p4 = !(p1 || p2 || p3);
const parts = []; parts.push('fino a ' + s.cams + ' camere insieme'); if (s.qual) parts.push('qualità alta'); if (s.slow) parts.push('rallentatore 2× e time-lapse'); if (s.file) parts.push('trasferire i file'); if (s.cloud) parts.push('copia online');
const A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', rnd = () => { let r = ''; for (let i = 0; i < 4; i++) r += A[Math.floor(Math.random() * A.length)]; return r; };
const titles = { pan: 'Panoramica', cod: 'Codici invito', ute: 'Utenti e sessioni' };
return {
cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro',
cycleTheme: () => this.setState({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }),
qAcc: s.anon ? '' : 'on', qAnon: s.anon ? 'on' : '', isAcc: !s.anon, isAnon: s.anon, setAcc: () => this.setState({ anon: false }), setAnon: () => this.setState({ anon: true }), isAdv: s.adv, mBase: s.adv ? '' : 'on', mAdv: s.adv ? 'on' : '',
setBase: () => this.setState({ adv: false, tab: s.tab === 'ute' ? 'pan' : s.tab }), setAdv: () => this.setState({ adv: true }),
tPan: s.tab === 'pan', tCod: s.tab === 'cod', tUte: s.tab === 'ute' && s.adv,
nPan: on(s.tab === 'pan'), nCod: on(s.tab === 'cod'), nUte: on(s.tab === 'ute'),
goPan: () => this.setState({ tab: 'pan' }), goCod: () => this.setState({ tab: 'cod' }), goUte: () => this.setState({ tab: 'ute' }),
h1: titles[s.tab] + (s.adv ? ' · Avanzata' : ''),
h6: on(s.hrs === 6), h12: on(s.hrs === 12), h24: on(s.hrs === 24), h48: on(s.hrs === 48),
set6: () => this.setState({ hrs: 6, created: false }), set12: () => this.setState({ hrs: 12, created: false }), set24: () => this.setState({ hrs: 24, created: false }), set48: () => this.setState({ hrs: 48, created: false }),
uses: s.uses, usesUp: () => this.setState({ uses: Math.min(50, s.uses + 1), created: false }), usesDown: () => this.setState({ uses: Math.max(1, s.uses - 1), created: false }),
cams: s.cams, camUp: () => this.setState({ cams: Math.min(8, s.cams + 1), created: false }), camDown: () => this.setState({ cams: Math.max(1, s.cams - 1), created: false }),
sRegia: on(s.regia), aRegia: String(s.regia), tRegia: T('regia'), sCam: on(s.cam), aCam: String(s.cam), tCam: T('cam'), sQual: on(s.qual), aQual: String(s.qual), tQual: T('qual'), sSlow: on(s.slow), aSlow: String(s.slow), tSlow: T('slow'), sFile: on(s.file), aFile: String(s.file), tFile: T('file'), sCloud: on(s.cloud), aCloud: String(s.cloud), tCloud: T('cloud'), sProf: on(s.prof), aProf: String(s.prof), tProf: T('prof'),
pr1: on(p1), pr2: on(p2), pr3: on(p3), pr4: on(p4), setProva: preset(P), setStd: preset(PS), setFull: preset(PF), noop: () => {},
summary: (parts.length ? parts.join(', ') : 'niente: attiva almeno un permesso') + ', per ' + s.hrs + ' ore dal primo uso, al massimo ' + s.uses + (s.uses === 1 ? ' volta.' : ' volte.'),
create: () => this.setState({ created: true, copied: false, code: 'GDC-' + rnd() + '-' + rnd() }), created: s.created, newCode: s.code,
copyText: s.copied ? 'Copiato' : 'Copia il codice', copyCode: () => { try { navigator.clipboard.writeText(s.code).catch(() => {}); } catch (e) {} this.setState({ copied: true }); },
stCls: s.rev === 2 ? 'er' : 'ok', stText: s.rev === 2 ? 'Revocato' : 'Attivo', canAsk: s.rev === 0, asking: s.rev === 1,
ask: () => this.setState({ rev: 1 }), yes: () => this.setState({ rev: 2 }), no: () => this.setState({ rev: 0 })
};
}
}
</script>
</body>
</html>
'''
    rep={'@BACK@':BACK_HTML,'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@LOGO@':LOGO,'@THEME@':theme}
    for k,v in cfg.items(): rep['@'+k+'@']=str(v)
    for k,v in rep.items(): page=page.replace(k,v)
    page=page.replace('@GL@',gl)
    return page
LAY=[('PC',1440,1500),('iPad',820,2200),('Telefono',390,3000)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Dashboard-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Dashboard · {lay} · {thn.lower()}',W,H,th,lay))
        boards[fn]={"page":"dashboard","x":x,"y":row*(3000+120),"w":W,"h":H,"title":f'Dashboard del titolare · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
