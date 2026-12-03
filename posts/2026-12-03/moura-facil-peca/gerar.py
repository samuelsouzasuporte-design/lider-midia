import os
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd()
bat=f"file://{R}/canva/moura-sem-fundo.png"; logo=f"file://{R}/marca/logo.png"
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
ZAP='<svg viewBox="0 0 24 24" fill="#ffd400"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
def page(W,H,st):
    k=1 if st else .78
    ph_top=470 if st else 365
    steps_top=1290 if st else 0
    return f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Inter;color:#071233;background:#ffd400}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(#e6b800 2.5px,transparent 2.5px);background-size:34px 34px;opacity:.6}}
.wave{{position:absolute;left:-10%;right:-10%;bottom:0;height:{(760 if st else 560)}px;background:#071a4f;border-radius:50% 50% 0 0/120px 120px 0 0}}
.top{{position:absolute;left:60px;right:60px;top:56px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:{100*k}px;background:#071233;padding:{12*k}px {22*k}px;border-radius:{24*k}px}}
.tag{{background:#071233;color:#ffd400;font:700 {28*k}px BC;letter-spacing:3px;padding:8px 20px;border-radius:40px}}
.h{{position:absolute;left:0;right:0;top:{(190 if st else 150)}px;text-align:center}}
.h small{{font:700 {38*k}px BC;letter-spacing:6px}}
.h h1{{font:italic 900 {(160 if st else 150)}px/.85 BC;text-transform:uppercase;letter-spacing:-2px}}
.h h1 span{{color:#fff;-webkit-text-stroke:5px #071233;paint-order:stroke}}
.phone{{position:absolute;left:{(W-(420 if st else 330))//2 - (120 if st else 230)}px;top:{ph_top+(0 if st else 0)}px;width:{420 if st else 330}px;height:{780 if st else 610}px;background:#0b0f1e;border-radius:{60*k}px;padding:{16*k}px;box-shadow:0 40px 80px rgba(0,0,0,.45);transform:rotate(-6deg)}}
.scr{{width:100%;height:100%;background:#f2f4fa;border-radius:{46*k}px;overflow:hidden;position:relative}}
.sh{{background:#0b2a8a;color:#fff;padding:{50*k}px {22*k}px {16*k}px;font:italic 900 {44*k}px BC}} .sh b{{color:#ffd400}}
.sb{{position:absolute;left:{10*k}px;right:{10*k}px;top:{150*k}px;height:{340*k}px;background:url('{bat}') center/contain no-repeat}}
.sn{{position:absolute;left:{22*k}px;right:{22*k}px;top:{500*k}px;font:700 {24*k}px Inter;color:#071233}}
.sn i{{display:block;font:500 {19*k}px Inter;color:#5a6280;font-style:normal;margin-top:4px}}
.btn{{position:absolute;left:{22*k}px;right:{22*k}px;bottom:{36*k}px;background:#ffd400;border-radius:{16*k}px;text-align:center;font:900 italic {44*k}px BC;padding:{12*k}px 0}}
.cur{{position:absolute;font-size:{90*k}px;left:{(W//2+(10 if st else -100))}px;top:{ph_top+(650 if st else 500)}px;transform:rotate(-15deg)}}
.side{{position:absolute;right:60px;top:{ph_top+(70 if st else 30)}px;width:{360 if st else 470}px;display:flex;flex-direction:column;gap:{22 if st else 16}px}}
.st{{display:flex;align-items:center;gap:16px;background:#fff;border-radius:22px;padding:{16*k}px {18*k}px;box-shadow:0 10px 24px rgba(7,18,51,.18)}}
.st b{{flex:none;width:{64*k}px;height:{64*k}px;border-radius:50%;background:#071233;color:#ffd400;display:grid;place-items:center;font:italic 900 {44*k}px BC}}
.st span{{font:700 {27*k}px/1.15 Inter}}
.url{{position:absolute;left:40px;right:40px;top:{(1290 if st else 975)}px;text-align:center;color:#fff}}
.url small{{font:700 {32*k}px BC;letter-spacing:6px;color:#ffd400}}
.url div{{font:italic 900 {(160 if st else 112)}px/.95 BC;white-space:nowrap;letter-spacing:-1px}}
.url div span{{color:#ffd400}} .url em{{font-size:{70 if st else 64}px;font-style:italic;color:#ffd400}}
.chips{{position:absolute;left:40px;right:40px;top:{(1695 if st else 1150)}px;display:flex;justify-content:center;gap:16px}}
.chip{{border:2px solid #ffd400;color:#fff;border-radius:40px;padding:10px 24px;font:700 {26*k if st else 24}px Inter}}
.zap{{position:absolute;left:0;right:0;bottom:{60 if st else 40}px;display:flex;justify-content:center;align-items:center;gap:18px;color:#fff}}
.zap svg{{width:{60*k}px}} .zap small{{display:block;font:700 {22*k}px BC;letter-spacing:3px;color:#aab6dd}} .zap b{{font:italic 900 {58*k}px/1 BC}}
.end{{position:absolute;left:0;right:0;bottom:{20 if st else 12}px;text-align:center;font:500 {20*k}px Inter;color:#8f9bc4}}
</style></head><body><div class=dots></div><div class=wave></div>
<div class=top><img src="{logo}"><div class=tag>REVENDA MOURA · CRATEÚS</div></div>
<div class=h><small>MOURA FÁCIL</small><h1>PEÇA <span>PELO SITE!</span></h1></div>
<div class=phone><div class=scr><div class=sh>moura <b>fácil</b></div><div class=sb></div>
<div class=sn>Bateria Moura<i>para o seu carro</i></div><div class=btn>PEDIR AGORA</div></div></div>
<div class=cur>👆</div>
<div class=side><div class=st><b>1</b><span>Entra no site</span></div><div class=st><b>2</b><span>Escolhe a bateria do seu carro</span></div><div class=st><b>3</b><span>Entrega e instalação em até 50 minutos</span></div></div>
<div class=url><small>ACESSE</small><div>{'<em>www.</em><br>' if st else '<em>www.</em>'}mourafacil<span>.com</span></div></div>
<div class=chips><div class=chip>Moura em até 10x sem juros</div><div class=chip>Entrega e instalação grátis</div></div>
<div class=zap>{ZAP}<div><small>PREFERE O ZAP? CHAMA A LÍDER</small><b>(88) 9.8865-5130</b></div></div>
<div class=end>Rua Deolino Barreto, 860 · Centro · Crateús/CE</div>
</body></html>"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(W,H,st) in {'story':(1080,1920,True),'feed':(1080,1350,False)}.items():
        open(n+'.html','w').write(page(W,H,st)); pg=b.new_page(viewport={'width':W,'height':H}); pg.goto('file://'+D+'/'+n+'.html'); pg.wait_for_timeout(600); pg.screenshot(path=n+'.jpg',type='jpeg',quality=93)
    b.close()
