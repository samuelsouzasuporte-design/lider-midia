import os,random
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd(); FT=R+'/fotos/'
logo=f"file://{R}/marca/logo.png"
css=f"@font-face{{font-family:GV;src:url('file://{F}/great-vibes-latin-400-normal.woff2')}}"
for v,w,st in (('700-normal',700,'normal'),('900-normal',900,'normal'),('700-italic',700,'italic')): css+=f"@font-face{{font-family:PF;font-weight:{w};font-style:{st};src:url('file://{F}/playfair-display-latin-{v}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
def page(W,H,st):
    k=1 if st else .74
    random.seed(4)
    bokeh=''.join(f'<i style="left:{random.randint(-40,W)}px;top:{random.randint(-40,H)}px;width:{s}px;height:{s}px;opacity:{random.uniform(.05,.22):.2f}"></i>' for s in [random.randint(20,110) for _ in range(34)])
    spark=''.join(f'<b style="left:{random.randint(0,W)}px;top:{random.randint(0,H)}px;font-size:{random.randint(12,30)}px;opacity:{random.uniform(.4,1):.2f}">✦</b>' for _ in range(40))
    # bolas: (foto, pos, cx, fio_y, diametro)
    if st: bolas=[('loja-fachada-05-moto-entrega.jpg','center 55%',540,330,430),('servico-instalacao-04.jpg','center 40%',210,140,250),('entrega-moto-04-funcionario.jpg','center 45%',870,190,250)]
    else:  bolas=[('loja-fachada-05-moto-entrega.jpg','center 55%',540,240,330),('servico-instalacao-04.jpg','center 40%',200,90,190),('entrega-moto-04-funcionario.jpg','center 45%',880,130,190)]
    bh=''
    for f,pos,cx,fy,d in bolas:
        bh+=f'<div class=fio style="left:{cx-1}px;height:{fy}px"></div>'
        bh+=f'<div class=cap style="left:{cx-d*0.13}px;top:{fy-6}px;width:{d*0.26}px;height:{d*0.12}px"></div>'
        bh+=f'<div class=bola style="left:{cx-d/2}px;top:{fy+d*0.08}px;width:{d}px;height:{d}px;background-image:url(\'file://{FT}{f}\');background-position:{pos}"><span></span></div>'
    ytxt=(950 if st else 640)
    return f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:radial-gradient(ellipse at 50% 35%,#b3121f 0,#7a0a14 45%,#3a0207 100%)}}
i{{position:absolute;border-radius:50%;background:radial-gradient(#ffd98a,transparent 70%)}}
b{{position:absolute;color:#ffd76a;font-weight:400;text-shadow:0 0 10px #ffcc33}}
.fio{{position:absolute;top:0;width:2px;background:linear-gradient(#e9c46a,#b8862b)}}
.cap{{position:absolute;border-radius:6px 6px 3px 3px;background:linear-gradient(90deg,#8a6216,#f6dd8b,#a87a22);box-shadow:0 2px 4px #0006}}
.bola{{position:absolute;border-radius:50%;background-size:cover;border:{8*k}px solid #e9c46a;box-shadow:0 0 0 {3*k}px #8a6216,0 20px 50px #000a,0 0 60px #ffcc3355}}
.bola span{{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 30% 25%,#ffffff88 0,#ffffff22 18%,transparent 40%),radial-gradient(circle at 50% 50%,transparent 60%,#00000055 100%)}}
.t{{position:absolute;left:0;right:0;top:{ytxt}px;text-align:center}}
.t .fn{{font:{215*k}px/0.9 GV;color:#ffd76a;background:linear-gradient(#fff3c4,#f0c24f 55%,#b8862b);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 6px 10px #0008)}}
.t .cr{{font:900 {74*k}px/1 PF;letter-spacing:{18*k}px;margin-top:{-10*k}px;text-shadow:0 4px 14px #0008}}
.orn{{display:flex;align-items:center;justify-content:center;gap:{18*k}px;margin:{22*k}px 0 {18*k}px;color:#f0c24f;font-size:{26*k}px}}
.orn hr{{width:{180*k}px;border:0;height:2px;background:linear-gradient(90deg,transparent,#f0c24f)}}
.orn hr.r{{background:linear-gradient(90deg,#f0c24f,transparent)}}
.msg{{font:italic 700 {40*k}px/1.35 PF;color:#fff3dd;padding:0 {90*k}px}}
.msg2{{font:500 {28*k}px/1.45 Inter;color:#f7d9d9;margin-top:{18*k}px;padding:0 {(100 if st else 190)}px}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:{170*k}px;background:linear-gradient(transparent,#1d0104 60%);display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:{40*k}px;gap:{8*k}px}}
.foot img{{height:{84*k}px}} .foot small{{font:600 {22*k}px Inter;letter-spacing:3px;color:#e9c46a}}
</style></head><body>{bokeh}{spark}{bh}
<div class=t><div class=fn>Feliz Natal</div><div class=cr>CRATEÚS</div>
<div class=orn><hr><span>✦ ★ ✦</span><hr class=r></div>
<div class=msg>Que a sua casa tenha a mesma energia<br>que você deu pra gente o ano todo.</div>
<div class=msg2>Obrigado por cada partida, cada viagem e cada confiança em 2026. Boas festas a você e à sua família!</div></div>
<div class=foot><img src="{logo}"><small>COM CARINHO, EQUIPE LÍDER BATERIAS E PNEUS</small></div>
</body></html>"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(W,H,st) in {'story':(1080,1920,True),'feed':(1080,1350,False)}.items():
        open('s.html','w').write(page(W,H,st)); pg=b.new_page(viewport={'width':W,'height':H}); pg.goto('file://'+D+'/s.html'); pg.wait_for_timeout(900)
        pg.screenshot(path=n+'.jpg',type='jpeg',quality=93); pg.screenshot(path=f'feliz-natal-{n}.png')
    b.close(); os.remove('s.html')
