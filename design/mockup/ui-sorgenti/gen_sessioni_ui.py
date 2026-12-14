# Schermata 14 · Le mie sessioni (storico completo + dettaglio a fisarmonica) in formato "codice vivo".
import multi_ui as M
RULES=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
 ('>Torna alla regia<',"data-ciak-action=\"torna-alla-regia\" data-ciak-payload='{{r.pa}}'"),
 ('>Scarica i file mancanti<',"data-ciak-action=\"scarica-file-mancanti\" data-ciak-payload='{{r.pa}}'"),
 ('>Apri la cartella<',"data-ciak-action=\"apri-cartella\" data-ciak-payload='{{r.pa}}'"),
 ('>Nuova sessione così<',"data-ciak-action=\"nuova-da-sessione\" data-ciak-payload='{{r.pa}}'"),
 ('>Salva come preset<',"data-ciak-action=\"salva-come-preset\" data-ciak-payload='{{r.pa}}'"),
 ('onClick="{{r.yes}}"',"data-ciak-action=\"elimina-sessione\" data-ciak-payload='{{r.pa}}' data-ciak-locale"),
 ('>Nuova sessione<','data-ciak-action="nuova-sessione"'),
 ('onClick="{{toggleEmpty}}"','data-ciak-action="esempio-elenco" data-ciak-locale'),
]
REPL=[]
LREPL=[
 ("renderVals() {","hostD() { const h = window.CIAK.host, l = h && h.liste && h.liste.sessioni; if (window.CIAK.modo !== 'app') return null; return (l || []).map((x) => ({ id: x.id, g: x.mese || '', t: x.titolo || '', w: x.quando || '', m: x.camere || '', cs: x.stato === 'in-corso' ? 'lv' : x.stato === 'da-scaricare' ? 'wr' : 'ok', stt: x['stato-testo'] || '', code: x.codice || '', dur: x.durata || '', clip: x.clip || '', seg: x.segni || '0' })); }\nrenderVals() {"),
 ("o.msg = s.msg;","o.msg = s.msg || B.messaggio || '';"),
]
def build(page):
    return M.build(page,'14-le-mie-sessioni','Le mie sessioni','Sessioni',RULES,REPL,LREPL,override="{}",fith={'wide':688})
