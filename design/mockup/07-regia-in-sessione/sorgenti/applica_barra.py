# Applica barra.py ai due generatori della regia (canvas e codice vivo). Si usa dopo aver ripristinato i due file dalla versione senza barra.
import re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import barra
def common(s,state_marker,state_pre):
    m=re.search(r'<div class="bar gl" role="group" aria-label="Comandi per tutte le camere">.*?\{\{recText\}\}</button></div>',s,re.S); assert m
    s=s[:m.start()]+barra.BARRA_HTML+s[m.end():]
    assert state_marker in s
    s=s.replace(state_marker,state_pre+barra.BARRA_STATE+state_marker.split('{ ',1)[1] if False else state_marker.replace('state = { ','state = { '+barra.BARRA_STATE,1),1)
    i=s.rindex("return o;"); s=s[:i]+barra.BARRA_LOGIC+s[i:]
    s=s.replace("renderVals() {",barra.BARRA_ZR+"renderVals() {",1)
    a="componentDidMount() {"; assert a in s; s=s.replace(a,a+" this.zrInit();",1)
    return s
p=os.path.join(HERE,'gen_regia.py'); s=open(p).read()
s=common(s,"state = { view: '@VIEW@',",'')
a=".tc{font:700 28px Jost"; assert s.count(a)==1
s=s.replace(a,barra.BARRA_CSS+a,1); open(p,'w').write(s)
p=os.path.join(HERE,'../../ui-sorgenti/gen_regia_ui.py'); s=open(p).read()
s=common(s,"state = { view: '',",''); open(p,'w').write(s)
