# Pagina 6 dell'app: Regia in sessione (console della regia: viste, schede delle camere, REC e STOP per tutte, Segna).
# Uscita: ../../01-home/sorgenti/project/Regia-*.dc.html, registrate nel canvas da gen9.py (pagina "regia").
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.con{flex:1;min-height:0;overflow-y:auto;padding:18px var(--px) 230px;display:flex;flex-direction:column;gap:16px}
.top2{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.sess{display:flex;flex-direction:column;gap:2px}.sess h1{font-size:var(--h1);font-weight:600;line-height:1.1}.sess .cdc{font:600 15px Jost,sans-serif;letter-spacing:.1em;color:var(--mu)}
.vb{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.sg2{display:flex;padding:4px;border-radius:999px;gap:4px;flex-wrap:wrap}.sg2 button{min-height:44px;padding:0 16px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 16px Jost,sans-serif;cursor:pointer}.sg2 button.on{background:var(--ac);color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.35)}
.grid{display:grid;grid-template-columns:var(--gc);gap:var(--gg)}
.ct{border-radius:28px;padding:12px;display:flex;flex-direction:column;gap:10px;min-width:0}
.ct.isrec{border-color:var(--rec);box-shadow:0 0 0 1px var(--rec),0 12px 34px var(--sh)}
.pvw{position:relative;aspect-ratio:var(--ar);border-radius:20px;overflow:hidden;background:radial-gradient(circle at 72% 28%,#fff 0 7%,transparent 7.5%),radial-gradient(ellipse 90% 60% at 25% 112%,var(--hill) 0 60%,transparent 61%),linear-gradient(var(--sky),var(--sky2))}
.pvw .num{position:absolute;left:10px;top:10px;min-width:28px;height:28px;border-radius:8px;background:rgba(0,0,0,.55);color:#fff;font:700 15px Jost,sans-serif;display:flex;align-items:center;justify-content:center;padding:0 6px}
.pvw .rc{position:absolute;right:10px;top:10px;display:none;align-items:center;gap:6px;height:28px;padding:0 10px;border-radius:14px;background:rgba(0,0,0,.6);color:#fff;font:700 13px Jost,sans-serif;letter-spacing:.06em}.pvw .rc.on{display:flex}.pvw .rc i{width:10px;height:10px;border-radius:50%;background:var(--rec)}
@media (prefers-reduced-motion:no-preference){.pvw .rc.on i{animation:bl 1.2s steps(2) infinite}}@keyframes bl{50%{opacity:.25}}
.pvw .bt2{position:absolute;left:10px;bottom:10px;height:26px;padding:0 9px;border-radius:13px;background:rgba(0,0,0,.55);color:#fff;font:600 13px Jost,sans-serif;display:flex;align-items:center}
.pvw .lost{position:absolute;inset:0;background:rgba(10,10,10,.72);color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;padding:12px;font:600 17px Jost,sans-serif}
.cmr{display:flex;align-items:baseline;justify-content:space-between;gap:8px;padding:0 4px}.cmr b{font:600 20px Jost,sans-serif}.cmr span{font-size:15px;color:var(--mu)}
.ctl{display:flex;gap:8px;align-items:center;justify-content:space-between;flex-wrap:wrap;padding:0 2px 2px}
.mini{display:flex;padding:3px;border-radius:999px;gap:2px;border:1px solid var(--ln2)}.mini button{min-height:44px;padding:0 12px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 14px Jost,sans-serif;cursor:pointer}.mini button.on{background:var(--ac);color:#fff}
.mini.lock{opacity:.45;filter:grayscale(1)}.mini.lock button{pointer-events:none;cursor:not-allowed}
.bsm{min-height:44px;padding:0 20px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:700 15px Jost,sans-serif;cursor:pointer;letter-spacing:.04em}.bsm.stp2{background:var(--rec);border-color:transparent;color:#fff}
.th-dark .ct{background:rgba(18,18,20,.62)}.th-light .ct{background:rgba(255,255,255,.66)}
.addt{border-radius:28px;border:2px dashed var(--ln2);min-height:200px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;background:none;color:var(--acl);font:600 19px Jost,sans-serif;cursor:pointer}.addt span{font-size:15px;color:var(--mu);font-weight:500}
.nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.nav .arr{width:44px;height:44px;border-radius:50%;border:1px solid var(--ln2);background:none;color:var(--tx);cursor:pointer;display:inline-flex;align-items:center;justify-content:center}
.nchips{display:flex;gap:8px;flex:1;justify-content:center}.nchips button{min-width:44px;height:44px;border-radius:12px;border:1px solid var(--ln2);background:none;color:var(--tx);font:700 16px Jost,sans-serif;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px}.nchips button.on{background:var(--ac);color:#fff;border-color:transparent}.nchips i{width:9px;height:9px;border-radius:50%;background:var(--ok)}.nchips i.r{background:var(--rec)}
.adv2{display:flex;gap:10px;flex-wrap:wrap}.adv2 span{padding:8px 14px;border-radius:999px;font:600 15px Jost,sans-serif;display:inline-flex;gap:8px;align-items:center;min-height:44px}.adv2 em{font-style:normal;color:var(--mu);font-weight:500}
.bar{position:absolute;left:0;right:0;bottom:14px;width:fit-content;max-width:calc(100% - 2*var(--bm));margin:0 auto;padding:10px 14px;border-radius:36px;display:flex;align-items:center;justify-content:center;gap:12px;z-index:5;flex-wrap:wrap}.bgp{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}.bsep{width:1px;height:40px;background:var(--ln2)}.bsm.ic{display:inline-flex;align-items:center;gap:8px}@media (max-width:900px){.bsep{display:none}.bar{padding:12px}}
.fch{display:inline-flex;align-items:center;gap:6px;max-width:220px}.fcl{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

.bar2{gap:12px 14px;align-items:flex-end;padding:12px 18px;border-radius:32px}
.bar2 .bs{display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:flex-end}.bar2 .bs1{order:1;align-items:flex-start}.bar2 .sp1{order:2}.bar2 .bsr{order:var(--orec,3)}.bar2 .sp2{order:4}.bar2 .bss{order:var(--osc,5);flex-direction:row;align-items:flex-end;gap:16px}.bar2 .sp3{order:6}.bar2 .bs4{order:7;align-items:flex-start}
.bar2 .bsep{align-self:stretch;height:auto;min-height:60px}
.bar2 .brow{display:flex;gap:10px;align-items:center;position:relative}.bar2 .bcol{display:flex;flex-direction:column;gap:6px;align-items:center;position:relative}
.bar2 .blb{font:600 13px Jost,sans-serif;color:var(--mu);letter-spacing:.06em;text-transform:uppercase}
.bar2 .bigb{display:inline-flex;align-items:center;gap:8px;min-width:132px;justify-content:center}
.rnd{width:56px;height:56px;border-radius:50%;border:0;background:var(--rec);color:#fff;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0}.rnd.on{background:var(--tx);color:var(--bg)}.rnd:focus-visible,.gear:focus-visible,.zr:focus-visible,.flg:focus-visible,.inf:focus-visible{outline:2px solid var(--acl);outline-offset:3px}
.gear{min-height:44px;display:inline-flex;align-items:center;gap:6px;padding:0 12px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);cursor:pointer;font:600 14px Jost,sans-serif;white-space:nowrap}
.zr{width:168px;height:52px;position:relative;border-radius:16px;cursor:ew-resize;touch-action:none;flex:none;user-select:none;-webkit-user-select:none;overflow:hidden;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,.10) 42%,rgba(0,0,0,.14));border:1px solid var(--ln2);box-shadow:inset 0 1px 0 var(--hi),inset 0 -2px 4px var(--ln),0 4px 14px var(--sh);-webkit-backdrop-filter:blur(14px) saturate(160%);backdrop-filter:blur(14px) saturate(160%)}
.zr .zrb{position:absolute;inset:0;background:repeating-linear-gradient(90deg,var(--ln3) 0 2px,transparent 2px 8px);background-position-x:calc(50% - var(--zv,1) * 44px);-webkit-mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent);mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent);opacity:.8}
.zr .zrn{position:absolute;inset:0;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,transparent,#000 24%,#000 76%,transparent);mask-image:linear-gradient(90deg,transparent,#000 24%,#000 76%,transparent)}.zr .zrn i{position:absolute;top:5px;left:calc(50% + (var(--n) - var(--zv,1)) * 44px);transform:translateX(-50%);font:700 12px Jost,sans-serif;font-style:normal;color:var(--mu)}
.zr .zrw{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);min-width:62px;height:34px;border-radius:12px;display:flex;align-items:center;justify-content:center;font:700 17px Jost,sans-serif;background:var(--bg);border:1px solid var(--ln3);box-shadow:0 2px 8px var(--sh),inset 0 1px 0 var(--hi)}
.flg{width:52px;height:52px;border-radius:50%;border:1px solid var(--ln2);background:none;color:var(--tx);display:inline-flex;align-items:center;justify-content:center;cursor:pointer;position:relative;padding:0}.flg .sgc{position:absolute;right:-4px;top:-4px;min-width:20px;height:20px;border-radius:10px;background:var(--ac);color:#fff;font:700 12px Jost,sans-serif;display:flex;align-items:center;justify-content:center;padding:0 5px}
.inf{width:44px;height:44px;border-radius:50%;border:0;background:none;color:var(--mu);font:italic 700 19px "Times New Roman",serif;cursor:pointer;padding:0}.inf::before{content:"";position:absolute}
.prs2{display:flex;flex-direction:column;gap:6px;align-items:flex-start;max-width:230px}.prl{font:600 14px Jost,sans-serif;color:var(--mu);letter-spacing:.04em}.prb2{display:flex;gap:6px}.bsm.sm{min-height:44px;padding:0 14px;font-size:14px}.bsm.x{padding:0;width:44px}
.bar2 .perp{gap:0;border:2px solid var(--rec);border-radius:999px;background:var(--pn)}.bar2 .perp .rnd{width:52px;height:52px}.bar2 .perp .gear{border:0;background:none;border-radius:0 999px 999px 0;min-height:52px;padding:0 14px 0 10px}
.pop{background:var(--bg);position:absolute;bottom:calc(100% + 12px);left:50%;transform:translateX(-50%);padding:14px 16px;border-radius:22px;z-index:9;display:flex;flex-direction:column;gap:8px;min-width:250px;max-width:320px;font-size:16px;line-height:1.4}.pop b{font:600 14px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mu)}.pop .mini{flex-wrap:wrap;border-radius:22px}
.tipt{display:none;position:absolute;bottom:calc(100% + 10px);left:0;width:280px;padding:10px 14px;border-radius:16px;background:var(--bg);border:1px solid var(--ln2);box-shadow:0 10px 30px var(--sh);font-size:15px;line-height:1.4;z-index:9}
@media (hover:hover){.inf:hover+.tipt,.inf:focus-visible+.tipt{display:block}.tipop{display:none}}
@media (max-width:1250px){.bar2 .bsep{display:none}.bar2{gap:10px 12px;padding:10px 14px}.bar2 .fch{max-width:150px}.bar2 .mini button{padding:0 9px;font-size:13px}.bar2 .bigb{min-width:112px;padding:0 20px}.bar2 .prs2{max-width:160px}.bar2 .bss{gap:10px}.bar2 .gear{padding:0 9px;font-size:13px}}
@media (max-width:700px){.bar2{--orec:1!important;--osc:3!important;flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;gap:18px;scroll-snap-type:x proximity;padding:12px 14px;max-width:none;width:auto;left:0;right:0;margin:0;border-radius:28px 28px 0 0;bottom:0}.bar2 .bs{flex:none;scroll-snap-align:start}.bar2 .bs1{order:5}.bar2 .bs4{order:7}.bar2 .bsr{order:var(--orec)}.bar2 .bss{order:var(--osc)}.pop{position:fixed;left:12px;right:12px;bottom:130px;transform:none;max-width:none}.tipt{display:none!important}}
.tc{font:700 28px Jost,sans-serif;letter-spacing:.06em;font-variant-numeric:tabular-nums}.tcw{display:flex;flex-direction:column;line-height:1.1}.tcw small{font:600 13px Jost,sans-serif;color:var(--mu);letter-spacing:.06em;text-transform:uppercase}
.bigb{min-height:56px;padding:0 30px;border-radius:999px;border:0;font:700 20px Jost,sans-serif;cursor:pointer;color:#fff;background:var(--rec);letter-spacing:.04em}.bigb.stp3{background:var(--tx);color:var(--bg)}
.sgn{min-height:48px;padding:0 20px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--tx);font:600 17px Jost,sans-serif;cursor:pointer}
.ttl{display:flex;align-items:center;gap:6px}.pen{width:44px;height:44px;border-radius:50%;border:0;background:none;color:var(--mu);cursor:pointer;display:inline-flex;align-items:center;justify-content:center}.pen:hover{color:var(--tx)}.pen.ok{background:var(--ac);color:#fff}.tin{letter-spacing:0;font:600 28px/1.1 Jost,sans-serif;height:56px;min-width:0;width:min(100%,520px);flex:none}
.strip.grid{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:var(--gg);padding-bottom:8px}.strip .ct{flex:0 0 min(100%,860px);scroll-snap-align:center}.sngl .pvw{max-height:430px}
.sngl.grid{grid-template-columns:minmax(0,1fr)!important}.sngl .ct{max-width:860px;width:100%;margin:0 auto}.nav{max-width:860px;width:100%;margin:0 auto}
.chd{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:2px 4px;font:600 13px Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}.cbs2{display:flex;gap:6px}.cbs2 button{min-width:44px;height:44px;border-radius:12px;border:1px solid var(--ln2);background:none;color:var(--tx);font:700 18px Jost,sans-serif;cursor:pointer;padding:0 10px}
.tb{display:flex;flex-direction:column;gap:6px;width:100%;text-align:left;border:0;background:none;color:var(--tx);cursor:pointer;padding:6px 4px 2px;min-height:44px;border-radius:14px}.tb:hover{background:var(--pn)}.tb:focus-visible{outline:2px solid var(--acl)}
.tbl{font:600 14px Jost,sans-serif;color:var(--mu)}.tbb{display:block;height:6px;border-radius:3px;background:var(--ln2);overflow:hidden}.tbb i{display:block;height:100%;border-radius:3px;background:var(--acl)}.tb.done .tbb i{background:var(--ok)}.tb.idle .tbb i{background:transparent}.tb.q .tbb i{background:transparent}
.cmr2{}
.cmdr{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;border-radius:22px;padding:10px 14px}.cmdr .cl{display:flex;flex-direction:column}.cmdr b{font:600 17px Jost,sans-serif}.cmdr small{font-size:15px;color:var(--mu)}
.cmc{display:inline-flex;align-items:center;gap:8px;align-self:flex-start;min-height:44px;padding:0 14px;border-radius:999px;border:1px solid var(--ln2);background:none;color:var(--mu);font:600 14px Jost,sans-serif;cursor:pointer;margin:0 4px}.cmc.on{border-color:var(--ac);color:var(--tx);background:var(--pn)}.cmc svg{flex:none}
.bsm.on{background:var(--ac);border-color:transparent;color:#fff}.allc{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.ctl .bsm{padding:0 14px}
.prb{font-style:normal;font-size:11px;letter-spacing:.06em;text-transform:uppercase;border:1px solid currentColor;border-radius:6px;padding:0 4px;margin-left:4px;opacity:.8}
.hd0{display:none!important}.msg{font:600 16px Jost,sans-serif;min-height:24px;color:var(--mu)}
.cp .sg2 button{padding:0 12px;font-size:15px}.cp .vb{gap:6px}
.th-dark{--rec:#E5484D}.th-light{--rec:#C62A2F}
'''
PAL=[('#4D7FB8','#C8D8EC','#2B5F9E'),('#4A7C59','#BFD9C6','#355C41'),('#C8A96E','#F0DFB8','#8B7355'),('#6C4A8F','#D7C8E8','#473062')]
BAT=['82%','64%','91%','47%']
def tile(i):
    return _tile(i).replace('@I@',str(i)).replace('@N@',str(i+1))
def _tile(i):
    sky,sky2,hill=PAL[i]
    return ('<article id="t%d" class="ct gl {{k%d}} {{hid%d}}" style="order:{{or%d}};grid-column:span {{sp%d}}"><sc-if value="{{isCus}}" hint-placeholder-val="{{ false }}"><div class="chd"><span>Sposta o ridimensiona</span><span class="cbs2"><button aria-label="Sposta la camera %d prima" onClick="{{mvL%d}}">‹</button><button aria-label="Sposta la camera %d dopo" onClick="{{mvR%d}}">›</button><button aria-label="Cambia la dimensione della camera %d" onClick="{{rsz%d}}">{{szT%d}}</button></span></div></sc-if><div class="pvw" style="--sky:%s;--sky2:%s;--hill:%s"><span class="num">%d</span><span class="rc {{rc%d}}"><i></i>REC</span><span class="bt2">%s</span><sc-if value="{{lost%d}}" hint-placeholder-val="{{ false }}"><div class="lost">Collegamento perso. Riprendo da solo in un nuovo file.</div></sc-if></div>'
    '<div class="cmr"><b>Camera %d</b><span>{{s%d}}</span></div><button class="cmc {{cc@I@}}" role="switch" aria-checked="{{ac@I@}}" aria-label="Comandi sulla camera @N@: {{ct@I@}}" onClick="{{ch@I@}}"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="{{lp@I@}}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>{{ct@I@}}</button>'
    '<div class="ctl"><div class="mini {{lkC@I@}}" aria-disabled="{{lkA@I@}}" role="group" aria-label="Modo di ripresa, camera @N@"><button class="{{mV@I@}}" aria-pressed="{{aV@I@}}" onClick="{{hV@I@}}">Video</button><button class="{{mS@I@}}" aria-pressed="{{aS@I@}}" onClick="{{hS@I@}}">Slow motion (0,5×) <i class="prb" title="Funzione Pro, in sviluppo">Pro</i></button><button class="{{mT@I@}}" aria-pressed="{{aT@I@}}" onClick="{{hT@I@}}">Time-lapse</button></div></div><div class="ctl"><button class="bsm" onClick="{{hP@I@}}" aria-label="Scatta una foto con la camera @N@">Foto</button><button class="bsm {{bb@I@}}" role="switch" aria-checked="{{ab@I@}}" onClick="{{hB@I@}}">Scatto perpetuo</button><button class="{{bc@I@}}" onClick="{{bh@I@}}">{{bt@I@}}</button></div><button class="tb {{tc@I@}}" aria-label="Trasferimenti della camera @N@: {{tl@I@}}. Apri file e trasferimenti" onClick="{{noop}}"><span class="tbl">{{tl@I@}}</span><span class="tbb"><i style="width:{{tw@I@}}%%"></i></span></button></article>')%(i,i,i,i,i,i+1,i,i+1,i,i+1,i,i,sky,sky2,hill,i+1,i,BAT[i],i,i+1,i)
def build(name,W,H,theme,px,hm,h1,gc,gg,ar,view,bm,full,ms=1):
    tiles=''.join(tile(i) for i in range(4))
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
<div class="r {{cls}} @CP@" style="width:@W@px;height:@H@px;display:flex;flex-direction:column;--px:@PX@px;--hm:@HM@px;--h1:@H1@px;--gc:@GC@;--gg:@GG@px;--ar:@AR@;--bm:@BM@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px"><button class="pfb gl" data-ciak-action="profilo" aria-label="Il tuo profilo" title="Il tuo profilo"><span class="pin" data-ciak-bind="account-iniziale"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-6 7.5-6s6.5 2 7.5 6"/></svg></span></button></div></header>
<main class="con">
<div class="top2"><div class="sess"><sc-if value="{{isView}}" hint-placeholder-val="{{ true }}"><div class="ttl"><h1>{{title}}</h1><button class="pen" aria-label="Modifica il titolo della sessione" title="Modifica il titolo" onClick="{{startEdit}}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1-4L16.5 4.5a2 2 0 012.8 0l.2.2a2 2 0 010 2.8L8 19l-4 1z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 7l3 3" stroke="currentColor" stroke-width="2"/></svg></button></div></sc-if><sc-if value="{{isEdit}}" hint-placeholder-val="{{ false }}"><div class="ttl"><label for="tt" style="position:absolute;left:-9999px">Titolo della sessione</label><input id="tt" class="inp tin" type="text" value="{{title}}" maxlength="60" onInput="{{inTitle}}"><button class="pen ok" aria-label="Salva il titolo" title="Salva" onClick="{{saveTitle}}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></sc-if><span class="cdc">CODICE 7F3K-92QD · {{nCams}} CAMERE</span></div><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn s" onClick="{{noop}}">Aggiungi camera</button><button class="btn s" style="color:var(--rec)" onClick="{{noop}}">Termina sessione</button></div></div>
<div class="vb"><div class="sg2 gl" role="group" aria-label="Vista delle camere"><button class="{{vAuto}}" aria-pressed="{{avAuto}}" onClick="{{setAuto}}">Automatico</button><button class="{{vSgl}}" aria-pressed="{{avSgl}}" onClick="{{setSgl}}">Singola</button><button class="{{vScr}}" aria-pressed="{{avScr}}" onClick="{{setScr}}">Scorrimento</button><button class="{{vCus}}" aria-pressed="{{avCus}}" onClick="{{setCus}}">Personalizzato</button></div><span class="msg" role="status">{{msg}}</span><sc-if value="{{isCus}}" hint-placeholder-val="{{ false }}"><button class="lk" onClick="{{resetCus}}">Ripristina disposizione</button></sc-if></div>
<div class="cmdr gl"><span class="cl"><b>Comandi sulle camere</b><small>REC, STOP e foto dalla camera. {{cmdNote}}</small></span><div class="sg2" role="group" aria-label="Comandi sulle camere, per tutte le camere"><button class="{{gOff}}" aria-pressed="{{agOff}}" onClick="{{setOff}}">Spenti</button><button class="{{gOn}}" aria-pressed="{{agOn}}" onClick="{{setOn}}">Accesi per tutte</button></div></div>
<sc-if value="{{isScr}}" hint-placeholder-val="{{ false }}"><div class="nav"><button class="arr gl" aria-label="Camera precedente" onClick="{{prev}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M11 3L5 9l6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="nchips" role="group" aria-label="Scegli la camera"><button class="{{n0}}" onClick="{{go0}}"><i class="{{d0}}"></i>1</button><button class="{{n1}}" onClick="{{go1}}"><i class="{{d1}}"></i>2</button><button class="{{n2}}" onClick="{{go2}}"><i class="{{d2}}"></i>3</button><button class="{{n3}}" onClick="{{go3}}"><i class="{{d3}}"></i>4</button></div><button class="arr gl" aria-label="Camera successiva" onClick="{{next}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M7 3l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></sc-if>
<div class="grid {{gridCls}}">@TILES@</div>
<p class="msg" style="font-weight:500"><button class="lk" onClick="{{loseCam}}">{{loseText}}</button></p>
</main>
<div class="bar gl bar2" role="group" aria-label="Comandi per tutte le camere" style="--orec:{{oRec}};--osc:{{oSc}}">
<section class="bs bs1" aria-label="Sessione"><div class="tcw"><small>Tutte le camere · {{tcLabel}}</small><span class="tc" data-ciak-bind="tempo-sessione">{{tc}}</span></div><button class="bsm fch" data-ciak-action="cambia-cartella" aria-label="Cartella dei file: cambia"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7a2 2 0 012-2h4l2 2h8a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg><span class="fcl">{{fcLabel}}</span></button></section>
<span class="bsep sp1" aria-hidden="true"></span>
<section class="bs bsr" aria-label="Registrazione"><div class="mini {{modeLockC}}" aria-disabled="{{modeLockA}}" role="group" aria-label="Modo di ripresa, tutte le camere"><button class="{{mgV}}" aria-pressed="{{agV}}" data-ciak-action="modo-tutte" data-ciak-payload='{"modo":"video"}' onClick="{{gmV}}">Video</button><button class="{{mgS}}" aria-pressed="{{agS}}" data-ciak-action="modo-tutte" data-ciak-payload='{"modo":"rallentatore"}' onClick="{{gmS}}">Slow motion (0,5×) <i class="prb" title="Funzione Pro, in sviluppo">Pro</i></button><button class="{{mgT}}" aria-pressed="{{agT}}" data-ciak-action="modo-tutte" data-ciak-payload='{"modo":"timelapse"}' onClick="{{gmT}}">Time-lapse</button></div>
<div class="brow"><button class="bigb {{bigCls}}" data-ciak-action="{{recAct}}" onClick="{{recAll}}" aria-label="{{recText}} su tutte le camere"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="6.5" fill="currentColor"/></svg>{{recText}}</button>
<div class="zr" role="slider" tabindex="0" aria-label="Zoom di tutte le camere" aria-valuemin="1" aria-valuemax="5" aria-valuenow="{{zv}}" aria-valuetext="{{zoomT}}" style="--zv:{{zv}}"><span class="zrb" aria-hidden="true"></span><span class="zrn" aria-hidden="true"><i style="--n:1">1</i><i style="--n:2">2</i><i style="--n:3">3</i><i style="--n:4">4</i><i style="--n:5">5</i></span><b class="zrw">{{zoomT}}</b></div></div></section>
<span class="bsep sp2" aria-hidden="true"></span>
<section class="bs bss" aria-label="Scatti"><div class="bcol"><span class="blb">Foto</span><button class="rnd" data-ciak-action="foto-tutte" onClick="{{photoAll}}" aria-label="Foto a tutte le camere"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3v11H4z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.2" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div>
<div class="bcol"><span class="blb">Scatto perpetuo</span><div class="brow perp"><button class="rnd {{bbAll}}" role="switch" aria-checked="{{abAll}}" data-ciak-action="scatto-perpetuo-tutte" data-ciak-payload='{{bbPay}}' onClick="{{burstAll}}" aria-label="Scatto perpetuo su tutte le camere"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg></button><button class="gear" aria-expanded="{{pOpenA}}" aria-controls="perp" aria-label="Scatto perpetuo: scegli ogni quanto e per quanto" onClick="{{togglePerp}}"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3.2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 2.8v2.6M12 18.6v2.6M2.8 12h2.6M18.6 12h2.6M5.5 5.5l1.8 1.8M16.7 16.7l1.8 1.8M5.5 18.5l1.8-1.8M16.7 7.3l1.8-1.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="gtx">{{perpTxt}}</span></button>
<sc-if value="{{perpOpen}}" hint-placeholder-val="{{ false }}"><div id="perp" class="pop gl" role="dialog" aria-label="Scatto perpetuo: ogni e per"><b>Ogni</b><div class="mini"><button class="{{go0}}" aria-pressed="{{ago0}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgo0}}' onClick="{{hgo0}}">{{tgo0}}</button><button class="{{go1}}" aria-pressed="{{ago1}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgo1}}' onClick="{{hgo1}}">{{tgo1}}</button><button class="{{go2}}" aria-pressed="{{ago2}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgo2}}' onClick="{{hgo2}}">{{tgo2}}</button><button class="{{go3}}" aria-pressed="{{ago3}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgo3}}' onClick="{{hgo3}}">{{tgo3}}</button><button class="{{go4}}" aria-pressed="{{ago4}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgo4}}' onClick="{{hgo4}}">{{tgo4}}</button></div><b>Per</b><div class="mini"><button class="{{gp0}}" aria-pressed="{{agp0}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgp0}}' onClick="{{hgp0}}">{{tgp0}}</button><button class="{{gp1}}" aria-pressed="{{agp1}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgp1}}' onClick="{{hgp1}}">{{tgp1}}</button><button class="{{gp2}}" aria-pressed="{{agp2}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgp2}}' onClick="{{hgp2}}">{{tgp2}}</button><button class="{{gp3}}" aria-pressed="{{agp3}}" data-ciak-action="scatto-perpetuo-impostazioni" data-ciak-payload='{{ppgp3}}' onClick="{{hgp3}}">{{tgp3}}</button></div></div></sc-if></div></div></section>
<span class="bsep sp3" aria-hidden="true"></span>
<section class="bs bs4" aria-label="Altro"><div class="brow"><button class="flg" data-ciak-action="segna" onClick="{{mark}}" aria-label="Segna un punto per il montaggio"><svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V4M6 5h11l-2.5 4L17 13H6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sgc {{mkCls}}" data-ciak-bind="segni-n">{{mk}}</span></button><button class="inf" aria-label="Che cosa fa Segna" aria-expanded="{{infoA}}" aria-controls="tipseg" onClick="{{toggleInfo}}">i</button><span class="tipt" role="tooltip">Segna mette un segno nel punto che ti serve, in ogni camera che registra. Lo ritrovi poi al montaggio.</span>
<sc-if value="{{infoOpen}}" hint-placeholder-val="{{ false }}"><div id="tipseg" class="pop tipop gl" role="dialog" aria-label="Che cosa fa Segna">Segna mette un segno nel punto che ti serve, in ogni camera che registra. Lo ritrovi poi al montaggio.</div></sc-if></div>
<div class="prs2"><span class="prl">{{presetLine}}</span><span class="prb2"><button class="bsm sm" data-ciak-action="apri-preset" onClick="{{noop}}">{{presetBtn}}</button><sc-if value="{{hasPreset}}" hint-placeholder-val="{{ true }}"><button class="bsm sm x" data-ciak-action="azzera-preset" aria-label="Azzera il preset" title="Azzera il preset" onClick="{{noop}}">✕</button></sc-if></span></div></section>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { zoom: 1, infoOpen: false, perpOpen: false, perpOgni: 5, perpPer: 600, view: '@VIEW@', adv: false, sel: 0, tx: 0, c: [{ rec: false, m: 'V', burst: false }, { rec: false, m: 'V', burst: false }, { rec: false, m: 'V', burst: false }, { rec: false, m: 'V', burst: false }], ph: [0, 0, 0, 0], lost: false, t: 0, mk: 0, ed: false, perm: [false, false, true, false], ord: [0, 1, 2, 3], siz: [1, 1, 1, 1], ttl: 'Sessione del 9 dicembre', theme: '@THEME@', sys: 'dark' };
timer = null;
componentWillUnmount() { if (this.timer) clearInterval(this.timer); }
componentDidMount() { this.zrInit(); this.timer = setInterval(() => { const S = this.state, a = S.c.some((x) => x.rec), p = S.c.some((x) => x.burst) ? { ph: S.ph.map((v, j) => (S.c[j].burst ? v + 2 : v)) } : {}; this.setState(Object.assign({ tx: S.tx + 1 }, a ? { t: S.t + 1 } : {}, p)); }, 1000); try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
zrInit() { if (this.__zr) return; this.__zr = 1; const PX = 44;
const set = (v, fin) => { v = Math.round(Math.max(1, Math.min(5, v)) * 2) / 2; if (v !== this.state.zoom) this.setState({ zoom: v }); if (fin && window.CIAK) window.CIAK.post({ ciak: 'azione', action: 'zoom-tutte', payload: { valore: v } }); };
let drag = null;
document.addEventListener('pointerdown', (e) => { const z = e.target.closest && e.target.closest('.zr'); if (!z) return; drag = { z, x: e.clientX, v: this.state.zoom }; try { z.setPointerCapture(e.pointerId); } catch (x) {} e.preventDefault(); });
document.addEventListener('pointermove', (e) => { if (drag) set(drag.v - (e.clientX - drag.x) / PX, false); });
const end = () => { if (!drag) return; drag = null; set(this.state.zoom, true); };
document.addEventListener('pointerup', end); document.addEventListener('pointercancel', end);
document.addEventListener('wheel', (e) => { const z = e.target.closest && e.target.closest('.zr'); if (!z) return; e.preventDefault(); set(this.state.zoom + (e.deltaY + e.deltaX < 0 ? 0.5 : -0.5), false); clearTimeout(this.__zt); this.__zt = setTimeout(() => set(this.state.zoom, true), 300); }, { passive: false });
document.addEventListener('keydown', (e) => { const z = e.target.closest && e.target.closest('.zr'); if (!z) return; const k = { ArrowUp: 0.5, ArrowRight: 0.5, ArrowDown: -0.5, ArrowLeft: -0.5 }[e.key]; if (!k) return; e.preventDefault(); set(this.state.zoom + k, true); }); }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u), pd = (x) => String(x).padStart(2, '0');
const any = s.c.some((x) => x.rec), all = s.c.every((x) => x.rec || (s.lost && false));
const sec = s.t, tc = pd(Math.floor(sec / 3600)) + ':' + pd(Math.floor(sec / 60) % 60) + ':' + pd(sec % 60);
const upd = (i, p) => st({ c: s.c.map((x, j) => (j === i ? Object.assign({}, x, p) : x)) });
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.nCams = 4; const np = s.perm.filter(Boolean).length; o.gOff = np === 0 ? 'on' : ''; o.gOn = np === 4 ? 'on' : ''; o.agOff = String(np === 0); o.agOn = String(np === 4);
o.setOff = () => st({ perm: [false, false, false, false] }); o.setOn = () => st({ perm: [true, true, true, true] });
o.cmdNote = np === 0 ? 'Ora nessuno li ha.' : np === 4 ? 'Ora tutte le camere li hanno.' : 'Ora li hanno ' + np + ' camere su 4: scegli per ogni camera.'; o.isCus = s.view === 'custom'; o.gridCls = s.view === 'single' ? 'sngl' : s.view === 'scroll' ? 'strip' : ''; const MS = @MS@;
o.resetCus = () => st({ ord: [0, 1, 2, 3], siz: [1, 1, 1, 1] });
for (let i = 0; i < 4; i++) { const cus = s.view === 'custom'; o['or' + i] = cus ? s.ord[i] : i; o['sp' + i] = cus ? Math.min(MS, s.siz[i]) : 1; o['szT' + i] = ['S', 'M', 'L'][Math.min(MS, s.siz[i]) - 1];
o['rsz' + i] = () => st({ siz: s.siz.map((v, j) => (j === i ? (v >= MS ? 1 : v + 1) : v)) });
const mv = (d) => () => { const p = s.ord[i], k = s.ord.findIndex((q) => q === p + d); if (k < 0) return; st({ ord: s.ord.map((q, j) => (j === i ? p + d : j === k ? p : q)) }); };
o['mvL' + i] = mv(-1); o['mvR' + i] = mv(1); } o.title = s.ttl; o.isView = !s.ed; o.isEdit = s.ed; o.startEdit = () => st({ ed: true }); o.inTitle = (e) => this.setState({ ttl: e.target.value }); o.saveTitle = () => st({ ed: false, ttl: (s.ttl || '').trim() || 'Sessione senza nome' });
o.vAuto = s.view === 'auto' ? 'on' : ''; o.vScr = s.view === 'scroll' ? 'on' : ''; o.vCus = s.view === 'custom' ? 'on' : '';
o.vSgl = s.view === 'single' ? 'on' : ''; o.avSgl = String(s.view === 'single'); o.setSgl = () => st({ view: 'single' }); o.avAuto = String(s.view === 'auto'); o.avScr = String(s.view === 'scroll'); o.avCus = String(s.view === 'custom');
o.setAuto = () => st({ view: 'auto' }); o.setScr = () => st({ view: 'scroll' }); o.setCus = () => st({ view: 'custom' });
o.isScr = s.view === 'scroll' || s.view === 'single';
const strip = () => document.querySelector('.strip'); o.prev = () => { if (s.view === 'scroll') { const e = strip(); if (e) e.scrollBy({ left: -e.clientWidth * 0.8, behavior: 'smooth' }); } else st({ sel: (s.sel + 3) % 4 }); }; o.next = () => { if (s.view === 'scroll') { const e = strip(); if (e) e.scrollBy({ left: e.clientWidth * 0.8, behavior: 'smooth' }); } else st({ sel: (s.sel + 1) % 4 }); };
for (let i = 0; i < 4; i++) {
const x = s.c[i], lostNow = s.lost && i === 2 && x.rec;
o['hid' + i] = s.view !== 'single' || s.sel === i ? '' : 'hd0'; o['n' + i] = s.view === 'single' && s.sel === i ? 'on' : ''; o['go' + i] = () => { if (s.view === 'scroll') { const e = document.getElementById('t' + i); if (e) e.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' }); } else st({ sel: i }); }; o['d' + i] = x.rec ? 'r' : '';
o['cc' + i] = s.perm[i] ? 'on' : ''; o['ac' + i] = String(s.perm[i]); o['ct' + i] = s.perm[i] ? 'Comandi sulla camera: sì' : 'Comandi sulla camera: no'; o['lp' + i] = s.perm[i] ? 'M8 11V8a4 4 0 018 0' : 'M8 11V8a4 4 0 018 0v3'; o['ch' + i] = () => st({ perm: s.perm.map((v, j) => (j === i ? !v : v)) }); o['k' + i] = x.rec ? 'isrec' : ''; o['rc' + i] = x.rec ? 'on' : ''; o['lost' + i] = lostNow;
o['s' + i] = (lostNow ? 'Collegamento perso' : x.rec ? (x.m === 'T' ? 'Time-lapse in ripresa' : x.m === 'S' ? 'Slow motion in ripresa' : 'In ripresa') : 'Pronta') + (s.ph[i] ? ' · ' + s.ph[i] + ' foto' : '') + (x.burst ? ' · scatto perpetuo' : '');
o['lkC' + i] = x.rec ? 'lock' : ''; o['lkA' + i] = String(!!x.rec); o['mV' + i] = x.m === 'V' ? 'on' : ''; o['mT' + i] = x.m === 'T' ? 'on' : ''; o['aV' + i] = String(x.m === 'V'); o['aT' + i] = String(x.m === 'T');
o['mS' + i] = x.m === 'S' ? 'on' : ''; o['aS' + i] = String(x.m === 'S'); o['hS' + i] = () => upd(i, { m: 'S' }); o['hP' + i] = () => st({ ph: s.ph.map((v, j) => (j === i ? v + 1 : v)) }); o['bb' + i] = x.burst ? 'on' : ''; o['ab' + i] = String(!!x.burst); o['hB' + i] = () => upd(i, { burst: !x.burst });
o['hV' + i] = () => upd(i, { m: 'V' }); o['hT' + i] = () => upd(i, { m: 'T' });
o['bc' + i] = 'bsm' + (x.rec ? ' stp2' : ''); o['bt' + i] = x.rec ? 'STOP' : 'REC'; o['bh' + i] = () => upd(i, { rec: !x.rec });
}
const P0 = Math.min(100, 62 + s.tx * 3), P1 = Math.min(100, 18 + s.tx * 2), P2 = P0 >= 100 ? Math.min(100, (s.tx - 12) * 3) : 0;
const TR = [[P0, P0 < 100 ? 'Trasferimento ' + P0 + '%' : 'Tutto trasferito', P0 < 100 ? '' : 'done'], [P1, P1 < 100 ? 'Trasferimento ' + P1 + '%' : 'Tutto trasferito', P1 < 100 ? '' : 'done'], [P2, P0 < 100 ? 'In coda · 1 clip' : P2 < 100 ? 'Trasferimento ' + P2 + '%' : 'Tutto trasferito', P0 < 100 ? 'q' : P2 < 100 ? '' : 'done'], [100, 'Tutto trasferito', 'done']];
for (let i = 0; i < 4; i++) { const r = s.c[i].rec; o['tw' + i] = r ? 0 : TR[i][0]; o['tl' + i] = r ? 'In ripresa: i file partono dopo lo STOP' : TR[i][1]; o['tc' + i] = r ? 'idle' : TR[i][2]; }
const gm = (m) => () => st({ c: s.c.map((x) => Object.assign({}, x, { m })) }); const ev = (m) => s.c.every((x) => x.m === m); const nb = s.c.filter((x) => x.burst).length;
o.fcLabel = 'Cartella: Documenti › Ciak'; o.gmV = gm('V'); o.gmS = gm('S'); o.gmT = gm('T'); o.mgV = ev('V') ? 'on' : ''; o.mgS = ev('S') ? 'on' : ''; o.mgT = ev('T') ? 'on' : ''; o.agV = String(ev('V')); o.agS = String(ev('S')); o.agT = String(ev('T'));
o.photoAll = () => st({ ph: s.ph.map((v) => v + 1) }); o.burstAll = () => st({ c: s.c.map((x) => Object.assign({}, x, { burst: nb < 4 })) }); o.bbAll = nb === 4 ? 'on' : ''; o.abAll = String(nb === 4);

o.tc = tc; o.tcLabel = any ? 'Registrazione' : 'Pronto'; o.recText = any ? 'STOP tutte' : 'REC tutte'; o.bigCls = any ? 'stp3' : '';
o.recAll = () => st({ c: s.c.map((x) => Object.assign({}, x, { rec: !any })), t: any ? s.t : 0 });
o.mark = () => st({ mk: s.mk + 1 });
o.msg = s.mk > 0 ? 'Segnato (' + s.mk + '): il punto resta nella clip di ogni camera che registra.' : (any ? 'REC avviato su tutte le camere.' : 'Tutte le camere sono pronte.');
o.loseText = s.lost ? 'Esempio: la camera 3 torna online' : 'Esempio: la camera 3 perde il segnale'; o.loseCam = () => st({ lost: !s.lost });
const HB = (typeof hb !== 'undefined' && hb) || {}, APPM = typeof window !== 'undefined' && window.CIAK && window.CIAK.modo === 'app';
const LK = typeof anyRec !== 'undefined' ? anyRec : any; o.modeLockC = LK ? 'lock' : ''; o.modeLockA = String(!!LK);
o.noop = o.noop || (() => {});
const MAIN = String(HB['modo-principale'] || 'video').toLowerCase(), FOTO1 = MAIN === 'foto';
o.oRec = FOTO1 ? 5 : 3; o.oSc = FOTO1 ? 3 : 5;
const zv = HB.zoom ? Number(HB.zoom) : s.zoom; o.zv = zv; o.zoomT = zv.toFixed(1).replace('.', ',') + '×'; o.zrDeg = Math.round(-135 + (zv - 1) / 4 * 270);
const OG = [1, 2, 5, 10, 30], PR = [60, 300, 600, 0], og = HB['scatto-ogni'] ? Number(HB['scatto-ogni']) : s.perpOgni, pr = HB['scatto-per'] != null && HB['scatto-per'] !== '' ? Number(HB['scatto-per']) : s.perpPer;
const pp = (a, b) => JSON.stringify({ ogni: a, per: b });
OG.forEach((v, i) => { o['go' + i] = v === og ? 'on' : ''; o['ago' + i] = String(v === og); o['tgo' + i] = v + ' s'; o['ppgo' + i] = pp(v, pr); o['hgo' + i] = () => st({ perpOgni: v }); });
PR.forEach((v, i) => { o['gp' + i] = v === pr ? 'on' : ''; o['agp' + i] = String(v === pr); o['tgp' + i] = v === 0 ? 'Finché non fermo' : (v / 60) + ' min'; o['ppgp' + i] = pp(og, v); o['hgp' + i] = () => st({ perpPer: v }); });
o.perpTxt = 'ogni ' + og + ' s · ' + (pr === 0 ? 'finché fermo' : 'per ' + (pr / 60) + ' min'); o.perpOpen = s.perpOpen; o.pOpenA = String(!!s.perpOpen); o.togglePerp = () => st({ perpOpen: !s.perpOpen, infoOpen: false });
o.infoOpen = s.infoOpen; o.infoA = String(!!s.infoOpen); o.toggleInfo = () => st({ infoOpen: !s.infoOpen, perpOpen: false });
o.bbPay = JSON.stringify({ on: o.abAll !== 'true', ogni: og, per: pr });
o.recText = o.recText.indexOf('STOP') === 0 ? 'STOP' : 'REC';
const PN = HB['preset-nome'] != null ? String(HB['preset-nome']) : (APPM ? '' : 'Studio');
o.hasPreset = !!PN; o.presetLine = PN ? 'Preset: ' + PN : 'Nessun preset'; o.presetBtn = PN ? 'Modifica' : 'Scegli preset';
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@HM@':str(hm),'@H1@':str(h1),'@GC@':gc,'@GG@':str(gg),'@AR@':ar,'@BM@':str(bm),'@BACK@':BACK_HTML,'@THEME@':theme,'@VIEW@':view,'@CP@':('cp' if view=='scroll' else ''),'@MS@':str(ms),'@TILES@':tiles}.items():
        page=page.replace(k,v)
    return page
# nome, W, H, px, hm, h1, colonne, gap, aspect ratio, vista, margine barra
LAY=[('PC',1440,1000,48,24,40,'repeat(3,minmax(0,1fr))',20,'16/9','auto',48),
     ('iPad',820,1280,24,20,34,'repeat(2,minmax(0,1fr))',16,'16/10','auto',24),
     ('Telefono',390,1100,16,14,28,'minmax(0,1fr)',12,'3/4','scroll',14)]
boards={}
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,W,H,px,hm,h1,gc,gg,ar,view,bm in LAY:
        thn='Scuro' if th=='dark' else 'Chiaro'
        fn=f'Regia-{lay}-{thn}.dc.html'
        open(os.path.join(PROJ,fn),'w').write(build(f'Regia in sessione · {lay} · {thn.lower()}',W,H,th,px,hm,h1,gc,gg,ar,view,bm,lay=='PC',{'PC':3,'iPad':2,'Telefono':1}[lay]))
        boards[fn]={"page":"regia","x":x,"y":row*(1400+120),"w":W,"h":H,"title":f'Regia in sessione · {lay} · {thn.lower()}',"is_interactive":True}
        x+=W+80
json.dump(boards,open(os.path.join(HERE,'boards.json'),'w'),ensure_ascii=False,indent=1)
