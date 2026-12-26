# Schermate della camera (telefono) in formato "codice vivo": 11 Collegamento e permessi, 12 Camera in ripresa, 13 Invio file.
import multi_ui as M
COMMON=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('>Aiuto<','data-ciak-action="aiuto"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
]
# ---------- 11 · Collegamento e permessi
P_RULES=COMMON+[
 ('>Consenti fotocamera e microfono<','data-ciak-action="richiedi-permessi"'),
 ('>Riprova<','data-ciak-action="riprova-permessi"'),
 ('>Riprova con il microfono<','data-ciak-action="riprova-microfono"'),
 ('>Vai alla camera<','data-ciak-action="vai-alla-camera"'),
 ('>Lascia la sessione<','data-ciak-action="lascia-sessione"'),
 ('>Continua senza audio<','data-ciak-action="continua-senza-audio"'),
 ('onClick="{{deny}}"','data-ciak-action="esempio-non-consentire" data-ciak-locale'),
 ('onClick="{{allow}}"','data-ciak-action="esempio-consenti" data-ciak-locale'),
 ('onClick="{{micCase}}"','data-ciak-action="esempio-solo-microfono" data-ciak-locale'),
 ('onClick="{{restart}}"','data-ciak-action="esempio-ricomincia" data-ciak-locale'),
]
P_OVERRIDE="(B.fase && ({ ask: 'ask', richiesta: 'sys', pronta: 'ready', negato: 'deny', microfono: 'mic' })[B.fase] ? { step: ({ ask: 'ask', richiesta: 'sys', pronta: 'ready', negato: 'deny', microfono: 'mic' })[B.fase] } : {})"
def build_permessi(page):
    return M.build(page,'11-collegamento-permessi','Collegamento e permessi','Permessi',P_RULES,[('<p class="step">{{stepText}}</p>','<p class="step" data-ciak-bind="camera-nome" data-ciak-demo>{{stepText}}</p>'),('Collegato a “Sessione del 9 dicembre”','Collegato a “<span data-ciak-bind="nome-sessione" data-ciak-demo>Sessione del 9 dicembre</span>”'),('La regia ti ha accettato come Camera 3','La regia ti ha accettato come <span data-ciak-bind="camera-nome" data-ciak-demo>Camera 3</span>'),('<em>Diretto · 88 ms</em>','<em data-ciak-bind="collegamento" data-ciak-demo>Diretto · 88 ms</em>'),('<em>2 h 10 min</em>','<em data-ciak-bind="spazio" data-ciak-strip="Spazio " data-ciak-demo>2 h 10 min</em>'),('<em>64%</em>','<em data-ciak-bind="batteria" data-ciak-strip="Batteria " data-ciak-demo>64%</em>')],[],override=P_OVERRIDE)
# ---------- 12 · Camera in ripresa (schermo del telefono, adattato alla finestra)
C_RULES=COMMON+[
 ('aria-label="Indietro"','data-ciak-action="indietro"'),
 ('onClick="{{toggleMenu}}"','data-ciak-action="menu-camera" data-ciak-locale'),
 ('>Cambia il nome<','data-ciak-action="cambia-nome"'),
 ('>Tieni lo schermo acceso<','data-ciak-action="tieni-schermo-acceso"'),
 ('>Esci dalla sessione<','data-ciak-action="esci-sessione"'),
 ('onClick="{{sz0}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":0.5}\''),
 ('onClick="{{sz1}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":1}\''),
 ('onClick="{{sz2}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":2}\''),
 ('onClick="{{sz3}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":3}\''),
 ('onClick="{{togTor}}"','data-ciak-action="torcia" data-ciak-payload=\'{{torPay}}\''),
 ('onClick="{{togTl}}"','data-ciak-action="timelapse" data-ciak-payload=\'{{tlPay}}\''),
 ('onClick="{{togBp}}"','data-ciak-action="scatto-perpetuo" data-ciak-payload=\'{{bpPay}}\''),
 ('onClick="{{shot}}"','data-ciak-action="foto"'),
 ('onClick="{{toggleRec}}"','data-ciak-action="{{recAct}}"'),
 ('onClick="{{togglePerm}}"','data-ciak-action="esempio-comandi" data-ciak-locale'),
]
C_REPL=[
 ('<span class="pil">Camera 3</span>','<span class="pil" data-ciak-bind="camera-nome" data-ciak-demo>Camera 3</span>'),
 ('REC {{tc}}</span>','REC <span data-ciak-bind="tempo">{{tc}}</span></span>'),
 ('<span class="pil">Batteria 64%</span>','<span class="pil">Batteria <span data-ciak-bind="batteria" data-ciak-strip="Batteria " data-ciak-demo>64%</span></span>'),
 ('<span class="pil">Diretto · 88 ms</span>','<span class="pil" data-ciak-bind="collegamento" data-ciak-demo>Diretto · 88 ms</span>'),
 ('<span>{{modeText}}</span><span>{{qualText}}</span><span>Spazio 2 h 10 min</span></div><div class="fbr"><button class="pil fbt fbig" aria-label="File e trasferimenti: {{clips}} clip, {{toSend}} da inviare"><b>File e trasferimenti</b><span>{{clips}} clip · {{toSend}} da inviare</span></button>','<span data-ciak-bind="modo-testo">{{modeText}}</span><span data-ciak-bind="qualita-testo" data-ciak-demo>{{qualText}}</span><span>Spazio <span data-ciak-bind="spazio" data-ciak-strip="Spazio " data-ciak-demo>2 h 10 min</span></span></div><div class="fbr"><button class="pil fbt fbig" data-ciak-action="apri-file" aria-label="File e trasferimenti"><b>File e trasferimenti</b><span><span data-ciak-bind="clip-n" data-ciak-demo>{{clips}}</span> clip · <span data-ciak-bind="da-trasferire-n" data-ciak-demo>{{toSend}}</span> da inviare</span></button>'),
 ('<div class="orbs" aria-hidden="true">','<div data-ciak-slot="video" style="position:absolute;inset:0;z-index:0"></div><div class="orbs" aria-hidden="true">',True),
]
C_LREPL=[("const ZV = s.z; o.zmOn = true;","const ZV = hb.zoom != null ? Number(hb.zoom) : s.z; o.zmOn = hb['zoom-disponibile'] !== 'no';"),("const TOR = s.tor, TL = s.tl, BP = s.bp; o.torOk = true;","const TOR = hb.torcia != null ? hb.torcia === 'si' : s.tor, TL = hb.timelapse != null ? hb.timelapse === 'si' : s.tl, BP = hb['scatto-perpetuo'] != null ? hb['scatto-perpetuo'] === 'si' : s.bp; o.torOk = hb['torcia-disponibile'] != null ? hb['torcia-disponibile'] === 'si' : window.CIAK.modo !== 'app';"),("o.z05 = true;","o.z05 = Number(hb['zoom-min']) <= 0.5 || window.CIAK.modo !== 'app' && hb['zoom-min'] == null;"),("o.stpCls = s.rec ? 'stp' : '';","o.recAct = s.rec ? 'stop' : 'rec'; o.stpCls = s.rec ? 'stp' : '';")]
C_OVERRIDE="Object.assign({}, B.comandi ? { perm: B.comandi === 'si' } : {}, B.registra ? { rec: B.registra === 'si' } : {})"
def build_camera(page):
    return M.build(page,'12-camera-in-ripresa','Camera in ripresa','Camera',C_RULES,C_REPL,C_LREPL,only='tel',fit=True,override=C_OVERRIDE)
# ---------- 13 · Invio file
CL_ITEM='<div class="cl2 gl" data-ciak-list="clip"><sc-for list="{{clips}}" as="h"><div><span class="n"><sc-if value="{{h.sv}}" hint-placeholder-val="{{ false }}"><button class="ckb {{h.ck}}" role="checkbox" aria-checked="{{h.ak}}" aria-label="Seleziona il file" onClick="{{h.tk}}"></button></sc-if><svg class="fic {{h.ic}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v14H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path class="ck" d="M9 14l2.2 2.2L15.5 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>{{h.n}}</span><div class="s {{h.sc}}"><span class="lb {{h.lc}}">{{h.lt}}</span><span>{{h.z}}</span></div><p class="sf {{h.sc}}">{{h.s}}</p><sc-if value="{{h.r}}" hint-placeholder-val="{{ false }}"><div class="bar4"><i style="width:{{h.w}}%"></i></div></sc-if></div></sc-for></div>'
I_RULES=COMMON+[
 ('onClick="{{resume}}"','data-ciak-action="riprendi-invio"'),
 ('onClick="{{cut}}"','data-ciak-action="esempio-interruzione" data-ciak-locale'),
 ('onClick="{{keep}}"','data-ciak-action="esempio-tieni-file" data-ciak-locale'),
 ('onClick="{{endIt}}"','data-ciak-action="esempio-fine-sessione" data-ciak-locale'),
 ('onClick="{{restart}}"','data-ciak-action="esempio-ricomincia" data-ciak-locale'),
 ('>Torna alla Home<','data-ciak-action="torna-alla-home"'),
 ('>Invia alla regia<','data-ciak-action="invia-file" data-ciak-payload=\'{{invPay}}\''),
 ('>Elimina<','data-ciak-action="elimina-file" data-ciak-payload=\'{{elPay}}\''),
 ('>Elimina i file non trasferiti<','data-ciak-action="elimina-non-trasferiti"'),
]
I_REPL=[
 (r'RE:<div class="cl2 gl">.*?</sc-if></div></div>(?=\n<div class="selbar)',CL_ITEM),
 (r'RE:<div class="cl2 gl">.*?</sc-if></div></div>(?=<p class="mut" style="font-size:18px;margin:0">\{\{delNote\}\})',CL_ITEM),
 ('<div class="sum2"><span>{{doneT}}</span><span>{{gbT}}</span></div>','<div class="sum2"><span data-ciak-bind="clip-testo" data-ciak-demo>{{doneT}}</span><span data-ciak-bind="gb-testo" data-ciak-demo>{{gbT}}</span></div>'),
 ('<span>{{net}}</span>','<span data-ciak-bind="collegamento" data-ciak-demo>{{net}}</span>'),('<span>Batteria 64%</span><span>Schermo acceso</span>','<span>Batteria <span data-ciak-bind="batteria" data-ciak-strip="Batteria " data-ciak-demo>64%</span></span><span data-ciak-bind="schermo" data-ciak-demo>Schermo acceso</span>'),
 ('{{delNote}}</p>','<span data-ciak-bind="nota-file">{{delNote}}</span></p>'),
 ('<strong>Attenzione: 2 clip (1,1 GB) sono ancora solo su questo dispositivo.</strong>','<strong>Attenzione: <span data-ciak-bind="clip-rimaste">2 clip (1,1 GB)</span> sono ancora solo su questo dispositivo.</strong>'),
 ('{{tries}} di 6','<span data-ciak-bind="tentativo">{{tries}}</span> di 6'),
 ('<p class="step">{{stepText}}</p>','<p class="step">{{stepText}}</p>'),
]
I_LREPL=[("o.endIt = () => st({ step: 'end' });","""const hlc = hli.clip, CLS = { consegnata: 'ok' };
const STL = { 'sul-telefono': ['st-tel', 'Non ancora partito'], 'in-coda': ['st-coda', 'In registrazione'], 'in-invio': ['st-invio', 'In invio'], 'in-pausa': ['st-pausa', 'In pausa'], consegnata: ['st-ric', 'Ricevuto dalla regia'], salvata: ['st-sal', 'Salvato dalla regia'] }, STT = { 'sul-telefono': 'Non ancora partito: è sul telefono', 'in-coda': 'In registrazione', consegnata: 'Ricevuto dalla regia · non ancora salvato', salvata: 'Ricevuto e salvato dalla regia' };
o.clips = hlc ? hlc.map((c) => ({ n: c.nome, z: c.dimensione || '', lc: (STL[c.stato] || ['', ''])[0], lt: (STL[c.stato] || ['', ''])[1], ic: c.stato === 'salvata' ? 'ok' : '', s: c.testo || (c.stato === 'in-invio' ? 'Invio · ' + (c.percentuale || 0) + '%' : c.stato === 'in-pausa' ? 'In pausa · ' + (c.percentuale || 0) + '%' : STT[c.stato] || ''), sc: c.stato === 'salvata' ? 'ok' : '', r: c.stato === 'in-invio' || c.stato === 'in-pausa', w: c.percentuale || 0, sv: c.inviabile === 'si' || c.eliminabile === 'si', ck: (s.sel || []).indexOf(c.id) >= 0 ? 'on' : '', ak: String((s.sel || []).indexOf(c.id) >= 0), tk: () => st({ sel: (s.sel || []).indexOf(c.id) >= 0 ? s.sel.filter((x) => x !== c.id) : (s.sel || []).concat([c.id]) }) })) : (window.CIAK.modo === 'app' ? [] : [0, 1, 2]).map((i) => ({ sv: o['sv' + i], ck: o['ck' + i], ak: o['ak' + i], tk: o['tk' + i], n: o['fn' + i], z: o['sz' + i], lc: o['lc' + i], lt: o['lt' + i], ic: o['ic' + i], s: o['ss' + i], sc: o['sc' + i], r: o['r' + i], w: o['w' + i] }));
if (hb['avanzamento-pct'] != null) o.pct = +hb['avanzamento-pct']; if (hb['clip-rimaste-n'] != null) { o.left = +hb['clip-rimaste-n'] > 0; o.noLeft = !o.left; }
o.paused = hb.fase === 'interrotto' ? true : o.paused;
o.endIt = () => st({ step: 'end' });
if (hlc) { const SL = s.sel || [], ok = hlc.filter((c) => c.inviabile === 'si' || c.eliminabile === 'si'), ii = hlc.filter((c) => c.inviabile === 'si' && SL.indexOf(c.id) >= 0).map((c) => c.id), ee = hlc.filter((c) => c.eliminabile === 'si' && SL.indexOf(c.id) >= 0).map((c) => c.id); o.selCls = ok.length ? '' : 'hd0'; o.selAllT = ok.every((c) => SL.indexOf(c.id) >= 0) ? 'Deseleziona tutti' : 'Seleziona tutti'; o.togAll = () => st({ sel: ok.every((c) => SL.indexOf(c.id) >= 0) ? [] : ok.map((c) => c.id) }); o.invPay = JSON.stringify({ ids: ii }); o.elPay = JSON.stringify({ ids: ee }); o.invDis = String(ii.length === 0 || hb['regia-collegata'] === 'no'); o.elDis2 = String(ee.length === 0); }""")]
I_OVERRIDE="(B.fase && ({ invio: 'send', interrotto: 'send', consegnati: 'done', terminata: 'end' })[B.fase] ? { step: ({ invio: 'send', interrotto: 'send', consegnati: 'done', terminata: 'end' })[B.fase] } : {})"
def build_invio(page):
    return M.build(page,'13-invio-file','Invio file e fine sessione','Invio',I_RULES,I_REPL,I_LREPL,override=I_OVERRIDE)
