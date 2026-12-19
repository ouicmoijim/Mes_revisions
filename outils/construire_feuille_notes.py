#!/usr/bin/env python3
"""Construit « feuille_de_notes.html » : formules absentes de l'aide-mémoire du prof et concepts en mots clés,
à recopier sur la feuille personnelle (aucun exemple chiffré résolu : interdit). Lancer avec : python -X utf8"""
import os

import construire_examen_cahier as C

C.LET.update({'delta': 'δ', 'Sigma': 'Σ', 'tan': 'tan', 'arctan': 'arctan', 'theta': 'θ'})
C.SYM.update({'propto': '∝', 'pm': '±', 'mp': '∓'})
OUT = os.path.join(C.ICI, '..', 'feuille_de_notes.html')

# (titre, déjà fourni, [(priorité, formule, quand l'utiliser)], [mots clés])
CH = [
 ('Bases · circuits CA', 'rien : supposé connu', [
  (1, r'|\b{Z}| = \sqrt{R^2+X^2} \quad \varphi = \arctan\frac{X}{R}', 'Passer une impédance en polaire. Si la partie réelle est négative : ajouter 180°.'),
  (1, r'P = RI^2 \quad Q = XI^2', 'Par phase, avec le courant **dans** l’impédance. Fois 3 si équilibré.'),
  (1, r'Q = P\tan\varphi = \pm\sqrt{S^2-P^2} \quad S = \frac{P}{\r{FP}}', 'Moteur ou charge donnés par S ou P et FP. Signe + si AR, − si AV.'),
  (0, r'\b{I} = \frac{S}{V}\angle\mp\varphi', 'Tension à 0°. AR : angle −φ ; AV : angle +φ.'),
  (0, r'\b{Y} = \frac{1}{\b{Z}} = \frac{R-jX}{R^2+X^2}', 'Admittances pour Millman.'),
  (0, r'X_L = \omega L \quad X_C = \frac{1}{\omega C}', 'Passer de L ou C à une réactance.'),
 ], ['AR = inductif = Q &gt; 0 = I en retard', 'AV = capacitif = Q &lt; 0 = I en avance', '× et ÷ : polaire', '+ et − : rectangulaire', 'jamais additionner les S ni les modules']),
 ('Ch. 4 · Triphasé équilibré', 'V et I en Y et Δ, P, Q, S, compensation, deux wattmètres, per-unit', [
  (1, r'P = \Sigma P_k \quad Q = \Sigma Q_k \quad S = \sqrt{P^2+Q^2} \quad I_L = \frac{S}{\sqrt{3}V_L}', 'Boucherot : plusieurs charges sur la même barre.'),
  (1, r'\b{V}_s = \b{V}_\r{ph} + \b{Z}_\ell\b{I}_L \quad V_{Ls} = \sqrt{3}V_s', 'Tension à la source, méthode des phaseurs (par phase).'),
  (0, r'P_\Delta = 3P_Y', 'Mêmes impédances, même tension de ligne : Δ contre Y.'),
 ], ['équivalent monophasé', 'Δ → Y : Z/3', 'phase ou ligne ?', 'Y : √3 sur V', 'Δ : √3 sur I', 'Q avec son signe', 'FP → AR ou AV']),
 ('Ch. 5 · Triphasé déséquilibré', 'lois d’Ohm par phase, Millman sans neutre, deux wattmètres, composantes symétriques, défaut phase-terre', [
  (1, r'P = \Sigma R_kI_k^2 \quad Q = \Sigma X_kI_k^2', 'Le plus rapide : modules seulement, phase par phase.'),
  (1, r'a\b{X} : +120° \quad a^2\b{X} : -120°', 'Composantes symétriques : seul l’angle change.'),
  (0, r'\b{V}_\r{nN} = \frac{\b{V}_a\b{Y}_a+\b{V}_b\b{Y}_b+\b{V}_c\b{Y}_c}{\b{Y}_a+\b{Y}_b+\b{Y}_c+\b{Y}_N}', 'Neutre avec impédance. Neutre coupé : Y<sub>N</sub> = 0.'),
  (0, r'\b{I}_a+\b{I}_b+\b{I}_c = 0', 'Contrôle quand il n’y a pas de neutre.'),
 ], ['neutre fermé → V source sur chaque phase', 'neutre coupé → Millman → surtension', 'pas de formule en √3 ni en 3VI', 'numérateur de Millman = I<sub>N</sub> neutre fermé', 'directe : a sur b, a² sur c', 'inverse : a² sur b, a sur c', 'homopolaire ↔ neutre']),
 ('Ch. 3 · Transformateur monophasé', 'm, ramènement, essais, u<sub>cc</sub>, régulation, rendement, x<sub>opt</sub>', [
  (1, r'S_\r{opt} = x_\r{opt}S_n \quad P_\r{opt} = S_\r{opt}\r{FP} \quad \eta_\r{max} = \frac{P_\r{opt}}{P_\r{opt}+2p_\r{fer}}', 'Rendement maximal.'),
  (0, r'I_0^2 = I_\r{fe}^2+I_m^2', 'Contrôle de l’essai à vide.'),
  (0, r'I_{cc,\r{défaut}} = \frac{I_n}{u_\r{cc}}', 'Courant de court-circuit sous tension nominale (u<sub>cc</sub> en fraction, pas en %).'),
 ], ['à vide → fer → parallèle → R = V²/P', 'court-circuit → cuivre → série → R = P/I²', 'quel côté est fait l’essai ?', 'Z vers HT : × m² ; vers BT : ÷ m²', 'Kapp', 'monophasé : pas de √3', 'p<sub>cu</sub> ∝ x², p<sub>fer</sub> constant', 'capacitif → ε peut être négatif']),
 ('Ch. 7 · Machine asynchrone', 'n<sub>s</sub>, s, bilan de puissance, I<sub>2</sub>′, P<sub>tr</sub>, essais, étoile-triangle, V/f', [
  (1, r"I_d = \frac{V}{\sqrt{(R_1+R_2')^2+X_\r{eq}^2}} \quad T_d = \frac{3R_2'I_d^2}{\omega_s}", 'Démarrage direct : s = 1, branche X<sub>m</sub> négligée.'),
  (1, r"T = \frac{3V^2\frac{R_2'}{s}}{\omega_s[(R_1+\frac{R_2'}{s})^2+X_\r{eq}^2]}", 'Couple à n’importe quel glissement.'),
  (1, r"T_\r{max} = \frac{3V^2}{2\omega_s(R_1+\sqrt{R_1^2+X_\r{eq}^2})} \quad s_{T\r{max}} = \frac{R_2'}{\sqrt{R_1^2+X_\r{eq}^2}}", 'Couple maximal. T<sub>max</sub> ne dépend pas de R<sub>2</sub>′.'),
  (0, r"\b{I}_L = \b{I}_2'+\b{I}_m \quad \b{I}_m = \frac{V}{X_m}\angle -90°", 'Courant de ligne avec le schéma complet.'),
  (0, r'I_d \propto V \quad T_d \propto V^2', 'Démarrage sous tension réduite, même fréquence.'),
  (0, r'R_{\theta2} = R_{\theta1}\frac{235+\theta_2}{235+\theta_1}', 'Résistance du cuivre à chaud (θ en °C).'),
 ], ['p = nombre total de pôles', 'P<sub>a</sub> → −p<sub>js</sub> −p<sub>fer</sub> → P<sub>tr</sub> → −p<sub>jr</sub> → P<sub>em</sub> → −p<sub>mec</sub> → P<sub>u</sub>', 'schéma par phase : V<sub>L</sub>/√3', 'démarrage : s = 1, pas de ω', 'T<sub>d</sub> &gt; T charge → démarre', 'X<sub>m</sub> en parallèle : ne change ni I<sub>2</sub>′ ni T', 'V/f constant = flux constant', 'V/f, même couple → garder n<sub>gl</sub> en tr/min, pas s', 'P<sub>u</sub> avec ω, P<sub>tr</sub> avec ω<sub>s</sub>']),
 ('Ch. 8 · Transformateurs triphasés', 'm, m<sub>g</sub>, tableau des couplages, indice en 4 étapes, β, p<sub>t</sub>, η, ligne et V<sub>Ls</sub>', [
  (1, r'S_n = 3S_\r{unité} \quad P_0 = 3P_{0,\r{unité}} \quad P_\r{cc} = 3P_{\r{cc,unité}}', 'Banc de trois monophasés.'),
  (1, r'\b{V}_\r{AN} : -30° \quad \b{V}_\r{BN} : -150° \quad \b{V}_\r{CN} : +90°', 'Référence V<sub>AB</sub> à 0°, séquence directe.'),
  (1, r'\b{V}_\r{BA} : 180° \quad \b{V}_\r{CB} : +60° \quad \b{V}_\r{AC} : -60°', 'Indices inversés = ajouter 180°. Idem V<sub>na</sub> = −V<sub>an</sub>.'),
 ], ['m = enroulements, m<sub>g</sub> = lignes', 'plaque d’une unité = enroulement', 'β &lt; 1 → banc suffisant', 'β avec S, η avec P', 'ligne côté HT → I<sub>L1</sub>', 'point (•) → même angle', 'neutre du côté du point → +180°', 'Yd, Dy impairs', 'Yy, Dd pairs', 'h négatif → +12', 'contrôle : m I<sub>1</sub> = I<sub>2</sub> (enroulements)', 'β optimal : comme x<sub>opt</sub>']),
]

CSS = '''
:root{color-scheme:dark;--ink:#e4e6ea;--soft:#9aa3af;--hair:#2f353e;--bleu:#8fb8ea;--jaune:#e3c57a;--vert:#7ee787}
*{box-sizing:border-box}body{margin:0;background:#101317;color:var(--ink);font:16px/1.45 Calibri,"Segoe UI",system-ui,sans-serif}
main{max-width:1080px;margin:0 auto;padding:30px 22px 60px}
h1{font-size:28px;margin:0 0 6px;line-height:1.2}h2{font-size:22px;margin:40px 0 4px;padding-top:14px;border-top:1px solid #59616d}
.s{color:var(--soft);margin:0 0 4px;max-width:76ch}.s b{color:var(--ink)}a{color:var(--bleu)}
.leg{display:inline-block;width:4px;height:15px;background:var(--jaune);vertical-align:-2px;margin-right:6px}
h3{font-size:17px;margin:24px 0 0;color:var(--bleu)}.d{color:var(--soft);font-size:14px;margin:1px 0 6px}
label{display:grid;grid-template-columns:22px minmax(0,1.25fr) minmax(0,1fr);gap:4px 14px;align-items:center;padding:8px 10px;border-bottom:1px solid var(--hair);border-left:4px solid transparent;cursor:pointer}
label:hover{background:#171b21}label.p{border-left-color:var(--jaune)}
label input{width:17px;height:17px;accent-color:#3fa452;margin:0}
.fo{overflow-x:auto;overflow-y:hidden;padding:5px 0}.fo math{font-family:"Cambria Math","STIX Two Math",math;font-size:1.14em;text-align:left;margin:0}
.ov{border-top:1.2px solid currentColor;padding-top:2px}
label:has(:checked) .fo,label:has(:checked) .q{opacity:.38}.q{color:#c3cad4;font-size:15px}
dl{display:grid;grid-template-columns:210px 1fr;margin:8px 0 0}dt,dd{margin:0;padding:11px 0;border-bottom:1px solid var(--hair)}
dt{font-weight:700;color:var(--bleu);padding-right:14px}dd{display:flex;flex-wrap:wrap;gap:7px}
dd span{background:#1b222c;border:1px solid #3c4a5e;border-radius:4px;padding:2px 9px;color:#d5e0ee}
:focus-visible{outline:2px solid var(--bleu);outline-offset:1px}
@media(max-width:700px){label{grid-template-columns:22px minmax(0,1fr)}.q{grid-column:2}dl{grid-template-columns:1fr}dt{border:0;padding-bottom:0}}
'''
JS = '''
const K='ele3400-feuille-notes';let S={};try{S=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
document.querySelectorAll('input').forEach(e=>{e.checked=!!S[e.id];e.onchange=()=>{S[e.id]=e.checked;try{localStorage.setItem(K,JSON.stringify(S))}catch(x){}}});
'''

if __name__ == '__main__':
    f = k = ''
    n = 0
    for i, (titre, deja, forms, mots) in enumerate(CH):
        f += '<h3>%s</h3><p class="d">Déjà dans l’aide-mémoire : %s</p>' % (titre, deja)
        for j, (pr, tex, quand) in enumerate(forms):
            n += 1
            f += '<label%s><input type="checkbox" id="f%d_%d" autocomplete="off"><span class="fo">%s</span><span class="q">%s</span></label>\n' % (
                ' class="p"' if pr else '', i, j, C.mml(tex, True), C.tx(quand))
        k += '<dt>%s</dt><dd>%s</dd>\n' % (titre, ''.join('<span>%s</span>' % m for m in mots))
    page = '''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ELE3400 · Ma feuille de notes</title><style>%s</style></head><body><main>
<h1>Ma feuille de notes</h1>
<p class="s">Seulement ce qui <b>n’est pas</b> dans l’<a href="exercices/aide_memoire.html">aide-mémoire</a> fourni à l’examen. Une feuille recto verso ; démarches permises, <b>aucun exemple chiffré résolu</b>.</p>
<p class="s"><span class="leg"></span>Trait jaune : à recopier en premier. Coche une ligne quand elle est sur ta feuille.</p>
<h2>Formules</h2>%s
<h2>Concepts</h2><dl>%s</dl>
<p class="s" style="margin-top:22px">AR : arrière · AV : avant · FP : facteur de puissance · HT, BT : haute et basse tension · Y, Δ : étoile, triangle · p<sub>js</sub>, p<sub>jr</sub> : pertes Joule au stator, au rotor · n<sub>gl</sub> : vitesse de glissement</p>
</main><script>%s</script></body></html>''' % (CSS, f, k, JS)
    with open(OUT, 'w', encoding='utf-8', newline='\n') as h:
        h.write(page)
    print('ok', n, 'formules')
