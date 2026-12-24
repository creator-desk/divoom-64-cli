"""grinnell-glacier-lake: ice afloat on an opaque teal lake under a small glacier, for the Montana series on a 64x64 LED panel.

The picture. Summer, early in the day, at the lake under Grinnell Glacier. A tall, level-banded headwall bends round the far side in cold blue shade; only a horn at its right end has caught the sun. The small glacier, grey-blue and creased by curved
crevasses, lies in the hollow at the wall's foot and ends in the water, and two threads of meltwater come down the rock. The lake is milky with ground rock: flat, bright, opaque teal, with white slabs and small bergs afloat on it, each with a
blue edge and a soft rim of ice under the water. On the moraine on the near side stand three hikers in plain walking clothes, and a hoary marmot sits up on a flat boulder at the right, well away from them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The marmot stands on its hind feet, lifts its head and whistles; the hiker who was pointing at the ice lowers the arm and another turns round to it. It looks behind it and drops
to all fours. While it noses about, the largest floe tips gently one way and the other and a ring spreads from it. Then the marmot sits up again, the hikers look back at the ice, and all stands as it began. Two small floes drift a pixel out and
back, and the threads of water slide.

The face. The wall is lower in the middle, like the rim of a bowl, with clear sky behind the clock and the date; the wall, the glacier and the lake lie below row 28, and the rock climbs high only at the two sides.

The series' ramps, text pair and helpers come from its opener, going_to_the_sun.py; the mt_grinnell_* ramps are this design's own."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grinnell-glacier-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Grinnell Glacier", "category": "nature",
        "description": "Ice floats on the milky teal lake below Grinnell Glacier in Montana, three hikers look out from the moraine and a hoary marmot sits up on a boulder and whistles. "
                       "#montana #glacier #pixelart"}
# the series' dark pair: a clock in deep mountain blue and a date in dark rust
TEXT = ('#08244A', '#561804')

# The series' ramps used here, shadow .. full light, 11 steps (0-10), then this design's own.
pk.register_ramps({
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # snow, spray and falling water: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'mt_snow': pk.make_ramp(['#3C68B8', '#6C9CDC', '#A6CCF0', '#DAEAF6', '#FFF6E2', '#FFFFFA']),
    # glacier ice and floes: deep blue (0-1), glacier blue (2-4), aqua ice (5-6), pale ice (7-8), white (9-10)
    'mt_ice': pk.make_ramp(['#104C90', '#2482BC', '#50B4D6', '#98DAE6', '#D8F2F0', '#FFFFF8']),
    # opaque glacier teal lake: deep teal (0-2), glacier teal (3-5), milky turquoise (6-7), pale (8-10)
    'mt_teal': pk.make_ramp(['#0A4878', '#0C7698', '#18A4AC', '#5CCCBE', '#AEEAD4', '#F6FDE6']),
    # layered mountain rock, grey-violet: ink violet (0-1), slate violet (2-3), mauve (4-5), warm stone (6-7), apricot cream (8-10)
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # paintbrush and orange cloth: wine (0-1), red (2-3), scarlet orange (4-5), coral orange (6-7), peach (8-10)
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # flowers in lilac and pink (lupine, aster, fireweed): violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mt_bloom': pk.make_ramp(['#44308C', '#8048BC', '#C86CD0', '#F49EDA', '#FFD4EA', '#FFFCF8']),
    # ---- this design's own
    # the headwall in cold shade: ink blue (0-1), slate blue (2-4), blue grey (5-6), pale lilac (7-8), first sun (9-10)
    'mt_grinnell_wall': pk.make_ramp(['#101A42', '#243468', '#425694', '#7282B2', '#ACAAC4', '#F0CCB0']),
    # its ochre beds in the same shade: ink plum (0-1), plum brown (2-3), mauve brown (4-5), tan (6-7), cream (8-10)
    'mt_grinnell_bed': pk.make_ramp(['#1E1C46', '#443A62', '#746072', '#A88A80', '#DCB890', '#FFE8C0']),
    # old glacier ice, grey-blue: slate (0-1), grey-blue (2-5), pale grey-blue (6-7), snow (8-10)
    'mt_grinnell_ice': pk.make_ramp(['#24426E', '#44709E', '#7AA6C6', '#AED0DE', '#DCECEE', '#FFFFF8']),
    # broken rock of the moraine: ink violet (0-1), slate plum (2-3), warm grey (4-5), stone (6-7), cream (8-10)
    'mt_grinnell_stone': pk.make_ramp(['#1E1A3C', '#443858', '#786474', '#AA948E', '#DAC4AC', '#FFF2D6']),
    # hoary marmot: near-black brown (0-1), umber (2-3), grizzled brown-grey (4-5), silver (6-8), white (9-10)
    'mt_grinnell_fur': pk.make_ramp(['#180E22', '#44303C', '#86706E', '#B8ACAC', '#E4DEDA', '#FFFFF8']),
    # its face, back, rump and tail: ink brown (0-1), umber (2-3), grey-brown (4-5), tan (6-7), pale (8-10)
    'mt_grinnell_brown': pk.make_ramp(['#20142A', '#4A363A', '#7C5E54', '#A88A76', '#D2B8A0', '#F6E8D6']),
})
FINE = ('mt_day',)                    # laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def threads(T, course, p=0, tones=(4.6, 8.4, 6.2, 9.0, 5.0), ramp='mt_snow', wet=('mt_grinnell_wall', 'mt_grinnell_bed'), seed=2):
    """A thin fall. course: (column of its middle, row, how wide) points from lip to foot; each ledge throws it a little sideways. Threads 1 px wide, each with a tone and a phase of its own, slide down 2 px a pose on a 16 px run;
    the rock beside it is dark and wet."""
    xs, ys, ws = zip(*course)
    for y in range(int(ys[0]), int(ys[-1]) + 1):
        w = max(1, int(round(float(np.interp(y, ys, ws)))))
        left = math.floor(float(np.interp(y, ys, xs)) - w / 2 + 0.5)
        for x in range(left - 1, left + w + 2):
            if 0 <= x < N and 0 <= y < N and T.name[y, x] >= 0 and T.names[T.name[y, x]] in wet:
                T.dot(x, y, 'mt_grinnell_wall', min(T.step[y, x], 1.6 if x < left + w + 1 else 2.2))
        for i in range(w):
            run = (y - 2 * p + 16 * float(_hash(float(i), 5.0, seed))) % 16 / 16
            T.dot(left + i, y, ramp, whole((tones[i % len(tones)] if w > 1 else 6.2) + (0.8 if run < 0.3 else -1.6 if 0.5 < run < 0.75 else 0), 2))


# ---- the headwall

# the level beds of the wall, counted in rows down from a line through the crest: (row, how deep, steps added, how much of its length shows, 1 where it is an ochre bed)
BEDS = ((0, 3, 0.0, 1.0, 0), (3, 1, 1.1, 0.8, 1), (4, 1, -0.8, 0.9, 0), (5, 3, 0.2, 1.0, 0), (8, 1, 0.9, 0.6, 0), (9, 2, -0.2, 1.0, 0), (11, 2, 0.8, 0.8, 1), (13, 1, -1.0, 0.9, 0), (14, 3, 0.1, 1.0, 0), (17, 1, 1.0, 0.7, 1),
        (18, 1, -0.7, 0.8, 0), (19, 2, 0.2, 1.0, 0), (21, 1, 0.9, 0.7, 0), (22, 2, -0.4, 1.0, 0), (24, 1, 1.0, 0.7, 1), (25, 1, -0.9, 0.8, 0), (26, 3, 0.1, 1.0, 0), (29, 1, 1.0, 0.7, 1), (30, 3, -0.2, 1.0, 0), (33, 30, 0.0, 1.0, 0))


def headwall(T, crest, foot, top, bow, faces, scree=(), seed=3):
    """A tall wall of level beds bent round the head of a valley. crest: its skyline; foot: its last row; top: the row of the uppermost bed in the middle; bow: how many rows the beds have climbed by the panel's edges, since the wall comes
    nearer there. faces: hand-laid buttresses and hollows from left to right, (column where it starts at the top, columns it leans to the right for each row down, its step), unlike in width. scree: polygons of fallen rock at its foot."""
    on = (YY >= np.round(np.interp(XX, *zip(*crest)))) & (YY <= foot)
    v = np.floor(YY - top + bow * ((XX - 31.5) / 32) ** 2 + 0.5)
    rows = np.array([b[0] for b in BEDS])
    bed = np.clip(np.searchsorted(rows, v, side='right') - 1, 0, len(BEDS) - 1)
    s, i = np.zeros((N, N)), np.zeros((N, N))
    for k, (x, lean, step) in enumerate(faces):
        here = XX >= np.floor(x + lean * (YY - top) + 1.5 * (_hash(np.floor(v / 4), k * 3.0, seed) - 0.5) + 0.5)
        s, i = np.where(here, step, s), np.where(here, k, i)
    add, much, warm = (np.array([b[q] for b in BEDS], float)[bed] for q in (2, 3, 4))
    shown = vn(XX + 2 * i, bed * 7.0, 8.0, seed + 5) < much
    s = np.clip(s + np.where(shown, add, 0), 0.8, 7)
    T.put(on, 'mt_grinnell_wall', whole(s, 2))
    T.put(on & shown & (warm > 0), 'mt_grinnell_bed', whole(s, 2))
    for q in scree:
        here = on & poly(q, 1.2 * (vn(XX, YY, 2.0, seed + 2) - 0.5))
        T.put(here, 'mt_grinnell_stone', whole(3.4 + 1.6 * (vn(XX + 0.6 * YY, YY, 2.4, seed + 1) - 0.5), 2))


def sunlit(T, patches):
    """The first sun on the top of the wall. patches: polygons, each with a rose half-lit edge toward the shade; buttresses and beds go on showing in it."""
    rock = np.isin(T.name, [T.index('mt_grinnell_wall'), T.index('mt_grinnell_bed')])
    s = T.step.copy()
    jog = 1.6 * (vn(XX, YY, 2.0, 6) - 0.5)
    for pts in patches:
        on = rock & poly(pts, jog)
        rim = on & ~(np.roll(on, -1, axis=0) & np.roll(on, -1, axis=1)) & (np.roll(rock, -1, axis=0) & np.roll(rock, -1, axis=1))
        T.put(on, 'mt_rock', whole(np.clip(5.4 + 0.8 * (s - 1.6), 5.4, 8.8), 2))
        T.put(rim, 'mt_rock', 4.6)


def ice(T, pts, cracks, dirt, snow, front):
    """The small glacier: grey-blue, pale with old snow at its head (the polygon `snow`), creased by hand-laid curved crevasses (points, step) that bulge downhill, brown with rock dust inside the polygons `dirt`; its last rows, from the row
    `front`, are a low broken cliff of blue ice at the water."""
    on = poly(pts)
    edge = on & ~np.roll(on, 1, axis=0)
    under = np.roll(edge, -1, axis=0) & ~on
    T.step = np.where(under, np.clip(T.step - 1.4, 0.5, 10), T.step)                       # the dark gap between ice and rock
    T.put(on, 'mt_grinnell_ice', whole(5.8 + 1.4 * (vn(XX + YY, YY * 2, 6.0, 4) - 0.5), 2))
    T.put(on & poly(snow, 1.4 * (vn(XX, YY, 2.4, 9) - 0.5)), 'mt_grinnell_ice', 8.2)
    for line, step in cracks:
        for x, y in along(line):
            x, y = math.floor(x + 0.5), math.floor(y + 0.5)
            if 0 <= x < N and 0 <= y < N and on[y, x]:
                T.dot(x, y, 'mt_grinnell_ice', step)
    for q in dirt:
        T.put(on & poly(q, 1.4 * (vn(XX, YY, 2.0, 5) - 0.5)), 'mt_grinnell_stone', whole(4.6 + 1.6 * (vn(XX, YY, 2.0, 8) - 0.5), 1))
    block = np.floor((XX + 1.5 * vn(XX, 0 * XX, 4.0, 3)) / 2.6)
    T.put(on & (YY >= front + (_hash(block, 2.0, 5) > 0.6)), 'mt_ice', whole(np.where(_hash(block, 1.0, 5) > 0.55, 5.4, 3.4), 1))


# ---- the lake and its ice

def lake(T, top):
    """Milky water from the row `top`: opaque, flat and bright, with no bed, only the wall's shade lying soft along the far side and broad level patches half a step apart."""
    q = YY - top
    n = vn(XX / 4.0 + 0.45 * YY, YY * 1.5, 3.4, 11)
    s = np.interp(q, [0, 2, 5, 9, 16, 30], [3.4, 3.9, 4.6, 5.1, 5.5, 5.7]) + np.select([n > 0.66, n < 0.28], [0.5, -0.5], 0.0) * (q > 1)
    T.put(q >= 0, 'mt_teal', whole(s, 2))


# the floating ice, by hand. W white top, w its softer part, v pale blue, b blue edge, B deep blue at the waterline
FLOES = {
    'slab': ['.....wWWWWw.....', '..wWWWWWWWWWWw..', 'wWWWWWWwwWWWWWWv', 'bvvWWWWWWWWwvvbb', '.BbbvvwwvvbbbbB.', '....BBbbbBBB....'],
    'slab down': ['.........wWWWw..', '....wWWWWWWWWWw.', '..wWWWWWwwWWWWWv', 'wWWWWWWWWWWWwvbb', 'bvvWWWWwwvvbbbB.', '.BbbvvvbbbbBB...', '...BBBBBB.......'],
    'slab up': ['..wWWWw.........', '.wWWWWWWWWWw....', 'wWWWWwwWWWWWWw..', 'bbvvWWWWWWWWWWWv', '.BbbbvwwwWWWWvvb', '...BBbbbbvvvbbB.', '.......BBBBBB...'],
    'berg': ['...W.......', '..WWv......', '..WWvb.....', '.WWWvb..W..', '.WWWwvbWWv.', 'wWWWwvbWWvb', 'bvvbbbBbvbB', '.BBB...BB..'],
    'tilt': ['......wW.', '...wWWWWv', 'wWWWWWvvb', 'bvvvbbbB.', '.BBBB....'],
    'flat': ['..wWWWw..', 'wWWWWWWWv', 'bbvvvvbbB', '..BBBB...'],
    'chip': ['.wWw..', 'wWWWWv', 'bbvbbB'],
    'bit': ['wWWv', 'bbbB'],
    'far': ['wWWWWWv', '.bbbbb.'],
    'nub': ['.Ww..', 'wWWvv', '.bbb.'],
}
ICE = dict(W=('mt_grinnell_ice', 9.6), w=('mt_grinnell_ice', 8.4), v=('mt_ice', 7.0), b=('mt_ice', 4.6), B=('mt_ice', 3.0))


def floe(T, kind, x, foot):
    """One piece of ice, its waterline on row `foot`. Its drowned rim shows pale in the water under it, softer further out."""
    rows = FLOES[kind]
    at = {(x + i, foot - len(rows) + 1 + j): ch for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.'}
    for (a, b) in at:
        for dx, dy, step in ((0, 1, 7.4), (1, 1, 6.8)) + (((1, 2, 6.4),) if len(rows[0]) > 8 else ()):
            q = (a + dx, b + dy)
            if q not in at and b >= foot - 1 and 0 <= q[0] < N and 0 <= q[1] < N and T.name[q[1], q[0]] == T.index('mt_teal') and T.step[q[1], q[0]] < step:
                T.dot(*q, 'mt_teal', step)
    for (a, b), ch in at.items():
        T.dot(a, b, *ICE[ch])


def ring(T, x, y, wide, strength):
    """A ring spreading from the floe: a pale near arc and a fainter, darker far arc, each one row deep on the water's own ramp, open at both sides."""
    for c in range(N):
        u = (c - x) / wide
        if abs(u) < 0.82:
            h = 0.36 * wide * math.sqrt(1 - u * u)
            for r, add in ((y + h, strength), (y - h, -0.6 * strength)):
                r = math.floor(r + 0.5)
                if 0 <= r < N and T.name[r, c] == T.index('mt_teal') and (add > 0 or abs(u) < 0.7):
                    T.step[r, c] = min(8, T.step[r, c] + add)


# ---- the moraine

def moraine(T, crest, blocks, seed=4):
    """Broken rock on the near side: a dark ground of small stuff under the line `crest`, and hand-laid angular blocks over it, (column, row of its top, width, height, rows its top falls to the right, step), far ones first."""
    rough = np.round(1.2 * (vn(XX, 0 * XX, 1.8, seed) - 0.5))
    on = YY >= np.round(np.interp(XX, *zip(*crest))) + rough
    n = vn(XX, YY * 1.3, 2.0, seed + 1)
    T.put(on, 'mt_grinnell_stone', whole(np.select([n > 0.70, n > 0.42], [4.0, 2.8], 1.8), 1))
    for x, y, w, h, fall, step in blocks:
        part = 0.40 + 0.35 * float(_hash(float(x), float(y), 2))          # where its front turns from the light
        for i in range(w):
            first = y + int(round(fall * i / max(1, w - 1))) + (i == w - 1)
            last = y + h + (1 if 0 < i < w - 2 else 0)
            thick = 2 if 0 < i < part * w else 1
            for j in range(first, last + 1):
                lit = step + 1.6 - 0.6 * (i > part * w) if j < first + thick else step - (2.8 if i >= part * w + 0.5 * (j - first) else 1.0)
                T.dot(x + i, j, 'mt_grinnell_stone', lit)
            T.dot(x + i + 1, last + 1, 'mt_grinnell_stone', 0.8)


# ---- the marmot and the hikers

# the hoary marmot, facing left, its feet on the last row, on the hikers' own scale as nearly as the panel allows: f grey-brown face, m its one pale muzzle pixel, e eye, k small dark cap, s silver shoulder, S grizzled grey, g brown back,
# p dark paws, r brown rump, t rust tail, T its dark end
MARMOT = {
    'up': ['..fkk....', '.fefkg...', '.mffsg...', '..sssSg..', '.pSssSgr.', '..SSSgrrt', '.pp.pp.tT'],
    'call': ['.mfkk....', '.ffekg...', '..ffsg...', '..sssSg..', '.pSssSgr.', '..SSSgrrt', '.pp.pp.tT'],
    'look': ['...kkf...', '..gkfef..', '..gsffm..', '..sssSg..', '.pSssSgr.', '..SSSgrrt', '.pp.pp.tT'],
    'half': ['..fkkg....', '.fefkssg..', '.mffssSgr.', '..pSsSgrrt', '..pp.pp.tT'],
    'low': ['..fkksgg.', '.fefksSgr', '.mffsSgrt', '..pp.pp.T'],
    'nose': ['.....sgg.', '..fkksSgr', '.fefksSgt', '.mfpp.ppT'],
}
FUR = dict(k=('mt_grinnell_fur', 2.2), e=('mt_grinnell_fur', 0.0), f=('mt_grinnell_brown', 4.8), m=('mt_grinnell_fur', 7.8), s=('mt_grinnell_fur', 7.0), S=('mt_grinnell_fur', 5.4), g=('mt_grinnell_brown', 4.0), p=('mt_grinnell_fur', 0.8), r=('mt_grinnell_brown', 3.2),
           t=('mt_grinnell_brown', 4.4), T=('mt_grinnell_brown', 1.4))
# what it does, pose by pose
ACT = ['up'] * 3 + ['call'] * 5 + ['up'] + ['look'] * 4 + ['up'] + ['half'] + ['low'] * 3 + ['nose'] * 4 + ['low'] * 2 + ['nose'] * 2 + ['low'] * 2 + ['half'] + ['up'] * 3


def marmot(T, x, foot, p):
    rows = MARMOT[ACT[p]]
    T.sprite(rows, x, foot, FUR)


# the hikers, their boots on the last row: h hair or hat, i the hat's band, s skin, e a soft eye, c jacket, d its shaded side, p pack, q its shaded side, t trousers, u their shaded side, b boots.
# Every arm is a little over four pixels from shoulder to hand; seen from behind they need a column more on either side; seen from the side the near hand is on the pack's strap
HIKER = {
    'side': ['.hhh..', '.iss..', '.ies..', '.pcs..', 'ppccs.', 'pqdcs.', 'pqddd.', '..ttu.', '..t.u.', '..t.u.', '..b.bb'],
    'point': ['.hhh.....', '.iss.....', '.ies.....', '.pcs..ss.', 'ppccccc..', 'pqccdd...', 'pqccd....', '..ttu....', '..t.u....', '..t.u....', '..b.bb...'],
    'back': ['..hhh..', '..hhh..', '...s...', '.ccccd.', '.cpppd.', 'ccpqpdd', '.c.qqd.', 'ssttuss', '..t.u..', '..t.u..', '..b.b..'],
}
WEAR = {
    'A': dict(h=('mt_denim', 5.0), i=('mt_bison', 2.0), s=('mt_skin', 7.4), e=('mt_skin', 5.0), c=('mt_brush', 5.6), d=('mt_brush', 3.8), p=('mt_denim', 3.4), q=('mt_denim', 2.0), t=('mt_steel', 3.4), u=('mt_steel', 2.2), b=('mt_bison', 1.4)),
    'B': dict(h=('mt_bison', 0.8), i=('mt_bison', 0.8), s=('mt_skin', 5.0), e=('mt_skin', 2.6), c=('mt_bloom', 5.4), d=('mt_bloom', 3.0), p=('mt_denim', 5.6), q=('mt_denim', 4.0), t=('mt_denim', 2.6), u=('mt_denim', 1.4), b=('mt_bison', 1.4)),
    'C': dict(h=('mt_bison', 3.4), i=('mt_bison', 3.4), s=('mt_skin', 8.0), e=('mt_skin', 5.4), c=('mt_butter', 6.4), d=('mt_butter', 4.2), p=('mt_brush', 3.2), q=('mt_brush', 2.0), t=('mt_bison', 3.2), u=('mt_bison', 1.8), b=('mt_steel', 1.4)),
}


def hikers(T, places, p):
    """The three on the moraine. places: {who: (column, boots' row)}."""
    poses = {'A': 'side' if 9 <= p < 26 else 'point', 'B': 'side', 'C': 'side' if 11 <= p < 28 else 'back'}
    for who, (x, foot) in places.items():
        T.sprite(HIKER[poses[who]], x - (poses[who] == 'back'), foot, WEAR[who])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (5, 2.5), (11, 5.5)], crest=[(-2, 9), (2, 8), (5, 9), (8, 6), (11, 5), (14, 7), (18, 8), (21, 11), (24, 12), (27, 10), (31, 10), (34, 8), (37, 9), (41, 6), (44, 3), (47, 1), (50, 1), (52, 3), (56, 3), (60, 5), (66, 4)],
        foot=27, top=9, bow=6, sun=([(39, 9), (43, 3), (46, 0), (50, 0), (50, 2), (48, 6), (46, 8), (45, 11), (42, 13), (40, 13)], [(6, 8), (9, 4), (12, 4), (11, 6), (9, 8), (7, 11)]),
        faces=((-9, 0, 2.4), (2, 0.10, 3.8), (6, -0.06, 2.0), (9, -0.10, 4.0), (13, 0.12, 2.2), (17, 0.05, 3.4), (20, -0.08, 1.6), (24, 0.10, 3.2), (27, 0.16, 2.2), (31, -0.10, 3.8), (35, 0.06, 2.0), (39, 0.12, 3.6), (44, 0.10, 4.4), (48, -0.04, 1.6),
               (51, 0.06, 2.6), (54, 0.10, 3.8), (58, -0.06, 2.0), (61, 0.04, 3.2)),
        scree=([(-3, 21), (3, 22), (8, 25), (12, 29), (-3, 29)], [(50, 24), (54, 22), (58, 24), (67, 23), (67, 29), (48, 29)]),
        ice=[(10, 28), (13, 25.6), (18, 24), (23, 22.4), (28, 20), (32, 17.6), (36, 15.4), (41, 14.4), (46, 15.4), (49, 18), (50, 21), (48.6, 24), (50, 28)], snow=[(28, 20), (35, 14), (43, 13), (48, 16), (46, 17.6), (40, 17), (36, 18.4), (32, 20.6)],
        cracks=(([(29, 20), (33, 21.6), (39, 21), (45, 19), (48, 17.6)], 3.6), ([(22, 23), (28, 24.6), (34, 24.4), (39, 23.2)], 3.2), ([(42, 23.6), (46, 22.4), (50, 20.6)], 4.2), ([(16, 25), (21, 26), (25, 26.2)], 4.2), ([(34, 18.6), (38, 19), (42, 18.2)], 5.0)),
        dirt=([(8, 29), (12, 24.6), (17, 24), (16, 26), (14, 29)], [(46, 29), (47, 23), (49, 18), (52, 20), (52, 29)]), front=26, lake=28,
        falls=([(21, 11, 1), (21, 15, 1), (20, 16, 1), (20, 22, 1)], [(57, 8, 1), (57, 13, 1), (58.6, 14, 1), (58.6, 24, 1)]),
        floes=(('far', 25, 30), ('nub', 46, 31), ('chip', 33, 34), ('berg', 50, 41), ('tilt', 27, 41), ('bit', 57, 47), ('slab', 29, 52), ('nub', 7, 33)), tips=6, ring=(36.5, 51.0),
        crest2=[(-2, 48), (5, 49), (11, 50), (17, 51), (21, 54), (25, 58), (30, 60), (36, 61), (41, 62), (51, 62), (54, 59), (57, 56), (60, 54), (66, 52)],
        blocks=((-2, 50, 8, 3, 1, 5.0), (8, 51, 6, 3, -1, 5.4), (60, 54, 7, 5, -1, 3.2), (16, 53, 6, 3, 1, 4.6), (4, 54, 9, 4, 1, 5.6), (-3, 57, 8, 5, 1, 4.8), (14, 57, 7, 4, -1, 5.0), (24, 60, 7, 4, 1, 5.4), (7, 60, 9, 4, -1, 4.6), (34, 61, 6, 3, 0, 4.8),
                (43, 61, 17, 4, 0, 5.6)),
        people=dict(A=(6, 51), B=(0, 50), C=(16, 53)), marmot=(46, 61)),
    False: dict(
        sky=[(0, 1.25), (4, 1.75), (14, 2.25), (20, 3.25), (25, 5.5), (29, 8.0), (33, 9.25)],
        crest=[(-2, 19), (1, 18), (3, 16), (5, 17), (7, 20), (9, 21), (11, 25), (14, 28), (19, 29.6), (25, 30.6), (33, 31), (40, 30), (46, 28.6), (49, 27), (51, 23), (53, 17), (55, 11), (57, 7), (59, 6), (61, 8), (66, 8)],
        foot=40, top=24, bow=8, sun=([(50, 24), (53, 14), (55, 8), (58, 5), (60, 5), (59, 10), (57, 14), (56, 19), (54, 23), (51, 27), (48, 29), (48, 27)], [(0, 19), (2, 15), (4, 15), (4, 18), (2, 21), (0, 23)]),
        faces=((-40, 0, 3.6), (-1, 0.06, 2.2), (3, 0.10, 3.8), (7, 0.10, 2.0), (11, -0.06, 3.2), (15, 0.08, 2.0), (19, -0.10, 3.6), (23, 0.08, 2.2), (28, 0.10, 3.6), (33, -0.08, 2.2), (37, 0.10, 3.4), (42, 0.06, 2.0), (46, 0.08, 3.8), (51, -0.02, 2.0),
               (55, 0.04, 3.6), (59, -0.05, 2.0), (62, 0.02, 3.2)),
        scree=([(-3, 33), (3, 34), (8, 37), (12, 41), (-3, 41)], [(51, 37), (55, 35), (59, 36), (67, 35), (67, 41), (49, 41)]),
        ice=[(11, 41), (14, 38.6), (19, 37.4), (24, 36), (29, 34.4), (34, 33), (39, 32), (44, 32), (48, 33.4), (50, 35.6), (49, 38), (51, 41)], snow=[(27, 36), (35, 31), (44, 31), (49, 34), (46, 34.4), (40, 34), (34, 35)],
        cracks=(([(26, 35.4), (31, 37), (37, 36.8), (43, 35.4)], 3.4), ([(38, 38.2), (44, 37.6), (49, 36)], 4.0), ([(17, 38.6), (22, 39), (28, 38.6)], 4.2)),
        dirt=([(9, 42), (13, 37.6), (17, 37.4), (16, 39), (14, 42)], [(47, 42), (48, 37), (50, 34), (53, 35), (53, 42)]), front=39, lake=41,
        falls=([(13, 29, 1), (13, 32, 1), (12, 33, 1), (12, 37, 1)], [(61, 13, 1), (61, 22, 1), (60, 23, 1), (60, 35, 1)]),
        floes=(('far', 17, 43), ('nub', 33, 44), ('chip', 24, 47), ('berg', 44, 50), ('flat', 22, 53), ('bit', 57, 47), ('slab', 29, 59)), tips=6, ring=(36.5, 58.0),
        crest2=[(-2, 55), (5, 55), (11, 56), (17, 58), (21, 60), (25, 62), (30, 65), (40, 65), (51, 63), (54, 60), (57, 58), (60, 57), (66, 55)],
        blocks=((-2, 56, 8, 3, 1, 5.0), (8, 57, 6, 3, -1, 5.4), (60, 57, 7, 5, -1, 3.2), (16, 59, 6, 3, 1, 4.6), (4, 60, 9, 4, 1, 5.6), (-3, 62, 8, 5, 1, 4.8), (14, 62, 8, 4, -1, 5.0), (43, 62, 17, 4, 0, 5.6)),
        people=dict(A=(6, 57), B=(0, 56), C=(17, 60)), marmot=(46, 62)),
}


_STILL = {}


def still(art):
    """Everything that never moves."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P['sky'])
        headwall(T, P['crest'], P['foot'], P['top'], P['bow'], P['faces'], P['scree'])
        sunlit(T, P['sun'])
        ice(T, P['ice'], P['cracks'], P['dirt'], P['snow'], P['front'])
        lake(T, P['lake'])
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


def away(p, start, end, dx):
    """Where a drifting floe is: out by dx pixels, one at a time, and back."""
    return 0 if not start <= p < end else dx


TIP = {16: 'slab down', 17: 'slab down', 19: 'slab up', 20: 'slab up', 22: 'slab down', 23: 'slab down'}          # how the largest floe lies, pose by pose, while it tips


def scene(art, p=0):
    P, S = PLAN[art], still(art)
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    for course in P['falls']:
        threads(T, course, p)
    if 17 <= p < 27:
        x, y = P['ring']
        ring(T, x, y, 11 + 1.7 * (p - 17), 1.8 * (1 - (p - 17) / 11))
    for k, (kind, x, foot) in enumerate(P['floes']):
        x += away(p, 4, 15, 1) if k == 2 else away(p, 12, 28, -1) if k == 4 else 0
        floe(T, TIP.get(p, kind) if k == P['tips'] else kind, x, foot)
    M = Tones()
    moraine(M, P['crest2'], P['blocks'])
    over(T, M)
    hikers(T, P['people'], p)
    marmot(T, *P['marmot'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'floating')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('mt_day', i / 10))) for t in TEXT for i in range(17, 101)) >= 4.55
    skies = {'morning': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
