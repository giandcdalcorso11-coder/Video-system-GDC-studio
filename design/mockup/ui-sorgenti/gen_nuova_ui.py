# Schermata 05 · Nuova sessione in formato "codice vivo".
import os
import multi_ui as M
RULES=[
 ('onClick="{{setDC}}"',"data-ciak-action=\"destinazione\" data-ciak-payload='{\"dest\":\"cartella\"}' data-ciak-locale"),
 ('onClick="{{setDM}}"',"data-ciak-action=\"destinazione\" data-ciak-payload='{\"dest\":\"memoria\"}' data-ciak-locale"),
 ('>Scegli cartella<','data-ciak-action="cambia-cartella"'),
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('class="hlp"','data-ciak-action="aiuto"',True),
 ('onClick="{{create}}"','data-ciak-action="crea-sessione" data-ciak-payload="{{createPay}}"'),
 ('onClick="{{togglePers}}"','data-ciak-action="personalizza" data-ciak-locale'),
 ('onClick="{{camDown}}"','data-ciak-action="camere-previste" data-ciak-locale',True),
 ('onClick="{{camUp}}"','data-ciak-action="camere-previste" data-ciak-locale',True),
 ('onClick="{{tCmd}}"','data-ciak-action="comandi-telefoni" data-ciak-locale',True),
 ('onClick="{{tConf}}"','data-ciak-action="chiedi-conferma" data-ciak-locale',True),
 ('onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale'),
 ('onClick="{{copyCode}}"','data-ciak-action="copia-codice" data-ciak-payload="{{codePay}}" data-ciak-locale'),
 ('onClick="{{addCam}}"','data-ciak-action="esempio-arriva-camera" data-ciak-locale'),
 ('onClick="{{back}}"','data-ciak-action="esempio-indietro" data-ciak-locale'),
 ('>Apri la regia<','data-ciak-action="apri-regia"'),
 ('onClick="{{saveNew}}"','data-ciak-action="salva-preset" data-ciak-payload="{{newPay}}" data-ciak-locale',True),
 ('onClick="{{cancelNew}}"','data-ciak-action="annulla-preset" data-ciak-locale',True),
 ('>Aiuto<','data-ciak-action="aiuto"',True),
 ('>Accedi o crea un account<','data-ciak-action="accedi"',True),
]
REPL=[
 ('<span class="pth">{{fpath}}</span><span class="sm2">{{fstat}}</span>','<span class="pth" data-ciak-bind="cartella-percorso" data-ciak-demo>{{fpath}}</span><span class="sm2" data-ciak-bind="cartella-stato" data-ciak-demo>{{fstat}}</span>'),
 ('<input id="sn" class="inp" type="text" value="Sessione del 9 dicembre" style="letter-spacing:0">','<input id="sn" class="inp" type="text" value="{{nome}}" placeholder="{{nomePh}}" style="letter-spacing:0" onInput="{{inNome}}" data-ciak-bind="nome-sessione">'),
 (r'RE:<div class="chs" role="group" aria-label="Preset">.*?</div>(?=<p class="sm2">\{\{presetNote\}\}</p>)','<div class="chs" role="group" aria-label="Preset" data-ciak-list="preset"><sc-for list="{{presets}}" as="h"><button class="pp {{h.on}}" aria-pressed="{{h.a}}" data-ciak-action="scegli-preset" data-ciak-payload="{{h.p}}" data-ciak-locale onClick="{{h.go}}">{{h.nome}}</button></sc-for><button class="pp new" data-ciak-action="nuovo-preset" data-ciak-locale onClick="{{openNew}}">+ Nuovo preset</button></div>'),
 ('RE:<sc-if value="\\{\\{c1\\}\\}".*?</div></sc-if>\n<sc-if value="\\{\\{c2\\}\\}".*?</div></sc-if>','<sc-for list="{{camL}}" as="h"><div data-ciak-camera="{{h.id}}"><span>{{h.nome}}</span><sc-if value="{{h.ok}}" hint-placeholder-val="{{ false }}"><span class="st">Collegata</span></sc-if><sc-if value="{{h.wait}}" hint-placeholder-val="{{ false }}"><span class="bt"><button data-ciak-action="rifiuta-camera" data-ciak-payload="{{h.pa}}" onClick="{{h.rif}}">Rifiuta</button><button class="ok" data-ciak-action="accetta-camera" data-ciak-payload="{{h.pa}}" onClick="{{h.acc}}">Accetta</button></span></sc-if></div></sc-for>'),
 ('<div class="cams gl">','<div class="cams gl" data-ciak-list="camere">'),
 ('<span class="cod">7F3K-92QD</span>','<span class="cod" data-ciak-bind="codice-sessione">7F3K-92QD</span>'),
 ('<button class="btn s">Copia il link</button>','<button class="btn s" data-ciak-action="copia-link">Copia il link</button>'),
 ('<svg viewBox="-2 -2 29 29" width="100%" role="img" aria-label="Codice QR della sessione"','<div data-ciak-slot="qr"><svg viewBox="-2 -2 29 29" width="100%" role="img" aria-label="Codice QR della sessione"'),
 ('fill="#141414"/></svg></div><div class="cd">','fill="#141414"/></svg></div></div><div class="cd">'),
 ('<b>{{camsTitle}}</b>','<b>Camere collegate: <span data-ciak-bind="camere-n">{{nCol}}</span> di <span data-ciak-bind="camere-max">{{cams}}</span></b>'),
]

_gn=open(os.path.join(M.HERE,'../06-nuova-sessione/sorgenti/gen_nuova.py')).read()
_i=_gn.index('const CF = (c)'); _j=_gn.index('\n',_gn.index('o.newPay = JSON.stringify'))
PRESET_CANVAS=_gn[_i:_j]
LREPL=[
 ("renderVals() {","ripristina() { try { const j = JSON.parse(sessionStorage.getItem('ciak-nuova') || 'null'); if (j) this.setState(j); } catch (e) {} this.__rip = true; if (!this.__ck) { this.__ck = 1; document.addEventListener('ciak', (e) => { if (e.detail && e.detail.action === 'crea-sessione') { this.__fatto = true; try { sessionStorage.removeItem('ciak-nuova'); } catch (x) {} } }); } }\nsalva(s) { if (this.__fatto || !this.__rip) return; try { const K = ['nome', 'preset', 'main', 'res', 'cmd', 'conf', 'stat', 'pc', 'del', 'view', 'dest', 'pers', 'custom'], o = {}; K.forEach((k) => { o[k] = s[k]; }); sessionStorage.setItem('ciak-nuova', JSON.stringify(o)); } catch (e) {} }\nrenderVals() {"),
 ("componentDidMount() {","componentDidMount() { this.ripristina();"),
 ("state = { dest: 'cartella', live: false,","state = { dest: 'cartella', nome: '', live: false,"),
 ("o.isForm = !s.live; o.isLive = s.live;","o.nomePh = 'Sessione del ' + new Date().toLocaleDateString('it-IT', { day: 'numeric', month: 'long' }); o.isForm = hb.fase ? hb.fase === 'form' : !s.live; o.isLive = hb.fase ? hb.fase === 'pronta' : s.live;"),
 (PRESET_CANVAS,"""const PRO = hb.piano === 'pro'; const CF = (c) => Object.assign({ main: 'Video', res: '1080p', cmd: false, conf: true, stat: false, pc: false, del: false, view: 'Automatico' }, c || {});
const PL = [{ id: null, nome: 'Nessuno', nota: '', cfg: CF() }, { id: 'studio', nome: 'Studio', nota: NT[1], cfg: CF() }, { id: 'sport', nome: 'Sport', nota: NT[2], cfg: CF({ pc: true, conf: false, view: 'Scorrimento' }) }, { id: 'esperienze', nome: 'Esperienze', nota: NT[3], cfg: CF({ cmd: true, conf: false, stat: true }) }, { id: 'eventi', nome: 'Eventi', nota: NT[4], cfg: CF({ pc: true, del: true, stat: true, view: 'Scorrimento' }) }].concat((hli.preset || []).map((h) => ({ id: h.id, nome: h.nome, nota: h.info || '', cfg: CF(Object.assign({}, h.valori || {}, { cmd: !!(h.valori && h.valori.rec) })) }))).concat(s.custom);
const CUR = { main: s.main, res: s.res, cmd: s.cmd, conf: s.conf, stat: s.stat, pc: s.pc, del: s.del, view: s.view };
o.presets = PL.map((h, i) => ({ nome: h.nome, on: s.preset === i ? 'on' : '', a: String(s.preset === i), p: JSON.stringify({ id: h.id }), go: () => st(Object.assign({ preset: i }, CF(h.cfg))) })); o.presetNote = (PL[s.preset] && PL[s.preset].nota) || '';
o.mains = ['Video', 'Foto', 'Time-lapse', 'Rallentatore 2×'].map((m, i) => ({ nome: m === 'Rallentatore 2×' ? 'Slow motion (0,5×)' : m, pro: i > 1 && !PRO ? 'pro' : '', on: s.main === m ? 'on' : '', a: String(s.main === m), p: JSON.stringify({ modo: m }), go: () => st({ main: m }) }));
o.ress = ['720p', '1080p', '4K'].map((m, i) => ({ nome: m, pro: i > 1 && !PRO ? 'pro' : '', on: s.res === m ? 'on' : '', a: String(s.res === m), p: JSON.stringify({ qualita: m }), go: () => st({ res: m }) }));
o.views = ['Automatico', 'Singola', 'Scorrimento', 'Personalizzato'].map((m) => ({ nome: m, on: s.view === m ? 'on' : '', a: String(s.view === m), p: JSON.stringify({ vista: m }), go: () => st({ view: m }) }));
['cmd', 'conf', 'stat', 'pc', 'del'].forEach((k) => { o['k_' + k] = s[k] ? 'on' : ''; o['a_' + k] = String(!!s[k]); o['t_' + k] = () => st({ [k]: !s[k] }); });
const why = []; if (s.main === 'Time-lapse') why.push('il time-lapse'); if (s.main === 'Rallentatore 2×') why.push('la slow motion'); if (s.res === '4K') why.push('il 4K'); o.hasPro = why.length > 0 && !PRO; o.camNote = PRO ? 'Con il tuo piano puoi collegare fino a 8 camere.' : 'Fino a 4 camere sono gratis. Da 5 in su (fino a 8) serve il Pro o un pass a ore.'; o.proWhy = 'Hai scelto funzioni Pro: ' + why.join(', ') + '.';
o.newP = s.newP; o.npName = s.npName; o.npInfo = s.npInfo; o.openNew = () => st({ newP: true, npName: '', npInfo: '' }); o.cancelNew = () => st({ newP: false }); o.inNp = (e) => this.setState({ npName: e.target.value }); o.inNpInfo = (e) => this.setState({ npInfo: e.target.value });
o.saveNew = () => { const nm = (s.npName || '').trim(); if (!nm) return; if (hli.preset) { st({ newP: false }); return; } st({ custom: s.custom.concat([{ id: 'nuovo-' + s.custom.length, nome: nm, nota: (s.npInfo || '').trim() || (nm + ': le impostazioni di questa sessione.'), cfg: CUR }]), preset: 5 + s.custom.length, newP: false }); };
o.newPay = JSON.stringify({ preset: { nome: (s.npName || '').trim(), info: (s.npInfo || '').trim(), valori: Object.assign({}, CUR, { rec: CUR.cmd }) } });
this.salva(s); o.nome = s.nome; o.inNome = (e) => this.setState({ nome: e.target.value }); o.createPay = JSON.stringify({ nome: s.nome, preset: PL[s.preset] ? PL[s.preset].id : null, comandi: s.cmd, conferma: s.conf, impostazioni: Object.assign({}, CUR, { rec: CUR.cmd }) }); o.codePay = JSON.stringify({ codice: hb['codice-sessione'] || '7F3K-92QD' });"""),

 ("o.hasAcc = s.acc; o.noAcc = !s.acc;","const ha = s.accSet ? s.acc : (hb.account ? hb.account === 'si' : s.acc); o.hasAcc = ha; o.noAcc = !ha;"),
 ("o.back = () => st({ live: false });","""const camL = hli.camere ? hli.camere.map((h) => ({ id: h.id, nome: h.nome, ok: h.stato === 'collegata', wait: h.stato !== 'collegata', pa: JSON.stringify({ id: h.id }), acc: () => {}, rif: () => {} })) : [[1, s.c1, () => st({ c1: 2 }), () => st({ c1: 0 })], [2, s.c2, () => st({ c2: 2 }), () => st({ c2: 0 })]].filter((c) => c[1] !== 0).map((c) => ({ id: c[0], nome: 'Camera ' + c[0], ok: c[1] === 2, wait: c[1] === 1, pa: JSON.stringify({ id: c[0] }), acc: c[2], rif: c[3] }));
o.camL = camL; o.nCol = camL.filter((c) => c.ok).length; o.noCam = camL.length === 0;
o.back = () => st({ live: false });"""),
]
def build(page):
    return M.build(page,'05-nuova-sessione','Nuova sessione','Nuova',RULES,REPL,LREPL,override="{ dest: B.destinazione ? B.destinazione : this.state.dest }",extra_css='.r[style*="width:390px"]{min-height:844px!important}')
