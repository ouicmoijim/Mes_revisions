#!/usr/bin/env python3
"""Ajoute à un examen pratique (examen_pratique_N.html, examen_final_2024.html) :
- une petite case « Ma note : __ / N » sous chaque question de code ou de texte
  (là où l'étudiant écrit la note donnée par Claude) ;
- un compteur « Ma note : X / total » dans la barre du haut, à côté du chrono ;
- une animation : les points gagnés (cases vérifiées ou notes écrites) sautent
  jusqu'au compteur, qui monte graduellement ;
- un bouton « Calculer ma note finale » dans le bilan de fin.

À lancer en dernier (après ajouter_sigles.py et ajouter_infobulles.py).
Usage : python outils/ajouter_note_examen.py 1_mes_documents/examen_pratique_1.html ...
Le script refuse un fichier déjà traité (id="notetop").
"""
import re, sys, os

CSS = '''  /* Ma note (outils/ajouter_note_examen.py) */
  .mynote { display: inline-flex; align-items: center; gap: 6px; margin: 8px 0 4px; padding: 2px 10px; border: 1px solid #3d3352; border-left: 3px solid #8f74c4; border-radius: 6px; background: #1c1826; color: #ddd6ec; font-size: .88rem; }
  .mynote b { color: #e6dcfa; }
  .mynote input.mn { font: inherit; font-family: ui-monospace, Consolas, monospace; width: 56px; background: var(--codebg); color: var(--ink); border: 1px solid #5a4a80; border-radius: 5px; padding: 1px 6px; }
  .mynote input.mn.ok { background: #241d38; border-color: #8f74c4; }
  .mynote input.mn.miss { border-style: dashed; border-color: var(--bad); }
  #score { display: none; }
  #notetop { margin-left: auto; font-size: .9rem; color: #cfc4ec; padding: 2px 12px; border: 1px solid #5a4a80; border-radius: 14px; background: #1f1a2c; white-space: nowrap; }
  #notetop b { font-family: ui-monospace, Consolas, monospace; color: var(--good); font-size: 1.05rem; }
  #notetop.bump { animation: notebump .5s ease; }
  @keyframes notebump { 0% { transform: scale(1); } 35% { transform: scale(1.2); box-shadow: 0 0 14px rgba(126,231,135,.45); } 100% { transform: scale(1); } }
  .toolbar #clock { margin-left: 4px; }
  .flypts { position: fixed; left: 0; top: 0; z-index: 60; pointer-events: none; font-weight: 700; font-family: ui-monospace, Consolas, monospace; padding: 2px 10px; border-radius: 12px; background: #13261a; border: 1px solid #2f6b3f; color: #7ee787; box-shadow: 0 4px 14px rgba(0,0,0,.5); }
  .flypts.neg { background: #2a1616; border-color: #7a3a36; color: #ff8b80; }
  #notefinale { margin-top: 8px; font-size: 1.05rem; color: #e6dcfa; }
  #notefinale b { font-size: 1.25rem; color: var(--good); }
'''

JS = r'''<script>
/* Ma note : compteur animé (outils/ajouter_note_examen.py) */
(function () {
  var TOTAL = %TOTAL%;
  var num = document.getElementById('notenum'), top = document.getElementById('notetop');
  var qs = Array.prototype.slice.call(document.querySelectorAll('section.q'));
  var auto = {}, man = {}, shown = 0, landed = 0, animH = null, queue = 0;
  function fmt(x) { return String(Math.round(x * 10) / 10).replace('.', ','); }
  function total() { var s = 0, k; for (k in auto) s += auto[k]; for (k in man) s += man[k]; return Math.round(s * 10) / 10; }
  function countTo(target) {
    var from = shown, t0 = performance.now(), dur = Math.min(1500, 400 + Math.abs(target - from) * 140);
    cancelAnimationFrame(animH);
    (function step(t) {
      var k = Math.min(1, Math.max(0, (t - t0) / dur)), e = 1 - Math.pow(1 - k, 3);
      shown = from + (target - from) * e; num.textContent = fmt(shown);
      if (k < 1) animH = requestAnimationFrame(step); else { shown = target; num.textContent = fmt(target); }
    })(t0);
    clearTimeout(countTo.safe);
    countTo.safe = setTimeout(function () { cancelAnimationFrame(animH); shown = target; num.textContent = fmt(target); }, dur + 80);
    top.classList.remove('bump'); void top.offsetWidth; top.classList.add('bump');
  }
  function fly(fromEl, delta) {
    delta = Math.round(delta * 10) / 10;
    if (!delta) return;
    var r = fromEl.getBoundingClientRect(), d = num.getBoundingClientRect();
    var onScreen = r.bottom > 0 && r.top < innerHeight && r.width > 0;
    var chip = document.createElement('div');
    chip.className = 'flypts' + (delta < 0 ? ' neg' : '');
    chip.textContent = (delta > 0 ? '+' : '−') + fmt(Math.abs(delta));
    document.body.appendChild(chip);
    var w = chip.offsetWidth, h = chip.offsetHeight;
    var x0 = (onScreen ? r.left + r.width / 2 : innerWidth / 2) - w / 2, y0 = (onScreen ? r.top : innerHeight - 60) - h;
    var x1 = d.left + d.width / 2 - w / 2, y1 = d.top + d.height / 2 - h / 2;
    var mx = (x0 + x1) / 2, my = Math.max(10, Math.min(y0, y1) - 140);
    var delay = queue * 150; queue++;
    setTimeout(function () { queue = Math.max(0, queue - 1); }, delay + 150);
    var a = chip.animate([
      { transform: 'translate(' + x0 + 'px,' + y0 + 'px) scale(.5)', opacity: 0 },
      { transform: 'translate(' + x0 + 'px,' + (y0 - 34) + 'px) scale(1.35)', opacity: 1, offset: .2 },
      { transform: 'translate(' + mx + 'px,' + my + 'px) scale(1.1)', opacity: 1, offset: .6 },
      { transform: 'translate(' + x1 + 'px,' + y1 + 'px) scale(.75)', opacity: .95 }
    ], { duration: 1000, delay: delay, easing: 'ease-in-out', fill: 'both' });
    var done = false;
    function land() { if (done) return; done = true; chip.remove(); landed = Math.round((landed + delta) * 10) / 10; countTo(landed); }
    a.onfinish = land;
    setTimeout(land, delay + 1100);   /* secours si l'animation ne se joue pas (onglet en arrière-plan) */
  }
  function setNow() { landed = total(); shown = landed; num.textContent = fmt(landed); }

  /* points des cases corrigées automatiquement (envoyés par le moteur de l'examen) */
  document.addEventListener('note:auto', function (e) {
    var q = e.detail.q, old = auto[q.id] || 0, nv = e.detail.pts;
    if (nv === null || nv === undefined) delete auto[q.id]; else auto[q.id] = nv;
    fly(q.querySelector('.res') || q, (auto[q.id] || 0) - old);
  });

  /* notes écrites dans les petites cases « Ma note » */
  qs.forEach(function (q) {
    var i = q.querySelector('input.mn'); if (!i) return;
    var max = parseFloat(q.dataset.pts), tmr = null;
    function read() {
      var raw = i.value.trim().replace(',', '.'); if (!raw) return null;
      var v = Number(raw); return (isNaN(v) || v < 0 || v > max) ? NaN : v;
    }
    function apply(anim) {
      var v = read(), old = man[q.id] || 0;
      i.classList.remove('ok', 'miss'); i.title = '';
      if (v === null) delete man[q.id];
      else if (isNaN(v)) { delete man[q.id]; i.classList.add('miss'); i.title = 'Entre un nombre entre 0 et ' + max; }
      else { man[q.id] = v; i.classList.add('ok'); }
      if (anim) fly(i, (man[q.id] || 0) - old); else setNow();
    }
    i.addEventListener('input', function () { clearTimeout(tmr); tmr = setTimeout(function () { apply(true); }, 700); });
    i.addEventListener('change', function () { clearTimeout(tmr); apply(true); });
    i.addEventListener('keydown', function (e) { if (e.key === 'Enter') { clearTimeout(tmr); apply(true); } });
    q.querySelectorAll('.bar button').forEach(function (b) {
      if (b.textContent === 'Recommencer') b.addEventListener('click', function () { clearTimeout(tmr); apply(true); });
    });
    if (i.value) apply(false);
  });
  setNow();

  /* bilan final */
  var fb = document.getElementById('finalbtn');
  if (fb) fb.onclick = function () {
    qs.forEach(function (q) { if (!q.querySelector('textarea')) { var b = q.querySelector('button.chk'); if (b) b.click(); } });
    var miss = [];
    qs.forEach(function (q) {
      var notee = q.querySelector('input.mn') ? man[q.id] !== undefined : auto[q.id] !== undefined;
      if (!notee) miss.push((q.dataset.title || q.id).split(' ')[0]);
    });
    var s = total();
    document.getElementById('notefinale').innerHTML = '<b>Ma note : ' + fmt(s) + ' / ' + TOTAL + '</b> (' + fmt(s / TOTAL * 100) + ' %)' +
      (miss.length ? '<br>Pas encore notées (comptées 0) : ' + miss.join(', ') + '. Pour chacune : « Demander à Claude si ma réponse est bonne », puis écris sa note dans la petite case « Ma note ».'
                   : '<br>Toutes les questions sont notées.');
  };
})();
</script>
'''

PATCHES = [
    ("if (!hasManual) { earned[q.id] = autoPts; updateScore(); }",
     "if (!hasManual) { earned[q.id] = autoPts; updateScore(); document.dispatchEvent(new CustomEvent('note:auto', { detail: { q: q, pts: autoPts } })); }"),
    ("delete earned[q.id]; updateScore();",
     "delete earned[q.id]; updateScore(); document.dispatchEvent(new CustomEvent('note:auto', { detail: { q: q, pts: null } }));"),
]
EXPORT_RX = re.compile(r"\n      body\.push\(''\);\n    \}\);")
EXPORT_NEW = ("\n      var mn = q.querySelector('input.mn'); if (mn) body.push('Ma note selon Claude : ' + (mn.value.trim() || '(pas encore notée)') + ' / ' + q.dataset.pts);"
              "\n      body.push('');\n    });")


def process(path):
    src = open(path, encoding='utf-8').read()
    if 'id="notetop"' in src:
        print('déjà traité :', path); return
    # total (sans les questions bonus)
    total, bonus, nmn = 0.0, 0.0, 0

    def sect(m):
        nonlocal total, bonus, nmn
        s = m.group(0)
        pts = float(re.search(r'data-pts="([\d.]+)"', s).group(1))
        title = (re.search(r'data-title="([^"]*)"', s) or [None, ''])[1]
        if 'bonus' in title.lower():
            bonus += pts
        else:
            total += pts
        if '<textarea' in s and '<details class="sol">' in s:
            p = ('%g' % pts).replace('.', ',')
            box = ('<div class="mynote"><b>Ma note :</b><input class="mn" inputmode="decimal" data-label="ma note" '
                   'title="Écris la note donnée par Claude (0 à %s)"> / %s</div>\n  ' % (p, p))
            i = s.index('<details class="sol">')
            s = s[:i] + box + s[i:]
            nmn += 1
        return s
    src = re.sub(r'<section class="q[^"]*"[^>]*>.*?</section>', sect, src, flags=re.S)
    t = ('%g' % total).replace('.', ',')
    label = t + (' <span class="note">(+%s bonus)</span>' % ('%g' % bonus) if bonus else '')
    i = src.index('<span id="clock">')
    src = src[:i] + '<span id="notetop">Ma note : <b id="notenum">0</b> / %s</span>\n  ' % label + src[i:]
    for a, b in PATCHES:
        assert src.count(a) == 1, 'moteur : ' + a[:50]
        src = src.replace(a, b)
    src, n = EXPORT_RX.subn(EXPORT_NEW, src, count=1)
    assert n == 1, 'export'
    a = '<p id="bilan" class="note"></p>'
    assert a in src
    src = src.replace(a, a + '\n<p><button class="chk" id="finalbtn">Calculer ma note finale</button></p>\n<div id="notefinale"></div>', 1)
    src = src.replace('</style>', CSS + '</style>', 1)
    i = src.rindex('</body>')
    src = src[:i] + JS.replace('%TOTAL%', '%g' % total) + src[i:]
    open(path, 'w', encoding='utf-8').write(src)
    print('%s : total %g pts%s, %d cases « Ma note »' % (os.path.basename(path), total, ' + %g bonus' % bonus if bonus else '', nmn))


if __name__ == '__main__':
    for f in sys.argv[1:]:
        process(f)
