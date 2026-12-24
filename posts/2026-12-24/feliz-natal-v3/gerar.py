import os,random
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd(); FT=R+'/fotos/'
logo=f"file://{R}/marca/logo.png"
css=f"@font-face{{font-family:GV;src:url('file://{F}/great-vibes-latin-400-normal.woff2')}}"
for v,w in (('800-italic',800),('900-italic',900)): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:italic;src:url('file://{F}/barlow-condensed-latin-{v}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
def page(W,H,st):
    k=1 if st else .74
    random.seed(4)
    bokeh=''.join(f'<i style="left:{random.randint(-40,W)}px;top:{random.randint(-40,H)}px;width:{s}px;height:{s}px;opacity:{random.uniform(.05,.22):.2f}"></i>' for s in [random.randint(20,110) for _ in range(34)])
    spark=''.join(f'<b style="left:{random.randint(0,W)}px;top:{random.randint(0,H)}px;font-size:{random.randint(12,30)}px;opacity:{random.uniform(.4,1):.2f}">✦</b>' for _ in range(40))
    # bolas: (foto, pos, cx, fio_y, diametro)
    if st: bolas=[('servico-instalacao-04.jpg','center 40%',150,90,200),('bateria-moto-07-moura-6ah.jpg','center 55%',390,170,200),('pneu-moto-24-vipal-michelin-paredao-goodyear.jpg','center 65%',690,170,200),('entrega-moto-04-funcionario.jpg','center 45%',930,90,200),('pneu-carro-29-estoque-goodyear-dunlop-grandtrek.jpg','center 50%',270,430,170),('bateria-carro-24-estoque-todas-marcas.jpg','center 60%',810,430,170),('loja-fachada-05-moto-entrega.jpg','center 55%',540,420,340)]
    else:  bolas=[('servico-instalacao-04.jpg','center 40%',150,40,150),('bateria-moto-07-moura-6ah.jpg','center 55%',390,100,150),('pneu-moto-24-vipal-michelin-paredao-goodyear.jpg','center 65%',690,100,150),('entrega-moto-04-funcionario.jpg','center 45%',930,40,150),('pneu-carro-29-estoque-goodyear-dunlop-grandtrek.jpg','center 50%',270,300,130),('bateria-carro-24-estoque-todas-marcas.jpg','center 60%',810,300,130),('loja-fachada-05-moto-entrega.jpg','center 55%',540,290,250)]
    bh=''
    for f,pos,cx,fy,d in bolas:
        bh+=f'<div class=fio style="left:{cx-1}px;height:{fy}px"></div>'
        bh+=f'<div class=cap style="left:{cx-d*0.13}px;top:{fy-6}px;width:{d*0.26}px;height:{d*0.12}px"></div>'
        bh+=f'<div class=bola style="left:{cx-d/2}px;top:{fy+d*0.08}px;width:{d}px;height:{d}px;background-image:url(\'file://{FT}{f}\');background-position:{pos}"><span></span></div>'
    ytxt=(950 if st else 640)
    return f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:radial-gradient(ellipse at 50% 30%,#123a7a 0,#0a2150 45%,#040b1e 100%)}}
i{{position:absolute;border-radius:50%;background:radial-gradient(#9fc3ff,transparent 70%)}}
b{{position:absolute;color:#fff;font-weight:400;text-shadow:0 0 10px #ffc20e}}
.fio{{position:absolute;top:0;width:2px;background:linear-gradient(#ffd34d,#c98a00)}}
.cap{{position:absolute;border-radius:6px 6px 3px 3px;background:linear-gradient(90deg,#b37800,#ffe27a,#c98a00);box-shadow:0 2px 4px #0006}}
.bola{{position:absolute;border-radius:50%;background-size:cover;border:{9*k}px solid #ffc20e;box-shadow:0 0 0 {3*k}px #7a5200,0 20px 50px #000c,0 0 70px #ffc20e55}}
.bola span{{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 30% 25%,#ffffff88 0,#ffffff22 18%,transparent 40%),radial-gradient(circle at 50% 50%,transparent 60%,#00000055 100%)}}
.t{{position:absolute;left:0;right:0;top:{ytxt}px;text-align:center}}
.t .fn{{font:italic 900 {190*k}px/0.95 BC;color:#ffc20e;letter-spacing:-1px;text-shadow:0 6px 0 #b37800,0 12px 30px #000a}}
.t .cr{{font:italic 800 {96*k}px/1 BC;letter-spacing:{4*k}px;margin-top:{6*k}px;text-shadow:0 4px 14px #0008}}
.orn{{display:flex;align-items:center;justify-content:center;gap:{18*k}px;margin:{22*k}px 0 {18*k}px;color:#ffc20e;font-size:{34*k}px}}
.orn hr{{width:{180*k}px;border:0;height:2px;background:linear-gradient(90deg,transparent,#ffc20e)}}
.orn hr.r{{background:linear-gradient(90deg,#ffc20e,transparent)}}
.msg{{font:700 {40*k}px/1.3 Inter;color:#fff;padding:0 {90*k}px}}
.msg2{{font:500 {28*k}px/1.45 Inter;color:#b9cdf0;margin-top:{18*k}px;padding:0 {(100 if st else 190)}px}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:{170*k}px;background:linear-gradient(transparent,#020713 60%);display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:{40*k}px;gap:{8*k}px}}
.foot img{{height:{84*k}px}} .foot small{{font:600 {22*k}px Inter;letter-spacing:3px;color:#ffc20e}}
</style></head><body>{bokeh}{spark}{bh}
<div class=t><div class=fn>FELIZ NATAL,</div><div class=cr>CRATEÚS!</div>
<div class=orn><hr><span>⚡</span><hr class=r></div>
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
