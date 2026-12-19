#!/usr/bin/env python3
"""Version iPad (PDF à annoter au stylet, par exemple dans GoodNotes) du cahier d'examen formatif.
Produit exercices/examen_formatif_ipad.pdf (31 pages vierges à remplir) et exercices/examen_formatif_ipad_corrige.pdf.
Réutilise contenu_examen_cahier.py et les fonctions de construire_examen_cahier.py ; ne modifie pas la version ordinateur.
Demande Edge ou Chrome, PyMuPDF et numpy. Lancer avec : python -X utf8"""
import base64
import os
import re
import subprocess
import sys
import tempfile

import fitz
import numpy as np

import construire_examen_cahier as C
from contenu_examen_cahier import contenu

EX = os.path.join(C.ICI, '..', 'exercices')
NAV = next((p for p in (r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                        r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
                        r'C:\Program Files\Microsoft\Edge\Application\msedge.exe') if os.path.exists(p)), None)
FOND = np.array([0x16, 0x19, 0x1e]) / 255


def figure_sombre(m):
    """même rendu que le filtre CSS de la version ordinateur, mais calculé d'avance (le PDF reste léger et fiable)"""
    px = fitz.Pixmap(base64.b64decode(m.group(1)))
    a = 1 - np.frombuffer(px.samples, np.uint8).reshape(px.height, px.width, px.n)[:, :, :3] / 255
    h = np.array([[-.574, 1.430, .144], [.426, .430, .144], [.426, 1.430, -.856]])  # hue-rotate(180deg)
    a = np.clip(a @ h.T, 0, 1)
    a = 1 - (1 - a) * (1 - FOND)
    o = fitz.Pixmap(fitz.csRGB, px.width, px.height, (a * 255).round().astype(np.uint8).tobytes(), False)
    return 'data:image/png;base64,' + base64.b64encode(o.tobytes('png')).decode()


CSS = '''@page{size:8.5in 11in;margin:0}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{background:#16191e}
.sheet{width:816px;height:1056px;min-height:0;margin:0;border:0;overflow:hidden;break-after:page;padding:34px 46px 24px}
.sheet:last-child{break-after:auto}
figure img{filter:none;mix-blend-mode:normal}
.eq{overflow:visible}
.rep{min-height:0}.vide{flex:1}
.res{height:104px}
.pts{font:700 15px var(--sans);text-align:right;padding-top:8px}.ft{padding-top:8px}
'''
JS_EXAMEN = '''
document.querySelectorAll('.rep').forEach(r=>{const v=document.createElement('div');v.className='vide';r.querySelector('textarea').replaceWith(v);const c=r.querySelector('.ch');if(c)c.remove()});
document.querySelectorAll('.q').forEach(q=>{q.querySelector('.cor').remove();const n=q.querySelector('.note'),d=document.createElement('div');d.className='pts';d.textContent='Points : ______ / '+q.dataset.max;n.replaceWith(d)});
'''
JS_CORRIGE = '''
document.querySelectorAll('.sheet:not(.qs)').forEach(s=>s.remove());
document.querySelectorAll('.hd').forEach(h=>h.innerHTML='<span>Corrigé du professeur, commenté</span><span>ELE3400 · Examen formatif</span><span>Automne 2026</span>');
document.querySelectorAll('.q').forEach(q=>{q.querySelector('.rep').remove();q.querySelector('.note').remove();q.style.flex='none';q.querySelector('.cor').style.marginTop='4px'});
document.querySelectorAll('.cor,.st').forEach(x=>x.hidden=false);
const bas=s=>s.querySelector('.q').getBoundingClientRect().bottom-s.getBoundingClientRect().top;
for(const s of [...document.querySelectorAll('.sheet')]){let c=s;
  while(bas(c)>996){const n=c.cloneNode(true);n.removeAttribute('id');const cb=c.querySelector('.cb'),nb=n.querySelector('.cb');nb.innerHTML='';
    const code=n.querySelector('.q').dataset.q;n.querySelector('.en').innerHTML='<b>'+code+')</b> (suite)';n.querySelector('.rm').remove();
    while(bas(c)>996&&cb.children.length>1)nb.prepend(cb.lastElementChild);
    if(!nb.children.length)throw Error('étape trop longue '+code);
    cb.style.paddingBottom='6px';c.after(n);c=n}}
const f=document.querySelectorAll('.ft');f.forEach((x,i)=>x.textContent='Page '+(i+1)+' sur '+f.length);
'''


def pdf(nom, corps, js):
    with open(os.path.join(C.ICI, 'gabarit_examen_cahier.html'), encoding='utf-8') as f:
        css = re.search(r'<style>(.*?)</style>', f.read(), re.S).group(1)
    css = re.sub(r'@media\(max-width:860px\)\{.*?\n(?=/\*|$)', '', css, flags=re.S)
    page = '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>ELE3400 · Examen formatif</title><style>%s%s</style></head><body>%s<script>%s</script></body></html>' % (css, CSS, corps, js)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        h, p = os.path.join(d, 'x.html'), os.path.join(d, 'x.pdf')
        with open(h, 'w', encoding='utf-8') as f:
            f.write(page)
        subprocess.run([NAV, '--headless', '--disable-gpu', '--user-data-dir=' + os.path.join(d, 'profil'), '--no-pdf-header-footer',
                        '--print-to-pdf=' + p, 'file:///' + h.replace('\\', '/')], check=True, timeout=90, capture_output=True)
        doc = fitz.open(p)
        toc = []
        for i, pg in enumerate(doc):
            t = pg.get_text()
            m = re.search(r'PROBLÈME (P\d) · ([^\n]+)', t)
            q = re.search(r'\b(P\d\.[a-f])\)(?! \(suite)', t)
            if m:
                toc.append([1, m.group(1) + ' · ' + m.group(2), i + 1])
            elif q:
                toc.append([2 if nom.endswith('ipad.pdf') else 1, q.group(1), i + 1])
            elif 'FEUILLE SUPP' in t:
                toc.append([1, 'Feuille supplémentaire', i + 1])
        doc.set_toc(toc)
        doc.save(os.path.join(EX, nom), garbage=4, deflate=True)
        print(nom, len(doc), 'pages,', len(toc), 'signets,', os.path.getsize(os.path.join(EX, nom)) // 1024, 'Ko')
        doc.close()


if __name__ == '__main__':
    if not NAV:
        sys.exit('Chrome ou Edge introuvable.')
    corps = contenu(vars(C))
    for i in range(1, 5):
        corps += C.feuille('<p class="en"><b>FEUILLE SUPPLÉMENTAIRE %d</b> · indiquez clairement le numéro de la question</p><div class="rep" style="margin-top:8px"><textarea></textarea><div class="res"><b>RÉSULTAT</b></div></div>' % i)
    corps = re.sub(r'data:image/png;base64,([^"]+)', figure_sombre, corps)
    pdf('examen_formatif_ipad.pdf', corps, JS_EXAMEN)
    pdf('examen_formatif_ipad_corrige.pdf', corps, JS_CORRIGE)
