import os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')); F=R+'/ferramentas/fontes'; D=os.path.dirname(os.path.abspath(__file__))
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
LOGO=f"file://{R}/marca/logo.png"
BASE=f"""{css}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;background:#071233;position:relative;color:#fff;font-family:Inter}}
.ph{{position:absolute;left:0;top:0;width:1080px;height:900px;background-size:cover}}
.ph:after{{content:'';position:absolute;left:0;right:0;bottom:0;height:360px;background:linear-gradient(180deg,rgba(7,18,51,0),#071233)}}
.logo{{position:absolute;top:44px;left:50px;height:78px}}
.num{{position:absolute;top:50px;right:50px;background:rgba(7,18,51,.8);border:2px solid #ffd400;color:#ffd400;font:700 30px BC;letter-spacing:3px;padding:6px 18px;border-radius:30px}}
.pn{{position:absolute;left:60px;right:60px;top:740px}}
.tag{{display:inline-block;background:#ffd400;color:#071233;font:700 27px BC;letter-spacing:4px;padding:6px 16px;border-radius:8px}}
h1{{font:italic 900 96px/.92 BC;text-transform:uppercase;margin-top:16px;text-shadow:0 4px 20px rgba(0,0,0,.45)}} h1 b{{color:#ffd400}}
.sub{{font:500 30px/1.4 Inter;color:#d3d9ec;margin-top:16px}}
.rod{{position:absolute;left:60px;right:60px;bottom:44px;display:flex;justify-content:space-between;font:600 24px Inter;color:#aab2cc}} .rod b{{color:#ffd400}}
.arr{{position:absolute;right:60px;bottom:110px;background:#ffd400;color:#071233;font:italic 900 40px BC;padding:10px 26px;border-radius:14px}}
"""
def slide(foto,pos,num,tag,h1,sub,extra=''):
    return f"""<html><head><meta charset=utf-8><style>{BASE}</style></head><body>
<div class=ph style="background-image:url('file://{R}/fotos/{foto}');background-position:{pos}"></div>
<img class=logo src="{LOGO}"><div class=num>{num}</div>
<div class=pn><span class=tag>{tag}</span><h1>{h1}</h1><div class=sub>{sub}</div></div>{extra}
<div class=rod><span>@liderbateriasepneus</span><span><b>Zap</b> (88) 9.8865-5130</span></div></body></html>"""
S=[
 slide('loja-fachada-05-moto-entrega.jpg','50% 40%','1/5','RETROSPECTIVA · CRATEÚS','2026<br><b>na Líder</b>','Um ano de pneus, baterias e muita gente boa passando por aqui.','<div class=arr>ARRASTA PRO LADO ➜</div>'),
 slide('servico-instalacao-04.jpg','50% 40%','2/5','QUEM FAZ A LÍDER','Bateria trocada<br><b>com cuidado</b>','A equipe da Líder instalou baterias na porta de muita gente este ano. Obrigado pela confiança!'),
 slide('entrega-moto-04-funcionario.jpg','50% 45%','3/5','A MOTO DA LÍDER','Pediu no zap?<br><b>A gente levou!</b>','Bateria com entrega e instalação grátis — a moto da Líder virou figurinha conhecida na cidade.'),
 slide('loja-estoque-pneus-baterias-03.jpg','50% 55%','4/5','PNEUS E BATERIAS','Carro, moto<br><b>e caminhão</b>','Pneus nacionais e importados, pneus de moto de marcas originais e baterias Moura, Pioneiro, Bosch, América, Onbat e Zetta.'),
]
FINAL=f"""<html><head><meta charset=utf-8><style>{BASE}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 50% 35%,#16307a 0,#071233 65%)}}
.ray{{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:200px;height:200px;border-radius:50%;background:#ffd400;display:flex;align-items:center;justify-content:center;font-size:120px;box-shadow:0 0 80px #ffd40088}}
.c{{position:absolute;left:60px;right:60px;top:410px;text-align:center}}
.c h1{{font-size:132px}} .c .sub{{font-size:34px;margin-top:26px}}
.zap{{position:absolute;left:140px;right:140px;top:1010px;background:#ffd400;color:#071233;border-radius:20px;padding:20px;text-align:center}}
</style></head><body><div class=bg></div><img class=logo src="{LOGO}"><div class=num>5/5</div>
<div class=ray>⚡</div>
<div class=c><h1>Obrigado,<br><b>Crateús!</b></h1><div class=sub>Cada partida, cada viagem e cada volta pra casa em 2026 teve um pouco da Líder. Em 2027, a gente segue do seu lado.</div>
<div style="font:italic 900 60px BC;color:#ffd400;margin-top:30px">2027 COM A GENTE 💛</div></div>
<div class=zap><div style="font:700 26px BC;letter-spacing:4px">CHAMA NO ZAP E DIZ QUE VIU NO INSTAGRAM</div><div style="font:italic 900 72px/1.05 BC">(88) 9.8865-5130</div></div>
<div class=rod><span>@liderbateriasepneus</span><span>Rua Deolino Barreto, 860 · Centro · Crateús/CE</span></div></body></html>"""
S.append(FINAL)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(S,1):
        fn=f'{D}/slide{i}.html'; open(fn,'w').write(h); pg.goto('file://'+fn); pg.wait_for_timeout(600); pg.screenshot(path=f'{D}/slide{i}.jpg',type='jpeg',quality=93)
    b.close()
