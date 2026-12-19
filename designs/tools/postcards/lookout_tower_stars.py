"""lookout-tower-stars: a lit fire lookout cabin on timber stilts on a Montana summit, the Milky Way beside it and blue ridges below, on a 64x64 LED panel.

The picture. A clear, cold August night with a last band of teal and apricot light along the horizon. A small square wooden cabin stands on four timber legs on a rocky summit: windows all round, glowing amber, a low hipped roof, a railed walkway
and a steep flight of steps. Its shape follows the common pattern of Montana's fire lookouts and is no one of them. Someone in a red jacket and a knitted cap stands at the rail with a mug. The Milky Way leans down the sky beside the cabin as a
broken band of lilac and blue-white with dark lanes. Far below, ridge after ridge of blue-violet forest lies in its own mist, and a few pointed firs stand near the rock. There is no fire and no smoke.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The figure lifts the mug and drinks, sets it down, then raises an arm as one shooting star crosses the open sky, and lowers it. The lamp breathes a little, a few stars
swell and fade, and mist slides along one valley and closes exactly.

The face. The cabin stands lower on shorter legs, wholly under the date, and the Milky Way keeps to the left side of the panel. Nothing at x 10-54 above row 28 changes.

Ramps: the series' mt_* ramps, copied from going_to_the_sun.py, and four of this design's own, mt_lookout_*."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lookout-tower-stars'
FRAMES, SPEED = 48, 200
META = {"title": "Lookout Tower", "category": "nature",
        "description": "A lit fire lookout cabin stands on stilts on a Montana summit under the Milky Way, someone with a mug at the rail, ridge after ridge of mist below. "
                       "#montana #stars #pixelart"}
# the series' light pair, for dusk and night: a clock in warm cream and a date in apricot
TEXT_LIGHT = ('#FFF2D4', '#FFD0A0')
TEXT_LIGHT_MAX_LUMA = 0.112

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # ---- the series' ramps, from going_to_the_sun.py
    # layered mountain rock, grey-violet: ink violet (0-1), slate violet (2-3), mauve (4-5), warm stone (6-7), apricot cream (8-10)
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mt_lamp': pk.make_ramp(['#1C1E5C', '#602A6C', '#C0504E', '#FF983C', '#FFD26C', '#FFF8D6']),
    # cherry-red paint of the bus, a tractor, a barn: plum (0-1), deep cherry (2-3), cherry (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'mt_red': pk.make_ramp(['#3C0A3C', '#7E0E40', '#C2163C', '#F03E3C', '#FF8E72', '#FFDCC4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    # bright aqua cloth: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mt_aqua': pk.make_ramp(['#10305E', '#126A8A', '#22A4AC', '#5CD4C8', '#AEF0DE', '#F2FEF2']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # ---- this design's own
    # a clear night with the last light: ink blue (0-1), deep blue (2-4), teal blue (5-6), pale teal (7-8), apricot (9-10)
    'mt_lookout_sky': pk.make_ramp(['#081040', '#0E2062', '#1C3E8A', '#347CA8', '#9CC8BC', '#FFC08C']),
    # the Milky Way: the night sky's own blue (0-1), blue violet (2-4), lilac (5-6), blue-white (7-8), cream (9-10)
    'mt_lookout_river': pk.make_ramp(['#102264', '#2C3C8C', '#5C5CB4', '#9C8CD4', '#CCCCF0', '#FFF6E4']),
    # forested ridges at night: ink violet (0-1), night blue (2-3), blue violet (4-6), mist lilac (7-8), pearl (9-10)
    'mt_lookout_ridge': pk.make_ramp(['#0C1038', '#1A2258', '#343C84', '#5C64AC', '#9498CC', '#D0CCE4']),
    # the cabin's dark timber against the afterglow: ink plum (0-1), plum brown (2-4), rosy brown (5-6), lamplit honey (7-10)
    'mt_lookout_timber': pk.make_ramp(['#140E30', '#2C1C42', '#54304E', '#8C5050', '#D08C58', '#FFD48C']),
})
FINE = ('mt_lookout_sky',)               # ramps laid in quarter steps; the others in half steps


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

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the sky

def galaxy(P):
    """How bright the Milky Way is, 0 to 1. P: 'spine', its hand-laid (column, row) points from the top down; 'half', its half width; 'clouds' and 'lanes', light and dark laid on by hand as (rows along it, columns off it, reach along, reach off, strength)."""
    ys, xs = [q[1] for q in P['spine']], [q[0] for q in P['spine']]
    lean = (xs[-1] - xs[0]) / (ys[-1] - ys[0])
    long = math.hypot(1, lean)
    d = (XX - np.interp(YY + 0.5 * (XX - 10), ys, xs)) / long
    s = (YY + lean * (XX - xs[0]) / 1.4) / long
    d = d + 2.4 * (vn(s, d, 8.0, 1) - 0.5)
    grain = 0.6 * vn(s / 2.4, d, 2.1, 5) + 0.4 * vn(s / 1.7, d, 1.2, 6) - 0.5
    v = 0.44 * np.exp(-(np.abs(d) / (P['half'] * np.interp(YY, [0, 20, 42], [1.1, 1.0, 0.45]))) ** 2.2)
    for a, b, rs, rd, up in P['clouds']:
        v = v + up * np.exp(-(((s - a) / rs) ** 2 + ((d - b) / rd) ** 2))
    v = v * (1 + 0.7 * grain)
    for a, b, rs, rd, up in P['lanes']:
        v = v - up * np.exp(-((np.abs(s - a) / rs) ** 2.4 + (np.abs(d - b - 1.6 * (vn(s, 0 * s, 4.0, 8) - 0.5)) / (rd * (1 + 0.9 * grain))) ** 2.2))
    low, high = P['fade']
    return np.clip(v, 0, 1) * ease((high - YY) / (high - low))


def night(T, P):
    """The sky, the Milky Way and the single stars."""
    T.put(YY < N, 'mt_lookout_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [s for _, s in P['sky']]), 4))
    g = galaxy(P['river'])
    if 'clear' in P:                                                     # on the face it thins out, raggedly, well before the date
        x, low = P['clear']
        g = g * np.where(YY < low, ease((x + 3.0 * (vn(XX, YY, 3.0, 9) - 0.5) - XX) / 5.0), ease((x + 5 + 1.4 * (YY - low) - XX) / 6.0))
    g = np.where(g > 0.10, np.round(g * 8.6) / 8.6, 0)
    pad = np.pad(g, 1, mode='edge')                                      # a pixel that stands alone takes the middle tone of its neighbours
    near = np.stack([pad[1 + a:N + 1 + a, 1 + b:N + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)])
    g = np.where((near == g).sum(0) < 3, np.median(near, 0), g)
    level = np.array([0.299, 0.587, 0.114])
    on = (g > 0.10) & (colours('mt_lookout_river', whole(1.0 + 8.6 * g)) @ level > colours('mt_lookout_sky', T.step) @ level + 4)      # near the horizon only what outshines the afterglow
    T.put(on, 'mt_lookout_river', whole(1.0 + 8.6 * g, 1))
    rnd, kept = np.random.RandomState(P['seed']), []
    for _ in range(700):
        x, y, pick = rnd.randint(0, N), rnd.randint(0, P['river']['fade'][1]), rnd.uniform()
        if on[y, x] and pick < 1.3 * g[y, x] - 0.16 and all(math.hypot(x - a, y - b) >= 2.5 for a, b in kept):
            kept.append((x, y))
            T.dot(x, y, 'mt_lookout_river', 9.4 if len(kept) % 3 == 0 else 8.0)
    for x, y, s in P['stars']:
        T.dot(x, y, 'mt_lookout_river', s)


def twinkle(T, P, p, art):
    """Every second single star swells and fades once a loop, each at its own time; on the face only those well away from the clock."""
    for k, (x, y, s) in enumerate(P['stars'][::2]):
        if art or x < 9 or x > 55 or y > 28:
            T.dot(x, y, 'mt_lookout_river', whole(s - 1.6 * (1 - math.cos(2 * math.pi * p / BEATS)) / 2 * (1 if k % 2 else -0.6) - 0.9 * math.sin(2 * math.pi * p / BEATS) * (1 if k % 3 else -1), 2))


SHOOT = 16                               # the pose in which the shooting star appears


def meteor(T, P, p):
    """One shooting star: a short slanted streak, bright at its head, that crosses the open sky in four poses and fades in two."""
    (x0, y0), (x1, y1) = P['star']
    q, long = p - SHOOT, abs(x1 - x0)
    if not 0 <= q < 6:
        return
    head = min(long, (q + 1) * long / 4)
    for i in range(long + 1):
        back = head - i
        if 0 <= back < 9:
            tone = 9.8 - 0.62 * back - (0, 0, 0, 0, 2.2, 4.0)[q]
            x = x0 + (i if x1 > x0 else -i)
            y = math.floor(y0 + (y1 - y0) * i / long + 0.5)
            if tone > 4.5 and T.names[T.name[y, x]] in ('mt_lookout_sky', 'mt_lookout_river'):
                T.dot(x, y, 'mt_lookout_river', whole(tone, 2))


def ridges(T, P):
    """Ridge after ridge of forest, the far ones first: (crest points, its step at the crest, the step its foot pales to in the mist, rows until then)."""
    for k, (pts, dark, pale, deep) in enumerate(P['ridges']):
        crest = np.interp(XX, [q[0] for q in pts], [q[1] for q in pts]) + 0.9 * (vn(XX, 0 * XX, 1.6 + 0.3 * k, 20 + k) - 0.5)
        under = YY - np.round(crest)
        T.put(under >= 0, 'mt_lookout_ridge', whole(dark + (pale - dark) * np.clip((under + 0.8 * vn(XX, YY, 3.4, 30 + k) - 0.4) / deep, 0, 1) ** 1.3, 1))


LAP = 32                                 # columns after which the sliding mist repeats: one a pose


def mist(T, P, p):
    """One bank of mist that slides along a valley, 1 px a pose, and lies exactly where it began after a loop. P: (row of its middle, rows deep, strongest lift in steps, the mask it may lie on)."""
    row, deep, lift, on = P
    u = np.mod(XX - p, LAP)
    wisps = np.zeros((N, N))
    for x, y, across, up, much in ((5, 0.8, 9.0, 1.5, 1.0), (14, -0.9, 6.5, 1.1, 0.8), (22, 1.2, 8.0, 1.2, 0.75), (28, -0.4, 5.0, 1.0, 0.6)):      # unlike wisps, long and low
        d = np.abs(u - x)
        d = np.minimum(d, LAP - d)
        wisps = np.maximum(wisps, much * np.exp(-(d / across) ** 2.6 - (np.abs(YY - row - y) / (up * deep)) ** 2.2))
    T.step = np.where(on, np.clip(T.step + whole(lift * wisps, 2), 0, 8.4), T.step)


# ---- the summit

# the rock's ledges, unlike distances apart: (row at column 32, how much of its length shows, 0 to 1)
LEDGES = ((-40, 0.0), (1, 0.62), (4, 0.40), (9, 0.66), (11, 0.30), (16, 0.60), (21, 0.45), (24, 0.35), (29, 0.6))


def rock(T, P):
    """The summit rock: long tilted beds worn into leaning faces, darker toward us. P: 'outline', its corners; 'top', the row of the summit; 'faces', from left to right (column where it starts at the summit, columns it leans for each row down, its step).
    The ledges climb to the right, each a short broken lit line over a short shadow; nothing is closed all round, so it is neither masonry nor paving."""
    on = poly(P['outline'], 1.4 * (vn(XX / 3.0, YY, 1.7, 41) - 0.5))
    down = YY - P['top']
    v = down - 0.24 * (32 - XX) + 1.8 * (vn(XX, 0 * XX, 6.0, 49) - 0.5)
    rows = np.array([q[0] for q in LEDGES], float)
    bed = np.clip(np.searchsorted(rows, np.floor(v + 0.5), side='right') - 1, 0, len(LEDGES) - 1)
    at, much = np.floor(v + 0.5) - rows[bed], np.array([q[1] for q in LEDGES])[bed]
    jog = np.round(4.0 * (_hash(bed.astype(float), 1.0 + 0 * v, 3) - 0.5))
    s = np.zeros((N, N))
    for x, lean, step in P['faces']:
        s = np.where(XX >= np.floor(x + lean * down + jog + 5 * (vn(XX, YY, 4.0, 44) - 0.5) + 0.5), step, s)
    s = s - 0.085 * np.clip(down, 0, 30)
    run = vn(XX, bed * 7.0, 5.0, 56)
    s = s + 1.5 * ((at == 0) & (run < much)) - 1.1 * ((at == 1) & (vn(XX + 2, bed * 7.0, 5.0, 56) < much))
    T.put(on, 'mt_rock', whole(np.clip(s, 0.4, 10), 2))
    top = on & ~np.roll(on, 1, axis=0)                                   # the summit's edge takes the last light
    T.step = np.where(top, np.where(XX < 30, 5.0, 4.2) - 0.06 * np.clip(down, 0, 30), T.step)


# firs by hand: g the side toward the afterglow, d the dark side
FIRS = {
    'S': ['.g..', '.g..', 'gd..', '.gd.', 'ggd.', '.gdd', 'gggd', '.gdd'],
    'L': ['...g...', '...g...', '..gd...', '...gd..', '..ggd..', '.gg.d..', '..gddd.', '.gggd..', 'gg.gdd.', '..ggddd', '.gggdd.', 'gggg.dd', '..ggddd', '.ggggdd', 'ggg.gdd'],
}


def firs(T, stand):
    for x, foot, kind in stand:
        T.sprite(FIRS[kind], x - len(FIRS[kind][0]) // 2, foot, dict(g=('mt_spruce', 2.6), d=('mt_spruce', 0.8)))


# ---- the lookout

WIDE = 31                                # the walkway, rail to rail; everything on it is the same on both sides of its middle column
LEGS = (1, 10, 19, 28)                   # the left column of each leg, evenly 9 apart, 2 px wide
PANES = (6, 11, 16, 21)                  # the left column of each window, 4 px wide with one upright post between


def cabin(T, left, deck, foot, glow=0.0):
    """The lookout from the front. left: the walkway's first column; deck: its row; foot: the row the legs stand on; glow: steps the lamp adds."""
    W, t = 'mt_lookout_timber', deck + 2
    # thin slanted braces, one zigzag from foot to top to foot: they meet the legs only at their ends
    ends = [(LEGS[0] + 2, foot), (LEGS[1] - 1, t)], [(LEGS[1] + 2, t), (15, foot)], [(LEGS[2] - 1, t), (15, foot)], [(LEGS[3] - 1, foot), (LEGS[2] + 2, t)]
    for (x0, y0), (x1, y1) in ends:
        for x, y in pk.line(left + x0, y0, left + x1, y1):
            T.dot(x, y, W, 2.8)
    for x in LEGS:
        for y in range(t, foot + 1):
            T.dot(left + x, y, W, 4.0 if y < t + 2 else 3.0)
            T.dot(left + x + 1, y, W, 1.4)
    # walls, lamplit windows all round, the soffit that catches their light
    for y in range(deck - 10, deck):
        for x in range(5, WIDE - 5):
            T.dot(left + x, y, W, 2.6 if y >= deck - 4 else 3.4)
    for x in range(5, WIDE - 5):
        T.dot(left + x, deck - 10, 'mt_lamp', 4.8 + 0.6 * glow)
    for q in PANES:
        for i in range(4):
            for j in range(5):
                far = abs(q + i - 15) / 10
                T.dot(left + q + i, deck - 9 + j, 'mt_lamp', whole(8.6 - 1.5 * far - 0.5 * (j == 4) - 0.8 * (j == 0) + glow, 2))
    # the hipped roof
    for j, half in enumerate((4, 6, 8, 10, 12)):
        for x in range(15 - half, 16 + half):
            T.dot(left + x, deck - 15 + j, 'mt_rock', 4.4 if j == 0 else 3.4 if x < 15 - half + 2 else 2.4 - 0.5 * (j % 2))
    for x in range(3, WIDE - 3):
        T.dot(left + x, deck - 11, W, 1.4)
    # the walkway and its rail
    for x in range(WIDE):
        T.dot(left + x, deck, W, 6.4 if 4 < x < WIDE - 5 else 5.4)
        T.dot(left + x, deck + 1, W, 1.0)
        T.dot(left + x, deck - 4, W, 5.4)
        if x % 6 == 0:
            for y in range(deck - 3, deck):
                T.dot(left + x, y, W, 4.4)


def steps(T, x, deck, low):
    """The steep steps from the walkway's right end down to the rock: a solid dark stringer, a pale tread every second row, a thin rail beside it."""
    W = 'mt_lookout_timber'
    for y in range(deck + 1, low + 1):
        k = math.floor(0.42 * (y - deck - 1))
        for i in range(4):
            T.dot(x + k + i - 1, y, W, 5.8 if (y - deck) % 2 == 1 and i < 3 else 1.0)
    T.dot(x, deck - 4, W, 4.8)
    for y in range(deck - 4, low - 4):
        T.dot(x + math.floor(0.42 * (y - deck + 4)) + 1, y, W, 4.8)


# the figure at the rail, side on, looking left over the valley: k cap, s skin, h hair, j jacket, r its lamplit edge, t trousers, u boots, m mug
WHO = {
    'rest': ['....kkk', '....seh', '....ss.', '....jjr', '...mjjr', '...sjjr', '....tt.', '....tt.', '....uu.'],
    'lift': ['....kkk', '....seh', '...mss.', '...sjjr', '....jjr', '....jjr', '....tt.', '....tt.', '....uu.'],
    'sip': ['....kkk', '...mseh', '...sss.', '....jjr', '....jjr', '....jjr', '....tt.', '....tt.', '....uu.'],
    'half': ['....kkk', '....seh', '....ss.', '.sjjjjr', '...mjjr', '....jjr', '....tt.', '....tt.', '....uu.'],
    'point': ['.s..kkk', '..j.seh', '...jss.', '....jjr', '...mjjr', '....jjr', '....tt.', '....tt.', '....uu.'],
}
WEAR = dict(k=('mt_aqua', 6.4), s=('mt_skin', 7.0), h=('mt_bison', 3.0), e=('mt_skin', 3.4), j=('mt_red', 5.6), r=('mt_red', 7.8), t=('mt_denim', 2.8), u=('mt_bison', 2.0), m=('mt_white', 8.0))


def pose_at(p):
    for last, pose in ((4, 'rest'), (5, 'lift'), (8, 'sip'), (9, 'lift'), (14, 'rest'), (15, 'half'), (21, 'point'), (22, 'half')):
        if p <= last:
            return pose
    return 'rest'


# ---- the two versions

PLAN = {
    True: dict(
        sky=[(0, 1.0), (14, 2.2), (26, 3.8), (34, 5.6), (40, 7.8), (45, 9.8)], seed=4,
        river=dict(spine=[(4, -4), (8, 12), (13, 26), (19, 40)], half=6.4, fade=(18, 44),
                   clouds=((4, 2, 6, 3, 0.42), (15, -2, 6, 3, 0.46), (25, 1, 5, 2.6, 0.36)), lanes=((8, 1, 8, 1.6, 0.62), (20, 0, 7, 1.3, 0.60), (30, 1, 6, 1.4, 0.5))),
        stars=((27, 3, 9.2), (31, 4, 6.4), (36, 1, 7.6), (49, 5, 6.0), (56, 9, 9.0), (61, 2, 6.8), (61, 17, 7.6), (57, 21, 5.6), (46, 8, 5.4), (25, 7, 6.2), (20, 2, 5.6), (1, 24, 6.6), (2, 32, 5.8), (62, 29, 5.6)),
        ridges=(([(0, 42.4), (3, 40), (6, 42), (10, 39), (15, 42.6), (19, 41), (25, 44), (63, 44)], 5.0, 7.4, 5),
                ([(0, 47), (3, 47.6), (9, 44.4), (15, 47.6), (20, 46.4), (63, 47)], 3.8, 6.2, 7),
                ([(0, 50.4), (5, 53), (10, 54), (15, 51), (21, 54), (63, 54)], 2.4, 5.8, 7),
                ([(0, 60), (6, 57), (12, 60), (22, 62), (63, 62)], 0.9, 2.2, 8)),
        mist=(51.0, 1.6, 3.4), lookout=(22, 25, 42), steps=(53, 25, 42),
        rock=dict(outline=[(12, 65), (15, 60), (17, 55), (19, 50), (21, 48), (21, 45), (23, 43), (62, 43), (65, 45), (65, 65)], top=43,
                  faces=((-9, 0, 3.6), (27, -0.5, 2.4), (34, -0.2, 3.2), (43, 0.3, 2.2), (51, 0.5, 3.0), (59, 0.2, 2.0))),
        firs=((14, 61, 'L'), (7, 63, 'S'), (60, 63, 'S')), star=((48, 1), (22, 12))),
    False: dict(
        sky=[(0, 1.0), (14, 2.0), (26, 3.2), (36, 4.6), (46, 7.0), (54, 9.6)], seed=4, clear=(14.5, 27),
        river=dict(spine=[(-2, -4), (2, 10), (7, 24), (12, 36)], half=5.4, fade=(22, 38),
                   clouds=((4, 1, 6, 3, 0.42), (15, -2, 6, 3, 0.46), (25, 1, 5, 2.6, 0.36)), lanes=((8, 1, 8, 1.6, 0.62), (20, 0, 7, 1.3, 0.60), (30, 1, 6, 1.4, 0.5))),
        stars=((58, 3, 8.8), (61, 11, 6.4), (57, 18, 7.4), (62, 25, 6.0), (60, 33, 7.6), (2, 35, 6.0), (24, 1, 5.6), (41, 1, 6.2)),
        ridges=(([(0, 52.4), (3, 50), (6, 52), (10, 49.4), (15, 52.6), (19, 51), (25, 54), (63, 54)], 5.0, 7.4, 5),
                ([(0, 57), (3, 57.4), (9, 54.4), (15, 57.4), (20, 56), (63, 57)], 3.8, 6.2, 6),
                ([(0, 60), (6, 62), (14, 60.6), (21, 63), (63, 63)], 1.8, 4.0, 5)),
        mist=(59.6, 1.4, 3.2), lookout=(22, 43, 54), steps=(53, 43, 54),
        rock=dict(outline=[(14, 65), (17, 61), (20, 60), (21, 57), (23, 55), (61, 55), (65, 57), (65, 65)], top=55,
                  faces=((-9, 0, 3.6), (27, -0.5, 2.4), (34, -0.2, 3.2), (43, 0.3, 2.2), (51, 0.5, 3.0), (59, 0.2, 2.0))),
        firs=((12, 64, 'S'),), star=((19, 32), (1, 41))),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    night(T, P)
    ridges(T, P)
    valley = T.name == T.index('mt_lookout_ridge')
    mist(T, P['mist'] + (valley,), p)
    firs(T, P['firs'])
    rock(T, P['rock'])
    uncross(T)
    twinkle(T, P, p, art)
    meteor(T, P, p)
    left, deck, foot = P['lookout']
    cabin(T, left, deck, foot, glow=0.5 * math.sin(2 * math.pi * p / BEATS))
    steps(T, *P['steps'])
    T.sprite(WHO[pose_at(p)], left - 2, deck - 1, WEAR)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lookout')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('mt_lookout_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
