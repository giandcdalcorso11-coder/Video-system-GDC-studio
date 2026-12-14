# Logo che si trasforma in pulsante "indietro" quando si entra in una pagina interna.
# Il logo ruota appena, le due lineette si aprono in una freccia che punta indietro, la scritta si dissolve.
# Senza animazioni (prefers-reduced-motion) si vede subito la freccia.
BACK_HTML='<a class="bk" href="#" aria-label="Torna alla pagina precedente" title="Indietro"><svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true" style="color:var(--tx)"><g class="bkg" fill="currentColor"><rect class="b1" x="3" y="19" width="26" height="5" rx="1.2"/><rect class="b2" x="3" y="11" width="26" height="5" rx="1.2"/></g></svg><span class="wm">CIAK <span>STUFF</span></span></a><a class="lgc0" href="#" data-ciak-action="home" aria-label="Ciak Stuff, vai alla Home" title="Home"><svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true"><g fill="currentColor"><rect x="3" y="19" width="26" height="5" rx="1"/><rect x="3" y="11" width="26" height="5" rx="1.2" transform="rotate(-15 3 16)"/></g></svg><span>CIAK <i>STUFF</i></span></a>'
BACK_CSS='''
.pfb{width:44px;height:44px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;color:var(--tx);cursor:pointer;padding:0;font:700 19px Jost,sans-serif}.pfb:focus-visible{outline:2px solid var(--acl);outline-offset:3px}
.lgc0{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;min-height:44px;font:700 19px Jost,sans-serif;letter-spacing:.14em;white-space:nowrap}.lgc0 i{font-style:normal;font-weight:500;color:var(--mu)}.lgc0:focus-visible{outline:2px solid var(--acl);outline-offset:3px;border-radius:12px}.hd2 .lgc0{display:none}
@media (prefers-reduced-motion:no-preference){.lgc0{opacity:0;animation:lgin0 .9s ease 1.5s forwards}}@keyframes lgin0{to{opacity:1}}
.bk{display:flex;align-items:center;gap:10px;color:var(--tx);text-decoration:none;min-height:44px;min-width:44px;font:700 19px Jost,sans-serif;letter-spacing:.14em;white-space:nowrap}.bk:focus-visible{outline:2px solid var(--acl);outline-offset:3px;border-radius:12px}
.bk svg{overflow:visible;transition:transform .2s}.bk:hover svg{transform:translateX(-3px)}
.bk .wm{overflow:hidden;max-width:0;opacity:0}.bk .wm span{font-weight:500;color:var(--mu)}
.bk .b1,.bk .b2{transform-box:fill-box}
.bk .b2{transform-origin:0 100%;transform:translate(7px,0) rotate(-40deg) scaleX(.55)}.bk .b1{transform-origin:0 0;transform:translate(7px,-3px) rotate(40deg) scaleX(.55)}
@media (prefers-reduced-motion:no-preference){
.bk .b2{transform:rotate(-15deg);animation:bk2 1.3s cubic-bezier(.6,0,.3,1) .7s forwards}.bk .b1{transform:none;animation:bk1 1.3s cubic-bezier(.6,0,.3,1) .7s forwards}
.bk .bkg{animation:bkg 1.4s ease-in-out .5s}.bk .wm{max-width:220px;opacity:1;animation:bkw 1.2s ease .7s forwards}}
@keyframes bk2{0%,15%{transform:rotate(-15deg)}100%{transform:translate(7px,0) rotate(-40deg) scaleX(.55)}}
@keyframes bk1{0%,15%{transform:none}100%{transform:translate(7px,-3px) rotate(40deg) scaleX(.55)}}
@keyframes bkg{0%,100%{transform:rotate(0)}35%{transform:rotate(-12deg)}}
@keyframes bkw{0%{max-width:220px;opacity:1}55%{opacity:0}100%{max-width:0;opacity:0}}
'''
