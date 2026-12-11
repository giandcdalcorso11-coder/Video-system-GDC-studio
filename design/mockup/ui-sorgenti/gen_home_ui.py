# Schermata 01 · Home in formato "codice vivo": tre layout (PC, iPad, telefono) scelti dalla larghezza, una sola logica, aggancio data-ciak-*.
import os,re,json
import multi_ui as M
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../01-home/sorgenti/project')
C9=open(os.path.join(HERE,'../01-home/sorgenti/css9.css')).read().split('\n')
def parts(f):
    t=open(os.path.join(PROJ,f),encoding='utf-8').read()
    x=re.search(r'<x-dc>(.*?)</x-dc>',t,re.S).group(1)
    s=re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>',t,re.S).group(1)
    sty=re.findall(r'<style>(.*?)</style>',re.search(r'<helmet>(.*?)</helmet>',x,re.S).group(1),re.S)
    x=re.sub(r'<helmet>.*?</helmet>','',x,flags=re.S)
    return x.strip(),s,sty
def A(x,pat,attrs,count=None):
    n=len(re.findall(pat,x))
    assert n>=1,pat
    return re.sub(pat,lambda m:m.group(0)[:-1]+' '+attrs+'>' if m.group(0).endswith('>') else m.group(0)+' '+attrs,x)
def tag_with(x,needle,attrs,opt=False):
    """aggiunge attributi al tag di apertura che contiene la stringa needle (tutte le occorrenze)"""
    out=[];i=0;n=0
    while True:
        j=x.find(needle,i)
        if j<0: break
        s=x.rfind('<',0,j); e=x.find('>',j)
        out.append(x[i:s]); out.append(x[s:e]+' '+attrs+x[e:e+1]); i=e+1; n+=1
    out.append(x[i:]); assert opt or n>=1,needle
    return ''.join(out)
def transform(x):
    # radice: zoom per adattarsi alla larghezza
    x=M.scale_root(x)
    x=tag_with(x,'onClick="{{pickRegia}}"','data-ciak-action="scegli-regia"')
    for k in range(1,9): x=tag_with(x,'aria-label="Camera %d: usa'%k,'data-ciak-action="scegli-camera" data-ciak-payload=\'{"n":%d}\''%k,opt=True)
    x=tag_with(x,'aria-label="Il tuo spazio, Chiara M."','data-ciak-action="apri-il-mio-spazio" data-ciak-locale')
    x=tag_with(x,'aria-label="Chiudi"','data-ciak-action="chiudi-il-mio-spazio" data-ciak-locale')
    x=tag_with(x,'onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale')
    x=tag_with(x,'onClick="{{replayIntro}}"','data-ciak-action="rivedi-apertura" data-ciak-locale')
    x=tag_with(x,'onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale')
    for i in range(6): x=tag_with(x,'onClick="{{po%d}}"'%i,'data-ciak-action="apri-preset" data-ciak-payload=\'{"id":%d}\' data-ciak-locale'%i,opt=True)
    x=tag_with(x,'onClick="{{newPreset}}"','data-ciak-action="nuovo-preset" data-ciak-locale')
    x=tag_with(x,'onClick="{{backList}}"','data-ciak-action="indietro-preset" data-ciak-locale')
    x=tag_with(x,'onClick="{{savePreset}}"','data-ciak-action="salva-preset" data-ciak-payload="{{presetPay}}"')
    assert '<button class="lk2" onClick="{{dupPreset}}">Duplica</button>' in x
    x=x.replace('<button class="lk2" onClick="{{dupPreset}}">Duplica</button>','<button class="lk2" data-ciak-action="usa-preset" data-ciak-payload="{{presetId}}" onClick="{{noop}}">Usa questo preset</button><button class="lk2" onClick="{{dupPreset}}">Duplica</button>',1)
    x=tag_with(x,'onClick="{{dupPreset}}"','data-ciak-action="duplica-preset" data-ciak-payload="{{presetId}}"')
    x=tag_with(x,'onClick="{{delPreset}}"','data-ciak-action="elimina-preset" data-ciak-payload="{{presetId}}"')
    for pat in (r'onClick="\{\{h_[a-z]+\d\}\}"',r'onClick="\{\{colh\d\}\}"',r'onClick="\{\{camUp\}\}"',r'onClick="\{\{camDown\}\}"',r'onClick="\{\{t_rec\}\}"'):
        for m in set(re.findall(pat,x)): x=tag_with(x,m,'data-ciak-action="preset-campo" data-ciak-locale')
    # logo: ricarica la pagina (riparte dall'animazione)
    pat=re.escape('<a href="#" style="display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none">')
    assert re.search(pat,x)
    x=re.sub(pat,lambda m:'<a href="#" aria-label="Ciak Stuff, ricomincia dall\'apertura" data-ciak-action="logo" data-ciak-locale onClick="{{reload}}" style="display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none">',x,1)
    x=tag_with(x,'href="#come"','onClick="{{goCome}}" data-ciak-locale',opt=True)
    # selettore della vista (computer o dispositivi piccoli) accanto al tema
    x=x.replace('<i></i></button>','<i></i></button><button class="tdot gl vdot" data-ciak-action="cambia-vista" data-ciak-locale onClick="{{cycleVista}}" aria-label="Vista: {{vistaLabel}}. Tocca per cambiare tra automatica, computer e tablet o telefono" title="Vista: {{vistaLabel}}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="{{vistaPath}}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>',1)
    # link
    def lk(text,action,cls=None):
        nonlocal x
        pat=r'(<a [^>]*href="#[a-z]*"[^>]*)>(%s)</a>'%re.escape(text)
        if not re.search(pat,x): return
        x=re.sub(pat,lambda m:m.group(1)+' data-ciak-action="%s">%s</a>'%(action,m.group(2)),x)
    for text,act in (('Come funziona','come-funziona'),('Aiuto','aiuto'),('Accedi','accedi'),('Impostazioni','impostazioni'),('Esci','esci'),('Inizia una sessione','inizia-sessione'),('Entra','entra-con-codice'),('Privacy','privacy'),('Termini','termini')): lk(text,act)
    # storico
    x=re.sub(r'<ul class="sth">.*?</ul>','<ul class="sth" data-ciak-list="storico"><sc-for list="{{storico}}" as="h"><li><a href="#" data-ciak-action="apri-sessione" data-ciak-payload="{{h.p}}"><b>{{h.q}}</b><span>{{h.d}}</span></a></li></sc-for></ul><a class="lk2" href="#" data-ciak-action="vedi-tutte-le-sessioni">Vedi tutte le sessioni</a>',x,1,flags=re.S)
    # account
    x=x.replace('aria-label="Il tuo spazio, Chiara M."','aria-label="Il tuo spazio, {{accNome}}"')
    x=x.replace('<span class="nm">Chiara M.</span>','<span class="nm" data-ciak-bind="account-nome">Chiara M.</span>')
    x=x.replace('<b class="j">Chiara M.</b>','<b class="j" data-ciak-bind="account-nome">Chiara M.</b>')
    x=x.replace('<span class="av" aria-hidden="true">C</span>','<span class="av" aria-hidden="true" data-ciak-bind="account-iniziale">C</span>')
    x=x.replace('<span class="av big" aria-hidden="true">C</span>','<span class="av big" aria-hidden="true" data-ciak-bind="account-iniziale">C</span>')
    x=x.replace('<span>Account gratuito</span>','<span data-ciak-bind="account-piano">Account gratuito</span>')
    x=x.replace('data-ciak-action="come-funziona"','data-ciak-action="come-funziona" data-ciak-locale')
    return x
def logic(s):
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
    rep("theme: 'dark', sys: 'dark', t: 0,","theme: ({ scuro: 'dark', chiaro: 'light', auto: 'auto', dark: 'dark', light: 'light' })[window.CIAK.tema] || 'auto', sys: 'dark', t: 0,")
    rep("tick() { const t = this.state.t + 1, N = 8; const slots = this.state.slots.map((o) => ({ st: o.st, age: o.age + 1 }));","tick() { const t = this.state.t + 1, N = window.CIAK.layout === 'pc' ? 8 : 6; const slots = this.state.slots.map((o, i) => (i >= N ? { st: 0, age: 0 } : { st: o.st, age: o.age + 1 }));")
    rep("componentDidMount() { this.timer = setInterval(() => this.tick(), 500);","dopo() { const r = document.querySelector('.r'); if (r && Math.abs(r.offsetHeight - (this.state.rh || 0)) > 1) this.setState({ rh: r.offsetHeight }); }\ncomponentDidMount() { window.CIAK.setTema = (t) => this.setState({ theme: ({ scuro: 'dark', chiaro: 'light', auto: 'auto' })[t] || 'auto' }); this.timer = setInterval(() => this.tick(), 500);")
    rep("P = s.presets || this.PRESETS0,","P = this.hostPresets() || s.presets || this.PRESETS0,")
    rep("o.edTitle = s.edIdx >= 0","o.presetPay = JSON.stringify({ preset: d }); o.presetId = JSON.stringify({ id: s.edIdx >= 0 && P[s.edIdx] && P[s.edIdx].id != null ? P[s.edIdx].id : s.edIdx }); o.edTitle = s.edIdx >= 0")
    rep("renderVals() {\nconst PALN","hostPresets() { const h = window.CIAK.host, l = h && h.liste && h.liste.preset; if (!l) return null; return l.map((x) => Object.assign({}, this.DEF, x.valori || {}, { id: x.id, name: x.nome || '', act: x.attivita || this.DEF.act })); }\nrenderVals() {\nconst hs = window.CIAK.host, hb = (hs && hs.bind) || {}, hli = (hs && hs.liste) || {}, acc = hb.account ? hb.account === 'si' : this.state.acc;\nconst DEMOH = [['Ieri · 18:20', '3 camere · 41 min'], ['Sab 5 dicembre · 15:05', '2 camere · 1 h 05'], ['Ven 4 dicembre · 10:40', '4 camere · 28 min'], ['Gio 3 dicembre · 21:10', '1 camera · 12 min']];\nconst storico = (hli.storico || DEMOH.map((d, i) => ({ id: i + 1, quando: d[0], dettaglio: d[1] }))).map((h) => ({ q: h.titolo || h.quando, d: h.titolo ? (h.quando + ' · ' + h.dettaglio) : h.dettaglio, p: JSON.stringify({ id: h.id }) }));\nconst PALN")
    rep("noAcc: !this.state.acc, hasAcc: this.state.acc, menuOpen: this.state.acc && this.state.menu, menuExp: String(this.state.acc && this.state.menu),","noAcc: !acc, hasAcc: acc, menuOpen: acc && this.state.menu, menuExp: String(acc && this.state.menu), storico, noop: () => {}, accNome: hb['account-nome'] || 'Chiara M.', zm, zl, zh, reload: (e) => { e.preventDefault(); location.reload(); }, goCome: (e) => { e.preventDefault(); const el = document.getElementById('come'); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, cycleVista: () => { const C = window.CIAK; C.setVista({ auto: 'pc', pc: 'disp', disp: 'auto' }[C.vista] || 'auto'); }, vistaLabel: { auto: 'automatica', pc: 'computer', disp: 'tablet e telefono' }[window.CIAK.vista] || 'automatica', vistaPath: { auto: 'M4 5h12v9H4zM8 18h4M10 14v4M18 9h3v10h-3z', pc: 'M3 5h18v11H3zM8 20h8M12 16v4', disp: 'M6 3h12v18H6zM11 18h2' }[window.CIAK.vista] || 'M4 5h12v9H4zM8 18h4M10 14v4M18 9h3v10h-3z',")
    rep("const w = this.state.who, th = this.state.theme, res = th === 'auto' ? this.state.sys : th;","const w = this.state.who, th = this.state.theme, res = th === 'auto' ? this.state.sys : th; @SCALE@ document.body.className = 'th-' + res;")
    return s
def build(page,BACKCSS=None):
    xs={}
    for name,f in (('pc','Main.dc.html'),('ipad','Home-iPad-Scuro.dc.html'),('tel','Home-Telefono-Scuro.dc.html')):
        x,s,sty=parts(f); xs[name]=transform(x)
        if name=='pc': S=s; STY=sty
    css='\n'.join(C9[24:104])+'\n'+STY[1]
    css=css.replace('</style>','')
    tpl=''.join('<template data-x data-layout="%s">%s</template>\n'%(n,xs[n]) for n in ('pc','ipad','tel'))
    DH={n:int(re.search(r'min-height:(\d+)px',xs[n]).group(1)) for n in xs}
    L=logic(S).replace('@SCALE@',M.SCALE_LOGIC); L='const DH = %s;\n'%json.dumps(DH)+L
    return page('01-home','Home',css,tpl,L,inline_tpl=True)
