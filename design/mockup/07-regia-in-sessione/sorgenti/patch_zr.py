# Ghiera dello zoom «a ghiera d'obiettivo»: fascia di vetro orizzontale con zigrinatura che scorre sotto un indice centrale.
import re,os
HERE=os.path.dirname(os.path.abspath(__file__))
HTML='<div class="zr" role="slider" tabindex="0" aria-label="Zoom di tutte le camere" aria-valuemin="1" aria-valuemax="5" aria-valuenow="{{zv}}" aria-valuetext="{{zoomT}}" style="--zv:{{zv}}"><span class="zrb" aria-hidden="true"></span><span class="zrn" aria-hidden="true"><i style="--n:1">1</i><i style="--n:2">2</i><i style="--n:3">3</i><i style="--n:4">4</i><i style="--n:5">5</i></span><b class="zrw">{{zoomT}}</b></div>'
CSS='''.zr{width:168px;height:52px;position:relative;border-radius:16px;cursor:ew-resize;touch-action:none;flex:none;user-select:none;-webkit-user-select:none;overflow:hidden;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,.10) 42%,rgba(0,0,0,.14));border:1px solid var(--ln2);box-shadow:inset 0 1px 0 var(--hi),inset 0 -2px 4px var(--ln),0 4px 14px var(--sh);-webkit-backdrop-filter:blur(14px) saturate(160%);backdrop-filter:blur(14px) saturate(160%)}
.zr .zrb{position:absolute;inset:0;background:repeating-linear-gradient(90deg,var(--ln3) 0 2px,transparent 2px 8px);background-position-x:calc(50% - var(--zv,1) * 44px);-webkit-mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent);mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent);opacity:.8}
.zr .zrn{position:absolute;inset:0;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,transparent,#000 24%,#000 76%,transparent);mask-image:linear-gradient(90deg,transparent,#000 24%,#000 76%,transparent)}.zr .zrn i{position:absolute;top:5px;left:calc(50% + (var(--n) - var(--zv,1)) * 44px);transform:translateX(-50%);font:700 12px Jost,sans-serif;font-style:normal;color:var(--mu)}
.zr .zrw{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);min-width:62px;height:34px;border-radius:12px;display:flex;align-items:center;justify-content:center;font:700 17px Jost,sans-serif;background:var(--bg);border:1px solid var(--ln3);box-shadow:0 2px 8px var(--sh),inset 0 1px 0 var(--hi)}'''
JS='''zrInit() { if (this.__zr) return; this.__zr = 1; const PX = 44;
const set = (v, fin) => { v = Math.round(Math.max(1, Math.min(5, v)) * 2) / 2; if (v !== this.state.zoom) this.setState({ zoom: v }); if (fin && window.CIAK) window.CIAK.post({ ciak: 'azione', action: 'zoom-tutte', payload: { valore: v } }); };
let drag = null;
document.addEventListener('pointerdown', (e) => { const z = e.target.closest && e.target.closest('.zr'); if (!z) return; drag = { z, x: e.clientX, v: this.state.zoom }; try { z.setPointerCapture(e.pointerId); } catch (x) {} e.preventDefault(); });
document.addEventListener('pointermove', (e) => { if (drag) set(drag.v - (e.clientX - drag.x) / PX, false); });
const end = () => { if (!drag) return; drag = null; set(this.state.zoom, true); };
document.addEventListener('pointerup', end); document.addEventListener('pointercancel', end);
document.addEventListener('wheel', (e) => { const z = e.target.closest && e.target.closest('.zr'); if (!z) return; e.preventDefault(); set(this.state.zoom + (e.deltaY + e.deltaX < 0 ? 0.5 : -0.5), false); clearTimeout(this.__zt); this.__zt = setTimeout(() => set(this.state.zoom, true), 300); }, { passive: false });
document.addEventListener('keydown', (e) => { const z = e.target.closest && e.target.closest('.zr'); if (!z) return; const k = { ArrowUp: 0.5, ArrowRight: 0.5, ArrowDown: -0.5, ArrowLeft: -0.5 }[e.key]; if (!k) return; e.preventDefault(); set(this.state.zoom + k, true); }); }
'''
def fix(s):
    s=re.sub(r'<div class="zr" role="slider".*?<b>\{\{zoomT\}\}</b></div>',lambda m:HTML,s,count=1,flags=re.S); assert 'zrb' in s
    s=re.sub(r'\.zr\{width:64px.*?\n\.zr \.zt\{[^\n]*\n',lambda m:CSS+'\n',s,count=1,flags=re.S) if '.zr{width:64px' in s else s
    a=s.index('zrInit() {'); b=s.index('renderVals() {',a); s=s[:a]+JS+s[b:]
    return s
for p in (os.path.join(HERE,'gen_regia.py'),os.path.join(HERE,'barra.py'),os.path.join(HERE,'../../ui-sorgenti/gen_regia_ui.py')):
    s=open(p).read()
    if p.endswith('barra.py'):
        s=s.replace("BARRA_ZR=r'''","BARRA_ZR=r'''",1)
        # barra.py: html, css e js in costanti diverse
        s=re.sub(r'<div class="zr" role="slider".*?<b>\{\{zoomT\}\}</b></div>',lambda m:HTML,s,count=1,flags=re.S)
        s=re.sub(r'\.zr\{width:64px.*?\n\.zr \.zt\{[^\n]*\n',lambda m:CSS+'\n',s,count=1,flags=re.S)
        a=s.index("BARRA_ZR=r'''")+len("BARRA_ZR=r'''"); b=s.index("'''",a); s=s[:a]+JS+s[b:]
    else:
        s=fix(s)
    open(p,'w').write(s)
