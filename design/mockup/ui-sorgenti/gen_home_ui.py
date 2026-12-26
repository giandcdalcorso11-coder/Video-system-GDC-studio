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
ICO='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
IC_PC=ICO%'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>'
IC_TAB=ICO%'<rect x="6" y="3" width="12" height="18" rx="2.5"/><path d="M11 18h2"/>'
def vb(v,lab,ic): return '<button role="radio" aria-checked="{{a%s}}" class="{{c%s}}" aria-label="Vista %s" title="Vista %s" data-ciak-action="cambia-vista" data-ciak-payload=\'{"vista":"%s"}\' data-ciak-locale onClick="{{v%s}}">%s</button>'%(v[0],v[0],lab,lab,v[1],v[0],ic)
VSW='<div class="vsw gl" role="radiogroup" aria-label="Vista della schermata"><i class="vth" style="transform:translateX({{vPos}}%)"></i>'+vb(('Pc','pc'),'PC',IC_PC)+vb(('Auto','auto'),'automatica','<b class="j" style="font:700 16px Jost,sans-serif">A</b>')+vb(('Disp','disp'),'tablet',IC_TAB)+'</div>'
VSW_CSS=''
def transform(x,tel=False):
    # radice: zoom per adattarsi alla larghezza
    x=M.scale_root(x)
    x=x.replace('</header>','</header><p class="cav" role="alert" data-ciak-bind="cartella-avviso" data-ciak-demo></p>',1)
    x=tag_with(x,'onClick="{{pickRegia}}"','data-ciak-action="scegli-regia"')
    for k in range(1,9): x=tag_with(x,'aria-label="Camera %d: usa'%k,'data-ciak-action="scegli-camera" data-ciak-payload=\'{"n":%d}\''%k,opt=True)
    x=tag_with(x,'aria-label="Il tuo spazio, Chiara M."','data-ciak-action="apri-il-mio-spazio" data-ciak-locale')
    x=tag_with(x,'aria-label="Chiudi"','data-ciak-action="chiudi-il-mio-spazio" data-ciak-locale')
    x=tag_with(x,'onClick="{{cycleTheme}}"','data-ciak-action="cambia-tema" data-ciak-locale',opt=True)
    x=tag_with(x,'onClick="{{replayIntro}}"','data-ciak-action="rivedi-apertura" data-ciak-locale')
    x=tag_with(x,'onClick="{{toggleAcc}}"','data-ciak-action="esempio-account" data-ciak-locale')
    for i in range(6): x=tag_with(x,'onClick="{{po%d}}"'%i,'data-ciak-action="apri-preset" data-ciak-payload=\'{"id":%d}\' data-ciak-locale'%i,opt=True)
    x=tag_with(x,'onClick="{{togglePro}}"','data-ciak-action="esempio-pro" data-ciak-locale',opt=True)
    x=tag_with(x,'onClick="{{newPreset}}"','data-ciak-action="nuovo-preset" data-ciak-locale')
    x=tag_with(x,'onClick="{{backList}}"','data-ciak-action="indietro-preset" data-ciak-locale')
    x=tag_with(x,'onClick="{{savePreset}}"','data-ciak-action="salva-preset" data-ciak-payload="{{presetPay}}"')
    assert '<button class="lk2" onClick="{{dupPreset}}">Duplica</button>' in x
    x=x.replace('<button class="lk2" onClick="{{dupPreset}}">Duplica</button>','<button class="lk2" data-ciak-action="usa-preset" data-ciak-payload="{{presetId}}" onClick="{{noop}}">Usa questo preset</button><button class="lk2" onClick="{{dupPreset}}">Duplica</button>',1)
    x=tag_with(x,'onClick="{{dupPreset}}"','data-ciak-action="duplica-preset" data-ciak-payload="{{presetId}}"')
    x=tag_with(x,'onClick="{{delPreset}}"','data-ciak-action="elimina-preset" data-ciak-payload="{{presetId}}"')
    for pat in (r'onClick="\{\{h_[a-z]+\d\}\}"',r'onClick="\{\{colh\d\}\}"',r'onClick="\{\{t_[a-z]+\}\}"'):
        for m in set(re.findall(pat,x)): x=tag_with(x,m,'data-ciak-action="preset-campo" data-ciak-locale')
    # logo: ricarica la pagina (riparte dall'animazione)
    pat='<a href="#" style="display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;justify-self:center'
    assert pat in x
    x=x.replace(pat,'<a href="#" aria-label="Ciak Stuff, ricomincia dall\'apertura" data-ciak-action="logo" data-ciak-locale onClick="{{reload}}" style="display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;justify-self:center',1)
    x=tag_with(x,'href="#come"','onClick="{{goCome}}" data-ciak-locale',opt=True)
    # selettore della vista (computer o dispositivi piccoli) accanto al tema
    x=x.replace('<i data-vsw hidden></i>',VSW)
    # link
    def lk(text,action,cls=None):
        nonlocal x
        pat=r'(<a [^>]*href="#[a-z]*"[^>]*)>(%s)</a>'%re.escape(text)
        if not re.search(pat,x): return
        x=re.sub(pat,lambda m:m.group(1)+' data-ciak-action="%s">%s</a>'%(action,m.group(2)),x)
    for text,act in (('Come funziona','come-funziona'),('Aiuto','aiuto'),('Accedi','accedi'),('Impostazioni','impostazioni'),('Esci','esci'),('Inizia una sessione','inizia-sessione'),('Entra','entra-con-codice'),('Privacy','privacy'),('Termini','termini')): lk(text,act)
    # storico
    x=re.sub(r'<ul class="sth">.*?</ul>','<ul class="sth" data-ciak-list="storico"><sc-for list="{{storico}}" as="h"><li><a href="#" data-ciak-action="apri-sessione" data-ciak-payload="{{h.p}}"><b>{{h.q}}</b><span>{{h.d}}</span></a></li></sc-for></ul><sc-if value="{{noStorico}}" hint-placeholder-val="{{ false }}"><p class="spv">Nessuna sessione ancora. Quando ne crei una, la ritrovi qui.</p></sc-if><sc-if value="{{hasStorico}}" hint-placeholder-val="{{ true }}"><a class="lk2" href="#" data-ciak-action="vedi-tutte-le-sessioni">Vedi tutte le sessioni</a></sc-if>',x,1,flags=re.S)
    # account
    x=x.replace('aria-label="Il tuo spazio, Chiara M."','aria-label="Il tuo spazio, {{accNome}}"')
    x=x.replace('<span class="nm">Chiara M.</span>','<span class="nm" data-ciak-bind="account-nome" data-ciak-demo>Chiara M.</span>')
    x=x.replace('<b class="j">Chiara M.</b>','<b class="j" data-ciak-bind="account-nome" data-ciak-demo>Chiara M.</b>')
    x=x.replace('<span class="av" aria-hidden="true">C</span>','<span class="av" aria-hidden="true" data-ciak-bind="account-iniziale" data-ciak-demo>C</span>')
    x=x.replace('<span class="av big" aria-hidden="true">C</span>','<span class="av big" aria-hidden="true" data-ciak-bind="account-iniziale">C</span>')
    x=x.replace('<span>Account gratuito</span>','<span data-ciak-bind="account-piano" data-ciak-demo>Account gratuito</span><sc-if value="{{passDa}}" hint-placeholder-val="{{ false }}"><button class="btn s" style="margin-top:8px;min-height:44px" data-ciak-action="attiva-pass">Attiva pass</button><small style="display:block;margin-top:6px;font-size:14px;opacity:.8">Dopo l’attivazione il tempo scorre e non si può fermare.</small></sc-if><sc-if value="{{isAdm}}" hint-placeholder-val="{{ false }}"><span style="display:inline-block;font:600 12px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;border:1.5px solid var(--acl,#2B5F9E);color:var(--acl,#2B5F9E);border-radius:999px;padding:2px 9px;margin-left:8px;vertical-align:middle">Titolare</span></sc-if>')
    x=x.replace('data-ciak-action="come-funziona"','data-ciak-action="come-funziona" data-ciak-locale')
    return x
def logic(s):
    def rep(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
    rep("state = this.mkState({ pro: false, tmenu: false, go: true,","state = this.mkState({ pro: false, tmenu: false, go: this.introTodo(),")
    rep("theme: 'dark', sys: 'dark', t: 0,","theme: this.savedTheme() || ({ scuro: 'dark', chiaro: 'light', auto: 'auto', dark: 'dark', light: 'light' })[window.CIAK.tema] || 'auto', sys: 'dark', t: 0,")
    rep("tick() { const t = this.state.t + 1, N = 8; const pos = this.state.pos.slice(); const slots = this.state.slots.map((o) => ({ st: o.st, age: o.age + 1 }));","tick() { const t = this.state.t + 1, N = ({ pc: 8, xl: 8, tel: 2 })[window.CIAK.layout] || 6; const pos = this.state.pos.slice(); const slots = this.state.slots.map((o, i) => (i >= N ? { st: 0, age: 0 } : { st: o.st, age: o.age + 1 }));")
    rep("rules() { return { every: 6, minLive: 2, keep0: true, pAdd: 0.85 }; }","rules() { return ({ tel: { every: 6, minLive: 1, keep0: false, pAdd: 1 }, xl: { every: 6, minLive: 3, keep0: true, pAdd: 0.9 } })[window.CIAK.layout] || { every: 6, minLive: 2, keep0: true, pAdd: 0.85 }; }")
    rep("layKey() { return 'pc'; }","layKey() { return window.CIAK.layout || 'pc'; }")
    rep("componentDidMount() { this.timer = setInterval(() => this.tick(), 500);","introTodo() { try { const q = new URLSearchParams(location.search).get('intro'); if (q === 'no') return false; if (q === 'si') { sessionStorage.setItem('ciak-intro', '1'); return true; } if (sessionStorage.getItem('ciak-intro')) return false; sessionStorage.setItem('ciak-intro', '1'); return true; } catch (e) { return true; } }\ndopo() { this.paint(); const lk = this.layKey(); if (this.state.posKey !== lk) this.setState({ posKey: lk, pos: this.initPos(this.state.slots) }); const r = document.querySelector('.r'); if (r && Math.abs(r.offsetHeight - (this.state.rh || 0)) > 1) this.setState({ rh: r.offsetHeight }); if (r && window.ResizeObserver && this.roEl !== r) { if (this.ro) this.ro.disconnect(); this.roEl = r; this.ro = new ResizeObserver(() => { const q = document.querySelector('.r'); if (q && Math.abs(q.offsetHeight - (this.state.rh || 0)) > 1) this.setState({ rh: q.offsetHeight }); }); this.ro.observe(r); } }\ncomponentDidMount() { window.CIAK.setTema = (t) => this.setState({ theme: ({ scuro: 'dark', chiaro: 'light', auto: 'auto' })[t] || 'auto' }); this.timer = setInterval(() => this.tick(), 500);")
    rep("P = s.presets || this.PRESETS0,","P = this.hostPresets() || (window.CIAK.modo === 'app' ? [] : (s.presets || this.PRESETS0)),")
    rep("o.edTitle = s.edIdx >= 0","o.presetPay = JSON.stringify({ preset: d }); o.presetId = JSON.stringify({ id: s.edIdx >= 0 && P[s.edIdx] && P[s.edIdx].id != null ? P[s.edIdx].id : s.edIdx }); o.edTitle = s.edIdx >= 0")
    rep("renderVals() {\nconst PALN","hostPresets() { const h = window.CIAK.host, l = h && h.liste && h.liste.preset; if (!l) return null; return l.map((x) => Object.assign({}, this.DEF, x.valori || {}, { id: x.id, name: x.nome || '', info: x.info || '' })); }\nrenderVals() {\nconst hs = window.CIAK.host, hb = (hs && hs.bind) || {}, hli = (hs && hs.liste) || {}, acc = this.state.accSet ? this.state.acc : (hb.account ? hb.account === 'si' : this.state.acc);\nconst DEMOH = [['Ieri · 18:20', '3 camere · 41 min'], ['Sab 5 dicembre · 15:05', '2 camere · 1 h 05'], ['Ven 4 dicembre · 10:40', '4 camere · 28 min'], ['Gio 3 dicembre · 21:10', '1 camera · 12 min']];\nconst storico = (hli.storico || (window.CIAK.modo === 'app' ? [] : DEMOH).map((d, i) => ({ id: i + 1, quando: d[0], dettaglio: d[1] }))).map((h) => ({ q: h.titolo || h.quando, d: h.titolo ? (h.quando + ' · ' + h.dettaglio) : h.dettaglio, p: JSON.stringify({ id: h.id }) }));\nconst PALN")
    rep("noAcc: !this.state.acc, hasAcc: this.state.acc, menuOpen: this.state.acc && this.state.menu, menuExp: String(this.state.acc && this.state.menu),","noAcc: !acc, hasAcc: acc, menuOpen: acc && this.state.menu, menuExp: String(acc && this.state.menu), storico, noop: () => {}, passDa: hb['pass-stato'] === 'da-attivare', isAdm: hb.admin === 'si', accNome: hb['account-nome'] || (window.CIAK.modo === 'app' ? '' : 'Chiara M.'), noStorico: storico.length === 0, hasStorico: storico.length > 0, zm, zl, zh, rw, reload: (e) => { e.preventDefault(); try { sessionStorage.removeItem('ciak-intro'); } catch (x) {} location.reload(); }, goCome: (e) => { e.preventDefault(); this.setState({ tmenu: false }); const el = document.getElementById('come'); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, vPc: () => window.CIAK.setVista('pc'), vAuto: () => window.CIAK.setVista('auto'), vDisp: () => window.CIAK.setVista('disp'), vPos: { pc: 0, auto: 100, disp: 200 }[window.CIAK.vista || 'auto'], aPc: String(window.CIAK.vista === 'pc'), aAuto: String((window.CIAK.vista || 'auto') === 'auto'), aDisp: String(window.CIAK.vista === 'disp'), cPc: window.CIAK.vista === 'pc' ? 'on' : '', cAuto: (window.CIAK.vista || 'auto') === 'auto' ? 'on' : '', cDisp: window.CIAK.vista === 'disp' ? 'on' : '', ")
    rep("const w = this.state.who, th = this.state.theme, res = th === 'auto' ? this.state.sys : th;","const w = this.state.who, th = this.state.theme, res = th === 'auto' ? this.state.sys : th; @SCALE@ document.body.className = 'th-' + res;")
    return s
def build(page,BACKCSS=None):
    xs={}
    for name,f in (('pc','Main.dc.html'),('wide','Home-Wide-Scuro.dc.html'),('xl','Home-XL-Scuro.dc.html'),('ipad','Home-iPad-Scuro.dc.html'),('tel','Home-Telefono-Scuro.dc.html')):
        x,s,sty=parts(f); xs[name]=transform(x,tel=(name=='tel'))
        if name=='pc': S=s; STY=sty
    css='\n'.join(C9[24:])+'\n'+STY[1]
    css=css.replace('</style>','')+'\n'+VSW_CSS
    tpl=''.join('<template data-x data-layout="%s">%s</template>\n'%(n,xs[n]) for n in ('pc','ipad','tel'))
    DH={n:int(re.search(r'min-height:(\d+)px',xs[n]).group(1)) for n in xs}
    xs={n:re.sub(r'(<div class="r \{\{cls\}\}[^"]*" style="[^"]*?)min-height:\d+px',lambda m:m.group(1)+'min-height:0',x,1) for n,x in xs.items()}
    DHF=dict(DH); DHF.update({'pc':1268,'ipad':1243,'wide':760,'xl':960})
    DW={'pc':1440,'wide':1180,'xl':1920,'ipad':820,'tel':390}
    tpl=''.join('<template data-x data-layout="%s" data-dw="%d" data-dh="%d">%s</template>\n'%(n,DW[n],DHF[n],xs[n]) for n in ('pc','wide','xl','ipad','tel'))
    L=logic(S).replace('@SCALE@',M.SCALE_LOGIC); L='const DH = %s, DHF = %s;\n'%(json.dumps(DH),json.dumps(DHF))+L
    return page('01-home','Home',css,tpl,L,inline_tpl=True)
