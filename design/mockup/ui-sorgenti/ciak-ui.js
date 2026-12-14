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
    var render = function () { var d = pick(); if (cur && cur !== d) root.textContent = ''; cur = d; var vals = inst.renderVals ? inst.renderVals() : {}; var frag = document.createElement('div'); build(d.tmpl, vals, frag); if (window.CIAK && window.CIAK.modo === 'app') { [].slice.call(frag.querySelectorAll('[data-ciak-action^="esempio-"],.mock,.mockb')).forEach(function (e) { e.remove(); }); [].slice.call(frag.querySelectorAll('[data-ciak-demo]')).forEach(function (e) { e.textContent = ''; }); } patch(root, frag); };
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
      var v = h.bind[k]; v = v == null ? '' : String(v);
      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') { if (document.activeElement !== el && el.value !== v) el.value = v; } else if (el.textContent !== v) el.textContent = v;
    });
  };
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
    if (C.istanza) C.istanza.setState({ __h: Date.now() }); else C.applica();
  });
  C.avvia = function () { var d = C.elenco(); post({ ciak: 'pronto', schermata: C.schermata, azioni: d.azioni, bind: d.bind, liste: d.liste }); };
})();
