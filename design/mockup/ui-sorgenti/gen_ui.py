# Costruisce le schermate "codice vivo" (contratto con la sessione Sistema): tokens.css, componenti.css, ciak-ui.js, NN-nome.html.
# Uso: USCITA=<cartella> python3 gen_ui.py      (predefinita: ../ui-prova)
import os,re,sys,json,shutil
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.normpath(os.path.join(HERE,os.environ.get('USCITA','../ui-prova')))
sys.path.insert(0,os.path.join(HERE,'../02-accesso/sorgenti'))
from backbtn import BACK_HTML,BACK_CSS
C9=open(os.path.join(HERE,'../01-home/sorgenti/css9.css')).read().split('\n')
_acc=open(os.path.join(HERE,'../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
FONT=''.join('@font-face{font-family:Jost;font-weight:%d;font-display:swap;src:url(font/Jost-%d.ttf) format("truetype")}'%(w,w) for w in (400,500,600,700))
def cut(a,b): return '\n'.join(C9[a:b+1])
BODYBG='body.th-dark,body.th-light{background:var(--bg)}\n'
TOKENS='/* Ciak Stuff · tokens: colori, font, raggi, vetro, sfere, temi (classi th-dark / th-light sul contenitore .r). Fonte unica. */\n'+FONT+'\n'+cut(2,14).replace('body{margin:0}','html,body{margin:0}')+'\n'+BODYBG
COMPON='/* Ciak Stuff · componenti comuni: tema, pulsanti, campi, scheda, indietro. Fonte unica. */\n'+'html.ciak-app .mock,html.ciak-app .mockb{display:none!important}\n'+cut(15,23)+'\n'+'\n.cav{margin:12px auto;max-width:880px;box-sizing:border-box;padding:10px 14px;border-radius:14px;border:1.5px solid #B7791F;color:#B7791F;font:600 16px Jost,sans-serif;background:rgba(183,121,31,.10)}.th-dark .cav{color:#E4B35A;border-color:#E4B35A}.cav:empty{display:none}.pil:empty,.chs2 span:empty{display:none}'+'\n.r .tg.pro,.r .soon,.r .nr li::before,.r .sn{color:var(--at,var(--acl))}\n'+BACK_CSS+ACC_CSS+'\n'
RESP='''
@media (max-height:760px){.pvw{aspect-ratio:21/9}.ct{padding:8px;gap:6px}.con{gap:10px;padding-top:10px}.cmdr{padding:6px 12px}}
.r{--px:16px;--hm:14px;--h1:28px;--gc:minmax(0,1fr);--gg:12px;--ar:3/4;--bm:14px}
@media (min-width:700px){.r{--px:24px;--hm:20px;--h1:34px;--gc:repeat(2,minmax(0,1fr));--gg:16px;--ar:16/10;--bm:24px}}
@media (min-width:1100px){.r{--px:48px;--hm:24px;--h1:40px;--gc:repeat(3,minmax(0,1fr));--gg:20px;--ar:16/9;--bm:48px}}
'''
def page(sid,title,css,body,logic,inline_tpl=False):
    tpl=body if inline_tpl else '<template data-x>%s</template>'%body
    return '''<!doctype html>
<html lang="it" data-ciak-schermata="%s">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s · Ciak Stuff</title>
<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="componenti.css">
<style>%s</style>
<script src="ciak-ui.js"></script>
</head>
<body>
%s
<script type="text/x-dc" data-dc-script>
%s
</script>
</body>
</html>
'''%(sid,title,css,tpl,logic)
def build_all():
    os.makedirs(os.path.join(OUT,'font'),exist_ok=True)
    for f in os.listdir(os.path.join(HERE,'../anteprima-sorgenti/font')): shutil.copy(os.path.join(HERE,'../anteprima-sorgenti/font',f),os.path.join(OUT,'font',f))
    open(os.path.join(OUT,'tokens.css'),'w').write(TOKENS); open(os.path.join(OUT,'componenti.css'),'w').write(COMPON)
    shutil.copy(os.path.join(HERE,'ciak-ui.js'),os.path.join(OUT,'ciak-ui.js'))
    shutil.copy(os.path.join(HERE,'CONTRATTO.md'),os.path.join(OUT,'CONTRATTO.md'))
    import gen_regia_ui
    import gen_home_ui
    open(os.path.join(OUT,'01-home.html'),'w',encoding='utf-8').write(gen_home_ui.build(page))
    import gen_camera_ui
    for fn,b in (('11-collegamento-permessi.html',gen_camera_ui.build_permessi),('12-camera-in-ripresa.html',gen_camera_ui.build_camera),('13-invio-file.html',gen_camera_ui.build_invio)): open(os.path.join(OUT,fn),'w',encoding='utf-8').write(b(page))
    import gen_accesso_ui
    open(os.path.join(OUT,'02-accesso.html'),'w',encoding='utf-8').write(gen_accesso_ui.build(page))
    import gen_aggiungi_ui
    open(os.path.join(OUT,'07-aggiungi-camera.html'),'w',encoding='utf-8').write(gen_aggiungi_ui.build(page))
    import gen_dettagli_ui
    open(os.path.join(OUT,'08-dettagli-camera.html'),'w',encoding='utf-8').write(gen_dettagli_ui.build(page))
    import gen_file_ui
    open(os.path.join(OUT,'09-file-trasferimenti.html'),'w',encoding='utf-8').write(gen_file_ui.build(page))
    import gen_fine_ui
    open(os.path.join(OUT,'10-fine-sessione.html'),'w',encoding='utf-8').write(gen_fine_ui.build(page))
    import gen_impostazioni_ui
    open(os.path.join(OUT,'15-impostazioni.html'),'w',encoding='utf-8').write(gen_impostazioni_ui.build(page))
    import gen_nuovapw_ui
    open(os.path.join(OUT,'17-nuova-password.html'),'w',encoding='utf-8').write(gen_nuovapw_ui.build(page))
    import gen_codice_ui
    open(os.path.join(OUT,'05-entra-con-codice.html'),'w',encoding='utf-8').write(gen_codice_ui.build(page))
    import gen_sessioni_ui
    open(os.path.join(OUT,'14-le-mie-sessioni.html'),'w',encoding='utf-8').write(gen_sessioni_ui.build(page))
    import gen_testo_ui
    for fn,b in (('18-aiuto.html',gen_testo_ui.build_aiuto),('20-privacy-termini.html',gen_testo_ui.build_privacy)): open(os.path.join(OUT,fn),'w',encoding='utf-8').write(b(page))
    import gen_dashboard_ui
    open(os.path.join(OUT,'21-dashboard-titolare.html'),'w',encoding='utf-8').write(gen_dashboard_ui.build(page))
    import gen_nuova_ui
    open(os.path.join(OUT,'05-nuova-sessione.html'),'w',encoding='utf-8').write(gen_nuova_ui.build(page))
    open(os.path.join(OUT,'06-regia.html'),'w',encoding='utf-8').write(gen_regia_ui.build(page,RESP,BACK_HTML))
    print('ok ->',OUT)
if __name__=='__main__': build_all()
