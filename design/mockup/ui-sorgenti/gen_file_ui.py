# Schermata 09 · File e trasferimenti in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
def J(**k):
    import json
    return "data-ciak-payload='%s'"%json.dumps(k,separators=(',',':'))
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('onClick="{{toggleRun}}"','data-ciak-action="{{runAct}}"'),
 ('onClick="{{startAll}}"','data-ciak-action="avvia-trasferimenti"'),
 ('>Elimina i file non trasferiti<','data-ciak-action="elimina-non-trasferiti"'),
 ('onClick="{{askAn}}"','data-ciak-action="chiedi-annulla-trasferimenti" data-ciak-locale'),
 ('onClick="{{yesAn}}"','data-ciak-action="annulla-trasferimenti" data-ciak-locale'),
 ('onClick="{{noAn}}"','data-ciak-action="chiedi-annulla-trasferimenti" data-ciak-locale'),
 ('onClick="{{breakDisk}}"','data-ciak-action="esempio-disco" data-ciak-locale'),
 ('onClick="{{fixDisk}}"','data-ciak-action="riprova-cartella"'),
 ('onClick="{{r.go}}"','data-ciak-action="invia-ora" data-ciak-payload=\'{{r.pa}}\''),
 ('onClick="{{setF}}"','data-ciak-action="destinazione" '+J(dest='cartella')),
 ('onClick="{{setM}}"','data-ciak-action="destinazione" '+J(dest='memoria')),
 ('>Cambia cartella<','data-ciak-action="cambia-cartella"'),
 ('onClick="{{saveGo}}"','data-ciak-action="salva-file"'),
 ('onClick="{{selAll}}"','data-ciak-action="seleziona-tutti" data-ciak-payload=\'{{selPay}}\''),
 ('onClick="{{r.tk}}"','data-ciak-action="seleziona-file" data-ciak-payload=\'{{r.pa}}\''),
 ('onClick="{{setA}}"','data-ciak-action="modo-trasferimento" '+J(modo='automatico')),
 ('onClick="{{setMn}}"','data-ciak-action="modo-trasferimento" '+J(modo='manuale')),
 ('onClick="{{setT}}"','data-ciak-action="modo-trasferimento" '+J(modo='sulle-camere')),
 ('onClick="{{tDel}}"','data-ciak-action="elimina-dopo-controllo" data-ciak-payload=\'{{pDel}}\''),
 ('onClick="{{tPrev}}"','data-ciak-action="anteprima-durante" data-ciak-payload=\'{{pPrev}}\''),
 ('onClick="{{setRA}}"','data-ciak-action="percorso-file" '+J(percorso='automatico')),
 ('onClick="{{setRD}}"','data-ciak-action="percorso-file" '+J(percorso='diretto')),
 ('onClick="{{setRR}}"','data-ciak-action="percorso-file" '+J(percorso='relay')),
 ('>Esporta CSV<','data-ciak-action="esporta-csv"'),
]
REPL=[
 ('<p class="sb2">Sessione del 9 dicembre</p>','<p class="sb2" data-ciak-bind="titolo-sessione" data-ciak-demo>Sessione del 9 dicembre</p>'),
 ('<span class="pth">Documenti › Ciak › 9 dicembre</span>','<span class="pth" data-ciak-bind="cartella-percorso" data-ciak-demo>Documenti › Ciak › 9 dicembre</span>'),
 ('<i></i>Cartella pronta · prova riuscita</span>','<i></i><span data-ciak-bind="cartella-stato" data-ciak-demo>Cartella pronta · prova riuscita</span></span>'),
 ('<span class="pth">In attesa di Salva · 0,8 di 1,5 GB</span>','<span class="pth" data-ciak-bind="memoria-stato" data-ciak-demo>In attesa di Salva · 0,8 di 1,5 GB</span>'),
 ('<span class="chp"><i></i>{{routeNow}}</span>','<span class="chp"><i></i><span data-ciak-bind="percorso-ora" data-ciak-demo>{{routeNow}}</span></span>'),
 ('<p class="sb2" style="font-size:16px">3 punti segnati con “Segna”. Restano dentro la clip di ogni camera che registrava.</p>','<p class="sb2" style="font-size:16px" data-ciak-bind="segnali-testo" data-ciak-demo>3 punti segnati con “Segna”. Restano dentro la clip di ogni camera che registrava.</p>'),
]
OVERRIDE="{ dest: B.destinazione ? (B.destinazione === 'memoria' ? 'M' : 'F') : this.state.dest, mode: B['modo-trasferimento'] ? ({ automatico: 'A', manuale: 'M', 'sulle-camere': 'T' })[B['modo-trasferimento']] || 'A' : this.state.mode, route: B.percorso ? ({ automatico: 'A', diretto: 'D', relay: 'R' })[B.percorso] || 'A' : this.state.route, run: B['in-pausa'] ? B['in-pausa'] !== 'si' : this.state.run, disk: B['cartella-problema'] ? B['cartella-problema'] === 'si' : this.state.disk, del: B['elimina-dopo-controllo'] ? B['elimina-dopo-controllo'] === 'si' : this.state.del, prev: B['anteprima-durante'] ? B['anteprima-durante'] === 'si' : this.state.prev }"
APP="""if (window.CIAK.modo === 'app' || hli.clip) {
const L = hli.clip || [], ST = { fatto: 'Trasferita e controllata ✓', 'in-corso': 'In trasferimento', 'in-coda': 'In coda', 'in-pausa': 'In pausa', 'sulla-camera': 'Sulla camera', errore: 'Non riuscita', 'da-riscaricare': 'Arrivato ma non salvato' }, dn = L.filter((c) => c.stato === 'fatto').length;
o.rows = L.map((c, i) => ({ id: c.id, h: i === 0 || L[i - 1].camera !== c.camera, ct: 'Camera ' + c.camera, fn: c.nome, sz: c.dimensione || '', ss: (ST[c.stato] || '') + (c.stato === 'in-corso' && c.pct != null ? ' · ' + c.pct + '%' : '') + (c.salvato === 'si' ? ' · ' + (c['salvato-testo'] || 'Già salvato') : ''), sc: c.stato === 'fatto' ? 'ok' : c.stato === 'da-riscaricare' ? 'wr' : '', r: c.stato === 'in-corso', w: c.pct || 0, b: c.stato === 'in-coda' || c.stato === 'sulla-camera' || c.stato === 'errore', pa: JSON.stringify({ id: c.id }), sv: c.salvabile === 'si' && c.stato === 'fatto' && c.salvato !== 'si', old: c.vecchia === 'si', icG: c.salvato === 'si' && c['salvato-dove'] !== 'cartella', icC: c.salvato === 'si' && c['salvato-dove'] !== 'galleria', menu: ['fatto', 'sulla-camera', 'da-riscaricare', 'errore'].indexOf(c.stato) >= 0, mSv: c.stato === 'fatto' || c.stato === 'da-riscaricare', mTr: c.stato === 'sulla-camera' || c.stato === 'errore', p0: JSON.stringify({ id: c.id }), mo: s.menu === c.id, mx: String(s.menu === c.id), mid: 'mn-' + c.id, mt: () => st({ menu: s.menu === c.id ? -1 : c.id }), mc: () => st({ menu: -1 }), l1: c.salvato === 'si' ? 'Scarica di nuovo in galleria' : 'Salva in galleria', l2: c.salvato === 'si' ? 'Scarica di nuovo nella cartella della sessione' : 'Salva nella cartella della sessione', l3: c.salvato === 'si' ? 'Scarica di nuovo in un’altra cartella…' : 'Salva in un’altra cartella…', p1: JSON.stringify({ id: c.id, dove: 'galleria' }), p2: JSON.stringify({ id: c.id, dove: 'cartella' }), p3: JSON.stringify({ id: c.id, dove: 'altra-cartella' }), ck: c.selezionato === 'si' ? 'on' : '', ac: String(c.selezionato === 'si'), tk: () => {}, go: () => {} }));
o.avvT = hb['trasferimenti-avviso'] || ''; o.avvCls = hb['trasferimenti-completati'] === 'si' ? 'ok' : 'wr';
const nTr = Number(hb['da-trasferire-n'] || 0); o.startT = 'Avvia trasferimenti (' + nTr + ')'; o.startDis = String(nTr === 0); o.startCls = nTr === 0 ? 'dis' : ''; o.startNote = hb['modo-trasferimento'] === 'sulle-camere' ? '' : 'hd0';
o.elDis = String(!(nTr > 0 || L.some((c) => c.stato !== 'fatto'))); o.elCls = o.elDis === 'true' ? 'dis' : ''; o.anCls = nTr > 0 || L.some((c) => c.stato === 'in-corso' || c.stato === 'in-coda') ? '' : 'dis'; o.cartOk = hb['cartelle-disponibili'] !== 'no'; const nNs = Number(hb['non-salvati-n'] || 0); o.nsCls = nNs > 0 ? '' : 'hd0'; o.nsT = nNs + (nNs === 1 ? ' file è arrivato ma non è stato salvato. Usa il menu ⋯ della riga per salvarlo.' : ' file sono arrivati ma non sono stati salvati. Usa il menu ⋯ di ogni riga per salvarli.');
const nSvd = Number(hb['salvati-n'] != null && hb['salvati-n'] !== '' ? hb['salvati-n'] : L.filter((c) => c.salvato === 'si').length); o.savCls = nSvd > 0 ? '' : 'hd0'; o.savNT = nSvd + (nSvd === 1 ? ' già salvato' : ' già salvati');
const nSv = Number(hb['salvabili-n'] || 0), nSel = Number(hb['selezionati-n'] || 0); o.svBlk = nSv > 0 ? '' : 'hd0'; o.selLabel = nSel >= nSv ? 'Deseleziona tutti' : 'Seleziona tutti'; o.selPay = JSON.stringify({ selezionato: nSel < nSv }); o.saveT = 'Salva in galleria (' + nSel + ')'; o.saveDis = String(nSel === 0); o.saveCls = nSel === 0 ? 'dis' : ''; o.shareT = 'Si apre una sola finestra di condivisione: scegli “Salva ' + nSel + (nSel === 1 ? ' elemento' : ' elementi') + '” per ' + (nSel === 1 ? 'metterlo' : 'metterli tutti') + ' in galleria.';
o.noRows = L.length === 0; o.pct = L.length ? Math.round(L.reduce((a, c) => a + (c.stato === 'fatto' ? 100 : c.pct || 0), 0) / L.length) : 0; o.allOk = L.length && dn === L.length ? 'ok' : '';
o.doneT = hb['riepilogo-clip'] || (L.length ? dn + ' di ' + L.length + ' clip trasferite' : ''); o.gbT = hb['riepilogo-gb'] || ''; o.etaT = hb['riepilogo-eta'] || (L.length && dn === L.length ? 'Tutto arrivato e controllato.' : '');
}
o.runAct = s.run ? 'pausa-trasferimenti' : 'riprendi-trasferimenti'; o.pDel = JSON.stringify({ on: !s.del }); o.pPrev = JSON.stringify({ on: !s.prev });
o.rA = s.route"""
LREPL=[
 ("tick() { const s = this.state;","tick() { if (window.CIAK.modo === 'app') return; const s = this.state;"),
 ("o.rA = s.route",APP),
]
CSSX='.r[style*="width:1180px"] .side{width:400px}.r[style*="width:820px"] .pg2,.r[style*="width:390px"] .pg2{flex-direction:column}.r[style*="width:820px"] .side,.r[style*="width:390px"] .side{width:100%}'
def build(page):
    return M.build(page,'09-file-trasferimenti','File e trasferimenti','File',RULES,REPL,LREPL,extra_css=CSSX,override=OVERRIDE,fith={'wide':688})
