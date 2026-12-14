# Schermate di testo (Aiuto, Come funziona, Privacy e termini) in formato "codice vivo": PC, wide, iPad, telefono.
import multi_ui as M
BASE=[
 ('class="bk"','data-ciak-action="indietro"',True),
 ('onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',True),
]
def _b(sid,title,pref,extra):
    return M.build(PAGE,sid,title,pref,BASE+extra,[],[],fith={'wide':688})
PAGE=None
def build_aiuto(page):
    global PAGE; PAGE=page
    return _b('18-aiuto','Aiuto','Aiuto',[('>Apri le impostazioni<','data-ciak-action="apri-impostazioni"'),('>Come funziona<','data-ciak-action="apri-come-funziona"')])
def build_come(page):
    global PAGE; PAGE=page
    return _b('19-come-funziona','Come funziona','Come',[('>Nuova sessione<','data-ciak-action="nuova-sessione"'),('>Vai all’aiuto<','data-ciak-action="apri-aiuto"')])
def build_privacy(page):
    global PAGE; PAGE=page
    return _b('20-privacy-termini','Privacy e termini','Privacy',[])
