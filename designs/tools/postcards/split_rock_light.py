"""Split Rock: a small yellow-brick lighthouse on a sheer cliff over Lake Superior at dusk. Part of the Minnesota series.

The picture: the sun is down and its last rose and amber lie along a level horizon with no far shore. A great headland of dark North Shore rock stands at the left, rust and lichen in it, and drops straight into cold blue water; its right-hand faces still take the afterglow. On top, a short, stout octagonal tower of buff brick under a dark iron lantern room, a low fog-signal building beside it, a few spruces and birches. In life the cliff is about 40 m high and the tower about 16 m; here they are 38 px and 13 px in the art, 32 px and 12 px on the face, so the tower stands at 0.35 of the cliff's height (0.4 in life).

The story, one a loop: the lamp swells, a long swell rolls in from the right and bursts low at the foot of the cliff, the foam drains off the fallen blocks, one gull crosses low against the dark rock and leaves over the lake, and the water is quiet again.

The face: plain dusk for the clock and date. The tower stands in the left column, the lamp's moving glow stays left of column 10, and nothing else changes at columns 10 to 54 above row 28. The soft beam is in the art only, since on the face it would reach the clock.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'split-rock-light'
FRAMES, SPEED = 48, 200
META = {"title": "Split Rock", "category": "nature",
        "description": "A small yellow-brick lighthouse on a sheer cliff over Lake Superior at dusk, its lamp lit, a long swell breaking far below. #minnesota #lighthouse #pixelart"}
TEXT = ('#FFFAEC', '#FFC2DC')         # the series' light pair, for dusk: a clock in birch white, a date in fair-light pink

pk.register_ramps({
    # the headland at dusk: ink violet (0-1), slate violet (2-3), mauve brown (4-5), rust rose (6-7), afterglow (8-10)
    'mn_split_rock': pk.make_ramp(['#17163A', '#33305A', '#594A6C', '#8E5F68', '#D08A74', '#FFCFA0']),
    # lichen and iron stain on it: plum (0-1), rust (2-4), orange (5-6), ochre (7-10)
    'mn_split_lichen': pk.make_ramp(['#3A2046', '#6E3448', '#A8503E', '#D67E3E', '#F0B45C', '#FFE2A0']),
    # the lake under that sky: ink blue (0-1), cold blue (2-4), steel blue (5-6), lilac (7), rose (8), amber (9-10)
    'mn_split_lake': pk.make_ramp(['#0C1E48', '#16407A', '#2C6AA4', '#6C8CC0', '#D898A8', '#FFCB90']),
    # foam in that light: deep blue (0-1), blue (2-3), lilac blue (4-5), pearl (6-7), warm white (8-10)
    'mn_split_foam': pk.make_ramp(['#1C4680', '#4A78B4', '#8CA8D4', '#C4CCE4', '#F0E8EA', '#FFF8EC']),
    # the lamp's glow on the dusk: the sky's violet (0-1), mauve (2-3), rose (4-5), apricot (6-7), amber cream (8-10)
    'mn_split_glow': pk.make_ramp(['#352F76', '#5E4690', '#A05E90', '#DC8A7E', '#FFC288', '#FFEBC0']),
    # turf and birch leaves at dusk: ink green (0-1), deep green (2-3), dull moss (4-6), straw green (7-8), pale (9-10)
    'mn_split_turf': pk.make_ramp(['#10263E', '#1E4446', '#3C6148', '#6E8050', '#B09C62', '#E8D090']),
})
FINE = ('mn_dusk',)                   # ramps laid in quarter steps; the others in half steps


pk.register_ramps({
    # dusk over a great lake: slate violet (0-1), violet (2-3), mauve rose (4-5), coral (6-7), amber (8-9), pale amber (10)
    'mn_dusk': pk.make_ramp(['#2C2E6E', '#5A4C98', '#9C6CAC', '#E88C98', '#FFB27E', '#FFE0A4']),
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # birch bark: slate marks (0-1), blue grey shade (2-4), pale grey (5-6), birch white (7-8), white (9-10)
    'mn_birch': pk.make_ramp(['#2C3450', '#6A7A9E', '#A6B4CC', '#DCE0E2', '#FBF4E4', '#FFFFF6']),
    # yellow-grey lighthouse brick: violet brown (0-1), umber (2-3), dun (4-5), yellow buff (6-7), pale (8-10)
    'mn_buff_brick': pk.make_ramp(['#4A3C5C', '#7E6660', '#B4986C', '#DCC486', '#F8E6B0', '#FFFAE0']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # lamps, lit windows, what stands in lamplight: night violet (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'mn_lamp': pk.make_ramp(['#1C2058', '#55305E', '#B0584A', '#F8A040', '#FFD878', '#FFF9DC']),
    # loon, gull, chickadee, black to white: blue black (0-1), slate (2-4), silver (5-6), white (8-10)
    'mn_loon': pk.make_ramp(['#080C20', '#1E2840', '#4A5870', '#94A2B4', '#DEE4E8', '#FFFEF6']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, glow=None, ramp='mn_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def lerp(pts, at):
    """Straight lines through hand-laid (place, value) points."""
    return np.interp(at, *zip(*pts))


def turn(p, times=1, late=0.0):
    """A slow swell from 0 to 1 and back, `times` a loop, at its full at pose `late`."""
    return 0.5 + 0.5 * math.cos(2 * math.pi * (times * (p - late) / BEATS))


# ---- the headland

def cliff(T, C):
    """A sheer sea cliff. crest: (column, row) points; nose: (row, column) points of its right edge; foot: the one level row it meets the water on; ribs: hand-laid (columns at the crest, a third down, two
    thirds down and the foot, tone), each reaching to the next: a shaded cleft, a broad dark front, a narrow face toward the afterglow, by turns and of unlike width. Each rib breaks in its own leaning ledges."""
    crest = np.round(lerp(C['crest'], XX))
    nose = np.round(lerp(C['nose'], YY))
    on = (YY >= crest) & (YY <= C['foot']) & (XX <= nose)
    v = np.clip((YY - crest) / (C['foot'] - crest), 0, 1)
    which, tone = np.zeros((N, N)), np.full((N, N), 3.0)
    for i, (*at, s) in enumerate(C['ribs']):
        jag = np.floor(2.2 * _hash(np.floor((YY + 1.7 * i) / 4.3), 0 * YY + i, C['seed'])) - 0.6
        past = XX >= np.interp(v, [0, 0.33, 0.67, 1], at) + jag
        which, tone = np.where(past, i, which), np.where(past, s, tone)
    tall = 4.6 + 2.6 * _hash(which, 0 * which + 4, C['seed'])                  # blocks of unlike height
    dip = YY + 0.34 * XX * np.where(which % 2, -1, 0.6) + 3.1 * which
    level = np.floor(dip / tall)
    s = tone + 1.5 * (_hash(level, which, C['seed'] + 2) - 0.5) - 0.9 * v ** 2
    cut = dip % tall
    some = _hash(level, which, C['seed'] + 3)
    s = s + 1.3 * ((cut < 1) & (some > 0.5) & (tone > 2)) - 1.2 * ((cut >= tall - 1) & (some > 0.35) & (tone > 2))
    T.put(on, 'mn_split_rock', whole(np.clip(s, 0.6, 8.4), 2))
    for x, y, a, b, step in C['lichen']:                                       # stains hang below a ledge, ragged, never round
        d = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2
        own = vn(XX / 1.5, YY, 1.0, C['seed'] + 7)
        T.put(on & (d < 1) & (own > 0.60 + 0.2 * d) & (tone > 2) & (cut >= 1), 'mn_split_lichen', whole(step + 0.2 * (tone - 4) + 1.2 * (own > 0.78) - 0.8 * d, 1))
    for pts in C['ledges']:                                                     # long broken ledges that lean across the ribs: a lit lip over a row of shade
        for x in range(math.ceil(pts[0][0]), math.floor(pts[-1][0]) + 1):
            y = math.floor(lerp(pts, x) + 0.9 * (float(_hash(float(x // 3), pts[0][1], 5)) - 0.5) + 0.5)
            if x < N and on[y, x] and float(vn(float(x), pts[0][1], 2.4, 9)) > 0.3:
                T.dot(x, y, 'mn_split_rock', min(8.2, whole(s[y, x] + 1.5, 2)))
                if on[y + 1, x]:
                    T.dot(x, y + 1, 'mn_split_rock', max(0.6, whole(s[y, x] - 2.0, 2)))
    for pts in C['cracks']:
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            for y in range(int(ya), int(yb) + 1):
                T.dot(math.floor(xa + (xb - xa) * (y - ya) / max(yb - ya, 1) + 0.5), y, 'mn_split_rock', 0.5)
    T.put(on & (YY > C['foot'] - 2.2 - 1.6 * vn(XX, 0 * XX, 2.6, 8)), 'mn_split_rock', whole(np.clip(s - 1.8, 0.4, 3.0), 2))       # the wet foot
    turf = 1 + np.floor(2.2 * vn(XX, 0 * XX, 2.0, C['seed'] + 5))
    T.put(on & (YY - crest < turf) & (XX < nose - 0.5), 'mn_split_turf', whole(3.4 + 1.6 * (YY - crest < 1) * (vn(XX, 0 * XX, 1.9, 6) > 0.4) - 1.0 * (vn(XX, YY, 1.7, 3) > 0.6), 1))
    return on


def blocks(T, C):
    """Fallen blocks at the foot: hand-laid outlines, each with a paler flat top, a face toward the afterglow and a dark one."""
    for k, (pts, part) in enumerate(C['blocks']):
        on = poly(pts)
        top = np.where(on, YY, 99).min(0)
        s = np.where((YY - top < 1) & (XX > min(q[0] for q in pts) + 1.5), 6.0 - 1.2 * (vn(XX, 0 * XX, 1.7, k) > 0.6), np.where(XX > part + 0.5 * (YY - top), 4.6, 2.2)) - 0.7 * (vn(XX, YY, 2.0, 20 + k) > 0.66)
        T.put(on, 'mn_split_rock', whole(s, 2))


# ---- what stands on top

TOWER = {True: ['...i...', '..jik..', '.jiikk.', '.iLLMi.', '.iLLMi.', 'iiiikkk', '.smmll.', '.smmll.', '.swmll.', '.smmll.', 'ssmmmll', 'ssmmmll', 'ssmmmll'],
         False: ['...i..', '.jikk.', '.iLMi.', '.iLMi.', 'iiikkk', '.smll.', '.swll.', '.smll.', '.smll.', 'ssmmll', 'ssmmll', 'ssmmll']}
HOUSE = {True: ['.rrrrrrrrr', 'rrrrrrrrrr', 'mmmmmmmmll', 'mwmmmwmmll', 'mwmmmwmmll', 'mmmmmmmmll'],
         False: ['rrrr', 'rrrr', 'mmmm', 'mwmm', 'mwmm', 'mmmm']}
BRICK = dict(s=('mn_buff_brick', 2.4), m=('mn_buff_brick', 5.0), l=('mn_buff_brick', 7.4), w=('mn_iron', 1.8), i=('mn_iron', 1.0), j=('mn_iron', 0.4), k=('mn_iron', 3.6), r=('mn_split_lichen', 1.6))
SPRUCE = {11: ['..s..', '..s..', '..sl.', '.ss..', '..sl.', '.ssl.', 'dss..', '.dssl', 'ddsl.', '.ddss', '..d..'], 9: ['..s..', '..s..', '.ss..', '..sl.', 'dss..', '.dsl.', 'ddssl', '.dds.', '..d..'],
          7: ['.s.', '.s.', 'ss.', '.sl', 'ds.', 'dsl', '.d.'], 5: ['.s.', '.s.', 'ds.', 'dsl', '.d.'], 4: ['s.', 's.', 'sl', 'd.']}
BIRCH = {8: ['..gl.', '.dggl', 'dgggl', 'dgwgg', '.dwg.', '..w..', '..w..', '..w..'], 5: ['.gl.', 'dggl', 'dwgg', '.w..', '.w..']}


def top(T, C, art):
    for tall, x, foot in C['spruces']:
        T.sprite(SPRUCE[tall], x, foot, dict(s=('mn_pine', 2.0), l=('mn_pine', 3.6), d=('mn_pine', 0.8)))
    for tall, x, foot in C['birches']:
        T.sprite(BIRCH[tall], x, foot, dict(g=('mn_split_turf', 5.0), l=('mn_split_turf', 7.6), d=('mn_split_turf', 2.4), w=('mn_birch', 5.0)))
    x, foot = C['house']
    T.sprite(HOUSE[art], x, foot, BRICK)
    x, foot = C['tower']
    T.sprite(TOWER[art], x, foot, BRICK)


def lamp(T, C, art, p):
    """The lit lantern and its glow, which swells twice a loop, and (art) one short soft beam that turns a little over the lake. Only sky takes the light, along its own ramp."""
    up = turn(p, 2)
    x, foot = C['tower']
    for j, row in enumerate(TOWER[art]):
        for i, ch in enumerate(row):
            if ch in 'LM':
                T.dot(x + i, foot - len(TOWER[art]) + 1 + j, 'mn_lamp', (8.2 if ch == 'L' else 7.4) + 1.4 * up)
    cx, cy = C['light']
    d = np.hypot(XX - cx, YY - cy)
    sky_ = T.name == T.index('mn_dusk')
    halo = C['halo'] * np.exp(-(d / C['reach']) ** 1.5) * (0.66 + 0.34 * up * ((XX < 10) | (YY >= 28) | art))
    if art:
        a = math.radians(-7 + 11 * math.sin(2 * math.pi * p / BEATS))
        along_, off = (XX - cx) * math.cos(a) + (YY - cy) * math.sin(a), -(XX - cx) * math.sin(a) + (YY - cy) * math.cos(a)
        half = 0.7 + 0.13 * along_
        add = (1.3 * np.clip((half + 0.6 - np.abs(off)) / 1.2, 0, 1) * np.clip((C['beam'] - along_) / (0.7 * C['beam']), 0, 1) * (along_ > 2))
        T.step = np.where(sky_, np.clip(T.step + whole(add, 4), 0, 10), T.step)
    halo = whole(halo, 2)
    T.put(sky_ & (colours('mn_split_glow', halo).sum(2) > colours('mn_dusk', T.step).sum(2)), 'mn_split_glow', halo)


# ---- the lake

def lake(T, C, p):
    """Cold open water from the level horizon: one ramp, steel blue far off to deep blue near us, long level swells that roll one place nearer in a loop, and the sky's last light in short dashes far out."""
    h = C['horizon']
    q = np.clip(YY - h, 0, None)
    deep = 4.4 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, 2) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, 3) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.6 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 1, 4, 10, N - h], [6.6, 5.6, 4.6, 3.4, 2.2]) + 0.7 * np.where(roll > 0.5, 1, np.where(roll < -0.5, -0.8, 0))
    s = s - 0.9 * ease((C['nose'][-1][1] + 5 - XX) / 8) * (q > 2)               # the headland's shade on it
    T.put(YY >= h, 'mn_split_lake', whole(s, 2))
    for y, a, b, step in C['gleams']:
        for x in range(a, min(b, N - 1) + 1):
            T.dot(x, y, 'mn_split_lake', step - 0.6 + 0.6 * math.sin(2 * math.pi * (p / BEATS + float(_hash(float(a), float(y), 5)))))


def swell(T, C, p):
    """One long swell: a low slanting back with a lilac crest and a dark front, rolling in from the right to the foot of the rock."""
    if not 1 <= p <= 9:
        return
    u = (p - 1) / 8
    x0, up = C['swell'][0] + (C['swell'][1] - C['swell'][0]) * u, ease(u * 1.8)
    y0 = C['foot'] + 1.5
    for x in range(N):
        a = x - x0
        if a < 0:
            continue
        y = y0 - 2.4 + 0.15 * a + 0.4 * math.sin(a / 6.0)
        end = min(a / 11, 1.0)
        tall = 4.4 * up * end
        for j in range(7):
            r = math.floor(y - tall + j + 0.5)
            if 0 <= r < N and T.names[T.name[r, x]] == 'mn_split_lake' and j <= 1.5 + tall:
                T.dot(x, r, 'mn_split_lake', [7.0, 6.0, 5.2, 4.2, 1.6, 0.8, 1.4][j] if tall > 0.8 else 4.0 - 0.5 * j)
                if j == 0 and tall > 1.6 and float(vn(float(x), float(p), 2.2, 4)) > 0.62:
                    T.dot(x, r, 'mn_split_foam', 6.4)


# ---- the breaking wave

GROWN = (0.26, 0.50, 0.72, 0.90, 1.0, 0.92, 0.72, 0.50, 0.32, 0.18)
AGES = len(GROWN)


def burst(T, B, p, foot):
    """A low burst of white water along the foot of the rock. B: first column, heights by hand for each column (tongues of unlike height and width, never even), the pose it starts, the columns it leans to the right
    for each row of height, loose drops as (columns from the first, rows up, age first seen). It swells from its middle outward over five poses, then sinks, thins and runs out at the foot."""
    x0, tall, late, lean, drops, seed = B
    age = p - late
    if not 0 <= age < AGES:
        return
    g, n = GROWN[age], len(tall)
    up = foot - YY
    mid = x0 + 0.45 * n                                                         # tongues fan out from here as they climb
    at = mid + (XX - lean * up - mid) / (1 + 0.055 * np.clip(up, 0, None)) - x0   # the column of the burst this pixel belongs to
    c = np.clip(np.round(at), 0, n - 1).astype(int)
    near = 1 - np.abs(at - 0.5 * n) / (0.5 * n + 0.5)
    wide = np.clip((g * 1.5 + near - 0.75) / 0.6, 0, 1) if age < 5 else 1.0
    high = np.array(tall, float)[c] * g * wide
    on = (at > -0.5) & (at < n - 0.5) & (up >= 0) & (up < high)
    wear = vn(XX * 1.3, (YY - 1.3 * max(age - 4, 0)) / 2.2, 1.5, seed)
    on &= (wear > 0.075 * max(age - 4, 0)) | (up < 1)
    prev = np.array([0] + list(tall[:-1]), float)[c]
    u = up / np.maximum(high, 0.1)
    s = 7.0 + 1.4 * (u > 0.5) - 2.2 * (prev > np.array(tall)[c] + 1) + 2.4 * (vn(at * 1.1, YY / 3.0, 1.4, seed + 3) - 0.5) - 0.9 * (up < 2) - 0.45 * max(age - 4, 0)
    T.put(on, 'mn_split_foam', whole(s, 1))
    for dx, dy, first in drops:
        if first <= age < first + 3:
            T.dot(x0 + dx + 0.4 * (age - first), foot - dy + (0, 0, 1)[age - first], 'mn_split_foam', 7.4 - 0.8 * (age - first))


def surf(T, C, p):
    """White water along the foot of the rock: broken runs of unlike length by hand, thin when it is quiet, wide after the burst, and the wash that drains off the blocks in threads."""
    for k, (x0, x1, dy, late) in enumerate(C['runs']):
        up = math.exp(-((p - late) / 5.0) ** 2) if p < late else math.exp(-((p - late) / 8.5) ** 2)
        for x in range(x0 - round(2.5 * up), x1 + round(3.5 * up) + 1):
            n = float(vn(float(x), float(k), 1.8, 31))
            if 0 <= x < N and n > 0.40 - 0.2 * up:
                y = C['foot'] + dy + (n > 0.74)
                if T.names[T.name[y, x]] in ('mn_split_lake', 'mn_split_rock'):
                    T.dot(x, y, 'mn_split_foam', whole(3.6 + 3.8 * up + 1.2 * (n > 0.6), 1))
    for x, y0, y1, late in C['threads']:
        a = p - late
        if 0 <= a < 9:
            for y in range(y0, y1 + 1):
                if y - y0 >= 0.6 * a - 1.5:
                    T.dot(x + (y > (y0 + y1) / 2), y, 'mn_split_foam', whole(7.2 - 0.5 * a - 0.8 * ((y + a) % 3 == 0), 1))


def patches(T, C, p):
    """Foam left on the water in front: ragged level pieces that spread, drift out a little and fade."""
    for x, y, a, b, late in C['patches']:
        t = p - late
        if not 0 <= t < 14:
            continue
        up = min(1, (t + 1) / 3) * (1 - t / 14)
        d = np.abs(XX - x - 0.35 * t) / (a * (0.7 + 0.04 * t)) + np.abs(YY - y) / b + 2.3 * (vn(XX / 1.7, YY * 1.4, 1.2, 40 + late) - 0.40)
        T.put((d < 0.2 + 0.75 * up) & (T.name == T.index('mn_split_lake')), 'mn_split_foam', whole(2.8 + 2.8 * up + 1.2 * (vn(XX / 2.0, YY * 1.7, 1.2, 9) > 0.55), 1))


# ---- the gull

GULL = {'up': ['k.........', 'gg.....k..', '.gg...gg..', '..gg.gg...', '..wWWWWWWy', '....ww....'],
        'level': ['..........', '..........', 'kggg...gk.', '..ggg.gg..', '..wWWWWWWy', '....ww....'],
        'down': ['..........', '..........', '...gggWWWy', '.ggggwWWg.', 'gg...ww.gg', 'k........k', '..........']}        # bowed, both wings showing: one wing alone is a dart


def gull(T, C, p):
    kind = ('level', 'up', 'level', 'down')[p % 4]
    t = p - C['gull'][0]
    x = -9 + 4 * t
    if t < 1 or x > N - 6:
        return
    y = C['gull'][1] + round(0.18 * t - 4.0 * math.sin(math.pi * min(t, 19) / 19))
    T.sprite(GULL[kind], x, y + (kind == 'down'), dict(W=('mn_loon', 9.0), w=('mn_loon', 7.0), g=('mn_loon', 7.6), k=('mn_loon', 4.0), y=('mn_lamp', 7.0)))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.4), (10, 1.4), (20, 2.8), (28, 4.2), (35, 6.0), (40, 7.6), (44, 9.0)], horizon=44, foot=57, seed=11,
        crest=((0, 25), (4, 24), (9, 22), (14, 20), (34, 20), (38, 21), (41, 22.6), (43, 25)),
        nose=((20, 39), (23, 41), (27, 42), (33, 41), (39, 42), (46, 43), (52, 44), (57, 46)),
        ribs=((-4, -4, -4, -4, 3.2), (3, 2, 1, 0, 5.2), (6, 5, 4, 3, 1.4), (6, 7, 8, 9, 3.6), (12, 13, 13, 12, 5.6), (15, 17, 17, 16, 1.2), (19, 19, 18, 16, 3.2), (25, 26, 28, 30, 4.6), (30, 30, 31, 31, 1.6), (30, 32, 34, 35, 4.2), (36, 37, 38, 41, 6.6), (41, 40, 43, 43, 5.0)),
        lichen=((11, 39, 4, 4, 3.4), (24, 29, 6, 4, 3.4), (36, 41, 5, 6, 2.8), (2, 43, 4, 5, 3.6)),
        ledges=(((0, 33), (7, 31), (14, 28)), ((16, 35), (22, 37), (29, 36)), ((30, 29), (36, 27), (42, 24)), ((5, 47), (12, 45), (20, 46)), ((26, 48), (33, 47), (43, 44)), ((34, 35), (39, 34), (42, 32)), ((36, 53), (41, 51), (45, 50))),
        cracks=(((23, 24), (22, 31), (23, 37)), ((35, 24), (36, 30)), ((11, 40), (10, 50)), ((29, 44), (30, 52)), ((36, 44), (35, 51))),
        blocks=((((1, 59), (2, 55), (5, 52.4), (8, 54), (10, 59)), 5), (((13, 59), (14, 57), (17, 55), (20, 57), (21, 59)), 17), (((27, 60), (28, 55), (32, 52.6), (35, 54.4), (37, 60)), 32), (((36, 60), (37, 57.4), (40, 57), (42, 60)), 40), (((43, 59), (44, 55), (47, 53.6), (50, 56.4), (52, 59)), 47), (((54, 60), (55, 58), (57, 57), (59, 60)), 57)),
        spruces=((7, -1, 24), (11, 1, 24), (9, 5, 23), (7, 32, 20), (5, 36, 21)), birches=((8, 8, 21),),
        house=(13, 19), tower=(22, 19), light=(25.2, 10.5), halo=5.6, reach=5.2, beam=26,
        gleams=((44, 50, 58, 8.8), (45, 46, 49, 8.0), (45, 54, 62, 8.4), (46, 51, 56, 8.0), (47, 57, 61, 7.6), (48, 49, 52, 7.4), (50, 55, 59, 7.0)),
        swell=(54, 36), stars=((54, 5, 8.6), (9, 8, 7.0)), clouds=((46, 31, 12, 5.0), (57, 33, 8, 6.4), (49, 37, 7, 8.6)),
        bursts=((31, (2, 4, 3, 6, 8, 7, 4, 9, 11, 10, 6, 5, 8, 12, 11, 7, 4, 7, 9, 5, 3, 5, 2), 8, 0.16, ((4, 10, 2), (9, 13, 2), (15, 13, 3), (21, 8, 2), (24, 6, 3)), 3), (12, (2, 4, 3, 2, 5, 7, 6, 3, 2, 5, 4, 2, 1), 10, 0.1, ((4, 8, 2), (10, 7, 3)), 9)),
        runs=((0, 4, 1, 14), (11, 16, 1, 13), (22, 29, 2, 12), (37, 43, 1, 10), (50, 55, 2, 10)), threads=((31, 55, 59, 15), (35, 56, 59, 16), (45, 56, 58, 15), (7, 55, 58, 17), (18, 57, 58, 17)),
        patches=((40, 61, 12, 1.6, 12), (21, 61.5, 9, 1.4, 14), (55, 60, 6, 1.2, 13)), gull=(12, 47)),
    False: dict(
        sky=[(0, 0.2), (14, 1.0), (24, 2.0), (30, 3.6), (36, 5.6), (41, 7.6), (45, 9.0)], horizon=45, foot=58, seed=11,
        crest=((0, 26), (16, 26), (20, 27), (25, 28.4), (28, 30)),
        nose=((26, 24), (29, 27), (33, 28), (38, 27), (44, 28), (50, 29), (55, 30), (58, 32)),
        ribs=((-4, -4, -4, -4, 1.6), (0, 1, 2, 3, 3.4), (7, 8, 9, 8, 5.4), (12, 12, 12, 10, 1.2), (13, 14, 14, 12, 3.4), (17, 18, 20, 20, 1.8), (17, 20, 22, 23, 4.4), (22, 24, 24, 27, 6.6), (28, 26, 28, 30, 5.0)),
        lichen=((4, 43, 4, 4, 3.4), (16, 35, 4, 4, 3.4), (24, 43, 3, 5, 2.8)),
        ledges=(((0, 35), (5, 33), (10, 31)), ((10, 41), (16, 43), (20, 42)), ((19, 34), (24, 33), (28, 31)), ((0, 49), (6, 47), (12, 48)), ((16, 51), (22, 50), (29, 48)), ((22, 41), (28, 39)), ((24, 55), (30, 53))),
        cracks=(((5, 29), (6, 36)), ((18, 32), (17, 39)), ((4, 46), (5, 53)), ((23, 46), (22, 52))),
        blocks=((((-1, 60), (0, 57), (3, 55), (6, 57), (7, 60)), 3), (((12, 61), (13, 57), (17, 54.6), (20, 56), (22, 61)), 17), (((21, 61), (22, 59), (25, 58), (27, 61)), 24), (((28, 60), (29, 56), (32, 54.8), (36, 57.6), (38, 60)), 32), (((41, 61), (42, 59), (44, 58), (46, 61)), 44)),
        spruces=((7, 12, 26), (4, 16, 27), (4, 20, 28)), birches=(),
        house=(0, 25), tower=(4, 25), light=(6.6, 16.5), halo=5.6, reach=4.2, beam=0,
        gleams=((45, 42, 52, 8.8), (46, 36, 40, 8.0), (46, 50, 60, 8.4), (47, 43, 48, 8.0), (48, 53, 58, 7.6), (49, 38, 42, 7.4), (51, 47, 52, 7.0)),
        swell=(48, 23), stars=((57, 8, 8.6),), clouds=((42, 32, 13, 4.6), (56, 35, 9, 6.6), (46, 39, 7, 8.6)),
        bursts=((18, (2, 4, 3, 6, 8, 7, 4, 9, 11, 10, 6, 5, 8, 12, 11, 7, 4, 7, 9, 5, 3, 5, 2), 8, 0.16, ((4, 10, 2), (9, 13, 2), (15, 13, 3), (21, 8, 2), (24, 6, 3)), 3), (2, (2, 4, 3, 2, 5, 7, 6, 3, 2, 5, 4, 2, 1), 10, 0.1, ((4, 8, 2), (10, 7, 3)), 9)),
        runs=((8, 12, 2, 13), (24, 30, 2, 10), (37, 42, 2, 10), (0, 2, 2, 14)), threads=((18, 57, 60, 15), (22, 58, 60, 16), (33, 57, 59, 15), (5, 57, 59, 17)),
        patches=((30, 62, 12, 1.6, 12), (10, 62, 8, 1.2, 14), (44, 61, 6, 1.2, 13)), gull=(12, 49)),
}


_CACHE = {}


def land(art):
    """Everything that never moves but the sky: the headland, its fallen blocks, the trees and the station, with small plus shapes in the rock broken up."""
    if ('land', art) not in _CACHE:
        R = Tones()
        top(R, PLAN[art], art)
        cliff(R, PLAN[art])
        blocks(R, PLAN[art])
        uncross(R)
        _CACHE['land', art] = R
    return _CACHE['land', art]


def scene(art, p=0):
    C = PLAN[art]
    T = Tones()
    sky(T, C['sky'], ramp='mn_dusk')
    for x, y, half, step in C['clouds']:                                       # thin level cloud, its ends wearing out
        for j, (a, b) in enumerate(((0.55, 0.8), (1.0, 1.0))):
            T.put((YY == y + j) & (np.abs(XX - x - 2 * j) < half * a * (0.8 + 0.4 * vn(XX, 0 * XX, 2.0, int(x) + j))), 'mn_dusk', step - 0.75 * (1 - j) * b)
    for x, y, step in C['stars']:
        T.dot(x, y, 'mn_loon', step)
    lake(T, C, p)
    swell(T, C, p)
    R = land(art)
    for i, name in enumerate(R.names):
        T.put(R.name == i, name, R.step)
    lamp(T, C, art, p)
    surf(T, C, p)
    patches(T, C, p)
    for B in C['bursts']:
        burst(T, B, p, C['foot'] + 1)
    gull(T, C, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'splitrock')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('mn_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
