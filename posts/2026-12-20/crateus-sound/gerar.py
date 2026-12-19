import os,sys
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd()
logo=f"file://{R}/marca/logo.png"; ev="file://"+os.getcwd()+"/logo-evento.png"
css=''
for w,st in ((700,'normal'),(800,'italic'),(900,'italic')): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:{st};src:url('file://{F}/barlow-condensed-latin-{w}-{st}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
ZAP='<svg viewBox="0 0 24 24" fill="#3a0a70"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
# equalizador: barras = baterias com nível
lv=[3,5,7,9,6,10,8,11,7,9,5,8,4]
bars=''
for i,n in enumerate(lv):
    cells=''.join(f'<i style="background:{("#ffffff" if k<=11-n+0 else ("#e98bff" if k<11-n+3 else "#a13cf5")) if k>=11-n else "rgba(255,255,255,.07)"};{"box-shadow:0 0 14px #c56bffaa" if k>=11-n else ""}"></i>' for k in range(11))
    bars+=f'<div class=bar><b></b>{cells}</div>'
def page(dia,quando):
    return f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:#0a0016}}
.bg{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 44%,#6a12c9 0,#2b0659 34%,#0a0016 70%)}}
.beam{{position:absolute;top:-200px;width:260px;height:1500px;background:linear-gradient(#c56bff66,transparent 80%);filter:blur(10px);transform-origin:top center}}
.top{{position:absolute;left:56px;right:56px;top:54px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:100px}}
.chip{{background:#ffd400;color:#12002a;font:700 30px BC;letter-spacing:3px;padding:8px 22px;border-radius:40px}}
.k{{position:absolute;left:0;right:0;top:180px;text-align:center}}
.k .ev{{display:block;width:700px;margin:-6px auto 0;filter:drop-shadow(0 0 40px #b34dffaa)}}
.k small{{display:inline-block;font:italic 900 64px BC;letter-spacing:10px;color:#fff;background:linear-gradient(90deg,#7b1fd1,#d14cff);border-radius:14px;border:none!important;padding:2px 34px;color:#e3c6ff;border-top:3px solid #c56bff;border-bottom:3px solid #c56bff;padding:4px 18px}}
.k h1{{font:italic 900 196px/.82 BC;margin-top:18px;text-transform:uppercase;letter-spacing:-2px;text-shadow:0 0 40px #b34dff,0 8px 0 #3d0a7a}}
.k h1 span{{color:#ffd400}}
.k p{{font:700 38px BC;letter-spacing:4px;margin-top:4px;color:#fff}} .k p b{{color:#ffd400}}
.eq{{position:absolute;left:60px;right:60px;top:975px;height:240px;display:flex;gap:12px;align-items:flex-end;justify-content:center}}
.bar{{width:58px;display:flex;flex-direction:column;gap:6px;position:relative}}
.bar b{{width:24px;height:10px;margin:0 auto;background:#5a2a8a;border-radius:3px 3px 0 0}}
.bar i{{display:block;height:15px;border-radius:5px}}
.bolt{{position:absolute;left:50%;top:860px;transform:translateX(-50%);font-size:0}}
.mid{{position:absolute;left:0;right:0;top:1222px;text-align:center}}
.mid h2{{font:italic 900 92px/.95 BC;text-transform:uppercase}} .mid h2 span{{color:#ffd400}}
.tipos{{position:absolute;left:30px;right:30px;top:1372px;display:flex;justify-content:center;align-items:center;gap:10px 12px;flex-wrap:wrap}}
.tipos span{{font:italic 900 38px BC;background:#ffd400;color:#12002a;padding:4px 16px;border-radius:10px}}
.tt{{position:absolute;left:0;right:0;top:1325px;text-align:center;font:700 32px BC;letter-spacing:6px;color:#fff}}
.tipos .br{{flex-basis:100%;height:0}}
.tipos .t{{background:none;color:#fff;font:700 30px BC;letter-spacing:2px;padding:0 4px}}
.card{{position:absolute;left:44px;right:44px;top:1530px;background:linear-gradient(135deg,#6a12c9,#c13cff);color:#fff;border-radius:30px;padding:26px 30px 24px;box-shadow:0 0 0 6px #0a0016,0 0 0 10px #e98bff,0 0 70px #c13cff88}}
.card .n{{color:#ffd400}} .card .p{{border-top-color:#ffffff55!important}} .card svg{{background:#ffd400;border-radius:50%;padding:8px}}
.card .q{{font:italic 900 52px/.95 BC;text-transform:uppercase}}
.card .p{{display:flex;align-items:center;gap:18px;margin-top:16px;border-top:3px dashed #12002a55;padding-top:16px}}
.card svg{{width:74px;flex:none}}
.card small{{display:block;font:700 26px BC;letter-spacing:3px}}
.card .n{{font:italic 900 68px/1 BC}}
.foot{{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:600 25px Inter;color:#e3c6ff}}
</style></head><body><div class=bg></div>
<div class=beam style="left:60px;transform:rotate(18deg)"></div><div class=beam style="left:410px;transform:rotate(-4deg);opacity:.7"></div><div class=beam style="right:60px;transform:rotate(-20deg)"></div>
<div class=top><img src="{logo}"><div class=chip>PATROCINADOR OFICIAL</div></div>
<div class=k><small>{quando}</small><img class=ev src="{ev}"><p>DOMINGO <b>20/12</b> · BAR DO LINO · CRATEÚS</p></div>
<div class=eq>{bars}</div>
<div class=mid><h2>{dia}</h2></div>
<div class=tt>TODO TIPO DE BATERIA</div><div class=tipos><span>CARRO</span><span>MOTO</span><span>MOTO ELÉTRICA</span><i class=br></i><span>CAMINHÃO</span><span>SOM</span><span>NOBREAK</span></div><div class=card><div class=q>Som no talo e a bateria pediu arrego?</div>
<div class=p>{ZAP}<div><small>PLANTÃO NO WHATSAPP · A GENTE RESPONDE</small><div class=n>(88) 9.8865-5130</div></div></div></div>
<div class=foot>Chama no zap e diz que viu no Instagram 📲</div>
</body></html>"""
from playwright.sync_api import sync_playwright
V={'amanha':('AMANHÃ','A LÍDER <span>VAI TÁ LÁ!</span> 🔊'),'hoje':('HOJE','A LÍDER <span>TÁ LÁ!</span> 🔊')}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(q,d) in V.items():
        os.makedirs(k,exist_ok=True); h=f'{k}/s.html'; open(h,'w').write(page(d,q))
        pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+D+'/'+h); pg.wait_for_timeout(600); pg.screenshot(path=f'{k}/story.jpg',type='jpeg',quality=93); pg.screenshot(path=f'{k}/crateus-sound-{k}.png'); os.remove(h)
    b.close()
