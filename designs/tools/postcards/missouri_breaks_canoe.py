"""missouri-breaks-canoe: two canoes drift past white sandstone walls on the Upper Missouri, for the Montana series on a 64x64 LED panel.

The picture. A clear, bright afternoon in the Upper Missouri River Breaks. A long bluff of white sandstone climbs to the right: upright flutes, ivory in the sun and slate lilac in shade, dark clefts of unlike length, broken ledges, thin brown
beds, an alcove, and slabs of dark sandstone left on a pillar that stands apart and on a buttress. Dry slopes of grass and sagebrush run down from its foot to a broad, slow, green-blue river, where the white wall lies in broken level bands.
Two open canoes glide along it: a red one near us and a smaller yellow one beyond, two people in each in life jackets, caps and a sun hat. A yellow tent stands under two cottonwoods on the near bank, with a third canoe drawn up beside it (in the
art version), and a small bighorn ram stands with a ewe on the grassy rim.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The canoes glide to the left with one slow stroke and a long rest, four times a loop. The near one slides behind the cottonwoods and the tent and off the edge, the far
one after it; the ram lowers its head to the grass. Each canoe comes in again at the right only after it has gone, on the same lap, and the ram looks up to watch. The white bands in the water waver once, and a breath of wind crosses the leaves.

The face. The river lies six rows lower and the wall is drawn again: low under the date, then climbing in the right column, where the ram stands. Nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'missouri-breaks-canoe'
FRAMES, SPEED = 48, 200
META = {"title": "White Cliffs", "category": "nature",
        "description": "Two canoes drift past the white sandstone cliffs of the Upper Missouri in Montana, a tent under the cottonwoods on the bank and bighorn sheep watching from the rim. "
                       "#montana #canoe #pixelart"}
# the Montana series' dark pair, for pale skies: a clock in deep mountain blue and a date in dark rust
TEXT = ('#08244A', '#561804')

# The series' ramps used here, copied from its opener (going_to_the_sun.py): shadow .. full light, 11 steps (0-10). The mt_breaks_* ones are this design's own.
pk.register_ramps({
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # the far range in haze: blue (0-1), slate lilac (2-4), mauve (5), rose apricot (6-7), apricot light (8-10)
    'mt_range': pk.make_ramp(['#34509C', '#5870B8', '#8C8AC8', '#CCA0B8', '#FCC6A0', '#FFEAC4']),
    # cottonwood leaf: deep teal (0-1), green (2-4), yellow green (5-6), gold green (7-8), pale gold (9-10)
    'mt_cottonwood': pk.make_ramp(['#0C3850', '#18624E', '#4C9444', '#9CC248', '#E6E068', '#FFF8BA']),
    # paintbrush and orange cloth: wine (0-1), red (2-3), scarlet orange (4-5), coral orange (6-7), peach (8-10)
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # cherry-red paint of the bus, a tractor, a barn: plum (0-1), deep cherry (2-3), cherry (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'mt_red': pk.make_ramp(['#3C0A3C', '#7E0E40', '#C2163C', '#F03E3C', '#FF8E72', '#FFDCC4']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    # bright aqua cloth: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mt_aqua': pk.make_ramp(['#10305E', '#126A8A', '#22A4AC', '#5CD4C8', '#AEF0DE', '#F2FEF2']),
    # the white cliffs' sandstone in the afternoon sun: blue violet cracks (0-1), slate lilac shade (2-4), pale stone (5-6), ivory (7-8), white (9-10); no rose in it, so that it never looks like skin
    'mt_breaks_cliff': pk.make_ramp(['#3E477E', '#7480AE', '#A6AFCE', '#D6D3D2', '#F6EBCF', '#FFFCEE']),
    # the dark beds, the caps and the thin dikes: ink plum (0-1), umber (2-4), brown (5-6), tan (7-10)
    'mt_breaks_cap': pk.make_ramp(['#2A2146', '#4C3A54', '#75585A', '#A07C64', '#CDAA80', '#F0DCB0']),
    # dry slopes of sagebrush and grass: deep green blue (0-1), sage (2-4), olive gold (5-6), dry gold (7-8), straw (9-10)
    'mt_breaks_sage': pk.make_ramp(['#1E3E56', '#3C6660', '#728A66', '#AEA868', '#DCC67C', '#F8E8B0']),
    # the broad green-blue river, and on its upper steps the white wall lying in it: deep blue green (0-1), river green blue (2-4), pale green (5-6), pearl (7-8), white (9-10)
    'mt_breaks_river': pk.make_ramp(['#0B3158', '#125A78', '#248792', '#68B0AE', '#BAD8CC', '#F6F6E2']),
})
FINE = ('mt_day',)                    # ramps laid in quarter steps; the others in half steps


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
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


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


# ---- the white wall

def edge(pts):
    """For every column the row of a line through (column, row) points; two points in one column make a sheer step."""
    return np.interp(XX, [q[0] for q in pts], [q[1] for q in pts])


def bluff(T, rim, foot, faces, ledges, hollows=(), cracks=(), beds=(), light=0.0, seed=4, within=None):
    """The white sandstone wall, and any pillar of it. rim, foot: its upper and lower edge as (column, row) points. faces: hand-laid upright flutes from left to right, (column where it starts at mid height, columns it leans for each row down,
    its step), sunlit, half lit and shaded by turns and unlike in width; they jog a pixel at each ledge, so that nothing is a curtain. ledges: (share of the height from rim to foot, how much of its length shows, steps): broken level lines, lit above
    and shaded below; beds: (share, how much of its length shows), thin dark ones. hollows: (polygon, step) alcoves, each with a lit sill. cracks: (points, step), 1 px, ending free."""
    top, low = np.round(edge(rim)), np.round(edge(foot))
    on = (YY >= top) & (YY <= low) & (XX >= rim[0][0]) & (XX <= rim[-1][0]) & (within is None or poly(within))
    tall = np.maximum(low - top, 1)
    v = (YY - top) / tall
    bed = np.zeros((N, N))
    for k, (share, _, _) in enumerate(ledges):
        bed = np.where(v >= share, k + 1, bed)
    jog = np.round(1.9 * (_hash(bed, 3.0 + 0 * bed, seed) - 0.5))
    s, i = np.full((N, N), faces[0][2] * 1.0), np.zeros((N, N))
    for k, (x, lean, step) in enumerate(faces):
        here = XX >= np.floor(x + lean * (YY - 30) + jog * (0.5 + 0.5 * (k % 3)) + 0.5)
        s, i = np.where(here, step, s), np.where(here, k, i)
    wear = vn(XX + 3 * i, YY, 3.4, seed + 1)
    s = s + light + np.where(wear < 0.16, -1.0, 0.0)
    for k, (share, much, up) in enumerate(ledges):
        at = YY - np.round(top + share * tall)
        run = vn(XX, k * 5.0 + 0 * XX, 4.6, seed + 2) < much
        s = s + up * ((at == 0) & run) - 1.6 * up * ((at == 1) & run)
    T.put(on, 'mt_breaks_cliff', whole(np.clip(s, 0, 10), 2))
    for share, run in beds:                                             # thin dark beds, a pixel deep, that break off
        here = on & (YY == np.round(top + share * tall)) & (vn(XX, share * 90 + 0 * XX, 8.0, seed + 3) < run)
        T.put(here, 'mt_breaks_cap', whole(np.where(s > 6, 6.4, 3.6), 1))
    for pts, step in hollows:
        hole = on & poly(pts)
        T.put(hole, 'mt_breaks_cliff', step)
        T.put(hole & ~np.roll(hole, 1, axis=0), 'mt_breaks_cliff', max(0.4, step - 1.4))          # the shadow of its brow
        sill = np.roll(hole, 1, axis=0) & ~hole & on
        T.put(sill, 'mt_breaks_cliff', 8.5)
    for pts, step in cracks:
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            for q in range(int(max(abs(xb - xa), abs(yb - ya))) + 1):
                u = q / max(1, max(abs(xb - xa), abs(yb - ya)))
                x, y = math.floor(xa + (xb - xa) * u + 0.5), math.floor(ya + (yb - ya) * u + 0.5)
                if 0 <= x < N and 0 <= y < N and on[y, x]:
                    T.dot(x, y, 'mt_breaks_cliff', step)
    return on


def slope(T, rim, foot, light=0.0, seed=6):
    """The dry slopes at the wall's feet: pale rubble high up, then grass and sagebrush, worn into shallow folds, with dark round bushes. rim: its ragged upper edge; foot: the last row above the water."""
    top = np.round(edge(rim) + 1.4 * (vn(XX, 0 * XX, 2.6, seed) - 0.5))
    on = (YY >= top) & (YY <= foot)
    u = (YY - top) / np.maximum(foot - top, 1)
    fold = vn(XX + 0.9 * (YY - top), 0 * XX, 5.0, seed + 1)
    s = 7.4 - 2.2 * u + np.select([fold > 0.62, fold < 0.34], [0.9, -1.4], 0.0) + light
    T.put(on, 'mt_breaks_sage', whole(np.clip(s, 0, 10), 1))
    return on


def bushes(T, spots, light=0.0):
    """Sagebrush and willow, round and wider than high: (column, foot row, how wide)."""
    for x, y, w in spots:
        for j in range(max(1, w // 2)):
            for q in range(w - 2 * j if j else w):
                T.dot(x + j + q, y - j, 'mt_breaks_sage', (3.4 if j == max(1, w // 2) - 1 and q < (w + 1) // 2 else 1.6) + light)


def pillar(T, shape, faces, cap):
    """A pillar of white rock that stands apart under a slab of dark sandstone and spreads toward its foot. shape: its outline as (column, row) corners; cap: its rows from the top down, each (first column, last column, row), unlike, the slab jutting further on one side."""
    xs, ys = [q[0] for q in shape], [q[1] for q in shape]
    bluff(T, [(min(xs), min(ys)), (max(xs), min(ys))], [(min(xs), max(ys)), (max(xs), max(ys))], faces, ((0.30, 0.8, 1.0), (0.66, 0.7, 1.0)), seed=9, within=shape)
    for j, (a, b, y) in enumerate(cap):
        for x in range(a, b + 1):
            T.dot(x, y, 'mt_breaks_cap', (6.6 if j == 0 else 4.4) - 2.2 * (x > b - 2))


# ---- the river

def river(T, src, shore, p, deep=26, squash=1.4):
    """The broad slow river from the row below `shore`: one green-blue ramp, a little darker toward us, and the cliffs of the painting `src` turned over in it. They lie on the river's own ramp by their brightness, averaged along the row, in level
    bands two rows deep, a full one and then a thinner, broken one; each band slips a pixel or two sideways and wavers once a loop, in its own time. Gaps of plain water open toward us and the picture wears away."""
    im = np.zeros((N, N, 3))
    src.lay(im)
    g = np.where(src.step >= 0, (im @ np.array([0.299, 0.587, 0.114])) / 255, 0)
    near_ = np.pad(g, ((0, 0), (2, 2)), mode='edge')
    g = sum(near_[:, i:i + N] for i in range(5)) / 5
    at = np.arange(N)
    for y in range(shore + 1, N):
        d = y - shore
        s = np.full(N, np.interp(d, [1, 8, 26], [3.4, 2.8, 2.0]))
        swell = vn(at / 8.0, np.full(N, (y // 2) * 1.7), 1.0, 12)
        s = s + np.where(swell > 0.72, 0.5, np.where(swell < 0.22, -0.5, 0))
        band, low = divmod(d + 1, 3)
        up, u = shore - int((band * 3 + 1) * squash), d / deep
        if 0 <= up < N and u < 1 and low < 3:
            slip = 1.3 * math.sin(band * 2.3) + 0.8 * math.sin(2 * math.pi * p / BEATS + 1.9 * band)
            c = np.clip(at + int(round(slip)), 0, N - 1)
            run = vn((at + round(slip)) / 6.5, np.full(N, band * 2.9 + 0.35 * low), 1.0, 21)
            here = (g[up, c] > 0.3) & (run > (0.04, 0.14, 0.52)[low] + 0.36 * u ** 1.4)
            to = np.interp(g[up, c], [0.3, 0.55, 0.66, 0.80, 0.92], [2.0, 3.6, 5.4, 7.0, 8.2])
            s = np.where(here, to + (s - to) * 0.4 * u, s)
        for x in range(N):
            T.dot(x, y, 'mt_breaks_river', float(whole(s[x], 2)))


# ---- the canoes

# the near canoe, 20 px, going left: L its sunlit bow, R the red side, i the dark inside below the gunwale, k its wet foot
NEAR = ['L..................R',
        'LLiiiiiiiiiiiiiiiiRR',
        'LLLLLLLLLLLLLLLLLRRR',
        '.RRRRRRRRRRRRRRRRRR.',
        '...kkkkkkkkkkkkkk...']
# the far one, 14 px
FAR = ['L............R',
       'LLLLLLLLLLLLRR',
       '.RRRRRRRRRRRR.',
       '...kkkkkkkk...']
# who sits in them, facing left: n a cap or hat, m its peak, h hair, s skin, V the life jacket's sunlit front, v its back, u a sleeve
CREW = {'near': (['.nnn.', 'mnnn.', '.esh.', '.ss..', '.VVv.', 'uVVvv', 'suVvv', '.VVvv'],
                 ['.nnn.', 'nnnnn', '.esh.', '.ssh.', '.VVhv', 'uVVvv', 'suVvv', '.VVvv']),
        'far': (['.nn.', 'mss.', '.VV.', 'uVv.', '.Vv.'], ['mnnn', '.sh.', '.VV.', 'uVv.', '.Vv.'])}
WEAR = {'near': (dict(n=('mt_butter', 7.4), m=('mt_butter', 5.0), h=('mt_bison', 0.8), s=('mt_skin', 5.4), e=('mt_skin', 2.8), V=('mt_aqua', 5.4), v=('mt_aqua', 3.6), u=('mt_denim', 2.6)),
                 dict(n=('mt_denim', 3.8), h=('mt_bison', 2.6), s=('mt_skin', 7.6), e=('mt_skin', 4.8), V=('mt_butter', 6.4), v=('mt_butter', 4.4), u=('mt_white', 6.0))),
        'far': (dict(n=('mt_denim', 3.0), m=('mt_denim', 1.8), s=('mt_skin', 7.0), h=('mt_bison', 1.0), V=('mt_red', 5.8), v=('mt_red', 3.6), u=('mt_red', 4.6)),
                dict(n=('mt_white', 8.0), m=('mt_white', 5.6), s=('mt_skin', 4.6), h=('mt_bison', 0.8), V=('mt_denim', 5.4), v=('mt_denim', 3.2), u=('mt_denim', 4.4)))}
HULLS = {'near': dict(L=('mt_red', 6.4), R=('mt_red', 4.8), i=('mt_red', 1.6), k=('mt_breaks_river', 0.2)), 'far': dict(L=('mt_butter', 6.8), R=('mt_butter', 4.6), k=('mt_breaks_river', 0.4))}
SEATS = {'near': (4, 12), 'far': (2, 8)}
# the paddles, as (column, row) from the paddler's left column and the gunwale's row, from the upper hand to the blade, whose pixels are the last two (near) or the last one (far): reach, pull, finish, then up and forward again across the knees
STROKES = {'near': {'reach': ((3, -3), (2, -2), (1, -1), (0, 0), (-1, 1), (-2, 2), (-2, 3), (-3, 4)), 'pull': ((-1, -3), (-1, -2), (0, -1), (0, 0), (1, 1), (1, 2), (2, 3), (2, 4)),
                    'finish': ((-1, -2), (0, -1), (1, 0), (2, 0), (3, 1), (4, 2), (5, 3), (6, 3)), 'rest': ((5, -3), (4, -3), (3, -2), (2, -2), (1, -1), (0, -1), (-1, 0), (-2, 0))},
           'far': {'reach': ((1, -2), (0, -1), (-1, 0), (-2, 1), (-3, 2)), 'pull': ((-1, -2), (-1, -1), (0, 0), (0, 1), (1, 2)), 'finish': ((-1, -1), (0, 0), (1, 0), (2, 1), (3, 2)), 'rest': ((3, -2), (2, -2), (1, -1), (0, -1), (-1, 0))}}


def canoe(T, x, y, kind, stroke='rest', other='rest'):
    """One canoe with its left end at column x, its gunwale's lower edge on row y and its waterline always on one row. stroke: the bow paddler's, on our side of the hull; other: the stern paddler's on the far side, whose blade the hull hides."""
    hull = NEAR if kind == 'near' else FAR
    water_ = T.index('mt_breaks_river')
    for (seat, who, wear, how, ours) in zip(SEATS[kind], CREW[kind], WEAR[kind], (stroke, other), (True, False)):
        T.sprite(who, x + seat, y, wear)
        if not ours:
            for a, b in STROKES[kind][how]:
                if b < 0:
                    T.dot(x + seat + a, y + b, 'mt_plank', 7.6)
    T.sprite(hull, x, y + len(hull) - 2, HULLS[kind])
    low = y + len(hull) - 2
    for a, long, d in (((2, 7, 1), (11, 6, 1), (5, 8, 2), (9, 4, 3)) if kind == 'near' else ((2, 4, 1), (8, 3, 1), (4, 4, 2))):      # its own colour in the water, broken and dull
        for q in range(x + a, x + a + long):
            if 0 <= q < N and low + d < N and T.name[low + d, q] == water_:
                T.dot(q, low + d, HULLS[kind]['R'][0], 3.6 - 0.5 * d)
    path = STROKES[kind][stroke]
    for j, (a, b) in enumerate(path):
        blade = j >= len(path) - (2 if kind == 'near' else 1)
        T.dot(x + SEATS[kind][0] + a, y + b, 'mt_plank', 9.4 if blade else 8.4 if kind == 'near' else 2.6)


# ---- the bighorn

# a ram, 6 x 4 px, facing left, on the scale of the far canoe's people: B its dark back, b its side and legs, f its face, c the dark gap in the curl, C the pale curled horn, W the white rump
SHEEP = {'up': ['.CC...',
                'fcCBB.',
                '.CbbbW',
                '..b.b.'],
         'down': ['......',
                  '..BBB.',
                  '.CCbbW',
                  'fCb.b.']}
# the ewe beside it, 4 x 3 px, without the curl; in the art she looks up while the ram grazes; on the face, where she stands beside the date, she keeps still
EWE = {'up': ['f...', 'bBBW', '.b.b'], 'down': ['....', '.BBW', 'fb.b']}
SHEEP_INK = dict(B=('mt_bison', 3.8), b=('mt_bison', 2.6), f=('mt_bison', 3.2), c=('mt_bison', 0.8), C=('mt_breaks_cap', 8.8), W=('mt_white', 8.4))


# ---- the bank, the cottonwoods, the camp

def cottonwood(T, trunks, clumps, light=0.0, seed=2):
    """A cottonwood: pale, furrowed stems, each a path of (column, row, width) points that forks into the leaves; then its crown: clumps of leaf (column, row, radius across, radius up) laid by hand, unlike, far ones first, each with a pale ragged top
    toward the sun and a dark foot."""
    for pts in trunks:
        P = along([(a, b) for a, b, _ in pts], 20)
        W = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(pts)), [q[2] for q in pts])
        for (x, y), w in zip(P, W):
            left = math.floor(x - w / 2 + 0.5)
            for q in range(max(1, int(round(w)))):
                T.dot(left + q, math.floor(y), 'mt_breaks_cap', 7.4 if q == 0 and w >= 1.5 else 4.8 if q < w - 1 else 3.0)
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.46 * (vn(XX, YY, 1.5, seed + k) - 0.5)
        own = -0.6 * u - 0.8 * v + 0.7 * (vn(XX, YY, 1.8, seed + 20 + k) - 0.5)
        T.put(d < 1, 'mt_cottonwood', whole(3.0 + light + np.select([own > 0.6, own > 0.1, own > -0.5], [3.2, 1.6, 0.0], -1.6), 1))


# a third canoe, drawn up on the grass, 14 px
DRAWN = ['b............b', 'bbiiiiiiiiiibB', 'bbbbbbbbbbbbBB', '.BBBBBBBBBBBB.', '..kkkkkkkkkk..']
DRAWN_INK = dict(b=('mt_plank', 7.0), B=('mt_plank', 4.6), i=('mt_plank', 1.6), k=('mt_cottonwood', 0.4))
TENT = ['....oooo.....',
        '..oOOOOddd...',
        '.oOOqOOdddd..',
        '.OOqqOOddddd.',
        'oOOqqqOddddd.',
        'OOqqqqOOddddd',
        'OOqqqqOOddddd',
        'kkkkkkkkkkkkk']
TENT_INK = dict(o=('mt_butter', 8.6), O=('mt_butter', 7.0), d=('mt_butter', 4.2), q=('mt_brush', 1.6), k=('mt_cottonwood', 0.4))


def bank(T, edge_, seed=8):
    """The near bank: shaded grass with a ragged upper edge, sunlit at the water."""
    top = np.round(edge(edge_) - 1.3 * (vn(XX, 0 * XX, 1.3, seed) > 0.62))
    on = YY >= top
    s = 2.6 + 1.2 * (vn(XX, YY, 3.0, seed + 1) > 0.62) - 1.0 * (vn(XX, YY, 2.2, seed + 2) > 0.66)
    T.put(on, 'mt_cottonwood', whole(s + 2.6 * (YY - top < 1) + 1.0 * (YY - top == 1), 1))


PLAN = {
    True: dict(
        sky=[(0, 0.25), (7, 1.0), (14, 2.25), (22, 3.5), (28, 5.0), (33, 7.0)], shore=37,
        far=[(-1, 28), (5, 27), (9, 28), (13, 27), (16, 29), (26, 28), (34, 30), (40, 30)],
        top=[(34, 14), (38, 10), (42, 8.6), (47, 10), (50, 12)],
        rim=[(28, 18), (30, 17), (31, 16), (32, 14), (35, 13), (36, 10), (46, 10), (46, 11), (49, 11), (49, 8), (55, 7), (56, 5), (64, 4)], foot=[(28, 32), (34, 32), (46, 33), (64, 34)],
        faces=((28, 0, 8.8), (30, 0.03, 3.2), (32, -0.02, 9.4), (34, 0.03, 7.0), (36, 0.02, 3.6), (38, -0.02, 9.0), (39.5, 0, 9.8), (42, 0.04, 6.4), (44, 0.06, 3.0), (49, -0.06, 8.8), (50.5, -0.03, 9.8), (53, 0.03, 7.2), (55, 0.03, 3.4), (57, -0.02, 9.2),
               (60, 0.04, 6.6), (62, 0.02, 3.0)),
        ledges=((0.16, 0.6, 0.9), (0.40, 0.7, 0.9), (0.66, 0.6, 1.0), (0.88, 0.7, 0.8)), hollows=(([(39, 29), (38.6, 25), (40, 23), (43, 22.2), (44.6, 24.4), (44.2, 28), (42, 29)], 3.2),), beds=((0.13, 0.55),),
        cracks=((((34, 18), (34, 25)), 4.4), (((40, 20), (41, 30)), 4.0), (((45, 12), (46, 22), (47, 33)), 1.0), (((52, 14), (52, 19)), 4.6), (((55.6, 9), (56, 18)), 1.2), (((31, 19), (31, 29)), 1.4), (((59, 17), (59, 27)), 4.0)),
        pillars=(dict(shape=[(21.4, 19), (25.6, 19), (25.6, 22), (26.6, 23), (26.6, 27), (28.6, 28), (28.6, 33), (17.4, 33), (18.6, 29), (20.4, 28), (20.4, 24), (21.4, 23)], faces=((16, 0, 9.4), (22.6, 0.0, 7.0), (24, 0.06, 3.4)), cap=((20, 23, 17), (20, 26, 18), (21, 26, 19))),),
        caps=((50, 52, 6, 1), (49, 53, 7, 1)), turf=((35, 38, 10, 5.6), (38, 47, 9, 4.6)), slope=[(0, 32), (8, 33), (18, 31), (24, 32), (28, 29.5), (33, 32), (37, 29.5), (43, 32), (48, 29), (54, 33), (58, 31), (64, 32)],
        bushes=((24, 35, 4), (33, 37, 3), (38, 34, 3), (46, 36, 5), (57, 35, 4), (62, 37, 4)),
        near=(25, 51), distant=(46, 42), sheep=(37, 8), ewe=(44, 8),
        bank=[(0, 57), (12, 57), (20, 58.6), (33, 59.4), (40, 61), (46, 63), (50, 65)], tent=(6, 60),
        trees=(([[(15, 60, 2), (15, 50, 2), (16, 42, 2), (14, 34, 1)], [(16, 43, 1), (18, 38, 1), (19, 35, 1)]], ((19, 34, 3.6, 2.8), (11, 33, 4.4, 3.4), (15, 29, 4.6, 3.4))),
               ([[(3.6, 61, 3), (3.6, 50, 3), (2, 40, 3), (3, 30, 2), (4, 22, 1)], [(2, 42, 2), (7, 33, 1), (9, 26, 1)]], ((1, 28, 4, 3), (6, 30, 4, 3), (-1, 32, 5, 4), (9, 25, 5.5, 4), (1, 22, 6, 5), (7, 17, 5.5, 4.5), (0, 12, 6, 5))))),
    False: dict(
        sky=[(0, 1.0), (4, 1.75), (14, 2.25), (24, 3.25), (31, 4.5), (38, 7.0)], shore=43,
        far=[(-1, 35), (5, 34), (9, 35), (13, 34), (16, 36), (26, 35), (34, 37), (40, 37)],
        top=[(49, 18), (51, 14), (54, 13), (55, 13)],
        rim=[(25, 30), (27, 29), (28, 27), (34, 26), (40, 26), (40, 25), (45, 25), (46, 21), (49, 20), (48, 16), (49, 13), (61, 12), (61, 11), (64, 11)], foot=[(25, 39), (34, 39), (46, 39.6), (64, 40)],
        faces=((25, 0, 8.8), (27, 0.03, 3.2), (29, -0.02, 9.4), (31, 0.03, 7.0), (33, 0.02, 3.6), (35, -0.02, 9.0), (37, 0, 9.8), (39.5, 0.04, 6.4), (41, 0.06, 3.0), (45.5, -0.05, 8.8), (47, -0.03, 9.8), (50, 0.03, 6.8), (52, 0.03, 3.4), (55, -0.02, 9.4), (58, 0.02, 7.0), (60, 0.02, 3.0), (62, -0.01, 9.0)),
        ledges=((0.16, 0.6, 0.9), (0.40, 0.7, 0.9), (0.66, 0.6, 1.0), (0.88, 0.7, 0.8)), hollows=(), beds=((0.13, 0.55),),
        cracks=((((42, 27), (43, 33), (43, 39)), 1.0), (((60, 12), (60, 24)), 1.2), (((53, 20), (53, 33)), 1.4), (((37, 29), (37, 36)), 4.0), (((28, 31), (28, 37)), 1.4), (((48, 25), (48, 32)), 4.4), (((57, 26), (57, 36)), 4.4)),
        pillars=(dict(shape=[(18.4, 29), (22.6, 29), (22.6, 32), (23.6, 33), (23.6, 36), (25.6, 37), (25.6, 41), (14.4, 41), (15.6, 38), (17.4, 37), (17.4, 34), (18.4, 33)], faces=((13, 0, 9.4), (19.6, 0.0, 7.0), (21, 0.06, 3.4)), cap=((17, 20, 27), (17, 23, 28), (18, 23, 29))),),
        caps=((47, 49, 19, 1), (46, 49, 20, 1)), turf=((49, 50, 13, 5.6), (51, 60, 12, 4.6), (61, 63, 11, 5.2)), slope=[(0, 38), (8, 39), (18, 38), (24, 39), (29, 37), (33, 39), (38, 37), (43, 39), (48, 36.5), (54, 39), (58, 37), (64, 38)],
        bushes=((24, 41, 4), (33, 43, 3), (38, 40, 3), (46, 42, 5), (57, 41, 4), (62, 43, 4)),
        near=(25, 56), distant=(46, 48), sheep=(55, 11), ewe=(50, 11),
        bank=[(0, 60), (10, 60), (18, 61), (25, 62.5), (30, 65)], tent=(6, 62),
        trees=(([[(15, 63, 2), (15, 55, 2), (16, 48, 2), (14, 41, 1)], [(16, 49, 1), (18, 44, 1), (19, 41, 1)]], ((18, 41, 3.2, 2.6), (11, 40, 4.2, 3.2), (14, 36.6, 4, 3))),
               ([[(3.6, 63, 3), (3.6, 55, 3), (2, 46, 3), (3, 38, 2), (4, 32, 1)], [(2, 47, 2), (6, 40, 1), (8, 34, 1)]], ((0, 36, 4, 3), (5, 38, 3.6, 2.6), (-1, 40, 5, 4), (7, 33, 4.6, 3.6), (1, 31, 5, 4), (5, 26, 4.2, 4), (-1, 21, 5, 4))))),
}


def land(P):
    """Everything that stands beyond the river, without the sky: it is painted once for the picture and once to be turned over in the water."""
    T, shore = Tones(), P['shore']
    far = np.round(edge(P['far']))
    T.put((YY >= far) & (YY <= shore) & (XX <= 40), 'mt_range', whole(4.4 - 0.8 * (vn(XX, YY * 2, 4.0, 3) > 0.6), 1))
    T.put((YY >= far + 1) & (YY <= far + 2 + (vn(XX, 0 * XX, 3.0, 5) > 0.5)) & (XX <= 40) & (XX >= 20) & (vn(XX, 0 * XX, 5.0, 7) > 0.35), 'mt_breaks_cliff', 6.4)
    back = np.round(edge(P['top']))
    T.put((YY >= back) & (YY <= shore - 6) & (XX >= P['top'][0][0]) & (XX <= P['top'][-1][0]), 'mt_breaks_sage', whole(5.6 - 1.6 * (vn(XX, YY, 3.0, 2) > 0.6), 1))
    for q in P['pillars']:
        pillar(T, **q)
    bluff(T, P['rim'], P['foot'], P['faces'], P['ledges'], P['hollows'], P['cracks'], P['beds'])
    slabs(T, P['caps'])
    for a, b, y, s in P['turf']:                                                    # dry grass over brown earth, where the sheep stand
        for x in range(a, b + 1):
            T.dot(x, y, 'mt_breaks_sage', s)
            T.dot(x, y + 1, 'mt_breaks_cap', 4.4 - 1.2 * (x % 3 == 0))
    slope(T, P['slope'], shore)
    bushes(T, P['bushes'])
    return T


def slabs(T, caps):
    """Slabs of dark sandstone left on the wall's buttresses: (first column, last column, row, rows deep)."""
    for a, b, y, deep in caps:
        for x in range(a, b + 1):
            for j in range(deep):
                T.dot(x, y + j, 'mt_breaks_cap', 5.6 - 1.8 * (x >= b - 1))


# how far each canoe glides, pose by pose, over one stroke and its long rest: 21 and 20 px, so four of them make a lap of 84 px for the near canoe and 80 for the far one, each longer than the panel and the canoe together
GLIDE = {'near': (2, 3, 4, 3, 3, 2, 2, 2), 'far': (2, 3, 3, 3, 3, 2, 2, 2)}
LATER = {'near': 0, 'far': 5}                                                  # the poses by which the far canoe's strokes fall after the near one's
STROKE = ('reach', 'pull', 'finish', 'rest', 'rest', 'rest', 'rest', 'rest')


def canoe_at(x, kind, p):
    """The column of a canoe's left end at pose p, and how far it is in its stroke (0 to 7). It leaves at the left edge and only then comes in at the right, on the same lap."""
    way, late = GLIDE[kind], LATER[kind]
    gone = sum(way[(q - late) % 8] for q in range(p))
    lap, long = 4 * sum(way), len((NEAR if kind == 'near' else FAR)[0])
    x -= gone
    return (x if x > -long else x + lap), (p - late) % 8


def ram(p):
    """The bighorn: it watches the canoes, lowers its head to the grass while the near one is away, and looks up again when that comes back."""
    return 'down' if 12 <= p <= 22 else 'up'


_STILL = {}


def still(art):
    """What never moves, painted once: (sky and far bank, the far bank alone to be mirrored, the near bank with its trees and camp)."""
    if art not in _STILL:
        P = PLAN[art]
        A, L, B = Tones(), land(P), Tones()
        sky(A, P['sky'])
        over(A, L)
        for trunks, clumps in P['trees'][:1]:
            cottonwood(B, trunks, clumps, light=-0.5, seed=5)
        bank(B, P['bank'])
        for trunks, clumps in P['trees'][1:]:
            cottonwood(B, trunks, clumps)
        C = Tones()
        over(C, A)
        river(C, L, P['shore'], 0)
        over(C, B)
        uncross(C)
        leaf = (B.step >= 0) & (B.name == B.index('mt_cottonwood'))
        round_ = sum(np.roll(leaf, (j, i), (0, 1)) for j in (-1, 0, 1) for i in (-1, 0, 1) if i or j)
        B.put((B.step < 0) & (round_ >= 5) & (YY < P['shore']), 'mt_cottonwood', 1.4)    # no scraps of the far hills in the crowns
        over(C, B, (round_ >= 5) & (YY < P['shore']) & ~leaf)
        near_ = B.step >= 0
        for part, on in ((A, (YY <= P['shore']) & ~near_), (B, near_)):              # the tidied pixels go back to the part they came from
            over(part, C, on)
        B.sprite(TENT, P['tent'][0], P['tent'][1], TENT_INK)
        if art:
            B.sprite(DRAWN, P['tent'][0] + 15, P['tent'][1] + 2, DRAWN_INK)
        _STILL[art] = A, L, B
    return _STILL[art]


def breeze(T, art, p):
    """A soft breath of wind through the cottonwoods: one step of light that wanders across the leaves once a loop."""
    at = (XX + 0.8 * YY) / 46.0 + 0.5 * (vn(XX, YY, 3.0, 31) - 0.5) - p / BEATS
    on = (T.name == T.index('mt_cottonwood')) & (np.cos(2 * math.pi * at) > 0.72) & (YY < 46) & (art | (YY > 29) | (XX < 8))
    T.step = np.where(on, np.clip(T.step + 1.0, 0, 10), T.step)


def scene(art, p=0):
    P = PLAN[art]
    A, L, B = still(art)
    T = Tones()
    over(T, A)
    river(T, L, P['shore'], p)
    T.sprite(SHEEP[ram(p)], P['sheep'][0], P['sheep'][1], SHEEP_INK)
    T.sprite(EWE['up' if not art or 11 <= p <= 23 else 'down'], P['ewe'][0], P['ewe'][1], SHEEP_INK)
    for kind, (x0, y) in (('far', P['distant']), ('near', P['near'])):
        x, beat_ = canoe_at(x0, kind, p)
        long, deep = (20, 3) if kind == 'near' else (14, 2)
        for a, b, row in ((1, 4, deep), (6, 8, deep), (3, 6, deep + 1)):                # the smooth wake, soon gone
            for q in range(x + long + a, x + long + b):
                if 0 <= q < N and x < N - 4:
                    T.dot(q, y + row, 'mt_breaks_river', 5.5)
        canoe(T, x, y, kind, STROKE[beat_], STROKE[(beat_ - 1) % 8])
    over(T, B)
    breeze(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
