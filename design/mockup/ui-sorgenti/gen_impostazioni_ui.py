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
 ('onClick="{{s.h}}"',"data-ciak-action=\"colori\" data-ciak-payload='{{s.pay}}' data-ciak-locale"),
 ('type="color"',"data-ciak-action=\"colori\" data-ciak-payload='{{colPay}}' data-ciak-locale"),
 ('onClick="{{reset}}"','data-ciak-action="colori-ripristina" data-ciak-locale'),
 ('>Apri la dashboard<','data-ciak-action="apri-dashboard"'),
 ('onClick="{{toggleAdm}}"','data-ciak-action="esempio-titolare" data-ciak-locale'),
 ('onClick="{{toggleProCol}}"','data-ciak-action="esempio-colori" data-ciak-locale'),
 ('onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale'),
 ('onClick="{{toggleSess}}"','data-ciak-action="esempio-sessione" data-ciak-locale'),
]
REPL=[
 ('<input class="inp" type="text" maxlength="40"','<input class="inp" data-ciak-bind="nome-account" type="text" maxlength="40"'),
 ('<span>{{email}}<small>','<span><span data-ciak-bind="email">{{email}}</span><small>'),
]
OVERRIDE="{ adm: B.admin ? B.admin === 'si' : (window.CIAK.modo === 'app' ? false : this.state.adm), cp: B['colore-principale'] && this.hc1 !== B['colore-principale'] ? (this.hc1 = B['colore-principale'], this.state.cp = B['colore-principale']) : this.state.cp, cs: B['colore-secondario'] && this.hc2 !== B['colore-secondario'] ? (this.hc2 = B['colore-secondario'], this.state.cs = B['colore-secondario']) : this.state.cs, ct: B['colore-terziario'] && this.hc3 !== B['colore-terziario'] ? (this.hc3 = B['colore-terziario'], this.state.ct = B['colore-terziario']) : this.state.ct, pro: B.personalizzazione != null && B.personalizzazione !== '' ? ['si', 'sì', 'true', '1'].indexOf(String(B.personalizzazione).toLowerCase()) >= 0 : (B.piano ? (B.piano === 'pro' && B.account !== 'no') : (window.CIAK.modo === 'app' ? false : this.state.pro)), acc: B.account ? B.account === 'si' : this.state.acc, sess: B['sessione-in-corso'] ? B['sessione-in-corso'] === 'si' : this.state.sess, n1: B['notifica-trasferimenti'] ? B['notifica-trasferimenti'] === 'si' : this.state.n1, n2: B['notifica-camera'] ? B['notifica-camera'] === 'si' : this.state.n2, n3: B['notifica-fine'] ? B['notifica-fine'] === 'si' : this.state.n3 }"
LREPL=[
 ("const pwEs = s.pwEs, emEs = s.emEs, pwBusy = false, emBusy = false, emPend = '', emDone = false;","const pwEs = hb['password-esito'] != null ? hb['password-esito'] : s.pwEs, emEs = hb['email-esito'] != null ? hb['email-esito'] : s.emEs, pwBusy = hb['password-in-corso'] === 'si', emBusy = hb['email-in-corso'] === 'si', emPend = hb['email-in-attesa'] || '', emDone = hb['email-cambiata'] === 'si'; if (pwEs === 'ok' && hb['password-esito'] != null && !this.__po) { this.__po = true; setTimeout(() => this.setState({ pwOpen: false, pw0: '', pw1: '', pw2: '', show: false }), 0); } if (pwEs !== 'ok') this.__po = false; if (emEs === 'inviata' && hb['email-esito'] != null && !this.__eo) { this.__eo = true; setTimeout(() => this.setState({ emOpen: false, emN: '', emP: '', show: false }), 0); } if (emEs !== 'inviata') this.__eo = false;"),
 ("const ps = cx === 1 ? (s.pa ? 'attivo' : 'da-attivare') : 'nessuno'; o.psCls = ps === 'nessuno' ? 'hd0' : ''; o.psBd = ps === 'attivo' ? 'on' : ''; o.psTxt = ps === 'attivo' ? 'Pass attivo per 24 ore · mancano 23 h 40 min' : 'Pass di 24 ore da attivare · utilizzabile fino al 20 dicembre, 23:59';","const ps = APP ? (['da-attivare', 'attivo'].indexOf(hb['pass-stato']) >= 0 ? hb['pass-stato'] : 'nessuno') : (cx === 1 ? (s.pa ? 'attivo' : 'da-attivare') : 'nessuno'); o.psCls = ps === 'nessuno' ? 'hd0' : ''; o.psBd = ps === 'attivo' ? 'on' : ''; o.psTxt = APP ? (hb['pass-testo'] || (ps === 'attivo' ? 'Pass attivo' + (hb['pass-mancano'] ? ' · mancano ' + hb['pass-mancano'] : '') : 'Pass' + (hb['pass-ore'] ? ' di ' + hb['pass-ore'] + ' ore' : '') + ' da attivare')) : (ps === 'attivo' ? 'Pass attivo per 24 ore · mancano 23 h 40 min' : 'Pass di 24 ore da attivare · utilizzabile fino al 20 dicembre, 23:59');"),
 ("const cx = s.cx;","const cx = APP ? ({ valido: 1, 'non-valido': 2, scaduto: 3, 'gia-usato': 4, 'troppi-tentativi': 5 }[hb['codice-esito']] || 0) : s.cx;"),
 ("o.att = cx === 1 ? 'Pass attivo fino alle 18:40' : '';","o.att = APP ? (hb['codice-attivo'] || '') : (cx === 1 ? 'Pass attivo fino alle 18:40' : '');"),
 ("state = { adm: false, cp: '#2B5F9E', cs: '#C8A96E', ct: '#FFFFFF',","state = { adm: false, cp: (window.CIAK.colori || {}).principale || '#2B5F9E', cs: (window.CIAK.colori || {}).secondario || '#C8A96E', ct: (window.CIAK.colori || {}).terziario || '#FFFFFF',"),
 ("o.colLocked = !s.pro;","window.CIAK.applicaColori(s.pro ? { principale: col.p, secondario: col.s, terziario: col.t } : null, true); o.colLocked = !s.pro;"),
 ("pro: true, nm: 'Marta',","pro: true, nm: '',"),
 ("o.email = 'tu@esempio.it'; o.planTxt = 'Account gratuito'; o.planNote = 'Gratuito. Le funzioni Pro si possono provare con un pass a ore, in ogni momento.'; o.nm = s.nm;","const APP = window.CIAK.modo === 'app'; o.email = hb.email || (APP ? '' : 'tu@esempio.it'); o.planTxt = hb.piano === 'pro' ? 'Account Pro' : 'Account gratuito'; o.planNote = hb.piano === 'pro' ? 'Pro. Tutte le funzioni sono attive.' : 'Gratuito. Le funzioni Pro si possono provare con un pass a ore, in ogni momento.'; o.nm = s.nm || (APP ? '' : 'Marta'); o.namePay = JSON.stringify({ nome: (s.nm || '').trim() }); o.p1 = JSON.stringify({ tipo: 'trasferimenti', on: !s.n1 }); o.p2 = JSON.stringify({ tipo: 'camera', on: !s.n2 }); o.p3 = JSON.stringify({ tipo: 'fine', on: !s.n3 });"),
 ("o.cfCls =","o.sumAs = APP ? (hb['codice-assistenza'] ? 'Codice per l\\'assistenza' : 'Nessuna sessione ancora') : o.sumAs; o.cfCls ="),
 ("o.sumAc = o.email + ' · Gratuito';","o.sumAc = (o.email ? o.email + ' · ' : '') + (hb.piano === 'pro' ? 'Pro' : 'Gratuito');"),
 ("o.code = s.sess ? '7F3K-92QD' : '3KQ8-W4MD'; o.codeLabel = s.sess ? 'Sessione in corso' : 'Ultima sessione, ieri';","o.code = hb['codice-assistenza'] || (APP ? '—' : s.sess ? '7F3K-92QD' : '3KQ8-W4MD'); o.codeLabel = hb['codice-assistenza-etichetta'] || (APP ? (hb['codice-assistenza'] ? 'Codice' : 'Nessuna sessione ancora') : s.sess ? 'Sessione in corso' : 'Ultima sessione, ieri'); o.codePay = JSON.stringify({ codice: hb['codice-assistenza'] || '' });"),
]
def build(page):
    return M.build(page,'15-impostazioni','Impostazioni','Impostazioni',RULES,REPL,LREPL,override=OVERRIDE,fith={'wide':688})
