import os,random
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd()
logo=f"file://{R}/marca/logo.png"; bat=f"file://{R}/canva/moura-sem-fundo.png"
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
random.seed(11)
# pisca-pisca: fio curvo com lâmpadas
luzes=''
cores=['#ffd400','#ff3b3b','#2ee66b','#3fa9ff','#ffffff']
for i in range(19):
    x=20+i*56; y=170+int(38*((i%6)/5))
    luzes+=f'<i style="left:{x}px;top:{y+((i*37)%30)}px;background:{cores[i%5]};box-shadow:0 0 18px {cores[i%5]}"></i>'
brilhos=''.join(f'<s style="left:{random.randint(0,1060)}px;top:{random.randint(250,1700)}px;opacity:{random.uniform(.15,.5):.2f}">✦</s>' for _ in range(26))
ZAP='<svg viewBox="0 0 24 24" fill="#0a2a8f"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
H=f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:radial-gradient(ellipse at 50% 55%,#1b4fe0 0,#0a2a8f 45%,#05154d 85%)}}
.fio{{position:absolute;left:-20px;right:-20px;top:150px;height:120px;border-bottom:4px solid #0b1440;border-radius:0 0 50% 50%}}
.lz i{{position:absolute;width:26px;height:36px;border-radius:50% 50% 45% 45%}}
s{{position:absolute;color:#ffd400;font-size:34px;text-decoration:none}}
.top{{position:absolute;left:56px;right:56px;top:48px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:92px}}
.chip{{background:#ffd400;color:#0a2a8f;font:700 30px BC;letter-spacing:3px;padding:8px 22px;border-radius:40px}}
.h{{position:absolute;left:0;right:0;top:300px;text-align:center}}
.h small{{font:700 44px BC;letter-spacing:8px;color:#ffd400}}
.h h1{{font:italic 900 176px/.84 BC;text-transform:uppercase;margin-top:10px;text-shadow:0 10px 30px #0008}}
.h h1 span{{color:#ffd400}}
.glow{{position:absolute;left:50%;top:690px;width:700px;height:700px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(#ffd40055,transparent 62%)}}
.bat{{position:absolute;left:50%;top:705px;width:540px;transform:translateX(-50%);filter:drop-shadow(0 40px 40px #000a)}}
.laco{{position:absolute;left:600px;top:690px;font-size:100px;transform:rotate(14deg)}}
.pills{{position:absolute;left:40px;right:40px;top:1300px;display:flex;flex-direction:column;gap:16px}}
.p{{display:flex;align-items:center;gap:20px;background:#fff;color:#0a2a8f;border-radius:22px;padding:14px 24px;box-shadow:0 10px 30px #0006}}
.p b{{flex:none;width:76px;height:76px;border-radius:18px;background:#ffd400;display:grid;place-items:center;font:italic 900 40px BC}}
.p span{{font:italic 900 50px/1 BC;text-transform:uppercase}}
.p em{{display:block;font:600 24px Inter;font-style:normal;color:#334;margin-top:4px;text-transform:none}}
.zap{{position:absolute;left:40px;right:40px;bottom:52px;background:#ffd400;color:#0a2a8f;border-radius:24px;display:flex;align-items:center;gap:18px;padding:16px 26px}}
.zap svg{{width:68px}} .zap small{{display:block;font:700 24px BC;letter-spacing:2px}} .zap b{{font:italic 900 62px/1 BC}}
.zap em{{margin-left:auto;font:700 21px/1.25 Inter;font-style:normal;text-align:right}}
</style></head><body>{brilhos}<div class=fio></div><div class=lz>{luzes}</div>
<div class=top><img src="{logo}"><div class=chip>REVENDA MOURA</div></div>
<div class=h><small>NATAL NA ESTRADA?</small><h1>VAI DE<br><span>MOURA!</span></h1></div>
<div class=glow></div><img class=bat src="{bat}"><div class=laco>🎀</div>
<div class=pills>
<div class=p><b>10X</b><div><span>Moura em até 10x sem juros</span></div></div>
<div class=p><b>🔧</b><div><span>Entrega e instalação grátis</span></div></div>
<div class=p><b>📱</b><div><span>Pediu no www.mourafacil.com?</span><em>Entrega e instalação em até 50 minutos</em></div></div>
</div>
<div class=zap>{ZAP}<div><small>CHAMA NO ZAP</small><b>(88) 9.8865-5130</b></div><em>Diz que viu<br>no Instagram 📲</em></div>
</body></html>"""
open('s.html','w').write(H)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+D+'/s.html'); pg.wait_for_timeout(600); pg.screenshot(path='story.jpg',type='jpeg',quality=93); pg.screenshot(path='moura-natal.png'); b.close()
os.remove('s.html')
