# Scheda "Logo · tinte unite e caricamenti": logo in tinta unica + monogramma (solo le lineette) per le transizioni dell'app.
# Uscita: ../../01-home/sorgenti/project/Logo-Varianti.dc.html (stesso artifact della Home).
from gen_logo import logo, CSS as LOGO_CSS
OUT='../../01-home/sorgenti/project/Logo-Varianti.dc.html'
def mono(kind,rm=False):
    """Monogramma: le due lineette. kind = l1 batte, l2 scorrono, l3 si allungano e battono, l4 avanzamento."""
    if kind=='l2':
        return '<svg class="mg l2" viewBox="0 0 120 120" role="img" aria-label="Caricamento: lineette che scorrono"><rect class="sk" x="14" y="46" width="50" height="14" rx="3" fill="var(--st)"/><rect class="bs" x="56" y="70" width="50" height="14" rx="3" fill="var(--fg)"/></svg>'
    rc=' rm' if rm else ''
    return f'<svg class="mg {kind}{rc}" viewBox="0 0 120 120" role="img" aria-label="Caricamento: lineette del ciak"><rect class="bs" x="14" y="70" width="92" height="14" rx="3" fill="var(--fg)"/><rect class="sk" x="14" y="46" width="92" height="14" rx="3" fill="var(--st)"/></svg>'
def still(sz=120,rx=3,p=None):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 120 120" role="img" aria-label="Monogramma"><rect x="14" y="70" width="92" height="14" rx="{rx}" fill="var(--fg)"/><rect x="14" y="46" width="92" height="14" rx="{rx}" fill="var(--st)"/></svg>'
CSS=LOGO_CSS+'''
.lb{height:auto;min-height:3200px}
.sec{display:flex;flex-direction:column;gap:14px}
.sec h2{margin:0;font:600 22px Jost,sans-serif}.sec p.n{margin:0;font-size:17px;opacity:.7;max-width:980px}
.g6{display:grid;grid-template-columns:repeat(6,1fr);gap:16px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.tl{border-radius:22px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;height:170px;border:1px solid rgba(245,240,232,.12)}
.tl small{position:absolute;left:14px;bottom:10px;font:500 12px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.7}
.tl .lg{width:170px}.g4 .lg{width:230px}.g4.sm .lg{width:250px}.g4.sm .tl{height:200px}.row4 .tl{height:190px}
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
@property --p{syntax:'<integer>';inherits:true;initial-value:0}
@property --rot{syntax:'<angle>';inherits:true;initial-value:0deg}
.pr{animation:k5p 3.6s cubic-bezier(.4,0,.2,1) infinite,k5r 3.6s linear infinite}
@keyframes k5p{0%{--p:0}78%,100%{--p:100}}
@keyframes k5r{0%,80%{--rot:0deg}86%{--rot:-26deg}92%,100%{--rot:0deg}}
.l5 .sk,.l5 .bs{transform:rotate(0) scaleX(calc(var(--p) / 100))}.l5 .sk{transform:rotate(var(--rot)) scaleX(calc(var(--p) / 100))}
.pst{animation:none!important}.pst .l5 .sk{transform:rotate(0) scaleX(calc(var(--p) / 100))}
.pc::after{counter-reset:n var(--p);content:counter(n) '%';font:600 15px Jost,sans-serif;font-variant-numeric:tabular-nums}
.pc{position:absolute;right:14px;bottom:10px;opacity:.9}
.rm rect{rx:7px}
.lg.rd1 .rg{filter:url(#rnd1)}
@media (prefers-reduced-motion:reduce){.mg *,.pr{animation:none!important}}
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
LOAD=[('l3','Si allungano e battono · caricamento delle pagine','Come nell\'introduzione del logo: le lineette si allungano, la bacchetta batte. Per l\'apertura dell\'app e delle pagine, quando non si sa quanto manca.'),
('l5','Barra di caricamento · download e invii','Le due lineette si allungano con la percentuale e la bacchetta batte a 100%. Per il download dei video e l\'invio dei file (la lunghezza segue il progresso reale).')]
rows=''
for k,n,d in LOAD:
    t=''
    for cls,lab,rm in [('ld','Due toni su scuro',False),('cp','Due toni su carta',False),('az','Tinta unica su blu · smussato',True),('vd','Tinta unica su verde · smussato',True)]:
        pc='<span class="pc"></span>' if k=='l5' else ''
        t+=tile(cls+(' pr' if k=='l5' else ''),mono(k,rm)+pc,lab)
    rows+=f'<div class="sec"><h2>{n}</h2><p class="n">{d}</p><div class="g4 row4">{t}</div></div>'
# stati fermi della barra di caricamento
stati=''.join(f'<div class="tl ld pst" style="--p:{p};--rot:0deg">{mono("l5")}<span class="pc"></span><small>{p}%</small></div>' for p in (0,25,50,75,100))
rows+=f'<div class="sec"><h2>Barra di caricamento · stati</h2><p class="n">Da 0 a 100%. In app basta impostare la lunghezza: scala orizzontale da 0 a 1, con la bacchetta ferma finché non arriva a 100%.</p><div class="g6" style="grid-template-columns:repeat(5,1fr)">{stati}</div></div>'
# angoli smussati
vivi=[('Vivi','')]+[('Lievi','rd1'),('Medi','rd2'),('Forti','rd3')]
sm=''.join(tile('ld',logo('st '+c),f'Angoli {n.lower()} · scuro') for n,c in vivi)+''.join(tile('cp',logo('st '+c),f'Angoli {n.lower()} · carta') for n,c in vivi)
smussati=f'<div class="sec"><h2>Angoli smussati</h2><p class="n">Prova su tutto il logo, lettere e lineette comprese. Tre livelli, dal più lieve al più marcato.</p><div class="g4 sm">{sm}</div></div>'
icone=''.join(tile(c,still(96,rx),l) for c,l,rx in [('ld','Due toni · scuro',3),('cp','Due toni · carta',3),('az','Tinta unica · blu',3),('ld','Smussato · scuro',7),('cp','Smussato · carta',7),('az','Smussato · blu',7)])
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
<div><h1>Logo Ciak Stuff · tinte unite e caricamenti</h1><p>Il logo in tinta unica sui colori del marchio, il monogramma (le sole lineette) e due movimenti per le transizioni di caricamento dell'app. Il disegno definitivo resta tuo.</p></div>
<div class="sec"><h2>Logo in tinta unica</h2><div class="g6">{tinte}</div></div>
<div class="sec"><h2>Logo a due toni</h2><div class="g4">{due}</div></div>
{smussati}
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
