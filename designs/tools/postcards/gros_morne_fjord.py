"""gros-morne-fjord: a tiny tour boat between the sheer walls of Western Brook Pond, its waterfalls blowing away to mist, for the Newfoundland and Labrador series.

The picture. A summer's day on a freshwater fjord cut into a flat plateau, the sun on the left. The left walls stand in deep blue-violet shade, the right walls face the sun in warm slate and rosy stone; their flat
green tops overlap one behind another to the place where the water bends away, and the sky is a notch between them. Two thin falls drop from the rim of the shaded walls, a white thread at first, then a veil that
leans with the breeze and fades out long before the water. Heath clings to cracks, a steep fan of grown-over rubble stands at the sunlit wall's foot. The water lies flat: a level far end, shores that come toward
us in level steps, and level bands from pale to deep blue, with a lane of sky between the violet of the one wall and rosy pieces of the other. On it a white open-topped tour boat, nine
pixels long, with three passengers as dots of colour and a long soft V behind it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat): the boat crosses slowly from shade to sun; the veils sway once; a patch of brighter sun drifts along the sunlit walls from the bend
toward us; one gull turns against the shade.

How the loop closes: the boat moves 2 px a pose, 64 px in 32 poses, so the next one enters as it leaves; the falls slide 2 px a pose in a run of 16; the sway, the gull and the light each take one whole loop.

The face. The walls keep to the side columns above row 26, so that clock and date lie on plain sky, and the lower headlands close the notch below. Where 'free' is 0 (x 10-54 above row 28) nothing changes.

Helpers of this design: wall (a sheer headland from an outline and hand-laid ribs, its faces broken into slabs, heath in the cracks, grass on the flat top), rubble (a grown-over fan), fall (a thread that turns to
mist, its tone taken from its thickness on a ramp that begins at the wall's own blue), sunlight (a drifting patch, added in steps), boat, wake, gull.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'gros-morne-fjord'
FRAMES, SPEED = 48, 200
META = {"title": "Western Brook Pond", "category": "nature",
        "description": "A small boat glides between the sheer walls of Western Brook Pond in Newfoundland, waterfalls turning to mist on the way down. "
                       "#newfoundland #fjord #pixelart"}
TEXT = ('#4C0C1E', '#0A2460')         # the series' day pair: a clock in shaded house red, a date in iceberg cobalt
TEXT_MIN_LUMA = 0.30                  # the least relative luminance of any pixel behind it

# Ramps, shadow .. full light, 11 steps (0-10): the series' own, then this design's
pk.register_ramps({
    # sunrise and clear day sky: cool blue (0-2), ice blue (3-4), pale rose (5-6), peach (7-8), soft gold (9-10)
    'nl_sky': pk.make_ramp(['#6099DA', '#86B6E8', '#BCD8F0', '#F0D6DC', '#FFCCA4', '#FFEAB0']),
    # fog, silver and not grey: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    # summer green, grass and low heath: deep teal (0-2), green (3-4), fresh green (5-6), yellow-green (7-8), sunlit (9-10)
    'nl_green': pk.make_ramp(['#0E3C50', '#1C6850', '#3C944C', '#80BC50', '#C8DC6C', '#F8F2A8']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    # plain cool cloth, denim and jackets: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
    # house yellow: umber (0-1), ochre (2-3), mustard (4-5), clear yellow (6-7), pale (8-10)
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    # plain warm cloth, sweaters and oilskin: plum (0-1), rust (2-4), orange ochre (5-6), oat (7-8), cream (9-10)
    'nl_wool': pk.make_ramp(['#3C1C40', '#7C3844', '#C06040', '#E8944C', '#F4CC8C', '#FFF4DC']),
    # the wall in shade: ink blue (0-2), blue-violet (3-5), violet slate (6-7), lilac (8-10)
    'nl_fjord_shade': pk.make_ramp(['#141C4C', '#26346C', '#3E4C8C', '#6470AC', '#98A0CC', '#CCCCE4']),
    # the wall in sun: violet (0-2), plum slate (3-4), rosy stone (5-6), warm stone (7-8), sunlit edge (9-10)
    'nl_fjord_sun': pk.make_ramp(['#3C3C74', '#6C5886', '#A47C8C', '#D4A494', '#F4CCA8', '#FFECC8']),
    # falling water and its mist over the shaded wall: blue-violet (0-2), blue (3-5), silver blue (6-7), white (8-10)
    'nl_fjord_mist': pk.make_ramp(['#2C3A78', '#4860A0', '#7896C8', '#A8C6E2', '#DCEEF6', '#FFFFFC']),
    # still dark water with the walls in it: ink (0-1), deep blue (2-4), slate blue (5-6), lilac rose (7-8), pale (9-10)
    'nl_fjord_water': pk.make_ramp(['#0C1A40', '#163462', '#245684', '#4E80A8', '#98A8C4', '#F0D8CC']),
    # the lane of sky in the water: deep blue (0-2), mid blue (3-5), pale blue (6-8), the far end's shine (9-10)
    'nl_fjord_lane': pk.make_ramp(['#163462', '#245684', '#3C74AE', '#6CA0D4', '#A0C8EA', '#D4E8F4']),
})
FINE = ('nl_sky',)                    # ramps laid in quarter steps; the others in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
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


def sky(T, stops, glow=None, ramp='nl_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


# ---- the walls

def lines_at(lines):
    """Hand-laid lines of (column, row) points from a rim down to the water: the column of each at every row."""
    return [np.interp(np.arange(N), [r for _, r in pts], [c for c, _ in pts]) for pts in lines]


def wall(T, W):
    """One headland: W['outline'] its corners; W['ribs'] hand-laid lines from rim to foot, each with the tone of the face to its right, so that every face leans its own way; faces break into long slabs, one tone each,
    with slanting breaks; W['ledges'] short tilted ledges, a lit lip over a dark row, green hanging on them; W['cap'] rows of grass on the flat top."""
    on = poly(W['outline'])
    ramp, seed = W['ramp'], W.get('seed', 1)
    at = lines_at([r[0] for r in W['ribs']])
    tone = np.full((N, N), float(W['base']))
    part = np.zeros((N, N))
    near = np.full((N, N), 99.0)
    rows = YY.astype(int)
    for i, (_, t) in enumerate(W['ribs']):
        block = np.floor((YY + 5 * i) / (5 + i % 3))
        edge = at[i][rows] + np.round(1.5 * (_hash(block, i, seed) - 0.5)) * (i > 0)
        right = XX >= edge - 0.01
        tone, part = np.where(right, t, tone), np.where(right, i + 1, part)
        near = np.where(right, XX - edge, near)
    long = 6 + np.floor(6 * _hash(part, 0, seed))
    cut = np.floor((YY + 0.7 * XX * np.where(_hash(part, 1, seed) > 0.5, 1, -1) + 20 * _hash(part, 2, seed) + 64) / long)
    s = tone + W.get('rough', 1.5) * (_hash(part, cut, seed + 3) - 0.5)
    T.put(on, ramp, whole(s, 2))
    top = np.where(on.any(0), on.argmax(0), N)
    for x0, y0, wide, fall_, g in W.get('heath', ()):      # heath in a crack: a broken line of small tufts falling one way, each lit on top, some hanging a row lower
        for i in range(wide):
            x, y = x0 + i, y0 + int(math.floor(fall_ * i + 0.5 + 0.8 * (_hash(i // 2, y0, 3) - 0.5)))
            if not (0 <= x < N and 0 <= y < N - 2 and on[y, x]) or _hash(i // 3, y0, 9) < 0.3:
                continue
            T.dot(x, y, 'nl_green', g + 0.9 * (_hash(i, y0, 4) - 0.4))
            for j in range(1, 1 + int(2.6 * _hash(i, y0, 6))):
                if on[y + j, x]:
                    T.dot(x, y + j, 'nl_green', g - 1.2 * j)
    cap, g, low = W.get('cap', (0, 0, 0))
    if cap:
        deep = cap + (vn(XX, 0 * XX, 2.3, seed) > 0.5) + (vn(XX, 0 * XX, 3.1, seed + 7) > 0.68)
        T.put(on & (YY < top + deep) & (top <= low), 'nl_green', whole(g + 1.4 * (YY == top) - 0.7 * (YY - top - 1), 2))
    return on


def rubble(T, pts, g, ramp, light, seed=3):
    """A steep fan of rubble under a wall, grown over: tufts lit on the upper left, stones showing between them."""
    on = poly(pts)
    a = vn(XX + 0.6 * YY, YY, 2.6, seed)
    b = vn(XX + 1 + 0.6 * YY, YY + 1, 2.6, seed)
    T.put(on, 'nl_green', whole(np.clip(g + 4.0 * (b - a) + 1.6 * (vn(XX, YY, 6, seed + 1) - 0.5), 0.5, 8.5), 1))
    stone = on & (vn(XX, 1.4 * YY, 2.1, seed + 9) > 0.74) & ((YY < 48) | (XX < 40))
    T.put(stone, ramp, whole(light + 1.5 * (~np.roll(stone, 1, 0)), 1))


# ---- falling water

def fall(T, F, p, shown):
    """A thin fall: a notch in the rim where a stream comes to the edge, a white thread, then a veil that widens, leans with the breeze, parts into wisps and is gone long before the water. Its tone comes from its
    thickness, so that it fades into the wall's own blue; its threads slide 2 px a pose in a run of 16."""
    x0, y0 = F['at']
    d = YY - y0
    u = np.clip(d / F['long'], 0, 1)
    sway = np.round(F['sway'] * np.sin(2 * math.pi * (p / BEATS - 0.45 * u + F['phase'])) * ease((u - 0.3) / 0.6))
    jog = np.interp(d, *F['jog'])
    mid = x0 + np.round(jog) + F['lean'] * ease(u) ** 1.6 + sway
    half = 0.6 + F['wide'] * ease((u - 0.12) / 0.88)
    off = (XX - mid) / half
    lane = np.round(XX - mid)
    strand = vn(lane * 1.0, 0.11 * d - 0.35 * lane, 1.3, F['seed'])            # long strands that lean outward as they part
    run = np.cos(2 * math.pi * ((YY - 2 * p + np.floor(16 * _hash(lane, 2, 4))) % 16) / 16)
    body = np.clip(1.25 - np.abs(off) ** 1.7, 0, 1)
    open_ = ease((u - 0.08) / 0.4)
    thick = body * np.interp(u, [0, 0.2, 0.4, 0.6, 0.8, 1], [1, 0.95, 0.8, 0.6, 0.4, 0.1]) * (1 - open_ * (0.95 - 1.15 * strand))
    thick = thick + 0.07 * run * ease(u * 4) * (thick > 0.2)
    soft = 0.36 * np.exp(-((XX - mid - 0.5 * F['wide']) / (0.95 * F['wide'] + 0.5)) ** 2 - ((u - 0.72) / 0.2) ** 2) * (0.6 + 0.8 * vn(XX - sway, YY, 3.0, F['seed'] + 3))
    thick = np.maximum(thick, soft)                                            # and the last of it hangs as one soft breath of mist
    on = (d >= 0) & (u < 1) & (thick > 0.13) & shown
    T.put(on, F['ramp'], whole(np.clip(10.0 * thick - 0.6, 0.5, 9.8), 1))
    for dx, dy, step in F['source']:
        T.dot(x0 + dx, y0 + dy, 'nl_fjord_mist', step)


def sunlight(P, p, free):
    """The steps a patch of brighter sun adds to the sunlit walls: a soft slanting band that drifts once a loop from the fjord's bend toward us, gone before it starts again."""
    a, b = P['sun']
    u = p / BEATS
    far = (XX - 0.28 * (YY - 30)) - (a + (b - a) * u)
    return 1.5 * np.exp(-(far / 5.0) ** 2) * math.sin(math.pi * u) ** 0.6 * free


# ---- what is alive, drawn by hand

# an open-topped tour boat going right: w white rail and cabin, b coloured stripe, d hull in shade, k dark; h j heads, r y c n jackets
BOAT = ['......ww.',
        'h...j.ki.',
        'r.y.c.ww.',
        'wwwwwwwww',
        'bbbbbbbb.',
        '.ddddddd.']
BOAT_INKS = dict(w=('nl_white', 9.4), i=('nl_white', 7.0), b=('nl_red', 5.4), d=('nl_white', 2.4), k=('nl_denim', 5.0), h=('nl_skin', 8.4), j=('nl_skin', 6.4), r=('nl_red', 6.0), y=('nl_yellow', 6.4), c=('nl_denim', 7.4))


def boat(T, x, y, p):
    """The boat, its lowest row on row y, a dark line where it sits in the water and its reflection in pieces."""
    for i in range(1, 8):
        T.dot(x + i, y + 1, 'nl_fjord_water', 0.2)
    sway = int(round(math.sin(2 * math.pi * p / 16)))
    for row, a, b, name, step in ((2, 1, 4, 'nl_white', 3.6), (2, 5, 8, 'nl_white', 4.2), (3, 3, 7, 'nl_red', 3.2), (4, 5, 8, 'nl_white', 2.4)):
        for i in range(a, b):
            T.dot(x + i + (sway if row > 2 else 0), y + row, name, step)
    T.sprite(BOAT, x, y, BOAT_INKS)


def wake(T, x, y, wet, long=30):
    """The long soft V behind the boat: two thin arms that part slowly, brightest at the stern, and a short thread of foam between them."""
    for i in range(1, long):
        light = 1 - i / long
        up, down = int(round(0.13 * i)), int(round(0.22 * i))
        for row, lift in ((y - up, 4.8 * light), (y + down, 5.4 * light)):
            q = x - i
            if 0 <= q < N and 0 <= row < N and wet[row, q] and lift > 0.8:
                if T.names[T.name[row, q]] == 'nl_fjord_lane':
                    T.step[row, q] = min(9.5, T.step[row, q] + 0.9 * lift)
                else:
                    T.dot(q, row, 'nl_fjord_water', 3.2 + lift)
        if i < 6:
            T.dot(x - i, y, 'nl_fjord_water', 9.4 - 0.6 * i)


# a gull far off against the shade, 5 px across: w white, g the wing turned from the light
GULL = {'up': ['g...w', '.gww.', '..w..'],
        'mid': ['gg...', '.gwww', '..w..'],
        'down': ['.gw..', 'g.www', '.....']}
GULL_INKS = dict(w=('nl_white', 9.0), g=('nl_white', 5.4))


def gull(T, ring, p):
    """One gull turning once a loop on a small tilted ring."""
    x, y, rx, ry = ring
    a = 2 * math.pi * (p / BEATS + 0.1)
    b = a + 2 * math.pi / BEATS
    T.sprite(GULL[('up', 'mid', 'mid', 'down', 'mid', 'mid', 'mid', 'mid')[p // 2 % 8]], int(round(x + rx * math.cos(a))), int(round(y + ry * math.sin(a))), GULL_INKS, flip=math.cos(b) < math.cos(a))


# ---- the picture

FREE = np.clip(np.maximum(np.maximum(9 - XX, XX - 54), YY - 27) / 4.0, 0, 1)       # on the face: 0 where nothing may change, 1 a few pixels away from it
LEFT_FAN, RIGHT_FAN = ('nl_fjord_shade', 4), ('nl_fjord_sun', 6)
PLAN = {
    True: dict(
        free=np.ones((N, N)), sun=(34, 72),
        sky=[(0, 0.0), (10, 1.0), (20, 2.5), (28, 4.5), (34, 6.0)],
        walls=[
            # the far wall where the water bends away
            dict(outline=[(20, 56), (20, 23), (27, 22.6), (33, 23.4), (37, 22.8), (46, 24), (46, 56)], ramp='nl_fjord_shade', base=7.8, rough=0.8, seed=4,
                 ribs=[([(28, 22), (29, 44)], 8.4), ([(31, 22), (30, 44)], 7.4), ([(34, 22), (35, 44)], 8.2), ([(38, 22), (38, 44)], 7.6)]),
            # the third headland on the right, far off in the sun
            dict(outline=[(41, 56), (40.6, 42), (39.6, 36), (39, 30), (38.6, 25), (39.6, 21.6), (48, 20.6), (48, 56)], ramp='nl_fjord_sun', base=5.2, rough=0.8, seed=5,
                 ribs=[([(38, 21), (39, 44)], 6.6), ([(41, 21), (41.4, 44)], 5.0)]),
            # the second headland on the right, in the sun
            dict(outline=[(43, 56), (42.6, 44), (42, 35), (42, 30), (42.4, 20), (43, 15.4), (45, 13.8), (52, 13.4), (64, 13), (64, 56)], ramp='nl_fjord_sun', base=6.4, rough=1.2, seed=6, cap=(1, 5.0, 15),
                 ribs=[([(42, 14), (42, 45)], 7.4), ([(44.6, 14), (44, 45)], 5.6), ([(46, 14), (45.6, 28), (45, 45)], 4.0)], heath=[(42, 28, 4, 0.5, 4.2)]),
            # the second headland on the left, in shade
            dict(outline=[(0, 56), (0, 11), (20, 11.4), (27, 12), (28.6, 14), (28.6, 24), (29, 33), (29.4, 40), (30, 44), (30, 56)], ramp='nl_fjord_shade', base=4.6, rough=1.2, seed=8, cap=(1, 2.8, 13),
                 ribs=[([(20, 13), (23, 45)], 4.2), ([(23.6, 13), (25.6, 45)], 5.2), ([(27, 12), (28.6, 30), (30, 45)], 6.4)], heath=[(27, 24, 4, 0.5, 2.6)]),
            # the great wall on the right, in full sun
            dict(outline=[(47, 58), (46.6, 40), (46.4, 33), (46.4, 27), (47.6, 21), (47.4, 12), (48.6, 5), (50.4, 2.6), (56, 2.2), (64, 1.6), (64, 58)], ramp='nl_fjord_sun', base=7.4, rough=2.0, seed=12, cap=(1, 6.2, 3),
                 ribs=[([(48, 2), (47, 20), (44, 50)], 8.2), ([(50, 2), (50.6, 12), (49, 24), (48, 50)], 6.2), ([(52.4, 2), (53, 14), (51, 30), (50, 50)], 8.2), ([(56.4, 2), (56, 20), (54, 34), (54, 50)], 3.4),
                       ([(58, 2), (58.6, 12), (57, 26), (56, 50)], 6.2), ([(60, 2), (61, 14), (60, 30), (60, 50)], 8.2), ([(63, 2), (63, 50)], 5.4)],
                 heath=[(52, 17, 4, 0.5, 5.0), (58, 12, 6, 0.6, 5.0), (46, 26, 9, 0.35, 5.0), (57, 31, 4, 0.5, 4.8), (61, 35, 3, 0.4, 4.8)]),
            # the great wall on the left, in deep shade
            dict(outline=[(0, 58), (0, 3.4), (7, 3.6), (8, 4.6), (9.6, 4.6), (10.4, 3.8), (16, 4.4), (19.4, 5), (21, 7), (21.6, 12), (21.4, 19), (23, 28), (23.4, 36), (24, 43), (24, 58)], ramp='nl_fjord_shade', base=2.4,
                 rough=1.5, seed=21, cap=(1, 3.0, 6),
                 ribs=[([(2, 4), (3, 52)], 3.2), ([(5.6, 4), (5, 28), (6, 52)], 1.8), ([(14, 4), (15, 28), (16, 52)], 2.8), ([(17, 4), (18.6, 28), (21, 52)], 2.0), ([(19.4, 4), (21, 28), (24, 52)], 4.2)],
                 heath=[(0, 13, 5, 0.5, 2.2), (14, 14, 7, 0.45, 2.4), (15, 29, 8, 0.4, 2.2), (0, 35, 6, 0.4, 2.0)])],
        fans=[([(41, 45), (46, 43.4), (50, 36), (54, 40), (59, 42.6), (64, 44), (64, 58), (41, 58)], 4.6) + RIGHT_FAN, ([(0, 45), (7, 44), (13, 46), (19, 44.4), (23, 44.6), (26, 43.2), (29, 44.4), (30, 45.4), (30, 58), (0, 58)], 1.8) + LEFT_FAN],
        shore=[(0, 24, 48), (24, 30, 46), (30, 41, 44), (41, 48, 45), (48, 64, 49)],
        tongues=[([(0, 47), (5, 48), (10, 50), (14, 51), (14, 53), (0, 53)], 2.2) + LEFT_FAN, ([(64, 47.6), (60, 48.6), (56, 50), (53, 51), (53, 52), (64, 52)], 5.0) + RIGHT_FAN],
        falls=[dict(at=(9, 4), long=39, wide=5.0, lean=5.0, sway=1.6, phase=0.0, seed=35, ramp='nl_fjord_mist', jog=([0, 5, 6, 12, 13, 64], [0, 0, 1, 1, 0, 0]), source=[(-1, 0, 6), (-2, 0, 4)], on=5),
               dict(at=(25, 12), long=24, wide=2.2, lean=1.6, sway=1.0, phase=0.4, seed=71, ramp='nl_fjord_mist', jog=([0, 7, 8, 64], [0, 0, 1, 1]), source=[(-1, 0, 6)], on=3)],
        boat=(27, 58), gull=(22, 41, 3, 2)),
    False: dict(
        free=FREE, sun=(34, 72),
        sky=[(0, 0.0), (12, 0.75), (24, 2.25), (30, 4.0), (36, 6.0)],
        walls=[
            dict(outline=[(16, 56), (16, 31.4), (24, 31), (31, 31.6), (37, 31), (46, 32), (46, 56)], ramp='nl_fjord_shade', base=7.8, rough=0.8, seed=4,
                 ribs=[([(28, 30), (29, 44)], 8.4), ([(31, 30), (30, 44)], 7.4), ([(34, 30), (35, 44)], 8.2), ([(38, 30), (38, 44)], 7.6)]),
            dict(outline=[(41, 56), (40.6, 42), (39.6, 37), (39, 33), (39.6, 29), (48, 28.4), (48, 56)], ramp='nl_fjord_sun', base=5.2, rough=0.8, seed=5,
                 ribs=[([(38, 28), (39, 44)], 6.6), ([(41, 28), (41.4, 44)], 5.0)]),
            dict(outline=[(43, 56), (42.6, 44), (42, 38), (42, 32), (42.4, 28), (43.6, 26.4), (52, 26), (64, 26), (64, 56)], ramp='nl_fjord_sun', base=6.4, rough=1.2, seed=6, cap=(1, 5.0, 27),
                 ribs=[([(42, 26), (42, 45)], 7.4), ([(44.6, 26), (44, 45)], 5.6), ([(46, 26), (45.4, 45)], 4.0)]),
            dict(outline=[(0, 56), (0, 26), (16, 26), (23, 26.4), (25, 28), (25.6, 33), (27, 38), (29, 42), (30, 44), (30, 56)], ramp='nl_fjord_shade', base=4.6, rough=1.2, seed=8, cap=(1, 2.8, 27),
                 ribs=[([(17, 26), (21, 45)], 4.2), ([(20.6, 26), (24, 45)], 5.2), ([(23.4, 26), (26, 38), (29, 45)], 6.4)], heath=[(22, 36, 4, 0.5, 2.6)]),
            dict(outline=[(47, 58), (46.6, 41), (46.6, 33), (47.4, 27), (48.6, 21), (48.4, 14), (49.6, 7), (51.4, 4), (57, 3.4), (64, 2.8), (64, 58)], ramp='nl_fjord_sun', base=7.4, rough=2.0, seed=12, cap=(1, 6.2, 5),
                 ribs=[([(49, 2), (48, 20), (44, 50)], 8.2), ([(51, 2), (51.6, 12), (50, 24), (48, 50)], 6.2), ([(53.4, 2), (54, 14), (52, 30), (50, 50)], 8.2), ([(57.4, 2), (57, 20), (55, 34), (54, 50)], 3.4),
                       ([(59, 2), (59.6, 12), (58, 26), (56, 50)], 6.2), ([(61, 2), (62, 14), (61, 30), (60, 50)], 8.2)],
                 heath=[(48, 14, 5, 0.5, 5.0), (58, 12, 6, 0.6, 5.0), (47, 29, 5, 0.35, 5.0), (57, 31, 4, 0.5, 4.8), (61, 35, 3, 0.4, 4.8)]),
            dict(outline=[(0, 58), (0, 3.4), (4, 3.6), (5, 4.6), (6.6, 4.6), (7.4, 3.8), (11, 4.4), (14, 5), (15.4, 7), (16, 12), (15.6, 19), (17.4, 28), (18.4, 36), (21, 41), (24, 46), (24, 58)], ramp='nl_fjord_shade', base=2.4,
                 rough=1.5, seed=21, cap=(1, 3.0, 6),
                 ribs=[([(2, 4), (3, 52)], 1.8), ([(9, 4), (10.4, 28), (12, 52)], 2.8), ([(11.6, 4), (13, 28), (17, 52)], 2.0), ([(14, 4), (15.4, 28), (20, 52)], 4.2)],
                 heath=[(9, 14, 7, 0.45, 2.4), (11, 29, 8, 0.4, 2.2), (0, 35, 5, 0.4, 2.0)])],
        fans=[([(41, 45), (46, 43.4), (50, 36), (54, 40), (59, 42.6), (64, 44), (64, 58), (41, 58)], 4.6) + RIGHT_FAN, ([(0, 45), (7, 44), (13, 46), (19, 44.4), (23, 44.6), (26, 43.2), (29, 44.4), (30, 45.4), (30, 58), (0, 58)], 1.8) + LEFT_FAN],
        shore=[(0, 24, 48), (24, 30, 46), (30, 41, 44), (41, 48, 45), (48, 64, 49)],
        tongues=[([(0, 47), (5, 48), (10, 50), (14, 51), (14, 53), (0, 53)], 2.2) + LEFT_FAN, ([(64, 47.6), (60, 48.6), (56, 50), (53, 51), (53, 52), (64, 52)], 5.0) + RIGHT_FAN],
        falls=[dict(at=(5, 4), long=39, wide=4.6, lean=5.0, sway=1.6, phase=0.0, seed=35, ramp='nl_fjord_mist', jog=([0, 5, 6, 12, 13, 64], [0, 0, 1, 1, 0, 0]), source=[(-1, 0, 6), (-2, 0, 4)], on=5),
               dict(at=(22, 26), long=16, wide=2.0, lean=2.4, sway=1.0, phase=0.4, seed=73, ramp='nl_fjord_mist', jog=([0, 5, 6, 64], [0, 0, 1, 1]), source=[(-1, 0, 6)], on=3)],
        boat=(27, 58), gull=(17, 42, 3, 2)),
}
_STILL = {}


BANDS = [(44, 9.4), (45, 8.4), (46, 7.4), (48, 6.2), (50, 5.0), (53, 4.0), (56, 3.2), (60, 2.4)]       # the sky in the water: (first row, step), pale far off and deep toward us
GLINTS = [(46, 25, 30), (48, 15, 19), (48, 20, 24), (53, 1, 6), (53, 8, 14)]


def water(T, wet, shore):
    """Flat water in level bands, pale at the far end and darker toward us, every edge in it a level dash. On the left the shaded wall as deep violet, on the right deep blue with rosy pieces of the sunlit wall,
    thinning toward us, and between them one lane of reflected sky."""
    for y in range(min(s[2] for s in shore), N):
        far = (y - 44) / 19                                # 0 at the far end, 1 at the panel's edge
        jog = 3 * (_hash(float(y), 1.0, 5) - 0.5) * min(1, far * 5)
        left, right = round(29.6 - 5 * far + jog), round(41.2 + 1.0 * far + 1.4 * jog)
        for x in range(N):
            if not wet[y, x]:
                continue
            slab = _hash(float((x + 3 * (y * 7 % 5)) // 7), float(y), 8)
            row = y + (1 if slab > 0.72 and y > 47 else 0)
            lane = [v for r, v in BANDS if r <= row][-1]
            if left <= x < right:
                T.dot(x, y, 'nl_fjord_lane', lane)
            elif x < left:
                if slab > 0.74 and y % 2:
                    T.dot(x, y, 'nl_fjord_lane', whole(3.0 - 2.6 * far, 2))
                else:
                    T.dot(x, y, 'nl_fjord_shade', whole(2.2 - 1.8 * min(1, far * 1.3) + (0.8 if slab < 0.3 else 0), 2))
            else:
                piece = _hash(float((x + 2 * (y * 5 % 7)) // 4), float(y), 14)
                T.dot(x, y, 'nl_fjord_water', whole(4.8 - 2.8 * min(1, far * 1.4) + (0.8 if slab > 0.6 else 0), 2))
                if y % 2 and piece < 0.74 - 0.42 * far:
                    T.dot(x, y, 'nl_fjord_sun', whole(4.6 - 1.4 * far + (0.6 if piece < 0.25 else 0), 2))
    for y, a, b in GLINTS:                                 # where rock meets water, a thin broken line of light: level, and only on the shaded side
        for x in range(a, b):
            if wet[y, x]:
                T.dot(x, y, 'nl_fjord_lane', 6.0 if y < 48 else 4.6)


def still(art):
    """What never moves: the sky, the walls and the water with the walls in it."""
    if art in _STILL:
        return _STILL[art]
    P, A = PLAN[art], Tones()
    sky(A, P['sky'])
    masks = [wall(A, W) for W in P['walls']]
    for fan in P['fans']:
        rubble(A, *fan)
    for x0, x1, row in P['shore']:
        A.name[(XX >= x0) & (XX < x1) & (YY >= row)] = -1
    wet = A.name < 0
    A.step[wet] = -1
    B = Tones()
    over(B, A)
    water(B, wet, P['shore'])
    for tongue in P['tongues']:                            # low spits in front, level at the water, with water to be seen behind their tips
        rubble(B, *tongue)
        wet &= ~poly(tongue[0])
    uncross(B)
    _STILL[art] = B, wet, [m & ~np.any(masks[i + 1:] + [m & False], axis=0) for i, m in enumerate(masks)]
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, wet, masks = still(art)
    T = Tones()
    over(T, A)
    T.step = np.where((T.name == T.index('nl_fjord_sun')) & (YY < 50), np.minimum(9.8, T.step + sunlight(P, p, P['free'])), T.step)
    q = np.where(P['free'] > 0.99, p, 0)
    for F in P['falls']:
        fall(T, F, q, masks[F['on']])
    gull(T, P['gull'], p)
    x, y = P['boat']
    for lap in (-N, 0, N):
        wake(T, x + lap + 2 * p, y, wet)
    for lap in (-N, 0, N):
        boat(T, x + lap + 2 * p, y, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'boat')


if __name__ == '__main__':
    linear = [((c / 255 + 0.055) / 1.055) ** 2.4 for c in rgb(pk.shade('nl_sky', 0))]
    assert sum(a * b for a, b in zip((0.2126, 0.7152, 0.0722), linear)) >= TEXT_MIN_LUMA       # the darkest sky that can lie behind the text
    skies = {'day': [(y, pk.shade('nl_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
