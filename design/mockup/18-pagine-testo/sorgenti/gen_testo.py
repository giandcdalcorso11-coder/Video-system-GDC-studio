# Pagine di testo: Aiuto, Come funziona, Privacy e termini. Un solo modello, tre contenuti.
# Uscita: ../../01-home/sorgenti/project/{Aiuto,Come,Privacy}-*.dc.html (non registrate nel canvas).
import os,json,sys,re
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'../../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
PROJ=os.path.join(HERE,'../../01-home/sorgenti/project')
CSS=open(os.path.join(HERE,'../../01-home/sorgenti/css9.css')).read()
_acc=open(os.path.join(HERE,'../../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
EXTRA=BACK_CSS+ACC_CSS+'''
.txt{padding:18px var(--px) 60px;display:flex;flex-direction:column;gap:16px;max-width:820px;width:100%;box-sizing:border-box;margin:0 auto}
.txt h1{font-size:var(--h1);font-weight:600;line-height:1.1;margin:0}.txt .sub{margin:0}
.tcd{border-radius:28px;padding:6px;display:flex;flex-direction:column}
.thd{display:flex;align-items:center;gap:12px;width:100%;min-height:64px;padding:10px 16px;border:0;background:none;color:var(--tx);cursor:pointer;text-align:left;border-radius:22px;font:600 20px Jost,sans-serif}.thd:focus-visible{outline:2px solid var(--acl)}.thd>span{flex:1;min-width:0}
.tcv{flex:none;color:var(--mu);transition:transform .2s}.tcv.up{transform:rotate(180deg)}
@media (prefers-reduced-motion:reduce){.tcv{transition:none}}
.tbd{padding:0 16px 16px;font-size:18px;line-height:1.5;color:var(--mu)}.tbd p{margin:0 0 8px}
.tsec{border-radius:28px;padding:20px 22px;display:flex;flex-direction:column;gap:8px}.tsec h2{font:600 22px Jost,sans-serif;margin:0}.tsec p{margin:0;font-size:18px;line-height:1.5;color:var(--mu)}
.tnr{counter-reset:n;margin:0;padding:0;border-radius:28px}.tnr li{counter-increment:n;list-style:none;display:grid;grid-template-columns:40px 1fr;gap:12px;padding:16px 22px}.tnr li::before{content:counter(n);width:34px;height:34px;border-radius:50%;border:1px solid var(--ln2);display:flex;align-items:center;justify-content:center;font:700 17px Jost,sans-serif;color:var(--acl)}.tnr li+li{border-top:1px solid var(--ln)}.tnr b{font:600 21px Jost,sans-serif;display:block}.tnr span{font-size:18px;line-height:1.45;color:var(--mu)}
.tnote{border:1px solid var(--ln2);border-radius:18px;padding:10px 14px;font-size:16px;color:var(--mu);margin:0}
.tact{display:flex;gap:8px;flex-wrap:wrap}
'''
FAQ=[
 ('Come collego una camera?','Dalla regia tocca «Aggiungi camera»: compare un QR e un codice. Sul dispositivo che farà da camera apri Ciak Stuff, scegli «Camera» e scansiona il QR o scrivi il codice. La regia può chiederti conferma.'),
 ('Che differenza c’è tra regia e camera?','La camera riprende. La regia le coordina: avvia e ferma la ripresa, vede le anteprime e raccoglie i file. Qualsiasi dispositivo può fare l’una o l’altra.'),
 ('Dove finiscono i miei video?','Restano sulla camera finché non arrivano alla regia e vengono controllati. Poi li trovi nella cartella che hai scelto. Con «Elimina dalla camera dopo il controllo» la camera si libera da sola.'),
 ('Quante camere posso collegare?','Fino a 4 gratis. Da 5 fino a 8 serve il Pro oppure un pass a ore, acquistabile in ogni momento.'),
 ('Che cosa succede se una camera perde il collegamento?','Continua a registrare da sola e, se si blocca, riprende in un nuovo file. Quando torna collegata, i file arrivano alla regia.'),
 ('Posso usare Ciak Stuff senza account?','Sì. Per girare non serve nessun account. L’account gratuito aggiunge storico delle sessioni e preset.'),
 ('Cosa dico all’assistenza se qualcosa non funziona?','Comunica il codice della sessione: lo trovi in Impostazioni, nella sezione Assistenza. Vale anche senza account.'),
]
STEPS=[
 ('Crea una sessione','Un tocco: la regia ottiene un QR e un codice. Puoi partire da un preset oppure personalizzare al volo.'),
 ('Collega le camere','Ogni camera scansiona il QR o scrive il codice. La regia accetta le camere che arrivano.'),
 ('Gira e dirigi','Dalla regia avvii e fermi tutte le camere insieme, segni i punti importanti e scegli come vedere le anteprime.'),
 ('Raccogli i file','Le clip passano alla regia e vengono controllate. Solo allora la camera può liberare lo spazio.'),
]
SECS={
 'privacy':[('Testo provvisorio','Questa pagina contiene un testo di lavoro. Va rivista e completata prima della pubblicazione.'),
  ('Che cosa raccogliamo','Per usare Ciak Stuff senza account non serve nessun dato personale. Con un account gratuito conserviamo la tua email, il nome che scegli, lo storico delle sessioni e i tuoi preset.'),
  ('I tuoi video','I video restano sulle camere e sulla regia. Passano da un dispositivo all’altro in collegamento diretto; se la rete lo blocca può essere usato un relay, che inoltra i dati senza conservarli.'),
  ('I tuoi diritti','Puoi modificare il nome ed eliminare il tuo account in ogni momento da Impostazioni.')],
 'termini':[('Testo provvisorio','Questa pagina contiene un testo di lavoro. Va rivista e completata prima della pubblicazione.'),
  ('Uso del servizio','Ciak Stuff si usa per riprendere con più dispositivi e coordinarli da una regia. Sei responsabile dei contenuti che riprendi e dei permessi delle persone riprese.'),
  ('Piani','La base è gratuita. Il Pro mensile e i pass a ore sbloccano funzioni aggiuntive; il pass a ore parte dal primo uso.'),
  ('Cambiamenti','Il servizio può cambiare nel tempo. Le novità importanti sono segnalate nell’app.')]}
def head(title,sub): return '<div><h1>%s</h1><p class="sub mut">%s</p></div>'%(title,sub)
CV='<svg class="tcv {{r.v}}" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BODY={
 'Aiuto':head('Aiuto','Le domande più comuni. Tocca una riga per aprirla.')+'<sc-for list="{{faq}}" as="r"><section class="tcd gl"><button class="thd" aria-expanded="{{r.x}}" onClick="{{r.tg}}"><span>{{r.q}}</span>'+CV+'</button><sc-if value="{{r.open}}" hint-placeholder-val="{{ false }}"><div class="tbd"><p>{{r.a}}</p></div></sc-if></section></sc-for><p class="tnote">Non trovi la risposta? Comunica il codice della sessione all’assistenza: lo trovi in Impostazioni, sezione Assistenza.</p><div class="tact"><button class="btn s" onClick="{{noop}}">Apri le impostazioni</button><button class="btn s" onClick="{{noop}}">Come funziona</button></div>',
 'Come':head('Come funziona','In quattro passi, con i dispositivi che hai già.')+'<ol class="tnr gl">'+''.join('<li><div><b>%s</b><span>%s</span></div></li>'%s for s in STEPS)+'</ol><p class="tnote">Per girare non serve nessun account. L’account gratuito aggiunge storico e preset; il Pro e i pass a ore sbloccano più camere e funzioni avanzate.</p><div class="tact"><button class="btn p" onClick="{{noop}}">Nuova sessione</button><button class="btn s" onClick="{{noop}}">Vai all’aiuto</button></div>',
 'Privacy':head('Privacy e termini','Come usiamo i dati e le regole del servizio.')+''.join('<section class="tsec gl"><h2>%s</h2><p>%s</p></section>'%s for s in SECS['privacy']+SECS['termini'][1:]),
}
def build(pref,name,W,H,theme,px,h1):
    page='''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>@NAME@</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
@CSS@
<style>@EXTRA@</style>
</helmet>
<div class="r {{cls}}" style="width:@W@px;min-height:@H@px;--px:@PX@px;--h1:@H1@px">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
<header class="hd gl">@BACK@<div style="display:flex;align-items:center;gap:12px"><button class="pfb gl" data-ciak-action="profilo" aria-label="Il tuo profilo" title="Il tuo profilo"><span class="pin" data-ciak-bind="account-iniziale"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20c1-4 4-6 7.5-6s6.5 2 7.5 6"/></svg></span></button></div></header>
<main class="txt">@BODY@</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":@W@,"height":@H@}}'>
class Component extends DCLogic {
state = { open: -1, theme: '@THEME@', sys: 'dark' };
componentDidMount() { try { const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({ sys: m.matches ? 'light' : 'dark' }); } catch (e) {} }
renderVals() {
const s = this.state, th = s.theme, res = th === 'auto' ? s.sys : th, st = (u) => this.setState(u);
const FAQ = @FAQ@;
const o = { cls: 'th-' + res, themeDot: th, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', cycleTheme: () => st({ theme: th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark' }), noop: () => {} };
o.faq = FAQ.map((f, i) => ({ q: f[0], a: f[1], open: s.open === i, x: String(s.open === i), v: s.open === i ? 'up' : '', tg: () => st({ open: s.open === i ? -1 : i }) }));
return o;
}
}
</script>
</body>
</html>
'''
    for k,v in {'@NAME@':name,'@CSS@':CSS,'@EXTRA@':EXTRA,'@W@':str(W),'@H@':str(H),'@PX@':str(px),'@H1@':str(h1),'@BACK@':BACK_HTML,'@THEME@':theme,'@BODY@':BODY[pref],'@FAQ@':json.dumps(FAQ,ensure_ascii=False)}.items():
        page=page.replace(k,v)
    return page
LAY=[('PC',1440,860,48,40),('Wide',1180,688,36,38),('iPad',820,960,24,34),('Telefono',390,844,16,28)]
for pref,nm in (('Aiuto','Aiuto'),('Come','Come funziona'),('Privacy','Privacy e termini')):
    for th in ('dark','light'):
        for lay,W,H,px,h1 in LAY:
            thn='Scuro' if th=='dark' else 'Chiaro'
            open(os.path.join(PROJ,f'{pref}-{lay}-{thn}.dc.html'),'w').write(build(pref,f'{nm} · {lay} · {thn.lower()}',W,H,th,px,h1))
