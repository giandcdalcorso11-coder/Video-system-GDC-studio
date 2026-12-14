# Schermata 15 · Impostazioni (con la sezione Account/Profilo) in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
def J(**k):
    import json
    return "data-ciak-payload='%s'"%json.dumps(k,separators=(',',':'))
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('onClick="{{setAuto}}"','data-ciak-action="scegli-tema" data-ciak-locale '+J(tema='auto')),
 ('onClick="{{setLight}}"','data-ciak-action="scegli-tema" data-ciak-locale '+J(tema='chiaro')),
 ('onClick="{{setDark}}"','data-ciak-action="scegli-tema" data-ciak-locale '+J(tema='scuro')),
 ('>Salva il nome<','data-ciak-action="salva-nome" data-ciak-payload=\'{{namePay}}\' data-ciak-locale'),
 ('>Vedi i piani<','data-ciak-action="vedi-piani"'),
 ('>Esci<','data-ciak-action="esci"'),
 ('onClick="{{yesDel}}"','data-ciak-action="elimina-account" data-ciak-locale'),
 ('>Crea un account gratuito<','data-ciak-action="crea-account"'),
 ('>Accedi<','data-ciak-action="accedi"'),
 ('onClick="{{t1}}"',"data-ciak-action=\"notifiche\" data-ciak-payload='{{p1}}'"),
 ('onClick="{{t2}}"',"data-ciak-action=\"notifiche\" data-ciak-payload='{{p2}}'"),
 ('onClick="{{t3}}"',"data-ciak-action=\"notifiche\" data-ciak-payload='{{p3}}'"),
 ('onClick="{{copy}}"','data-ciak-action="copia-codice" data-ciak-payload=\'{{codePay}}\' data-ciak-locale'),
 ('>Privacy e termini<','data-ciak-action="apri-privacy"'),
 ('>Aiuto e guida rapida<','data-ciak-action="apri-aiuto"'),
 ('onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale'),
 ('onClick="{{toggleSess}}"','data-ciak-action="esempio-sessione" data-ciak-locale'),
]
REPL=[
 ('<input class="inp" type="text" maxlength="40"','<input class="inp" data-ciak-bind="nome-account" type="text" maxlength="40"'),
 ('<span>{{email}}<small>','<span><span data-ciak-bind="email">{{email}}</span><small>'),
]
OVERRIDE="{ acc: B.account ? B.account === 'si' : this.state.acc, sess: B['sessione-in-corso'] ? B['sessione-in-corso'] === 'si' : this.state.sess, n1: B['notifica-trasferimenti'] ? B['notifica-trasferimenti'] === 'si' : this.state.n1, n2: B['notifica-camera'] ? B['notifica-camera'] === 'si' : this.state.n2, n3: B['notifica-fine'] ? B['notifica-fine'] === 'si' : this.state.n3 }"
LREPL=[
 ("state = { nm: 'Marta',","state = { nm: '',"),
 ("o.email = 'tu@esempio.it'; o.planTxt = 'Account gratuito'; o.planNote = 'Gratuito. Le funzioni Pro si possono provare con un pass a ore, in ogni momento.'; o.nm = s.nm;","const APP = window.CIAK.modo === 'app'; o.email = hb.email || (APP ? '' : 'tu@esempio.it'); o.planTxt = hb.piano === 'pro' ? 'Account Pro' : 'Account gratuito'; o.planNote = hb.piano === 'pro' ? 'Pro. Tutte le funzioni sono attive.' : 'Gratuito. Le funzioni Pro si possono provare con un pass a ore, in ogni momento.'; o.nm = s.nm || (APP ? '' : 'Marta'); o.namePay = JSON.stringify({ nome: (s.nm || '').trim() }); o.p1 = JSON.stringify({ tipo: 'trasferimenti', on: !s.n1 }); o.p2 = JSON.stringify({ tipo: 'camera', on: !s.n2 }); o.p3 = JSON.stringify({ tipo: 'fine', on: !s.n3 });"),
 ("o.cfCls =","o.sumAs = APP ? (hb['codice-assistenza'] ? 'Codice per l\\'assistenza' : 'Nessuna sessione ancora') : o.sumAs; o.cfCls ="),
 ("o.sumAc = o.email + ' · Gratuito';","o.sumAc = (o.email ? o.email + ' · ' : '') + (hb.piano === 'pro' ? 'Pro' : 'Gratuito');"),
 ("o.code = s.sess ? '7F3K-92QD' : '3KQ8-W4MD'; o.codeLabel = s.sess ? 'Sessione in corso' : 'Ultima sessione, ieri';","o.code = hb['codice-assistenza'] || (APP ? '—' : s.sess ? '7F3K-92QD' : '3KQ8-W4MD'); o.codeLabel = hb['codice-assistenza-etichetta'] || (APP ? (hb['codice-assistenza'] ? 'Codice' : 'Nessuna sessione ancora') : s.sess ? 'Sessione in corso' : 'Ultima sessione, ieri'); o.codePay = JSON.stringify({ codice: hb['codice-assistenza'] || '' });"),
]
def build(page):
    return M.build(page,'15-impostazioni','Impostazioni','Impostazioni',RULES,REPL,LREPL,override=OVERRIDE,fith={'wide':688})
