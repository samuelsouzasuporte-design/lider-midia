"""FORRÓ (baião pé-de-serra) sintetizado: sanfona, zabumba, triângulo e baixo.
Pedido do dono em 29/12/2026: "quando for story vídeo animado, coloque uma música melhor ou um forró".
Uso: python3 ferramentas/reels/forro.py <saida.wav> <seed>   (mesma duração e compasso do musica.py: 124 BPM, 2 compassos de entrada)
Cada seed muda o tom, os acordes, a melodia da sanfona e a levada (baião, xote, arrasta-pé).
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 7
rng = np.random.default_rng(SEED)
LEVADA = SEED % 3            # 0 baião, 1 xote (mais lento, suingado), 2 arrasta-pé (mais rápido)
BPM = 124
BEAT = 60 / BPM; BAR = 4 * BEAT; S16 = BEAT / 4
NBARS = 16; TAIL = 4.6
DUR = NBARS * BAR + TAIL; N = int(DUR * SR)
L = np.zeros(N); R = np.zeros(N)

def t_(n): return np.arange(n) / SR
def idx(t): return int(t * SR)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def add(x, t, g=1.0, pan=0.0):
    i = idx(t)
    if i >= N or i < 0: return
    x = x[:N - i]
    L[i:i + len(x)] += x * g * (1 - pan) ; R[i:i + len(x)] += x * g * (1 + pan)

# ---------- instrumentos ----------
def zab_grave(g=1.0):
    n = idx(0.38); tt = t_(n)
    f = 58 + 70 * np.exp(-tt * 30)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
    pele = lp(rng.standard_normal(n), 900) * np.exp(-tt * 60) * 0.5
    return np.tanh((x + pele) * 1.7) * g
def zab_aguda():      # bacalhau (vareta na pele de baixo)
    n = idx(0.09); tt = t_(n)
    x = bp(rng.standard_normal(n), 1500, 6000) * np.exp(-tt * 75)
    tom = np.sin(2 * np.pi * 420 * tt) * np.exp(-tt * 60) * 0.5
    return (x + tom) * 0.55
def triangulo(aberto):
    n = idx(0.42 if aberto else 0.07); tt = t_(n)
    x = sum(a * np.sin(2 * np.pi * f * tt + p) for f, a, p in ((3520, 1, 0), (5274, .7, 1), (7040, .5, 2), (9397, .35, 3), (11840, .2, 4)))
    x += hp(rng.standard_normal(n), 8000) * np.exp(-tt * 200) * 0.6
    return x * np.exp(-tt * (9 if aberto else 85)) * 0.30
def palheta(f, n):    # uma voz de sanfona: 3 palhetas (musette) + oitava
    tt = t_(n); x = np.zeros(n)
    for d, a in ((-0.004, .8), (0.0, 1.0), (0.0045, .8)):
        ph = (tt * f * (1 + d) + rng.random()) % 1.0
        x += a * ((2 * ph - 1) * 0.6 + np.sign(np.sin(2 * np.pi * ph)) * 0.4)
    ph = (tt * f * 2 + rng.random()) % 1.0
    x += 0.35 * (2 * ph - 1)
    return x / 3
def sanfona(notas, dur, g=1.0):
    n = idx(dur); tt = t_(n)
    x = sum(palheta(mtof(m), n) for m in notas) / max(1, len(notas)) ** 0.6
    x = lp(hp(x, 180), 3800)
    env = np.minimum(1, tt / 0.012) * np.minimum(1, (dur - tt) / 0.03).clip(0)
    fole = 1 + 0.10 * np.sin(2 * np.pi * 5.5 * tt)      # tremor do fole
    return x * env * fole * g
def baixo(f, dur):
    n = idx(dur); tt = t_(n)
    x = np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) + 0.15 * (2 * ((tt * f) % 1) - 1)
    env = np.minimum(1, tt / 0.006) * np.exp(-tt * 3.5) * np.minimum(1, (dur - tt) / 0.02).clip(0)
    return np.tanh(lp(x, 700) * 1.6) * env
def reverb(x, secs=1.3, wet=0.16):
    n = idx(secs); ir = lp(rng.standard_normal(n) * np.exp(-t_(n) * 5), 5000)
    y = fftconvolve(x, ir)[:len(x)]
    return y / (np.max(np.abs(y)) + 1e-9) * wet * np.max(np.abs(x))

# ---------- harmonia e melodia (escala nordestina: mixolídio, às vezes com 4ª aumentada) ----------
TOM = [55, 57, 60, 62, 52, 59][(SEED // 3) % 6]          # sol, lá, dó, ré, mi, si
ESC = [0, 2, 4, 6 if (SEED // 7) % 2 else 5, 7, 9, 10]   # lídio b7 (nordestino) ou mixolídio
PROG = [[0, 0, 5, 0], [0, 5, 7, 0], [0, 10, 5, 0], [0, 5, 0, 7]][(SEED // 2) % 4]   # graus em semitons
def acorde(r):
    if r == 7: return [TOM + 7, TOM + 11, TOM + 14, TOM + 17]       # V7
    if r == 10: return [TOM + 10, TOM + 14, TOM + 17]               # bVII
    if r == 5: return [TOM + 5, TOM + 9, TOM + 12]                  # IV
    return [TOM, TOM + 4, TOM + 7, TOM + 10]                        # I7
def grau(i):          # grau i da escala (pode passar da oitava)
    return TOM + 12 + ESC[i % 7] + 12 * (i // 7)
RITMOS = [  # semicolcheias tocadas em cada compasso (16 posições)
    [0, 2, 3, 4, 6, 8, 10, 11, 12, 14],
    [0, 1, 2, 3, 4, 6, 8, 9, 10, 11, 12, 14],
    [0, 3, 4, 6, 7, 8, 11, 12, 14, 15],
    [0, 2, 4, 5, 6, 8, 10, 12, 13, 14],
]
def frase(seed_local, alvo):
    r = np.random.default_rng(seed_local)
    pos = RITMOS[r.integers(len(RITMOS))]
    i = alvo + int(r.integers(0, 3)); notas = []
    for k, p in enumerate(pos):
        if p % 8 == 0: i = alvo + int(r.choice([0, 2, 4]))          # tempo forte: nota do acorde
        else: i += int(r.choice([-2, -1, -1, 1, 1, 2]))
        i = int(np.clip(i, alvo - 3, alvo + 8))
        fim = pos[k + 1] if k + 1 < len(pos) else 16
        notas.append((p, min(fim - p, 3), i))
    return notas
fA = frase(SEED * 13 + 1, 0); fB = frase(SEED * 13 + 2, 2); fC = frase(SEED * 13 + 3, 4)
FORMA = [fA, fB, fA, fC]
suingue = 0.035 if LEVADA == 1 else 0.012

san = np.zeros(N); perc_dry = []
def addsan(x, t, g=1.0):
    i = idx(t)
    if 0 <= i < N: x = x[:N - i]; san[i:i + len(x)] += x * g

for bar in range(NBARS):
    t0 = bar * BAR; r = PROG[bar % 4]; ch = acorde(r)
    intro = bar < 2; pausa = bar in (10, 11)
    desl = {0: 0, 5: 3, 7: 4, 10: 6}[r]                    # desloca a frase para o acorde
    # ---- sanfona: melodia em terças + acordes no contratempo (resfolego)
    for p, d, i in FORMA[bar % 4]:
        tt0 = t0 + p * S16 + (suingue if p % 2 else 0)
        m = grau(i + desl); m3 = grau(i + desl - 2)
        addsan(sanfona([m], d * S16 * 0.92, 0.55), tt0)
        addsan(sanfona([m3], d * S16 * 0.92, 0.33), tt0)
    if not intro:
        for p in ((2, 6, 10, 14) if LEVADA != 2 else (2, 4, 6, 10, 12, 14)):
            addsan(sanfona([c - 12 + (12 if c - 12 < 50 else 0) for c in ch[:3]], S16 * 1.3, 0.30 if not pausa else 0.2), t0 + p * S16 + suingue)
    # ---- triângulo: toda semicolcheia, aberto no contratempo
    for p in range(16):
        ab = p % 4 == 2
        add(triangulo(ab), t0 + p * S16 + (suingue if p % 2 else 0), (1.0 if ab else 0.55 if p % 4 == 0 else 0.4) * (0.7 if intro else 1), 0.35)
    if intro and bar == 0: continue
    # ---- zabumba + baixo
    if LEVADA == 0:   graves, agudas = (0, 3, 6, 8, 11, 14), (4, 12, 15)          # baião (3-3-2)
    elif LEVADA == 1: graves, agudas = (0, 6, 8, 14), (3, 4, 11, 12)               # xote
    else:             graves, agudas = (0, 4, 8, 12), (2, 3, 6, 10, 11, 14)        # arrasta-pé
    if not pausa:
        for p in graves: add(zab_grave(1.0 if p % 8 == 0 else 0.75), t0 + p * S16, 0.36)
    for p in agudas: add(zab_aguda(), t0 + p * S16 + suingue * (p % 2), 0.5 if not pausa else 0.35, -0.2)
    if not pausa and not intro:
        raiz = ch[0] - 24 + (12 if ch[0] - 24 < 36 else 0)
        for p, m, d in ((0, raiz, 3), (3, raiz, 3), (6, raiz + 7, 2), (8, raiz, 3), (11, raiz, 3), (14, raiz + 7, 2)):
            add(baixo(mtof(m), d * S16 * 0.95), t0 + p * S16, 0.26)

# ---- virada de zabumba antes da entrada e antes da volta, e final
for tv in (2 * BAR, 12 * BAR):
    for k, p in enumerate((-4, -3, -2, -1)):
        add(zab_grave(0.6 + 0.12 * k), tv + p * S16, 0.36); add(zab_aguda(), tv + p * S16, 0.5, -0.2)
END = NBARS * BAR
add(zab_grave(1.2), END, 0.5); add(triangulo(True), END, 1.6, 0.3)
addsan(sanfona(acorde(0)[:3] + [TOM + 12], TAIL * 0.6, 0.6) * np.exp(-t_(idx(TAIL * 0.6)) * 1.4), END)

san_st = san + reverb(san)
L += san_st * 2.4; R += np.concatenate([np.zeros(idx(0.009)), san_st[:-idx(0.009)]]) * 2.4
mix = np.stack([L, R], 1) * np.minimum(1, t_(N) / 0.3)[:, None]
mix = hp(mix.T, 30).T
mix /= np.max(np.abs(mix))
mix = np.tanh(mix * 1.6) / np.tanh(1.6) * 0.93
wavfile.write(sys.argv[1], SR, (mix * 32767).astype(np.int16))
print("dur", DUR, "drop", 2 * BAR, "bar", BAR, "forro levada", LEVADA)
