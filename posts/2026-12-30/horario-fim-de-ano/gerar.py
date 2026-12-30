import os,random,math
R=os.path.abspath('../../..'); F=R+'/ferramentas/fontes'; D=os.getcwd(); logo=f"file://{R}/marca/logo.png"
css=""
for v,w in (('800-italic',800),('900-italic',900)): css+=f"@font-face{{font-family:BC;font-weight:{w};font-style:italic;src:url('file://{F}/barlow-condensed-latin-{v}.woff2')}}"
for w in (500,600,700): css+=f"@font-face{{font-family:Inter;font-weight:{w};src:url('file://{F}/inter-latin-{w}-normal.woff2')}}"
LIN=[("31/12","QUINTA","07:00 às 12:00",False),("01/01","SEXTA","FECHADO",True),("02/01","SÁBADO","07:00 às 12:00",False)]
def fogo(cx,cy,r,cor,n=18):
    s=''
    for i in range(n):
        a=2*math.pi*i/n; x1,y1=cx+math.cos(a)*r*.28,cy+math.sin(a)*r*.28; x2,y2=cx+math.cos(a)*r,cy+math.sin(a)*r
        s+=f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{cor}" stroke-width="5" stroke-linecap="round" opacity=".85"/><circle cx="{cx+math.cos(a)*r*1.12:.0f}" cy="{cy+math.sin(a)*r*1.12:.0f}" r="5" fill="{cor}"/>'
    return s
def page(W,H,st):
    k=1 if st else .78; random.seed(7)
    conf=''.join(f'<i style="left:{random.randint(0,W)}px;top:{random.randint(0,H)}px;width:{random.randint(8,20)}px;height:{random.randint(5,10)}px;background:{random.choice(["#ffc20e","#fff","#ffd95c","#ff8a00"])};transform:rotate({random.randint(0,180)}deg);opacity:{random.uniform(.25,.8):.2f}"></i>' for _ in range(70))
    fg=fogo(150,(330 if st else 150),150*k,'#ffc20e')+fogo(W-140,(420 if st else 210),120*k,'#fff')+fogo(W-230,(H-520 if st else H-330),100*k,'#ff8a00',14)+fogo(120,(H-600 if st else H-380),90*k,'#ffd95c',14)
    rows=''.join(f'<div class="r{" f" if fe else ""}"><div class=d><b>{d}</b><small>{ds}</small></div><div class=h>{h}</div></div>' for d,ds,h,fe in LIN)
    top=130 if st else 44
    return f"""<html><head><meta charset=utf-8><style>{css}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:radial-gradient(ellipse at 50% 28%,#143f86 0,#0a2150 45%,#040b1e 100%)}}
i{{position:absolute;border-radius:2px}} svg.fg{{position:absolute;inset:0;opacity:.5}}
.c{{position:absolute;left:0;right:0;top:{top}px;text-align:center}}
.lg{{height:{96*k}px}}
.rel{{width:{120*k}px;height:{120*k}px;border:{10*k}px solid #ffc20e;border-radius:50%;margin:{26*k}px auto {6*k}px;position:relative}}
.rel:before{{content:'';position:absolute;left:50%;top:{18*k}px;width:{9*k}px;height:{38*k}px;margin-left:{-4.5*k}px;background:#fff;border-radius:9px}}
.rel:after{{content:'';position:absolute;left:50%;top:50%;width:{34*k}px;height:{9*k}px;margin-top:{-4.5*k}px;background:#fff;border-radius:9px;transform-origin:left center;transform:rotate(25deg)}}
.t1{{font:italic 900 {220*k}px/.92 BC;color:#ffc20e;letter-spacing:-2px;text-shadow:0 7px 0 #b37800,0 14px 34px #000a}}
.t2{{font:italic 800 {84*k}px/1 BC;letter-spacing:{6*k}px;margin-top:{6*k}px}}
.rows{{margin:{38*k}px {70*k}px 0;display:flex;flex-direction:column;gap:{22*k}px}}
.r{{display:flex;align-items:stretch;background:#fff;border-radius:{30*k}px;overflow:hidden;box-shadow:0 16px 40px #0008}}
.d{{background:#ffc20e;color:#0b1b3f;width:{300*k}px;padding:{20*k}px 0;flex:none}} .d b{{display:block;font:italic 900 {84*k}px/1 BC}} .d small{{font:700 {22*k}px Inter;letter-spacing:4px}}
.h{{flex:1;display:flex;align-items:center;justify-content:center;color:#0b1b3f;font:italic 900 {78*k}px/1 BC;letter-spacing:1px}}
.r.f .h{{color:#fff;background:#d81b2c;letter-spacing:{8*k}px}}
.pl{{margin:{30*k}px {70*k}px 0;border:{4*k}px solid #ffc20e;border-radius:{30*k}px;padding:{22*k}px {20*k}px;background:#ffc20e1f}} .pl b{{display:block;font:italic 900 {76*k}px/1 BC;color:#ffc20e;letter-spacing:1px}} .pl span{{display:block;font:600 {30*k}px/1.3 Inter;margin-top:{8*k}px}}
.bf{{font:italic 900 {(96 if st else 84)*k}px/1 BC;margin-top:{(36 if st else 30)*k}px;text-shadow:0 5px 0 #0006}} .bf span{{color:#ffc20e}}
.sub{{font:600 {32*k}px/1.35 Inter;color:#c9d6f2;margin-top:{10*k}px}}
.zap{{position:absolute;left:{70*k}px;right:{70*k}px;bottom:{(170 if st else 40)}px;background:#ffc20e;color:#0b1b3f;border-radius:{30*k}px;padding:{20*k}px {30*k}px;display:flex;align-items:center;gap:{18*k}px}}
.zap svg{{width:{60*k}px;flex:none}} .zap small{{display:block;font:700 {20*k}px Inter;letter-spacing:3px}} .zap strong{{font:italic 900 {62*k}px/1 BC}}
.zap em{{margin-left:auto;font:600 {21*k}px/1.35 Inter;font-style:normal;text-align:right}}
</style></head><body>{conf}<svg class=fg viewBox="0 0 {W} {H}">{fg}</svg>
<div class=c><img class=lg src="{logo}"><div class=rel></div><div class=t1>HORÁRIO</div><div class=t2>DE FIM DE ANO</div>
<div class=rows>{rows}</div><div class=pl><b>ESTAMOS DE PLANTÃO!</b><span>Loja fechada? A gente atende você pelo WhatsApp.</span></div><div class=bf>FELIZ <span>2027,</span> CRATEÚS!</div></div>
<div class=zap><svg viewBox="0 0 24 24"><path fill="#0b1b3f" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg><div><small>CHAMA NO WHATSAPP</small><strong>(88) 9.8865-5130</strong></div><em>Rua Deolino Barreto, 860<br>Centro · Crateús/CE</em></div>
</body></html>"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,(W,H,st) in {'story':(1080,1920,True),'feed':(1080,1350,False)}.items():
        open('s.html','w').write(page(W,H,st)); pg=b.new_page(viewport={'width':W,'height':H}); pg.goto('file://'+D+'/s.html'); pg.wait_for_timeout(800)
        pg.screenshot(path=n+'.jpg',type='jpeg',quality=93); pg.screenshot(path=f'horario-fim-de-ano-{n}.png')
    b.close(); os.remove('s.html')
