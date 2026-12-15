"""galveston-shrimp-boats: Galveston Shrimp Boats, in the Texas series.

The picture. Sunrise on calm Gulf water. A wooden shrimp boat comes home with her nets up, seen broadside and a little
from ahead: a high raked bow, a low working deck, a small white wheelhouse well forward, a raked mast, and two long
outrigger booms held up in a wide V. A brown net hangs straight down from the tip of each: an open curtain the sky shows
through, bunched at its tail over a float or a wooden trawl board. The sun stands half risen on the horizon astern.
Laughing gulls (black hoods, pale grey wings with dark tips) trail behind her in a loose cloud, and a bottlenose dolphin
leaps at her bow. Ahead lies the low island shore and a second, small shrimp boat already home.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses.
The dolphin drops back into the water and its rings spread; the boat runs on alone for a while, a low swell climbing her
side and falling again, her nets swaying and the gulls working their wings; then the dolphin's back and fin show beside
the bow, go under, and it leaps again. Frame 0 is the top of the leap.

How it is drawn. The boat is laid out by hand for each version (`PLAN`) and painted once for each sway of the nets. Her
hull never moves; the waterline, wake and reflection rise and fall a row along her whole length. The water is one ramp,
from the sky's gold near the horizon to blue-violet near us: still ripples whose light swells and fades, the sun's path,
the boat's broken reflection and a wake of dashes that slide astern. Gulls and the dolphin are hand-drawn poses.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'galveston-shrimp-boats'
FRAMES, SPEED = 48, 200
META = {"title": "Galveston Shrimp Boats", "category": "nature",
        "description": "A shrimp boat heads home to Galveston at sunrise with its nets up, laughing gulls in a cloud "
                       "behind and a dolphin leaping at the bow. #texas #galveston #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

pk.register_ramps({
    # from the series' opener
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    # this harbour's own: the Gulf at sunrise, indigo through lilac and rose to gold
    'tx_galveston_water': pk.make_ramp(['#141C4E', '#22347E', '#3C52A4', '#6E66B0', '#B0749E', '#E8927E', '#FFC27C',
                                        '#FFEBB4']),
    # white boat paint at sunrise: violet shade, rose half-shade, peach to cream
    'tx_galveston_paint': pk.make_ramp(['#3A3270', '#6A5490', '#A47CA2', '#D8A09E', '#F8CDA4', '#FFEAC4', '#FFF8E4']),
    # trawl net, brown to grey-mauve
    'tx_galveston_net': pk.make_ramp(['#2A1A2C', '#4C3038', '#74504C', '#94747A', '#B6A0AC', '#DCCCCC']),
})


# ---- helpers shared with the series

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    return np.round(np.asarray(step, float) * per) / per


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    h = xs[i + 1] - xs[i]
    t = np.clip((x - xs[i]) / h, 0, 1)
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


def dot(im, x, y, c, a=1.0):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


# ---- the picture's plan, for the art version and the face

# the dolphin, for the art version and the face: climbing, at the top of its leap and going in. Dark back, grey flank,
# pale belly, fin leaning back, forked tail, short beak.
DIVE = {
    'up': ['...........GG',
           '.........DGG.',
           '....D..DDDW..',
           '....DDDDDGW..',
           '...DDDDDGW...',
           '..DDDDGGWW...',
           '..DDDGGWW....',
           '.DDDGWW......',
           '.DD..........',
           'DDD..........',
           '.D...........'],
    'top': ['...DD...........',
            '....DDDDDD......',
            '..DDDDDDDDDD....',
            '.DDDGGGGGDDDD...',
            'DDGGWWWWWGGDDDD.',
            'DD...WWWWWW..GDD',
            'D...............'],
    'down': ['.D...........',
             'DD...D.......',
             '.DDDDDD......',
             '..DDDDDDD....',
             '...GDDDDDD...',
             '...WGDDDDDD..',
             '....WWGDDDDD.',
             '......WWGDDD.',
             '........WWGDD',
             '..........WGG',
             '............G'],
}
SMALL = {
    'up': ['.........G',
           '...D..DDG.',
           '...DDDDGW.',
           '..DDDDGW..',
           '..DDGGW...',
           '.DDGWW....',
           '.DD.......',
           'DD........'],
    'top': ['...DD........',
            '....DDDDD....',
            '..DDDDDDDDD..',
            '.DDGGGGGDDDD.',
            'DDGWWWWWWG.GD',
            'D............'],
    'down': ['D.........',
             'DD.D......',
             '.DDDDD....',
             '..GDDDDD..',
             '..WGDDDD..',
             '...WWGDDD.',
             '.....WWGDG',
             '.........G'],
}

PLAN = {
    True: dict(
        sky=[(0, 0.7), (8, 1.9), (15, 3.6), (21, 5.2), (27, 7.0), (33, 8.6), (38, 9.4)],
        horizon=37, sun=(6, 36, 5.0),
        stern=16, bow=55, stem=49, water=51,
        sheer=[(16, 43), (26, 44), (36, 43), (46, 40.6), (55, 36)],
        house=(37, 47, 29, 32, 35), pivot=(31, 42), mast=(29.4, 14), tips=((13, 5), (53, 4)),
        nets=((6, 36, 'float'), (6, 25, 'board')), shore=43, far=(59, 37),
        clouds=[(58, 76, 13, 2, 3), (-8, 8, 4, 2, 8)],
        gulls=[('big', 5, 9, 0), ('far', 5, 17, 9), ('mid', 4, 25, 5), ('big', 7, 46, 9), ('mid', 24, 9, 3),
               ('far', 36, 6, 7)],
        lifts=True, leap=(55, 61, DIVE)),
    False: dict(
        sky=[(0, 0.5), (12, 1.8), (24, 3.4), (28, 5.0), (33, 7.0), (39, 8.7), (43, 9.4)],
        horizon=42, sun=(5, 41, 4.2),
        stern=17, bow=51, stem=46, water=54,
        sheer=[(17, 48.0), (25, 48.4), (34, 47.6), (42, 45.4), (51, 41.6)],
        house=(35, 44, 37, 39, 42), pivot=(30, 47), mast=(29, 31), tips=((13, 29), (49, 29)),
        nets=((5, 42, 'float'), (6, 38, 'float')), shore=47, far=(59, 42),
        clouds=[],
        gulls=[('mid', 5, 12, 5), ('far', 3, 25, 11), ('far', 22, 33, 7), ('mid', 4, 34, 0), ('big', 7, 49, 9)],
        lifts=False, leap=(55, 62, SMALL)),
}


def sky(P):
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x_sun, y_sun, r = P['sun']
    near = np.hypot((XX - x_sun) / 1.5, YY - y_sun)
    s = s + 1.3 * np.exp(-(near / 9.0) ** 2) * ease((YY - 26) / 4)
    im[:] = colours('tx_sky', whole(s, 4))
    for x0, x1, row, deep, seed in P['clouds']:
        for x in range(max(0, x0), min(N, x1 + 1)):
            u = (x - x0) / (x1 - x0)
            h = deep * math.sin(math.pi * u) ** 0.6 * (0.6 + 0.8 * float(vn(x, 0, 5.0, seed)))
            for yy in range(row - int(round(h)) + 1, row + 1):
                if h > 0.5:
                    b = float(np.interp(yy, [a for a, _ in P['sky']], [v for _, v in P['sky']]))
                    im[yy, x] = arr(ramp('tx_sky', whole(b + (2.4 if yy == row else 1.2), 2)))
    disc = np.hypot(XX - x_sun, YY - y_sun)
    im[(disc < r + 1.3) & (YY < P['horizon'])] = arr('#FFE9A8')
    im[(disc < r) & (YY < P['horizon'])] = arr('#FFF9DE')
    return im


# ---- the far shore, ahead of the boat

FAR = ['r.....r....',
       'r.....r....',
       '.r...r.....',
       '.r...rhhh..',
       '..r.r.hgh..',
       'kkkkkkkkkkk',
       '.kkkkkkkkk.']


def shore(im, P):
    h, x0 = P['horizon'], P['shore']
    for x in range(x0, N):
        tall = 1 + (x > x0 + 4) + (float(vn(x, 0, 3.0, 4)) > 0.55) * (x > x0 + 6)
        for y in range(h - tall, h):
            im[y, x] = arr(ramp('tx_haze', 5.2 if y == h - tall else 4.4))
    fx, fy = P['far']
    tone = {'r': 1.4, 'g': 7.0, 'h': 2.4, 'k': 0.4}
    for j, row in enumerate(FAR):
        for i, ch in enumerate(row):
            if ch in tone:
                dot(im, fx - 5 + i, fy - 6 + j, ramp('tx_haze', tone[ch]))


# ---- the shrimp boat

def put(C, x, y, c, a=1.0):
    """Lay a colour on the boat's own layer (colour and cover per pixel)."""
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        col, cov = C
        k = cov[y, x] + a * (1 - cov[y, x])
        col[y, x] = (arr(c) * a + col[y, x] * cov[y, x] * (1 - a)) / max(k, 1e-6)
        cov[y, x] = k


def spar(C, x0, y0, x1, y1, w0, w1, tone):
    """A spar from its foot to its tip, lit along its left edge. tone(row): its step of paint."""
    n = int(max(abs(x1 - x0), abs(y1 - y0)))
    for i in range(n + 1):
        u = i / n
        x, y, w = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, int(round(w0 + (w1 - w0) * u))
        for j in range(w):
            put(C, math.floor(x + 0.5) + j, y, tone(y, j))


def net(C, tip, shape, sway, sky_at):
    """One trawl net hung straight down from its boom's tip: gathered there, an open curtain of threads with the sky
    showing through its weave, and a bunched tail above the deck with a float or a wooden trawl board."""
    (x0, y0), (wide, foot, end) = tip, shape
    x0 = int(x0)
    tall = foot - y0
    for y in range(y0 + 1, foot + 1):
        v = (y - y0) / tall
        left = foot - y                                              # an even curtain, gathered only at its two ends
        w = min(wide, 2 * (y - y0)) if left > 2 else min(wide, left + 2)
        lo = x0 - (w - 1) // 2 + int(round(sway * 1.3 * ease(v / 0.9)))
        s = float(np.interp(sky_at(y), [3.2, 4.4], [6.6, 2.2]))      # light threads on violet, dark ones on gold
        for i in range(w):
            x = lo + i
            fold = i in (0, 2, w - 1) if w == wide else i in (0, w - 1)  # uneven folds, with a thin slanting mesh between
            a = 0.70 if fold else 0.46 if (x + y) % 3 == 0 else 0.20
            put(C, x, y, ramp('tx_galveston_net', s + (0.8 if i == 0 else -0.5 if i == w - 1 else 0)), a)
    x = x0 + int(round(sway * 1.2))
    if end == 'float':
        for dx, dy, c in ((-1, 1, '#FFB060'), (0, 1, '#F07838'), (-1, 2, '#E86830'), (0, 2, '#B84430')):
            put(C, x + dx, foot + dy, c)
    else:
        for dy in range(1, 4):
            for dx in range(-1, 1):
                put(C, x + dx, foot + dy, ramp('tx_wood', 5.4 - dy * 0.6 if dx < 0 else 2.6))


def boat(P, sway):
    """The whole boat on a clear layer, back to front: (colour, cover)."""
    C = (np.zeros((N, N, 3)), np.zeros((N, N)))
    px, py = P['pivot']
    dark = P['sky']

    def spar_tone(y, j):
        s = float(np.interp(y, [r for r, _ in dark], [v for _, v in dark]))
        return ramp('tx_galveston_paint', 8.4 if s < 4.6 else 7.4) if j == 0 and s < 6.4 else ramp('tx_wood', 1.4)
    left, right = P['tips']
    for tip in (right, left) if P['lifts'] else ():                   # thin topping lifts, masthead to boom
        mx, my = P['mast']
        n = int(abs(tip[0] - mx))
        for i in range(2, n):
            u = i / n
            put(C, mx + (tip[0] - mx) * u * 0.93, my + (tip[1] + 3 - my) * u + 1.6 * math.sin(math.pi * u),
                ramp('tx_haze', 4.2), 0.55)
    spar(C, px + 1, py, *right, 2, 1, spar_tone)
    spar(C, px, py, *P['mast'], 2, 2, spar_tone)
    spar(C, px - 1, py, *left, 2, 1, spar_tone)
    for tip, shape in zip(P['tips'], P['nets']):
        net(C, tip, shape, sway, lambda y: float(np.interp(y, [a for a, _ in dark], [v for _, v in dark])))
    # wheelhouse: side and front, one band of glass, a roof that juts forward
    x0, x1, top, glass, sill = P['house']
    for y in range(top, int(P['sheer'][3][1]) + 4):
        for x in range(x0, x1 + 1):
            s = 8.6 - 2.2 * (x - x0) / (x1 - x0) - (1.8 if x == x1 else 0) - 0.5 * (y > sill)
            if y == top:
                put(C, x - 1, y, ramp('tx_galveston_paint', 9.6))
                put(C, x + 1, y, ramp('tx_galveston_paint', 8.4))
                continue
            if y == top + 1:
                s -= 3.0
            if glass - 1 <= y < sill - (0 if x1 - x0 > 9 else 0) and x0 + 3 < x < x1 + 1:
                put(C, x, y, '#FFB868' if x - x0 == 5 and y < sill - 1 else '#24305C' if x < x1 else '#3C4880')
            else:
                put(C, x, y, ramp('tx_galveston_paint', float(whole(s))))
    for y in range(glass, int(P['sheer'][2][1]) + 2):                 # the door, aft
        put(C, x0 + 1, y, '#5A3A5C')
    # the hull
    for x in range(P['stern'], P['bow'] + 1):
        rail = int(round(float(curve(P['sheer'], x))))
        for y in range(rail, P['water'] + 1):
            u = (y - rail) / max(1, P['water'] - rail)
            stem = P['bow'] - (P['bow'] - P['stem']) * ((y - P['sheer'][-1][1]) / (P['water'] - P['sheer'][-1][1])) ** 0.8
            aft = P['stern'] + (1 if y > rail + 4 else 0)
            if x > stem + 0.3 or x < aft:
                continue
            t = (x - P['stern']) / (P['bow'] - P['stern'])
            if y == rail:
                c = ramp('tx_galveston_paint', 9.4 - 1.4 * t)
            elif y == rail + 1:
                c = '#1E6E78' if t < 0.6 else '#1A5A70'
            elif y == rail + 2 and t < 0.55:
                c = '#174A62'
            elif y >= P['water'] - 1:
                c = '#A8344A' if y < P['water'] else '#2A1A44'
            else:
                s = 8.6 - 2.0 * t - 1.6 * u - (1.8 if x > stem - 1.2 else 0)
                c = ramp('tx_galveston_paint', float(whole(s)))
            put(C, x, y, c)
    return C


def swell(p):
    """1 while a low swell stands a row up the still hull at pose p, else 0: twice a loop."""
    return int(6 <= p < 13 or 20 <= p < 27)


SWAY = [0] * 7 + [1] * 7 + [0] * 5 + [-1] * 7 + [0] * 6               # by pose


# ---- the water

def water_step(P, p):
    """The Gulf's ramp step per pixel: the sky's gold far off, blue-violet near us, the sun's path, still ripples whose
    light swells and fades."""
    h = P['horizon']
    d = np.clip((YY - h) / (63 - h), 0, 1)
    s = 7.6 - 5.6 * ease(d ** 0.62) + 0.9 * np.exp(-(XX / 22.0) ** 2)
    long = 5.0 + 9.0 * d
    r = vn(XX / long * 4, YY * 1.0 + 31, 1.0, 3) * 0.6 + vn(XX / long * 2 + 9, YY * 0.5, 1.0, 8) * 0.4
    swell = np.cos(2 * np.pi * (p / BEATS + 0.018 * XX + 0.16 * YY))
    s = s + 3.0 * (r - 0.5) + 0.38 * swell * (r > 0.44)
    half = 2.5 + 8.0 * d
    off = np.abs(XX - P['sun'][0] - 1.2 * d * 4) / half
    bars = vn(XX / (2.6 + 3 * d), YY * 1.0, 1.0, 21)
    x0, y0, rows = P['leap']                                       # calmer, paler water behind the dolphin
    s = s + 1.9 * np.exp(-((XX - x0) / len(rows['top'][0])) ** 2 - ((YY - y0 + 5) / 6.5) ** 2)
    path = (off < 0.7 + 0.8 * bars) & (bars > 0.30 + 0.28 * d) & (YY >= h)
    s = np.where(path, np.maximum(s, 9.2 - 2.2 * d - 1.2 * off + 0.35 * swell), s)
    return s


def wake(P, p):
    """Foam at the bow and dashes that slide astern: {(x, row): strength}."""
    out = {}
    w, stern, stem = P['water'], P['stern'], P['stem']
    dashes = (0, 1, 2, 3, 4, 8, 9, 10, 13)                            # uneven, so they never read as a row of keys
    for x in range(0, stem + 1):                                      # along the hull and behind it
        back = max(0, stern - x)
        for line, (slope, phase) in enumerate(((0.10, 0), (0.30, 3))):
            y = w + 1 + int(round(slope * back + 0.06 * (stem - x) * line + line))
            on = (x + p // 2 + phase + 5 * line) % 16 in dashes
            if on and y < N:
                far = (stem - x) / (stem + 6)
                out[x, y] = max(out.get((x, y), 0), (0.9 if line == 0 else 0.45) * (1 - far) ** (0.9 if line else 1.2))
    grow = (p // 4) % 2                                               # the bow wave, curling off the stem
    for x, y, a in ((1, -1, 1), (2, 0, 1), (0, 0, 1), (1, 0, 1), (3, 1, .9), (2, 1, 1),
                    (-1, 1, .9), (-2, 1, .9), (-3, 1, .8), (-4, 1, .7), (0, 1, .7), (1, 1, .6)):
        out[stem + x, w + y] = a
    if grow:
        out[stem + 4, w + 1], out[stem + 3, w], out[stem + 2, w - 1] = 0.6, 0.8, 0.7
    return out


# ---- gulls

# a gull's letters on a dark sky and on a bright one: pale grey wings with dark tips, white body, black hood, red bill
GULL = {False: {'g': '#B4B6D6', 'd': '#100C34', 'w': '#FFF6E8', 'k': '#0E0A2C', 'b': '#E8504A', 'f': '#A8A6D0'},
        True: {'g': '#8486AE', 'd': '#2A2248', 'w': '#FFF8EC', 'k': '#1C1430', 'b': '#C83C40', 'f': '#5A4E84'}}
# Wings seen a little from ahead, near wing (left) longer than the far one: raised, level in a shallow M, pressed down.
GULLS = {
    'big': {'up': (['d........d.',
                    'gg......gg.',
                    '.gg....gg..',
                    '..gggwgg...',
                    '....wwwkb..',
                    '...ww......'], 4),
            'mid': (['..ggg..ggg.',
                     'dgg.gggg.gd',
                     '....wwwkb..',
                     '...ww......'], 2),
            'down': (['....wwwkb..',
                      '..gggwwgg..',
                      '.gg....gg..',
                      'gg......gd.',
                      'd..........'], 0)},
    'mid': {'up': (['d......d',
                    'gg....g.',
                    '.gg..gg.',
                    '..ggwg..',
                    '...wwk..',
                    '..w.....'], 4),
            'mid': (['.gg..gg.',
                     'd.ggwg.d',
                     '...wwk..',
                     '..w.....'], 2),
            'down': (['...wwk..',
                      '..gwgg..',
                      '.gg..gg.',
                      'd......d'], 0)},
    'far': {'up': (['f...f', '.f.f.', '..f..'], 2), 'mid': (['ff.ff', '..f..'], 1), 'down': (['.f.f.', 'f.f.f'], 0)},
}
BEAT = ['up', 'up', 'mid', 'mid', 'down', 'down', 'mid', 'mid'] + ['mid'] * 8


def gulls(im, P, p):
    """The cloud astern: each gull beats its wings twice, glides, and rides up and down a pixel on its own time."""
    for kind, x, y, lag in P['gulls']:
        q = (p + 2 * lag) % 32
        rows, mid = GULLS[kind][BEAT[q % 16]]
        dx = 1 if 6 <= q < 20 else 0
        dy = 1 if 10 <= q < 24 else 0
        behind = im[min(N - 1, y + dy), min(N - 1, x + dx)] @ (0.299, 0.587, 0.114)
        bright = bool(behind > (88 if kind == 'far' else 105))
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                qx, qy = x + dx + i - len(row) // 2, y + dy + j - mid
                if ch != '.' and 0 <= qx < N:
                    dot(im, qx, qy, GULL[bright][ch])


# ---- the dolphin

DOLPHIN = {'D': '#2C3464', 'G': '#8490C0', 'W': '#FFEBDD'}
# the leap by pose from its top: (drawing, columns on from the middle, rows its middle is below the top, how far its
# columns step up toward the head)
LEAP = {-3: ('up', -4, 5, 0), -2: ('up', -3, 2, 0), -1: ('top', -1, 0, 0.18), 0: ('top', 0, 0, 0),
        1: ('top', 1, 0, -0.18), 2: ('down', 2, 2, 0), 3: ('down', 3, 5, 0)}
ROLL = {15: 1, 16: 2, 17: 3, 18: 3, 19: 3, 20: 2, 21: 1}             # its back beside the bow: rows showing


def dolphin(im, P, p):
    """Pose 0 is the top of the leap; it enters, its rings spread, its back shows once beside the bow, and it leaps.
    The leaping body is one hand-drawn sprite whose columns step up or down with the slope of its path."""
    x0, surf, poses = P['leap']
    t = p if p < BEATS / 2 + 6 else p - BEATS
    rings = []
    if t in LEAP:
        pose, dx, dy, slope = LEAP[t]
        rows = poses[pose]
        wide = len(rows[0])
        top = surf - 1 - len(poses['top']) // 2 - 1 - len(rows) // 2
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                y = top + j + dy + int(round(-slope * (i - wide // 2)))
                if ch in DOLPHIN and y < surf:
                    dot(im, x0 - wide // 2 + i + dx, y, DOLPHIN[ch])
    if -4 <= t <= 1:
        rings.append((x0 - 5, 1.5 + 0.8 * (t + 4), 1 - (t + 4) / 7))
    if 3 <= t <= 10:
        rings.append((x0 + 4, 1.5 + 0.8 * (t - 3), 1 - (t - 3) / 9))
    show = ROLL.get(t, 0)
    if show:
        back = ['...dd.....', '...ddddd..', '.ddddddddd'][:show]
        for j, row in enumerate(back):
            for i, ch in enumerate(row):
                if ch == 'd':
                    dot(im, x0 - 5 + i, surf - show + j, DOLPHIN['D' if j < 2 else 'G'])
        rings.append((x0, 6, 0.5))
    for cx, r, a in rings:                                            # flat, soft rings: the near half only
        for x in range(int(cx - r), int(cx + r) + 1):
            off = abs(x - cx)
            y = surf + (0 if off > r - 2.2 else 1)
            if 0 <= x < N and y < N and (off > 1.5 or y == surf):
                im[y, x] = im[y, x] * (1 - 0.75 * a) + arr('#FAD0C4') * 0.75 * a


# ---- composing

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        shore(im, P)
        _STILL[art] = im, {s: boat(P, s) for s in (-1, 0, 1)}
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    ground, boats = still(art)
    im = ground.copy()
    h, w = P['horizon'], P['water']
    s = water_step(P, p)
    sea = YY >= h
    col, cov = boats[SWAY[p]][0], boats[SWAY[p]][1].copy()
    rise = swell(p)
    cov[w + 1 - rise:] = 0                                            # the hull never moves: the water climbs it
    # the boat's broken reflection: rows in pairs, shifted a pixel as the ripples pass
    im[sea] = colours('tx_galveston_water', whole(s, 2))[sea]
    for y in range(w + 1 - rise, N):
        src = w - int(round((y - w + rise) * 1.5))
        if src < h - 24:
            break
        shift = int(round(0.9 * math.sin(2 * math.pi * (y // 2 * 0.37 + p // 2 * 2 / BEATS))))
        for x in range(N):
            xs = x + shift
            if 0 <= xs < N and cov[src, xs] > 0.3:
                a = 0.52 * cov[src, xs] * (1 - 0.6 * (y - w) / 12) * (0.45 if _hash(x // 5, y, 5) > 0.72 else 1)
                if a > 0:
                    im[y, x] = im[y, x] * (1 - a) + (col[src, xs] * 0.62 + arr('#2A2C6C') * 0.38) * a
    for x in range(P['stern'] + 1, P['stem'] + 1):                    # the dark water under the hull
        im[w + 1 - rise, x] = im[w + 1 - rise, x] * 0.35 + arr('#1C1E52') * 0.65
    for (x, y), a in wake(P, p).items():
        dot(im, x, y - rise, '#FFE8D0', 0.8 * a)
    gulls(im, P, p)
    im = im * (1 - cov[..., None]) + col * cov[..., None]
    dolphin(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'harbour')


if __name__ == '__main__':
    skies = {'sunrise': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:28, 40]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
