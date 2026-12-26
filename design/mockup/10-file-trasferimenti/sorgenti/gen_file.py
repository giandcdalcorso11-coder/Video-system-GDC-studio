# Pagina 9 dell'app: File e trasferimenti (destinazione, modo, avanzamento per clip, segnali per il montaggio).
# Uscita: ../../01-home/sorgenti/project/File-*.dc.html, registrate nel canvas da gen9.py (pagina "file").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
_ag=open(os.path.join(HERE,'../../08-aggiungi-camera/sorgenti/gen_aggiungi.py')).read()
SW=re.search(r"\.sw\{position:relative.*?\n",_ag).group(0)
EXTRA=BACK_CSS+ACC_CSS+SW+'''
.pg2{padding:18px var(--px) 60px;display:flex;flex-direction:@DIR@;gap:20px;align-items:flex-start}
.mainc{flex:1;min-width:0;display:flex;flex-direction:column;gap:14px;width:100%}.side{display:flex;flex-direction:column;gap:14px;width:@SIDEW@;max-width:100%;flex:none}
.pg2 h1{font-size:var(--h1);font-weight:600;line-height:1.1}.pg2 h2{font-size:22px;font-weight:600}.sb2{font-size:18px;color:var(--mu);margin:0}
.card{border-radius:28px;padding:20px;display:flex;flex-direction:column;gap:12px}
.bar2{height:10px;border-radius:5px;background:var(--ln2);overflow:hidden}.bar2 i{display:block;height:100%;border-radius:5px;background:var(--acl);transition:width .6s}.bar2.ok i{background:var(--ok)}
@media (prefers-reduced-motion:reduce){.bar2 i{transition:none}}
.sum{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font:600 18px Jost,sans-serif}.sum span:last-child{color:var(--mu);font-weight:500}
.acts{display:flex;gap:8px;flex-wrap:wrap}.ckb{flex:none;width:44px;height:44px;margin:-10px 0 -10px -10px;border:0;background:none;cursor:pointer;position:relative;vertical-align:middle}.ckb::before{content:"";position:absolute;left:10px;top:10px;width:24px;height:24px;border-radius:8px;border:2px solid var(--ln2);box-sizing:border-box}.ckb.on::before{background:var(--ac,#2B5F9E);border-color:var(--ac,#2B5F9E)}.ckb.on::after{content:"";position:absolute;left:18px;top:14px;width:6px;height:12px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}.avv{margin:0;font:600 17px Jost,sans-serif;padding:10px 14px;border-radius:14px;border:1.5px solid currentColor}.avv.ok{color:var(--ok)}.avv.wr{color:#B7791F}.avv:empty{display:none}.icf{border:1.5px solid var(--rec);border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:10px;font-size:16px}.icf.hd0{display:none!important}.old{font:600 12px Jost,sans-serif;letter-spacing:.04em;text-transform:uppercase;font-style:normal;color:var(--mu);border:1.5px solid currentColor;border-radius:999px;padding:1px 8px;white-space:nowrap}.fr{position:relative}.fr .nm{padding-right:46px}.dots{position:absolute;right:-6px;top:4px;width:44px;height:44px;border:0;background:none;color:var(--mu);cursor:pointer;border-radius:50%}.dots[aria-expanded=true]{background:rgba(127,127,127,.18);color:var(--tx)}.cm2{position:absolute;right:0;top:48px;z-index:6;min-width:250px;max-width:92%;border-radius:18px;padding:6px;display:flex;flex-direction:column;box-shadow:0 12px 32px rgba(0,0,0,.18)}.th-light .cm2{background:#FFFDF8}.th-dark .cm2{background:#1E2631}.cm2 button{min-height:44px;text-align:left;border:0;background:none;color:var(--tx);font:600 16px Jost,sans-serif;padding:0 14px;border-radius:12px;cursor:pointer}.cm2 button:hover{background:rgba(127,127,127,.15)}.fr .st.wr{color:#B7791F}.fsv{flex:none;width:24px;height:24px;margin-right:10px;vertical-align:middle;color:var(--ok)}.sel2{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}.sel2 .lk{min-height:44px}.bsm.dis,.bsm[aria-disabled=true]{opacity:.45;cursor:not-allowed}
.cg{font:700 14px Jost,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mu);margin:8px 0 0}
.fr{display:flex;flex-direction:column;gap:6px;padding:12px 4px;border-top:1px solid var(--ln)}.fr:first-child{border-top:0}
.fr .nm{font:600 16px Jost,sans-serif;word-break:break-all}.fr .st{display:flex;justify-content:space-between;gap:10px;align-items:center;flex-wrap:wrap;font-size:16px;color:var(--mu)}.fr .st.ok{color:var(--ok)}
.pl3{display:flex;padding:4px;border-radius:999px;gap:4px;flex-wrap:wrap;border:1px solid var(--ln2)}.pl3 button{min-height:44px;padding:0 14px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 15px Jost,sans-serif;cursor:pointer}.pl3 button.on{background:var(--ac);color:#fff}
.swr{display:flex;align-items:center;justify-content:space-between;gap:12px;font:600 17px Jost,sans-serif;min-height:44px}.swr small{display:block;font:500 15px "Times New Roman",serif;color:var(--mu)}
.bsm{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 15px Jost,sans-serif;cursor:pointer}.bsm.p{background:var(--ac);color:#fff;border-color:transparent}
.ban{border:1px solid var(--rec);border-radius:18px;padding:12px 14px;font-size:17px;line-height:1.4;display:flex;flex-direction:column;gap:8px}
.chp{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;font:600 15px Jost,sans-serif;border:1px solid var(--ln2);align-self:flex-start}.chp i{width:9px;height:9px;border-radius:50%;background:var(--ok)}
.pth{font:600 17px Jost,sans-serif;word-break:break-word}
.th-dark{--ok:#8FD0A5;--rec:#E5484D}.th-light{--ok:#2F6B45;--rec:#C62A2F}
.hd{margin-bottom:0}
'''
ROWS='''<sc-for list="{{rows}}" as="r"><sc-if value="{{r.h}}" hint-placeholder-val="{{ false }}"><p class="cg">{{r.ct}}</p></sc-if><div class="fr" data-ciak-clip="{{r.id}}"><sc-if value="{{r.menu}}" hint-placeholder-val="{{ false }}"><button class="dots" aria-haspopup="menu" aria-expanded="{{r.mx}}" aria-controls="{{r.mid}}" aria-label="Altre azioni per {{r.fn}}" data-ciak-action="menu-clip" data-ciak-locale onClick="{{r.mt}}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="19" cy="12" r="1.8" fill="currentColor"/></svg></button></sc-if><sc-if value="{{r.mo}}" hint-placeholder-val="{{ false }}"><div id="{{r.mid}}" class="cm2 gl" role="menu" aria-label="Azioni per {{r.fn}}"><sc-if value="{{r.mSv}}" hint-placeholder-val="{{ false }}"><button role="menuitem" data-ciak-action="scarica-di-nuovo" data-ciak-locale data-ciak-payload='{{r.p1}}' onClick="{{r.mc}}">{{r.l1}}</button><sc-if value="{{cartOk}}" hint-placeholder-val="{{ true }}"><button role="menuitem" data-ciak-action="scarica-di-nuovo" data-ciak-locale data-ciak-payload='{{r.p2}}' onClick="{{r.mc}}">{{r.l2}}</button><button role="menuitem" data-ciak-action="scarica-di-nuovo" data-ciak-locale data-ciak-payload='{{r.p3}}' onClick="{{r.mc}}">{{r.l3}}</button></sc-if></sc-if><sc-if value="{{r.mTr}}" hint-placeholder-val="{{ false }}"><button role="menuitem" data-ciak-action="trasferisci-clip" data-ciak-locale data-ciak-payload='{{r.p0}}' onClick="{{r.mc}}">Trasferisci ora</button><button role="menuitem" data-ciak-action="elimina-clip" data-ciak-locale data-ciak-payload='{{r.p0}}' onClick="{{r.mc}}">Elimina dalla camera</button></sc-if></div></sc-if><span class="nm"><sc-if value="{{r.sv}}" hint-placeholder-val="{{ false }}"><button class="ckb {{r.ck}}" role="checkbox" aria-checked="{{r.ac}}" aria-label="Salva {{r.fn}} in galleria" onClick="{{r.tk}}"></button></sc-if><sc-if value="{{r.icG}}" hint-placeholder-val="{{ false }}"><svg class="fsv" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="14" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="10.5" r="1.6" fill="currentColor"/><path d="M4 17l5-4.5 3.5 3 3-2.5 4.5 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></sc-if><sc-if value="{{r.icC}}" hint-placeholder-val="{{ false }}"><svg class="fsv" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></sc-if>{{r.fn}}<sc-if value="{{r.old}}" hint-placeholder-val="{{ false }}"> <em class="old">sessione precedente</em></sc-if></span><div class="st {{r.sc}}"><span>{{r.ss}} · {{r.sz}}</span><sc-if value="{{r.b}}" hint-placeholder-val="{{ false }}"><button class="bsm" onClick="{{r.go}}">Invia ora</button></sc-if></div><sc-if value="{{r.r}}" hint-placeholder-val="{{ false }}"><div class="bar2"><i style="width:{{r.w}}%"></i></div></sc-if></div></sc-for><sc-if value="{{noRows}}" hint-placeholder-val="{{ false }}"><p class="sb2">Nessun file ancora. Appena una camera finisce di registrare, la clip compare qui.</p></sc-if>'''
def build(name,W,H,theme,px,hm,h1,cols,sidew):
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
<main class="pg2">
<div class="mainc">
<h1>File e trasferimenti</h1><p class="sb2">Sessione del 9 dicembre</p>
<section class="card gl" aria-label="Avanzamento">
<div class="sum"><span>{{doneT}}</span><span>{{gbT}}</span></div>
<div class="bar2 {{allOk}}" role="progressbar" aria-label="Avanzamento totale" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{{pct}}"><i style="width:{{pct}}%"></i></div>
<p class="sb2" style="font-size:16px">{{etaT}}</p><p class="avv {{avvCls}}" role="status" aria-live="polite" data-ciak-bind="trasferimenti-avviso">{{avvT}}</p>
<sc-if value="{{disk}}" hint-placeholder-val="{{ false }}"><div class="ban" role="alert"><span><strong>La cartella non risponde.</strong> Disco scollegato o pieno: i trasferimenti sono in pausa e ripartono da soli appena torna disponibile. I file restano sempre sulla camera finché non sono arrivati e controllati.</span><div class="acts"><button class="bsm p" onClick="{{fixDisk}}">Riprova adesso</button></div></div></sc-if>
<div class="acts"><button class="bsm p" onClick="{{toggleRun}}">{{runText}}</button><button class="bsm {{startCls}}" aria-disabled="{{startDis}}" onClick="{{startAll}}">{{startT}}</button><button class="bsm {{anCls}}" aria-expanded="{{anX}}" aria-controls="cfan" style="color:var(--rec)" onClick="{{askAn}}">Annulla trasferimenti</button><button class="bsm {{elCls}}" aria-disabled="{{elDis}}" style="color:var(--rec)" onClick="{{noop}}">Elimina i file non trasferiti</button><button class="bsm" onClick="{{breakDisk}}">{{diskText}}</button></div><div id="cfan" class="icf {{cfAn}}" role="alert"><span><strong>Annullare i trasferimenti?</strong> I file non ancora arrivati restano sulle camere.</span><div class="acts"><button class="bsm p" onClick="{{yesAn}}">Sì, annulla</button><button class="bsm" onClick="{{noAn}}">No</button></div></div><p class="sb2 {{startNote}}" style="font-size:16px">Con «Tieni sulle camere» i file restano sulle camere: «Avvia trasferimenti» toglie questa modalità e li fa partire.</p>
</section>
<section class="card gl" aria-label="Clip">
@ROWS@
</section>
</div>
<div class="side">
<section class="card gl" aria-label="Dove vanno i file"><h2>Dove vanno i file</h2>
<div class="pl3" role="group" aria-label="Destinazione"><button class="{{dF}}" aria-pressed="{{adF}}" onClick="{{setF}}">Cartella della regia</button><button class="{{dM}}" aria-pressed="{{adM}}" onClick="{{setM}}">Memoria del dispositivo</button></div>
<sc-if value="{{isF}}" hint-placeholder-val="{{ true }}"><span class="pth">Documenti › Ciak › 9 dicembre</span><span class="chp"><i></i>Cartella pronta · prova riuscita</span><div class="acts"><button class="bsm" onClick="{{noop}}">Cambia cartella</button></div></sc-if>
<sc-if value="{{isM}}" hint-placeholder-val="{{ false }}"><span class="pth">In attesa di Salva · 0,8 di 1,5 GB</span><p class="sb2" style="font-size:16px">Su iPad e Safari i file restano nella memoria finché non tocchi Salva. Il tetto è 1,5 GB.</p><p class="sb2 {{nsCls}}" style="font-size:16px;color:#B7791F;font-weight:600" role="status">{{nsT}}</p><p class="sb2 {{savCls}}" style="font-size:16px">{{savNT}}</p><div class="{{svBlk}}"><div class="sel2"><button class="lk" onClick="{{selAll}}">{{selLabel}}</button></div><div class="acts"><button class="bsm p {{saveCls}}" aria-disabled="{{saveDis}}" onClick="{{saveGo}}">{{saveT}}</button></div><p class="sb2" style="font-size:16px">{{shareT}}</p></div></sc-if>
</section>
<section class="card gl" aria-label="Quando partono"><h2>Quando partono</h2>
<div class="pl3" role="group" aria-label="Modo dei trasferimenti"><button class="{{mA}}" aria-pressed="{{amA}}" onClick="{{setA}}">Automatico</button><button class="{{mM}}" aria-pressed="{{amM}}" onClick="{{setMn}}">Manuale</button><button class="{{mT}}" aria-pressed="{{amT}}" onClick="{{setT}}">Tieni sulle camere</button></div>
<p class="sb2" style="font-size:16px">{{modeNote}}</p>
<div class="swr"><span>Elimina dalla camera dopo il controllo<small>La camera tiene solo ciò che non è ancora arrivato.</small></span><button class="sw {{sDel}}" role="switch" aria-checked="{{aDel}}" aria-label="Elimina dalla camera dopo il controllo" onClick="{{tDel}}"></button></div>
<div class="swr"><span>Anteprima durante i trasferimenti<small>Può rallentare i file.</small></span><button class="sw {{sPrev}}" role="switch" aria-checked="{{aPrev}}" aria-label="Anteprima durante i trasferimenti" onClick="{{tPrev}}"></button></div>
</section>
<section class="card gl" aria-label="Percorso dei file"><h2>Percorso dei file</h2>
<div class="pl3" role="group" aria-label="Percorso dei file, per tutte le camere"><button class="{{rA}}" aria-pressed="{{arA}}" onClick="{{setRA}}">Automatico</button><button class="{{rD}}" aria-pressed="{{arD}}" onClick="{{setRD}}">Solo diretto</button><button class="{{rR}}" aria-pressed="{{arR}}" onClick="{{setRR}}">Sempre tramite relay</button></div>
<p class="sb2" style="font-size:16px">{{routeNote}}</p><span class="chp"><i></i>{{routeNow}}</span>
</section>
<section class="card gl" aria-label="Segnali per il montaggio"><h2>Segnali per il montaggio</h2><p class="sb2" style="font-size:16px">3 punti segnati con “Segna”. Restano dentro la clip di ogni camera che registrava.</p><div class="acts"><button class="bsm" onClick="{{noop}}">Esporta CSV</button></div></section>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
CL = [{ c: 1, n: 'Camera1_Intervista_2026-12-09_18-02-11.mp4', g: 1.4 }, { c: 1, n: 'Camera1_Intervista_2026-12-09_18-20-45.mp4', g: 0.9 }, { c: 2, n: 'Camera2_Intervista_2026-12-09_18-02-14.mp4', g: 1.1 }, { c: 3, n: 'Camera3_Intervista_2026-12-09_18-02-12.mp4', g: 0.6 }, { c: 4, n: 'Camera4_Intervista_2026-12-09_18-03-30.mp4', g: 0.5 }];
state = { anAsk: false, menu: -1, saved: [], unsel: [], p: [100, 62, 18, 0, 100], dest: 'F', mode: 'A', route: 'A', run: true, disk: false, del: false, prev: true, theme: '@THEME@', sys: 'dark' };
timer = null;
componentWillUnmount() { if (this.timer) clearInterval(this.timer); }
componentDidMount() { this.timer = setInterval(() => this.tick(), 800); try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
active(p) { const cams = []; this.CL.forEach((c, i) => { if (p[i] < 100 && !cams.some((a) => a.c === c.c)) cams.push({ c: c.c, i }); }); return cams.slice(0, 2).map((a) => a.i); }
tick() { const s = this.state; if (!s.run || s.disk || s.mode === 'T') return; const p = s.p.slice(); this.active(p).forEach((i) => { p[i] = Math.min(100, p[i] + 4); }); this.setState({ p }); }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u), CL = this.CL;
const act = this.active(s.p); const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
const gb = CL.reduce((a, c, i) => a + c.g * s.p[i] / 100, 0), tot = CL.reduce((a, c) => a + c.g, 0), done = s.p.filter((v) => v >= 100).length, pct = Math.round(gb / tot * 100), f = (x) => x.toFixed(1).replace('.', ',');
o.doneT = done + ' di ' + CL.length + ' clip trasferite'; o.gbT = f(gb) + ' GB di ' + f(tot) + ' GB'; o.pct = pct; o.allOk = done === CL.length ? 'ok' : '';
o.etaT = done === CL.length ? 'Tutto arrivato e controllato.' : s.mode === 'T' ? 'I file restano sulle camere: si scaricano dopo.' : s.disk ? 'In pausa: la cartella non risponde.' : s.run ? 'Mancano circa ' + Math.max(1, Math.round((tot - gb) * 1.2)) + ' min · fino a 2 camere insieme' : 'In pausa.';
o.disk = s.disk; o.fixDisk = () => st({ disk: false }); o.breakDisk = () => st({ disk: !s.disk }); o.diskText = s.disk ? 'Esempio: il disco torna' : 'Esempio: disco pieno';
o.runText = s.run ? 'Pausa' : 'Riprendi'; o.toggleRun = () => st({ run: !s.run }); o.isManual = s.mode === 'M'; o.avvT = done === CL.length ? 'Trasferimenti completati' : 'Mancano ' + (CL.length - done) + ' file da trasferire'; o.avvCls = done === CL.length ? 'ok' : 'wr'; o.elDis = String(CL.length - done === 0); o.elCls = CL.length - done === 0 ? 'dis' : ''; o.anCls = CL.length - done > 0 ? '' : 'dis'; o.anX = String(!!s.anAsk); o.cfAn = s.anAsk ? '' : 'hd0'; o.askAn = () => st({ anAsk: !s.anAsk }); o.noAn = () => st({ anAsk: false }); o.yesAn = () => st({ anAsk: false, run: false, mode: 'T' }); const nTr = CL.length - done; o.startT = 'Avvia trasferimenti (' + nTr + ')'; o.startDis = String(nTr === 0); o.startCls = nTr === 0 ? 'dis' : ''; o.startNote = s.mode === 'T' ? '' : 'hd0'; o.startAll = () => st({ mode: s.mode === 'T' ? 'A' : s.mode, run: true, p: s.p.map((v) => (v === 0 ? 4 : v)) });
const isSvd = (i) => s.saved.indexOf(i) >= 0, isSel = (i) => s.p[i] >= 100 && s.unsel.indexOf(i) < 0 && !isSvd(i), nSvd = CL.filter((c, i) => s.p[i] >= 100 && isSvd(i)).length, nSv = done - nSvd, nSel = CL.filter((c, i) => isSel(i)).length; o.svBlk = nSv > 0 ? '' : 'hd0'; o.selLabel = nSel === nSv ? 'Deseleziona tutti' : 'Seleziona tutti'; o.selAll = () => st({ unsel: nSel === nSv ? CL.map((c, i) => i).filter((i) => s.p[i] >= 100 && !isSvd(i)) : [] }); o.saveT = 'Salva in galleria (' + nSel + ')'; o.saveDis = String(nSel === 0); o.saveCls = nSel === 0 ? 'dis' : ''; o.saveGo = () => st({ saved: s.saved.concat(CL.map((c, i) => i).filter(isSel)) }); o.cartOk = true; o.nsCls = 'hd0'; o.nsT = ''; o.savN = nSvd; o.savCls = nSvd > 0 ? '' : 'hd0'; o.savNT = nSvd + (nSvd === 1 ? ' già salvato' : ' già salvati'); o.selPay = JSON.stringify({ selezionato: nSel < nSv }); o.shareT = 'Si apre una sola finestra di condivisione: scegli “Salva ' + nSel + (nSel === 1 ? ' elemento' : ' elementi') + '” per ' + (nSel === 1 ? 'metterlo' : 'metterli tutti') + ' in galleria.';
o.rows = CL.map((c, i) => { const v = s.p[i], isDone = v >= 100, running = act.includes(i) && s.run && !s.disk && s.mode !== 'T';
return { mSv: isDone, mTr: !isDone && s.mode === 'T', p0: JSON.stringify({ id: i + 1 }), old: false, icG: isDone && isSvd(i), icC: false, menu: isDone || s.mode === 'T', mo: s.menu === i, mx: String(s.menu === i), mt: () => st({ menu: s.menu === i ? -1 : i }), mc: () => st({ menu: -1 }), mid: 'mn' + (i + 1), l1: isSvd(i) ? 'Scarica di nuovo in galleria' : 'Salva in galleria', l2: isSvd(i) ? 'Scarica di nuovo nella cartella della sessione' : 'Salva nella cartella della sessione', l3: isSvd(i) ? 'Scarica di nuovo in un’altra cartella…' : 'Salva in un’altra cartella…', p1: JSON.stringify({ id: i + 1, dove: 'galleria' }), p2: JSON.stringify({ id: i + 1, dove: 'cartella' }), p3: JSON.stringify({ id: i + 1, dove: 'altra-cartella' }), sv: isDone && s.dest === 'M' && !isSvd(i), ck: isSel(i) ? 'on' : '', ac: String(isSel(i)), tk: () => st({ unsel: isSel(i) ? s.unsel.concat([i]) : s.unsel.filter((x) => x !== i) }), id: i + 1, h: i === 0 || CL[i - 1].c !== c.c, ct: 'Camera ' + c.c, fn: c.n, sz: f(c.g) + ' GB', ss: isDone ? 'Trasferita e controllata ✓' + (isSvd(i) ? ' · Già salvato in galleria' : '') : s.mode === 'T' ? 'Sulla camera' : s.disk ? 'In pausa' : running ? 'In trasferimento · ' + v + '%' : 'In coda', sc: isDone ? 'ok' : '', r: !isDone && v > 0, w: v, b: !isDone && !running, go: () => { const p = s.p.slice(); p[i] = Math.max(p[i], 4); st({ p, run: true, mode: s.mode === 'T' ? 'A' : s.mode }); } }; });
o.noRows = false;
o.rA = s.route === 'A' ? 'on' : ''; o.rD = s.route === 'D' ? 'on' : ''; o.rR = s.route === 'R' ? 'on' : ''; o.arA = String(s.route === 'A'); o.arD = String(s.route === 'D'); o.arR = String(s.route === 'R'); o.setRA = () => st({ route: 'A' }); o.setRD = () => st({ route: 'D' }); o.setRR = () => st({ route: 'R' });
o.routeNote = { A: 'Prima il collegamento diretto. Il relay parte da solo solo se la rete lo blocca. È la scelta consigliata.', D: 'Mai il relay. Se la rete blocca il collegamento diretto, il trasferimento non parte e i file restano sulla camera.', R: 'Per le Wi-Fi che bloccano il collegamento diretto. È più lento e consuma traffico del servizio.' }[s.route];
o.routeNow = { A: 'Ora: diretto su tutte le camere', D: 'Ora: diretto su tutte le camere', R: 'Ora: tramite relay su tutte le camere' }[s.route];
o.isF = s.dest === 'F'; o.isM = s.dest === 'M'; o.dF = s.dest === 'F' ? 'on' : ''; o.dM = s.dest === 'M' ? 'on' : ''; o.adF = String(s.dest === 'F'); o.adM = String(s.dest === 'M'); o.setF = () => st({ dest: 'F' }); o.setM = () => st({ dest: 'M' });
o.mA = s.mode === 'A' ? 'on' : ''; o.mM = s.mode === 'M' ? 'on' : ''; o.mT = s.mode === 'T' ? 'on' : ''; o.amA = String(s.mode === 'A'); o.amM = String(s.mode === 'M'); o.amT = String(s.mode === 'T');
o.setA = () => st({ mode: 'A', run: true }); o.setMn = () => st({ mode: 'M' }); o.setT = () => st({ mode: 'T' });
o.modeNote = { A: 'Ogni clip pronta parte da sola quando la camera non registra: una per camera, al massimo due camere insieme.', M: 'Decidi tu: parte solo quando tocchi “Avvia trasferimenti” o “Invia ora”.', T: 'Nessun trasferimento automatico e nessuna eliminazione: scarichi tutto dopo.' }[s.mode];
o.sDel = s.del ? 'on' : ''; o.aDel = String(s.del); o.tDel = () => st({ del: !s.del }); o.sPrev = s.prev ? 'on' : ''; o.aPrev = String(s.prev); o.tPrev = () => st({ prev: !s.prev });
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA.replace('@DIR@','row' if cols else 'column').replace('@SIDEW@',str(sidew)),'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@ROWS@':ROWS}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,1300,48,24,42,True,440),('Wide',1180,1000,36,22,38,True,400),('iPad',820,1900,24,20,34,False,820),('Telefono',390,2300,16,14,30,False,390)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,h1,cols,sidew in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'File-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'File e trasferimenti · {lay} · {thn.lower()}',W,H,th,px,hm,h1,cols,sidew))
        if lay=='Wide': continue
        boards[fn]={"page":"file","x":x,"y":row*(2300+120),"w":W,"h":H,"title":f'File e trasferimenti · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
