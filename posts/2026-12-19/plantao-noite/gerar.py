import os
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd()
logo=f"file://{R}/marca/logo.png"
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
import random; random.seed(7)
stars=''.join(f'<i style="left:{random.randint(0,1080)}px;top:{random.randint(0,900)}px;width:{s}px;height:{s}px;opacity:{random.uniform(.3,1):.2f}"></i>' for s in [random.choice([2,3,3,4,5]) for _ in range(90)])
# skyline
bld=''; x=0; random.seed(3)
while x<1080:
    w=random.randint(50,120); h=random.randint(80,230)
    win=''.join(f'<b style="left:{random.randint(8,w-18)}px;top:{random.randint(14,h-24)}px"></b>' for _ in range(random.randint(1,4)))
    bld+=f'<div class=bd style="left:{x}px;width:{w}px;height:{h}px">{win}</div>'; x+=w+random.randint(0,6)
ZAP='<svg viewBox="0 0 24 24" fill="#0b1440"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
H=f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:linear-gradient(#050a24 0%,#0b1a55 45%,#1a2f86 70%,#0b1440 100%)}}
.st i{{position:absolute;background:#fff;border-radius:50%;box-shadow:0 0 6px #fff}}
.moon{{position:absolute;right:150px;top:160px;width:170px;height:170px;border-radius:50%;box-shadow:46px 22px 0 0 #ffe680;filter:drop-shadow(0 0 40px #ffd400aa)}}

.top{{position:absolute;left:56px;top:54px}} .top img{{height:100px}}
.h{{position:absolute;left:60px;right:60px;top:300px}}
.h small{{font:700 40px BC;letter-spacing:8px;color:#ffd400}}
.h h1{{font:italic 900 150px/.86 BC;text-transform:uppercase;margin-top:12px;text-shadow:0 8px 30px #0008}}
.h h1 span{{color:#ffd400}}
.bat{{position:absolute;left:50%;top:760px;transform:translateX(-50%);width:420px;height:200px;border:12px solid #fff;border-radius:34px;padding:16px;display:flex;gap:14px}}
.bat:after{{content:'';position:absolute;right:-42px;top:54px;width:26px;height:70px;background:#fff;border-radius:0 12px 12px 0}}
.bat i{{flex:1;border-radius:12px;background:rgba(255,255,255,.12)}}
.bat i.r{{background:#ff3b3b;box-shadow:0 0 30px #ff3b3b}}
.bolt{{position:absolute;left:50%;top:795px;transform:translateX(-50%);font:900 150px/1 BC;color:#ffd400;text-shadow:0 0 30px #ffd400}}
.q{{position:absolute;left:60px;right:60px;top:1010px;text-align:center;font:italic 900 76px/.98 BC;text-transform:uppercase}}
.q span{{color:#ffd400}}
.city{{position:absolute;left:0;right:0;bottom:0;height:300px;z-index:1}}
.bd{{position:absolute;bottom:0;background:#050a24}}
.bd b{{position:absolute;width:10px;height:14px;background:#ffd400;opacity:.85;box-shadow:0 0 8px #ffd400}}
.card{{position:absolute;left:44px;right:44px;top:1290px;background:#ffd400;color:#0b1440;border-radius:30px;padding:24px 30px;box-shadow:0 0 0 6px #071036,0 0 0 10px #ffd400,0 0 60px #ffd40055}}
.card small{{display:block;font:700 30px BC;letter-spacing:4px}}
.card .r{{display:flex;align-items:center;gap:18px;margin-top:6px}} .card svg{{width:80px}}
.card b{{font:italic 900 84px/1 BC}}
.card p{{font:600 26px Inter;margin-top:8px}}
.ev{{position:absolute;left:44px;right:44px;top:1560px;z-index:2;background:linear-gradient(90deg,#6a12c9,#c13cff);border-radius:22px;padding:16px 24px;text-align:center;font:italic 900 44px BC;box-shadow:0 0 40px #c13cff88}}
.ev span{{color:#ffd400}}
</style></head><body><div class=st>{stars}</div><div class=moon></div>
<div class=top><img src="{logo}"></div>
<div class=h><small>SÁBADO À NOITE</small><h1>Boa noite,<br><span>Crateús!</span></h1></div>
<div class=bat><i class=r></i><i></i><i></i><i></i></div>
<div class=q>O rolê de hoje<br>não pode parar por<br><span>bateria fraca!</span></div>
<div class=card><small>PLANTÃO ON-LINE NO WHATSAPP</small><div class=r>{ZAP}<b>(88) 9.8865-5130</b></div><p>Precisou de bateria ou pneu? Chama no zap e diz que viu no Instagram 📲</p></div>
<div class=ev>🔊 AMANHÃ: A LÍDER NO <span>CRATEÚS SOUND</span></div>
<div class=city>{bld}</div>
</body></html>"""
open('s.html','w').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+D+'/s.html'); pg.wait_for_timeout(600); pg.screenshot(path='story.jpg',type='jpeg',quality=93); b.close()
os.remove('s.html')
