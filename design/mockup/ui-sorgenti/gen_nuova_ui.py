# Schermata 05 · Nuova sessione in formato "codice vivo".
import multi_ui as M
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('class="hlp"','data-ciak-action="aiuto"',True),
 ('onClick="{{create}}"','data-ciak-action="crea-sessione" data-ciak-payload="{{createPay}}"'),
 ('onClick="{{togglePers}}"','data-ciak-action="personalizza" data-ciak-locale'),
 ('onClick="{{camDown}}"','data-ciak-action="camere-previste" data-ciak-locale'),
 ('onClick="{{camUp}}"','data-ciak-action="camere-previste" data-ciak-locale'),
 ('onClick="{{tCmd}}"','data-ciak-action="comandi-telefoni" data-ciak-locale'),
 ('onClick="{{tConf}}"','data-ciak-action="chiedi-conferma" data-ciak-locale'),
 ('onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale'),
 ('onClick="{{copyCode}}"','data-ciak-action="copia-codice" data-ciak-payload="{{codePay}}" data-ciak-locale'),
 ('onClick="{{addCam}}"','data-ciak-action="esempio-arriva-camera" data-ciak-locale'),
 ('onClick="{{back}}"','data-ciak-action="esempio-indietro" data-ciak-locale'),
 ('>Apri la regia<','data-ciak-action="apri-regia"'),
 ('>Aiuto<','data-ciak-action="aiuto"',True),
 ('>Accedi o crea un account<','data-ciak-action="accedi"',True),
]
REPL=[
 ('<input id="sn" class="inp" type="text" value="Sessione del 9 dicembre" style="letter-spacing:0">','<input id="sn" class="inp" type="text" value="{{nome}}" style="letter-spacing:0" onInput="{{inNome}}" data-ciak-bind="nome-sessione">'),
 (r'RE:<div class="chs" role="group" aria-label="Preset">.*?</div>(?=<p class="sm2">\{\{presetNote\}\}</p>)','<div class="chs" role="group" aria-label="Preset" data-ciak-list="preset"><sc-for list="{{presets}}" as="h"><button class="pp {{h.on}}" aria-pressed="{{h.a}}" data-ciak-action="scegli-preset" data-ciak-payload="{{h.p}}" data-ciak-locale onClick="{{h.go}}">{{h.nome}}</button></sc-for></div>'),
 ('RE:<sc-if value="\\{\\{c1\\}\\}".*?</div></sc-if>\n<sc-if value="\\{\\{c2\\}\\}".*?</div></sc-if>','<sc-for list="{{camL}}" as="h"><div data-ciak-camera="{{h.id}}"><span>{{h.nome}}</span><sc-if value="{{h.ok}}" hint-placeholder-val="{{ false }}"><span class="st">Collegata</span></sc-if><sc-if value="{{h.wait}}" hint-placeholder-val="{{ false }}"><span class="bt"><button data-ciak-action="rifiuta-camera" data-ciak-payload="{{h.pa}}" onClick="{{h.rif}}">Rifiuta</button><button class="ok" data-ciak-action="accetta-camera" data-ciak-payload="{{h.pa}}" onClick="{{h.acc}}">Accetta</button></span></sc-if></div></sc-for>'),
 ('<div class="cams gl">','<div class="cams gl" data-ciak-list="camere">'),
 ('<span class="cod">7F3K-92QD</span>','<span class="cod" data-ciak-bind="codice-sessione">7F3K-92QD</span>'),
 ('<button class="btn s">Copia il link</button>','<button class="btn s" data-ciak-action="copia-link">Copia il link</button>'),
 ('<svg viewBox="-2 -2 29 29" width="100%" role="img" aria-label="Codice QR della sessione"','<div data-ciak-slot="qr"><svg viewBox="-2 -2 29 29" width="100%" role="img" aria-label="Codice QR della sessione"'),
 ('fill="#141414"/></svg></div><div class="cd">','fill="#141414"/></svg></div></div><div class="cd">'),
 ('<b>{{camsTitle}}</b>','<b>Camere collegate: <span data-ciak-bind="camere-n">{{nCol}}</span> di <span data-ciak-bind="camere-max">{{cams}}</span></b>'),
]

LREPL=[
 ("state = { live: false,","state = { nome: 'Sessione del 9 dicembre', live: false,"),
 ("o.isForm = !s.live; o.isLive = s.live;","o.isForm = hb.fase ? hb.fase === 'form' : !s.live; o.isLive = hb.fase ? hb.fase === 'pronta' : s.live;"),
 ("o.presetNote = NT[s.preset];","""const PR = hli.preset || [{ id: 1, nome: 'Intervista', nota: NT[1], camere: 3 }, { id: 2, nome: 'Concerto', nota: NT[2], camere: 4 }, { id: 3, nome: 'Escape room', nota: NT[3], camere: 4 }]; const plist = [{ id: null, nome: 'Nessuno', nota: '' }].concat(PR);
o.presets = plist.map((h, i) => ({ nome: h.nome, on: s.preset === i ? 'on' : '', a: String(s.preset === i), p: JSON.stringify({ id: h.id }), go: () => st({ preset: i, cams: i === 0 ? s.cams : (h.camere || s.cams) }) })); o.presetNote = (plist[s.preset] && plist[s.preset].nota) || '';
o.nome = s.nome; o.inNome = (e) => this.setState({ nome: e.target.value }); o.createPay = JSON.stringify({ nome: s.nome, preset: plist[s.preset] ? plist[s.preset].id : null, camere: s.cams, comandi: s.cmd, conferma: s.conf }); o.codePay = JSON.stringify({ codice: hb['codice-sessione'] || '7F3K-92QD' });"""),
 ("o.back = () => st({ live: false });","""const camL = hli.camere ? hli.camere.map((h) => ({ id: h.id, nome: h.nome, ok: h.stato === 'collegata', wait: h.stato !== 'collegata', pa: JSON.stringify({ id: h.id }), acc: () => {}, rif: () => {} })) : [[1, s.c1, () => st({ c1: 2 }), () => st({ c1: 0 })], [2, s.c2, () => st({ c2: 2 }), () => st({ c2: 0 })]].filter((c) => c[1] !== 0).map((c) => ({ id: c[0], nome: 'Camera ' + c[0], ok: c[1] === 2, wait: c[1] === 1, pa: JSON.stringify({ id: c[0] }), acc: c[2], rif: c[3] }));
o.camL = camL; o.nCol = camL.filter((c) => c.ok).length; o.noCam = camL.length === 0;
o.back = () => st({ live: false });"""),
]
def build(page):
    return M.build(page,'05-nuova-sessione','Nuova sessione','Nuova',RULES,REPL,LREPL)
