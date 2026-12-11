# Esporta i mockup in pagine HTML autonome per la webapp: docs/anteprima/NN-nome.html + index.html + font/.
# Uso: python3 esporta.py   (scrive in ../anteprima-prova; per la webapp: USCITA=<cartella> python3 esporta.py)
import os,re,json,shutil,html
if 'docs/anteprima' in os.environ.get('USCITA','').replace('\\','/'):
    raise SystemExit("Esportazione verso docs/anteprima disattivata: le anteprime statiche sono state rimosse (decisione di Gianluca, 2026-12-11). Le schermate nuove vanno nel formato del contratto (design/mockup/ui-sorgenti).")
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,'../01-home/sorgenti/project')
OUT=os.path.normpath(os.path.join(HERE,os.environ.get('USCITA','../anteprima-prova')))
RT=open(os.path.join(HERE,'rt.js')).read()
PAGES=[ # nn, file, prefisso board, titolo, descrizione
 ('01','01-home','Home','Home','Scelta del ruolo toccando i dispositivi, il tuo spazio, preset'),
 ('02','02-accesso','Accesso','Accesso e registrazione','Entra, registrati, codice invito'),
 ('04','04-entra-con-codice','Codice','Entra con codice','QR o codice, via veloce "Entra subito"'),
 ('05','05-nuova-sessione','Nuova','Nuova sessione','Crea la sessione con un tocco o personalizza'),
 ('06','06-regia','Regia','Regia in sessione','Viste, camere, comandi generali, trasferimenti'),
 ('07','07-aggiungi-camera','Aggiungi','Aggiungi camera','QR, codice o link, conferma dei telefoni'),
 ('08','08-dettagli-camera','Dettagli','Dettagli camera','Nome, modo di ripresa, permessi'),
 ('09','09-file-trasferimenti','File','File e trasferimenti','Avanzamento, destinazione, modo di invio'),
 ('10','10-fine-sessione','Fine','Fine sessione','Riepilogo e chiusura'),
 ('11','11-collegamento-permessi','Permessi','Collegamento e permessi','Fotocamera e microfono sul telefono'),
 ('12','12-camera-in-ripresa','Camera','Camera in ripresa','Schermata del telefono che riprende'),
 ('13','13-invio-file','Invio','Invio file e fine sessione','Invio dei file dal telefono'),
 ('14','14-le-mie-sessioni','Sessioni','Le mie sessioni','Storico completo, ricerca, preset, eliminazione'),
 ('15','15-impostazioni','Impostazioni','Impostazioni','Tema, account, notifiche, codice per l\'assistenza'),
 ('21','21-dashboard-titolare','Dashboard','Dashboard del titolare','Strumento riservato al titolare'),
]
DEV=[('PC','PC',1440),('iPad','iPad',820),('Telefono','Telefono',390)]
TEM=[('Scuro','scuro'),('Chiaro','chiaro')]
FONT='''@font-face{font-family:Jost;font-weight:400;src:url(font/Jost-400.ttf)}@font-face{font-family:Jost;font-weight:500;src:url(font/Jost-500.ttf)}@font-face{font-family:Jost;font-weight:600;src:url(font/Jost-600.ttf)}@font-face{font-family:Jost;font-weight:700;src:url(font/Jost-700.ttf)}'''
def board_file(pref,dev,tem):
    f='%s-%s-%s.dc.html'%(pref,dev,tem)
    if pref=='Home' and dev=='PC' and tem=='Scuro': f='Main.dc.html'
    return os.path.join(SRC,f)
def prep(path):
    t=open(path,encoding='utf-8').read()
    t=t.replace('<script src="./support.js"></script>','<style>'+FONT+'</style><script>'+RT.replace('</script','<\\/script')+'</script>')
    t=re.sub(r'<link rel="preconnect"[^>]*>','',t); t=re.sub(r'<link href="https://fonts.googleapis.com[^>]*>','',t)
    t=t.replace('<x-dc>','<template data-x>').replace('</x-dc>','</template>')
    assert 'googleapis' not in t,path
    m=re.search(r'"\$preview":\{"width":(\d+),"height":(\d+)\}',t)
    return t,int(m.group(1)),int(m.group(2))
def esc(s): return s.replace('</script','<\\/script')
PAGE='''<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@ · Anteprima Ciak Stuff</title><meta name="robots" content="noindex">
<style>@FONT@
:root{--bg:#EEF1F5;--tx:#17222F;--mu:#566274;--pn:#fff;--ln:rgba(23,34,47,.16);--ac:#2B5F9E}
@media (prefers-color-scheme:dark){:root{--bg:#14171C;--tx:#EEF1F5;--mu:#A5AFBD;--pn:#1F242C;--ln:rgba(238,241,245,.18);--ac:#5E93D4}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.4 "Times New Roman",serif}
.top{position:sticky;top:0;z-index:10;display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:10px 16px;background:var(--pn);border-bottom:1px solid var(--ln)}
.top h1{font:600 18px Jost,sans-serif;margin:0}.tag{font:600 13px Jost,sans-serif;color:var(--mu);border:1px solid var(--ln);border-radius:999px;padding:4px 10px}
.sp{flex:1}.sg{display:flex;gap:4px;padding:3px;border:1px solid var(--ln);border-radius:999px}.sg button{min-height:40px;padding:0 14px;border:0;border-radius:999px;background:none;color:var(--mu);font:600 15px Jost,sans-serif;cursor:pointer}.sg button[aria-pressed=true]{background:var(--ac);color:#fff}
a.bk{color:var(--tx);font:600 15px Jost,sans-serif;text-decoration:none;min-height:40px;display:inline-flex;align-items:center;padding:0 10px}
.stage{padding:16px;display:flex;justify-content:center}.hold{position:relative;overflow:hidden;border-radius:14px;box-shadow:0 8px 30px rgba(0,0,0,.25)}iframe{border:0;display:block;transform-origin:0 0;position:absolute;left:0;top:0}
</style></head><body>
<div class="top"><a class="bk" href="index.html">‹ Tutte le anteprime</a><h1>@TITLE@</h1><span class="tag">Anteprima, non ancora funzionante</span><span class="sp"></span>
<div class="sg" role="group" aria-label="Dispositivo"><button data-d="PC">PC</button><button data-d="iPad">iPad</button><button data-d="Telefono">Telefono</button></div>
<div class="sg" role="group" aria-label="Tema"><button data-t="Scuro">Scuro</button><button data-t="Chiaro">Chiaro</button></div></div>
<div class="stage"><div class="hold" id="hold"></div></div>
@BOARDS@
<script>
var SZ=@SZ@, st={d:'PC',t:'Scuro'};
try{var q=new URLSearchParams(location.search);var w=innerWidth;st.d=q.get('disp')||(w>=1100?'PC':w>=700?'iPad':'Telefono');st.t=q.get('tema')||(matchMedia('(prefers-color-scheme: light)').matches?'Chiaro':'Scuro');}catch(e){}
var fr=null;
function show(){var k=st.d+'-'+st.t,z=SZ[k];if(!z){st.d='PC';st.t='Scuro';k='PC-Scuro';z=SZ[k];}
 document.querySelectorAll('[data-d]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.d===st.d))});
 document.querySelectorAll('[data-t]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.t===st.t))});
 var hold=document.getElementById('hold');hold.innerHTML='';fr=document.createElement('iframe');fr.title='@TITLE@, '+st.d+', '+st.t;fr.width=z[0];fr.height=z[1];
 fr.srcdoc=document.getElementById('b-'+k).textContent.replace(/<\\\\\\/script/g,'</script');hold.appendChild(fr);fit();}
function fit(){var z=SZ[st.d+'-'+st.t];if(!z||!fr)return;var av=document.documentElement.clientWidth-32,s=Math.min(1,av/z[0]);fr.style.transform='scale('+s+')';var h=document.getElementById('hold');h.style.width=z[0]*s+'px';h.style.height=z[1]*s+'px';}
document.querySelectorAll('[data-d]').forEach(function(b){b.onclick=function(){st.d=b.dataset.d;show()}});
document.querySelectorAll('[data-t]').forEach(function(b){b.onclick=function(){st.t=b.dataset.t;show()}});
addEventListener('resize',fit);show();
</script></body></html>
'''
def main():
    os.makedirs(os.path.join(OUT,'font'),exist_ok=True)
    for f in os.listdir(os.path.join(HERE,'font')): shutil.copy(os.path.join(HERE,'font',f),os.path.join(OUT,'font',f))
    items=[]
    for nn,slug,pref,title,desc in PAGES:
        boards='';sz={}
        for dn,dl,w in DEV:
            for tn,tl in TEM:
                t,W,H=prep(board_file(pref,dn,tn)); sz['%s-%s'%(dn,tn)]=[W,H]
                boards+='<script type="text/html" id="b-%s-%s">%s</script>\n'%(dn,tn,esc(t))
        # i frame HTML dentro script type=text/html: chiusura </script protetta
        page=PAGE.replace('@TITLE@',html.escape(title)).replace('@FONT@',FONT).replace('@BOARDS@',boards).replace('@SZ@',json.dumps(sz))
        name='%s-%s.html'%(nn,slug[3:]) if False else '%s.html'%slug
        open(os.path.join(OUT,name),'w',encoding='utf-8').write(page); items.append((name,nn,title,desc))
        print(name,len(page)//1024,'KB')
    li=''.join('<li><a href="%s"><b>%s · %s</b><span>%s</span></a></li>'%(n,nn,html.escape(t),html.escape(d)) for n,nn,t,d in items)
    idx='''<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Anteprima dell'app · Ciak Stuff</title><meta name="robots" content="noindex"><style>%s
:root{--bg:#EEF1F5;--tx:#17222F;--mu:#566274;--pn:#fff;--ln:rgba(23,34,47,.16);--ac:#2B5F9E}@media (prefers-color-scheme:dark){:root{--bg:#14171C;--tx:#EEF1F5;--mu:#A5AFBD;--pn:#1F242C;--ln:rgba(238,241,245,.18)}}
body{margin:0;background:var(--bg);color:var(--tx);font:17px/1.45 "Times New Roman",serif}main{max-width:820px;margin:0 auto;padding:24px 16px 48px}h1{font:600 30px Jost,sans-serif;margin:0 0 6px}.tag{display:inline-block;font:600 14px Jost,sans-serif;color:var(--mu);border:1px solid var(--ln);border-radius:999px;padding:4px 12px;margin-bottom:10px}p{color:var(--mu);margin:0 0 18px}ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}a{display:flex;flex-direction:column;gap:2px;min-height:56px;justify-content:center;padding:10px 16px;border:1px solid var(--ln);border-radius:16px;background:var(--pn);color:var(--tx);text-decoration:none}a:hover,a:focus-visible{border-color:var(--ac)}a b{font:600 18px Jost,sans-serif}a span{color:var(--mu);font-size:15px}</style></head><body><main><span class="tag">Anteprima, non ancora funzionante</span><h1>Anteprima dell'app</h1><p>Le schermate di Ciak Stuff come saranno. Ogni pagina si vede su PC, iPad e telefono, con tema scuro o chiaro. I pulsanti rispondono, ma i dati sono d'esempio e nulla viene salvato.</p><ul>%s</ul></main></body></html>'''%(FONT,li)
    open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(idx)
main()
