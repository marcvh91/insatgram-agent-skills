"""Reel «Aquesta sabata» — muntatge dinàmic. Marc Vall / @marcvallfisio."""
import cv2, numpy as np, subprocess, json, math, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
LIME = (63, 255, 212)  # BGR de #D4FF3F
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'

# ---------- segments: (clip, in, out, zoom spec, transition into NEXT) ----------
# zoom spec: (s0, s1, cx, cy) scale from s0 to s1 across the segment, centre in [0..1]
SEG = [
 dict(c='4683', a=0.15, b=2.18, z=(1.00, 1.04, .5, .35), shake=(0.24, 0.50), tr='cut'),
 dict(c='4683', a=2.58, b=3.95, z=(1.38, 1.42, .5, .30), tr='zoom'),
 dict(c='4684', a=0.80, b=1.95, z='ankle', tr='whipL'),
 dict(c='4687', a=0.95, b=2.72, z=(1.00, 1.03, .5, .32), tr='cut'),
 dict(c='4687', a=2.90, b=5.10, z=(1.14, 1.17, .5, .28), tr='cut'),
 dict(c='4687', a=5.10, b=7.58, z=(1.00, 1.04, .5, .32), tr='whipL'),
 dict(c='4688', a=0.55, b=3.90, z=(1.00, 1.06, .5, .40), tr='cut'),
 dict(c='4688', a=4.36, b=6.70, z=(1.12, 1.15, .5, .30), tr='zoom'),
 dict(c='4689', a=0.58, b=3.28, z=(1.00, 1.04, .55, .45), tr='cut'),
 dict(c='4689', a=3.45, b=4.50, z=(1.22, 1.25, .58, .35), tr='cut'),
 dict(c='4691', a=1.02, b=3.35, z=(1.00, 1.02, .5, .40), tr='whipD'),
 dict(c='4697', a=0.95, b=2.45, z=(1.00, 1.06, .5, .6), tr='whipL'),
 dict(c='4699', a=1.35, b=4.62, z=(1.00, 1.03, .5, .32), tr='cut'),
 dict(c='4699', a=4.98, b=6.80, z=(1.15, 1.18, .5, .28), tr='cut'),
 dict(c='4699', a=7.05, b=7.82, z=(1.00, 1.02, .5, .32), tr='cut'),
 dict(c='4699', a=8.05, b=9.00, z=(1.15, 1.17, .5, .28), tr='whipL'),
 dict(c='4701', a=0.45, b=3.62, z=(1.00, 1.10, .5, .62), tr='zoom'),
 dict(c='4703', a=0.85, b=1.70, z=(1.00, 1.02, .5, .32), tr='cut'),
 dict(c='4703', a=2.02, b=4.02, z=(1.15, 1.18, .5, .28), tr='cut'),
 dict(c='4703', a=4.45, b=5.27, z=(1.00, 1.02, .5, .32), tr='cut'),
 dict(c='4703', a=5.38, b=5.85, z=(1.15, 1.17, .5, .28), tr='whipR'),
 dict(c='4705', a=0.42, b=2.78, z=(1.00, 1.12, .5, .45), tr='end'),
]
for s in SEG:
    s['fa'] = int(round(s['a'] * FPS)); s['fb'] = int(round(s['b'] * FPS)); s['n'] = s['fb'] - s['fa']
t0 = 0
for s in SEG:
    s['o'] = t0; t0 += s['n']
TOTAL = t0

def seg_range(i, j=None):
    j = i if j is None else j
    return SEG[i]['o'], SEG[j]['o'] + SEG[j]['n']

# ---------- titles ----------
def font(size, w='ExtraBold'):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_name(w); return f

def text_card(lines, size=92, maxw=960):
    """lines: list of list of (text, color). Returns BGRA numpy."""
    f = font(size)
    stroke = max(6, size // 9)
    rows = []
    for ln in lines:
        wsum = sum(f.getbbox(t, stroke_width=stroke)[2] - f.getbbox(t, stroke_width=stroke)[0] for t, _ in ln)
        rows.append(wsum)
    wmax = max(rows) + 2 * stroke + 20
    lh = int(size * 1.12)
    img = Image.new('RGBA', (wmax, lh * len(lines) + 2 * stroke + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for r, ln in enumerate(lines):
        x = (wmax - rows[r]) // 2; y = 10 + r * lh
        for t, col in ln:
            d.text((x, y), t, font=f, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            bb = f.getbbox(t, stroke_width=stroke); x += bb[2] - bb[0]
    a = np.array(img)
    if a.shape[1] > maxw:
        k = maxw / a.shape[1]; a = cv2.resize(a, (maxw, int(a.shape[0] * k)), interpolation=cv2.INTER_AREA)
    return cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA)

def badge_card(num, label, size=112):
    """Lime circle with number + white label."""
    f = font(size); fn = font(int(size * 1.15), 'Black')
    stroke = max(6, size // 9)
    bb = f.getbbox(label, stroke_width=stroke); lw = bb[2] - bb[0]
    R = int(size * 0.85)
    wtot = 2 * R + 24 + lw + 2 * stroke
    img = Image.new('RGBA', (wtot + 20, max(2 * R, size + 2 * stroke) + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cy = img.height // 2
    d.ellipse((10, cy - R, 10 + 2 * R, cy + R), fill=(212, 255, 63, 255), outline=(0, 0, 0, 255), width=6)
    nb = fn.getbbox(num); d.text((10 + R - (nb[2] + nb[0]) / 2, cy - (nb[3] + nb[1]) / 2), num, font=fn, fill=(11, 15, 18, 255))
    d.text((10 + 2 * R + 24, cy - (bb[3] + bb[1]) / 2), label, font=f, fill=(255, 255, 255, 255), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGBA2BGRA)

def pill_card(lines, size=50):
    f = font(size, 'Bold'); bbs = [f.getbbox(t) for t in lines]
    lh = int(size * 1.25)
    pw = max(b[2] - b[0] for b in bbs) + 80; ph = lh * len(lines) + int(size * 0.9)
    img = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=int(size * 0.9), fill=(212, 255, 63, 255))
    y = int(size * 0.45)
    for t, b in zip(lines, bbs):
        d.text(((pw - (b[2] + b[0])) / 2, y - b[1] + (lh - (b[3] - b[1])) / 2), t, font=f, fill=(11, 15, 18, 255)); y += lh
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGBA2BGRA)

WHITE = (255, 255, 255, 255); LIMEc = (212, 255, 63, 255)
TITLES = []  # (start_frame, end_frame, card, cx, cy, anim)
def T(i, j, card, cy=0.62, cx=0.5, pop=True):
    a, b = seg_range(i, j); TITLES.append((a, b, card, cx, cy, pop))

T(0, 1, text_card([[('AQUESTA', WHITE)], [('SABATA…', LIMEc)]], 120), cy=0.60, pop=False)
T(2, 2, text_card([[('…O FER-TE', WHITE)], [('MAL', LIMEc)]], 120), cy=0.30)
T(4, 5, text_card([[('TOT EL DIA,', WHITE)], [('DES DEL ', WHITE), ('1r DIA?', LIMEc)]], 96), cy=0.64)
T(6, 7, text_card([[('MOLT MÉS', WHITE)], [('EXIGENT', LIMEc)]], 104), cy=0.66)
T(8, 9, text_card([[('MOLÈSTIES AL PEU', WHITE)], [('O A L\'AQUIL·LES', LIMEc)]], 84), cy=0.18)
T(10, 10, text_card([[('COM', WHITE)], [('COMENÇAR', LIMEc)]], 124), cy=0.66)
T(11, 11, badge_card('1', 'PER CASA'), cy=0.36)
T(12, 15, badge_card('2', 'A POC A POC'), cy=0.66)
T(16, 16, badge_card('3', 'FORÇA'), cy=0.26)
T(17, 20, text_card([[('NO SÓN PER', WHITE)], [('A TOTHOM', LIMEc)]], 104), cy=0.66)
T(21, 21, text_card([[('AQUESTA', WHITE)], [('SABATA…', LIMEc)]], 120), cy=0.62)
CTA = pill_card(['Envia-ho a qui', 'se les acaba de comprar'], 56)
cta_a, cta_b = seg_range(21)

def blend(dst, card, cx, cy, scale=1.0, alpha=1.0):
    if scale != 1.0:
        card = cv2.resize(card, (max(1, int(card.shape[1] * scale)), max(1, int(card.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    h, w = card.shape[:2]
    x0 = int(cx * W - w / 2); y0 = int(cy * H - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    c = card[ya - y0:yb - y0, xa - x0:xb - x0]
    a = (c[:, :, 3:4].astype(np.float32) / 255.0) * alpha
    roi = dst[ya:yb, xa:xb].astype(np.float32)
    dst[ya:yb, xa:xb] = (roi * (1 - a) + c[:, :, :3].astype(np.float32) * a).astype(np.uint8)

def pop_scale(k):
    # k frames since start: overshoot pop over 6 frames
    if k >= 6: return 1.0
    x = k / 6.0
    return 0.6 + 0.4 * (1 - (1 - x) ** 3) + 0.12 * math.sin(math.pi * x)

# ---------- grade ----------
lut = np.clip(((np.arange(256) / 255.0 - 0.5) * 1.07 + 0.5) * 255 + 2, 0, 255).astype(np.uint8)

# ---------- geometry ----------
def zoom(frame, s, cx, cy, dx=0, dy=0):
    if s == 1.0 and dx == 0 and dy == 0: return frame
    M = np.float32([[s, 0, (1 - s) * cx * W + dx], [0, s, (1 - s) * cy * H + dy]])
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

ANK = (0.60, 0.90)  # ankle in 4684
def ankle_zoom(k, n):
    # 0..0.45s wide, then push to ankle
    t = k / FPS
    if t < 0.40: return 1.0, 0.5, 0.5, 0, 0
    x = min(1.0, (t - 0.40) / 0.22); e = 1 - (1 - x) ** 3
    s = 1.0 + 0.55 * e
    # keep ankle moving towards y=0.62
    tx = (0.5 - ANK[0]) * W * e * 0.6; ty = (0.64 - ANK[1]) * H * e
    return s, ANK[0], ANK[1], tx, ty

# ---------- transitions on boundaries ----------
K = 4  # frames each side
def ease(x): return x * x * (3 - 2 * x)

def apply_tr(frame, kind, side, k):
    """side='out' (tail of A, k=1..K, K=last) or 'in' (head of B, k=0..K-1)."""
    if kind in ('cut', 'end'): return frame
    p = (k / K) if side == 'out' else (1 - k / K)   # 0 -> no effect, 1 -> max
    p = ease(min(1, max(0, p)))
    if kind.startswith('whip'):
        d = {'whipL': (-1, 0), 'whipR': (1, 0), 'whipU': (0, -1), 'whipD': (0, 1)}[kind]
        sign = 1 if side == 'out' else -1
        dx = d[0] * p * W * 0.22 * sign; dy = d[1] * p * H * 0.20 * sign
        f = zoom(frame, 1.0 + 0.05 * p, .5, .5, dx, dy)
        L = int(1 + p * 170)
        ker = (L, 1) if d[0] else (1, L)
        return cv2.blur(f, ker)
    if kind == 'zoom':
        s = 1 + 0.45 * p if side == 'out' else 1 + 0.35 * p
        f = zoom(frame, s, .5, .45)
        r = int(p * 25) * 2 + 1
        if r > 1:
            small = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            small = cv2.GaussianBlur(small, (0, 0), p * 6)
            bl = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
            f = cv2.addWeighted(f, 1 - 0.7 * p, bl, 0.7 * p, 0)
        return f
    return frame

def read_seg(s):
    cap = cv2.VideoCapture(f'px/{s["c"]}.mp4')
    cap.set(cv2.CAP_PROP_POS_FRAMES, s['fa'])
    out = []
    for _ in range(s['n']):
        ok, fr = cap.read()
        if not ok: fr = out[-1].copy()
        out.append(fr)
    cap.release(); return out

def render(outpath, only=None):
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', outpath], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
    for i, s in enumerate(SEG):
        frames = read_seg(s)
        prev_tr = SEG[i - 1]['tr'] if i > 0 else 'cut'
        for k, fr in enumerate(frames):
            gf = s['o'] + k
            if only and not (only[0] <= gf < only[1]): continue
            f = cv2.LUT(fr, lut)
            if s['z'] == 'ankle':
                sc, cx, cy, tx, ty = ankle_zoom(k, s['n']); f = zoom(f, sc, cx, cy, tx, ty)
            else:
                s0, s1, cx, cy = s['z']; sc = s0 + (s1 - s0) * k / max(1, s['n'] - 1); f = zoom(f, sc, cx, cy)
            if 'shake' in s:
                t = s['a'] + k / FPS
                if s['shake'][0] <= t <= s['shake'][1]:
                    amp = 22 * (1 - (t - s['shake'][0]) / (s['shake'][1] - s['shake'][0]))
                    f = zoom(f, 1.06, .5, .4, rng.uniform(-amp, amp), rng.uniform(-amp, amp))
            # transitions
            if k >= s['n'] - K: f = apply_tr(f, s['tr'], 'out', k - (s['n'] - K) + 1)
            if k < K: f = apply_tr(f, prev_tr, 'in', k)
            # ring on ankle in seg 2
            if s['z'] == 'ankle' and k / FPS > 0.62:
                ph = (k / FPS - 0.62) * 3.2
                r = int(100 + 16 * math.sin(ph * 2 * math.pi))
                sc, cx, cy, tx, ty = ankle_zoom(k, s['n'])
                px = int(sc * ANK[0] * W + (1 - sc) * cx * W + tx); py = int(sc * ANK[1] * H + (1 - sc) * cy * H + ty)
                ov = f.copy(); cv2.circle(ov, (px, py - 40), r + 6, (0, 0, 0), 22, cv2.LINE_AA); cv2.circle(ov, (px, py - 40), r, LIME, 14, cv2.LINE_AA)
                f = cv2.addWeighted(ov, 0.92, f, 0.08, 0)
            # titles
            for (a, b, card, cx, cy, pop) in TITLES:
                if a <= gf < b:
                    sc = pop_scale(gf - a) if pop else 1.0
                    blend(f, card, cx, cy, sc)
            if cta_a + 8 <= gf < cta_b:
                kk = gf - cta_a - 8
                blend(f, CTA, 0.5, 0.13 + 0.015 * max(0, 1 - kk / 6), 1.0, min(1, kk / 5))
            enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait()

if __name__ == '__main__':
    json.dump([dict(c=s['c'], a=s['a'], b=s['b'], o=s['o'], n=s['n'], tr=s['tr']) for s in SEG], open('edl.json', 'w'))
    print('TOTAL', TOTAL / FPS, 's')
    if len(sys.argv) > 1 and sys.argv[1] == 'edl': sys.exit()
    render(sys.argv[1] if len(sys.argv) > 1 else 'video.mp4')
