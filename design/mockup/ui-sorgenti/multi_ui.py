# Utilità comuni per convertire una schermata dei mockup (tre layout PC/iPad/telefono) in "codice vivo" a layout multiplo.
import os,re,json
HERE=os.path.dirname(os.path.abspath(__file__))
PROJ=os.path.join(HERE,'../01-home/sorgenti/project')
C9=open(os.path.join(HERE,'../01-home/sorgenti/css9.css')).read().split('\n')
_acc=open(os.path.join(HERE,'../02-accesso/sorgenti/gen_accesso.py')).read()
ACC_CSS=re.search(r"EXTRA=BACK_CSS\+'''(.*?)'''",_acc,re.S).group(1)
def parts(f):
    t=open(os.path.join(PROJ,f),encoding='utf-8').read()
    x=re.search(r'<x-dc>(.*?)</x-dc>',t,re.S).group(1)
    s=re.search(r'<script type="text/x-dc" data-dc-script[^>]*>(.*?)</script>',t,re.S).group(1)
    h=re.search(r'<helmet>(.*?)</helmet>',x,re.S).group(1)
    sty=re.findall(r'<style>(.*?)</style>',h,re.S)
    return re.sub(r'<helmet>.*?</helmet>','',x,flags=re.S).strip(),s,sty
def tag_with(x,needle,attrs,opt=False):
    out=[];i=0;n=0
    while True:
        j=x.find(needle,i)
        if j<0: break
        s=x.rfind('<',0,j); e=x.find('>',j)
        out.append(x[i:s]); out.append(x[s:e]+' '+attrs+x[e:e+1]); i=e+1; n+=1
    out.append(x[i:]); assert opt or n>=1,needle
    return ''.join(out)
def rep(s,a,b,n=1,opt=False):
    c=s.count(a)
    if opt and c==0: return s
    assert c>=1 and (n is None or c==n),(a[:70],c); return s.replace(a,b)
def scale_root(x):
    x=re.sub(r'(<div class="r \{\{cls\}\}[^"]*" style="[^"]*)"',lambda m:m.group(1)+';position:absolute;left:{{zl}}px;top:0;transform:scale({{zm}});transform-origin:0 0;width:{{rw}}px"',x,1)
    return '<div class="zw" style="position:relative;overflow:hidden;width:100%;height:{{zh}}px">'+x+'</div>'
SCALE_FIT="const dw = 390, rw = 390, dh = 844, zm = Math.min(window.innerWidth / dw, window.innerHeight / dh), zl = Math.max(0, (window.innerWidth - dw * zm) / 2), zh = Math.max(window.innerHeight, dh * zm);"
SCALE_LOGIC="const L = window.CIAK.layout, dw = { pc: 1440, wide: 1180, xl: 1920, ipad: 820, tel: 390 }[L] || 1440, dhf = DHF[L] || DH[L] || 1000, fl = L === 'pc' || L === 'wide', zm = L === 'tel' ? Math.max(0.6, Math.min(window.innerWidth / dw, 1.6)) : fl ? Math.max(0.3, Math.min(window.innerWidth / dw, window.innerHeight / dhf, 1)) : L === 'xl' ? Math.max(0.5, Math.min(window.innerWidth / dw, 1.2)) : Math.max(0.3, Math.min(window.innerWidth / dw, window.innerHeight / dhf, 1.25)), rw = fl ? Math.max(dw, window.innerWidth / zm) : dw, zl = Math.max(0, (window.innerWidth - dw * zm) / 2), zh = Math.max(window.innerHeight, dh * zm);"
SCALE_LOGIC="const L = window.CIAK.layout, dw = { pc: 1440, wide: 1180, xl: 1920, ipad: 820, tel: 390 }[L] || 1440, dhf = DHF[L] || DH[L] || 1000, fl = L === 'pc' || L === 'wide', zm = L === 'tel' ? Math.max(0.6, Math.min(window.innerWidth / dw, 1.6)) : fl ? Math.max(0.3, Math.min(window.innerWidth / dw, window.innerHeight / dhf, L === 'pc' ? 1.6 : 1.8)) : Math.max(0.3, Math.min(window.innerWidth / dw, window.innerHeight / dhf, 1.25)), rw = fl ? Math.max(dw, Math.min(window.innerWidth / zm, dw * 1.7)) : dw, zl = Math.max(0, (window.innerWidth - rw * zm) / 2), zh = (this.state.rh || DH[window.CIAK.layout] || 1000) * zm;"
def build(page,sid,title,prefix,rules,repl,lrepl,extra_css='',first='PC',only=None,fit=False,override=None,fith=None):
    """prefix: es. 'Nuova' -> Nuova-PC-Scuro / iPad / Telefono. rules: [(needle, attrs, opt)]. repl: sostituzioni nel modello. lrepl: sostituzioni nella logica."""
    xs={};S=None;STY=None;DH={}
    for name,dev in [d for d in (('pc','PC'),('wide','Wide'),('ipad','iPad'),('tel','Telefono')) if (not only or d[0]==only) and os.path.exists(os.path.join(PROJ,'%s-%s-Scuro.dc.html'%(prefix,d[1])))]:
        x,s,sty=parts('%s-%s-Scuro.dc.html'%(prefix,dev))
        x=scale_root(x.replace('%%','%'))
        for needle,attrs,*o in rules: x=tag_with(x,needle,attrs,bool(o and o[0]))
        for a,b,*o in repl:
            if a.startswith('RE:'):
                x,n=re.subn(a[3:],lambda m:b,x,flags=re.S); assert n>=1 or (o and o[0]),a[:60]
            else: x=rep(x,a,b,None,bool(o and o[0]))
        xs[name]=x
        DH[name]=int(re.search(r'min-height:(\d+)px',x).group(1))
        if S is None: S=s;STY=sty
    s=S
    s=re.sub(r"theme: '(?:dark|light)', sys: 'dark'","theme: ({ scuro: 'dark', chiaro: 'light', auto: 'auto' })[window.CIAK.tema] || 'auto', sys: 'dark'",s,1)
    s=rep(s,"componentDidMount() {","componentDidMount() { window.CIAK.setTema = (t) => this.setState({ theme: ({ scuro: 'dark', chiaro: 'light', auto: 'auto' })[t] || 'auto' });",1)
    s=rep(s,"const o = { cls: 'th-' + res,","document.body.className = 'th-' + res; const hs = window.CIAK.host, hb = (hs && hs.bind) || {}, hli = (hs && hs.liste) || {}; @SCALE@ const o = { zm, zl, zh, rw, noop: () => {}, cls: 'th-' + res,",1)
    s=s.replace('@SCALE@',SCALE_FIT if fit else SCALE_LOGIC)
    s=rep(s,'componentDidMount() {',"dopo() { const r = document.querySelector('.r'); if (r && Math.abs(r.offsetHeight - (this.state.rh || 0)) > 1) this.setState({ rh: r.offsetHeight }); if (r && window.ResizeObserver && this.roEl !== r) { if (this.ro) this.ro.disconnect(); this.roEl = r; this.ro = new ResizeObserver(() => { const q = document.querySelector('.r'); if (q && Math.abs(q.offsetHeight - (this.state.rh || 0)) > 1) this.setState({ rh: q.offsetHeight }); }); this.ro.observe(r); } }\ncomponentDidMount() {",1)
    DHF=dict(DH); DHF.update(fith or {})
    s="const DH = %s, DHF = %s;\n"%(json.dumps(DH),json.dumps(DHF))+s
    if override: s=rep(s,'const s = this.state, th = s.theme,',"const B = (window.CIAK.host && window.CIAK.host.bind) || {}, s = Object.assign({}, this.state, %s), th = s.theme,"%override,1)
    for a,b,*o in lrepl: s=rep(s,a,b,1,bool(o and o[0]))
    css=extra_css+'\n'+'\n'.join(STY[1:]) if len(STY)>1 else extra_css
    # css specifico della pagina (tutto ciò che non è nel css9 base): gli stili della pagina stanno nello <style> dell'helmet, dopo css9
    css=STY[0].replace('\n'.join(C9[1:3]),'') if False else css
    DW={'pc':1440,'wide':1180,'ipad':820,'tel':390}
    tpl=''.join('<template data-x data-layout="%s" data-dw="%d" data-dh="%d">%s</template>\n'%(n,DW[n],DHF[n],xs[n]) for n in ('pc','wide','ipad','tel') if n in xs)
    return page(sid,title,PAGE_CSS(STY[1])+extra_css,tpl,s,inline_tpl=True)
def PAGE_CSS(sty0):
    """dal blocco <style> dell'helmet toglie ciò che è già in tokens.css/componenti.css (css9 righe 2-23, BACK_CSS, ACC_CSS)"""
    t=sty0
    import sys; sys.path.insert(0,os.path.join(HERE,'../02-accesso/sorgenti'))
    from backbtn import BACK_CSS
    base='\n'.join(C9[2:24])
    for chunk in (base,BACK_CSS,ACC_CSS):
        if chunk and chunk in t: t=t.replace(chunk,'')
    return t
