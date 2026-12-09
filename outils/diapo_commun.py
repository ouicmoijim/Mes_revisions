"""Module commun des diaporamas animés (style, navigation, animations pas à pas)."""
import os

def caps(items):
    """items : liste de textes, l'index = numéro d'étape."""
    h = '<div class="caps">'
    for i, t in enumerate(items):
        lab = 'Départ' if i == 0 else 'Étape %d' % i
        h += '<div class="cap" data-s="%d" data-e="%d"><span class="n">%s</span><span>%s</span></div>' % (i, i, lab, t)
    return h + '</div>'


def sig(t):
    return '<div class="sig"><b>Sigles introduits ici :</b> %s</div>' % t if t else ''


def head(kicker, title, but):
    return ('<header><div class="kicker">%s</div><h2>%s</h2><div class="but"><b>But :</b> %s</div></header>'
            % (kicker, title, but))


def slide(steps, title, inner):
    return '<section class="slide" data-steps="%d" data-title="%s">%s</section>\n' % (steps, title, inner)


CSS = r'''
:root{--bg:#0f1115;--surface:#171a21;--surface2:#1e222b;--ink:#e3e6eb;--quiet:#9aa4b2;--line:#2c323d;--accent:#6cb6ff;--good:#7ee787;--warn:#f2cc60;--bad:#ff8b80;--violet:#d2a8ff}
*{box-sizing:border-box}
html{color-scheme:dark}
html,body{margin:0;height:100%;background:#090b0e;color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow:hidden}
a{color:var(--accent)}
code,.mono{font-family:ui-monospace,"SFMono-Regular",Consolas,monospace}
#stage{position:absolute;left:50%;top:50%;width:1280px;height:780px;transform-origin:center center;background:var(--bg);border:1px solid var(--line);border-radius:12px;overflow:hidden}
#crumb{position:absolute;top:0;left:0;right:0;height:34px;padding:7px 40px;font-size:14px;color:var(--quiet);border-bottom:1px solid var(--line);background:#12151b}
#crumb a{text-decoration:none}#crumb b{color:var(--ink);font-weight:600}
.slide{position:absolute;inset:34px 0 50px 0;display:none}
.slide.cur{display:block}
.slide header{position:absolute;top:10px;left:40px;right:40px}
.kicker{color:var(--accent);font-size:13px;letter-spacing:.07em;text-transform:uppercase;font-weight:600}
.slide h2{margin:2px 0 3px;font-size:28px;line-height:1.2}
.but{font-size:15px;color:var(--quiet)}.but b{color:var(--accent)}
.content{position:absolute;top:96px;left:40px;right:40px;height:466px}
.caps{position:absolute;top:568px;left:40px;right:40px;height:66px}
.cap{position:absolute;inset:0;display:flex;align-items:center;gap:12px;background:#13202f;border:1px solid #3d6a9c;border-left:5px solid var(--accent);border-radius:8px;padding:6px 16px;font-size:17px;line-height:1.35;color:#d8e6f5}
.cap .n{font-weight:700;color:var(--warn);white-space:nowrap;min-width:64px}
.sig{position:absolute;top:640px;left:40px;right:40px;font-size:12.5px;line-height:1.35;color:var(--quiet)}
.sig b{color:#d6cbf3;font-weight:600}.sig code{font-size:12px}
#nav{position:absolute;left:0;right:0;bottom:0;height:50px;border-top:1px solid var(--line);background:#12151b;display:flex;align-items:center;gap:12px;padding:0 40px}
#nav button{background:var(--surface2);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:6px 14px;font-size:14px;cursor:pointer}
#nav button:hover{border-color:var(--accent)}
#nav #next{background:#13202f;border-color:#3d6a9c}
#where{font-size:14px;color:var(--quiet);min-width:190px}
#dots{display:flex;gap:6px;margin-left:auto}
#dots button{width:26px;height:26px;padding:0;font-size:12px;border-radius:50%}
#dots button.on{background:#2a2412;border-color:var(--warn);color:#f6e3a8}
#prog{position:absolute;left:0;bottom:50px;height:3px;background:var(--accent);transition:width .3s}
[data-s]{transition:opacity .45s ease}
[data-pos]{transition:transform .7s ease}
.off{opacity:0!important;pointer-events:none!important}
svg{display:block;overflow:visible}
svg text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
svg text:not([fill]){fill:var(--ink)}
svg text:not([font-size]){font-size:16px}
svg text.mono{font-family:ui-monospace,Consolas,monospace}
svg .q{fill:var(--quiet)}
svg .bx{fill:#171a21;stroke:#3a4250;stroke-width:1.5;transition:fill .35s,stroke .35s}
svg .bx.b{fill:#13202f;stroke:#3d6a9c}
svg .bx.g{fill:#13261a;stroke:#2f6b3f}
svg .bx.v{fill:#211a2e;stroke:#6b4f99}
svg .bx.y{fill:#2a2412;stroke:#8a7430}
svg .bx.gap{fill:none;stroke:#2c323d;stroke-dasharray:4 4}
svg .hl .bx,svg .bx.hl{fill:#2a2412;stroke:#f2cc60;stroke-width:2.5}
svg .lamp{fill:#222833;stroke:#3a4250;stroke-width:2}
svg .lampon{fill:#f2cc60;filter:drop-shadow(0 0 6px #f2cc60)}
svg .wire{stroke:#3a4250;stroke-width:3;fill:none;transition:stroke .3s}
svg .wire.hl{stroke:#f2cc60;stroke-dasharray:10 8;animation:flow .7s linear infinite}
svg .flow{stroke:#f2cc60;stroke-width:3.5;fill:none;stroke-dasharray:10 8;animation:flow .7s linear infinite}
svg .flowg{stroke:#7ee787;stroke-width:2.5;fill:none;stroke-dasharray:8 6;animation:flow .7s linear infinite}
svg .mk line{stroke:#4a5263}svg .mk text{fill:var(--quiet)}
svg .mk.hl line{stroke:#f2cc60}svg .mk.hl text{fill:#f6e3a8;font-weight:700}
@keyframes flow{to{stroke-dashoffset:-18}}
.card{background:var(--surface);border:1px solid var(--line);border-left:4px solid #4a5263;border-radius:8px;padding:9px 14px;margin-bottom:10px;font-size:15.5px;line-height:1.4}
.card p{margin:4px 0}.card .ct{font-weight:700;margin-bottom:3px}
.card.b{background:#13202f;border-color:#3d6a9c;border-left-color:var(--accent)}.card.b .ct{color:#cfe3f7}
.card.g{background:#13261a;border-color:#2f6b3f;border-left-color:var(--good)}.card.g .ct{color:#d4f5dc}
.card.y{background:#211d10;border-color:#8a7430;border-left-color:var(--warn)}.card.y .ct{color:#f6e3a8}
.card.v{background:#1d1729;border-color:#6b4f99;border-left-color:var(--violet)}.card.v .ct{color:#e4dafa}
.card.r{background:#2a1517;border-color:#8a3a36;border-left-color:var(--bad)}.card.r .ct{color:#ffd2cc}
.small{font-size:13.5px}
.pt{font-size:13px;color:var(--quiet);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px}
.key{display:inline-block;border:1px solid #4a5263;border-bottom-width:3px;border-radius:5px;padding:0 7px;font-size:14px;background:var(--surface2)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px}
.chip{border:1px solid var(--line);border-radius:999px;padding:3px 12px;font-size:13.5px;color:var(--quiet);background:var(--surface)}
.chip.now{background:#2a2412;border-color:var(--warn);color:#f6e3a8;font-weight:700}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.cols2.low{margin-top:22px}
.plan{margin:0;padding:0;list-style:none;columns:1}
.plan li{margin:1px 0}.plan a{text-decoration:none;color:var(--ink);font-size:15px;display:block;padding:2px 4px;border-radius:4px}
.plan a:hover{background:var(--surface2)}
.pn{display:inline-block;width:26px;color:var(--accent);font-weight:700}
.row34{display:grid;grid-template-columns:760px 1fr;gap:20px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tile{position:relative;border:1px solid var(--line);background:var(--surface);border-radius:10px;padding:8px 14px 8px 66px;height:106px;transition:all .35s}
.tile .lamp{position:absolute;left:16px;top:16px;width:34px;height:34px;border-radius:50%;background:#222833;border:2px solid #3a4250;transition:all .35s}
.tile.hl{border-color:#8a7430;background:#211d10}
.tile.hl .lamp{background:#f2cc60;border-color:#f2cc60;box-shadow:0 0 18px #f2cc60aa}
.tile.pri .lamp{background:#1d1729;border-color:#6b4f99}
.tn{font-size:20px;font-weight:700}
.tv{position:absolute;right:16px;top:6px;font:700 36px ui-monospace,Consolas,monospace;color:#f6e3a8}
.tq{font-size:14.5px;color:#c7ced8;margin-top:6px;line-height:1.35}
.bottom{position:relative;margin-top:10px;height:200px}
.bottom>*{position:absolute;left:0;right:0;top:0}
.mcq,.fill{background:#1d1729;border:1px solid #6b4f99;border-radius:8px;padding:8px 14px;font-size:15px}
.qq{font-weight:700;margin-bottom:6px;color:#e4dafa}
.opts{display:flex;flex-direction:column;gap:5px}
.opt{text-align:left;background:var(--surface);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:4px 10px;font-size:14px;cursor:pointer}
.opt.sel{border-color:#3d6a9c;background:#16263a}
.opt.ok{border-color:#2f6b3f;background:#13261a;color:#d4f5dc}
.opt.miss{border:1px dashed #6b7280;color:var(--quiet)}
.act{margin-top:6px;display:flex;gap:8px}
.mcq button.chk,.mcq button.rst,.fill button{background:var(--surface2);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:4px 12px;font-size:14px;cursor:pointer}
.mcq button.chk,.fill button.chk{background:#13202f;border-color:#3d6a9c}
.why{display:none;margin-top:6px;padding:6px 10px;background:#211a2e;border:1px solid #6b4f99;border-radius:6px;font-size:14px;color:#e4dafa}
.done .why{display:block}
.fill input{background:#0b0d11;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:5px 9px;font:15px ui-monospace,Consolas,monospace;width:210px;margin-right:6px}
.fill input.ok{border-color:#2f6b3f;background:#13261a;color:#d4f5dc}
.fill .sol{display:none;margin-left:10px;color:var(--quiet);border:1px dashed #6b7280;border-radius:6px;padding:3px 8px;font-family:ui-monospace,Consolas,monospace}
.fill.wrong .sol{display:inline-block}
.three{display:grid;grid-template-columns:420px 290px 1fr;gap:16px;margin-top:4px}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:10px 12px;height:368px}
.code{position:relative;font:14px/26px ui-monospace,Consolas,monospace;padding-left:48px}
.cl{height:26px;white-space:pre}.cl .ad{color:#6b7684;display:inline-block;width:110px}
.cl.isr{color:#e4dafa}
.pc{position:absolute;left:0;top:78px;color:#f2cc60;font-weight:700}
.stk{display:flex;flex-direction:column;gap:3px;font:13.5px ui-monospace,Consolas,monospace}
.sc{background:#13261a;border:1px solid #2f6b3f;border-radius:4px;padding:3px 8px;color:#d4f5dc;margin-bottom:3px}
.sc.old{background:#1e222b;border-color:#2c323d;color:var(--quiet);font-family:system-ui,sans-serif}
.note{font-family:system-ui,sans-serif;font-size:14px;color:#c7ced8;margin-top:8px}
table.st{border-collapse:collapse;width:100%;font-size:15px}
table.st td{border-bottom:1px solid var(--line);padding:7px 6px;transition:background .3s}
table.st tr.hl td{background:#2a2412;color:#f6e3a8}
table.st td:first-child{color:var(--quiet);width:120px}
.split{display:grid;grid-template-columns:700px 1fr;gap:10px}
.split .right{position:relative}
.formula{background:#2a2412;border:1px solid #8a7430;border-radius:8px;padding:10px 14px;font:700 19px ui-monospace,Consolas,monospace;color:#f6e3a8;text-align:center;margin-bottom:10px}
.calc{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--warn);border-radius:8px;padding:8px 14px;margin-bottom:10px;font:15.5px/1.5 ui-monospace,Consolas,monospace}
.calc b{color:#f6e3a8}
.split .right>.card[data-s="0"],.split .right>.card[data-s="1"]{position:absolute;left:0;right:0;top:62px}
.flash{position:absolute;left:0;right:0;top:228px;background:#1d1729;border:1px solid #6b4f99;border-radius:8px;padding:10px 14px;font-size:14.5px}
.flash .mono{color:#e4dafa;line-height:1.5}.flash p{margin:6px 0 0}
.split2{display:grid;grid-template-columns:430px 1fr;gap:24px}
.split2 .right{position:relative}
.rgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.rg{border:1px solid var(--line);background:var(--surface);border-radius:6px;height:54px;display:flex;align-items:center;justify-content:center;font:600 15px ui-monospace,Consolas,monospace;transition:all .35s}
.rg.wide{grid-column:span 4}
.rg.ga.hl{background:#13261a;border-color:var(--good);color:#d4f5dc}
.rg.gb.hl{background:#13202f;border-color:var(--accent);color:#cfe3f7}
.rg.gc{color:var(--quiet);border-style:dashed}
.legend{display:flex;flex-direction:column;gap:4px;margin-top:12px;font-size:13.5px}
.lg::before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:8px;vertical-align:-1px}
.lg.ga::before{background:#13261a;border:1px solid var(--good)}.lg.gb::before{background:#13202f;border:1px solid var(--accent)}.lg.gc::before{border:1px dashed var(--quiet)}
.split2 .right .mcq{position:absolute;left:0;right:0;top:0}
.split3{display:grid;grid-template-columns:560px 1fr;gap:28px}
table.ex{border-collapse:collapse;width:100%;font-size:14.5px;margin:6px 0 10px}
table.ex th,table.ex td{border:1px solid var(--line);padding:4px 8px;text-align:left;transition:background .3s}
table.ex th{background:var(--surface2);font-weight:600}
table.ex tr.hl td{background:#2a2412;color:#f6e3a8}
.split4{display:grid;grid-template-columns:470px 1fr;gap:22px}
.enonce{font-size:15px}.enonce ol{margin:4px 0;padding-left:22px}.enonce li{margin:2px 0}
.answers{display:flex;flex-direction:column;gap:8px}
.ans{display:flex;gap:12px;align-items:flex-start;background:#13261a;border:1px solid #2f6b3f;border-radius:8px;padding:8px 12px;font-size:15.5px;line-height:1.4;color:#e3f5e7}
.an{flex:none;width:26px;height:26px;border-radius:50%;background:#1f3a27;border:1px solid var(--good);display:flex;align-items:center;justify-content:center;font-weight:700;color:#d4f5dc}
.split5{display:grid;grid-template-columns:600px 1fr;gap:20px}
.split6{display:grid;grid-template-columns:640px 1fr;gap:16px}
.answers.tight{gap:5px}.answers.tight .ans{padding:3px 10px;font-size:14px;line-height:1.3}.answers.tight .an{width:22px;height:22px;font-size:13px}
.split6 .enonce{font-size:13.5px;margin-bottom:6px;padding:6px 12px}
.sumgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.sumgrid .card{margin:0;min-height:128px}
.lexgrid{display:grid;grid-template-columns:1fr 1fr;gap:4px 28px;font-size:14px}
.lx{display:flex;gap:10px;border-bottom:1px solid var(--line);padding:3px 0}
.lx .mono{flex:none;width:120px;color:#d6cbf3}
'''

JS = r'''
const slides=[...document.querySelectorAll('.slide')];
let si=0, st=0;
const N=s=>+s.dataset.steps||0;
function inRange(spec,c){return spec.split(',').some(p=>{const [a,b]=p.split('-');if(b===undefined)return c==+a;if(b==='')return c>=+a;return c>=+a&&c<=+b;});}
function latest(spec,c){let v=null;spec.split('|').forEach(p=>{const k=p.indexOf('=');if(+p.slice(0,k)<=c)v=p.slice(k+1);});return v;}
const dots=document.getElementById('dots');
slides.forEach((s,i)=>{const b=document.createElement('button');b.textContent=i+1;b.title=s.dataset.title;b.onclick=()=>go(i,0);dots.appendChild(b);});
function apply(){
  slides.forEach((x,i)=>x.classList.toggle('cur',i===si));
  const s=slides[si];
  s.querySelectorAll('[data-s]').forEach(el=>{const a=+el.dataset.s,e=el.dataset.e;el.classList.toggle('off',!(st>=a&&(e===undefined||st<=+e)));});
  s.querySelectorAll('[data-hl]').forEach(el=>el.classList.toggle('hl',inRange(el.dataset.hl,st)));
  s.querySelectorAll('[data-txt]').forEach(el=>{const v=latest(el.dataset.txt,st);if(v!==null)el.textContent=v;});
  s.querySelectorAll('[data-vb]').forEach(el=>{const v=latest(el.dataset.vb,st);if(v)tweenVB(el,v);});
  s.querySelectorAll('[data-pos]').forEach(el=>{const v=latest(el.dataset.pos,st)||'0,0';const [x,y]=v.split(',');el.style.transform='translate('+x+'px,'+y+'px)';});
  const n=N(s);
  document.getElementById('where').textContent='Diapo '+(si+1)+'/'+slides.length+(n?' · Étape '+st+'/'+n:'');
  document.getElementById('cur').textContent=s.dataset.title;
  document.getElementById('num').textContent=(si+1)+'/'+slides.length;
  [...dots.children].forEach((b,i)=>b.classList.toggle('on',i===si));
  document.getElementById('prog').style.width=(100*(si+(n?st/n:1))/slides.length)+'%';
  document.getElementById('next').textContent=(st<n)?'Étape suivante':(si<slides.length-1?'Diapo suivante':'Fin');
  history.replaceState(null,'','#'+(si+1));
}
function tweenVB(el,v){const to=v.split(/[ ,]+/).map(Number);const from=(el.getAttribute('viewBox')||v).split(/[ ,]+/).map(Number);
  if(!el._vbi){el._vbi=1;el.setAttribute('viewBox',to.join(' '));return;}
  if(el._raf)cancelAnimationFrame(el._raf);const t0=performance.now();
  const f=t=>{let k=Math.min(1,(t-t0)/650);k=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;el.setAttribute('viewBox',from.map((a,i)=>(a+(to[i]-a)*k).toFixed(2)).join(' '));if(k<1)el._raf=requestAnimationFrame(f);};
  el._raf=requestAnimationFrame(f);}
function go(i,s){si=Math.max(0,Math.min(slides.length-1,i));st=s==='end'?N(slides[si]):s;apply();}
function next(){if(st<N(slides[si])){st++;apply();}else if(si<slides.length-1)go(si+1,0);}
function prev(){if(st>0){st--;apply();}else if(si>0)go(si-1,'end');}
document.getElementById('next').onclick=next;
document.getElementById('prev').onclick=prev;
document.getElementById('restart').onclick=()=>{st=0;apply();};
document.querySelectorAll('[data-go]').forEach(a=>a.onclick=e=>{e.preventDefault();go(+a.dataset.go-1,0);});
document.addEventListener('keydown',e=>{
  const t=e.target.tagName;
  if(t==='INPUT'||t==='TEXTAREA')return;
  if(t==='BUTTON'&&(e.key===' '||e.key==='Enter'))return;
  if(['ArrowRight',' ','PageDown','Enter'].includes(e.key)){e.preventDefault();next();}
  else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev();}
  else if(e.key==='Home')go(0,0);else if(e.key==='End')go(slides.length-1,0);
  else if(e.key==='r'||e.key==='R'){st=0;apply();}
});
document.querySelectorAll('.mcq').forEach(q=>{
  const opts=[...q.querySelectorAll('.opt')];
  opts.forEach(o=>o.onclick=()=>{if(q.classList.contains('done'))return;opts.forEach(x=>x.classList.remove('sel'));o.classList.add('sel');});
  q.querySelector('.chk').onclick=()=>{const sel=q.querySelector('.opt.sel');if(!sel)return;q.classList.add('done');
    opts.forEach(o=>{if(o.hasAttribute('data-ok'))o.classList.add('ok');else if(o===sel)o.classList.add('miss');o.classList.remove('sel');});};
  q.querySelector('.rst').onclick=()=>{q.classList.remove('done');opts.forEach(o=>o.classList.remove('sel','ok','miss'));};
});
function num(v){v=v.trim().toLowerCase().replace(/\s|_|%/g,'');if(!v)return NaN;return v.startsWith('0x')?parseInt(v.slice(2),16):(/^-?[0-9]+$/.test(v)?parseInt(v,10):NaN);}
function same(a,b){const x=num(a),y=num(b);if(!isNaN(y))return x===y;return a.replace(/\s/g,'')===b.replace(/\s/g,'');}
document.querySelectorAll('.fill').forEach(f=>{
  const inp=f.querySelector('input');
  const check=()=>{const ok=same(inp.value,inp.dataset.ans);f.classList.add('done');inp.classList.toggle('ok',ok);f.classList.toggle('wrong',!ok);};
  f.querySelector('.chk').onclick=check;
  inp.addEventListener('keydown',e=>{if(e.key==='Enter')check();});
  f.querySelector('.rst').onclick=()=>{inp.value='';f.classList.remove('done','wrong');inp.classList.remove('ok');};
});
const stage=document.getElementById('stage');
function fit(){const k=Math.min(innerWidth/1290,innerHeight/790);stage.style.transform='translate(-50%,-50%) scale('+k+')';}
addEventListener('resize',fit);fit();
const hp=location.hash.slice(1).split('.');const h=parseInt(hp[0]);go(isNaN(h)?0:h-1,+hp[1]||0);
'''

DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        '<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3a4250"/></marker>'
        '<marker id="ahy" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#f2cc60"/></marker>'
        '<marker id="ahg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#7ee787"/></marker>'
        '<marker id="ahb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#6cb6ff"/></marker>'
        '</defs></svg>')



def chips(n, themes):
    return '<div class="chips">' + ''.join('<span class="chip%s">%s</span>' % (' now' if i == n - 1 else '', t) for i, t in enumerate(themes)) + '</div>'


THEMES = ['1. Interruptions', '2. Nombres décimaux', '3. C++ ⇄ assembleur', '4. Timers',
          '5. DAC / ADC / DMA', '6. Communication', '7. Pac-Man et labos']


def lexique(items):
    lh = ''.join('<div class="lx"><span class="mono">%s</span><span>%s</span></div>' % (a, b) for a, b in items)
    return slide(0, 'Lexique', head('Lexique', 'Lexique des sigles du diaporama', 'retrouver vite le sens d\'un sigle.')
                 + '<div class="content"><div class="lexgrid">' + lh + '</div></div>')


def ecrire(out, titre, crumb, slides, extra_css=''):
    html = ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>' + titre + '</title>\n<style>' + CSS + extra_css + '</style>\n</head>\n<body>\n' + DEFS +
            '<div id="stage"><div id="crumb"><a href="../00_COMMENCER_ICI.html">Accueil</a> › ' + crumb + ' › Diaporama <span id="num"></span> : <b id="cur"></b></div>\n'
            + ''.join(slides) +
            '<div id="prog"></div><div id="nav"><button id="prev">Précédent</button><button id="next">Étape suivante</button>'
            '<button id="restart">Recommencer la diapo</button><span id="where"></span><div id="dots"></div></div></div>\n'
            '<script>' + JS + '</script>\n</body>\n</html>\n')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print('écrit :', os.path.abspath(out), len(html), 'octets,', len(slides), 'diapos')


# ---- Aides partagées par les diaporamas 2 et suivants
def T(x, y, t, size=16, anchor='start', cls='', fill=None, extra=''):
    """Texte SVG."""
    f = ' fill="%s"' % fill if fill else ''
    c = ' class="%s"' % cls if cls else ''
    return '<text x="%s" y="%s" font-size="%s" text-anchor="%s"%s%s%s>%s</text>' % (x, y, size, anchor, c, f, extra, t)


def codebox(lines):
    """lines : liste de (code, étapes de surbrillance, commentaire)."""
    out = ''
    for ln in lines:
        c, h, m = (list(ln) + ['', ''])[:3]
        if not c:
            out += '<div class="cline">&nbsp;</div>'
            continue
        hl = ' data-hl="%s"' % h if h else ''
        cm = '<span class="cm">@ %s</span>' % m if m else ''
        out += '<div class="cline"%s><span class="mono">%s</span>%s</div>' % (hl, c.replace(' ', '&nbsp;') if c.startswith(' ') else c, cm)
    return '<div class="code2">' + out + '</div>'


CSS2 = '''
svg .bx.r{fill:#2a1717;stroke:#c0605a}
.stack{position:relative}.stack>*{position:absolute;top:0;left:0;right:0;margin:0}
.mcq .opts{flex-direction:row;gap:10px}.mcq .opts .opt{flex:1;text-align:center}
.code2{background:#0b0d11;border:1px solid var(--line);border-radius:8px;padding:8px 12px;margin-bottom:10px}
.cline{font-size:14.5px;padding:2px 6px;border-radius:4px;display:flex;gap:16px;transition:background .3s;white-space:pre}
.cline .cm{color:#8b949e;font-size:13px}.cline.hl{background:#2a2412;color:#f6e3a8}
'''
