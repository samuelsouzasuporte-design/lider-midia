#!/usr/bin/env python3
"""NOVO LAYOUT (dono, 29/12/2026: "mudar layout pra um novo e ser mais criativo").
Uso: python3 ferramentas/gerar_novo.py <arte.json> <pasta_saida>   -> story.jpg (1080x1920) e feed.jpg (1080x1350)
JSON: estilo ("claro" | "pop" | "vidro"), foto, posicao_foto, tag, titulo [2-3 linhas curtas],
      marca (palavra/linha do título que ganha destaque), beneficios [3 textos curtos], selo (2 linhas curtas "A|B", opcional)
"""
import sys, os, json, html
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=R+'/ferramentas/fontes'
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
foto='file://'+R+'/'+cfg['foto']; pos=cfg.get('posicao_foto','center 50%'); logo='file://'+R+'/marca/logo.png'
tag=cfg.get('tag',''); tit=cfg['titulo']; marca=cfg.get('marca',''); ben=cfg.get('beneficios',[]); selo=cfg.get('selo','')
est=cfg.get('estilo','claro')
FONT=f"""@font-face{{font-family:Anton;src:url('file://{F}/Anton-Regular.ttf')}}
@font-face{{font-family:AB;src:url('file://{F}/ArchivoBlack-Regular.ttf')}}
@font-face{{font-family:MS;font-weight:100 900;src:url('file://{F}/Montserrat-var.ttf')}}"""
ZAP='<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
CK='<svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def T(cls_m):
    o=[]
    for l in tit:
        e=html.escape(l)
        if marca and marca in l: e=e.replace(html.escape(marca),f'<span class="{cls_m}">{html.escape(marca)}</span>')
        o.append(f'<div>{e}</div>')
    return ''.join(o)
def claro(W,H):
    st=H>1500; ph=int(H*(.50 if st else .43)); k=1 if st else .80
    b=''.join(f'<li><i>{CK}</i>{html.escape(x)}</li>' for x in ben)
    return f"""<style>{FONT}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#f4f1ea;font-family:MS;color:#0b1b3f}}
.ph{{position:absolute;inset:0 0 auto 0;height:{ph+70}px;background:url('{foto}') {pos}/cover}}
.ph:before{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,#0b1b3fcc 0,#0b1b3f00 26%)}}
.lg{{position:absolute;left:{56*k}px;top:{(120 if st else 50)}px;height:{96*k}px;filter:drop-shadow(0 4px 12px #0008)}}
.card{{position:absolute;left:0;right:0;top:{ph}px;bottom:0;background:#f4f1ea;border-radius:{64*k}px {64*k}px 0 0;padding:{58*k}px {64*k}px 0}}
.tag{{display:inline-block;background:#0b1b3f;color:#ffc20e;font:800 {26*k}px MS;letter-spacing:{5*k}px;padding:{10*k}px {22*k}px;border-radius:99px}}
.t{{font:{96*k}px/1.04 AB;letter-spacing:-2px;margin-top:{24*k}px;text-transform:uppercase;white-space:nowrap}}
.m{{background:linear-gradient(transparent 52%,#ffc20e 52%,#ffc20e 92%,transparent 92%);padding:0 {8*k}px}}
ul{{list-style:none;margin-top:{34*k}px;display:flex;flex-direction:column;gap:{14*k}px}}
li{{display:flex;align-items:center;gap:{18*k}px;font:700 {36*k}px MS}} li i{{width:{46*k}px;height:{46*k}px;border-radius:50%;background:#ffc20e;color:#0b1b3f;display:flex;align-items:center;justify-content:center;flex:none}} li svg{{width:{30*k}px}}
.zap{{position:absolute;left:{64*k}px;right:{64*k}px;bottom:{(150 if st else 46)}px;background:#0b1b3f;color:#fff;border-radius:{30*k}px;padding:{22*k}px {30*k}px;display:flex;align-items:center;gap:{20*k}px}}
.zap svg{{width:{62*k}px;color:#25d366;flex:none}} .zap small{{display:block;font:700 {20*k}px MS;letter-spacing:3px;color:#ffc20e}} .zap b{{font:{52*k}px/1 AB}}
.zap em{{margin-left:auto;font:600 {21*k}px/1.35 MS;font-style:normal;text-align:right;color:#c9d2ea}}
.selo{{position:absolute;right:{60*k}px;top:{ph-110*k}px;width:{210*k}px;height:{210*k}px;border-radius:50%;background:#ffc20e;color:#0b1b3f;display:flex;flex-direction:column;align-items:center;justify-content:center;font:{40*k}px/1 AB;text-align:center;transform:rotate(10deg);box-shadow:0 10px 30px #0006;border:{6*k}px dashed #0b1b3f;outline:{10*k}px solid #ffc20e}}
</style><div class=ph></div><img class=lg src="{logo}"><div class=card><span class=tag>{html.escape(tag)}</span><div class=t>{T('m')}</div><ul>{b}</ul></div>
{('<div class=selo>'+selo.replace('|','<br>')+'</div>') if selo else ''}
<div class=zap>{ZAP}<div><small>CHAMA NO WHATSAPP</small><b>(88) 9.8865-5130</b></div><em>Rua Deolino Barreto, 860<br>Centro · Crateús/CE</em></div>"""
def pop(W,H):
    st=H>1500; k=1 if st else .8; top=(130 if st else 50)
    b=''.join(f'<span>{html.escape(x)}</span>' for x in ben)
    fh=int(H*(.40 if st else .40))
    return f"""<style>{FONT}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#ffc20e;font-family:MS;color:#111}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(#0000001f 2.5px,transparent 3px) 0 0/34px 34px}}
.lg{{position:absolute;left:{56*k}px;top:{top}px;background:#111;border-radius:{22*k}px;padding:{14*k}px {26*k}px;transform:rotate(-2deg);box-shadow:{8*k}px {8*k}px 0 #fff}} .lg img{{height:{74*k}px;display:block}}
.tag{{position:absolute;right:{56*k}px;top:{top+18*k}px;background:#fff;border:{5*k}px solid #111;font:900 {26*k}px MS;letter-spacing:3px;padding:{10*k}px {20*k}px;border-radius:99px;transform:rotate(3deg)}}
.t{{position:absolute;left:{56*k}px;right:{40*k}px;top:{top+150*k}px;font:{176*k}px/.98 Anton;text-transform:uppercase;letter-spacing:-1px}}
.m{{color:#fff;-webkit-text-stroke:{5*k}px #111;paint-order:stroke fill;text-shadow:{8*k}px {8*k}px 0 #111}}
.fr{{position:absolute;left:{70*k}px;right:{70*k}px;bottom:{(430 if st else 250)}px;height:{fh}px;border:{8*k}px solid #111;border-radius:{44*k}px;background:url('{foto}') {pos}/cover;transform:rotate(-2.5deg);box-shadow:{16*k}px {16*k}px 0 #111}}
.selo{{position:absolute;right:{40*k}px;bottom:{(430 if st else 250)+fh-150*k}px;width:{230*k}px;height:{230*k}px;border-radius:50%;background:#e3122b;color:#fff;border:{7*k}px solid #111;display:flex;align-items:center;justify-content:center;text-align:center;font:{46*k}px/1 Anton;transform:rotate(12deg);box-shadow:{8*k}px {8*k}px 0 #111}}
.b{{position:absolute;left:{56*k}px;right:{56*k}px;bottom:{(300 if st else 150)}px;display:flex;gap:{14*k}px;flex-wrap:wrap}} .b span{{background:#111;color:#ffc20e;font:800 {30*k}px MS;padding:{12*k}px {22*k}px;border-radius:{16*k}px}}
.zap{{position:absolute;left:0;right:0;bottom:0;height:{(250 if st else 120)}px;background:#111;color:#fff;display:flex;align-items:{'flex-start' if st else 'center'};padding:{(34 if st else 0)}px {56*k}px 0;gap:{20*k}px}}
.zap svg{{width:{66*k}px;color:#25d366;flex:none}} .zap small{{display:block;font:800 {20*k}px MS;letter-spacing:3px;color:#ffc20e}} .zap strong{{font:{66*k}px/1 Anton;letter-spacing:1px}}
.zap em{{margin-left:auto;font:600 {21*k}px/1.35 MS;font-style:normal;text-align:right;color:#bbb}}
</style><div class=lg><img src="{logo}"></div><div class=tag>{html.escape(tag)}</div><div class=t>{T('m')}</div><div class=fr></div>
{('<div class=selo>'+selo.replace('|','<br>')+'</div>') if selo else ''}<div class=b>{b}</div>
<div class=zap>{ZAP}<div><small>CHAMA NO WHATSAPP</small><strong>(88) 9.8865-5130</strong></div><em>Rua Deolino Barreto, 860<br>Centro · Crateús/CE</em></div>"""
def vidro(W,H):
    st=H>1500; k=1 if st else .84
    b=''.join(f'<span><i>{CK}</i>{html.escape(x)}</span>' for x in ben)
    return f"""<style>{FONT}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#000;font-family:MS;color:#fff}}
.ph{{position:absolute;inset:0;background:url('{foto}') {pos}/cover}}
.ph:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,#000a 0,#0000 22%,#0000 38%,#030a1cee 78%)}}
.lg{{position:absolute;left:50%;transform:translateX(-50%);top:{(130 if st else 50)}px;height:{92*k}px;filter:drop-shadow(0 4px 14px #000a)}}
.g{{position:absolute;left:{48*k}px;right:{48*k}px;bottom:{(170 if st else 50)}px;border-radius:{52*k}px;padding:{50*k}px {52*k}px {44*k}px;background:#0c1836a6;backdrop-filter:blur(22px) saturate(1.3);border:1.5px solid #ffffff3d;box-shadow:0 30px 80px #000a}}
.g:before{{content:'';position:absolute;left:{52*k}px;top:0;width:{150*k}px;height:{8*k}px;background:#ffc20e;border-radius:0 0 8px 8px}}
.tag{{font:700 {25*k}px MS;letter-spacing:{7*k}px;color:#ffc20e}}
.t{{font:900 {104*k}px/1.03 MS;letter-spacing:-3px;margin-top:{16*k}px;text-transform:uppercase}} .m{{color:#ffc20e}}
.b{{display:flex;flex-wrap:wrap;gap:{12*k}px;margin-top:{30*k}px}} .b span{{display:flex;align-items:center;gap:{10*k}px;font:600 {28*k}px MS;background:#ffffff1c;border:1px solid #ffffff38;border-radius:99px;padding:{11*k}px {22*k}px {11*k}px {14*k}px}}
.b i{{width:{34*k}px;height:{34*k}px;border-radius:50%;background:#ffc20e;color:#0b1b3f;display:flex;align-items:center;justify-content:center}} .b svg{{width:{24*k}px}}
.zap{{display:flex;align-items:center;gap:{18*k}px;margin-top:{34*k}px;padding-top:{30*k}px;border-top:1px solid #ffffff33}}
.zap>svg{{width:{60*k}px;color:#25d366;flex:none}} .zap small{{display:block;font:700 {19*k}px MS;letter-spacing:3px;color:#b9c6e6}} .zap strong{{font:900 {50*k}px/1.05 MS;letter-spacing:-1px}}
.zap em{{margin-left:auto;font:500 {20*k}px/1.4 MS;font-style:normal;text-align:right;color:#b9c6e6}}
.selo{{position:absolute;right:{70*k}px;top:{(300 if st else 170)}px;background:#ffc20e;color:#0b1b3f;font:900 {34*k}px/1.05 MS;text-align:center;padding:{20*k}px {28*k}px;border-radius:{26*k}px;transform:rotate(6deg);box-shadow:0 14px 40px #0009}}
</style><div class=ph></div><img class=lg src="{logo}">{('<div class=selo>'+selo.replace('|','<br>')+'</div>') if selo else ''}
<div class=g><div class=tag>{html.escape(tag)}</div><div class=t>{T('m')}</div><div class=b>{b}</div>
<div class=zap>{ZAP}<div><small>CHAMA NO WHATSAPP</small><strong>(88) 9.8865-5130</strong></div><em>Rua Deolino Barreto, 860<br>Centro · Crateús/CE</em></div></div>"""
fn={'claro':claro,'pop':pop,'vidro':vidro}[est]
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch()
    for n,(W,H) in {'story':(1080,1920),'feed':(1080,1350)}.items():
        h=out+f'/{n}.html'; open(h,'w').write('<html><head><meta charset=utf-8></head><body>'+fn(W,H)+'</body></html>')
        pg=br.new_page(viewport={'width':W,'height':H}); pg.goto('file://'+os.path.abspath(h)); pg.wait_for_timeout(700)
        pg.screenshot(path=out+f'/{n}.jpg',type='jpeg',quality=93); os.remove(h)
    br.close()
print(out)
