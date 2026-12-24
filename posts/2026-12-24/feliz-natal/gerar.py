import os,random
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd()
logo=f"file://{R}/marca/logo.png"
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
cores=['#ffd400','#ff3b3b','#2ee66b','#3fa9ff','#ffffff','#ff8a00']
def arvore(cx,base,n,w0,wstep,h):
    # pneus empilhados do maior (base) ao menor (topo)
    out=''; y=base; random.seed(5)
    for i in range(n):
        w=w0-i*wstep
        out+=f'<div class=pn style="left:{cx-w/2}px;top:{y-h}px;width:{w}px;height:{h}px"><span></span></div>'
        # luzes na faixa do pneu
        k=max(3,int(w/52))
        for j in range(k):
            x=cx-w/2+18+j*(w-36)/(k-1); c=cores[(i+j)%6]
            out+=f'<i class=lz style="left:{x-9}px;top:{y-h*0.62+((j%2)*14)}px;background:{c};box-shadow:0 0 16px 4px {c}"></i>'
        y-=h+4
    return out,y
def page(W,H,st):
    k=1 if st else .76
    cx=W//2
    base=1390 if st else 1030
    tree,top=arvore(cx,base,7 if st else 6,660*k,82*k,(98 if st else 84)*k)
    random.seed(9)
    stars=''.join(f'<b style="left:{random.randint(0,W)}px;top:{random.randint(0,H-200)}px;width:{s}px;height:{s}px;opacity:{random.uniform(.3,1):.2f}"></b>' for s in [random.choice([2,3,4,5]) for _ in range(110)])
    flakes=''.join(f'<s style="left:{random.randint(0,W)}px;top:{random.randint(0,H)}px;font-size:{random.randint(16,34)}px;opacity:{random.uniform(.2,.6):.2f}">❄</s>' for _ in range(28))
    return f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:radial-gradient(ellipse at 50% {base/H*100-10:.0f}%,#1a3a8f 0,#0a1a4d 40%,#040a22 80%)}}
b{{position:absolute;background:#fff;border-radius:50%;box-shadow:0 0 6px #fff}}
s{{position:absolute;color:#cfe3ff;text-decoration:none}}
.top{{position:absolute;left:0;right:0;top:{50*k}px;text-align:center}} .top img{{height:{96*k}px}}
.h{{position:absolute;left:0;right:0;top:{170 if st else 128}px;text-align:center}}
.h small{{font:700 {42*k}px BC;letter-spacing:10px;color:#ffd400}}
.h h1{{font:italic 900 {150*k}px/.86 BC;text-transform:uppercase;text-shadow:0 8px 30px #000a;margin-top:6px}}
.h h1 span{{color:#ffd400}}
.glow{{position:absolute;left:{cx-360*k}px;top:{top-40}px;width:{720*k}px;height:{base-top+120}px;background:radial-gradient(#ffd40033,transparent 65%)}}
.pn{{position:absolute;border-radius:{40*k}px/{50*k}px;background:linear-gradient(#3b3b3b 0,#1b1b1b 18%,#0d0d0d 60%,#1e1e1e 85%,#050505 100%);box-shadow:inset 0 3px 0 #555,0 14px 24px #000a}}
.pn span{{position:absolute;left:6%;right:6%;top:22%;bottom:22%;border-radius:12px;background:repeating-linear-gradient(100deg,#000 0 10px,#2d2d2d 10px 16px,#000 16px 26px);opacity:.8}}
.lz{{position:absolute;width:18px;height:24px;border-radius:50% 50% 45% 45%}}
.bolt{{position:absolute;left:{cx-75*k}px;top:{top-158*k}px;width:{150*k}px;filter:drop-shadow(0 0 30px #ffd400) drop-shadow(0 0 60px #ff8a00)}}
.chao{{position:absolute;left:{cx-380*k}px;top:{base-10}px;width:{760*k}px;height:{50*k}px;border-radius:50%;background:radial-gradient(#ffffff55,transparent 70%)}}
.msg{{position:absolute;left:{70*k}px;right:{70*k}px;top:{base+60*k}px;text-align:center}}
.msg p{{font:600 {36*k}px/1.4 Inter;color:#e6edff}}
.msg p b2{{color:#ffd400;font-weight:700}}
.ass{{margin-top:{22*k}px;font:italic 900 {54*k}px/1 BC;color:#ffd400}}
.ass small{{display:block;font:700 {24*k}px BC;letter-spacing:4px;color:#aebbe6;margin-top:8px}}
</style></head><body>{stars}{flakes}
<div class=top><img src="{logo}"></div>
<div class=h><small>24 E 25 DE DEZEMBRO</small><h1>Feliz Natal,<br><span>Crateús!</span></h1></div>
<div class=glow></div><div class=chao></div>{tree}
<svg class=bolt viewBox="0 0 100 140"><path d="M62 0 L14 78 H46 L34 140 L88 52 H54 Z" fill="#ffd400" stroke="#ff8a00" stroke-width="4" stroke-linejoin="round"/></svg>
<div class=msg><p>Obrigado por cada partida, cada viagem e cada confiança em 2026. Que o seu Natal seja cheio de <b2>energia boa</b2> e de <b2>caminhos seguros</b2> ao lado de quem você ama.</p>
<div class=ass>Equipe Líder 💛<small>BATERIAS E PNEUS · @LIDERBATERIASEPNEUS</small></div></div>
</body></html>"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(W,H,st) in {'story':(1080,1920,True),'feed':(1080,1350,False)}.items():
        open('s.html','w').write(page(W,H,st)); pg=b.new_page(viewport={'width':W,'height':H}); pg.goto('file://'+D+'/s.html'); pg.wait_for_timeout(600)
        pg.screenshot(path=n+'.jpg',type='jpeg',quality=93); pg.screenshot(path=f'feliz-natal-{n}.png')
    b.close(); os.remove('s.html')
