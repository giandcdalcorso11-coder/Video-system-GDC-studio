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
    return M.build(page,'11-collegamento-permessi','Collegamento e permessi','Permessi',P_RULES,[('<p class="step">{{stepText}}</p>','<p class="step" data-ciak-bind="camera-nome">{{stepText}}</p>')],[],override=P_OVERRIDE)
# ---------- 12 · Camera in ripresa (schermo del telefono, adattato alla finestra)
C_RULES=COMMON+[
 ('onClick="{{toggleMenu}}"','data-ciak-action="menu-camera" data-ciak-locale'),
 ('>Cambia il nome<','data-ciak-action="cambia-nome"'),
 ('>Tieni lo schermo acceso<','data-ciak-action="tieni-schermo-acceso"'),
 ('>Esci dalla sessione<','data-ciak-action="esci-sessione"'),
 ('onClick="{{sz1}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":1}\''),
 ('onClick="{{sz2}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":2}\''),
 ('onClick="{{sz3}}"','data-ciak-action="zoom" data-ciak-payload=\'{"valore":3}\''),
 ('onClick="{{shot}}"','data-ciak-action="foto"'),
 ('onClick="{{toggleRec}}"','data-ciak-action="{{recAct}}"'),
 ('onClick="{{togglePerm}}"','data-ciak-action="esempio-comandi" data-ciak-locale'),
]
C_REPL=[
 ('<span class="pil">Camera 3</span>','<span class="pil" data-ciak-bind="camera-nome">Camera 3</span>'),
 ('REC {{tc}}</span>','REC <span data-ciak-bind="tempo">{{tc}}</span></span>'),
 ('<span class="pil">Batteria 64%</span>','<span class="pil" data-ciak-bind="batteria">Batteria 64%</span>'),
 ('<span class="pil">Diretto · 88 ms</span>','<span class="pil" data-ciak-bind="collegamento">Diretto · 88 ms</span>'),
 ('<span>{{modeText}}</span><span>Spazio 2 h 10 min</span><span>{{clips}} clip</span>','<span data-ciak-bind="modo-testo">{{modeText}}</span><span data-ciak-bind="spazio">Spazio 2 h 10 min</span><span><span data-ciak-bind="clip-n">{{clips}}</span> clip</span>'),
 ('<div class="orbs" aria-hidden="true">','<div data-ciak-slot="video" style="position:absolute;inset:0;z-index:0"></div><div class="orbs" aria-hidden="true">',True),
]
C_LREPL=[("o.stpCls = s.rec ? 'stp' : '';","o.recAct = s.rec ? 'stop' : 'rec'; o.stpCls = s.rec ? 'stp' : '';")]
C_OVERRIDE="Object.assign({}, B.comandi ? { perm: B.comandi === 'si' } : {}, B.registra ? { rec: B.registra === 'si' } : {})"
def build_camera(page):
    return M.build(page,'12-camera-in-ripresa','Camera in ripresa','Camera',C_RULES,C_REPL,C_LREPL,only='tel',fit=True,override=C_OVERRIDE)
# ---------- 13 · Invio file
CL_ITEM='<div class="cl2 gl" data-ciak-list="clip"><sc-for list="{{clips}}" as="h"><div><span class="n">{{h.n}}</span><div class="s {{h.sc}}"><span>{{h.s}}</span><span>{{h.z}}</span></div><sc-if value="{{h.r}}" hint-placeholder-val="{{ false }}"><div class="bar4"><i style="width:{{h.w}}%"></i></div></sc-if></div></sc-for></div>'
I_RULES=COMMON+[
 ('onClick="{{resume}}"','data-ciak-action="riprendi-invio"'),
 ('onClick="{{cut}}"','data-ciak-action="esempio-interruzione" data-ciak-locale'),
 ('onClick="{{keep}}"','data-ciak-action="esempio-tieni-file" data-ciak-locale'),
 ('onClick="{{endIt}}"','data-ciak-action="esempio-fine-sessione" data-ciak-locale'),
 ('onClick="{{restart}}"','data-ciak-action="esempio-ricomincia" data-ciak-locale'),
 ('>Torna alla Home<','data-ciak-action="torna-alla-home"'),
]
I_REPL=[
 (r'RE:<div class="cl2 gl">.*?</sc-if></div></div>(?=\n<div class="chs2">)',CL_ITEM),
 (r'RE:<div class="cl2 gl">.*?</sc-if></div></div>(?=<p class="mut" style="font-size:18px;margin:0">\{\{delNote\}\})',CL_ITEM),
 ('<div class="sum2"><span>{{doneT}}</span><span>{{gbT}}</span></div>','<div class="sum2"><span data-ciak-bind="clip-testo">{{doneT}}</span><span data-ciak-bind="gb-testo">{{gbT}}</span></div>'),
 ('<span>{{net}}</span>','<span data-ciak-bind="collegamento">{{net}}</span>'),
 ('{{delNote}}</p>','<span data-ciak-bind="nota-file">{{delNote}}</span></p>'),
 ('<strong>Attenzione: 2 clip (1,1 GB) sono ancora solo su questo dispositivo.</strong>','<strong>Attenzione: <span data-ciak-bind="clip-rimaste">2 clip (1,1 GB)</span> sono ancora solo su questo dispositivo.</strong>'),
 ('{{tries}} di 6','<span data-ciak-bind="tentativo">{{tries}}</span> di 6'),
 ('<p class="step">{{stepText}}</p>','<p class="step">{{stepText}}</p>'),
]
I_LREPL=[("o.endIt = () => st({ step: 'end' });","""const hlc = hli.clip, CLS = { consegnata: 'ok' };
o.clips = hlc ? hlc.map((c) => ({ n: c.nome, z: c.dimensione || '', s: c.testo || ({ consegnata: 'Consegnata e controllata ✓', 'in-invio': 'Invio · ' + (c.percentuale || 0) + '%', 'in-coda': 'In coda', 'in-pausa': 'In pausa · ' + (c.percentuale || 0) + '%', 'sul-telefono': 'Resta sul dispositivo' })[c.stato] || '', sc: c.stato === 'consegnata' ? 'ok' : '', r: c.stato === 'in-invio' || c.stato === 'in-pausa', w: c.percentuale || 0 })) : [0, 1, 2].map((i) => ({ n: o['fn' + i], z: o['sz' + i], s: o['ss' + i], sc: o['sc' + i], r: o['r' + i], w: o['w' + i] }));
if (hb['avanzamento-pct'] != null) o.pct = +hb['avanzamento-pct']; if (hb['clip-rimaste-n'] != null) { o.left = +hb['clip-rimaste-n'] > 0; o.noLeft = !o.left; }
o.paused = hb.fase === 'interrotto' ? true : o.paused;
o.endIt = () => st({ step: 'end' });""")]
I_OVERRIDE="(B.fase && ({ invio: 'send', interrotto: 'send', consegnati: 'done', terminata: 'end' })[B.fase] ? { step: ({ invio: 'send', interrotto: 'send', consegnati: 'done', terminata: 'end' })[B.fase] } : {})"
def build_invio(page):
    return M.build(page,'13-invio-file','Invio file e fine sessione','Invio',I_RULES,I_REPL,I_LREPL,override=I_OVERRIDE)
