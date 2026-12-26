/* Motore minimo delle schermate Ciak Stuff (formato "DC" dei mockup): {{valori}}, <sc-if>, <sc-for>, onClick/onInput, setState. Nessuna dipendenza. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  class DCLogic {
    constructor() { this.state = this.state || {}; this.props = {}; }
    setState(u) { var n = typeof u === 'function' ? u(this.state) : u; this.state = Object.assign({}, this.state, n); this.__r && this.__r(); }
  }
  window.DCLogic = DCLogic;
  var RE = /\{\{\s*([\w$.]+)\s*\}\}/g;
  function get(path, sc) { if (path === 'true') return true; if (path === 'false') return false; var p = path.split('.'), v = sc[p[0]]; for (var i = 1; i < p.length && v != null; i++) v = v[p[i]]; return v; }
  function str(v) { return v == null ? '' : String(v); }
  function interp(s, sc) { return s.replace(RE, function (_, p) { return str(get(p, sc)); }); }
  function whole(s) { var m = /^\s*\{\{\s*([\w$.]+)\s*\}\}\s*$/.exec(s); return m ? m[1] : null; }
  // Costruisce un DocumentFragment "vero" dal template e dai valori
  function build(node, sc, out, hand) {
    for (var c = node.firstChild; c; c = c.nextSibling) {
      if (c.nodeType === 3) { out.appendChild(document.createTextNode(interp(c.nodeValue, sc))); continue; }
      if (c.nodeType !== 1) continue;
      var tag = c.localName;
      if (tag === 'sc-if') { var w = whole(c.getAttribute('value') || ''); var ok = w ? get(w, sc) : false; if (ok) build(c, sc, out, hand); continue; }
      if (tag === 'sc-for') {
        var lw = whole(c.getAttribute('list') || ''), list = lw ? get(lw, sc) : [], as = c.getAttribute('as') || 'item';
        (list || []).forEach(function (it, ix) { var s2 = Object.assign({}, sc); s2[as] = it; s2.index = ix; build(c, s2, out, hand); });
        continue;
      }
      var el = c.namespaceURI === 'http://www.w3.org/2000/svg' ? document.createElementNS(c.namespaceURI, c.localName) : document.createElement(c.localName);
      for (var i = 0; i < c.attributes.length; i++) {
        var a = c.attributes[i], n = a.name;
        if (/^on[a-z]+$/.test(n)) { var fp = whole(a.value); var f = fp ? get(fp, sc) : null; if (typeof f === 'function') (el.__h = el.__h || {})[n.slice(2)] = f; continue; }
        if (n.indexOf('hint-') === 0) continue;
        var val = interp(a.value, sc);
        el.setAttribute(n, val);
        if (n === 'value' && (c.localName === 'input' || c.localName === 'textarea')) el.value = val;
      }
      build(c, sc, el, hand);
      out.appendChild(el);
    }
  }
  // Aggiorna il DOM esistente confrontandolo con quello nuovo (così restano scorrimento, focus e animazioni)
  function patch(oldP, newP) {
    var o = oldP.firstChild, n = newP.firstChild;
    while (n) {
      var nn = n.nextSibling;
      if (!o) { oldP.appendChild(n); n = nn; continue; }
      else if (o.nodeType !== n.nodeType || (o.nodeType === 1 && (o.localName !== n.localName || o.namespaceURI !== n.namespaceURI))) { oldP.replaceChild(n, o); o = n.nextSibling; n = nn; continue; }
      else if (o.nodeType === 3) { if (o.nodeValue !== n.nodeValue) o.nodeValue = n.nodeValue; }
      else {
        var k; for (k = o.attributes.length - 1; k >= 0; k--) { var an = o.attributes[k].name; if (an === 'data-e' && o.hasAttribute('data-sc')) continue; if (!n.hasAttribute(an)) o.removeAttribute(an); }
        for (k = 0; k < n.attributes.length; k++) { var at = n.attributes[k]; if (at.name === 'style' && o.hasAttribute('data-sc') && o.hasAttribute('data-e')) continue; if (o.getAttribute(at.name) !== at.value) o.setAttribute(at.name, at.value); }
        if (o.localName === 'input' || o.localName === 'textarea') { if (o.value !== n.value && document.activeElement !== o) o.value = n.value; }
        o.__h = n.__h; patch(o, n);
      }
      o = o.nextSibling; n = nn;
    }
    while (o) { var nx = o.nextSibling; oldP.removeChild(o); o = nx; }
  }
  function boot() {
    var tpls = [].slice.call(document.querySelectorAll('template[data-x]')); if (!tpls.length) return;
    var lay = tpls.map(function (d) { var c = d.content, h = c.querySelector('helmet'); if (h) { if (!document.__hm) { document.__hm = 1; while (h.firstChild) document.head.appendChild(h.firstChild); } h.remove(); } var n = d.getAttribute('data-layout') || ''; var o = { name: n, tmpl: c, dw: +d.getAttribute('data-dw') || 1440, dh: +d.getAttribute('data-dh') || 1000 }; d.remove(); return o; });
    var pick = function () { var C = window.CIAK || {}, vw = window.innerWidth, vh = window.innerHeight, v = C.vista || 'auto';
      var by = function (n) { return lay.filter(function (x) { return x.name === n; })[0]; };
      var score = function (x) { if (x.name === 'pc' || x.name === 'wide') return Math.min(vw / x.dw, vh / x.dh, 1); var s = Math.min(vw / x.dw, vh / x.dh, 1.25); return s * Math.min(1, x.dw * s / vw); };
      var n, xl = by('xl');
      if (vw < 700 || vh < 480) n = 'tel';
      else if (xl && vw >= 1700 && vh >= 720 && v !== 'disp') n = 'xl';
      else if (v === 'pc') { var p0 = by('pc'), w0 = by('wide'); n = (p0 && w0 && score(w0) >= 1.5 * score(p0)) ? 'wide' : 'pc'; }
      else { var pc = by('pc'), wd = by('wide'), ip = by('ipad'); var best = null, bs = -1;
        [ip, wd].forEach(function (x) { if (x && score(x) > bs) { bs = score(x); best = x; } });
        n = best ? best.name : 'pc'; if (v !== 'disp' && pc && (!best || score(pc) >= bs * 0.9)) n = 'pc'; }
      var d = by(C.disp || n) || by(n) || lay[0]; if (window.CIAK) window.CIAK.layout = d.name || n; return d; };
    var sc = $('script[data-dc-script]'); var code = sc ? sc.textContent : '';
    var Comp = new Function('DCLogic', code + '\nreturn Component;')(DCLogic);
    var inst = new Comp(); var root = document.createElement('div'); root.id = 'dc-root'; document.body.appendChild(root); var cur = null;
    var render = function () { var d = pick(); if (cur && cur !== d) root.textContent = ''; cur = d; var vals = inst.renderVals ? inst.renderVals() : {}; var frag = document.createElement('div'); build(d.tmpl, vals, frag); if (window.CIAK && window.CIAK.modo === 'app') { [].slice.call(frag.querySelectorAll('[data-ciak-action^="esempio-"],.mock,.mockb,[data-ciak-esempio]')).forEach(function (e) { e.remove(); }); [].slice.call(frag.querySelectorAll('[data-ciak-demo]')).forEach(function (e) { e.textContent = ''; }); } patch(root, frag); };
    inst.__r = function () { render(); if (window.CIAK) window.CIAK.applica(); if (inst.dopo) inst.dopo(); }; window.CIAK && (window.CIAK.istanza = inst); pick(); inst.__r(); if (window.CIAK) setTimeout(window.CIAK.avvia, 0);
    addEventListener('resize', function () { inst.__r(); });
    ['click', 'input', 'change'].forEach(function (ev) { document.addEventListener(ev, function (e) { for (var t = e.target; t && t !== document; t = t.parentNode) { if (t.__h && t.__h[ev]) { t.__h[ev].call(inst, e); break; } } }, true); });
    if (inst.componentDidMount) inst.componentDidMount();
    addEventListener('pagehide', function () { if (inst.componentWillUnmount) inst.componentWillUnmount(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();

/* ===== Ponte con l'app (contratto delle schermate) ===== */
(function () {
  var C = window.CIAK = { modo: 'prova', host: null, schermata: document.documentElement.getAttribute('data-ciak-schermata') || '' };
  var q = new URLSearchParams(location.search);
  C.tema = q.get('tema') || 'auto';
  var _v = ''; try { _v = localStorage.getItem('ciak-vista') || ''; } catch (e) {}
  C.vista = q.get('vista') || _v || 'auto';
  C.setVista = function (v) { C.vista = v; try { localStorage.setItem('ciak-vista', v); } catch (e) {} if (C.istanza) C.istanza.__r(); };
  C.disp = (q.get('disp') || '').toLowerCase().replace('telefono', 'tel');
  function post(m) { m.v = 1; try { if (window.parent && window.parent !== window) window.parent.postMessage(m, '*'); } catch (e) {} document.dispatchEvent(new CustomEvent('ciak', { detail: m })); }
  C.post = post;
  C.payload = function (el) { var p = el.getAttribute('data-ciak-payload'); if (!p) return {}; try { return JSON.parse(p); } catch (e) { return {}; } };
  // controlli disattivati (aria-disabled="true", anche sul contenitore): il tocco non fa niente e non parte nessuna azione
  document.addEventListener('click', function (e) { var t = e.target; if (t && t.closest && t.closest('[aria-disabled="true"]')) { e.stopImmediatePropagation(); e.preventDefault(); } }, true);
  // tocchi: mandano l'azione; in modo app le azioni di servizio non fanno nulla in locale
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[data-ciak-action]') : null; if (!el) return;
    post({ ciak: 'azione', action: el.getAttribute('data-ciak-action'), payload: C.payload(el) });
    if (C.modo === 'app' && !el.hasAttribute('data-ciak-locale')) { e.stopImmediatePropagation(); e.preventDefault(); }
  }, true);
  C.applica = function () {
    var h = C.host; if (!h || !h.bind) return;
    document.querySelectorAll('[data-ciak-bind]').forEach(function (el) {
      var k = el.getAttribute('data-ciak-bind'); if (!(k in h.bind)) return;
      var v = h.bind[k]; v = v == null ? '' : String(v); var sp = el.getAttribute('data-ciak-strip'); if (sp && v.toLowerCase().indexOf(sp.toLowerCase()) === 0) v = v.slice(sp.length);
      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') { if (document.activeElement !== el && el.value !== v) el.value = v; } else if (el.textContent !== v) el.textContent = v;
    });
  };

  // ----- Personalizzazione: tre colori (principale, secondario, terziario) -----
  // Ricolora l'app da ruoli, non da colori fissi. REC, ok, avvisi, errori e i neutri dei temi restano uguali.
  C.colDef = { principale: '#2B5F9E', secondario: '#C8A96E', terziario: '#FFFFFF' };
  C.colori = null;
  var rgb = function (h) { return [1, 3, 5].map(function (i) { return parseInt(h.slice(i, i + 2), 16); }); };
  var hex = function (a) { return '#' + a.map(function (v) { return Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0'); }).join(''); };
  var lum = function (h) { var c = rgb(h).map(function (v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
  var mix = function (a, b, t) { var x = rgb(a), y = rgb(b); return hex([x[0] + (y[0] - x[0]) * t, x[1] + (y[1] - x[1]) * t, x[2] + (y[2] - x[2]) * t]); };
  var ratio = function (a, b) { var l1 = lum(a), l2 = lum(b); return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05); };
  var ok = function (h) { return /^#[0-9a-fA-F]{6}$/.test(h || ''); };
  var rgba = function (h, a) { var c = rgb(h); return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; };
  C.colCss = function (o) {
    var P = o.principale, S = o.secondario, T = o.terziario, n = 0;
    while (ratio('#FFFFFF', P) < 4.5 && n++ < 14) P = mix(P, '#000000', 0.1);
    var al = P, m = 0; while (ratio('#1C1713', al) < 4.5 && m++ < 14) al = mix(al, '#FFFFFF', 0.12);
    var at = ratio('#F5F0E8', T) >= 3 ? T : null, atd = ratio('#1C1713', T) >= 3 ? T : null;
    var base = '--pp:' + o.principale + ';--ps:' + S + ';--pt:' + T;
    var dark = '.th-dark{' + base + ';--ac:' + P + ';--acl:' + al + ';--acg:' + mix(P, '#FFFFFF', 0.18) + ';--acs:' + rgba(P, 0.5) + ';--pill:' + rgba(P, 0.55) + ';--o1:' + P + ';--o2:' + mix(P, S, 0.5) + ';--o3:' + S + ';--o4:' + mix(T, S, 0.5) + ';--hi:' + rgba(T, 0.28) + (atd ? ';--at:' + atd : '') + '}';
    var light = '.th-light{' + base + ';--ac:' + P + ';--acl:' + P + ';--acg:' + mix(P, '#FFFFFF', 0.18) + ';--acs:' + rgba(P, 0.4) + ';--pill:' + rgba(P, 0.93) + ';--o1:' + mix(P, '#FFFFFF', 0.5) + ';--o2:' + mix(mix(P, S, 0.5), '#FFFFFF', 0.35) + ';--o3:' + S + ';--o4:' + mix(mix(T, S, 0.5), '#FFFFFF', 0.2) + (at ? ';--at:' + at : '') + '}';
    return dark + '\n' + light;
  };
  C.applicaColori = function (o, salva) {
    var st = document.getElementById('ciak-colori');
    var d = C.colDef;
    if (!o || !ok(o.principale) || !ok(o.secondario) || !ok(o.terziario) || (o.principale.toLowerCase() === d.principale.toLowerCase() && o.secondario.toLowerCase() === d.secondario.toLowerCase() && o.terziario.toLowerCase() === d.terziario.toLowerCase())) {
      C.colori = o && ok(o.principale) && ok(o.secondario) && ok(o.terziario) ? { principale: o.principale, secondario: o.secondario, terziario: o.terziario } : null;
      if (st) st.remove();
      if (salva && C.modo !== 'app') { try { if (C.colori) localStorage.setItem('ciak-colori', JSON.stringify(C.colori)); else localStorage.removeItem('ciak-colori'); } catch (e) {} }
      return;
    }
    var css = C.colCss(o);
    if (!st) { st = document.createElement('style'); st.id = 'ciak-colori'; document.head.appendChild(st); }
    if (st.textContent !== css) st.textContent = css;
    C.colori = { principale: o.principale, secondario: o.secondario, terziario: o.terziario };
    if (salva && C.modo !== 'app') { try { localStorage.setItem('ciak-colori', JSON.stringify(C.colori)); } catch (e) {} }
  };
  try { var _c = JSON.parse(localStorage.getItem('ciak-colori') || 'null'); if (_c) C.applicaColori(_c, false); } catch (e) {}
  // il campo colore manda l'azione solo a scelta fatta (evento change), non a ogni trascinamento
  document.addEventListener('change', function (e) {
    var el = e.target; if (!el || el.tagName !== 'INPUT' || el.type !== 'color' || !el.hasAttribute('data-ciak-action')) return;
    post({ ciak: 'azione', action: el.getAttribute('data-ciak-action'), payload: C.payload(el) });
  }, true);

  // Finestre (role="dialog"): si chiudono anche toccando o cliccando fuori. Se la finestra ha un «Chiudi» si usa quello
  // (nell'editor dei preset non c'è: così una bozza non si perde per sbaglio); altrimenti si tocca il pulsante che l'ha aperta.
  document.addEventListener('click', function (e) {
    var ds = document.querySelectorAll('[role="dialog"],[role="menu"]'); if (!ds.length) return;
    var t = e.target; if (!t || !t.closest) return;
    for (var i = 0; i < ds.length; i++) { if (ds[i].contains(t)) return; }
    if (t.closest('[aria-expanded]') || t.closest('[aria-controls]')) return;
    for (var k = 0; k < ds.length; k++) {
      var d = ds[k], x = d.querySelector('[aria-label="Chiudi"],[data-ciak-close]');
      if (!x) { var lb = d.getAttribute('aria-label'), id = d.id; x = (id && document.querySelector('[aria-expanded="true"][aria-controls="' + id + '"]')) || (lb && document.querySelector('[aria-expanded="true"][aria-label="' + lb + '"]')); }
      if (x && x !== d) { x.click(); break; }
    }
  }, true);
  C.elenco = function () {
    var u = function (a) { return a.filter(function (x, i) { return x && a.indexOf(x) === i; }); };
    var az = u([].map.call(document.querySelectorAll('[data-ciak-action]'), function (e) { return e.getAttribute('data-ciak-action'); })).filter(function (x) { return x.indexOf('esempio-') !== 0; });
    var bd = u([].map.call(document.querySelectorAll('[data-ciak-bind]'), function (e) { return e.getAttribute('data-ciak-bind'); }));
    var ls = u([].map.call(document.querySelectorAll('[data-ciak-list]'), function (e) { return e.getAttribute('data-ciak-list'); }));
    return { azioni: az, bind: bd, liste: ls };
  };
  addEventListener('message', function (e) {
    var m = e.data; if (!m || typeof m !== 'object' || !m.ciak || m.ciak !== 'stato') return;
    var o = C.host || { bind: {}, liste: {} }; C.modo = 'app'; document.documentElement.classList.add('ciak-app'); C.host = { bind: Object.assign({}, o.bind, m.bind || {}), liste: Object.assign({}, o.liste, m.liste || {}) }; if (m.tema) C.setTema && C.setTema(m.tema);
    var hb = C.host.bind; if ('personalizzazione' in hb || 'colore-principale' in hb) { if (hb.personalizzazione === 'no') C.applicaColori(null, false); else if (hb['colore-principale']) C.applicaColori({ principale: hb['colore-principale'], secondario: hb['colore-secondario'] || C.colDef.secondario, terziario: hb['colore-terziario'] || C.colDef.terziario }, false); else C.applicaColori(null, false); } else if (!C.hostCol) { C.applicaColori(null, false); }
    C.hostCol = true;
    if (C.istanza) C.istanza.setState({ __h: Date.now() }); else C.applica();
  });
  C.avvia = function () { var d = C.elenco(); post({ ciak: 'pronto', schermata: C.schermata, azioni: d.azioni, bind: d.bind, liste: d.liste }); };
})();
