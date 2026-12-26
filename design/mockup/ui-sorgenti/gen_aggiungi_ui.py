# Schermata 07 · Aggiungi camera (finestra sopra la regia) in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
RULES=[
 ('aria-label="Chiudi"','data-ciak-action="chiudi"'),
 ('onClick="{{copyCode}}"','data-ciak-action="copia-codice" data-ciak-payload="{{codePay}}" data-ciak-locale'),
 ('>Copia il link<','data-ciak-action="copia-link"'),
 ('onClick="{{tConf}}"','data-ciak-action="conferma-nuove-camere" data-ciak-payload="{{confPay}}"'),
 ('onClick="{{accAll}}"','data-ciak-action="accetta-tutte"'),
 ('>Vedi i pass<','data-ciak-action="vedi-pass"'),
 ('onClick="{{arrive}}"','data-ciak-action="esempio-arriva-camera" data-ciak-locale'),
]
REPL=[
 (r'RE:<sc-if value="\{\{p0\}\}".*?</sc-if>\n<sc-if value="\{\{p1\}\}".*?</sc-if>\n<sc-if value="\{\{p2\}\}".*?</sc-if>','<sc-for list="{{attesa}}" as="h"><div data-ciak-camera="{{h.id}}"><span>Camera nuova · {{h.nome}}</span><span class="bt"><button data-ciak-action="rifiuta-camera" data-ciak-payload="{{h.pa}}" onClick="{{h.rif}}">Rifiuta</button><button class="ok" data-ciak-action="accetta-camera" data-ciak-payload="{{h.pa}}" onClick="{{h.acc}}">Accetta</button></span></div></sc-for>'),
 ('<div class="cams gl">','<div class="cams gl" data-ciak-list="in-attesa">'),
 ('<span class="cod">7F3K-92QD</span>','<span class="cod" data-ciak-bind="codice-sessione" data-ciak-demo>7F3K-92QD</span>'),
 ('<svg viewBox="-2 -2 29 29" width="100%" role="img" aria-label="Codice QR della sessione"','<div data-ciak-slot="qr"><svg viewBox="-2 -2 29 29" width="100%" role="img" aria-label="Codice QR della sessione"'),
 ('fill="#141414"/></svg></div><div class="cd">','fill="#141414"/></svg></div></div><div class="cd">'),
 ('Camere collegate: {{conn}} di {{lim}}','Camere collegate: <span data-ciak-bind="camere-n" data-ciak-demo>{{conn}}</span> di <span data-ciak-bind="camere-max">{{lim}}</span>'),
 ('La sessione è “Sessione del 9 dicembre”.','La sessione è “<span data-ciak-bind="nome-sessione" data-ciak-demo>Sessione del 9 dicembre</span>”.'),
]
LREPL=[
 ("o.sConf = s.conf ? 'on' : ''; o.aConf = String(s.conf);","const cf = hb.conferma ? hb.conferma === 'si' : s.conf; o.sConf = cf ? 'on' : ''; o.aConf = String(cf); o.confPay = JSON.stringify({ on: !cf }); o.codePay = JSON.stringify({ codice: hb['codice-sessione'] || '7F3K-92QD' });"),
 ("o.conn = s.conn; o.lim = LIM; o.noPend = s.pend === 0; o.emptyText = s.conf ?","const ATT = hli['in-attesa'] ? hli['in-attesa'].map((h) => ({ id: h.id, nome: h.nome || h.id, pa: JSON.stringify({ id: h.id }), acc: () => {}, rif: () => {} })) : Array.from({ length: s.pend }, (_, i) => ({ id: i + 1, nome: 'Camera ' + (s.conn + 1 + i), pa: JSON.stringify({ id: i + 1 }), acc: () => o.acc(), rif: () => o.rej() }));\no.attesa = ATT; o.conn = hb['camere-n'] != null ? hb['camere-n'] : s.conn; o.lim = hb['camere-max'] != null ? hb['camere-max'] : LIM; o.noPend = ATT.length === 0; o.emptyText = cf ?"),
 ("for (let i = 0; i < 3; i++) { o['p' + i] = i < s.pend; o['nm' + i] = 'Camera ' + (s.conn + 1 + i); }\no.many = s.pend > 1;","o.many = ATT.length > 1;"),
 ("o.proMsg = s.pro;","o.proMsg = hb['limite-raggiunto'] ? hb['limite-raggiunto'] === 'si' : s.pro;"),
]
CSSX='.r>.fnd{position:absolute;inset:0}.r>.dim{position:absolute;inset:0}.r{display:flex;flex-direction:column}.stage{min-height:0;flex:1}.r[style*="width:1180px"] .stage{padding:24px}.r[style*="width:820px"] .stage{padding:32px}.r[style*="width:390px"] .stage{padding:0;align-items:flex-end}'
def build(page):
    return M.build(page,'07-aggiungi-camera','Aggiungi camera','Aggiungi',RULES,REPL,LREPL,extra_css=CSSX)
