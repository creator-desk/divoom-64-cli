"""dinosaur-dig: a half-uncovered dinosaur skeleton in a badlands slope, with three diggers, plaster jackets and a shade tent, for a 64x64 LED panel.

The picture. Late morning in the badlands of Alberta. A duck-billed dinosaur lies on its side in a cleared bed of dark clay: a long low head with a flat bill, a curved neck, the row of vertebrae, an arched rib cage, the hip, a strong bent hind
leg and a tail that runs into the striped slope it still lies under. A digger in a straw-coloured hat brushes the ends of its ribs; one in a blue hat kneels at a plaster jacket, a lump of plaster with a strip of burlap round it; a third sits on a
crate under an orange canopy and takes notes. Behind them low clay hills in buff, grey and rust stand under a clear sky. A person is 1.7 m and would stand 11 px tall, so the 50 px of animal that show are about 7.5 m of it. The people, the hills
and the skeleton are invented; its build follows mounted duck-bills from Alberta.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The digger brushes: puffs of dust drift off to the left and the dusty ends of two ribs come up pale. A breath of wind lifts the loose end of the canopy, and the other
digger raises the small jacket and sets it down again. Then the dust settles on the ribs, step by step along the bone's own ramp, until all is as it began.

The face. The hills are low in the middle, so the clock has plain sky, and the tent stands at the right. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: striped (clay hills in level beds), stroke (a bone), skeleton, jacket, tent, digger, dust."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dinosaur-dig'
FRAMES, SPEED = 48, 200
META = {"title": "Dinosaur Dig", "category": "nature",
        "description": "A duck-billed dinosaur lies half uncovered in the striped badlands of Alberta, while diggers brush its bones, wrap plaster jackets and take notes under a shade tent. "
                       "#alberta #dinosaur #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')

# The series' ramps, from the opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear mountain day: strong blue (0-2), azure (3-4), light blue (5-6), pearl (7-8), cream haze over the peaks (9-10)
    'ab_day': pk.make_ramp(['#2E80DE', '#489CEE', '#70BAF8', '#A6D8FA', '#DCF0F6', '#FFF6DC']),
    # clean white cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), white (7-10)
    'ab_cloud': pk.make_ramp(['#78A0DE', '#A4C2EE', '#CEDFF6', '#ECF0F6', '#FFFAF0', '#FFFFFC']),
    # badlands clay, buff: violet (0-1), mauve brown (2-3), tan (4-5), buff (6-7), cream (8-10)
    'ab_clay': pk.make_ramp(['#4A3A72', '#86608A', '#C8927E', '#EEC08A', '#FFE0AE', '#FFF6DA']),
    # badlands clay, grey bentonite: indigo (0-1), slate violet (2-4), grey lilac (5-7), pale (8-10)
    'ab_bentonite': pk.make_ramp(['#242452', '#48487E', '#7674A6', '#A8A2C4', '#D8CEDC', '#FCF0EA']),
    # ironstone beds: wine (0-1), maroon (2-3), rust (4-5), terracotta (6-7), apricot (8-10)
    'ab_iron': pk.make_ramp(['#34163C', '#6C2C46', '#A84C42', '#DA7C50', '#F8B47E', '#FFE6C0']),
    # fossil bone and field plaster: violet shade (0-1), mauve brown (2-3), tan (4-5), bone (6-7), cream (8-10)
    'ab_bone': pk.make_ramp(['#4A3862', '#84607A', '#C2967E', '#ECC89A', '#FFE8C2', '#FFFBEA']),
    # bleached driftwood: plum (0-1), mauve brown (2-3), warm silver (4-6), straw silver (7-8), cream (9-10)
    'ab_drift': pk.make_ramp(['#2E2450', '#68506E', '#A68E8C', '#D6BC9E', '#F4DEB8', '#FFF8E0']),
    # green crop and mown turf: teal (0-1), green (2-4), fresh green (5-6), lime (7-8), pale (9-10)
    'ab_crop': pk.make_ramp(['#0E505C', '#1C7C50', '#4AAA4C', '#92CE54', '#D4EA7A', '#FCFCC2']),
    # weathered grey timber: ink violet (0-1), slate (2-3), silver mauve (4-5), warm silver (6-7), sunlit (8-10)
    'ab_timber': pk.make_ramp(['#22224E', '#4A4672', '#7E7292', '#B2A0A2', '#DECAB2', '#FFF0D6']),
    # honey planks, paddles, gunwales: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'ab_plank': pk.make_ramp(['#321842', '#6A3444', '#A86644', '#DC9C5C', '#FACC90', '#FFF0D0']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'ab_teal': pk.make_ramp(['#10325E', '#127088', '#22A8A4', '#60D6C2', '#B2F0DC', '#F4FEF0']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # ---- this picture's own
    # the cleared bed of damp clay: ink plum (0-1), dark umber (2-3), brown (4-5), dry clay (6-7), dust (8-10)
    'ab_dig_bed': pk.make_ramp(['#2A1838', '#4A2C46', '#70464E', '#A0705E', '#D0A080', '#F2D6AE']),
})
FINE = ('ab_day',)                      # ramps laid in quarter steps; the others in half steps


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


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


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


def sky(T, stops, glow=None, ramp='ab_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='ab_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the badlands

def striped(T, on, spurs, beds, light=0.0, soft=0.0, seed=3):
    """Striped clay slopes on the mask `on`. spurs: far ones first, (column of the crest, its top row, columns it falls away per row on the left, on the right); each is a steep tent, sunny on the left and shaded on the right, and the
    gullies are where two meet. beds: (rows deep, ramp, sunny step, shaded step) from the foot up, counted by panel row so that they run nearly level through all the spurs."""
    total = sum(b[0] for b in beds)
    edges = np.cumsum([0] + [b[0] for b in beds])
    at = np.mod(N - YY + np.round(1.6 * (vn(XX, 0 * XX, 11.0, seed) - 0.5)), total)
    bed = np.clip(np.searchsorted(edges, at, side='right') - 1, 0, len(beds) - 1)
    lit, dark = np.array([b[2] for b in beds], float)[bed], np.array([b[3] for b in beds], float)[bed]
    for k, (x, y, left, right) in enumerate(spurs):
        wob = 1.4 * (vn(YY, 0 * YY + 3 * k, 2.2, seed + k) - 0.5)
        fall = YY - y
        u = XX - x - wob * np.clip(fall / 3, 0, 1)
        here = on & (fall >= 0) & (u >= -left * fall - 0.6) & (u <= right * fall + 0.6)
        s = np.where(u <= 0.5, lit, np.where(u <= 1.6 + 0.35 * right * fall, (lit + dark) / 2, dark)) + light
        s = s * (1 - soft) + 7.0 * soft
        for name in sorted({b[1] for b in beds}):
            T.put(here & np.array([b[1] == name for b in beds])[bed], name, whole(s, 1))


# ---- the skeleton

HEAD = ['.........ooo..',
        '.......ooooop.',
        '....ooooXXoop.',
        '..ooooooXXoopp',
        'oooooooooooopp',
        'oop..rroooopp.',
        '.....oooooop..',
        '...ooppp......']
"""The long low head of a duck-billed dinosaur, facing left: a flat bill that widens at its tip, an eye socket (X), a deep lower jaw with a dark gap above it (r)."""
BOW = (0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 0, 0)                           # how far each rib bows back, row by row; all ribs share it, so they curve evenly


def stroke(T, pts, wide, name, step, on=None):
    """A bone as a tapering stroke: pts (column, row), wide a pair of widths; sampled on a 4 x 4 grid, a pixel is bone where half of it is covered. Returns the mask."""
    P = along(pts, 16)
    w = np.linspace(wide[0], wide[1], len(P)) / 2
    cover = np.zeros((N, N))
    for dy in (-0.375, -0.125, 0.125, 0.375):
        for dx in (-0.375, -0.125, 0.125, 0.375):
            d = np.min(np.hypot(XX[..., None] + dx - P[:, 0], YY[..., None] + dy - P[:, 1]) - w, axis=-1)
            cover += d < 0
    mask = cover >= 8
    if on is not None:
        mask &= on
    T.put(mask, name, step)
    return mask


def skeleton(T, P, bare=0.0):
    """The whole animal on its side. P: its plan (spine, ribs, limbs), hand-laid (column, row) points. bare: how clean the brushed ends of two ribs are, from dusty (0) to pale (1)."""
    bone, bed = 'ab_bone', 'ab_dig_bed'
    for pts, wide, step in P['far']:
        stroke(T, pts, wide, bone, step)
    spine = along(P['spine'], 24)
    for x, deep in P['ribs']:                                         # the ribs: one pixel a row, all bowing alike
        top = math.floor(float(np.interp(x, spine[:, 0], spine[:, 1])) + 0.5) + 1
        for r in range(deep):
            q = x + BOW[int(r * len(BOW) / P['deepest'])]
            T.dot(q + 1, top + r, bed, 1.8)
            T.dot(q, top + r, bone, 8.2 if r < 0.6 * deep else 7.2)
            if r >= dict(P['dusty']).get(x, 99):                       # still under a film of dust, until it is brushed
                T.dot(q, top + r, bone, 4.4 + 4.6 * bare)
    for pts, wide, step in P['near']:
        m = stroke(T, pts, wide, bone, step)
        low = m & ~np.roll(m, -1, axis=0)
        T.put(low, bone, step - 2.2)
    for k in range(len(spine)):                                       # the row of vertebrae, two deep
        x, y = spine[k]
        T.dot(math.floor(x + 0.5), math.floor(y + 0.5) + 1, bone, 5.6)
    for k in range(len(spine)):
        x, y = spine[k]
        x = math.floor(x + 0.5)
        T.dot(x, math.floor(y + 0.5), bone, 8.6 if x % 2 else 7.2)
    for x in range(*P['thorns']):                                     # the spines along the back
        if x % 2 == 0:
            y = float(np.interp(x, spine[:, 0], spine[:, 1]))
            T.dot(x, math.floor(y + 0.5) - 1, bone, 6.6)
    ink = dict(o=(bone, 8.6), p=(bone, 6.4), X=(bed, 0.4), r=(bed, 0.8))
    T.sprite(HEAD, *P['head'], ink)


# ---- the diggers, their jackets and their tent

DIGGERS = {
    'brush': ['..HHH....', '.HHHHH...', '..seh....', '..ssh....', '...sc....', '..cccd...', '..cccd...', '..cccd...', '..tttq...', '..tttq...', '..ttqqquu'],
    'wrap': ['..HHH....', '.HHHHH...', '..seh....', '..ssh....', '...sc....', '..cccd...', '..ccccd..', '...cccd..', '...tttq..', '...tttq..', '...ttqqqu'],
    'write': ['..HHH...', '.HHHHH..', '..seh...', '..ssh...', '...sc...', '..cccd..', '..cccd..', '..cccd..', '.ttttt..', '.tqkkk..', 'uu.lkl..'],
}
LOOKS = {
    'brush': dict(H=('ab_yellow', 8.4), h=('ab_fur', 0.6), s=('ab_skin', 4.4), e=('ab_skin', 1.6), c=('ab_teal', 6.0), d=('ab_teal', 3.6), z=('ab_teal', 5.0), t=('ab_denim', 2.6), q=('ab_denim', 1.4), u=('ab_fur', 3.4)),
    'wrap': dict(H=('ab_denim', 5.6), h=('ab_fur', 4.4), s=('ab_skin', 8.2), e=('ab_skin', 4.4), c=('ab_red', 5.4), d=('ab_red', 3.0), z=('ab_red', 4.6), t=('ab_timber', 3.4), q=('ab_timber', 2.2), u=('ab_fur', 2.0)),
    'write': dict(H=('ab_crop', 3.0), h=('ab_fur', 0.8), s=('ab_skin', 6.6), e=('ab_skin', 3.0), c=('ab_plum', 6.0), d=('ab_plum', 3.6), z=('ab_plum', 5.0), t=('ab_denim', 2.8), q=('ab_denim', 1.6), u=('ab_fur', 2.4), k=('ab_plank', 6.0), l=('ab_plank', 3.0)),
}


def digger(T, x, foot, who, arm, light=0.0):
    """One of the three diggers, the feet on row `foot`, all facing left; arm: (column from x, row from the sprite's top, letter) pixels laid over the body: sleeve z, skin s, and what the hand holds."""
    rows, ink = DIGGERS[who], dict(LOOKS[who], w=('ab_red', 5.6), v=('ab_fur', 7.4), g=('ab_fur', 5.4), b=('ab_white', 8.0), f=('ab_steel', 8.4), n=('ab_plank', 3.6))
    T.sprite(rows, x, foot, ink, light=light)
    for i, j, ch in arm:
        T.dot(x + i, foot - len(rows) + 1 + j, ink[ch][0], ink[ch][1] + light)


JACKETS = {
    'big': ['...oobbo......', '..ooobaoooo...', '.oooobaoobbop.', 'ooooobboobaopp', 'oooooabopbbppq', 'opooobboppabqq', 'pppppabqqqbaqr', '.xxxxxxxxxxxx.'],
    'mid': ['..ooobbo..', '.oooobaoo.', 'ooooobbopp', 'oopoobappq', 'ppppqbaqqr', '.xxxxxxxx.'],
}
JACKET_INK = dict(o=('ab_white', 8.0), p=('ab_white', 4.6), q=('ab_white', 3.4), r=('ab_white', 2.4), b=('ab_drift', 5.6), a=('ab_drift', 3.8), x=('ab_dig_bed', 1.8))
PAIL = ['vvvvv', 'mnnno', 'mnnno', '.nno.']
PAIL_INK = dict(v=('ab_white', 8.0), m=('ab_denim', 6.4), n=('ab_denim', 4.6), o=('ab_denim', 2.8))


def jacket(T, x, foot, size, up=0):
    """A plaster jacket round a bone: a rounded, uneven lump of plaster with strips of burlap round it; up: rows it is lifted, its shadow staying on the ground."""
    rows = JACKETS[size]
    T.sprite(rows[-1:], x, foot, JACKET_INK)
    T.sprite(rows[:-1], x, foot - 1 - up, JACKET_INK)


def tent(T, P, lift=0):
    """The shade tent: a gently pitched canopy on four thin poles, spaced alike on both sides, that stop under its edge. lift: rows the loose right end rises in the wind."""
    x, y, wide = P
    for dx, foot, s in ((4, 13, 5.6), (wide - 5, 13, 5.6), (1, 15, 3.0), (wide - 2, 15, 3.0)):
        for r in range(4, foot):
            T.dot(x + dx, y + r, 'ab_steel', s)
    for i in range(wide):
        far = min(i, wide - 1 - i)
        up = lift if i >= wide - 6 else 0
        roof = y + (3 if far < 2 else 2 if far < 4 else 1 if far < 7 else 0)
        for r in range(roof - (up if far < 2 else 0), y + 4 - up):
            T.dot(x + i, r, 'ab_orange', 7.0 if i < 0.42 * wide - 0.8 * (r - y) + 1 else 5.4)
        T.dot(x + i, y + 4 - up, 'ab_orange', 3.4)


def dust(T, P, p):
    """The puff the brush raises: three soft balls of unlike size that drift off to the left, swell and wear into holes. It lies on the dark clay and the ground only, so the bones stay whole."""
    here = np.isin(T.name, [T.index('ab_dig_bed'), T.index('ab_clay')]) & (YY > P['bed_top'])
    x0, y0 = P['tip']
    for i, (first, big, dx, dy) in enumerate(((5, 1.1, -1.0, 0.8), (8, 1.5, -1.6, 0.0), (12, 1.0, -0.6, 1.2))):
        age = p - first
        if 0 <= age < 10:
            r = big * (0.9 + 0.36 * math.sqrt(age))
            u, v = (XX - x0 - dx + 1.2 * age) / (1.2 * r), (YY - y0 - dy + 0.10 * age) / r
            d = np.hypot(u, v) + 0.45 * (vn(XX + age, YY, 2.3, 41 + i) - 0.5) + 0.11 * max(0, age - 3) * (0.3 + 1.6 * vn(XX + age, YY, 1.4, 30 + i))
            own = -0.6 * u - 0.8 * v
            T.put(here & (d < 1), 'ab_dig_bed', np.where(own > 0.10, 8.0, 6.8) - 0.28 * age)


# ---- the picture

BEDS = ((2, 'ab_clay', 7.4, 3.6), (1, 'ab_iron', 5.8, 3.0), (2, 'ab_bentonite', 6.8, 3.2), (3, 'ab_clay', 8.2, 4.2), (1, 'ab_bentonite', 5.6, 2.8), (1, 'ab_iron', 6.4, 3.2), (2, 'ab_bentonite', 7.6, 3.6))


PLAN = {
    True: dict(
        sky=[(0, 0.25), (6, 1.5), (12, 3.8), (18, 6.0)],
        clouds=((((6, 5, 3.0), (11, 4, 4.0), (16, 6, 2.8)), 7),),
        far=((4, 13, 1.6, 1.7), (15, 10, 1.4, 1.8), (26, 12, 1.7, 1.5), (37, 9, 1.5, 1.6), (49, 13, 1.7, 1.8), (62, 11, 1.6, 1.6)),
        near=((0, 11, 1.0, 1.0), (10, 17, 0.8, 0.9), (20, 15, 0.8, 1.0), (31, 18, 0.9, 0.9), (41, 16, 0.9, 1.0), (52, 19, 0.9, 0.9), (63, 17, 0.9, 0.9)),
        top=26, bed_top=30,
        bed=((-2, 31), (4, 28.5), (12, 27.5), (24, 26.5), (40, 26), (66, 26), (66, 55), (44, 56), (30, 55), (16, 54), (-2, 53)),
        bank=((44, 24), (50, 23), (57, 22.5), (66, 22), (66, 52), (62, 50), (59, 45), (56, 41), (54, 37), (51, 34), (50, 30), (46, 27)),
        rubble=((53, 45.5, 1.4), (51, 40.5, 1.0)),
        bones=dict(
            head=(2, 38), spine=((15, 35), (16.5, 39), (19, 40.5), (22, 38.4), (26, 34), (31, 31.6), (36, 31.6), (41, 33), (48, 34.6), (60, 36)),
            ribs=((24, 11), (27, 13), (30, 13), (33, 12), (36, 9)), deepest=13, dusty=((24, 6), (27, 8)), thorns=(22, 60),
            far=((((40, 37), (44, 42), (48, 46)), (2.0, 1.6), 4.6),),
            near=((((23, 39.5), (21, 45)), (2.2, 1.8), 8.0), (((21, 45), (15.5, 48)), (1.8, 1.4), 8.0), (((15.5, 48), (12.5, 48.6)), (1.8, 1.0), 7.4),
                  (((38, 34), (43, 34.4)), (3.4, 2.6), 8.4), (((41, 35.5), (37.5, 43)), (3.2, 2.8), 8.4), (((37.5, 43), (44, 48.5)), (2.8, 2.0), 8.2), (((44, 48.5), (41, 52)), (2.0, 2.0), 8.2), (((41, 52), (37, 52.6)), (1.8, 1.2), 8.2)),
        ),
        jacket=(0, 61, 'big'), small=(43, 62, 'mid'), pail=(16, 61), tip=(24, 50),
        brusher=(28, 61), wrapper=(53, 62), writer=(51, 24), tent=(43, 8, 20),
    ),
    False: dict(
        sky=[(0, 1.9), (8, 2.2), (16, 3.0), (22, 4.4), (28, 6.4)],
        clouds=(),
        far=((1, 21, 1.5, 1.6), (12, 26, 1.6, 1.8), (24, 25.6, 1.7, 1.5), (36, 26, 1.5, 1.6), (49, 22, 1.5, 1.6), (62, 20, 1.6, 1.6)),
        near=((-1, 19, 0.9, 1.0), (9, 27, 0.9, 0.9), (20, 28, 0.8, 1.0), (31, 27.6, 0.9, 0.9), (41, 28, 0.9, 1.0), (52, 26, 0.9, 0.9), (63, 24, 0.9, 0.9)),
        top=32, bed_top=36,
        bed=((-2, 36), (4, 34.5), (12, 33.4), (24, 32.6), (40, 32), (66, 32), (66, 57), (44, 58), (30, 57), (16, 56), (-2, 55)),
        bank=((44, 31), (50, 30), (57, 29.5), (66, 29), (66, 54), (62, 52), (59, 48), (56, 45), (53, 41), (50, 38.4), (49, 35), (46, 33)),
        rubble=((53, 48.5, 1.4), (50, 44, 1.0)),
        bones=dict(
            head=(2, 42), spine=((15, 39), (16.5, 42.4), (19, 43.6), (22, 41.8), (25, 38.6), (30, 36.6), (35, 36.6), (40, 37.6), (47, 39), (58, 40)),
            ribs=((23, 9), (26, 11), (29, 11), (32, 10), (35, 8)), deepest=11, dusty=((23, 5), (26, 7)), thorns=(21, 58),
            far=((((39, 41), (43, 45), (46, 48)), (2.0, 1.6), 4.6),),
            near=((((22, 42.6), (20, 47)), (2.2, 1.8), 8.0), (((20, 47), (15, 49.4)), (1.8, 1.4), 8.0), (((15, 49.4), (12.5, 49.8)), (1.8, 1.0), 7.4),
                  (((37, 38.6), (42, 39)), (3.4, 2.6), 8.4), (((40, 40), (36.8, 46.2)), (3.2, 2.8), 8.4), (((36.8, 46.2), (43, 50.6)), (2.8, 2.0), 8.2), (((43, 50.6), (40, 53.4)), (2.0, 2.0), 8.2), (((40, 53.4), (36.4, 54)), (1.8, 1.2), 8.2)),
        ),
        jacket=(0, 63, 'big'), small=(43, 63, 'mid'), pail=(15, 63), tip=(23, 52),
        brusher=(27, 63), wrapper=(53, 63), writer=(55, 31), tent=(46, 15, 18),
    ),
}
# what each digger does, pose by pose of the 32 in a loop
BRUSHING = {**{p: 'left' for p in (4, 5, 8, 9, 12, 13)}, **{p: 'right' for p in (6, 7, 10, 11, 14)}}
LIFTING = {15: 1, 16: 2, 17: 2, 18: 2, 19: 2, 20: 2, 21: 1}                 # rows the small jacket is off the ground
FLAP = {12: 1, 13: 1, 14: 1, 17: 1, 18: 1}                                # the wind under the canopy's loose end
WRITING = (1, 2, 5, 6, 23, 24, 27, 28)
ARMS = {
    'brush': {'rest': ((1, 6, 'z'), (0, 6, 'z'), (-1, 5, 'z'), (-1, 4, 's'), (-2, 3, 'w'), (-2, 2, 'w'), (-3, 1, 'f'), (-4, 0, 'v'), (-3, 0, 'g'), (-4, -1, 'v'), (-3, -1, 'g')),
              'left': ((1, 6, 'z'), (0, 5, 'z'), (-1, 5, 'z'), (-2, 4, 's'), (-3, 3, 'w'), (-3, 2, 'w'), (-4, 1, 'f'), (-5, 0, 'v'), (-4, 0, 'g'), (-5, -1, 'v'), (-4, -1, 'g')),
              'right': ((1, 6, 'z'), (0, 6, 'z'), (0, 5, 'z'), (-1, 4, 's'), (-1, 3, 'w'), (-2, 2, 'w'), (-2, 1, 'f'), (-3, 0, 'v'), (-2, 0, 'g'), (-3, -1, 'v'), (-2, -1, 'g'))},
    'wrap': {0: ((2, 6, 'z'), (1, 6, 'z'), (0, 7, 'z'), (-1, 7, 's')), 1: ((2, 6, 'z'), (1, 6, 'z'), (0, 6, 'z'), (-1, 6, 's')), 2: ((2, 5, 'z'), (1, 5, 'z'), (0, 5, 'z'), (-1, 5, 's'))},
    'write': {False: ((1, 6, 'z'), (0, 6, 's'), (-1, 5, 'b'), (-1, 6, 'b'), (-1, 7, 'b'), (-2, 5, 'n'), (-2, 6, 'n'), (-2, 7, 'n')),
              True: ((1, 6, 'z'), (0, 7, 's'), (-1, 5, 'b'), (-1, 6, 'b'), (-1, 7, 'b'), (-2, 5, 'n'), (-2, 6, 'n'), (-2, 7, 'n'))},
}


def bare(p):
    """How clean the brushed rib ends are at a pose: paler stroke by stroke, then slowly dusty again, in steps."""
    return float(np.interp(p, [4, 9, 15, 29], [0, 1, 1, 0]))


_STILL = {}


def still(art):
    """Everything that never moves behind the bones."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for q in P['clouds']:
        cloud(T, *q)
    striped(T, YY < 44, P['far'], BEDS, soft=0.45, seed=8)
    striped(T, YY < 44, P['near'], BEDS, seed=3)
    T.put(YY >= P['top'] + 0.8 * vn(XX, 0 * XX, 5.0, 2), 'ab_clay', whole(5.0 + 1.4 * (vn(XX / 3, YY, 2.0, 4) - 0.4), 1))
    bed = poly(P['bed'])
    T.put(bed, 'ab_dig_bed', whole(3.4 + 1.2 * (vn(XX / 2.4, YY, 2.4, 6) - 0.5), 2))
    T.put(bed & ~np.roll(bed, 2, axis=0), 'ab_dig_bed', 1.6)            # the shaded wall of the pit, under its far edge
    T.put(~bed & np.roll(bed, 1, axis=0) & (YY > 45), 'ab_clay', 8.0)     # its near lip, in the sun
    uncross(T)
    return T


def slope(T, P):
    """The slope the animal still lies under: a cut bank of the same beds over its tail, with clods at its foot."""
    bank = poly(P['bank'], 1.4 * (vn(XX, YY, 2.0, 7) - 0.5))
    T.put(np.roll(bank, -1, axis=1) & ~bank & (T.name == T.index('ab_dig_bed')), 'ab_dig_bed', 1.4)
    striped(T, bank, ((40, -20, 3, 3),), BEDS, light=2.0, seed=5)
    fold = np.mod(XX - 0.42 * (YY - 22) + 1.6 * vn(XX, YY, 4.0, 9), 7.0)
    T.step = np.where(bank, T.step - np.where(fold < 2.2, 1.6, np.where(fold > 5.6, -0.8, 0.0)) - 0.8, T.step)
    T.put(bank & ~np.roll(bank, 1, axis=0), 'ab_clay', 8.6)
    for x, y, r in P['rubble']:
        on = np.hypot(XX - x, (YY - y) * 1.3) < r
        T.put(on, 'ab_clay', np.where((XX - x) + 1.4 * (YY - y) < 0, 6.4, 3.6))


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = Tones()
    T.names, T.name, T.step = list(_STILL[art].names), _STILL[art].name.copy(), _STILL[art].step.copy()
    skeleton(T, P['bones'], bare(p))
    slope(T, P)
    dust(T, P, p)
    tent(T, P['tent'], FLAP.get(p, 0))
    digger(T, *P['writer'], 'write', ARMS['write'][p in WRITING])
    jacket(T, *P['jacket'])
    T.sprite(PAIL, *P['pail'], PAIL_INK)
    up = LIFTING.get(p, 0)
    jacket(T, *P['small'], up)
    digger(T, *P['wrapper'], 'wrap', ARMS['wrap'][up])
    digger(T, *P['brusher'], 'brush', ARMS['brush'][BRUSHING.get(p, 'rest')])
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dig')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('ab_day', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
