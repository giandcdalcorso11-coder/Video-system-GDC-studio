# Genera la scheda "Logo · prove di movimento" (prova, NON il logo definitivo: il disegno è di Gianluca).
import os
# Uscita: ../../01-home/sorgenti/project/Logo-Prove.dc.html (stesso artifact della Home).
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../01-home/sorgenti/project/Logo-Prove.dc.html')
import os
GDC_PATHS='<path d="M141.92,331.53h45.01v44.28c-3.67,1.02-7.34,2.03-11.54,2.61c-4.76,0.65-10.2,0.74-15.19,0.72c-4.8-0.01-9.18-0.12-14.1-0.79c-5.48-0.75-11.64-2.21-17-4.34c-5.04-2-9.37-4.59-13.45-7.74c-4.06-3.13-7.87-6.81-10.92-10.85c-2.96-3.92-5.21-8.18-6.94-12.73c-1.77-4.65-3-9.62-3.69-14.68c-0.69-5.09-0.84-10.28-0.65-15.26c0.19-4.84,0.69-9.49,1.88-14.25c1.22-4.87,3.15-9.86,5.35-14.03c1.96-3.72,4.13-6.78,6.73-9.84c2.72-3.2,5.9-6.38,9.48-8.97c3.57-2.59,7.54-4.58,11.43-6.22c3.75-1.58,7.44-2.84,11.5-3.84c4.47-1.1,9.4-1.89,14.47-2.32c5.28-0.44,10.71-0.48,15.91-0.29c4.95,0.18,9.69,0.57,14.39,1.01c4.62,0.43,9.2,0.91,13.82,1.66c4.65,0.75,9.33,1.78,13.89,2.75c4.4,0.94,8.69,1.82,12.97,2.7v-35.44c-2.26-0.71-4.52-1.41-7.71-2.18c-4.85-1.17-11.84-2.47-18.19-3.4c-6.15-0.9-11.68-1.45-17.27-1.82c-5.46-0.36-10.98-0.55-16.54-0.61c-5.59-0.06-11.22,0.01-16.67,0.31c-5.3,0.29-10.42,0.79-15.69,1.64c-5.45,0.88-11.08,2.12-16.48,3.59c-5.13,1.39-10.07,2.98-14.41,4.81c-4.05,1.7-7.59,3.59-11.74,6.02c-4.78,2.8-10.37,6.31-14.66,9.67c-3.62,2.83-6.32,5.56-9.06,8.58c-2.89,3.17-5.83,6.65-8.58,10.83c-3.08,4.68-5.92,10.23-8.09,15.33c-1.93,4.53-3.32,8.71-4.44,12.96c-1.04,3.95-1.85,7.96-2.31,11.62c-0.41,3.3-0.53,6.32-0.61,9.61c-0.08,3.42-0.1,7.13,0.06,10.4c0.14,2.93,0.43,5.51,0.79,8.33c0.39,3.05,0.86,6.4,1.58,9.67c0.74,3.33,1.74,6.6,2.86,9.73c1.08,3.03,2.28,5.93,3.59,8.76c1.28,2.76,2.68,5.46,4.26,7.97c1.56,2.48,3.3,4.79,5.11,7.18c1.87,2.47,3.82,5.02,5.9,7.3c2,2.19,4.11,4.13,6.26,6.02c2.17,1.9,4.39,3.76,6.87,5.53c2.81,2.01,5.96,3.93,9.67,5.9c4.37,2.32,9.52,4.7,14.29,6.51c4.48,1.7,8.64,2.89,13.26,3.95c4.87,1.12,10.25,2.11,15.14,2.74c4.47,0.57,8.53,0.84,12.77,1.09c4.34,0.26,8.88,0.49,13.38,0.49c4.58,0,9.14-0.24,13.87-0.49c4.91-0.25,10.01-0.51,14.9-0.97c4.59-0.44,8.99-1.06,13.08-1.64c3.79-0.54,7.31-1.04,11.19-1.77c3.74-0.7,7.82-1.62,10.34-2.13c1.42-0.29,2.34-0.45,3.27-0.6V297.35h-83.33V331.53z"/><path d="M371.13,314.9c-0.07-4.76-0.29-9.13-0.87-13.53c-0.57-4.33-1.48-8.7-2.68-12.87c-1.24-4.31-2.78-8.41-5.39-12.92c-3.19-5.5-7.98-11.6-13.4-16.06c-5.09-4.18-10.74-6.92-16.06-9c-4.73-1.85-9.2-3.17-13.91-4.19c-4.99-1.08-10.24-1.83-16.16-2.15c-6.36-0.34-13.49-0.2-18.82,0.2c-3.83,0.29-6.74,0.72-9.64,1.14v144.51c1.58,0.49,3.01,0.64,5.18,0.81c3.71,0.3,9.58,0.68,15.28,0.76c6.12,0.09,12.03-0.15,17.58-0.94c5.22-0.74,10.1-1.95,15.14-3.7c5.25-1.83,10.67-4.24,15.31-7.23c4.36-2.81,8.05-6.12,11.35-9.72c3.2-3.49,6.05-7.24,8.34-11.27c2.28-3.99,4.01-8.25,5.33-12.73c1.38-4.68,2.31-9.6,2.84-14.79C371.1,325.84,371.21,320.13,371.13,314.9z"/><path d="M419.61,283.58c-0.3-1.87-0.67-3.3-1.45-5.42c-1.16-3.18-3.24-7.91-5.21-11.5c-1.75-3.2-3.4-5.49-5.61-8.28c-2.41-3.05-5.47-6.69-7.7-9.19c-1.64-1.83-2.83-3.05-4.63-4.54c3.01-2.17,6.02-4.35,9.1-6.44c3.23-2.2,6.54-4.31,10.54-6.34c4.64-2.36,10.19-4.61,15.34-6.34c4.78-1.61,9.21-2.77,13.81-3.78c4.59-1.01,9.34-1.89,14.01-2.56c5.07-0.73,10.04-1.21,16.67-1.33c8.51-0.15,19.76,0.32,27.52,0.92c5.33,0.42,9.01,0.9,12.89,1.64c3.57,0.68,7.32,1.58,10.74,2.45c3.11,0.8,5.95,1.57,8.8,2.35l-8.84,33.77c-3.24-0.98-6.16-1.89-9.43-2.65c-3.58-0.84-7.57-1.52-11.57-2.11c-4.08-0.6-8.17-1.11-12.21-1.38c-3.91-0.26-7.77-0.28-11.49-0.23c-3.58,0.05-7.02,0.18-10.63,0.51c-3.73,0.34-7.65,0.9-11.21,1.74c-3.31,0.78-6.32,1.8-9.33,2.97c-3,1.16-5.99,2.45-8.82,4.05c-2.79,1.57-5.44,3.45-7.74,5.35c-2.12,1.75-3.95,3.54-5.74,5.52c-1.77,1.96-3.5,4.11-4.89,6.05C421.35,280.45,420.41,281.96,419.61,283.58z"/><path d="M529.09,373.73c-3.89,1.18-9.52,2.99-14.35,4.08c-4.34,0.97-8.04,1.37-11.86,1.77c-3.72,0.39-7.55,0.78-11.31,1.04c-3.68,0.25-7.3,0.36-10.89,0.37c-3.55,0-7.08-0.1-10.64-0.42c-3.57-0.32-7.18-0.86-10.58-1.58c-3.24-0.69-6.28-1.55-9.31-2.74c-3.02-1.19-6.02-2.7-8.76-4.14c-2.53-1.33-4.84-2.59-7.06-4.26c-2.29-1.71-4.48-3.85-6.51-5.84c-1.96-1.92-3.76-3.72-5.35-6.14c-1.63-2.49-3.04-5.65-4.01-7.6c-0.34,2.13-1.02,4.71-2.13,7.6c-1.4,3.66-3.47,7.82-5.35,11.44c-1.73,3.32-3.31,6.19-5.35,9.19c-2.11,3.08-4.71,6.3-7.06,8.82c-1.92,2.07-3.67,3.68-5.53,5.23c2.87,2.55,6.8,5.18,10.28,7.42c3.27,2.11,6.14,3.88,9.67,5.59c4.12,2,9.12,3.93,14.17,5.54c5.12,1.63,10.29,2.93,15.08,3.95c4.42,0.94,8.53,1.63,13.08,2.13c5.32,0.58,11.24,0.89,18.13,0.97c8.07,0.09,17.46-0.13,24.88-0.73c5.64-0.46,10.14-1.14,14.29-1.89c3.79-0.68,7.29-1.42,11.74-2.56c5.04-1.29,11.3-3.09,14.9-4.08L529.09,373.73z"/>'
STUFF_PATHS='<rect x="185.6" y="435.3" width="214.7" height="31" fill="none" stroke="none"/><path d="M209.13,450.89c0.55,0.47,1.1,0.94,1.57,1.52c0.51,0.63,0.94,1.38,1.14,2.25c0.23,0.98,0.19,2.11,0.07,3.18c-0.11,1.07-0.3,2.08-0.82,3.04c-0.59,1.07-1.61,2.07-2.72,2.86c-1.15,0.83-2.4,1.43-3.86,1.86c-1.54,0.45-3.31,0.69-4.65,0.86c-1.05,0.13-1.83,0.22-2.93,0.18c-1.5-0.05-3.62-0.33-5.4-0.68c-1.5-0.3-2.75-0.65-3.75-0.97c-0.72-0.23-1.31-0.44-1.89-0.64v-7.15c1.05,0.55,2.1,1.1,3.15,1.57c1.02,0.46,2.03,0.84,3.15,1.14c1.21,0.33,2.55,0.57,3.93,0.68c1.38,0.11,2.8,0.08,3.93-0.25c0.92-0.27,1.64-0.73,2.18-1.39c0.49-0.6,0.84-1.37,0.71-2c-0.12-0.6-0.67-1.09-1.22-1.5c-0.59-0.44-1.17-0.8-1.93-1.11c-1.01-0.41-2.33-0.75-3.75-1.11c-1.48-0.37-3.08-0.77-4.08-1.22c-0.73-0.33-1.14-0.68-1.97-1.13c-0.74-0.52-1.48-1.05-2.18-1.66c-0.71-0.62-1.37-1.33-1.75-2.18c-0.38-0.86-0.47-1.85-0.39-2.82c0.07-0.97,0.31-1.92,0.68-2.79c0.36-0.84,0.85-1.6,1.43-2.25c0.6-0.67,1.3-1.22,2.22-1.72c1.14-0.61,2.61-1.12,4.04-1.47c1.47-0.36,2.89-0.54,4.5-0.64c1.76-0.11,3.74-0.11,5.4,0.07c1.35,0.15,2.47,0.42,3.5,0.75c0.9,0.29,1.72,0.61,2.55,0.94v6.43c-0.58-0.35-1.17-0.7-1.8-1.08c-0.81-0.49-1.69-1.02-3.18-1.32c-2.21-0.45-5.76-0.4-7.51,0.04c-0.88,0.22-1.3,0.53-1.68,0.89c-0.31,0.3-0.59,0.64-0.71,1.11c-0.15,0.56-0.08,1.31,0.21,1.82c0.28,0.5,0.78,0.79,1.39,1.04c0.82,0.33,1.85,0.61,2.93,0.93c1.25,0.38,2.57,0.82,3.93,1.25c1.34,0.42,2.72,0.84,3.72,1.36C208.06,449.98,208.6,450.44,209.13,450.89z"/><polygon class="lt1" points="239.23,442.01 239.23,465.99 243.88,465.99 248.53,465.99 248.53,442.01 258.74,442.01 258.74,435.87 243.88,435.87 229.02,435.87 229.02,442.01"/><path class="lt2" d="M294.14,466.4c-0.43,0-0.87-0.01-1.49-0.04c-0.99-0.04-2.45-0.14-3.79-0.32c-1.34-0.18-2.55-0.45-3.72-0.93c-1.12-0.46-2.2-1.1-3.07-1.79c-0.77-0.6-1.37-1.23-1.97-1.93c-0.62-0.73-1.24-1.53-1.64-2.47c-0.41-0.95-0.59-2.03-0.73-2.92v-20.14h9.38v19.36c0.06,0.72,0.14,1.43,0.36,2.06c0.21,0.6,0.55,1.13,1,1.57c0.46,0.46,1.03,0.82,1.64,1.07c0.62,0.25,1.28,0.38,1.97,0.43c0.69,0.05,1.42,0.01,2.06,0.04c0.64-0.02,1.37,0.01,2.06-0.04c0.69-0.05,1.35-0.18,1.97-0.43c0.61-0.25,1.18-0.62,1.64-1.07c0.45-0.45,0.79-0.98,1-1.57c0.22-0.63,0.31-1.34,0.36-2.06v-19.36h9.38v20.14c-0.14,0.89-0.33,1.97-0.73,2.92c-0.4,0.94-1.02,1.74-1.64,2.47c-0.6,0.7-1.2,1.33-1.97,1.93c-0.87,0.68-1.95,1.33-3.07,1.79c-1.17,0.48-2.38,0.75-3.72,0.93c-1.33,0.18-2.8,0.28-3.79,0.32C295.01,466.4,294.58,466.4,294.14,466.4z"/><polygon class="lt3" points="341.04,466.4 341.04,454.04 354.48,454.04 354.48,448.25 341.4,448.25 341.4,441.89 355.91,441.89 355.91,435.87 332.03,435.87 332.03,466.4"/><polygon class="lt4" points="385.74,441.89 385.74,448.25 398.82,448.25 398.82,454.04 385.38,454.04 385.38,466.4 376.37,466.4 376.37,435.87 400.25,435.87 400.25,441.89"/>'
DASH_L='<rect x="34.04" y="446.1" width="116.55" height="7.14"/>'
DASH_R='<rect x="436.27" y="446.1" width="116.18" height="7.14"/>'
def _f(i,sd): return f'<filter id="rnd{i}" filterUnits="userSpaceOnUse" x="-60" y="140" width="720" height="420" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceGraphic" stdDeviation="{sd}"/><feColorMatrix type="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 7 -3"/></filter>'
RND=_f(1,1.4)+_f(2,2.4)+_f(3,3.8)
CIAK_D='M88.63 281.4Q88.63 268.66 94.5 259.64Q100.37 250.63 109.99 245.92Q119.61 241.22 131.15 241.22Q141.27 241.22 148.96 243.67Q156.65 246.12 162.73 250.33Q168.8 254.55 173.46 259.25V223.58Q164.95 217.11 154.83 213.39Q144.71 209.66 129.12 209.66Q112.12 209.66 97.74 214.76Q83.37 219.86 73.04 229.46Q62.72 239.06 57.05 252.2Q51.38 265.33 51.38 281.4Q51.38 297.47 57.05 310.6Q62.72 323.74 73.04 333.34Q83.37 342.94 97.74 348.04Q112.12 353.14 129.12 353.14Q144.71 353.14 154.83 349.41Q164.95 345.69 173.46 339.22V303.55Q168.8 308.25 162.73 312.37Q156.65 316.48 148.96 319.03Q141.27 321.58 131.15 321.58Q119.61 321.58 109.99 316.88Q100.37 312.17 94.5 303.06Q88.63 293.94 88.63 281.4ZM201.39 212.8V350H236.21V212.8ZM288.45 323.54H363.35L361.12 298.26H290.87ZM325.49 263.17 345.53 307.66 344.32 316.09 361.32 350H400.19L325.49 204.18L250.99 350H289.66L307.27 314.72L305.65 307.47ZM414.97 212.8V350H450.4V212.8ZM498.58 212.8 440.48 278.07 500.2 350H541.7L481.17 277.09L538.67 212.8Z'
def logo(cls='', fg='var(--fg)', stick='var(--st)'):
    # Il logo GDC Stuff è quello vero (originali/gdc-master.svg, repo GDC-CNC-2D). CIAK è una prova in Jost.
    # Stato di base = logo finale CIAK Stuff; l'animazione parte dal logo GDC Stuff.
    return f'''<svg class="lg {cls}" viewBox="20 200 555 312" role="img" aria-label="Ciak Stuff">
<defs><filter id="gb6" filterUnits="userSpaceOnUse" x="0" y="150" width="620" height="260"><feGaussianBlur stdDeviation="6"/></filter><filter id="gb14" filterUnits="userSpaceOnUse" x="0" y="150" width="620" height="260"><feGaussianBlur stdDeviation="14"/></filter><radialGradient id="gfl"><stop offset="0" style="stop-color:var(--fl);stop-opacity:1"/><stop offset="1" style="stop-color:var(--fl);stop-opacity:0"/></radialGradient></defs>
<ellipse class="fl" cx="293" cy="285" rx="340" ry="140" fill="url(#gfl)"/>
<g class="gdc" fill="{fg}">{GDC_PATHS}</g>
<path class="ckg ckg1" d="{CIAK_D}" filter="url(#gb14)" fill="var(--fl)" stroke="var(--fl)" stroke-width="10" stroke-linejoin="round"/><path class="ckg ckg2" d="{CIAK_D}" filter="url(#gb6)" fill="var(--fl)" stroke="var(--fl)" stroke-width="4" stroke-linejoin="round"/><path class="ck" stroke="{fg}" stroke-width="3" stroke-linejoin="round" fill="{fg}" d="{CIAK_D}"/>
<g class="stf" fill="{fg}" stroke="{fg}" stroke-linejoin="round">{STUFF_PATHS}</g>
<g class="dl" fill="{fg}">{DASH_L}</g>
<g class="dr" fill="{stick}">{DASH_R}</g>
</svg>'''
def icon(sz,fg='var(--fg)',stick='var(--st)'):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 32 32" role="img" aria-label="Icona Ciak"><rect x="3" y="19" width="26" height="5" rx="1.2" fill="{fg}"/><rect x="3" y="11" width="26" height="5" rx="1.2" fill="{stick}" transform="rotate(-15 3 16)"/></svg>'
CSS='''
body{margin:0}
.lb{width:1440px;height:1120px;box-sizing:border-box;padding:48px 40px;display:flex;flex-direction:column;gap:28px;background:#14110E;color:#F5F0E8;font-family:"Times New Roman",Times,serif}
.rp{min-height:44px;padding:0 22px;border-radius:999px;border:1px solid rgba(245,240,232,.3);background:rgba(43,95,158,.55);color:#F5F0E8;font:600 16px Jost,sans-serif;cursor:pointer}
.sg{display:flex;padding:3px;border-radius:999px;border:1px solid rgba(245,240,232,.25)}.sb{min-height:44px;padding:0 16px;border:0;border-radius:999px;background:none;color:#F5F0E8;font:500 15px Jost,sans-serif;cursor:pointer}.sb.on{background:#2B5F9E}
.lb h1{margin:0;font:600 30px Jost,sans-serif}.lb p{margin:4px 0 0;font-size:19px;opacity:.72;max-width:900px}
.pn{border-radius:28px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.pn small{position:absolute;left:20px;bottom:14px;font:500 14px Jost,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.65}
.dk{--fg:#F5F0E8;--st:#8DB4E8;background:#1C1713;border:1px solid rgba(245,240,232,.14)}
.ca{--fg:#1C1713;--st:#2B5F9E;background:#F5F0E8;color:#1C1713}
.bl{--fg:#F5F0E8;--st:#1C1713;background:#2B5F9E;color:#F5F0E8}
.lg{display:block;width:100%;height:auto;overflow:visible}
.big .lg{width:640px}.row{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.row .pn{height:300px}.row .lg{width:340px}
.ics{display:flex;gap:36px;align-items:flex-end}
.lg text{font-family:Jost,Helvetica,Arial,sans-serif;font-weight:700}
.lg .gdc,.lg .fl{opacity:0}
.lg .dl,.lg .dr,.lg .stf{transform-box:fill-box}
.lg .dl,.lg .dr{transform-origin:0 50%}
.lg .stf{transform-origin:50% 0;transform:translate(46.8px,-21.3px) scale(2.75);stroke-width:1.1px}
.lg .lt1{transform:translate(-6px,0)}.lg .lt2{transform:translate(-14px,0)}.lg .lt3{transform:translate(-24.5px,0)}.lg .lt4{transform:translate(-34px,0)}
.lg .dl{transform:translate(10.5px,-57.1px)}
.lg .dl rect,.lg .dr rect{width:497px;height:11px;rx:2.6px}
.lg .dr{transform:translate(-391.8px,-82.1px) rotate(0deg)}
.dk{--fl:#fff}.ca{--fl:#8DB4E8}.bl{--fl:#fff}
.lg:not(.st) .gdc{animation:gdc 8s ease-in-out 1 forwards}
.lg:not(.st) .stf{animation:stf 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .dl{animation:dl 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .dr{animation:dr 8s cubic-bezier(.5,0,.2,1) 1 forwards,drc 8s linear 1 forwards}
.lg:not(.st) .dl rect{animation:bl 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .dr rect{animation:br 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .ck{animation:ck 8s ease-out 1 forwards}
.lg:not(.st) .fl{animation:fl 8s ease-out 1 forwards}
.lg:not(.st) .lt1{animation:l1 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .lt2{animation:l2 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .lt3{animation:l3 8s cubic-bezier(.5,0,.2,1) 1 forwards}
.lg:not(.st) .lt4{animation:l4 8s cubic-bezier(.5,0,.2,1) 1 forwards}
@keyframes gdc{0%{opacity:0;transform:translateY(8px)}7%,20%{opacity:1;transform:none}27%,100%{opacity:0;transform:translateY(-10px)}}
@keyframes stf{0%{opacity:0;transform:none;stroke-width:0}7%{opacity:1}38%{opacity:1;transform:none;stroke-width:0}52%,100%{opacity:1;transform:translate(46.8px,-21.3px) scale(2.75);stroke-width:1.1px}}
@keyframes drc{0%,38%{fill:var(--fg)}50%,100%{fill:var(--st)}}
@keyframes l1{0%,38%{transform:none}52%,100%{transform:translate(-6px,0)}}
@keyframes l2{0%,38%{transform:none}52%,100%{transform:translate(-14px,0)}}
@keyframes l3{0%,38%{transform:none}52%,100%{transform:translate(-24.5px,0)}}
@keyframes l4{0%,38%{transform:none}52%,100%{transform:translate(-34px,0)}}
@keyframes dl{0%{opacity:0;transform:translate(0,0)}7%,28%{opacity:1;transform:translate(0,0)}38%{transform:translate(0,-57.1px)}50%,100%{opacity:1;transform:translate(10.5px,-57.1px)}}
@keyframes dr{0%{opacity:0;transform:translate(0,0) rotate(0deg)}7%,28%{opacity:1;transform:translate(0,0) rotate(0deg)}38%{transform:translate(0,-82.1px) rotate(0deg)}50%{transform:translate(-391.8px,-82.1px) rotate(0deg)}54%,58%{transform:translate(-391.8px,-82.1px) rotate(-18deg)}61%,100%{opacity:1;transform:translate(-391.8px,-82.1px) rotate(0deg)}}
@keyframes bl{0%,38%{width:116.55px;height:7.14px;rx:0px}50%,100%{width:497px;height:11px;rx:2.6px}}
@keyframes br{0%,38%{width:116.18px;height:7.14px;rx:0px}50%,100%{width:497px;height:11px;rx:2.6px}}
@keyframes ck{0%,60%{opacity:0;fill:var(--fl);stroke:var(--fl)}63%{opacity:.25;fill:var(--fl);stroke:var(--fl)}70%{opacity:1;fill:var(--fl);stroke:var(--fl)}80%,100%{opacity:1;fill:var(--fg);stroke:var(--fg)}}
@keyframes ckg{0%,60%{opacity:0}62%,67%{opacity:var(--gp)}80%,100%{opacity:0}}
.lg .ckg{opacity:0}.lg .ckg1{--gp:.8}.lg .ckg2{--gp:1}
.lg:not(.st) .ckg{animation:ckg 8s ease-out 1 forwards}
@keyframes fl{0%,60%{opacity:0;transform:scale(.6)}62%{opacity:.95}74%,100%{opacity:0;transform:scale(1.15)}}
.lg .fl{transform-box:fill-box;transform-origin:50% 50%}
@media (prefers-reduced-motion:no-preference){.lg:not(.st) .gdc{opacity:1}.lg:not(.st) .ck{opacity:0}.lg:not(.st) .stf{transform:none;stroke-width:0}.lg:not(.st) .lt1,.lg:not(.st) .lt2,.lg:not(.st) .lt3,.lg:not(.st) .lt4,.lg:not(.st) .dl,.lg:not(.st) .dr{transform:none}.lg:not(.st) .dl rect{width:116.55px;height:7.14px;rx:0}.lg:not(.st) .dr rect{width:116.18px;height:7.14px;rx:0}.lg:not(.st) .dr{fill:var(--fg)}}
@media (prefers-reduced-motion:reduce){.lg:not(.st) *{animation:none!important}}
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
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</helmet>
<div class="lb">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:24px"><div><h1>Logo Ciak Stuff · prova di movimento</h1><p>Parte dal logo GDC Stuff vero (gdc master.svg) e finisce su CIAK Stuff: dopo il movimento GDC non torna. Angoli lievemente smussati, anche sulle lineette. Premi Riavvia per rivederlo. CIAK è in Jost 700, solo per la prova: il disegno definitivo resta il tuo.</p></div><button class="rp" onClick="{{{{replay}}}}">Riavvia</button></div>
<div class="pn dk big" style="height:560px"><sc-if value="{{{{show}}}}" hint-placeholder-val="{{{{ true }}}}">{logo()}</sc-if><small>Su scuro · dura 8 secondi, poi resta fermo</small></div>
<div class="row">
<div class="pn ca"><sc-if value="{{{{show}}}}" hint-placeholder-val="{{{{ true }}}}">{logo()}</sc-if><small>Su carta · animato</small></div>
<div class="pn bl">{logo('st','var(--fg)','var(--st)')}<small>Su blu Athlete · fermo</small></div>
<div class="pn dk"><div class="ics">{icon(128)}{icon(64)}{icon(32)}{icon(16)}</div><small>Icona: solo le due barre</small></div>
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1120}}}}'>
class Component extends DCLogic {{
state = {{ show: true, rd: 0 }};
renderVals() {{ const r = this.state.rd; return {{ show: this.state.show, rd: r ? 'rd' + r : '', o0: r === 0 ? 'on' : '', o1: r === 1 ? 'on' : '', o2: r === 2 ? 'on' : '', o3: r === 3 ? 'on' : '', r0: () => this.setState({{ rd: 0 }}), r1: () => this.setState({{ rd: 1 }}), r2: () => this.setState({{ rd: 2 }}), r3: () => this.setState({{ rd: 3 }}), replay: () => {{ this.setState({{ show: false }}); setTimeout(() => this.setState({{ show: true }}), 80); }} }}; }}
}}
</script>
</body>
</html>
'''
if __name__=='__main__': open(OUT,'w').write(html)
