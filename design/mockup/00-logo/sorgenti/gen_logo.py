# Genera la scheda "Logo · prove di movimento" (prova, NON il logo definitivo: il disegno è di Gianluca).
# Uscita: ../../01-home/sorgenti/project/Logo-Prove.dc.html (stesso artifact della Home).
OUT='../../01-home/sorgenti/project/Logo-Prove.dc.html'
def logo(cls='', fg='var(--fg)', stick='var(--st)'):
    # Stati finali = stile di base; l'animazione li raggiunge (così senza animazioni si vede il logo finito).
    return f'''<svg class="lg {cls}" viewBox="0 0 1000 640" role="img" aria-label="Ciak Stuff">
<text class="tg" x="100" y="292" font-size="290" textLength="610" lengthAdjust="spacingAndGlyphs" fill="{fg}">GDC</text>
<g class="t1"><text x="100" y="292" font-size="290" textLength="800" lengthAdjust="spacingAndGlyphs" fill="{fg}">CIAK</text></g>
<rect class="b2" x="100" y="358" width="800" height="30" rx="6" fill="{fg}"/>
<rect class="b1" x="100" y="318" width="800" height="30" rx="6" fill="{stick}"/>
<text class="t2" x="100" y="580" font-size="232" textLength="800" lengthAdjust="spacing" fill="{fg}">STUFF</text>
</svg>'''
def icon(sz,fg='var(--fg)',stick='var(--st)'):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 32 32" role="img" aria-label="Icona Ciak"><rect x="3" y="19" width="26" height="5" rx="1.2" fill="{fg}"/><rect x="3" y="11" width="26" height="5" rx="1.2" fill="{stick}" transform="rotate(-15 3 16)"/></svg>'
CSS='''
body{margin:0}
.lb{width:1440px;height:1120px;box-sizing:border-box;padding:48px 40px;display:flex;flex-direction:column;gap:28px;background:#14110E;color:#F5F0E8;font-family:"Times New Roman",Times,serif}
.lb h1{margin:0;font:600 30px Jost,sans-serif}.lb p{margin:4px 0 0;font-size:19px;opacity:.72;max-width:900px}
.pn{border-radius:28px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.pn small{position:absolute;left:20px;bottom:14px;font:500 14px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.65}
.dk{--fg:#F5F0E8;--st:#8DB4E8;background:#1C1713;border:1px solid rgba(245,240,232,.14)}
.ca{--fg:#1C1713;--st:#2B5F9E;background:#F5F0E8;color:#1C1713}
.bl{--fg:#F5F0E8;--st:#1C1713;background:#2B5F9E;color:#F5F0E8}
.lg{display:block;width:100%;height:auto;overflow:visible}
.big .lg{width:620px}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.row .pn{height:300px}.row .lg{width:340px}
.ics{display:flex;gap:36px;align-items:flex-end}
.lg text{font-family:Jost,Helvetica,Arial,sans-serif;font-weight:800}
.lg .b1{transform-box:fill-box;transform-origin:0 50%}.lg .b2{transform-box:fill-box;transform-origin:0 50%}
.lg .tg{opacity:0}
.lg:not(.st) .b1{animation:stk 10s cubic-bezier(.5,0,.2,1) infinite}
.lg:not(.st) .b2{animation:bas 10s cubic-bezier(.3,0,.2,1) infinite}
.lg:not(.st) .t1{animation:cia 10s ease-out infinite}
.lg:not(.st) .t2{animation:stu 10s ease-out infinite}
.lg:not(.st) .tg{animation:gdc 10s ease-in-out infinite}
@keyframes bas{0%{opacity:0;transform:translateX(70%)}10%{opacity:1;transform:none}93%{opacity:1}100%{opacity:0}}
@keyframes stk{0%{opacity:0;transform:translateX(-70%)}10%{opacity:1;transform:none}40%{transform:none}52%,58%{transform:rotate(-26deg)}62%{transform:none}93%{opacity:1;transform:none}100%{opacity:0}}
@keyframes gdc{0%,6%{opacity:0;transform:translateY(18px)}14%,32%{opacity:1;transform:none}40%,100%{opacity:0;transform:translateY(-18px)}}
@keyframes stu{0%,6%{opacity:0;transform:translateY(22px)}14%{opacity:1;transform:none}93%{opacity:1}100%{opacity:0}}
@keyframes cia{0%,59%{opacity:0;clip-path:inset(100% 0 0 0)}60%{opacity:1;clip-path:inset(100% 0 0 0)}68%{opacity:1;clip-path:inset(0 0 0 0)}93%{opacity:1;clip-path:inset(0 0 0 0)}100%{opacity:0;clip-path:inset(0 0 0 0)}}
@media (prefers-reduced-motion:reduce){.lg:not(.st) .b1,.lg:not(.st) .b2,.lg:not(.st) .t1,.lg:not(.st) .t2,.lg:not(.st) .tg{animation:none}}
'''
html=f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>Logo · prove di movimento</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</helmet>
<div class="lb">
<div><h1>Logo Ciak Stuff · prova di movimento</h1><p>Ridisegno approssimato dal tuo schizzo, solo per vedere il movimento. Parte dal logo GDC Stuff: le due barre arrivano dai lati, GDC sparisce, la barra alta si alza con il perno a sinistra e batte. Nel colpo si rivela CIAK. Il disegno definitivo resta il tuo.</p></div>
<div class="pn dk big" style="height:560px">{logo()}<small>Su scuro · ciclo di 10 secondi</small></div>
<div class="row">
<div class="pn ca">{logo()}<small>Su carta · animato</small></div>
<div class="pn bl">{logo('st','var(--fg)','var(--st)')}<small>Su blu Athlete · fermo</small></div>
<div class="pn dk"><div class="ics">{icon(128)}{icon(64)}{icon(32)}{icon(16)}</div><small>Icona: solo le due barre</small></div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1120}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
open(OUT,'w').write(html)
