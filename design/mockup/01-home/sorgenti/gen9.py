import json,random,re
CSS=open('css9.css').read()
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../00-logo/sorgenti'))
from gen_logo import logo as _logo, CSS as _LCSS
_ll=[l for l in _LCSS.split('\n') if ('.lg' in l or l.startswith('@keyframes')) and not any(x in l for x in ('.row','.big','.pn','.ics'))]
INTRO_CSS='''
.r>div.intro{position:absolute;inset:0;z-index:60;pointer-events:none;visibility:hidden;overflow:hidden;--fg:var(--tx);--st:var(--acl);--fl:#fff}
.th-light .intro{--fl:var(--acl)}
.pl>div.intro{visibility:visible;animation:ih .25s linear calc(var(--t0) + 1.75s) forwards}
.intro>*{position:absolute}
.intro .ic-a,.intro .ic-b{left:0;width:100%;background:var(--bg)}
.intro .ic-a{top:0}
.pl .ic-a{animation:ia 1.7s cubic-bezier(.65,0,.25,1) var(--t0) forwards,iaf .2s linear calc(var(--t0) + 1.5s) forwards}
.pl .ic-b{animation:ib 1.7s cubic-bezier(.65,0,.25,1) var(--t0) forwards,ibf .6s linear calc(var(--t0) + 1.1s) forwards}
.intro .il{opacity:1}.pl .il{animation:il .35s ease var(--t0) forwards}
.intro .il .lg *{animation-duration:var(--T)!important}
.intro .ib1,.intro .ib2{box-sizing:border-box;opacity:0;border:1px solid transparent}
.intro .ib1{left:var(--s-l);top:var(--s-t);width:var(--s-w);height:var(--s-h);background:var(--acl);border-radius:3px}
.intro .ib2{left:var(--b-l);top:var(--b-t);width:var(--b-w);height:var(--s-h);background:var(--tx);border-radius:3px}
.pl .ib1{animation:b1 1.7s cubic-bezier(.65,0,.25,1) var(--t0) forwards}
.pl .ib2{animation:b2 1.7s cubic-bezier(.65,0,.25,1) var(--t0) forwards}
.pl header{animation:hin .5s ease calc(var(--t0) + 1.3s) both}
.pl .comep{animation:cop .8s ease-out calc(var(--t0) + .93s) both}
@keyframes ia{0%{transform:none}100%{transform:translateY(var(--a-d))}}
@keyframes iaf{to{opacity:0}}
@keyframes ib{0%{transform:none}55%,100%{transform:translateY(var(--b-d))}}
@keyframes ibf{to{opacity:0}}
@keyframes il{to{opacity:0}}
@keyframes ih{to{opacity:0;visibility:hidden}}
@keyframes b1{0%{opacity:1;left:var(--s-l);top:var(--s-t);width:var(--s-w);height:var(--s-h);border-radius:3px;background:var(--acl);border-color:transparent}100%{opacity:1;left:var(--h-l);top:var(--h-t);width:var(--h-w);height:var(--h-h);border-radius:999px;background:var(--pn);border-color:var(--ln2)}}
@keyframes b2{0%{opacity:1;left:var(--b-l);top:var(--b-t);width:var(--b-w);height:var(--s-h);border-radius:3px;background:var(--tx);border-color:transparent}55%{opacity:1;left:var(--c-l);top:var(--c-t);width:var(--c-w);height:var(--s-h);border-radius:3px;background:var(--tx);border-color:transparent}100%{opacity:1;left:var(--c-l);top:var(--c-t);width:var(--c-w);height:var(--c-h);border-radius:32px;background:var(--pn);border-color:var(--ln2)}}
@keyframes hin{from{opacity:0}to{opacity:1}}
@keyframes cop{from{clip-path:inset(0 0 calc(100% - 11px) 0)}to{clip-path:inset(0 0 0 0)}}
@media (prefers-reduced-motion:reduce){.pl>div.intro{display:none}.pl header,.pl .comep{animation:none}}
'''
CSS+='\n<style>\n'+'\n'.join(_ll)+INTRO_CSS+'</style>'
def intro_html(W,H,cy,lw,hdr,come):
    k=lw/555; lh=lw*312/555; lx=W/2-lw/2; ly=cy-lh/2
    sl=lx+(44.5-20)*k; sw=497*k; sh=11*k; st=ly+(364-200)*k; bt=ly+(389-200)*k
    ymid=ly+(382-200)*k
    hx,hy,hw,hh=hdr; cx,cyy,cw,ch=come
    v=dict(sl=sl,st=st,sw=sw,sh=sh,bt=bt,hx=hx,hy=hy,hw=hw,hh=hh,cx=cx,cyy=cyy,cw=cw,ch=ch,ad=-(ymid-(hy+hh)),bd=cyy-bt)
    sty=';'.join([f'--s-l:{sl:.1f}px',f'--s-t:{st:.1f}px',f'--s-w:{sw:.1f}px',f'--s-h:{sh:.1f}px',f'--b-l:{sl:.1f}px',f'--b-t:{bt:.1f}px',f'--b-w:{sw:.1f}px',f'--h-l:{hx}px',f'--h-t:{hy}px',f'--h-w:{hw}px',f'--h-h:{hh}px',f'--c-l:{cx}px',f'--c-t:{cyy}px',f'--c-w:{cw}px',f'--c-h:{ch}px',f'--a-d:{v["ad"]:.1f}px',f'--b-d:{v["bd"]:.1f}px'])
    return f'<div class="intro" style="{sty}" aria-hidden="true"><i class="ic-a" style="height:{ymid:.1f}px"></i><i class="ic-b" style="top:{ymid:.1f}px;height:{H-ymid:.1f}px"></i><div class="il" style="left:{lx:.1f}px;top:{ly:.1f}px;width:{lw}px">{_logo("in")}</div><i class="ib1"></i><i class="ib2"></i></div>'
INTRO={1440:intro_html(1440,2660,450,640,(24,14,1392,64),(48,1588,1344,521)),
820:intro_html(820,2800,480,520,(20,14,780,64),(40,1555,740,570)),
390:intro_html(390,3200,410,300,(14,14,362,52),(20,1588,350,565)),
1180:intro_html(1180,2300,330,520,(20,6,1140,46),(40,930,1100,560)),
1920:intro_html(1920,3000,450,700,(32,14,1856,64),(64,1500,1792,560))}
PAL=[('#2B5F9E','#E0B48C','#C8A96E'),('#8B7355','#C58F6A','#4A7C59'),('#4A7C59','#E6C3A0','#E8C547')]
def sc(i,delay=None,st=False):
    b,p,q=PAL[i%3]
    d='' if delay is None else f'animation-delay:{delay}s;'
    return f'<i class="sc{" st" if st else ""}" style="--b:{b};--p:{p};--q:{q};{d}"></i>'

B_,G_,W_,S_,Y_='#2B5F9E','#4A7C59','#8B7355','#C8A96E','#E8C547'
PALN=[(B_,S_,G_),(G_,Y_,W_),(W_,S_,B_)]
def cam_pal(k): return PALN[(k+k//3)%3]
KIND=['A','C','E']
_TH='<g stroke="#fff" stroke-opacity=".28" stroke-width=".4"><path d="M33.3 0V178M66.6 0V178M0 59.3H100M0 118.6H100"/></g>'
_ST='<pattern id="ckp" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="skewX(-28)"><rect width="6" height="12" fill="#F5F0E8"/><rect x="6" width="6" height="12" fill="#1C1713"/></pattern>'
def scene(kind,cls,sty,k=0):
    """Schermo di una camera: A=Orizzonte, C=Ciak, E=Mirino. cls/sty = segnaposti per attivazione e colori."""
    if kind=='A':
        bg='background:linear-gradient(180deg,var(--b),var(--q) 62%)'
        sv=f'<circle class="sri" cx="{[68,34,56][k%3]}" cy="{[78,70,86][k%3]}" r="14" fill="#fff" fill-opacity=".85"/><g class="sdr"><path d="M-6 130Q25 96 54 124T110 112V178H-6Z" fill="#000" fill-opacity=".22"/><path d="M-6 148Q30 118 64 142T110 134V178H-6Z" fill="#000" fill-opacity=".38"/></g>{_TH}'
    elif kind=='C':
        bg='background:linear-gradient(180deg,var(--b),color-mix(in srgb,var(--b) 35%,#000))'
        sv=f'<defs>{_ST}</defs><g transform="translate(18 62)"><rect x="0" y="22" width="64" height="44" rx="4" fill="#1C1713"/><rect x="6" y="36" width="52" height="2" fill="#F5F0E8" fill-opacity=".5"/><rect x="6" y="44" width="36" height="2" fill="#F5F0E8" fill-opacity=".35"/><rect x="6" y="52" width="44" height="2" fill="#F5F0E8" fill-opacity=".35"/><g class="scl"><rect x="0" y="10" width="64" height="11" rx="2" fill="url(#ckp)"/></g></g>'
    else:
        bg='background:linear-gradient(135deg,var(--b),var(--a))'
        sv=f'<rect width="100" height="178" fill="#000" fill-opacity=".28"/>{_TH}<g class="sdr"><path d="M20 89H80" stroke="#E8C547" stroke-width=".9"/><path d="M45 89h10" stroke="#E8C547" stroke-width="1.8"/></g><rect x="35" y="150" width="30" height="14" rx="7" fill="#fff" fill-opacity=".2"/><text x="50" y="159.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="7.5" fill="#fff">1×</text><text x="92" y="14" text-anchor="end" font-family="Jost,sans-serif" font-size="6" fill="#fff">00:12:48</text><path d="M8 20V12H16M92 20V12H84M8 158V166H16M92 158V166H84" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1"/>'
    return f'<span class="scn {cls}" style="{bg};{sty}"><svg viewBox="0 0 100 178" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{sv}</svg></span>'
PAD=12
def lw(vt,arrow): return (10.9 if arrow else 7.8)*vt
def sat(x,y,w,h,k,swe,vt,arrow,two=False,lab=42):
    b_,q_,a_=cam_pal(k)
    scr=scene(KIND[k%3],'{{cs%d}}'%k,f'--b:{b_};--q:{q_};--a:{a_}',k)+'<i class="af {{a%d}}"></i>'%k+'<span class="qrl {{q%d}}"><i class="vfc a"></i><i class="vfc b"></i><i class="vfc c"></i><i class="vfc d"></i><span class="qrm">'%k+qrv()+'</span></span>'
    fh=h+2*PAD+lab
    ar=' <span aria-hidden="true">→</span>' if arrow else ''
    gira=('<br><span class="gb">Gira</span>'+ar) if two else (' · <span class="gb">Gira</span>'+ar)
    return f'<button class="sat {{{{s{k}}}}} {{{{v{k}}}}}" style="left:{{{{px{k}}}}}px;top:{{{{py{k}}}}}px;width:{swe}px;height:{fh}px;outline-color:{{{{satRing}}}};filter:{{{{satF}}}}" onClick="{{{{pickCamera}}}}" aria-label="Camera {k+1}: usa questo dispositivo per riprendere"><span class="ph" style="left:{(swe-w)/2}px;top:{PAD}px;width:{w}px;height:{h}px;--pr:{round(w*.23)}px;--pi:{5 if w>=80 else 3}px"><i class="rec"></i><span class="scr">{scr}</span></span><span class="sp" style="top:{PAD+h+8}px"><b class="pill sm" style="font-size:{vt}px">Camera{gira}</b></span></button>'
def ui(cols):
    lay=''.join(scene(kd,'{{t.k%s}}'%kd,'--b:{{t.b}};--q:{{t.q}};--a:{{t.a}}',0) for kd in KIND)
    return f'<span class="ui"><span class="trow" style="grid-template-columns:repeat({{{{{cols}}}}},minmax(0,1fr))"><sc-for list="{{{{tiles}}}}" as="t" hint-placeholder-count="3"><span class="t">{lay}<b class="td"></b><em class="tn">{{{{t.n}}}}</em></span></sc-for></span><span class="rb"><svg class="qrb {{{{hubQ}}}}" viewBox="0 0 9 9" aria-hidden="true">'+qrv().split('>',1)[1].rsplit('</svg>',1)[0]+'</svg><i></i><em>{{tc}}</em></span></span>'
def hubgeom(cx,top,scale,vt,vs):
    gw=max(300*scale,13.8*vt)+2*PAD; gh=220*scale+10+vt*1.84+2*PAD
    return (round(cx-gw/2),top-PAD,round(gw),round(gh))
def hub(cx,top,scale,vt,vs):
    l,t,gw,gh=hubgeom(cx,top,scale,vt,vs); dl=(gw-300*scale)/2
    return f'''<button class="hub" style="left:{l}px;top:{t}px;width:{gw}px;height:{gh}px;outline-color:{{{{hubRing}}}};filter:{{{{hubF}}}}" onClick="{{{{pickRegia}}}}" aria-label="Regia: dirigi la sessione">
<span class="hubin" style="left:{dl:.1f}px;top:{PAD}px;transform:scale({scale})">
<span class="dev" style="animation-delay:0s"><span class="lid" style="left:30px;top:10px;width:240px;height:150px;border-radius:14px">{ui("colsLap")}</span><span class="base"></span></span>
<span class="dev" style="animation-delay:4s"><span class="body" style="left:20px;top:8px;width:260px;height:190px;border-radius:24px">{ui("colsLap")}</span></span>
<span class="dev" style="animation-delay:8s"><span class="body" style="left:90px;top:0;width:120px;height:215px;border-radius:26px">{ui("colsPh")}</span></span></span>
<span class="tag" style="top:{PAD+220*scale+10:.0f}px"><b class="pill" style="font-size:{vt}px">REGIA · <span class="gb">Dirigi</span> <span aria-hidden="true">→</span></b></span></button>'''
def lines(W,H,cx,cy,sats):
    o=''
    for k,(x,y,w,h) in enumerate(sats):
        sx,sy='{{sx%d}}'%k,'{{sy%d}}'%k
        pk=''.join(f'<circle r="3.5" style="fill:var(--acl)"><animateMotion dur="1.6s" begin="{k*0.35+j*0.8:.2f}s" repeatCount="indefinite" path="M{sx} {sy} L{cx} {cy}"/></circle>' for j in range(2))
        o+=f'<line class="bl {{{{l{k}}}}}" pathLength="1" x1="{sx}" y1="{sy}" x2="{cx}" y2="{cy}"/><g class="dt {{{{d{k}}}}}"><line class="fl" x1="{sx}" y1="{sy}" x2="{cx}" y2="{cy}"/>{pk}</g>'
    return f'<svg class="ln" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">{o}</svg>'
def callout(x,y,w,al,vt=26,vs=16):
    return f'<button class="co {"l" if al=="left" else "r" if al=="right" else "c"}" style="left:{x}px;top:{y}px;width:{w}px;text-align:{al};filter:{{{{satF}}}}" onClick="{{{{pickCamera}}}}" aria-label="Camera: usa questo dispositivo per riprendere"><b class="pill" style="font-size:{vt}px">CAMERA · <span class="gb">Gira</span> <span aria-hidden="true">→</span></b><span style="font-size:{vs}px">Usa questo telefono per riprendere</span></button>'
def corect(c):
    x,y,w,al,vt,vs=c; return (x,y,w,round(vt*1.84+8+vs*1.4))
def taps(cx,cy,n):
    ptr='<svg class="fng" width="30" height="30" viewBox="0 0 24 24" aria-hidden="true" style="left:{x}px;top:{y}px;animation-delay:{d}s"><path d="M5 3l14 7-6 2-2 6z" style="fill:var(--tx);stroke:var(--bg)" stroke-width="1.2" stroke-linejoin="round"/></svg>'
    one=lambda x,y,d,xp,yp:f'<i class="tap" style="left:{x}px;top:{y}px;animation-delay:{d}s"></i><i class="tap" style="left:{x}px;top:{y}px;animation-delay:{d+0.35}s"></i>'+ptr.format(x=xp,y=yp,d=d)
    cam=''.join('<sc-if value="{{tp%d}}" hint-placeholder-val="{{ %s }}">'%(k,'true' if k==0 else 'false')+one('{{sx%d}}'%k,'{{sy%d}}'%k,0,'{{ax%d}}'%k,'{{ay%d}}'%k)+'</sc-if>' for k in range(n))
    return '<sc-if value="{{isNone}}" hint-placeholder-val="{{ true }}">'+one(cx,cy,0,cx+4,cy+6)+cam+'</sc-if>'
def stage(W,H,cx,top,hs,sats,cos,vt=26,vs=16,svt=14,swe=120,arrow=True,two=False,lab=42):
    cy=top+110*hs
    return f'<div class="stage" style="width:{W}px;height:{H}px;max-width:100%">{lines(W,H,cx,cy,sats)}{hub(cx,top,hs,vt,vs)}'+''.join(sat(x,y,w,h,k,swe,svt,arrow,two,lab) for k,(x,y,w,h) in enumerate(sats))+''.join(callout(*c) for c in cos)+taps(cx,cy,len(sats))+'</div>'
def choice(mt,c=True):
    return f'''<div class="chw {{{{choiceOn}}}}"><div><div style="padding-top:{mt}px;text-align:center">
<sc-if value="{{{{isRegia}}}}" hint-placeholder-val="{{{{ false }}}}"><h2 style="font-size:26px">Regia</h2><p class="mut" style="font-size:19px;margin:4px 0 16px">Crea una sessione e dirigi tutte le camere da qui.</p><div style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn p" href="#">Inizia una sessione</a><a class="btn s" href="#">Accedi</a></div></sc-if>
<sc-if value="{{{{isCamera}}}}" hint-placeholder-val="{{{{ false }}}}"><h2 style="font-size:26px">Camera</h2><p class="mut" style="font-size:19px;margin:4px 0 16px">Inserisci il codice che vedi sulla regia, oppure inquadra il suo QR.</p><div style="display:flex;gap:10px;max-width:460px;margin:0 auto"><label for="cod" style="position:absolute;left:-9999px">Codice di 8 caratteri</label><input id="cod" class="inp" type="text" placeholder="Codice di 8 caratteri" maxlength="8" autocomplete="off"><a class="btn p" href="#">Entra</a></div></sc-if></div></div></div>'''
def qrv():
    r=random.Random(5);n=9;o=''
    for y in range(n):
        for x in range(n):
            fin=(x<3 and y<3) or (x>=n-3 and y<3) or (x<3 and y>=n-3)
            if fin: on=not (x%3==1 and y%3==1) or False
            else: on=r.random()>.5
            if (x%3==1 and y%3==1) and fin: on=True
            if on: o+=f'<rect x="{x}" y="{y}" width="1" height="1"/>'
    return f'<svg viewBox="0 0 9 9" width="100%" height="100%" style="fill:#1C1713" aria-hidden="true">{o}</svg>'
random.seed(7)
def qr(sz):
    n=9;c=sz/n;o=''
    for r in range(n):
        for k in range(n):
            fin=(r<3 and k<3) or (r<3 and k>=n-3) or (r>=n-3 and k<3)
            if fin: on=not((r%2==1 and k%2==1) and False) and not (r in(1,n-2) and k in (1,n-2)) or (r in (0,2,n-1,n-3) or k in (0,2,n-1,n-3))
            else: on=random.random()>.5
            if on: o+=f'<rect x="{k*c:.1f}" y="{r*c:.1f}" width="{c:.1f}" height="{c:.1f}"/>'
    return f'<svg class="qr" width="{sz}" height="{sz}" viewBox="0 0 {sz} {sz}" style="fill:var(--tx)" aria-hidden="true">{o}</svg>'
def scenes():
    s1=f'''<div class="scene gl"><span class="lid" style="left:50%;margin-left:-85px;top:26px;width:170px;height:112px;border-radius:10px"><span style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:block;line-height:0">{qr(60)}</span></span><span class="base" style="left:50%;margin-left:-100px;top:138px;width:200px;height:8px"></span><span class="j" style="left:0;right:0;top:162px;text-align:center;font:500 14px Jost,sans-serif;color:var(--mu)">Sulla regia compare il QR</span></div>'''
    s2=f'''<div class="scene gl"><span class="body" style="left:50%;margin-left:-48px;top:14px;width:96px;height:182px;border-radius:20px"><span class="vf" style="position:absolute;inset:8px;width:auto;height:auto"><i style="left:0;top:0;border-right:0;border-bottom:0"></i><i style="right:0;top:0;border-left:0;border-bottom:0"></i><i style="left:0;bottom:0;border-right:0;border-top:0"></i><i style="right:0;bottom:0;border-left:0;border-top:0"></i><span style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);line-height:0">{qr(44)}</span><span class="scan" style="position:absolute"></span></span></span></div>'''
    mini=''.join(f'<span class="body" style="left:{8+k*58}px;top:34px;width:48px;height:86px;border-radius:12px;border-width:2px"><i class="rec" style="right:5px;top:5px;width:6px;height:6px"></i><span style="position:absolute;inset:3px;border-radius:8px;overflow:hidden">{scene(KIND[k],'on','--b:%s;--q:%s;--a:%s'%cam_pal(k),k)}</span></span>' for k in range(3))
    s3=f'''<div class="scene gl"><span style="left:50%;margin-left:-100px;top:0;width:200px;height:140px">{mini}</span><span class="j" style="left:0;right:0;top:158px;text-align:center;font:500 14px Jost,sans-serif;color:var(--mu)">File pronti per il montaggio</span></div>'''
    return [s1,s2,s3]
STEPS=[('<span class="gb">Dirigi</span> · Apri la regia','Crei la sessione: compare un QR con il codice. Puoi partire da un preset oppure personalizzare al volo.'),
('<span class="gb">Gira</span> · Inquadra il QR','Inquadra il QR, o inserisci il codice: il dispositivo diventa una camera. Non c’è nulla da installare.'),
('<span class="gb">Consegna</span> · Ricevi i file','Avvii e fermi tutte le camere da un solo punto. Le clip passano alla regia e vengono controllate: solo allora la camera libera lo spazio. I file sono pronti per il montaggio.')]
FEATS=[('Gira','Ogni dispositivo diventa una camera.',[('Niente app, un solo QR','La regia mostra un QR, o un codice di 8 caratteri. Ogni dispositivo lo apre nel browser e diventa una camera.',''),
('Video, foto e time-lapse','Scegli il modo dalla regia, per una camera o per tutte. Zoom, torcia, fuoco ed esposizione ci sono dove la camera li offre.','pro'),
('Scatto perpetuo','Foto a intervalli regolari, anche mentre registri. Decidi ogni quanto scattare e per quanto tempo.','pro'),
('Slow motion (0,5×)','Ripresa a 60 fps da montare a 30, dove il dispositivo lo permette.','pro|In sviluppo'),
('Verticale o orizzontale','Ogni camera registra in verticale (9:16) o in orizzontale (16:9): scegli in base a dove pubblichi.',''),
('Qualità a scelta','Standard o Alta. Il 4K c’è dove la camera lo offre ed è una funzione Pro.','pro')]),
('Dirigi','Una regia sola comanda tutto.',[('Fino a 8 camere','Gratis fino a 4 camere. Con il Pro o con un pass a ore arrivi a 8. La regia può stare su qualsiasi dispositivo.','pro'),
('REC e STOP da un solo punto','Avvii e fermi una camera o tutte con un tocco. Il tasto Segna mette un segno nel punto che ti serve, per ritrovarlo al montaggio.',''),
('Viste della regia','Automatico, Singola, Scorrimento o Personalizzato: sposta le schede e ridimensionale come preferisci.',''),
('Nomi e preset','Dai un nome a ogni camera e salva i tuoi preset con un account gratuito: la sessione dopo parte già pronta.',''),
('Tema chiaro, scuro o automatico','Segue il tema del dispositivo oppure scegli tu: chiaro per il giorno, scuro per il set.','')]),
('Consegna','I file arrivano pronti.',[('File pronti da montare','Clip originali con nomi chiari per camera, pronte da montare. Restano sulla camera o vengono consegnati alla regia.',''),
('Percorso dei file','Dalla regia scegli come viaggiano: in automatico, solo in diretta o sempre tramite relay.',''),
('Clip al sicuro','Le clip si salvano a pezzi sulla camera e si recuperano anche se la pagina si chiude. La postazione fissa riprende da sola dopo un’interruzione e ti avvisa prima che lo spazio finisca.',''),
('Cloud','Archivia e condividi le sessioni online. Per ora i file restano sui tuoi dispositivi.','|In arrivo|cloud')])]
def steps(mode):
    sc_=scenes()
    inn=[f'<div style="display:flex;flex-direction:column;gap:14px;min-width:0"><span class="sn">{i+1}</span>{sc_[i]}<h3 style="font-size:21px;line-height:1.2">{t}</h3><p class="mut" style="font-size:17px">{d}</p></div>' for i,(t,d) in enumerate(STEPS)]
    if mode=='car':
        items=[x.replace('<div style="display:flex;flex-direction:column;gap:14px;min-width:0">','<div style="flex:0 0 82%;scroll-snap-align:start;display:flex;flex-direction:column;gap:14px;min-width:0">',1) for x in inn]
        return f'<div style="display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 24px 8px;margin:0 -24px;scroll-padding:0 24px">{"".join(items)}</div>'
    items=[f'<div data-sc data-lag="{i*0.3:.1f}" style="min-width:0">'+x.replace('<div style="display:flex','<div class="sca" style="display:flex',1)+'</div>' for i,x in enumerate(inn)]
    return f'<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:{mode}px">{"".join(items)}</div>'
def feats(cols,gap,tel=False):
    def card(i,t,d,fl):
        a=fl.split('|'); pro=a[0]=='pro'; tag=a[1] if len(a)>1 else ''; soon=len(a)>2 and a[2]=='cloud'
        w=t.rsplit(" ",1); tt=(w[0]+" " if len(w)>1 else "")+'<span style="white-space:nowrap;font:inherit;color:inherit">'+w[-1]+(COIN if pro else "")+'</span>'
        pill=f'<span class="j" style="font-size:13px;font-weight:600;color:var(--acl);border:1px solid var(--ln3);border-radius:999px;padding:2px 10px;margin-left:8px;white-space:nowrap">{tag}</span>' if tag else ''
        return f'<div style="display:flex;min-width:0"><div class="{"dkc rvl" if tel else "card gl dkc"}"{" data-soon=\"cloud\"" if soon else ""} style="flex:1;--n:{cols};--j:{i%cols};--lg:{(i%cols)*0.35:.2f};--dk:{1 if cols>1 else 0.2}">{'<i class="gl shl"></i><div class="cnt" style="padding:14px">' if tel else ''}<h3 style="font-size:{17 if tel else 21}px;line-height:1.25">{tt}{pill}</h3><p class="mut" style="font-size:{15 if tel else 18}px;margin-top:6px;line-height:{1.4 if tel else 1.5}">{d}</p>{'</div>' if tel else ''}</div></div>'
    out=''
    for g,(nome,sub,items) in enumerate(FEATS):
        cards=''.join(card(i,*f) for i,f in enumerate(items))
        out+=f'<div data-sc style="margin-top:{0 if g==0 else 40}px"><div class="sca{" rvl" if tel else ""}" style="margin-bottom:14px;display:flex;align-items:baseline;gap:{8 if tel else 14}px;flex-wrap:wrap"><h3 class="j" style="font-size:{30 if tel else 40}px;letter-spacing:.14em;text-transform:uppercase;color:var(--acl);font-weight:600;line-height:1.1">{nome}</h3><p class="mut" style="font-size:{17 if tel else 21}px">{sub}</p></div><div style="display:grid;grid-template-columns:repeat({cols},minmax(0,1fr));gap:{gap}px;overflow-x:clip;margin:0 -30px;padding:0 30px 30px">{cards}</div></div>'
    return out
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true" style="color:var(--tx)"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg>'
ICO='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
IC_AUTO=ICO%'<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>'
IC_SUN=ICO%'<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>'
IC_MOON=ICO%'<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'
def tbtn(act,cls,lab,ic): return f'<button role="radio" aria-checked="{{{{a{act.capitalize()}}}}}" class="{{{{{cls}}}}}" aria-label="Tema {lab}" title="Tema {lab}" data-ciak-action="cambia-tema" data-ciak-payload=\'{{"tema":"{act}"}}\' data-ciak-locale onClick="{{{{set{act.capitalize()}}}}}">{ic}</button>'
def themectl(full,sw=False):
    if not full and not sw:
        return '<button class="tdot gl {{themeDot}}" onClick="{{cycleTheme}}" aria-label="Tema: {{themeLabel}}. Tocca per cambiare tra automatico, chiaro e scuro" title="Tema: {{themeLabel}}"><i></i></button>'
    return '<div class="vsw gl" role="radiogroup" aria-label="Tema"><i class="vth" style="transform:translateX({{tPos}}%)"></i>'+tbtn('auto','onAuto','automatico',IC_AUTO)+tbtn('light','onLight','chiaro',IC_SUN)+tbtn('dark','onDark','scuro',IC_MOON)+'</div><i data-vsw hidden></i>'
def acctl(full,px):
    return ('<sc-if value="{{noAcc}}" hint-placeholder-val="{{ true }}"><a class="btn s hbo" href="#" style="min-height:44px;padding:0 '+('18' if full else '12')+'px;font-size:'+('16' if full else '15')+'px">Accedi</a></sc-if>'
    '<sc-if value="{{hasAcc}}" hint-placeholder-val="{{ false }}"><button class="btn s acb'+('' if full else ' ab')+'" aria-expanded="{{menuExp}}" aria-controls="spazio" aria-label="Il tuo spazio, Chiara M." onClick="{{toggleMenu}}"><span class="av" aria-hidden="true">C</span><span class="nm">Chiara M.</span></button></sc-if>')
ED_METHOD="edVals() {\nconst { COLS, DEF } = this; const s = this.state, P = s.presets || this.PRESETS0, d = s.draft || DEF, o = {}, st = (u) => this.setState(u);\nconst SET = (k, v) => () => st({ draft: Object.assign({}, this.state.draft || DEF, { [k]: v }) });\nconst pills = (k, list) => list.forEach((v, i) => { o['c_' + k + i] = d[k] === v ? 'on' : ''; o['a_' + k + i] = String(d[k] === v); o['h_' + k + i] = SET(k, v); });\npills('main', ['Video', 'Foto', 'Time-lapse', 'Rallentatore 2×']); pills('res', ['720p', '1080p', '4K']); pills('view', ['Automatico', 'Singola', 'Scorrimento', 'Personalizzato']);\n['pc', 'del', 'rec', 'conf', 'stat'].forEach((k) => { o['k_' + k] = d[k] ? 'on' : ''; o['a_' + k] = String(!!d[k]); o['t_' + k] = SET(k, !d[k]); });\nCOLS.forEach((c, i) => { o['col' + i] = d.col === i ? 'on' : ''; o['ca' + i] = String(d.col === i); o['colh' + i] = SET('col', i); });\nconst hb0 = (window.CIAK && window.CIAK.host && window.CIAK.host.bind) || {}; const pro = hb0['colori-modificabili'] ? hb0['colori-modificabili'] === 'si' : !!s.pro; o.canColor = pro; o.noColor = !pro; o.togglePro = () => st({ pro: !s.pro }); o.proText = s.pro ? 'Esempio: senza Pro' : 'Esempio: con Pro e account';\no.inName = (e) => SET('name', e.target.value)(); o.inInfo = (e) => SET('info', e.target.value)(); o.inLoc = (e) => SET('loc', e.target.value)(); o.inCam = (e) => SET('cam', e.target.value)();\no.dName = d.name; o.dInfo = d.info; o.dLoc = d.loc; o.dCam = d.cam;\nconst why = []; if (d.main === 'Time-lapse') why.push('il time-lapse'); if (d.main === 'Rallentatore 2×') why.push('la slow motion'); if (d.res === '4K') why.push('il 4K');\no.hasPro = why.length > 0; o.proWhy = 'Hai scelto funzioni Pro: ' + why.join(', ') + '.';\no.pvLocale = d.loc || 'Nome del locale'; o.pvCam = d.cam || 'Camera'; o.pvInfo = d.main; o.pcol = COLS[d.col];\no.isList = s.view === 'list'; o.isEdit = s.view === 'edit'; o.spzCls = s.view === 'edit' ? 'ed' : ''; o.canNew = P.length < 6; o.noPresets = P.length === 0; o.isOld = s.edIdx >= 0;\no.edTitle = s.edIdx >= 0 ? (d.name || 'Preset') : 'Nuovo preset';\nfor (let i = 0; i < 6; i++) { o['pr' + i] = i < P.length; o['pn' + i] = i < P.length ? P[i].name : ''; o['po' + i] = () => st({ view: 'edit', edIdx: i, draft: Object.assign({}, P[i]) }); }\no.newPreset = () => st({ view: 'edit', edIdx: -1, draft: Object.assign({}, DEF), presets: P });\no.backList = () => st({ view: 'list', draft: null, edIdx: -1 });\no.savePreset = () => { const dr = Object.assign({}, d); if (!dr.name.trim()) dr.name = 'Nuovo preset'; const a = P.slice(); if (s.edIdx >= 0) a[s.edIdx] = dr; else a.push(dr); st({ presets: a, view: 'list', draft: null, edIdx: -1 }); };\no.dupPreset = () => { const a = P.slice(); if (a.length < 6) a.push(Object.assign({}, P[s.edIdx], { name: P[s.edIdx].name + ' (copia)' })); st({ presets: a, view: 'list', draft: null, edIdx: -1 }); };\no.delPreset = () => { const a = P.slice(); a.splice(s.edIdx, 1); st({ presets: a, view: 'list', draft: null, edIdx: -1 }); };\nreturn o;\n}\n"
ED_CONST="\nCOLS = ['#2B5F9E', '#C8A96E', '#4A7C59', '#8B7355', '#E8C547'];\nDEF = { name: '', info: '', loc: '', cam: 'Camera', col: 0, main: 'Video', res: '1080p', rec: false, conf: true, stat: false, pc: false, del: false, view: 'Automatico' };\n"
PRESETS_JS="PRESETS0 = [{ name: 'Intervista', info: 'Due camere fisse, voce in primo piano', loc: 'Studio Rossi', cam: 'Camera', col: 0, main: 'Video', res: '1080p', rec: false, conf: true, stat: false, pc: false, del: false, view: 'Automatico' }, { name: 'Concerto', info: 'File alla regia', loc: 'Live Club', cam: 'Camera', col: 1, main: 'Video', res: '4K', rec: false, conf: true, stat: false, pc: true, del: true, view: 'Scorrimento' }, { name: 'Escape room', info: 'Camere fisse, REC anche dalla camera', loc: 'Escape Lab', cam: 'Stanza', col: 2, main: 'Video', res: '1080p', rec: true, conf: false, stat: true, pc: false, del: false, view: 'Automatico' }];"
COIN='<span class="cn" role="img" aria-label="Funzione Pro" title="Funzione Pro"><svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.6" text-anchor="middle" font-family="Jost,sans-serif" font-size="13" font-weight="700" fill="currentColor">€</text></svg></span>'
def pills(k,labels,aria,pro=()):
    return '<div class="sg gl wr" role="group" aria-label="'+aria+'">'+''.join('<button class="{{c_'+k+str(i)+'}}" aria-pressed="{{a_'+k+str(i)+'}}" onClick="{{h_'+k+str(i)+'}}">'+l+(COIN if i in pro else '')+'</button>' for i,l in enumerate(labels))+'</div>'
COLN=['Blu','Oro','Verde','Marrone','Giallo']
def editor():
    sw=lambda k,t:'<div class="swr"><span>'+t+'</span><button class="sw {{s_'+k+'}}" role="switch" aria-checked="{{a_'+k+'}}" aria-label="'+t+'" onClick="{{t_'+k+'}}"></button></div>'
    cols=''.join('<button class="cb {{col'+str(i)+'}}" style="--cc:'+c+'" aria-label="'+COLN[i]+'" aria-pressed="{{ca'+str(i)+'}}" onClick="{{colh'+str(i)+'}}"></button>' for i,c in enumerate(['#2B5F9E','#C8A96E','#4A7C59','#8B7355','#E8C547']))
    tk=lambda k,t,pro=False:'<button class="tk {{k_'+k+'}}" role="checkbox" aria-checked="{{a_'+k+'}}" onClick="{{t_'+k+'}}"><i class="bx"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></i><span>'+t+'</span>'+(COIN if pro else '')+'</button>'
    cols=''.join('<button class="cb {{col'+str(i)+'}}" style="--cc:'+c+'" aria-label="'+COLN[i]+'" aria-pressed="{{ca'+str(i)+'}}" onClick="{{colh'+str(i)+'}}"></button>' for i,c in enumerate(['#2B5F9E','#C8A96E','#4A7C59','#8B7355','#E8C547']))
    return ('<div class="spt"><button class="spx" aria-label="Torna ai preset" onClick="{{backList}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M11 3L5 9l6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div><b class="j">{{edTitle}}</b><span>Preset</span></div><button class="spx" aria-label="Chiudi" onClick="{{toggleMenu}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 4l10 10M14 4L4 14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>'
    '<div class="pv gl" style="--pc:{{pcol}}" aria-label="Anteprima"><i></i><div><b class="j">{{pvLocale}}</b><span>{{pvCam}} 1 · {{pvCam}} 2 · {{pvCam}} 3</span></div><em>{{pvInfo}}</em></div>'
    '<h3 class="j">Identità</h3><div class="fld"><label for="pnm">Nome del preset</label><input id="pnm" class="inp" type="text" value="{{dName}}" placeholder="Es. Concerto" onInput="{{inName}}"></div>'
    '<div class="fld"><label for="pinf">Info aggiuntive (facoltativo)</label><input id="pinf" class="inp" type="text" value="{{dInfo}}" placeholder="Es. Due camere fisse, voce in primo piano" onInput="{{inInfo}}"></div>'
    '<div class="fld"><span class="lb">Colore</span><sc-if value="{{canColor}}" hint-placeholder-val="{{ false }}"><div class="cbs" role="group" aria-label="Colore">'+cols+'</div></sc-if><sc-if value="{{noColor}}" hint-placeholder-val="{{ true }}"><p class="pnote" style="margin:0">Il colore è quello della tua app. Con il Pro e un account puoi sceglierne un altro, anche per ogni preset.'+COIN+'</p></sc-if><button class="lk2 mockb" onClick="{{togglePro}}">{{proText}}</button></div>'
    '<h3 class="j">Testi</h3><div class="fld"><label for="ploc">Nome del locale</label><input id="ploc" class="inp" type="text" value="{{dLoc}}" placeholder="Es. Studio Rossi" onInput="{{inLoc}}"></div>'
    '<div class="fld"><label for="pcam">Come chiami le camere</label><input id="pcam" class="inp" type="text" value="{{dCam}}" placeholder="Camera, Pista, Stanza…" onInput="{{inCam}}"></div>'
    '<h3 class="gh2">Come inizi</h3>'
    +'<div class="opt"><b>Cosa riprendi di solito?</b><span>Il pulsante grande della regia avvia questo modo. Gli altri restano sempre disponibili, solo più piccoli.</span>'+pills('main',['Video','Foto','Time-lapse','Slow motion (0,5×)'],'Pulsante principale di avvio',pro=(2,3))+'</div>'
    '<div class="opt"><b>Inizia a riprendere in</b><span>Più alta è la qualità, più spazio occupano i file. Il 4K c’è solo dove la camera lo permette.</span>'+pills('res',['720p','1080p','4K'],'Qualità di partenza',pro=(2,))+'</div>'
    '<div class="opt"><b>La camera è in una posizione fissa o difficile da raggiungere?</b><span>Se si blocca o si riavvia, riprende da sola a registrare in un nuovo file.</span>'+tk('stat','Riprendi in automatico')+'</div>'
    '<h3 class="gh2">Le camere</h3>'
    '<div class="opt"><b>Chi può avviare e fermare?</b><span>Di solito comanda solo la regia: il tuo STOP ferma sempre.</span>'+tk('rec','Anche dalla camera (REC, STOP e foto)')+'</div>'
    '<div class="opt"><b>Chi può entrare?</b><span>Le camere già note rientrano da sole, senza conferma.</span>'+tk('conf','Chiedi conferma alle nuove camere')+'</div>'
    '<h3 class="gh2">I file</h3>'
    '<div class="opt"><b>Dove vanno i file?</b><span>Altrimenti restano sulla camera finché non li chiedi.</span>'+tk('pc','Portali alla regia in automatico')+'</div>'
    '<div class="opt"><b>Spazio sulla camera</b><span>I file restano sulla camera finché non sono arrivati e controllati.</span>'+tk('del','Elimina dalla camera dopo il trasferimento e il controllo')+'</div>'
    '<h3 class="gh2">La regia</h3>'
    '<div class="opt"><b>Come vedi le camere?</b><span>Si può cambiare in qualsiasi momento.</span>'+pills('view',['Automatico','Singola','Scorrimento','Personalizzato'],'Vista di partenza')+'</div>'
    '<sc-if value="{{hasPro}}" hint-placeholder-val="{{ false }}"><p class="pnote" role="status">{{proWhy}} Il preset si salva lo stesso: quelle voci restano bloccate finché non hai un pass a ore o il Pro mensile.</p></sc-if>'
    '<div class="pfoot"><button class="btn p" onClick="{{savePreset}}">Salva preset</button><button class="btn s" onClick="{{backList}}">Annulla</button></div>'
    '<sc-if value="{{isOld}}" hint-placeholder-val="{{ false }}"><div class="spf"><button class="lk2" onClick="{{dupPreset}}">Duplica</button><button class="lk2 dg" onClick="{{delPreset}}">Elimina</button></div></sc-if>')
def spazio(full,px):
    pos=f'right:{px//2}px' if full else 'left:14px;right:14px'
    prs=''.join('<sc-if value="{{pr'+str(i)+'}}" hint-placeholder-val="{{ false }}"><button class="pp" onClick="{{po'+str(i)+'}}">{{pn'+str(i)+'}}</button></sc-if>' for i in range(6))
    return ('<sc-if value="{{menuOpen}}" hint-placeholder-val="{{ false }}"><section id="spazio" class="spz gl {{spzCls}}'+(' fw' if full else '')+'" role="dialog" aria-label="Il tuo spazio" style="'+pos+'">'
    '<sc-if value="{{isList}}" hint-placeholder-val="{{ true }}"><div class="spt"><span class="av big" aria-hidden="true">C</span><div><b class="j">Chiara M.</b><span>Account gratuito</span></div><button class="spx" aria-label="Chiudi" onClick="{{toggleMenu}}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 4l10 10M14 4L4 14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>'
    '<h3 class="j">Storico sessioni</h3><ul class="sth"><li><a href="#"><b>Ieri · 18:20</b><span>3 camere · 41 min</span></a></li><li><a href="#"><b>Sab 5 dicembre · 15:05</b><span>2 camere · 1 h 05</span></a></li><li><a href="#"><b>Ven 4 dicembre · 10:40</b><span>4 camere · 28 min</span></a></li><li><a href="#"><b>Gio 3 dicembre · 21:10</b><span>1 camera · 12 min</span></a></li></ul>'
    '<h3 class="j">I tuoi preset</h3><sc-if value="{{noPresets}}" hint-placeholder-val="{{ false }}"><p class="spv">Non hai ancora preset. Creane uno per ritrovare le tue impostazioni.</p></sc-if><div class="prs">'+prs+'<sc-if value="{{canNew}}" hint-placeholder-val="{{ true }}"><button class="pp new" onClick="{{newPreset}}">+ Nuovo preset</button></sc-if></div>'
    '<div class="spf"><a href="#">Impostazioni</a><a href="#">Esci</a></div></sc-if>'
    '<sc-if value="{{isEdit}}" hint-placeholder-val="{{ false }}">'+editor()+'</sc-if></section></sc-if>')
MENUBTN='<button class="hb mb" aria-expanded="{{tmExp}}" aria-controls="tmenu" aria-label="Menu" title="Menu" onClick="{{toggleTm}}"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
def tmenu():
    return ('<sc-if value="{{tmOpen}}" hint-placeholder-val="{{ false }}"><div class="tmx" aria-hidden="true" onClick="{{closeTm}}"></div><section id="tmenu" class="mtl gl" role="dialog" aria-label="Menu">'
    '<div class="mtr"><a class="fl hb" href="#come">Come funziona</a><a class="fl hb" href="#" onClick="{{closeTm}}">Aiuto</a><a class="fl hb" href="#" onClick="{{closeTm}}">Impostazioni</a></div>'
    '<div class="mtr"><span class="lb">Tema</span>'+themectl(True,True).replace('<i data-vsw hidden></i>','')+'</div>'
    '<div class="mtr"><span class="lb">Vista</span><i data-vsw hidden></i></div></section></sc-if>')
def header(px,full,h=76,W=1440):
    nav='<nav aria-label="Principale" style="display:flex;gap:10px;justify-self:start;white-space:nowrap"><a class="fl hb" href="#come">Come funziona</a><a class="fl hb" href="#">Aiuto</a><a class="fl hb" href="#">Impostazioni</a></nav>' if full else '<div style="justify-self:start">'+MENUBTN+'</div>'
    word='<span class="j" style="font:700 20px Jost,sans-serif;letter-spacing:.14em;white-space:nowrap">CIAK <span style="font-weight:500;font-size:1em;color:var(--mu)">STUFF</span></span>' if full else '<span class="j" style="font:700 18px Jost,sans-serif;letter-spacing:.12em">CIAK <span style="font-weight:500;font-size:1em;color:var(--mu)">STUFF</span></span>'
    gap=12 if full else 8
    mt=6 if W==1180 else 14
    g=(h-12-44)//2
    return f'<header class="gl{" hc" if W<=820 else ""}" style="display:{"grid;grid-template-columns:1fr auto 1fr"};align-items:center;gap:{gap}px;height:{h-12}px;margin:{mt}px {px//2 if full else 14}px 0;padding:0 {g}px;border-radius:999px">{nav}<a href="#" style="display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;justify-self:center">{LOGO}{word}</a><div style="display:flex;align-items:center;gap:{gap}px;justify-self:end">{themectl(full) if full else ''}'+acctl(full,px)+'</div></header>'+spazio(full,px)+('' if full else tmenu())
def footer(px,col):
    fd='column' if col else 'row'
    return f'<footer style="border-top:1px solid var(--ln);padding:28px {px}px;display:flex;flex-direction:{fd};gap:14px;justify-content:space-between;align-items:{"flex-start" if col else "center"}"><span class="mut" style="font-size:16px">Ciak Stuff · by GDC Stuff · © 2026</span><div style="display:flex;gap:24px;flex-wrap:wrap"><a class="fl" href="#">Privacy</a><a class="fl" href="#">Termini</a><a class="fl" href="#">Aiuto</a><button class="fl" style="background:none;border:0;padding:0;cursor:pointer;font:inherit" onClick="{{{{replayIntro}}}}">Rivedi l’apertura</button><button class="fl" style="background:none;border:0;padding:0;cursor:pointer;font:inherit" onClick="{{{{toggleAcc}}}}">{{{{accText}}}}</button></div></footer>'
H1='Il tuo set multicamera, con i telefoni che hai già.'
SUB='Usa i telefoni come camere, in verticale o in orizzontale, dirigile da una regia e fatti consegnare i file, pronti per il montaggio.'
POOLMETH=r'''cg() { return this.POOLS[this.layKey()] || this.POOLS.pc; }
mkState(o) { o.posKey = this.layKey(); o.pos = this.initPos(o.slots); return o; }
initPos(slots) { const pos = slots.map(() => -1); slots.forEach((o, i) => { if (o.st > 0) pos[i] = this.pickPos(slots, pos, i); }); return pos; }
hit(a, b, pad) { return a[0] < b[0] + b[2] + pad && b[0] < a[0] + a[2] + pad && a[1] < b[1] + b[3] + pad && b[1] < a[1] + a[3] + pad; }
seg(x1, y1, x2, y2, r) { let t0 = 0, t1 = 1; const dx = x2 - x1, dy = y2 - y1, p = [-dx, dx, -dy, dy], q = [x1 - r[0], r[0] + r[2] - x1, y1 - r[1], r[1] + r[3] - y1]; for (let i = 0; i < 4; i++) { if (p[i] === 0) { if (q[i] < 0) return false; } else { const t = q[i] / p[i]; if (p[i] < 0) { if (t > t1) return false; if (t > t0) t0 = t; } else { if (t < t0) return false; if (t < t1) t1 = t; } } } return true; }
pickPos(slots, pos, me) { const g = this.cg(); if (g.fixed) return me; const used = []; slots.forEach((o, i) => { if (i !== me && o.st > 0 && pos[i] >= 0 && pos[i] < g.pts.length) used.push(g.pts[pos[i]]); });
const R = (p, m) => [p[0] - m, p[1] - m, g.w + 2 * m, g.h + 2 * m], C = (p) => [p[0] + g.w / 2, p[1] + g.cy0];
const order = g.pts.map((_, i) => i).sort(() => Math.random() - 0.5);
for (const c of order) { const a = g.pts[c], ca = C(a); let ok = true; for (const b of used) { if (!ok) break; const cb = C(b); if (this.hit(R(a, 0), R(b, 0), g.sep) || this.seg(ca[0], ca[1], g.cx, g.cy, R(b, 8)) || this.seg(cb[0], cb[1], g.cx, g.cy, R(a, 8))) { ok = false; break; } } if (ok) return c; }
return -1; }'''
REVMETH=r'''saveTheme(t) { try { localStorage.setItem('ciak-tema-home', t); } catch (e) {} }
savedTheme() { try { const v = localStorage.getItem('ciak-tema-home'); return v === 'auto' || v === 'light' || v === 'dark' ? v : null; } catch (e) { return null; } }
rules() { return { every: 6, minLive: 2, keep0: true, pAdd: 0.85 }; }
showChoice() { setTimeout(() => { const e = document.querySelector('.chw'); if (e && e.scrollIntoView) e.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 180); }
sc() { if (this.raf) return; this.raf = requestAnimationFrame(() => { this.raf = 0; this.paint(); }); }
paint() { const els = document.querySelectorAll('[data-sc]'); if (!els.length) return; if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
const de = document.documentElement, vh = window.innerHeight, sy = window.pageYOffset || de.scrollTop || 0, tot = de.scrollHeight - vh; if (tot < 8) return; const mx = Math.max(0, tot - sy), cl = (v) => Math.max(0, Math.min(1, v)), m = vh * 0.08, dz = vh * 0.04;
els.forEach((w) => { const r = w.getBoundingClientRect(), h = r.height, top = r.top, lag = parseFloat(w.getAttribute('data-lag')) || 0;
const B = Math.max(vh - m - h, (vh - h) / 2 + dz, top - mx), A = Math.min(m, (vh - h) / 2 - dz);
const e = Math.min(1, cl((top - B) / Math.max(1, vh - B)) * (1 + lag)), x = sy > 2 ? cl((A - top) / Math.max(1, A + h)) : 0, E = e.toFixed(3), X = x.toFixed(3);
if (w.getAttribute('data-e') !== E + '/' + X) { w.setAttribute('data-e', E + '/' + X); w.style.setProperty('--e', E); w.style.setProperty('--x', X); } }); }'''
def page(title,W,px,hdr,hero,stepsHtml,fcols,h2,secpad,ft,theme="dark",H=2200,N=6,key="pc"):
    RV=' rvl' if key=='tel' else ''
    TCM=''
    TL=' tl' if key=='tel' else ''
    POOLJ=json.dumps(POOLS,separators=(',',':')); POOLM=POOLMETH; REVM=REVMETH
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{CSS}
</helmet>
<div class="r {{{{cls}}}} {{{{goCls}}}}{TL}" style="width:{W}px;min-height:{H}px;--T:5s;--t0:4s">
<div class="orbs" aria-hidden="true"><i class="o1"></i><i class="o2"></i><i class="o3"></i><i class="o4"></i></div>
{INTRO[W]}
{hdr}
{hero}
<section id="come" style="padding:{secpad}px {px}px"><div class="gl comep{TCM}" style="border-radius:32px;padding:{max(24,px//2)}px"><h2 style="font-size:{h2}px;line-height:1.15;margin-bottom:12px">Come funziona</h2><p class="mut" style="font-size:19px;margin-bottom:32px">Tre passi, dal QR al file.</p>{stepsHtml}<p class="mut" style="font-size:18px;margin:28px 0 0;max-width:760px">Per girare non serve nessun account. L’account gratuito aggiunge storico e preset; il Pro e i pass a ore sbloccano più camere e funzioni avanzate.</p></div></section>
<section style="padding:0 {px}px {secpad}px"><div data-sc style="margin-bottom:28px"><h2 class="sca{RV}" style="font-size:{h2}px;line-height:1.15">Pensato per girare</h2><p class="mut sca{RV}" style="font-size:18px;margin-top:8px">Tutto quello che serve per girare con più camere. Il simbolo della moneta indica le funzioni Pro.</p></div>{feats(*fcols)}</section>
{ft}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":2000}}}}'>
class Component extends DCLogic {{
POOLS = {POOLJ};
layKey() {{ return '{key}'; }}
{POOLM}
{REVM}
state = this.mkState({{ pro: false, tmenu: false, go: true, acc: false, menu: false, view: 'list', presets: null, edIdx: -1, draft: null, who: 'none', theme: '{theme}', sys: 'dark', t: 0, slots: Array.from({{ length: {N} }}, (_, i) => ({{ st: i === 0 ? 2 : i === 1 ? 1 : 0, age: i === 0 ? 1 : i === 1 ? 3 : 0 }})) }});
timer = null;
{ED_CONST}
{PRESETS_JS}
tick() {{ const t = this.state.t + 1, N = {N}; const pos = this.state.pos.slice(); const slots = this.state.slots.map((o) => ({{ st: o.st, age: o.age + 1 }}));
slots.forEach((o) => {{ if (o.st === 1 && o.age >= 8) {{ o.st = 2; o.age = 0; }} else if (o.st === 2 && o.age >= 3) {{ o.st = 3; o.age = 0; }} }});
if (t % this.rules().every === 0) {{ const act = slots.filter((o) => o.st > 0).length, live = slots.filter((o) => o.st === 3).length; const idx = slots.map((o, i) => i); const free = idx.filter((i) => i < N && slots[i].st === 0); const pAdd = act < 4 ? this.rules().pAdd : act >= N ? 0 : 0.5;
if (free.length && Math.random() < pAdd) {{ const sl = free[Math.floor(Math.random() * free.length)], pp = this.pickPos(slots, pos, sl); if (pp >= 0) {{ slots[sl] = {{ st: 1, age: 0 }}; pos[sl] = pp; }} }}
else if (live > this.rules().minLive) {{ const c = idx.filter((i) => (i !== 0 || !this.rules().keep0) && slots[i].st === 3); slots[c[Math.floor(Math.random() * c.length)]] = {{ st: 0, age: 0 }}; }} }}
this.setState({{ t, slots, pos }}); this.paint(); }}
componentWillUnmount() {{ if (this.timer) clearInterval(this.timer); window.removeEventListener('scroll', this.onSc); window.removeEventListener('resize', this.onSc); }}
componentDidMount() {{ this.timer = setInterval(() => this.tick(), 500); this.onSc = () => this.sc(); window.addEventListener('scroll', this.onSc, {{ passive: true }}); window.addEventListener('resize', this.onSc); try {{ const m = window.matchMedia('(prefers-color-scheme: light)'); this.setState({{ sys: m.matches ? 'light' : 'dark' }}); }} catch (e) {{}} }}
{ED_METHOD}
renderVals() {{
const PALN = [['#2B5F9E', '#C8A96E', '#4A7C59'], ['#4A7C59', '#E8C547', '#8B7355'], ['#8B7355', '#C8A96E', '#2B5F9E']];
const slots = this.state.slots, flags = {{}}, ph = Math.floor(this.state.t / 8), sec = 41 + Math.floor(this.state.t / 2), pd = (x) => String(x).padStart(2, '0'), tc = '00:' + pd(Math.floor(sec / 60) % 60) + ':' + pd(sec % 60);
let n = 0, joining = false; const live = [];
slots.forEach((o, i) => {{ const st = o.st; if (st === 3) {{ n++; live.push(i); }} if (st === 1 || st === 2) joining = true;
flags['s' + i] = st >= 1 ? 'on' : ''; flags['v' + i] = st === 3 ? 'live' : ''; flags['q' + i] = st === 1 ? 'on' : st === 2 ? 'on lock' : ''; flags['l' + i] = st >= 2 ? 'on' : ''; flags['d' + i] = st === 3 ? 'on' : ''; flags['a' + i] = st === 3 ? 'on' : '';
flags['cs' + i] = st === 3 ? 'on' : ''; }});
const G = this.cg(), okp = this.state.posKey === this.layKey();
slots.forEach((o, i) => {{ const q = this.state.pos[i], pi = okp && q >= 0 && q < G.pts.length ? q : 0, p = G.pts[pi]; flags['px' + i] = p[0]; flags['py' + i] = p[1]; flags['sx' + i] = p[0] + G.w / 2; flags['sy' + i] = p[1] + G.cy0; }});
const ti = slots.findIndex((o) => o.st === 3 && o.age >= 4); slots.forEach((o, i) => {{ flags['tp' + i] = i === ti; flags['ax' + i] = flags['sx' + i] + 4; flags['ay' + i] = flags['sy' + i] + 6; }}); 
const tiles = live.map((i) => {{ const c = PALN[(i + Math.floor(i / 3)) % 3], kd = i % 3; return {{ n: i + 1, b: c[0], q: c[1], a: c[2], kA: kd === 0 ? 'on' : '', kC: kd === 1 ? 'on' : '', kE: kd === 2 ? 'on' : '' }}; }});
const w = this.state.who, th = this.state.theme, res = th === 'auto' ? this.state.sys : th;
return {{ ...this.edVals(), tmOpen: this.state.tmenu, tmExp: String(this.state.tmenu), toggleTm: () => this.setState({{ tmenu: !this.state.tmenu }}), closeTm: () => this.setState({{ tmenu: false }}), noAcc: !this.state.acc, hasAcc: this.state.acc, menuOpen: this.state.acc && this.state.menu, menuExp: String(this.state.acc && this.state.menu), toggleMenu: () => this.setState({{ menu: !this.state.menu, view: 'list', draft: null, edIdx: -1 }}), toggleAcc: () => this.setState({{ acc: !this.state.acc, accSet: true, menu: !this.state.acc, view: 'list' }}), accText: this.state.acc ? 'Esempio: senza account' : 'Esempio: con account', goCls: this.state.go ? 'pl' : '', replayIntro: () => {{ this.setState({{ go: false }}); setTimeout(() => this.setState({{ go: true }}), 120); }}, ...flags, tiles, tc, count: n, hubQ: joining ? 'on' : '', colsLap: Math.max(1, n <= 4 ? n : Math.ceil(n / 2)), colsPh: n <= 2 ? 1 : 2,
isNone: w === 'none', choiceOn: w === 'none' ? '' : 'on', isRegia: w === 'regia', isCamera: w === 'camera',
pickRegia: () => {{ this.setState({{ who: 'regia' }}); this.showChoice(); }},
pickCamera: () => {{ this.setState({{ who: 'camera' }}); this.showChoice(); }},
cls: 'th-' + res, onAuto: th === 'auto' ? 'on' : '', onLight: th === 'light' ? 'on' : '', onDark: th === 'dark' ? 'on' : '',
tPos: {{ auto: 0, light: 100, dark: 200 }}[th], aAuto: String(th === 'auto'), aLight: String(th === 'light'), aDark: String(th === 'dark'), setAuto: () => {{ this.setState({{ theme: 'auto' }}); this.saveTheme('auto'); }}, setLight: () => {{ this.setState({{ theme: 'light' }}); this.saveTheme('light'); }}, setDark: () => {{ this.setState({{ theme: 'dark' }}); this.saveTheme('dark'); }},
cycleTheme: () => {{ const nt = th === 'dark' ? 'light' : th === 'light' ? 'auto' : 'dark'; this.setState({{ theme: nt }}); this.saveTheme(nt); }}, themeLabel: th === 'auto' ? 'automatico' : th === 'light' ? 'chiaro' : 'scuro', themeDot: th,
hubF: w === 'camera' ? 'opacity(.4)' : 'none', satF: w === 'regia' ? 'opacity(.4)' : 'none',
hubRing: w === 'regia' ? 'var(--acl)' : 'transparent',
satRing: w === 'camera' ? 'var(--acl)' : 'transparent'
}};
}}
}}
</script>
</body>
</html>
'''
eyebrow='<p class="j" style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--acl)">Gira · Dirigi · Consegna</p>'
CAP='<p class="mut" style="font-size:17px;font-style:italic;margin-top:14px">Ogni camera si collega alla regia · collegate ora: <b style="color:var(--tx)">{{count}}</b></p>'
def hero_(px,top,h1s,subs,stg,eb,mt,cap=True,g=14):
    return f'''<section style="padding:{top}px {px}px 20px;display:flex;flex-direction:column;align-items:center;text-align:center">{eb}<h1 style="font-size:{h1s}px;line-height:1.12;letter-spacing:-.02em;font-weight:600;max-width:1100px;margin-top:{g}px">Cosa fai in questa sessione?</h1><p class="mut" style="font-size:{subs}px;line-height:1.2;margin-top:{g}px">Tocca un dispositivo: regia o camera.</p><p class="mut hn" style="font-size:{max(15,round(subs*.72))}px;line-height:1.45;max-width:{'330' if subs<20 else '760'}px;margin-top:10px"><b style="color:var(--tx)">Regia</b> · il dispositivo da cui comandi tutto: ne serve una sola.<br><b style="color:var(--tx)">Camera</b> · ogni dispositivo che riprende: una o più.</p><div style="margin-top:{mt}px;max-width:100%">{stg}</div>{CAP if cap else ''}{choice(18)}</section>'''
POOLS={}
def mkpool(W,H,hr,swe,fh,obst,gap,seed,stx,sty):
    rnd=random.Random(seed); pts=[]; y=0
    while y<=H-fh:
        x=0
        while x<=W-swe:
            px=min(W-swe,max(0,x+rnd.randint(-10,10))); py=min(H-fh,max(0,y+rnd.randint(-10,10)))
            ok=True
            for k,o in enumerate([hr]+obst):
                g=gap if k==0 else 24
                dx=max(o[0]-(px+swe),px-(o[0]+o[2]),0); dy=max(o[1]-(py+fh),py-(o[1]+o[3]),0)
                if (dx*dx+dy*dy)**.5<g: ok=False;break
            if ok: pts.append((px,py))
            x+=stx
        y+=sty
    return pts
def build(key,W,H,cx,top,hs,vt,vs,co,n,sw,sh,svt,arrow,slots=None,perm=None,two=False,gap=80,lab=42,stp=(44,40),seed=3,xz=None):
    hr=hubgeom(cx,top,hs,vt,vs)
    swe=round(max(sw,lw(svt,arrow)))+2*PAD; fh=sh+2*PAD+lab; cyh=top+110*hs
    if slots:
        pts=[slots[i] for i in perm]; fixed=True
    else:
        pts=mkpool(W,H,hr,swe,fh,[],gap,seed,*stp); fixed=False
        if xz: pts=[q for q in pts if any(a<=q[0]<=b for a,b in xz)]
    POOLS[key]={'fixed':fixed,'pts':[[int(a),int(b)] for a,b in pts],'w':swe,'h':fh,'cy0':PAD+sh/2,'cx':cx,'cy':cyh,'sep':16,'lmin':round(swe/2+hr[2]/2+135),'hr':list(hr)}
    return stage(W,H,cx,top,hs,[(0,0,sw,sh)]*n,[],vt,vs,round(svt*1.15,1),swe,arrow,two,lab)
stPC=build('pc',1200,960,600,290,1.3,30,18,[(770,0,430,'right',30,18)],8,96,170,18,True,stp=(48,44))
stIP=build('ipad',740,960,370,300,1.1,26,17,None,6,84,150,16,True,stp=(44,40))
stWD=build('wide',1100,470,550,30,.8,20,14,None,6,52,92,12.5,True,lab=34,stp=(30,30))
stXL=build('xl',1560,560,780,30,.95,24,16,None,8,60,104,14,True,lab=38,stp=(34,32))
stPH=build('tel',350,470,175,12,.58,14,14,None,2,50,88,13,False,two=True,lab=52,gap=44,stp=(20,18),seed=5,xz=[(0,40),(181,225)])
LAY=[('PC','Main','Home-PC',1440,48,True,76,hero_(48,40,68,30,stPC,eyebrow,12,False,18),steps(40),(4,28),30,64,footer(48,False),3460,8),
('Wide','','Home-Wide',1180,40,True,68,hero_(40,10,44,21,stWD,eyebrow.replace('24px','18px'),10,False,10),steps(32),(3,24),28,56,footer(40,False),2920,6),
('iPad','','Home-iPad',820,40,True,76,hero_(40,36,58,26,stIP,eyebrow.replace('24px','21px'),14,False,14),steps(24),(2,28),28,56,footer(40,False),3990,6),
('XL','','Home-XL',1920,64,True,76,hero_(64,36,76,32,stXL,eyebrow,12,False,18),steps(56),(5,28),34,72,footer(64,False),3300,8),
('Telefono','','Home-Telefono',390,20,False,68,hero_(20,14,32,16,stPH,eyebrow.replace("24px","15px"),4,False,8),steps('car'),(2,12,True),26,44,footer(20,True),5660,2)]
KEYS={'PC':'pc','Wide':'wide','XL':'xl','iPad':'ipad','Telefono':'tel'}
cj={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-06T12:00:00Z"},"title":"Ciak Stuff — Mockup","launch":{"view":"canvas"},"pages":[{"id":"loghi","name":"1 · Loghi"},{"id":"dashboard","name":"2 · Dashboard del titolare"},{"id":"home","name":"3 · Home"},{"id":"accesso","name":"4 · Accesso e registrazione"},{"id":"codice","name":"5 · Entra con codice"},{"id":"nuova","name":"6 · Nuova sessione"},{"id":"regia","name":"7 · Regia in sessione"},{"id":"aggiungi","name":"8 · Aggiungi camera"},{"id":"dettagli","name":"9 · Dettagli camera"},{"id":"file","name":"10 · File e trasferimenti"},{"id":"fine","name":"11 · Fine sessione"},{"id":"permessi","name":"12 · Collegamento e permessi"},{"id":"camera","name":"13 · Camera in ripresa"},{"id":"invio","name":"14 · Invio file e fine sessione"},{"id":"sessioni","name":"15 · Le mie sessioni"},{"id":"impostazioni","name":"16 · Impostazioni"}],"boards":{},"order":[],"notes":{},"designSystems":[]}
x=0
for th,row in (('dark',0),('light',1)):
    x=0
    for lay,mainname,fn,W,px,full,hh,hero,stp,fc,h2,sp,ft,H,NN in LAY:
        name=(mainname+'.dc.html') if (mainname and th=='dark') else f'{fn}-{"Scuro" if th=="dark" else "Chiaro"}.dc.html'
        open('project/'+name,'w').write(page(f'Home pubblica · {lay} · {"scuro" if th=="dark" else "chiaro"}',W,px,header(px,full,hh,W),hero,stp,fc,h2,sp,ft,th,H,NN,KEYS[lay]))
        if lay not in ('Wide','XL'): cj['boards'][name]={"page":"home","x":x,"y":row*2800,"w":W,"h":H,"title":f'Home · {lay} · {"scuro" if th=="dark" else "chiaro"}',"is_interactive":True}
        if lay not in ('Wide','XL'): cj['order'].append(name); x+=W+80
cj['boards']['Logo-Prove.dc.html']={"page":"loghi","x":0,"y":0,"w":1440,"h":1120,"title":"Logo · prove di movimento","is_interactive":True}
cj['order'].append('Logo-Prove.dc.html')
cj['boards']['Logo-Varianti.dc.html']={"page":"loghi","x":1520,"y":0,"w":1440,"h":2700,"title":"Logo · tinte unite e caricamenti","is_interactive":True}
cj['order'].append('Logo-Varianti.dc.html')
_bj=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../02-accesso/sorgenti/boards.json')
if os.path.exists(_bj):
    for _n,_b in json.load(open(_bj)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj2=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../03-dashboard/sorgenti/boards.json')
if os.path.exists(_bj2):
    for _n,_b in json.load(open(_bj2)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj4=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../05-entra-con-codice/sorgenti/boards.json')
if os.path.exists(_bj4):
    for _n,_b in json.load(open(_bj4)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj5=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../06-nuova-sessione/sorgenti/boards.json')
if os.path.exists(_bj5):
    for _n,_b in json.load(open(_bj5)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj6=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../07-regia-in-sessione/sorgenti/boards.json')
if os.path.exists(_bj6):
    for _n,_b in json.load(open(_bj6)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj7=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../08-aggiungi-camera/sorgenti/boards.json')
if os.path.exists(_bj7):
    for _n,_b in json.load(open(_bj7)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj8=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../09-dettagli-camera/sorgenti/boards.json')
if os.path.exists(_bj8):
    for _n,_b in json.load(open(_bj8)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj9=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../10-file-trasferimenti/sorgenti/boards.json')
if os.path.exists(_bj9):
    for _n,_b in json.load(open(_bj9)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj10=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../11-fine-sessione/sorgenti/boards.json')
if os.path.exists(_bj10):
    for _n,_b in json.load(open(_bj10)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj11=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../12-collegamento-permessi/sorgenti/boards.json')
if os.path.exists(_bj11):
    for _n,_b in json.load(open(_bj11)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj12=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../13-camera-in-ripresa/sorgenti/boards.json')
if os.path.exists(_bj12):
    for _n,_b in json.load(open(_bj12)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj13=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../14-invio-file-camera/sorgenti/boards.json')
if os.path.exists(_bj13):
    for _n,_b in json.load(open(_bj13)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj14=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../15-le-mie-sessioni/sorgenti/boards.json')
if os.path.exists(_bj14):
    for _n,_b in json.load(open(_bj14)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
_bj15=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../16-impostazioni/sorgenti/boards.json')
if os.path.exists(_bj15):
    for _n,_b in json.load(open(_bj15)).items():
        cj['boards'][_n]=_b; cj['order'].append(_n)
json.dump(cj,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
