"""tangier-island: Tangier Island, in the Virginia series.

The picture. Evening on the harbour channel at Tangier Island, in the Chesapeake Bay. Four small weathered crab shacks
stand on stilts over the water and shrink away along one side of the channel, joined by narrow plank docks: a tall
cream one with a tin roof, a rust-red lean-to, a faded green one with a brick-red roof and a tiny straw-coloured one far
off. Each is a lit face toward the sun, which has just gone down off the left edge, and a violet one away from it. On
the dock near us stands a tall untidy stack of wire crab pots in yellow, green and rust, with a few cork floats, and
beside it a small dark cat sits against the gold and rose of the water.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: calm water and the cat looking left. An open skiff with one
person slides out from behind the pots, passes the far shacks and goes out of sight behind the red one. Its wake rocks
the reflections, the cat turns her head to follow it and curls her tail up and back, and the near shack's window
lights up, with its light on the water, and later dims.

How it is drawn. `shack` builds each house from its corner columns and the rows of its eaves, floor and ridge, so the two
versions have their own numbers (`PLAN`) and crisp edges at both sizes. `mirror` turns the shacks over in the water as
steps of brightness on the channel's own dark end. The far shacks are laid before the skiff, the near ones after it.

The face. The scene is lower and smaller, with every roof below the date and open sky behind the text; nothing at
x 10-54 above row 28 changes. The series' text pair is dark, so this evening sky stays at step 2.0 of its ramp or
above behind the text.

The va_* ramps, the text pair and the small helpers (ramp, beat, vn, colours, whole, Tones) are the
series' own, from its opener, Bluebells by the River.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tangier-island'
FRAMES, SPEED = 48, 200
META = {"title": "Tangier Island", "category": "nature",
        "description": "Weathered crab shacks stand on stilts along the harbour channel at Tangier Island in the evening, "
                       "crab pots stacked high, while a cat on the dock watches a skiff go by. #virginia #chesapeake #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, dark on the pale evening sky
TEXT = ('#083624', '#600840')

# The series' ramps: shadow .. full light, 11 steps (0-10). "Safe": the lowest step allowed behind the text.
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # this design's own. The evening sky (safe behind the text from 2.0): violet-blue (0-2), lilac (3-5), rose (6-7),
    # peach to pale gold (8-10)
    'va_tangier_sky': pk.make_ramp(['#6C7CC4', '#8C98D4', '#A8A8DC', '#C4B0DC', '#E0B4CC', '#F6BCB4', '#FFCC9C', '#FFE4AC']),
    # The evening channel: blue-violet (0-3), mauve (4), rose (5-6), peach and gold (7-10)
    'va_tangier_water': pk.make_ramp(['#2C2E72', '#4A4C9C', '#7468B4', '#B07CB4', '#EC9CA4', '#FFC494', '#FFEBB4']),
    # faded sea-green paint: violet shade (0-3), weathered green (4-6), evening sun on it (7-10)
    'va_tangier_green': pk.make_ramp(['#2E3560', '#44587C', '#5F8A8C', '#92B596', '#D2D6A4', '#FFEBBC']),
    # bare silvered boards, docks and piles: plum-black (0-1), brown-mauve (2-4), sunlit (6-8)
    'va_tangier_wood': pk.make_ramp(['#271A3A', '#4C3450', '#7C5A62', '#B08474', '#E4B48A', '#FFE2B0']),
    # old white paint: violet shade (0-3), mauve (4-5), peach to cream in the evening sun (7-10)
    'va_tangier_cream': pk.make_ramp(['#44467C', '#7274AA', '#A69CC0', '#DCC0BE', '#F8E0C2', '#FFF4DA']),
    # shingle and tin roofs: violet shade (0-3), lilac-grey (4-6), rose light (8-10)
    'va_tangier_roof': pk.make_ramp(['#33305E', '#544E80', '#7C749E', '#AE9CB4', '#E2BFBC', '#FFE0C4']),
    # crab pots: the wire's shade first, its sunlit rim last
    'va_tangier_pot_yellow': pk.make_ramp(['#40304C', '#6A5848', '#B49444', '#E8C45C', '#FFE998']),
    'va_tangier_pot_green': pk.make_ramp(['#22324E', '#2E5654', '#4C8458', '#88B46C', '#CFE0A0']),
    'va_tangier_pot_rust': pk.make_ramp(['#42203E', '#743444', '#AC5044', '#DE8258', '#FFC898']),
})


def ramp(name, step):
    return pk.shade(name, step)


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]




def poly(pts):
    """The pixels whose centres lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((y0 > YY) != (y1 > YY)) & (XX < (x1 - x0) * (YY - y0) / (y1 - y0) + x0)
    return on


def steps(name, s):
    return colours(name, np.zeros((N, N)) + s)


# ---- sky and far shore

def sky(P):
    """The evening sky: pale blue, lilac, rose, then gold where the sun has gone down off the left edge."""
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['sun']
    s = s + 1.5 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.34 * r)) ** 2)
    im = colours('va_tangier_sky', whole(s, 3))
    for pts in P['clouds']:
        # a long level drift: (x, row, half length, depth), lit from below by the sun
        for x, y, half, deep in pts:
            u = (XX - x) / half
            top = np.round(y - deep * np.clip(1 - u * u, 0, 1) * (0.6 + 0.7 * vn(XX, 0 * XX, 6.0, int(y))))
            on = (np.abs(u) < 1) & (YY >= top) & (YY <= y)
            im[on] = steps('va_tangier_sky', 5.6)[on]
            low = on & (YY >= y) & (np.abs(u) < 0.86)
            im[low] = steps('va_tangier_sky', 7.6)[low]
    return im


def far_shore(im, P):
    """The low marsh across the harbour, hazy, its top uneven."""
    h = P['level']
    top = np.round(h - 1.0 - 1.5 * vn(XX, 0 * XX, 5.5, 3))
    on = (YY >= top) & (YY < h)
    im[on] = steps('va_ridge', 6.4)[on]
    low = on & (YY >= h - 1)
    im[low] = steps('va_ridge', 5.0)[low]


# ---- the shacks: each is a lit face toward the sun (left) and a shaded one, with its own roof

def boards(step, how, seed):
    """Weathered boards: level or upright, with a few darker and paler ones and the paint worn off in short runs."""
    along, across = (YY, XX) if how == 'up' else (XX, YY)
    n = np.floor((across + seed) / 3)
    s = step - 0.9 * (np.mod(across + seed, 3) == 0) + 0.8 * (_hash(n, 0 * XX, seed) - 0.5)
    return s - (1.5 if how == 'up' else 0.9) * (vn(along * (0.24 if how == 'up' else 0.36) + 11 * n, 0 * XX + 5 * n, 1.0, seed + 4) > 0.74)


def shack(T, s):
    """One shack: s gives its corner columns x = (left, corner, right), the rows of its eaves, floors and ridge."""
    (x0, x1, x2), (e0, e1, e2), (f0, f1, f2) = s['x'], s['eave'], s['floor']
    (ra, rr), (rb, rq) = s['ridge']
    lit, dim, how, seed = s['lit'], s['dim'], s['how'], s['seed']
    shade = poly([(x1, e1), (x2, e2), (x2, f2), (x1, f1)])
    front = poly([(x0, e0), (x1, e1), (x1, f1), (x0, f0)])
    if s['kind'] == 'end':                                    # the gable end is lit, the long side in shade
        front |= poly([(x0, e0), (ra, rr), (x1, e1 + 0.01)])
        T.put(shade, s['paint'], boards(dim, how, seed))
        T.put(front, s['paint'], boards(lit, how, seed))
        T.put(poly([(ra, rr), (rb, rq), (x2 + 1, e2 + 1), (x1, e1 + 1)]), s['roof'], s['slope']
              - 0.9 * (np.mod(np.floor(YY), 3) == 0))
        for y in range(int(rr), int(max(e0, e1)) + 2):         # the roof's edge, unbroken from row to row
            for xa, ya, v in ((x0 - 1, e0 + 1, 7.0), (x1, e1 + 1, 2.6)):
                if rr <= y <= ya:
                    a, b = (ra + (xa - ra) * np.clip((y + d - rr) / (ya + 1 - rr), 0, 1) for d in (0, 1))
                    a, b = sorted((int(round(a)), int(round(b))))
                    for x in range(a, max(a + 1, b)):
                        T.dot(x, y, s['roof'], v)
    else:                                                     # the long side is lit, the gable end in shade
        end = shade | poly([(x1, e1 + 0.01), (rb, rq), (x2, e2 + 0.01)])
        T.put(end, s['paint'], boards(dim, how, seed))
        T.put(front, s['paint'], boards(lit, how, seed))
        T.put(poly([(x0 - 1, e0 + 1), (ra, rr), (rb, rq), (x1 + 0.6, e1 + 1)]), s['roof'],
              s['slope'] - 0.9 * (np.mod(np.floor(YY), 3) == 0))
    for x, y, w, h in s.get('doors', ()):
        T.put(box(x, y, w, h), 'va_tangier_wood', 1.6)
        T.put(box(x, y, 1, h), 'va_tangier_wood', 3.0)
    for x, y, w, h, frame in s.get('panes', ()):
        T.put(box(x, y - 1, w, 1), s['paint'], frame)
        T.put(box(x, y, w, h), 'va_lamp', 7.0 + 0 * XX)
        T.put(box(x, y + h - 1, w, 1), 'va_lamp', 6.0 + 0 * XX)


def box(x, y, w, h):
    return (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)


def deck(T, s):
    """A shack's platform: planks with a sunlit edge, deep shade below, and slanting piles at unlike gaps."""
    x0, x1, row, water = s['deck']
    for i, (x, lean, foot) in enumerate(s['piles']):
        n = int(foot - row)
        for j in range(n + 1):
            px = x + lean * j / max(1, n)
            T.dot(px, row + 1 + j, 'va_tangier_wood', (4.6 if j else 2.0) - 1.6 * (i % 2) + s.get('haze', 0))
            if s.get('stout') and i % 2 == 0:
                T.dot(px + 1, row + 1 + j, 'va_tangier_wood', 1.0)
    T.put(box(x0, row, x1 - x0 + 1, 1), 'va_tangier_wood', np.where(XX < s['x'][1] + 1, 7.4, 4.4))
    if s.get('stout'):
        T.put(box(x0, row + 1, x1 - x0 + 1, 1), 'va_tangier_wood', np.where(XX < s['x'][1] + 1, 3.0, 1.6))


# ---- the pots, the near dock and the cat

def pot(T, x, y, name, way=1, w=7, h=6):
    """One wire crab pot: a light rim all round, a darker inside and one slanting wire."""
    for j in range(h):
        for i in range(w):
            wire = i == (1 + j if way > 0 else w - 2 - j) and 0 < j < h - 1
            T.dot(x + i, y + j, name, 8.4 if j == 0 else 7.2 if i == 0 else 6.2 if j == h - 1 or i == w - 1 else
                  5.0 if wire else 1.0)


def floats(T, spots):
    """Small cork floats hung on the stack: two pixels, light over dark."""
    for x, y, name in spots:
        T.dot(x, y, name, 9.0)
        T.dot(x + 1, y, name, 7.4)
        T.dot(x, y + 1, name, 6.0)
        T.dot(x + 1, y + 1, name, 4.4)


def near_dock(T, P):
    """The dock we stand on: a few wide planks across the bottom corner, its end pile going down into the water."""
    x1, y0 = P['dock']
    edge = x1 - 0.8 * (YY - y0)
    on = (YY >= y0) & (YY < y0 + 4) & (XX <= edge)
    T.put(on, 'va_tangier_wood', whole(6.2 + 1.6 * (vn(XX * 0.2 + 9 * YY, YY, 1.0, 5) - 0.5), 2))
    T.put(on & (YY == y0), 'va_tangier_wood', 8.0)
    T.put(on & (YY == y0 + 2), 'va_tangier_wood', 4.2)
    T.put((YY >= y0 + 4) & (XX <= edge + 1), 'va_tangier_wood', 1.8 + 0.8 * (np.mod(XX, 7) == 0))


# the cat, sitting with her back half turned to us: her head looks left, at us over the water, or right
CAT_HEAD = {
    'left': ['.k.k....',
             '.kkkk...',
             'kkkkk...',
             '.kkkk...'],
    'ahead': ['.k..k...',
              '.kkkk...',
              '.kkkk...',
              '.kkkk...'],
    'right': ['..k.k...',
              '.kkkk...',
              '.kkkkk..',
              '.kkkk...']}
CAT_BODY = ['..kkk...',
            '.rkkkk..',
            '.rkkkkk.',
            '.rkkkkk.',
            '.kk.kkkk']
# her tail lies on the planks, and its end curls up and back
CAT_TAIL = {0: [(8, 8)],
            1: [(8, 8), (9, 7)],
            2: [(8, 7), (9, 6), (9, 5), (8, 4)]}


def cat(im, P, look, tail):
    x0, foot = P['cat']
    tones = {'k': colours('va_tangier_wood', 0.3), 'r': colours('va_tangier_wood', 3.4)}
    for j, row in enumerate(CAT_HEAD[look] + CAT_BODY):
        for i, ch in enumerate(row):
            if ch in tones:
                im[foot - 8 + j, x0 + i] = tones[ch]
    for i, j in CAT_TAIL[tail]:
        im[foot - 8 + j, x0 + i] = tones['k']


# ---- the skiff

SKIFF = ['..hh.........',
         '..ss.........',
         '.jjj.........',
         '.jjjj.......w',
         'm.jjjs....www',
         'mwwwwwwwwwww.',
         '.vvvvvvvvvv..',
         '.bbbbbbbbb...']
SKIFF_TONES = {'h': ('va_bark', 0.4), 's': ('va_brick', 7.2), 'j': ('va_tangier_green', 1.6), 'm': ('va_tangier_wood', 1.0),
               'w': ('va_tangier_cream', 9.0), 'v': ('va_tangier_cream', 5.0), 'b': ('va_bluebell', 1.4)}


def skiff_at(p):
    """The skiff's columns from its start at pose p, or None while it is away."""
    return None if p < 4 or p > 23 else 2 * (p - 4)


def skiff(im, P, p):
    """The skiff and its one sitter, seen from the side; its wake; dark under the second shack."""
    d = skiff_at(p)
    if d is None:
        return
    x0, foot = P['skiff'][0] + d, P['skiff'][1]
    for j, row in enumerate(SKIFF):
        for i, ch in enumerate(row):
            x, y = x0 + i, foot - len(SKIFF) + 1 + j
            if ch in SKIFF_TONES and 0 <= x < P['gone']:
                c = colours(*SKIFF_TONES[ch])
                im[y, x] = c if x < P['shade'] else 0.25 * c + 0.75 * colours('va_tangier_water', 1.4)
    for i in range(1, 10):                                     # broken reflection of the hull
        if 0 <= x0 + i < P['gone'] and i not in (4, 8):
            im[foot + 1, x0 + i] = colours('va_tangier_water', 1.6)
    for i in range(1, 9):                                      # the wake: two thin lines opening behind
        for y, gap in ((foot, 0), (foot + 1 + i // 4, 3)):
            x = x0 - i - gap
            if 0 <= x < P['gone'] and i % 5:
                im[y, x] = colours('va_tangier_water', 9.2 - 0.25 * i)


# ---- water

def rock(p):
    """How far the wake rocks the reflections at pose p: 0 calm .. 1, rising as the skiff passes and dying away."""
    return float(np.interp(p, [5, 11, 18, 27], [0, 1, 1, 0]))


def water_step(P):
    """The channel: gold and rose under the low sky, blue-violet toward us, with the sun's broken path."""
    d = (YY - P['level']) / (63.0 - P['level'])
    s = np.interp(d, [0, 0.12, 0.32, 0.62, 1.0], [8.0, 7.0, 5.0, 3.4, 2.6])
    streak = vn(XX * 0.14 + 5 * _hash(0 * XX, YY, 3), YY * 1.0, 1.0, 14) - 0.5
    s = s + 2.0 * streak * (0.5 + 0.5 * np.clip(d * 4, 0, 1))
    c = P['path'] + 2.0 * np.sin(YY * 0.9) + 3 * streak
    w = 4.0 + 9.0 * d
    path = np.exp(-((XX - c) / w) ** 2)
    dash = vn(XX * 0.34 + 9 * _hash(0 * XX, YY, 8), YY, 1.0, 5)
    s = s + path * np.where(dash > 0.40, 4.4 - 0.6 * d, 1.4)
    return s, path


def mirror(T, waterline, reach, squash, fade):
    """The shacks upside down in the water, as steps of brightness on the channel's own dark end; -1 where none."""
    out, deep = np.full((N, N), -1.0), np.zeros((N, N))
    for x in range(N):
        w = waterline[x]
        if w is None:
            continue
        for y in range(w + 1, N):
            src = int(round(w - (y - w - 1) * squash))
            if src >= 0 and T.step[src, x] >= 0:
                name = T.names[T.name[src, x]]
                lum = float(colours(name, T.step[src, x]) @ [.299, .587, .114])
                out[y, x] = 0.2 + lum / 70.0 + fade * (y - w)
                deep[y, x] = (y - w) / reach[x]
    return out, deep


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P)
        far_shore(im, P)
        far, near, M = Tones(), Tones(), Tones()               # the two far shacks, the two near ones, and all
        lines, reach = [None] * N, [1.0] * N
        for k, s in enumerate(P['shacks']):
            S = far if k < 2 else near
            deck(S, s)
            shack(S, s)
            deck(M, s)
            shack(M, s)
            for x in range(max(0, s['deck'][0]), min(N - 1, s['deck'][1]) + 1):
                lines[x], reach[x] = s['deck'][3], s['reach']
        for i, (x0, x1, y0, y1) in enumerate(P['planks']):     # the narrow docks between the shacks
            S = far if i < 1 else near
            for x in range(x0, x1 + 1):
                y = int(round(y0 + (y1 - y0) * (x - x0) / max(1, x1 - x0)))
                if S.step[y, x] < 0:
                    S.dot(x, y, 'va_tangier_wood', 6.6)
        F = Tones()
        near_dock(F, P)
        for q in P['pots']:
            pot(F, *q)
        floats(F, P['floats'])
        _STILL[art] = im, water_step(P), mirror(M, lines, reach, P['squash'], 0.05), far, near, F
    return _STILL[art]


def lamp(p):
    """The near shack's window at pose p: dark (0), then lit (1), then dark again."""
    return float(np.interp(p, [12, 17, 25, 30], [0, 1, 1, 0]))


def frame_at(p, art):
    P = PLAN[art]
    back, (ws, path), (ref, deep), far, near, F = still(art)
    im = back.copy()
    wet = YY >= P['level']
    under = np.zeros((N, N), bool)                             # deep shade under the near decks
    for q in P['shacks'][2:]:
        x0, x1, row, foot = q['deck']
        under |= box(x0, row, x1 - x0 + 1, foot - row - 1) & ((YY < foot - 2) | (vn(XX * 0.3, YY, 1.0, 9) > 0.45))
    turn = 2 * np.pi * p / BEATS
    s = ws + 0.7 * path * np.sin(turn + 5 * _hash(np.floor(XX / 4), YY, 2))
    # the reflections: pairs of rows that slide a pixel as the wake comes in
    pair = np.floor(YY / 2)
    sway = np.round(1.2 * rock(p) * np.sin(1.9 * pair - 2 * np.pi * p / 8.0)).astype(int)
    xs = np.clip(XX.astype(int) + sway, 0, N - 1)
    r, d = ref[YY.astype(int), xs], deep[YY.astype(int), xs]
    broken = vn(XX * 0.3 + 7 * _hash(0 * XX, YY, 6), YY, 1.0, 21) > P['breaks'] - 0.5 * d
    on = (r >= 0) & ~broken & (d < 1)
    s = np.where(on, np.minimum(s, r), s)
    s = np.where(under, np.minimum(s, 1.8 + 0.6 * (np.mod(YY, 3) == 0)), s)
    im[wet] = colours('va_tangier_water', whole(np.clip(s, 0, 10), 2))[wet]
    for x, y, n, v, own in P['bars']:                          # window light on the water, in short offset bars
        g = lamp(p) if own else 1.0
        if g > 0.2:
            for i in range(n):
                im[y, x + i + sway[y, 0]] = colours('va_lamp', v * (0.45 + 0.55 * g))
    far.lay(im)
    skiff(im, P, p)
    x, y, ww, hh = P['window']
    glow = lamp(p)
    near.lay(im)
    pane = box(x, y, ww, hh)
    im[pane] = steps('va_lamp', np.round(2 * (0.6 + 6.4 * glow)) / 2 - 0.5 * (YY == y + hh - 1))[pane]
    F.lay(im)
    look = 'left' if p < 10 or p > 28 else 'ahead' if p < 14 or p > 26 else 'right'
    tail = 0 if p < 18 or p > 29 else 1 if p < 20 or p > 27 else 2
    cat(im, P, look, tail)
    return im


# ---- the plan: the art version and the face are drawn from their own numbers

PLAN = {
    True: dict(
        level=33, sky=[(0, 1.0), (8, 2.2), (17, 4.0), (25, 6.2), (33, 8.6)], sun=(4, 33, 30),
        clouds=[[(12, 8, 17, 4), (25, 11, 11, 2.6)], [(3, 17, 13, 2.4)]],
        path=24, squash=1.25, breaks=0.70,
        shacks=[
            dict(kind='long', x=(12, 16, 18), eave=(30, 30, 30), floor=(35, 35, 35), ridge=((13, 28), (16, 28)),
                 paint='va_marsh', roof='va_tangier_roof', lit=7.0, dim=3.0, slope=4.0, how='up', seed=1,
                 reach=4, deck=(11, 19, 35, 37), haze=1.2, piles=[(12, 0, 37), (15, 0, 37), (18, 0, 37)]),
            dict(kind='long', x=(19, 26, 29), eave=(29, 29, 29), floor=(37, 37, 37), ridge=((20, 25), (27, 25)),
                 paint='va_tangier_green', roof='va_brick', lit=6.4, dim=2.2, slope=3.6, how='level', seed=2,
                 panes=[(21, 31, 2, 3, 8.6)],
                 reach=6, deck=(18, 30, 37, 41), haze=1.0, piles=[(20, 0, 41), (23, 0, 41), (28, -1, 41)]),
            dict(kind='end', x=(29, 35, 39), eave=(21, 25, 25), floor=(40, 40, 40), ridge=((29.5, 20), (33, 20)),
                 paint='va_brick', roof='va_tangier_roof', lit=6.0, dim=2.4, slope=4.4, how='up', seed=0,
                 panes=[(31, 28, 2, 3, 8.4)],
                 reach=11, deck=(28, 40, 40, 46), piles=[(29, 0, 46), (32, 1, 46), (36, 0, 46), (39, -1, 46)]),
            dict(kind='end', x=(40, 50, 62), eave=(25, 26, 27), floor=(43, 43, 43), ridge=((45, 16), (57, 17)),
                 paint='va_tangier_cream', roof='va_tangier_roof', lit=8.4, dim=2.5, slope=4.8, how='level', seed=1, stout=True,
                 doors=[(43, 32, 4, 11)],
                 reach=20, deck=(37, 63, 43, 52), piles=[(38, 0, 52), (42, 2, 52), (48, -1, 52), (54, 2, 52), (62, -2, 52)]),
        ],
        planks=[(16, 20, 36, 37), (27, 30, 38, 40), (34, 39, 41, 43)],
        window=(53, 32, 4, 5),
        bars=[(31, 51, 3, 6.4, False), (33, 53, 2, 5.6, False),
              (53, 57, 4, 6.6, True), (55, 59, 3, 6.0, True), (52, 61, 3, 5.4, True)],
        gone=41, shade=29, skiff=(-1, 45), dock=(32, 58), cat=(18, 57),
        pots=[(0, 52, 'va_tangier_pot_green', 1), (7, 52, 'va_tangier_pot_yellow', -1),
              (-1, 47, 'va_tangier_pot_yellow', -1), (6, 47, 'va_tangier_pot_rust', 1),
              (0, 42, 'va_tangier_pot_rust', 1), (6, 42, 'va_tangier_pot_green', -1),
              (-2, 37, 'va_tangier_pot_green', -1), (5, 37, 'va_tangier_pot_yellow', 1),
              (1, 32, 'va_tangier_pot_yellow', -1)],
        floats=[(12, 48, 'va_lamp'), (5, 53, 'va_white'), (15, 56, 'va_redbud')]),
    False: dict(
        level=41, sky=[(0, 1.6), (9, 2.6), (18, 3.8), (27, 5.4), (34, 7.0), (41, 8.6)], sun=(4, 41, 30),
        clouds=[],
        path=24, squash=1.5, breaks=0.70,
        shacks=[
            dict(kind='long', x=(13, 17, 19), eave=(38, 38, 38), floor=(42, 42, 42), ridge=((14, 36), (17, 36)),
                 paint='va_marsh', roof='va_tangier_roof', lit=7.0, dim=3.0, slope=4.0, how='up', seed=1,
                 reach=3, deck=(12, 20, 42, 44), haze=1.2, piles=[(13, 0, 44), (16, 0, 44), (19, 0, 44)]),
            dict(kind='long', x=(21, 27, 30), eave=(37, 37, 37), floor=(44, 44, 44), ridge=((22, 34), (28, 34)),
                 paint='va_tangier_green', roof='va_brick', lit=6.4, dim=2.2, slope=3.6, how='level', seed=2,
                 panes=[(23, 39, 2, 3, 8.6)],
                 reach=5, deck=(20, 31, 44, 47), haze=1.0, piles=[(21, 0, 47), (26, 0, 47), (29, 0, 47)]),
            dict(kind='end', x=(31, 37, 41), eave=(33, 36, 36), floor=(46, 46, 46), ridge=((31.5, 32), (35, 32)),
                 paint='va_brick', roof='va_tangier_roof', lit=6.0, dim=2.4, slope=4.4, how='up', seed=0,
                 panes=[(33, 38, 2, 3, 8.4)],
                 reach=9, deck=(30, 42, 46, 50), piles=[(31, 0, 50), (34, 1, 50), (40, 0, 50)]),
            dict(kind='end', x=(43, 51, 61), eave=(35, 36, 37), floor=(48, 48, 48), ridge=((47, 29), (57, 30)),
                 paint='va_tangier_cream', roof='va_tangier_roof', lit=8.4, dim=2.5, slope=4.8, how='level', seed=4, stout=True,
                 doors=[(45, 40, 3, 8)],
                 reach=20, deck=(41, 63, 48, 55), piles=[(42, 0, 55), (47, 1, 55), (54, 1, 55), (61, -1, 55)]),
        ],
        planks=[(18, 22, 43, 44), (29, 32, 45, 46), (38, 42, 47, 48)],
        window=(54, 40, 3, 4),
        bars=[(33, 54, 3, 6.4, False), (54, 58, 3, 6.6, True), (55, 60, 3, 6.0, True)],
        gone=43, shade=31, skiff=(-2, 49), dock=(30, 61), cat=(17, 60),
        pots=[(0, 55, 'va_tangier_pot_green', 1), (7, 55, 'va_tangier_pot_yellow', -1),
              (-1, 50, 'va_tangier_pot_yellow', -1), (6, 50, 'va_tangier_pot_rust', 1),
              (-2, 45, 'va_tangier_pot_rust', 1), (4, 45, 'va_tangier_pot_green', -1),
              (1, 40, 'va_tangier_pot_yellow', -1)],
        floats=[(12, 56, 'va_lamp'), (4, 51, 'va_white')]),
}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'channel')


if __name__ == '__main__':
    skies = {'evening': [(y, ramp('va_tangier_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:26, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
