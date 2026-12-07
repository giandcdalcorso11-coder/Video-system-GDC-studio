# Scheda "Logo · tinte unite e caricamenti": logo in tinta unica + monogramma (solo le lineette) per le transizioni dell'app.
# Uscita: ../../01-home/sorgenti/project/Logo-Varianti.dc.html (stesso artifact della Home).
from gen_logo import logo, CSS as LOGO_CSS
OUT='../../01-home/sorgenti/project/Logo-Varianti.dc.html'
def mono(kind):
    """Monogramma: le due lineette. kind = l1 batte, l2 scorrono, l3 si allungano e battono, l4 avanzamento."""
    if kind=='l2':
        return '<svg class="mg l2" viewBox="0 0 120 120" role="img" aria-label="Caricamento: lineette che scorrono"><rect class="sk" x="14" y="46" width="50" height="14" rx="3" fill="var(--st)"/><rect class="bs" x="56" y="70" width="50" height="14" rx="3" fill="var(--fg)"/></svg>'
    return f'<svg class="mg {kind}" viewBox="0 0 120 120" role="img" aria-label="Caricamento: lineette del ciak"><rect class="bs" x="14" y="70" width="92" height="14" rx="3" fill="var(--fg)"/><rect class="sk" x="14" y="46" width="92" height="14" rx="3" fill="var(--st)"/></svg>'
def still(sz=120):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 120 120" role="img" aria-label="Monogramma"><rect x="14" y="70" width="92" height="14" rx="3" fill="var(--fg)"/><rect x="14" y="46" width="92" height="14" rx="3" fill="var(--st)"/></svg>'
CSS=LOGO_CSS+'''
.lb{height:auto;min-height:1560px}
.sec{display:flex;flex-direction:column;gap:14px}
.sec h2{margin:0;font:600 22px Jost,sans-serif}.sec p.n{margin:0;font-size:17px;opacity:.7;max-width:980px}
.g6{display:grid;grid-template-columns:repeat(6,1fr);gap:16px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.tl{border-radius:22px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;height:170px;border:1px solid rgba(245,240,232,.12)}
.tl small{position:absolute;left:14px;bottom:10px;font:500 12px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.7}
.tl .lg{width:170px}.g4 .lg{width:230px}.row4 .tl{height:190px}
.ld{--fg:#F5F0E8;--st:#8DB4E8;background:#1C1713;color:#F5F0E8}
.cp{--fg:#1C1713;--st:#2B5F9E;background:#F5F0E8;color:#1C1713}
.az{--fg:#F5F0E8;--st:#F5F0E8;background:#2B5F9E;color:#F5F0E8}
.vd{--fg:#F5F0E8;--st:#F5F0E8;background:#4A7C59;color:#F5F0E8}
.gl{--fg:#1C1713;--st:#1C1713;background:#E8C547;color:#1C1713}
.sb{--fg:#C8A96E;--st:#C8A96E;background:#1C1713;color:#C8A96E}
.nn{--fg:#1C1713;--st:#1C1713;background:#F5F0E8;color:#1C1713}
.bu{--fg:#2B5F9E;--st:#2B5F9E;background:#F5F0E8;color:#2B5F9E}
.nb{--fg:#F5F0E8;--st:#F5F0E8;background:#1C1713;color:#F5F0E8}
.lb .ld .lg,.lb .cp .lg{}
.mg{width:120px;height:120px;display:block;overflow:visible}
.mg .sk,.mg .bs{transform-box:fill-box}.mg .sk{transform-origin:0 50%}.mg .bs{transform-origin:0 50%}
.l1 .sk{animation:k1 1.8s cubic-bezier(.5,0,.2,1) infinite}.l1 .bs{animation:k1b 1.8s ease-out infinite}
@keyframes k1{0%{transform:rotate(0)}22%,58%{transform:rotate(-26deg)}66%,100%{transform:rotate(0)}}
@keyframes k1b{0%,64%{transform:translateY(0)}67%{transform:translateY(2.5px)}74%,100%{transform:translateY(0)}}
.l2 .sk{animation:k2a 1.4s ease-in-out infinite alternate}.l2 .bs{animation:k2b 1.4s ease-in-out infinite alternate}
@keyframes k2a{from{transform:translateX(0)}to{transform:translateX(42px)}}
@keyframes k2b{from{transform:translateX(0)}to{transform:translateX(-42px)}}
.l3 .sk{animation:k3s 2.8s cubic-bezier(.5,0,.2,1) infinite}.l3 .bs{animation:k3b 2.8s cubic-bezier(.5,0,.2,1) infinite}
@keyframes k3s{0%{opacity:0;transform:rotate(0) scaleX(.25)}8%{opacity:1;transform:rotate(0) scaleX(.25)}30%{transform:rotate(0) scaleX(1)}44%,52%{transform:rotate(-24deg) scaleX(1)}58%,86%{opacity:1;transform:rotate(0) scaleX(1)}100%{opacity:0;transform:rotate(0) scaleX(1)}}
@keyframes k3b{0%{opacity:0;transform:scaleX(.25)}8%{opacity:1;transform:scaleX(.25)}30%{transform:scaleX(1)}86%{opacity:1;transform:scaleX(1)}100%{opacity:0;transform:scaleX(1)}}
.l4 .sk{animation:k4 3s ease-in-out infinite}.l4 .bs{animation:k4b 3s ease-out infinite}
@keyframes k4{0%{transform:rotate(-26deg)}88%,100%{transform:rotate(0)}}
@keyframes k4b{0%,88%{transform:translateY(0);opacity:1}91%{transform:translateY(2.5px);opacity:.7}96%,100%{transform:translateY(0);opacity:1}}
@media (prefers-reduced-motion:reduce){.mg *{animation:none!important}}
'''
def tile(cls,inner,label): return f'<div class="tl {cls}">{inner}<small>{label}</small></div>'
st=lambda fg,stk: logo('st',fg,stk)
tinte=''.join([
 tile('nn',logo('st','var(--fg)','var(--st)'),'Nero su carta'),
 tile('nb',logo('st','var(--fg)','var(--st)'),'Carta su nero'),
 tile('az',logo('st','var(--fg)','var(--st)'),'Carta su blu Athlete'),
 tile('vd',logo('st','var(--fg)','var(--st)'),'Carta su verde Maker'),
 tile('gl',logo('st','var(--fg)','var(--st)'),'Nero su giallo'),
 tile('bu',logo('st','var(--fg)','var(--st)'),'Blu su carta'),
])
due=''.join([
 tile('ld',logo('st'),'Due toni su scuro'),
 tile('cp',logo('st'),'Due toni su carta'),
 tile('sb',logo('st','var(--fg)','var(--st)'),'Sabbia su nero'),
 tile('nb',logo('st','var(--fg)','var(--st)'),'Carta su nero'),
])
LOAD=[('l1','Batte','La bacchetta si alza e batte, a ritmo di ciak. Per attese brevi (apertura di una pagina).'),
('l2','Scorrono','Le due lineette scorrono in senso opposto. Per attese di durata incerta.'),
('l3','Si allungano e battono','Come nell\'introduzione del logo: le lineette si allungano, la bacchetta batte. Per l\'avvio dell\'app.'),
('l4','Avanzamento','La bacchetta si chiude piano: quando batte, l\'operazione è finita. Per invio file e trasferimenti.')]
rows=''
for k,n,d in LOAD:
    rows+=f'<div class="sec"><h2>{n}</h2><p class="n">{d}</p><div class="g4 row4">'+tile('ld',mono(k),'Due toni su scuro')+tile('cp',mono(k),'Due toni su carta')+tile('az',mono(k),'Tinta unica su blu')+tile('vd',mono(k),'Tinta unica su verde')+'</div></div>'
icone=''.join(tile(c,still(96),l) for c,l in [('ld','Due toni · scuro'),('cp','Due toni · carta'),('az','Tinta unica · blu'),('gl','Tinta unica · giallo'),('nb','Tinta unica · nero'),('bu','Tinta unica · carta')])
html=f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>Logo · tinte unite e caricamenti</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</helmet>
<div class="lb">
<div><h1>Logo Ciak Stuff · tinte unite e caricamenti</h1><p>Il logo in tinta unica sui colori del marchio, il monogramma (le sole lineette) e quattro movimenti per le transizioni di caricamento dell'app. Il disegno definitivo resta tuo.</p></div>
<div class="sec"><h2>Logo in tinta unica</h2><div class="g6">{tinte}</div></div>
<div class="sec"><h2>Logo a due toni</h2><div class="g4">{due}</div></div>
<div class="sec"><h2>Monogramma</h2><p class="n">Le due lineette sono anche l'icona dell'app, il segnaposto e il caricamento.</p><div class="g6">{icone}</div></div>
{rows}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":2200}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
open(OUT,'w').write(html)
