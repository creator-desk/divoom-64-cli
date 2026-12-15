"""marfa-lights: Marfa Lights, in the Texas series.

The picture. Night has all but fallen on the wide grassland near Marfa, in far west Texas. Three soft lights hover low
over the plain, each a different size, height and colour: a large warm gold one, a smaller pale rose one and a little
cool blue-green one far off. Each has a bright heart, a wide soft halo and a faint pool of its own colour on the grass
below. Behind them runs a low jagged line of mountains with one last thin ember of sunset. An old plain pickup stands at
the right edge, and two people sit on its open tailgate with their backs to us, dark, with a lit edge. The sky is deep
blue-violet with uneven stars.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The lights hover. The gold one stretches and parts into two unlike
lights, which wander apart, one up, one down; a watcher's arm rises to point; the pair draw together and are one again.
Frame 0: the three lights, whole and still.

The face. Everything that changes stays below row 28 at x 10-54: the halos fade out before it. The art version comes
closer, with larger lights, and paints a faint Milky Way across the sky. The lights never stand in a level pair of one
size, which would read as eyes or headlights.

Text: the series' light pair on the deep upper sky. Ramps: tx_sky and tx_haze are the opener's
(bluebonnets_hill_country.py); tx_marfa_plain is the night grass, blue-violet through plum to gold where a light falls;
tx_marfa_gold, tx_marfa_rose and tx_marfa_cool are the lights, from the edge of the halo to the heart.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'marfa-lights'
FRAMES, SPEED = 48, 200
META = {"title": "Marfa Lights", "category": "nature",
        "description": "Mysterious lights hover, split and join again over the dark grassland near Marfa, while two "
                       "people watch from the tailgate of an old pickup. #texas #nightsky #pixelart"}
TEXT = ('#FFF6E0', '#FFD080')

pk.register_ramps({
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    'tx_marfa_plain': pk.make_ramp(['#12103A', '#1E1C56', '#322C74', '#54407E', '#8A5C74', '#C88E58', '#F8D688']),
    'tx_marfa_gold': pk.make_ramp(['#4A2E7C', '#84406E', '#C86A54', '#F6A648', '#FFD97C', '#FFF4C8', '#FFFDF0']),
    'tx_marfa_rose': pk.make_ramp(['#46308A', '#7C429A', '#C05E9E', '#F08EAE', '#FFC2CC', '#FFE8E6', '#FFFAF6']),
    'tx_marfa_cool': pk.make_ramp(['#24308A', '#23589E', '#2490AC', '#4CCABC', '#A0EED4', '#DCFFF0', '#F8FFFA']),
})


# ---- helpers, as the opener has them

def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the plan of each version

PLAN = {
    True: dict(
        sky=[(0, 0.5), (12, 1.3), (22, 2.4), (29, 3.6), (34, 4.6)], ember=(61, 30.4, 6.9),
        peaks=[(0, 30), (2, 28.6), (5, 30.6), (8, 29.8), (12, 27.4), (14, 29.6), (17, 30.4), (21, 32), (27, 30.8),
               (31, 32.4), (35, 31.6), (40, 29.4), (42, 30.4), (45, 28.8), (51, 26.6), (53, 28.8), (55, 29.6), (57, 31.6), (60, 32.4), (63, 31.4)],
        horizon=34, swells=[(39, 1.8, 0.10, 0.4), (46, 2.4, 0.075, 2.5), (55, 2.8, 0.06, 4.6)],
        gold=(21, 33, 5.2), rose=(42, 31.5, 3.3), cool=(7, 37.5, 2.3), pools=(46, 40.5, 43), truck=(29, 61)),
    False: dict(
        sky=[(0, 0.5), (12, 1.2), (24, 2.2), (33, 3.4), (40, 4.6)], ember=(61, 37.4, 6.9),
        peaks=[(0, 37), (2, 35.6), (5, 37.4), (9, 36.8), (12, 35), (14, 36.8), (18, 37.6), (22, 38.6), (28, 37.4),
               (32, 38.8), (36, 38), (41, 36.2), (43, 37.2), (45, 35.6), (51, 33.6), (53, 35.8), (55, 36.6), (57, 38.4), (60, 39), (63, 38.2)],
        horizon=40, swells=[(44, 1.6, 0.10, 0.4), (50, 2.2, 0.075, 2.5), (57, 2.6, 0.06, 4.6)],
        gold=(20, 40.5, 4.2), rose=(41.5, 38.5, 2.8), cool=(6, 44.5, 2.1), pools=(51, 45, 49), truck=(30, 62)),
}

# stars: (column, row, tone 0-3); unevenly spaced, none near the clock on the face
TONES = ['#6A66B4', '#9C98D6', '#D2CEF2', '#FFF6E4']


def stars(art):
    rnd = np.random.RandomState(21 if art else 14)
    P, out = PLAN[art], []
    for _ in range(900):
        x, y = rnd.randint(0, N), 1 + int(rnd.rand() * (P['horizon'] - 9))
        if not art and 12 <= x <= 52 and 3 <= y <= 26:
            continue
        near = 3.2 + 5.6 * float(vn(x, y, 11.0, 3))
        if art:
            near *= 1.15 - 0.55 * float(milky(np.array(float(x)), np.array(float(y))))
        if any((x - a) ** 2 + (y - b) ** 2 < near ** 2 for a, b, _ in out):
            continue
        if any((x - P[o][0]) ** 2 + (y - P[o][1]) ** 2 < (3.0 * P[o][2]) ** 2 for o in ('gold', 'rose', 'cool')):
            continue
        out.append((x, y, int(rnd.choice(4, p=[.36, .32, .2, .12]))))
    return out


def milky(x, y):
    """The Milky Way, 0..1: a broad faint band from edge to edge, high over the plain, in unlike soft clouds."""
    spine = 13.5 - 0.17 * x + 2.2 * np.sin(x * 0.07 + 0.6)
    d = np.abs(y - spine + 3.0 * (vn(x, y, 7.0, 31) - 0.5)) / (5.0 + 2.0 * vn(x, 0 * x, 13.0, 5))
    rift = 0.55 * np.exp(-((y - spine - 0.8) / 1.1) ** 2) * ease((vn(x, y, 8.0, 12) - 0.35) / 0.3)
    return ease(1.15 - d) * (0.55 + 0.45 * vn(x, y, 5.0, 9)) * (1 - rift)


# ---- the lights

def spread(p):
    """How far apart the gold pair is at pose p, 0 (one light) to 1."""
    return float(ease((p - 5) / 10.0) * (1 - ease((p - 18) / 10.0)))


def lights(p, art):
    """The lights at pose p: (ramp, x, y, radius, strength, pool's row). Never two of a size at one height."""
    P = PLAN[art]
    turn = 2 * np.pi * p / BEATS
    gx, gy, r = P['gold']
    u = spread(p)
    z = r / 4.8
    out = []
    joined = 1 - ease(u / 0.35)
    for dx, dy, part, drop in ((-6.5, -5.0, 0.80, 0), (7.5, 3.5 if art else 1.0, 0.60, 1)):
        rr = r * (part + (1 - part) * joined)
        out.append(('tx_marfa_gold', gx + dx * z * u, gy + dy * z * u, rr, 1.0, P['pools'][0] + drop * u))
    x, y, r2 = P['rose']
    out.append(('tx_marfa_rose', x, y + 0.8 * np.sin(turn), r2 * (1 + 0.06 * np.sin(turn)), 1.0, P['pools'][1]))
    x, y, r3 = P['cool']
    out.append(('tx_marfa_cool', x + 1.0 * np.sin(turn), y, r3 * (1 - 0.08 * np.sin(turn)), 1.0, P['pools'][2]))
    return out


def shine(d, r):
    """A light's strength at distance d: a bright heart with a soft edge, and a halo that fades to nothing."""
    heart = np.exp(-(d / (0.72 * r)) ** 2)
    halo = np.clip(1 - d / (4.2 * r), 0, 1) ** 2.2
    return np.clip(0.72 * heart + 0.56 * halo, 0, 1)


def blades(art):
    """Upright grass, 0..1 a pixel: thin streaks, a row tall far off and four or five rows tall near us."""
    near = np.clip((YY - PLAN[art]['horizon']) / (N - PLAN[art]['horizon']), 0, 1)
    lean = XX + 0.35 * YY
    far, mid, close = vn(lean, YY, 1.15, 41), vn(lean, YY / 2.2, 1.2, 42), vn(lean, YY / 4.0, 1.3, 43)
    a, b = ease(near / 0.35), ease((near - 0.35) / 0.45)
    return ease((far * (1 - a) + a * (mid * (1 - b) + close * b) - 0.15) / 0.7)


def lay_lights(im, L, art, plain):
    """Pools on the grass first, then the halos and hearts over everything far away."""
    for name in ('tx_marfa_gold', 'tx_marfa_rose', 'tx_marfa_cool'):
        pool, glow = np.zeros((N, N)), np.zeros((N, N))
        for n, x, y, r, s, row in L:
            if n != name:
                continue
            d = np.hypot((XX - x) / (3.5 * r), (YY - row) / (1.25 * r))
            pool = 1 - (1 - pool) * (1 - 0.95 * np.clip(1 - d, 0, 1))
            glow = np.maximum(glow, s * shine(np.hypot(XX - x, YY - y), r))
        a = np.where(plain, whole(pool * (0.62 + 0.55 * blades(art)), 12), 0)[..., None] * 0.74
        im[:] = im * (1 - a) + colours(name, 1.6 + 4.6 * a[..., 0]) * a
        if not art:
            glow = glow * np.where((XX > 8) & (XX < 56), ease((YY - 27.5) / 4), ease((YY - 24) / 6))
        a = np.clip(glow * 1.45, 0, 1)[..., None]
        im[:] = im * (1 - a) + colours(name, 10 * np.clip(glow, 0, 1)) * a


# ---- the pickup and the watchers

TRUCK = ['................ccccccc...........',
         '...............cBBBBBBBB..........',
         '...............BvwwwwBvwB.........',
         '..............cBvwwwwBvvwB........',
         '..............BBwwwwwBwwwwB.......',
         '....LLLLLLLLLLBBBBBBBBBBBBBBcccc..',
         '....lBBBBBBBBBdBBBBBBBdBBBBBBBBBc.',
         '....lbbbbbbbbbdBBBBBBBdbbbbbbbbBB.',
         '....lbbbbbbbbbdbbbbbbbdbbbbbbbbbb.',
         'TTTTlbbkkkkbbbdbbbbbbbdbbkkkkbbbbg',
         'ttttdbkkkkkkbbddddddddddkkkkkkbbdg',
         '.....dkkhhkkddddddddddddkkhhkkdd..',
         '......kkhhkk............kkhhkk....',
         '.......kkkk..............kkkk.....']
PAINT = {'c': '#E0A868', 'L': '#F2BC70', 'l': '#B4805C', 'B': '#3F6488', 'b': '#2C4872', 'd': '#1A2850',
         'w': '#55509C', 'v': '#8678BC', 'k': '#0C0B26', 'h': '#5C6088', 'g': '#4A4C78', 'T': '#E0A868', 't': '#1A2850'}
NEAR = ['...hh..',
        '..hhhh.',
        '..hhhh.',
        '..Hhhh.',
        '...nn..',
        '..ejjj.',
        '.ejjjJj',
        '.ejjjJj',
        '.ejjjJj',
        '..ejjJj',
        '.qqqqJn',
        'Qq.....',
        'Qq.....',
        'Qq.....',
        'ss.....']
FAR = ['..aa..',
       '.aaaa.',
       '.aaaa.',
       '.Aaaa.',
       '..nn..',
       '.fmmm.',
       'fmmmmm',
       'fmmmmm',
       'fmmmmm']
CLOTH = {'h': '#241432', 'H': '#54304C', 'n': '#B8786A', 'o': '#FFE0C0', 'j': '#702E56', 'J': '#4A1E46', 'e': '#F4A878',
         'Q': '#7078A8', 'q': '#4C5088', 'p': '#343868', 's': '#15102C',
         'a': '#160F2C', 'A': '#443458', 'm': '#2C3A6C', 'f': '#E8B07C'}
# the raised arm: (column, row from the near watcher's corner, colour), a sleeve lit along its top and a hand
ARM = {1: [(1, 6, 'e'), (0, 6, 'e'), (-1, 6, 'e'), (0, 7, 'j'), (1, 7, 'j'), (-2, 6, 'o')],
       2: [(1, 5, 'e'), (0, 4, 'e'), (-1, 3, 'e'), (1, 6, 'j'), (0, 5, 'j'), (-1, 4, 'j'), (-2, 2, 'o'), (-3, 1, 'o')]}


def lay(im, rows, x0, foot, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(rows) + 1 + j
            if ch in legend and 0 <= x < N and 0 <= y < N:
                im[y, x] = rgb(legend[ch])


def arm(p):
    """The near watcher's arm: down, half-way, pointing at the pair."""
    return 2 if 12 <= p <= 19 else 1 if p in (11, 20) else 0


def watchers(im, p, at):
    x, foot = at
    gate = foot - 4                                  # the tailgate's row
    lay(im, FAR, x + 6, gate - 3, CLOTH)
    lay(im, TRUCK, x, foot, PAINT)
    lay(im, NEAR, x - 2, gate + 3, CLOTH)
    top = gate + 3 - len(NEAR) + 1
    for dx, dy, c in ARM.get(arm(p), []):
        im[top + dy, x - 2 + dx] = rgb(CLOTH[c])
    # the pickup stands in the grass: blades in front of its wheels, and dark under it
    for a in range(x + 3, min(N, x + 33)):
        for j in range(1):
            im[foot - j, a] = colours('tx_marfa_plain', np.array(1.2 + 1.6 * _hash(a, 1, 4)))


# ---- the scene

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    if art:
        s = s + 2.1 * milky(XX, YY)
    ex, ey, es = P['ember']
    s = s + (es - 3.6) * np.exp(-((XX - ex) / 11) ** 2 - ((YY - ey) / 1.9) ** 2)
    im = colours('tx_sky', whole(s, 4))
    for x, y, tone in stars(art):
        im[y, x] = rgb(TONES[tone])
    top = np.round(np.interp(XX, [a for a, _ in P['peaks']], [b for _, b in P['peaks']]))
    on = YY >= top
    im[on] = colours('tx_marfa_plain', 1.5 + 1.5 * np.clip((YY - top) / 5, 0, 1))[on]
    plain = YY >= P['horizon']
    tex = blades(art) - 0.5
    g = 2.7 + 0.9 * tex + 0.6 * (vn(XX, YY * 4, 9, 4) - 0.5)
    for i, (row, high, wave, at) in enumerate(P['swells']):
        crest = np.round(row + high * np.sin(XX * wave + at) - (0.5 + 0.8 * i) * (_hash(XX, 0 * XX, 60 + i) > 0.55))
        d = YY - crest
        g = np.where(d >= 0, 3.7 - 2.5 * ease(d / (5.0 + 2 * i)) + (0.9 + 0.35 * i) * tex, g)
    im[plain] = colours('tx_marfa_plain', whole(np.clip(g, 0.2, 5), 2))[plain]
    _STILL[art] = im, plain
    return _STILL[art]


def frame_at(p, art):
    im, plain = still(art)
    im = im.copy()
    lay_lights(im, lights(p, art), art, plain)
    watchers(im, p, PLAN[art]['truck'])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lights')


if __name__ == '__main__':
    skies = {'night': [(r, pk.shade('tx_sky', s)) for r, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
