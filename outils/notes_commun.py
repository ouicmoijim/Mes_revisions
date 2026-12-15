#!/usr/bin/env python3
"""Aides communes des notes de cours interactives d'ELE3400 (ch. 3, 4, 5, 7, 8).

S'appuie sur doc_commun (gabarit de document : CSS, moteur des interactions, infobulles)
et ajoute : repères entre chapitres, encadrés « À l'examen », simulateurs (.sim) et mise en page des problèmes."""
import os
import math
import cmath
from doc_commun import *  # noqa

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(ICI, '..', 'notes de cours')
DIAPO = '../r%C3%A9sum%C3%A9s%20Diaporama/'
EXAM = '../exercices/examen_formatif_final_corrige.html'

CHAP = {
    3: ('notes_ch3_transformateur_monophase.html', 'Transformateur monophasé', 'diaporama_ch3_transformateur_monophase.html', 'circuit magnétique, schéma équivalent, essais, régulation, rendement'),
    4: ('notes_ch4_triphase_equilibre.html', 'Triphasé équilibré', 'diaporama_ch4_triphase_equilibre.html', 'étoile, triangle, équivalent monophasé, Boucherot, deux wattmètres'),
    5: ('notes_ch5_triphase_desequilibre.html', 'Triphasé déséquilibré', 'diaporama_ch5_triphase_desequilibre.html', 'neutre, Millman, puissances, composantes symétriques'),
    7: ('notes_ch7_machine_asynchrone.html', 'Machine asynchrone', 'diaporama_ch7_machine_asynchrone.html', 'glissement, bilan de puissance, schéma équivalent, démarrage, V/f'),
    8: ('notes_ch8_transformateurs_triphases.html', 'Transformateurs triphasés', 'diaporama_ch8_transformateurs_triphases.html', 'couplages, rapport global, indice horaire, installation'),
}

SIM_CSS = '''
  /* --- notes de cours : simulateurs et encadrés --- */
  .sim { border: 1px solid #3d6a9c; border-left: 5px solid #6cb6ff; background: #101a26; border-radius: 10px; padding: 12px 16px; margin: 18px 0; }
  .sim > .st { color: #cfe3f7; font-weight: 700; margin-bottom: 4px; }
  .sim > .sd { color: var(--quiet); font-size: .92rem; margin: 0 0 8px; }
  .simctl { display: flex; flex-wrap: wrap; gap: 10px 22px; align-items: center; margin: 6px 0 10px; }
  .simctl label { display: flex; gap: 8px; align-items: center; font-size: .93rem; }
  .simctl input[type=range] { width: 170px; accent-color: #6cb6ff; }
  .simctl select { background: var(--codebg); color: var(--ink); border: 1px solid #3a4250; border-radius: 6px; padding: 2px 6px; font: inherit; }
  .simctl output { font-family: ui-monospace, Consolas, monospace; color: #f6e3a8; min-width: 64px; display: inline-block; }
  .simrow { display: flex; flex-wrap: wrap; gap: 16px; align-items: flex-start; }
  .simout { flex: 1 1 280px; font-size: .94rem; }
  .simout table { margin: 0; }
  .simout td:last-child { font-family: ui-monospace, Consolas, monospace; color: #d4f5dc; text-align: right; white-space: nowrap; }
  .simsvg { flex: 0 1 460px; }
  .simsvg svg { width: 100%; height: auto; background: #0f1115; border: 1px solid var(--line); border-radius: 8px; }
  .simnote { color: #f6e3a8; font-size: .92rem; margin-top: 6px; }
  .box.exam { border-color: #f2cc60; background: #1d1a10; }
  .box.exam > strong:first-child { color: #f6e3a8; }
  .formule { font-family: ui-monospace, Consolas, monospace; background: #171a21; border: 1px solid #3a4250; border-left: 4px solid #d2a8ff; border-radius: 6px; padding: 8px 14px; margin: 10px 0; color: #e4dafa; white-space: pre-wrap; line-height: 1.6; }
  .reperes .map a, .reperes .map span { white-space: nowrap; }
  .duo { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; margin: 12px 0; }
  .duo > div { border: 1px solid var(--line); border-radius: 8px; background: var(--surface); padding: 8px 14px; }
  .duo > div > b:first-child { color: #cfe3f7; }
  figure.fig { margin: 14px 0; }
  .reperes .big { grid-template-columns: 1fr auto 1fr auto 1fr auto 1fr auto 1fr; gap: 6px; }
  @media (max-width: 900px) { .reperes .big { grid-template-columns: 1fr; } }
'''

SIM_JS = r'''<script>
/* Simulateurs des notes de cours ELE3400 (ch. 3, 4, 5, 7, 8). Hors ligne, sans bibliothèque. */
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const f = (x, d = 2) => { const t = (Math.abs(x) >= 1e4 ? x.toFixed(0) : x.toFixed(d)).split('.'); return t[0].replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + (t[1] ? '.' + t[1] : ''); };
  const v = (el, k) => { const i = $('[data-k="' + k + '"]', el); return i.type === 'checkbox' ? i.checked : (i.tagName === 'SELECT' ? (isNaN(+i.value) ? i.value : +i.value) : +i.value); };
  const C = (re, im = 0) => ({ re, im });
  const add = (a, b) => C(a.re + b.re, a.im + b.im), subc = (a, b) => C(a.re - b.re, a.im - b.im);
  const mul = (a, b) => C(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
  const div = (a, b) => { const d = b.re * b.re + b.im * b.im; return C((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d); };
  const ab = a => Math.hypot(a.re, a.im), ang = a => Math.atan2(a.im, a.re) * 180 / Math.PI;
  const P = (m, deg) => C(m * Math.cos(deg * Math.PI / 180), m * Math.sin(deg * Math.PI / 180));
  const pol = a => f(ab(a)) + '∠' + f(ang(a), 1) + '°';
  const rows = r => '<table>' + r.map(x => '<tr><td>' + x[0] + '</td><td>' + x[1] + '</td></tr>').join('') + '</table>';
  const T = (x, y, t, c = '#e3e6eb', s = 13, a = 'middle') => '<text x="' + x + '" y="' + y + '" font-size="' + s + '" text-anchor="' + a + '" fill="' + c + '" font-family="system-ui,sans-serif">' + t + '</text>';
  const L = (x1, y1, x2, y2, c, w = 2, d = '') => '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + c + '" stroke-width="' + w + '"' + (d ? ' stroke-dasharray="' + d + '"' : '') + '/>';
  const plot = (pts, c, w = 2.5) => '<polyline fill="none" stroke="' + c + '" stroke-width="' + w + '" points="' + pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ') + '"/>';
  const W = {};

  /* ---------- ch. 3 : régulation et rendement d'un transformateur ---------- */
  W.transfo = el => {
    const d = el.dataset, S = +d.s, V1 = +d.v1, V2 = +d.v2, Req = +d.req, Xeq = +d.xeq, pf = +d.pfer, pc = +d.pcc;
    const x = v(el, 'x'), fp = v(el, 'fp'), t = v(el, 't');
    const sn = (t === 'AV' ? -1 : 1) * Math.sqrt(Math.max(0, 1 - fp * fp));
    const I = x * S / V1, eps = (Req * fp + Xeq * sn) * I / V1;
    const P = x * S * fp, pj = x * x * pc, eta = P > 0 ? P / (P + pf + pj) : 0, xo = Math.sqrt(pf / pc);
    $('.simout', el).innerHTML = rows([['Courant ramené au primaire I₂′', f(I, 3) + ' A'], ['Régulation ε', f(eps * 100, 2) + ' %'],
      ['Tension BT en charge (si V₂ à vide = ' + V2 + ' V)', f(V2 / (1 + eps), 1) + ' V'], ['Puissance fournie P', f(P / 1000, 2) + ' kW'],
      ['Pertes fer (constantes)', f(pf, 0) + ' W'], ['Pertes cuivre x²P<sub>cc</sub>', f(pj, 0) + ' W'], ['Rendement η', f(eta * 100, 2) + ' %'],
      ['Charge optimale x<sub>opt</sub> = √(p<sub>fer</sub>/P<sub>cc</sub>)', f(xo, 3)]]);
    const X = q => 50 + q / 1.25 * 380, eMin = 0.9, Y = e => 190 - (e - eMin) / (1 - eMin) * 160;
    const pts = []; for (let q = 0.02; q <= 1.25; q += 0.01) { const p = q * S * fp; pts.push([X(q), Y(Math.max(eMin, p / (p + pf + q * q * pc)))]); }
    let g = L(50, 190, 440, 190, '#5a6273') + L(50, 190, 50, 20, '#5a6273') + T(440, 206, 'x', '#9aa4b2', 12, 'end') + T(56, 18, 'η', '#9aa4b2', 12, 'start');
    [0.92, 0.94, 0.96, 0.98, 1].forEach(e => { g += L(46, Y(e), 50, Y(e), '#5a6273') + T(42, Y(e) + 4, (e * 100).toFixed(0) + ' %', '#9aa4b2', 10, 'end'); });
    [0.25, 0.5, 0.75, 1, 1.25].forEach(q => { g += T(X(q), 204, q, '#9aa4b2', 10); });
    g += L(X(xo), 20, X(xo), 190, '#f2cc60', 1.5, '5 4') + T(X(xo) + 4, 32, 'x opt', '#f6e3a8', 11, 'start');
    g += plot(pts, '#7ee787') + '<circle cx="' + X(x) + '" cy="' + Y(Math.max(eMin, eta)) + '" r="6" fill="#ffa657"/>';
    $('.simsvg', el).innerHTML = '<svg viewBox="0 0 460 215">' + g + '</svg>';
  };

  /* ---------- ch. 4 : charge en étoile ou en triangle ---------- */
  W.yd = el => {
    const VL = v(el, 'vl'), R = v(el, 'r'), X = v(el, 'x'), cp = v(el, 'cp');
    const Z = Math.hypot(R, X), phi = Math.atan2(X, R), Vz = cp === 'Y' ? VL / Math.sqrt(3) : VL, Iph = Vz / Z, IL = cp === 'Y' ? Iph : Iph * Math.sqrt(3);
    const Pt = 3 * R * Iph * Iph, Qt = 3 * X * Iph * Iph, St = Math.sqrt(3) * VL * IL;
    const other = cp === 'Y' ? 'en triangle, la même impédance absorberait 3 fois plus : ' + f(3 * Pt / 1000, 2) + ' kW' : 'en étoile, la même impédance absorberait 3 fois moins : ' + f(Pt / 3000, 2) + ' kW';
    $('.simout', el).innerHTML = rows([['|Z| et angle φ', f(Z, 2) + ' Ω ∠' + f(phi * 180 / Math.PI, 1) + '°'], ['Tension aux bornes d\'une impédance', f(Vz, 1) + ' V'],
      ['Courant dans une impédance I<sub>ph</sub>', f(Iph, 2) + ' A'], ['Courant de ligne I<sub>L</sub>', f(IL, 2) + ' A'], ['P = 3RI<sub>ph</sub>²', f(Pt / 1000, 3) + ' kW'],
      ['Q = 3XI<sub>ph</sub>²', f(Qt / 1000, 3) + ' kvar'], ['S = √3 V<sub>L</sub>I<sub>L</sub>', f(St / 1000, 3) + ' kVA'],
      ['FP', f(Math.cos(phi), 3) + (X > 0 ? ' AR' : X < 0 ? ' AV' : '')]]) + '<p class="simnote">Avec les mêmes trois impédances ' + other + '.</p>';
  };

  /* ---------- ch. 5 : étoile déséquilibrée, neutre présent ou coupé ---------- */
  W.millman = el => {
    const V = 120, Vs = [P(V, 0), P(V, -120), P(V, 120)];
    const Z = ['a', 'b', 'c'].map(k => C(v(el, 'r' + k), v(el, 'x' + k)));
    const neutre = v(el, 'n');
    const Y = Z.map(z => div(C(1), z));
    let VnN = C(0);
    if (!neutre) { let num = C(0), den = C(0); for (let i = 0; i < 3; i++) { num = add(num, mul(Y[i], Vs[i])); den = add(den, Y[i]); } VnN = div(num, den); }
    const Vz = Vs.map(s => subc(s, VnN)), I = Vz.map((u, i) => div(u, Z[i]));
    const IN = add(add(I[0], I[1]), I[2]);
    let Pt = 0, Qt = 0; for (let i = 0; i < 3; i++) { const s = mul(Vz[i], C(I[i].re, -I[i].im)); Pt += s.re; Qt += s.im; }
    const r = [['V̄<sub>an</sub>, V̄<sub>bn</sub>, V̄<sub>cn</sub> (V)', Vz.map(z => f(ab(z), 1)).join(' · ')], ['Ī<sub>a</sub>', pol(I[0]) + ' A'], ['Ī<sub>b</sub>', pol(I[1]) + ' A'], ['Ī<sub>c</sub>', pol(I[2]) + ' A']];
    r.push(neutre ? ['Courant de neutre Ī<sub>N</sub>', pol(IN) + ' A'] : ['Déplacement du neutre V̄<sub>nN</sub> (Millman)', pol(VnN) + ' V']);
    r.push(['P totale, Q totale', f(Pt, 0) + ' W · ' + f(Qt, 0) + ' var']);
    $('.simout', el).innerHTML = rows(r);
    const cx = 200, cy = 140, k = 0.95, pt = z => [cx + k * z.re, cy - k * z.im], col = ['#ff8b80', '#f2cc60', '#6cb6ff'];
    const A = Vs.map(pt), n = pt(VnN);
    let g = '<polygon points="' + A.map(p => p.join(',')).join(' ') + '" fill="none" stroke="#3a4250"/>';
    for (let i = 0; i < 3; i++) {
      g += L(n[0], n[1], A[i][0], A[i][1], col[i], 3) + '<circle cx="' + A[i][0] + '" cy="' + A[i][1] + '" r="5" fill="' + col[i] + '"/>';
      const m = [(n[0] + A[i][0]) / 2, (n[1] + A[i][1]) / 2];
      g += T(m[0] + (i === 0 ? 0 : i === 1 ? 18 : 18), m[1] + (i === 0 ? -8 : 4), f(ab(Vz[i]), 0) + ' V', col[i], 12, i === 0 ? 'middle' : 'start');
      g += T(A[i][0] + (i === 0 ? 14 : -10), A[i][1] + (i === 1 ? 18 : i === 2 ? -8 : 5), 'ABC'[i], col[i], 14);
    }
    g += '<circle cx="' + cx + '" cy="' + cy + '" r="4" fill="#9aa4b2"/>' + T(cx - 10, cy - 8, 'N', '#9aa4b2', 12, 'end');
    g += '<circle cx="' + n[0] + '" cy="' + n[1] + '" r="6" fill="#7ee787"/>' + T(n[0] + 10, n[1] + 16, 'n', '#7ee787', 14, 'start');
    $('.simsvg', el).innerHTML = '<svg viewBox="0 0 330 270">' + g + '</svg>';
  };

  /* ---------- ch. 7 : bilan de puissance et couple d'une MAS ---------- */
  W.mas = el => {
    const d = el.dataset, f0 = +d.f, VL0 = +d.vl, p = +d.p, R1 = +d.r1, R2 = +d.r2, X0 = +d.xeq, Xm0 = +d.xm, pfer = +d.pfer, pmec = +d.pmec;
    const fq = v(el, 'f'), kf = fq / f0, ns = 120 * fq / p, Vph = VL0 * kf / Math.sqrt(3), Xe = X0 * kf, Xm = Xm0 * kf;
    const nIn = el.querySelector('[data-k="n"]'); let n = v(el, 'n');
    if (el._ns && el._ns !== ns) { n = Math.max(0, Math.round(ns - (el._ns - n))); }   /* V/f : on garde la vitesse de glissement */
    el._ns = ns; nIn.max = Math.round(ns - 1); n = Math.min(n, ns - 1); nIn.value = n; if (nIn.nextElementSibling) nIn.nextElementSibling.textContent = n;
    const torque = nn => { const s = (ns - nn) / ns; const I2 = Vph / Math.hypot(R1 + R2 / s, Xe); return 3 * I2 * I2 * R2 / s / (2 * Math.PI * ns / 60); };
    const s = (ns - n) / ns, I2 = Vph / Math.hypot(R1 + R2 / s, Xe);
    const I2c = div(C(Vph), C(R1 + R2 / s, Xe)), I1 = add(I2c, C(0, -Vph / Xm));
    const Ptr = 3 * I2 * I2 * R2 / s, pjs = 3 * R1 * I2 * I2, pjr = s * Ptr, Pem = Ptr - pjr, Pu = Pem - pmec * kf, Pa = Ptr + pjs + pfer * kf;
    const Tem = Ptr / (2 * Math.PI * ns / 60), eta = Pu > 0 ? Pu / Pa : 0;
    $('.simout', el).innerHTML = rows([['n<sub>s</sub> et glissement s', f(ns, 0) + ' tr/min · s = ' + f(s, 4)], ['f<sub>r</sub> = s f', f(s * fq, 2) + ' Hz'],
      ['Courant de ligne I<sub>L</sub>', f(ab(I1), 1) + ' A'], ['P<sub>a</sub>', f(Pa / 1000, 2) + ' kW'], ['p<sub>js</sub> + p<sub>fer</sub>', f((pjs + pfer * kf) / 1000, 2) + ' kW'],
      ['P<sub>tr</sub>', f(Ptr / 1000, 2) + ' kW'], ['p<sub>jr</sub> = sP<sub>tr</sub>', f(pjr / 1000, 2) + ' kW'], ['P<sub>em</sub> = (1 − s)P<sub>tr</sub>', f(Pem / 1000, 2) + ' kW'],
      ['P<sub>u</sub>', f(Pu / 1000, 2) + ' kW'], ['T<sub>em</sub> = P<sub>tr</sub>/ω<sub>s</sub>', f(Tem, 1) + ' N·m'], ['η', Pu > 0 ? f(eta * 100, 1) + ' %' : 'aucune puissance utile']]);
    const ns0 = 120 * f0 / p, X = nn => 46 + nn / ns0 * 400;
    let Tmax = 0; for (let q = 0; q < ns0; q += ns0 / 300) Tmax = Math.max(Tmax, torque(Math.min(q, ns - 1)));
    const top = Math.max(Tmax * 1.15, 1), Y = t => 180 - t / top * 160;
    let g = L(46, 180, 450, 180, '#5a6273') + L(46, 180, 46, 14, '#5a6273') + T(450, 196, 'n (tr/min)', '#9aa4b2', 11, 'end') + T(52, 14, 'T (N·m)', '#9aa4b2', 11, 'start');
    const pts = []; for (let q = 0; q < ns - 1; q += ns / 300) pts.push([X(q), Y(torque(q))]);
    g += plot(pts, '#7ee787') + L(X(ns), 20, X(ns), 180, '#5a6273', 1, '4 4') + T(X(ns), 196, 'n s', '#9aa4b2', 11).replace('n s', 'n<tspan baseline-shift="sub" font-size="9">s</tspan>');
    g += '<circle cx="' + X(n) + '" cy="' + Y(Tem) + '" r="6" fill="#ffa657"/>';
    [0.25, 0.5, 0.75].forEach(q => { const t = top * q; g += T(42, Y(t) + 4, t.toFixed(0), '#9aa4b2', 10, 'end'); });
    const bw = 400 / Pa, segs = [[pjs + pfer * kf, '#ff8b80', 'stator'], [pjr, '#ffa657', 'rotor'], [Math.max(Pem - Math.max(Pu, 0), 0), '#d2a8ff', 'méc'], [Math.max(Pu, 0), '#7ee787', 'P u']];
    let xx = 46; g += T(46, 214, 'Répartition de P a :', '#cfe3f7', 11, 'start').replace('P a', 'P<tspan baseline-shift="sub" font-size="9">a</tspan>');
    segs.forEach(sg => { const w = sg[0] * bw; g += '<rect x="' + xx + '" y="222" width="' + Math.max(w, 0) + '" height="18" fill="' + sg[1] + '" opacity=".85"/>'; if (w > 40) g += T(xx + w / 2, 235, sg[2], '#0f1115', 11).replace('P u', 'Pu'); xx += w; });
    $('.simsvg', el).innerHTML = '<svg viewBox="0 0 460 250">' + g + '</svg>';
  };

  /* ---------- ch. 8 : indice horaire ---------- */
  W.horloge = el => {
    const ht = v(el, 'ht'), bt = v(el, 'bt'), inv = v(el, 'inv'), sh = +v(el, 'sh');
    const base = { 'Yy': 0, 'Dd': 0, 'Dy': 11, 'Yd': 1 }[ht + bt];
    const h = ((base + (inv ? 6 : 0) + 4 * sh) % 12 + 12) % 12;
    const nom = ht + bt.toLowerCase() + h;
    $('.simout', el).innerHTML = rows([['Indice du montage de base (schéma des notes)', ht + bt.toLowerCase() + base], ['Inversion des bornes BT', inv ? '+ 6 h' : 'non'],
      ['Décalage circulaire des bornes BT', sh ? '+ ' + 4 * sh + ' h' : 'non'], ['Indice obtenu', nom], ['Retard de V̄ab sur V̄AB', h * 30 + '°']]) +
      '<p class="simnote">' + (ht === bt.toUpperCase() ? 'Couplages identiques : l\'indice est pair (0, 4, 6, 8…).' : 'Couplages différents : l\'indice est impair (1, 5, 7, 11…).') + '</p>';
    const cx = 130, cy = 120, R = 100;
    let g = '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="#171a21" stroke="#5a6273" stroke-width="3"/>';
    for (let k = 0; k < 12; k++) { const a = (90 - 30 * k) * Math.PI / 180; g += T(cx + (R - 16) * Math.cos(a), cy - (R - 16) * Math.sin(a) + 5, k || 12, k === h ? '#f2cc60' : '#9aa4b2', 13); }
    const hand = (k, r, c, w) => { const a = (90 - 30 * k) * Math.PI / 180; return L(cx, cy, cx + r * Math.cos(a), cy - r * Math.sin(a), c, w); };
    g += hand(0, 78, '#d2a8ff', 5) + hand(h, 58, '#f2cc60', 5) + '<circle cx="' + cx + '" cy="' + cy + '" r="5" fill="#e3e6eb"/>';
    g += T(cx, cy + R + 22, nom, '#7ee787', 18);
    $('.simsvg', el).innerHTML = '<svg viewBox="0 0 260 250">' + g + '</svg>';
  };

  $$('.sim[data-sim]').forEach(el => {
    const w = W[el.dataset.sim]; if (!w) return;
    const run = () => { $$('input[type=range]', el).forEach(i => { const o = i.nextElementSibling; if (o && o.tagName === 'OUTPUT') o.textContent = i.value; }); w(el); };
    $$('input, select', el).forEach(i => i.addEventListener('input', run));
    run();
  });
})();
</script>
'''


# ---------------------------------------------------------------- petites aides de mise en forme
def fx(x, d=2):
    """Nombre formaté à d décimales, espace pour les milliers (affichage)."""
    s = ('%.' + str(d) + 'f') % x
    ent, _, dec = s.partition('.')
    neg = ent.startswith('-')
    ent = ent.lstrip('-')
    g = ''
    while len(ent) > 3:
        g = ' ' + ent[-3:] + g
        ent = ent[:-3]
    return ('−' if neg else '') + ent + g + ('.' + dec if dec else '')


def ans(x, d=3):
    """Réponse attendue pour data-ans (sans espaces)."""
    return ('%.' + str(d) + 'f') % x


def pc(z, d=2):
    """Complexe en forme polaire."""
    return '%s∠%s°' % (fx(abs(z), d), fx(math.degrees(cmath.phase(z)), 1))


def formule(t):
    return '<div class="formule">%s</div>' % t


def box(kind, titre, html):
    return '<div class="box %s"><strong>%s</strong>%s</div>\n' % (kind, titre, html)


def examen(html):
    return box('exam', 'À l\'examen', html)


def duo(*cols):
    return '<div class="duo">' + ''.join('<div>%s</div>' % c for c in cols) + '</div>'


def slider(k, label, mn, mx, step, val):
    return '<label>%s <input type="range" data-k="%s" min="%s" max="%s" step="%s" value="%s"><output></output></label>' % (label, k, mn, mx, step, val)


def select(k, label, opts, val=None):
    return '<label>%s <select data-k="%s">%s</select></label>' % (label, k, ''.join('<option%s>%s</option>' % (' selected' if o == val else '', o) for o in opts))


def check(k, label, val=False):
    return '<label><input type="checkbox" data-k="%s"%s> %s</label>' % (k, ' checked' if val else '', label)


def sim(name, titre, desc, controls, data=None, a_faire=''):
    da = ''.join(' data-%s="%s"' % kv for kv in (data or {}).items())
    return ('<div class="sim" data-sim="%s"%s><div class="st">Simulateur : %s</div><p class="sd">%s</p><div class="simctl">%s</div>'
            '<div class="simrow"><div class="simout"></div><div class="simsvg"></div></div>%s</div>\n'
            % (name, da, titre, desc, ''.join(controls), ('<p class="simnote"><b>À essayer :</b> %s</p>' % a_faire) if a_faire else ''))


def partie(lettre, pts, texte, sol, fields, fb, hint=''):
    """Sous-question d'un problème type examen : énoncé, indice, solution, cases."""
    h = '<details class="hint"><summary>Indice</summary>%s</details>\n' % hint if hint else ''
    return ('<div class="q">\n<h4>%s) <span style="color:var(--warn)">[%s points]</span></h4>\n%s\n%s<details><summary>Solution</summary>%s</details>\n</div>\n%s'
            % (lettre, pts, texte, h, sol, fillq('', fields, fb, 'Tes réponses ' + lettre)))


def checklist(prefix, items):
    return '<ul class="check">' + ''.join('<li><input type="checkbox" id="%s%d"><label for="%s%d">%s</label></li>' % (prefix, i, prefix, i, t) for i, t in enumerate(items)) + '</ul>\n'


def feuille(lignes):
    return '<pre><code>' + '\n'.join(lignes) + '</code></pre>\n'


def eq(t):
    return '<span class="eq">%s</span>' % t


def entete(n, titre, intro_temps, a_quoi, ou, examen_txt, sections):
    """Titre, repères (carte des 5 chapitres), mode d'emploi et sommaire."""
    fic, nom, diapo, _ = CHAP[n]
    carte = ''.join(('<span class="now">%d. %s</span>' % (k, CHAP[k][1])) if k == n else ('<a href="%s">%d. %s</a>' % (CHAP[k][0], k, CHAP[k][1])) for k in CHAP)
    big = '<span>→</span>'.join('<div%s><strong>Ch. %d · %s</strong><br><small>%s</small></div>' % (' class="now"' if k == n else '', k, CHAP[k][1], CHAP[k][3]) for k in CHAP)
    nav = '<nav><strong>Sommaire</strong><ol>' + ''.join('<li><a href="#%s">%s</a></li>' % s for s in sections) + '</ol></nav>'
    return ('<h1>Notes de cours · Ch. %d · %s</h1>\n<div class="byline">ELE3400 · Électrotechnique · Polytechnique Montréal · d\'après les notes du professeur · Document autonome</div>\n%s\n'
            '<div class="reperes">\n<h2 id="reperes">Repères : où tu es et pourquoi</h2>\n<div class="map">%s</div>\n'
            '<p style="margin:10px 0 2px"><strong>La matière de l\'examen final</strong> (le cadre jaune = ce chapitre) :</p>\n<div class="big">%s</div>\n'
            '<p><strong>À quoi sert ce chapitre ?</strong> %s</p>\n<p><strong>Où on se situe :</strong> %s</p>\n<p><strong>Ce que l\'examen te demandera :</strong> %s</p>\n'
            '<p style="color:var(--quiet);margin-bottom:0">Introduction visuelle : <a href="%s%s">le diaporama du chapitre %d</a> (10 minutes). Les encadrés jaunes « À l\'examen » signalent ce qui revient dans l\'examen formatif.</p>\n</div>\n'
            '<div class="box key"><strong>Comment utiliser ce document (%s)</strong>Chaque section suit le même ordre : <b>But</b>, une question « Devine d\'abord » (réponds avant de lire, c\'est normal de se tromper), '
            'l\'explication, puis des questions qui se corrigent seules. Les simulateurs se manipulent avec les curseurs. À la fin : exercices au format de l\'examen (avec chrono, indice et solution), '
            'questions à réponse courte, formules pour ta feuille, liste de contrôle et lexique. Réponses numériques : point ou virgule, environ 1 %% de tolérance.</div>\n%s\n'
            % (n, nom, VTNOTE, carte, big, a_quoi, ou, examen_txt, DIAPO, diapo, n, intro_temps, nav))


def build(n, body, store):
    fic, nom, _, _ = CHAP[n]
    html = page('ELE3400 – Notes de cours ch. %d : %s' % (n, nom.lower()), 'Notes de cours · Ch. %d · %s' % (n, nom), body, store)
    html = html.replace('</style>', SIM_CSS + '</style>', 1).replace('</body>', SIM_JS + '</body>')
    ecrire(os.path.join(DOSSIER, fic), html)
