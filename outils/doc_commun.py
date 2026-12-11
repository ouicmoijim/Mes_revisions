#!/usr/bin/env python3
"""Moteur commun des documents ELE3400 (exercices et examen corrigé).

Reprend le CSS et le moteur d'interactions de Mes_revisions-commun-methode/gabarits/template_document.html
(mcq, order, sort, match, grid, fill, stepper, write, chronos, infobulles) et y ajoute :
- une tolérance relative pour les réponses numériques (data-tol sur l'input ou sur le bloc .ix, 1 % par défaut) ;
- des styles pour les problèmes d'examen (.prob, .sq) et un petit moteur d'examen (points vérifiés, export).
"""
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
GAB = os.path.join(ICI, '..', 'Mes_revisions-commun-methode', 'gabarits', 'template_document.html')
_SRC = open(GAB, encoding='utf-8').read()
CSS_BASE = _SRC[_SRC.index('<style>') + 7:_SRC.index('</style>')]
_scr = _SRC[_SRC.index('<script>', _SRC.index('</main>')):_SRC.rindex('</body>')]

# tolérance numérique
_scr = _scr.replace("if (answers.some(a => same(i.value, a))) {",
                    "const tol = +(i.dataset.tol || el.dataset.tol || 0.01);\n          if (answers.some(a => same(i.value, a, tol))) {")
_scr = _scr.replace("""  function same(v, a) {
    v = norm(v); a = norm(a);
    if (!v) return false;
    if (v === a) return true;
    const nv = num(v), na = num(a);
    if (nv !== null && na !== null && nv === na) return true;""",
                    """  function same(v, a, tol) {
    v = norm(v).replace(/°$/, ''); a = norm(a);
    if (!v) return false;
    if (v === a) return true;
    const nv = num(v), na = num(a);
    if (nv !== null && na !== null && nv === na) return true;
    if (nv !== null && na !== null && tol && Math.abs(nv - na) <= tol * Math.abs(na) + 1e-9) return true;""")
_scr = _scr.replace("function norm(s) { return String(s).trim().toLowerCase().replace(/[\\s_']/g, '').replace(',', '.').replace('−', '-'); }",
                    "function norm(s) { return String(s).trim().toLowerCase().replace(/[\\s_']/g, '').replace(',', '.').replace(/[−–]/g, '-'); }")
assert 'same(i.value, a, tol)' in _scr and 'tol * Math.abs(na)' in _scr
_scr = _scr.replace("window.resetAll = () => {", "window.SAME = same;\n  window.resetAll = () => {")
ENGINE = _scr

CSS_PLUS = '''
  /* --- ajouts ELE3400 --- */
  .toolbar .crumb a { color: var(--accent); }
  .prob { border: 1px solid #3d6a9c; border-radius: 10px; background: #111a26; padding: 14px 18px; margin: 36px 0 14px; }
  .prob h2 { margin: 0; border: 0; padding: 0; font-size: 1.3rem; }
  .prob .meta { color: var(--quiet); font-size: .92rem; margin-top: 2px; }
  .prob .meta b { color: #cfe3f7; }
  .data { border: 1px solid var(--line); border-left: 4px solid var(--warn); background: #1d1a10; border-radius: 8px; padding: 10px 16px; margin: 12px 0; }
  .data p { margin: 3px 0; }
  .bareme td:last-child { text-align: right; white-space: nowrap; }
  .fig { text-align: center; margin: 14px 0; }
  .fig svg { max-width: 100%; height: auto; background: #12151b; border: 1px solid var(--line); border-radius: 8px; }
  .fig .cap { color: var(--quiet); font-size: .88rem; margin-top: 4px; }
  .sq { border: 1px solid var(--line); border-radius: 9px; background: var(--surface); padding: 12px 16px; margin: 16px 0; }
  .sq > h4 { margin: 0 0 6px; color: #f0f3f6; font-size: 1.04rem; }
  .sq > h4 .pts { color: var(--warn); font-weight: 600; margin-left: 6px; }
  .sq .fields { display: grid; grid-template-columns: max-content max-content; gap: 6px 14px; align-items: center; margin: 10px 0; }
  .sq input.ans { font: inherit; font-family: ui-monospace, Consolas, monospace; width: 140px; background: var(--codebg); color: var(--ink); border: 1px solid #3a4250; border-radius: 6px; padding: 3px 8px; }
  .sq input.ans.ok { background: var(--okbg); border-color: var(--okline); color: var(--okink); }
  .sq input.ans.no { border-style: dashed; border-color: #59606c; color: var(--quiet); }
  .sq .corr { color: var(--good); font-family: ui-monospace, Consolas, monospace; margin-left: 8px; font-size: .92rem; }
  .sq textarea.work { width: 100%; min-height: 70px; background: var(--codebg); color: var(--ink); border: 1px solid #3a4250; border-radius: 6px; padding: 8px; font: inherit; font-size: .93rem; }
  .sq .sqbar { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; margin: 8px 0 4px; }
  .sq .sqres { color: var(--quiet); font-size: .92rem; }
  .sq .sqres.good { color: var(--good); }
  details.sol { border: 1px solid var(--okline); background: #10201a; border-radius: 8px; padding: 6px 12px; margin: 8px 0; }
  details.sol > summary { cursor: pointer; color: var(--good); font-weight: 600; }
  details.wh { border: 1px solid #3d6a9c; background: #111b28; border-radius: 8px; padding: 6px 12px; margin: 8px 0; }
  details.wh > summary { cursor: pointer; color: var(--accent); font-weight: 600; }
  .revoir { border: 1px solid #2d4d72; background: #0f1824; border-radius: 8px; padding: 6px 12px; margin: 8px 0 2px; font-size: .9rem; }
  .revoir b { color: #cfe3f7; }
  .res { border-left: 4px solid var(--good); background: #10201a; padding: 6px 12px; border-radius: 6px; margin: 8px 0; }
  #examtop { margin-left: auto; display: flex; gap: 10px; align-items: center; }
  #ptsbox { font-size: .9rem; color: #cfc4ec; padding: 2px 12px; border: 1px solid #5a4a80; border-radius: 14px; background: #1f1a2c; white-space: nowrap; }
  #ptsbox b { font-family: ui-monospace, Consolas, monospace; color: var(--good); }
  #exportbox { width: 100%; min-height: 180px; display: none; margin: 10px 0; background: var(--codebg); color: var(--ink); border: 1px solid var(--line); border-radius: 6px; font-family: ui-monospace, Consolas, monospace; font-size: .85rem; }
  .cover { border: 1px solid var(--line); border-radius: 10px; background: var(--surface); padding: 14px 18px; }
  .cover table td:first-child { color: var(--quiet); width: 34%; }
  .mono { font-family: ui-monospace, Consolas, monospace; }
  .eq { font-family: ui-monospace, Consolas, monospace; background: var(--codebg); border: 1px solid var(--line); border-radius: 6px; padding: 6px 12px; margin: 6px 0; display: block; white-space: pre-wrap; }
'''

EXAM_JS = r'''<script>
/* Moteur d'examen : vérification des cases, points vérifiés, sauvegarde, export */
(function () {
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const KEY = document.body.dataset.store || 'ele3400-examen';
  const saved = JSON.parse(localStorage.getItem(KEY) || '{}');
  const save = () => localStorage.setItem(KEY, JSON.stringify(saved));
  const sqs = $$('.sq');
  const got = {};
  const TOTAL = sqs.reduce((s, q) => s + (+q.dataset.pts || 0), 0);
  const box = document.getElementById('ptsnum');
  document.getElementById('ptstot').textContent = TOTAL;
  function refresh() { const t = Object.values(got).reduce((a, b) => a + b, 0); box.textContent = (Math.round(t * 10) / 10).toString().replace('.', ','); }
  sqs.forEach((q, qi) => {
    const id = q.id || ('q' + qi);
    const ins = $$('input.ans', q), ta = q.querySelector('textarea.work');
    ins.forEach((i, k) => { const key = id + ':' + k; if (saved[key]) i.value = saved[key]; i.addEventListener('input', () => { saved[key] = i.value; save(); }); i.addEventListener('keydown', e => { if (e.key === 'Enter') chk.click(); }); });
    if (ta) { const key = id + ':w'; if (saved[key]) ta.value = saved[key]; ta.addEventListener('input', () => { saved[key] = ta.value; save(); }); }
    const bar = document.createElement('div'); bar.className = 'sqbar';
    const chk = document.createElement('button'); chk.className = 'chk'; chk.textContent = ins.length ? 'Vérifier mes cases' : 'Voir le corrigé';
    const rst = document.createElement('button'); rst.textContent = 'Recommencer';
    const res = document.createElement('span'); res.className = 'sqres';
    bar.append(chk, rst);
    if (q.dataset.claude) { const ask = document.createElement('button'); ask.textContent = 'Demander à Claude si ma réponse est bonne'; ask.onclick = () => askClaude(q); bar.append(ask); }
    bar.append(res);
    const anchor = q.querySelector('details.sol');
    q.insertBefore(bar, anchor);
    chk.onclick = () => {
      let good = 0;
      ins.forEach(i => {
        const answers = i.dataset.ans.split('|'), tol = +(i.dataset.tol || 0.01);
        i.classList.remove('ok', 'no'); const old = i.parentElement.querySelector('.corr'); if (old) old.remove();
        if (answers.some(a => window.SAME(i.value, a, tol))) { i.classList.add('ok'); good++; }
        else { i.classList.add('no'); const c = document.createElement('span'); c.className = 'corr'; c.textContent = '→ ' + (i.dataset.show || answers[0]); i.after(c); }
        i.readOnly = true;
      });
      const pts = +q.dataset.pts || 0;
      if (ins.length) {
        got[id] = Math.round(pts * good / ins.length * 10) / 10;
        res.textContent = good + '/' + ins.length + ' cases justes · ' + got[id].toString().replace('.', ',') + ' / ' + pts + ' points vérifiés';
        res.className = 'sqres' + (good === ins.length ? ' good' : '');
      } else res.textContent = 'Compare ta démarche au corrigé.';
      q.querySelectorAll('details.sol, details.wh').forEach(d => d.open = true);
      refresh();
    };
    rst.onclick = () => {
      ins.forEach((i, k) => { i.value = ''; i.readOnly = false; i.classList.remove('ok', 'no'); const c = i.parentElement.querySelector('.corr'); if (c) c.remove(); delete saved[id + ':' + k]; });
      if (ta) { ta.value = ''; delete saved[id + ':w']; }
      save(); delete got[id]; res.textContent = ''; q.querySelectorAll('details.sol, details.wh').forEach(d => d.open = false); refresh();
    };
  });
  function textOf(el) { const c = el.cloneNode(true); c.querySelectorAll('.vtip, details, .sqbar, .fields, textarea, .revoir').forEach(x => x.remove()); return c.textContent.replace(/\s+/g, ' ').trim(); }
  function askClaude(q) {
    const ins = $$('input.ans', q), ta = q.querySelector('textarea.work');
    const sol = q.querySelector('details.sol');
    const t = 'Je révise ELE3400 (électrotechnique). Voici une question d\'examen, ma réponse et le corrigé. Dis-moi si ma démarche est bonne et ce qui manque.\n\nQuestion : ' + textOf(q) +
      '\n\nMa réponse : ' + (ta ? ta.value : '') + ' ' + ins.map(i => i.value).join(' ; ') + '\n\nCorrigé : ' + (sol ? sol.textContent.replace(/\s+/g, ' ').trim() : '');
    if (navigator.clipboard) navigator.clipboard.writeText(t).catch(() => {});
    window.open('https://claude.ai/new?q=' + encodeURIComponent(t.slice(0, 6000)), '_blank');
  }
  window.exportAnswers = () => {
    const out = [];
    sqs.forEach(q => {
      out.push(q.querySelector('h4').textContent.trim());
      $$('input.ans', q).forEach(i => {
        const lab = (i.closest('.fields') && i.parentElement.previousElementSibling) ? i.parentElement.previousElementSibling.textContent.trim() : '';
        const answers = i.dataset.ans.split('|'), tol = +(i.dataset.tol || 0.01);
        const st = !i.value.trim() ? '[VIDE]' : (answers.some(a => window.SAME(i.value, a, tol)) ? '[JUSTE]' : '[FAUX]');
        out.push('  ' + st + ' ' + lab + ' : ' + (i.value || '-') + (st === '[FAUX]' ? '  (attendu ' + (i.dataset.show || answers[0]) + ')' : ''));
      });
      const ta = q.querySelector('textarea.work');
      if (ta && ta.value.trim()) out.push('  [À CORRIGER PAR CLAUDE] démarche : ' + ta.value.trim());
      out.push('');
    });
    const tb = document.getElementById('exportbox'); tb.style.display = 'block'; tb.value = out.join('\n'); tb.select();
    if (navigator.clipboard) navigator.clipboard.writeText(tb.value).catch(() => {});
  };
  window.resetExam = () => { if (!confirm('Effacer toutes tes réponses ?')) return; localStorage.removeItem(KEY); location.reload(); };
  refresh();
})();
</script>
'''


def vt(word, tip, voc=False, label=None):
    """Mot surligné avec infobulle (violet = sigle, turquoise = vocabulaire)."""
    return '<span class="vt%s" tabindex="0" data-t="%s">%s<span class="vtip">%s</span></span>' % (' voc' if voc else '', label or word, word, tip)


VTNOTE = ('<p class="vtnote">Mots surlignés : passe la souris dessus (sans cliquer) pour voir une explication rapide. '
          + vt('violet', 'un sigle (abréviation) : son nom complet et ce qu\'il veut dire', label='Violet') + ' = sigle, '
          + vt('turquoise', 'un mot de vocabulaire technique du cours', True, 'Turquoise') + ' = vocabulaire. Tout est regroupé dans le <a href="#lexique">lexique</a> à la fin.</p>')


def page(title, crumb, body, store, exam=False, toolbar_extra=''):
    tb = ('<div class="toolbar">'
          + ('<button onclick="toggleAll(true)">Ouvrir tous les corrigés</button><button onclick="toggleAll(false)">Les fermer</button>'
             '<button onclick="exportAnswers()">Exporter mes réponses</button><button onclick="resetExam()">Tout effacer</button>' if exam else
             '<button onclick="resetAll()">Recommencer toutes les questions</button><button onclick="toggleAll(true)">Ouvrir les solutions</button><button onclick="toggleAll(false)">Les fermer</button>')
          + '<span class="crumb"><a href="../00_COMMENCER_ICI.html">Accueil</a> › %s <span id="cur"></span></span>' % crumb
          + toolbar_extra + '</div>')
    return ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<style>%s%s</style>\n</head>\n<body data-checks="%s-checks" data-store="%s">\n<main>\n%s\n%s\n</main>\n%s%s</body>\n</html>\n'
            % (title, CSS_BASE, CSS_PLUS, store, store, tb, body, ENGINE, EXAM_JS if exam else ''))


def ecrire(path, html):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(html)
    print('écrit :', path, len(html), 'octets')


# ---------- aides de balisage pour les documents d'exercices ----------
def mcq(q, opts, ok, fb, multi=False, first=False, label=''):
    oks = ok if isinstance(ok, (list, tuple)) else [ok]
    import hashlib
    h = int(hashlib.md5(q.encode('utf-8')).hexdigest(), 16)
    idx = list(range(len(opts)))
    for i in range(len(idx) - 1, 0, -1):  # mélange déterministe (Fisher-Yates sur le hachage de la question)
        h, r = divmod(h, i + 1)
        idx[i], idx[r] = idx[r], idx[i]
    oks = [idx.index(k) for k in oks]
    opts = [opts[k] for k in idx]
    o = ''.join('<button class="opt"%s>%s</button>' % (' data-ok' if i in oks else '', t) for i, t in enumerate(opts))
    return '<div class="ix mcq%s"%s%s>\n<p class="ix-q">%s</p>\n<div class="opts">%s</div>\n<div class="fb">%s</div>\n</div>\n' % (
        ' first' if first else '', ' data-multi' if multi else '', (' data-label="%s"' % label) if label else '', q, o, fb)


def order(q, items, fb, extra=()):
    return ('<div class="ix order">\n<p class="ix-q">%s</p>\n<ul class="src">%s</ul>\n%s<div class="fb">%s</div>\n</div>\n'
            % (q, ''.join('<li>%s</li>' % i for i in items), ('<ul class="extra">%s</ul>\n' % ''.join('<li>%s</li>' % i for i in extra)) if extra else '', fb))


def sort(q, buckets, items, fb):
    return ('<div class="ix sort" data-buckets="%s">\n<p class="ix-q">%s</p>\n<ul class="src">%s</ul>\n<div class="fb">%s</div>\n</div>\n'
            % ('|'.join(buckets), q, ''.join('<li data-b="%d">%s</li>' % (b, t) for t, b in items), fb))


def match(q, pairs, fb):
    return ('<div class="ix match">\n<p class="ix-q">%s</p>\n<ul class="src">%s</ul>\n<div class="fb">%s</div>\n</div>\n'
            % (q, ''.join('<li><span>%s</span><span>%s</span></li>' % p for p in pairs), fb))


def grid(q, opts, rows, fb):
    return ('<div class="ix grid" data-opts="%s">\n<p class="ix-q">%s</p>\n<ul class="src">%s</ul>\n<div class="fb">%s</div>\n</div>\n'
            % ('|'.join(opts), q, ''.join('<li data-a="%d">%s</li>' % (a, t) for t, a in rows), fb))


def fillq(q, fields, fb, label=''):
    """fields : liste de (étiquette, réponses 'a|b', tolérance)."""
    f = ''.join('<span>%s</span><span><input class="blank" data-ans="%s" data-tol="%s"></span>' % (l, a, t) for l, a, t in fields)
    return ('<div class="ix fill"%s>\n<p class="ix-q">%s</p>\n<div class="fields">%s</div>\n<div class="fb">%s</div>\n</div>\n'
            % ((' data-label="%s"' % label) if label else '', q, f, fb))


def stepper(q, steps, label='Pas à pas'):
    return ('<div class="ix stepper" data-label="%s">\n<p class="ix-q">%s</p>\n%s</div>\n'
            % (label, q, ''.join('<div class="step"><h4>%s</h4>%s</div>' % s for s in steps)))


def write(q, fb, label=''):
    return '<div class="ix write"%s>\n<p class="ix-q">%s</p>\n<div class="fb">%s</div>\n</div>\n' % ((' data-label="%s"' % label) if label else '', q, fb)


def head_sec(num, sid, titre, but, tache, diff):
    nd = {1: 'très facile', 2: 'facile', 3: 'moyenne', 4: 'difficile', 5: 'très difficile'}[diff]
    return ('<h2 id="%s">%s. %s</h2>\n<p class="goal"><strong>But :</strong> %s</p>\n<div class="task"><strong>Tu dois être capable de :</strong> %s</div>\n<div class="diff">Difficulté : %d/5 · %s</div>\n'
            % (sid, num, titre, but, tache, diff, nd))


def probleme(titre, enonce, hint, sol, fields, fb, minutes=None, label='Tes réponses'):
    """Problème court : énoncé, chrono facultatif, indice, solution, puis cases à vérifier."""
    t = '<div class="timer" data-min="%d"></div>' % minutes if minutes else ''
    return ('<div class="q">\n<h4>%s</h4>\n%s\n%s\n<details class="hint"><summary>Indice</summary>%s</details>\n<details><summary>Solution</summary>%s</details>\n</div>\n%s'
            % (titre, t, enonce, hint, sol, fillq('', fields, fb, label)))


def lexique(sigles, voc=()):
    h = '<h2 id="lexique">Lexique des sigles et du vocabulaire</h2>\n<h3>Sigles et symboles</h3>\n<table class="lexique"><tr><th>Sigle</th><th>Signification</th></tr>'
    h += ''.join('<tr><td>%s</td><td>%s</td></tr>' % s for s in sorted(sigles, key=lambda x: re.sub('<[^>]+>', '', x[0]).lower()))
    h += '</table>\n'
    if voc:
        h += '<h3>Vocabulaire</h3>\n<table class="lexique voc"><tr><th>Mot</th><th>Signification</th></tr>'
        h += ''.join('<tr><td>%s</td><td>%s</td></tr>' % s for s in sorted(voc, key=lambda x: x[0].lower()))
        h += '</table>\n'
    return h
