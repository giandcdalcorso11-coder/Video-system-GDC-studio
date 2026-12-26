# Schermata 08 · Dettagli camera (finestra sopra la regia) in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
RULES=[
 ('aria-label="Chiudi"','data-ciak-action="chiudi"'),
 ('onClick="{{toggleRec}}"','data-ciak-action="{{recAct}}" data-ciak-payload="{{idPay}}"'),
 ('onClick="{{setV}}"',"data-ciak-action=\"modo\" data-ciak-payload='{{pModoV}}'"),
 ('onClick="{{setT}}"',"data-ciak-action=\"modo\" data-ciak-payload='{{pModoT}}'"),
 ('onClick="{{si0}}"',"data-ciak-action=\"intervallo-timelapse\" data-ciak-payload='{{pI0}}'"),
 ('onClick="{{si1}}"',"data-ciak-action=\"intervallo-timelapse\" data-ciak-payload='{{pI1}}'"),
 ('onClick="{{si2}}"',"data-ciak-action=\"intervallo-timelapse\" data-ciak-payload='{{pI2}}'"),
 ('onClick="{{si3}}"',"data-ciak-action=\"intervallo-timelapse\" data-ciak-payload='{{pI3}}'"),
 ('onClick="{{si4}}"',"data-ciak-action=\"intervallo-timelapse\" data-ciak-payload='{{pI4}}'"),
 ('onClick="{{setQS}}"',"data-ciak-action=\"qualita-camera\" data-ciak-payload='{{pQS}}'"),
 ('onClick="{{setQA}}"',"data-ciak-action=\"qualita-camera\" data-ciak-payload='{{pQA}}'"),
 ('onClick="{{zMeno}}"',"data-ciak-action=\"zoom-camera\" data-ciak-payload='{{zMenoPay}}'"),
 ('onClick="{{zPiu}}"',"data-ciak-action=\"zoom-camera\" data-ciak-payload='{{zPiuPay}}'"),
 ('onClick="{{tRec}}"',"data-ciak-action=\"comandi-telefono\" data-ciak-payload='{{pRec}}'"),
 ('onClick="{{tFix}}"',"data-ciak-action=\"postazione-fissa\" data-ciak-payload='{{pFix}}'"),
 ('onClick="{{tSb}}"',"data-ciak-action=\"standby\" data-ciak-payload='{{pSb}}'"),
 ('>Vedi i file<','data-ciak-action="apri-trasferimenti" data-ciak-payload="{{idPay}}"'),
 ('>Vedi i pass<','data-ciak-action="vedi-pass"'),
 ('onClick="{{startEdit}}"','data-ciak-action="rinomina-apri" data-ciak-locale'),
 ('onClick="{{cancel}}"','data-ciak-locale'),
]
REPL=[
 ('<span class="num">2</span>','<span class="num" data-ciak-bind="numero" data-ciak-demo>2</span>'),
 ('<b>64%</b>','<b data-ciak-bind="batteria" data-ciak-demo>64%</b>'),
 ('<b>2 h 10 min</b>','<b data-ciak-bind="spazio" data-ciak-demo>2 h 10 min</b>'),
 ('<div class="pv2"><span class="num"','<div class="pv2"><div class="slv" data-ciak-slot="anteprima" data-id="{{idPay}}" style="position:absolute;inset:0"></div><span class="num"'),
 ('<b>{{stato}}</b>','<b data-ciak-bind="stato">{{stato}}</b>'),
 ('<b>Diretto · 88 ms</b>','<b data-ciak-bind="collegamento" data-ciak-demo>Diretto · 88 ms</b>'),
 ('<span>3 clip · 1,2 GB<small>2 trasferite e verificate · 1 sulla camera</small></span>','<span><span data-ciak-bind="file-titolo" data-ciak-demo>3 clip · 1,2 GB</span><small data-ciak-bind="file-nota" data-ciak-demo>2 trasferite e verificate · 1 sulla camera</small></span>'),
 ('<button class="pen ok" aria-label="Salva il nome"','<button class="pen ok" data-ciak-action="rinomina-camera" data-ciak-payload="{{namePay}}" data-ciak-locale aria-label="Salva il nome"'),
 ('<button class="dg {{sure}}" onClick="{{disc}}">{{discText}}</button>','<sc-if value="{{asking}}" hint-placeholder-val="{{ false }}"><button class="dg sure" data-ciak-action="rimuovi" data-ciak-payload="{{idPay}}" data-ciak-locale onClick="{{disc}}">{{discText}}</button></sc-if><sc-if value="{{notAsking}}" hint-placeholder-val="{{ true }}"><button class="dg" data-ciak-locale onClick="{{disc}}">{{discText}}</button></sc-if>'),
]
OVERRIDE="{ name: B['nome-camera'] || (window.CIAK.modo === 'app' ? '' : this.state.name), rec: B.registrando ? B.registrando === 'si' : this.state.rec, m: B.modo ? (B.modo === 'timelapse' ? 'T' : 'V') : this.state.m, iv: B.intervallo ? Math.max(0, [1, 2, 5, 10, 30].indexOf(Number(B.intervallo))) : this.state.iv, q: B.qualita ? (B.qualita === 'alta' ? 'A' : 'S') : this.state.q, zoom: B.zoom ? Math.round(Number(B.zoom) * 10) : this.state.zoom, perm: B['comandi-telefono'] ? B['comandi-telefono'] === 'si' : this.state.perm, fix: B['postazione-fissa'] ? B['postazione-fissa'] === 'si' : this.state.fix, sb: B.standby ? B.standby === 'si' : this.state.sb, gone: B.rimossa ? B.rimossa === 'si' : this.state.gone }"
LREPL=[
 ("const ZMN = 5;","const ZMN = hb['zoom-min'] != null ? Math.round(10 * (Number(hb['zoom-min']) || 1)) : (window.CIAK.modo === 'app' ? 10 : 5);"),
 ("const IDX = 2, TO = s.tor, WB = s.wb, TOK = true, WOK = true;","const IDX = hb['camera-id'] != null ? hb['camera-id'] : 2, TO = hb.torcia != null ? hb.torcia === 'si' : s.tor, WB = hb.bianco || s.wb, TOK = hb['torcia-disponibile'] != null ? hb['torcia-disponibile'] === 'si' : window.CIAK.modo !== 'app', WOK = hb['bianco-disponibile'] != null ? hb['bianco-disponibile'] === 'si' : window.CIAK.modo !== 'app';"),
 ("o.name = s.name;","const PY = (x) => JSON.stringify(Object.assign({ id: hb['camera-id'] }, x)); o.idPay = PY({}); o.camId = hb['camera-id'] || ''; o.recAct = s.rec ? 'stop' : 'rec'; o.namePay = PY({ nome: (s.name || '').trim() }); o.pModoV = PY({ modo: 'video' }); o.pModoT = PY({ modo: 'timelapse' }); [1, 2, 5, 10, 30].forEach((n, i) => { o['pI' + i] = PY({ secondi: n }); }); o.pQS = PY({ qualita: 'standard' }); o.pQA = PY({ qualita: 'alta' }); o.pRec = PY({ on: !s.perm }); o.pFix = PY({ on: !s.fix }); o.pSb = PY({ on: !s.sb }); o.zMenoPay = PY({ valore: Math.max(10, s.zoom - 5) / 10 }); o.zPiuPay = PY({ valore: Math.min(50, s.zoom + 5) / 10 }); o.notAsking = !s.ask;\no.name = s.name;"),
 ("o.proNote = s.m === 'T' || s.q === 'A';","o.proNote = hb['pro-attivo'] !== 'si' && (s.m === 'T' || s.q === 'A');"),
]
CSSX='.r[style*="width:1180px"] .pv2{aspect-ratio:21/8}.r{display:flex;flex-direction:column}.r>.fnd,.r>.dim{position:absolute;inset:0}.stage{min-height:0;flex:1}.r[style*="width:1180px"] .stage{padding:24px}.r[style*="width:820px"] .stage{padding:32px}.r[style*="width:390px"] .stage{padding:0;align-items:flex-end}'
def build(page):
    return M.build(page,'08-dettagli-camera','Dettagli camera','Dettagli',RULES,REPL,LREPL,extra_css=CSSX,override=OVERRIDE)
