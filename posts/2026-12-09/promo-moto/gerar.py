import os
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd()
pn=f"file://{R}/fotos/pneu-moto-18-maggion-close.jpg"; bt=f"file://{R}/fotos/bateria-moto-03-naja.jpg"; logo=f"file://{R}/marca/logo.png"
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
ZAP='<svg viewBox="0 0 24 24" fill="#0a0a0a"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
H=f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:#0b0b0f}}
.bg{{position:absolute;inset:0;background:radial-gradient(circle at 50% 18%,#c4121f 0,#6d0a12 38%,#0b0b0f 72%)}}
.ray{{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 16%,rgba(255,212,0,.08) 0 5deg,transparent 5deg 15deg)}}
.top{{position:absolute;left:56px;right:56px;top:54px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:100px}}
.tg{{background:#ffd400;color:#0a0a0a;font:700 30px BC;letter-spacing:3px;padding:8px 22px;border-radius:40px}}
.burst{{position:absolute;left:50%;top:205px;transform:translateX(-50%) rotate(-3deg);background:#ffd400;color:#c4121f;font:italic 900 150px/1 BC;padding:6px 44px 14px;border-radius:18px;box-shadow:0 14px 0 #8a6d00,0 24px 50px rgba(0,0,0,.5);letter-spacing:-1px;white-space:nowrap}}
h1{{position:absolute;left:0;right:0;top:420px;text-align:center;font:italic 900 112px/.88 BC;text-transform:uppercase;text-shadow:0 6px 24px rgba(0,0,0,.6)}}
h1 b{{color:#ffd400}}
.cards{{position:absolute;left:44px;right:44px;top:650px;display:flex;gap:24px}}
.c{{flex:1;background:#fff;border-radius:30px;overflow:hidden;color:#0a0a0a;box-shadow:0 26px 50px rgba(0,0,0,.55)}}
.c .ph{{height:470px;background-size:cover;background-position:center 45%;position:relative}}
.c .ph span{{position:absolute;left:18px;top:18px;background:#c4121f;color:#fff;font:italic 900 40px BC;padding:4px 18px;border-radius:12px}}
.c ul{{list-style:none;padding:22px 22px 26px}}
.c li{{font:700 29px/1.25 Inter;padding:9px 0 9px 46px;position:relative}}
.c li:before{{content:'✔';position:absolute;left:0;top:7px;width:34px;height:34px;border-radius:50%;background:#ffd400;font-size:20px;display:grid;place-items:center}}
.x10{{position:absolute;left:44px;right:44px;top:1430px;background:#ffd400;color:#0a0a0a;border-radius:26px;text-align:center;padding:16px 10px 20px;box-shadow:0 0 0 6px #0b0b0f,0 0 0 10px #ffd400}}
.x10 small{{display:block;font:700 30px BC;letter-spacing:5px}}
.x10 b{{font:italic 900 118px/.95 BC}} .x10 b i{{color:#c4121f;font-style:italic}}
.note{{position:absolute;left:0;right:0;top:1640px;text-align:center;font:600 28px Inter;color:#f1d3d6}}
.zap{{position:absolute;left:44px;right:44px;bottom:78px;background:#25d366;border-radius:24px;display:flex;align-items:center;gap:20px;padding:16px 26px;color:#0a0a0a}}
.zap svg{{width:70px}} .zap small{{display:block;font:700 24px BC;letter-spacing:2px}} .zap b{{font:italic 900 64px/1 BC}}
.zap em{{margin-left:auto;font:700 22px/1.2 Inter;font-style:normal;text-align:right}}
.end{{position:absolute;left:0;right:0;bottom:30px;text-align:center;font:500 22px Inter;color:#b9a9ab}}
</style></head><body><div class=bg></div><div class=ray></div>
<div class=top><img src="{logo}"><div class=tg>OFERTA PRA SUA MOTO</div></div>
<div class=burst>PROMOÇÃO</div>
<h1>Pneu e bateria<br><b>pra sua moto!</b></h1>
<div class=cards>
<div class=c><div class=ph style="background-image:url('{pn}')"><span>PNEU DE MOTO</span></div><ul><li>Troca grátis</li><li>Preço em conta</li><li>Marcas originais</li></ul></div>
<div class=c><div class=ph style="background-image:url('{bt}');background-position:center 55%"><span>BATERIA DE MOTO</span></div><ul><li>5Ah, 6Ah e 7Ah</li><li>Entrega e instalação grátis</li><li>Várias marcas</li></ul></div>
</div>
<div class=x10><small>PNEU E BATERIA</small><b>EM ATÉ <i>10X</i> SEM JUROS</b></div>
<div class=note>Consulte os valores no WhatsApp 👇</div>
<div class=zap>{ZAP}<div><small>CHAMA NO ZAP</small><b>(88) 9.8865-5130</b></div><em>Diz que viu<br>no Instagram 📲</em></div>
<div class=end>Rua Deolino Barreto, 860 · Centro · Crateús/CE</div>
</body></html>"""
open('story.html','w').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+D+'/story.html'); pg.wait_for_timeout(600); pg.screenshot(path='story.jpg',type='jpeg',quality=93); b.close()
