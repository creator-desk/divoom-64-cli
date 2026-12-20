"""churchill-river-canoes: two loaded canoes run a tongue of fast water between granite shelves on the Churchill River, gold birches, an otter watching; Saskatchewan on a 64x64 LED panel.

The picture. A clear September afternoon on the Churchill River in northern Saskatchewan, where the river runs through the granite of the Shield from lake to lake. We stand on a low shelf of pink-grey granite on the
near bank and look across a rapid. Upstream, on the right, the river comes in calm from a wide reach under a far shore of dark spruce flecked with gold. At the rapid it squeezes between two shelves of granite, a long low one
on the far side and a jut of our own shelf on the near side, and drops through the gap as a smooth dark tongue: a V of glassy water pointing downstream, edged on both sides by white water spilling off the rock. Below
its point the water piles into standing waves with white crests, and runs on to the left. On the far shelf a stand of white birches in full gold leaf rises among dark spruce; a near birch stands at the right edge of
our shelf. A river otter lies on the near rock with its head up, watching the canoes.

The canoes. Two plain tripping canoes without names, one green and one orange, each with two paddlers in plain modern clothes and life vests, and a pack lashed in between them. The bow paddler's blade goes in on our side,
the stern paddler's on the far side, so the hull hides that blade. Each canoe has a high bow and a lower stern.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The canoes come in from behind the near birch one after the other, line up on the calm water above the rapid, slide down the tongue, ride the
standing waves, the hull lifting a row on each crest, and go off downstream to the left; each comes round once a loop. They move in turn, never on the same pose, 6 px each time, so the white water and one canoe are
all that change at once. Frame 0 shows the tongue clear between them: the green canoe in the waves, the orange one lined up above the gap. The otter rises tall on its forelegs while a canoe is in the rapid in front of
it and settles back, head still up, while the next one waits; the sheen on the tongue slides down it and the white water runs with the river.

The face. The clock and date sit on plain blue sky; the birches stand in the side columns and the far shore lies below row 28, so nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m; a tripping canoe 5 m long; a river otter 1.1 m long with its tail, 0.3 m at the shoulder). The eye is 4 m above the water on the near shelf, 62 px to the panel's width; the horizon lies
hidden behind the far shore at row 20 (art). The canoes run about 12 m away at 5 px a metre, their waterline 21 rows below the horizon: a hull of 24 px, a seated paddler 5 px above the gunwale. The otter lies on a hump
of our shelf 1.6 m above the river and 4.3 m away, at 14.5 px a metre: 16 px from nose to tail tip, 4 px at the shoulder, its head up to 7 rows. The far shelf is 22 m away (2.8 px a metre), so its birches of 12 m run
off the top of the panel; the far shore is about 150 m away, its spruce 7 px. The face keeps the same eye and scale with the horizon at row 28, so everything sits 8 rows lower and the nearest rock is cut off.

Ramps and helpers are the series' own, copied from prairie_grain_train.py (saskatchewan-g); this design adds sk_churchill_river (dark Shield water to a sky sheen), sk_churchill_foam (white water, blue where thin),
sk_churchill_granite (pink-grey granite), sk_churchill_lichen (grey-green lichen and moss), sk_churchill_otter (the otter) and sk_churchill_green (the green canoe)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'churchill-river-canoes'
FRAMES, SPEED = 48, 200
META = {"title": "Churchill River", "category": "nature",
        "description": "Two loaded canoes run a smooth tongue of fast water between shelves of pink granite on the Churchill River in northern Saskatchewan, gold birches above the rapid, "
                       "while a river otter watches from the rock. #saskatchewan #canoe #pixelart"}
# the series' dark pair, for pale skies: a clock in deep prairie blue and a date in saskatoon-berry wine
TEXT = ('#0A2252', '#5C1236')

# The series' ramps used here (from the opener), and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear prairie day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8), warm haze at the horizon (9-10)
    'sk_day': pk.make_ramp(['#1A46A8', '#2A66C6', '#4A8ADC', '#82B2EA', '#C4DAEE', '#FFE8C8']),
    # towering cumulus: blue violet shade (0-1), lilac (2-3), pale lilac (4-5), rose pearl (6-7), cream (8-9), white gold (10)
    'sk_cumulus': pk.make_ramp(['#464C8E', '#7676A8', '#A8A4C4', '#D8C8D0', '#FFE4CC', '#FFF8EA']),
    # aspen gold, here the birches' leaves: plum brown shade (0-1), olive (2-3), amber (4-5), gold (6-7), lemon (8-9), pale (10)
    'sk_aspen': pk.make_ramp(['#463650', '#6E6A3C', '#C49A2E', '#F2C830', '#FFE66A', '#FFF8C4']),
    # spruce: ink (0-1), blue green (2-3), spruce (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'sk_spruce': pk.make_ramp(['#081A36', '#0E3A4A', '#1C5E52', '#3A8664', '#80B484', '#CCE6AA']),
    # white paint, here birch bark: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'sk_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # weathered wood, here gunwales and paddles: ink violet (0-1), slate (2-3), mauve silver (4-5), warm silver (6-7), silver straw (8-9), sunlit (10)
    'sk_timber': pk.make_ramp(['#24204A', '#4C4470', '#7E7090', '#B09C9C', '#DCC6AE', '#FFF0D4']),
    # red: life vests: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'sk_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # orange cloth, here the orange canoe: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'sk_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # yellow cloth: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'sk_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'sk_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'sk_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'sk_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sk_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # fur, hair, bark, dark animals: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'sk_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # the river on the Shield: ink (0-1), dark tea-blue (2-3), deep blue (4-5), blue (6-7), sky sheen (8-9), pale shine (10)
    'sk_churchill_river': pk.make_ramp(['#0A1A34', '#123656', '#1E567C', '#3C80AC', '#86B6D8', '#DCEEF4']),
    # white water: deep blue where thin (0-1), blue (2-3), pale blue (4-5), blue white (6-7), white (8-9), bright (10)
    'sk_churchill_foam': pk.make_ramp(['#24467C', '#4C78AA', '#88AED0', '#C2D8E6', '#EAF2F0', '#FFFFF8']),
    # pink-grey Shield granite: violet ink (0-1), slate mauve (2-3), mauve grey (4-5), pink grey (6-7), pale pink (8-9), sunlit cream (10)
    'sk_churchill_granite': pk.make_ramp(['#262446', '#4E4466', '#7E6C82', '#AC8F98', '#D4B6AE', '#FBE8D8']),
    # lichen and moss on the rock: slate (0-1), grey green (2-3), sage (4-5), pale sage (6-7), pale (8-9), lit (10)
    'sk_churchill_lichen': pk.make_ramp(['#262E48', '#3E5654', '#66806A', '#98A884', '#C8D0A8', '#F2F4D8']),
    # the river otter: ink (0-1), dark brown (2-3), brown (4-5), lit brown (6-7), pale throat (8-9), cream (10)
    'sk_churchill_otter': pk.make_ramp(['#140C1A', '#36202A', '#5A3830', '#8A5A40', '#C29A70', '#F2DCB8']),
    # the green canoe: ink (0-1), deep green (2-3), green (4-5), bright green (6-7), pale green (8-9), lit (10)
    'sk_churchill_green': pk.make_ramp(['#0E2030', '#18463E', '#246E4A', '#46A05A', '#90CC80', '#E6F6CC']),
})
FINE = ('sk_day', 'sk_churchill_river', 'sk_churchill_foam')       # ramps laid in quarter steps; the others in half steps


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


def vnp(x, y, sx, sy, seed=0, period=8):
    """Smooth value noise like vn, cells sx columns by sy rows, repeating every `period` cells across, so a texture sliding sx * period columns a loop comes back to itself."""
    fx, fy = np.asarray(x, float) / sx, np.asarray(y, float) / sy
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    xa, xb = np.mod(x0, period), np.mod(x0 + 1, period)
    a, b = _hash(xa, y0, seed), _hash(xb, y0, seed)
    c, e = _hash(xa, y0 + 1, seed), _hash(xb, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (e - c) * tx) * ty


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


def sky(T, stops, ramp='sk_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cumulus(T, lobes, base, light=0.0, ramp='sk_cumulus', on=None, seed=3):
    """A towering cumulus. lobes: hand-laid (column, row, radius across, radius up, step), few, large and unlike, painted far to near; each is its own ball shaded in five flat tones round its brow at the upper left,
    with a slightly knobbed edge, and `step` lowers the lobes away from the sun. The last rows above `base` fall into a flat violet shade with a ragged end, cut level on `base`. on: where it may lie (a mask)."""
    k = T.index(ramp)
    cloud = np.zeros((N, N), bool)
    for i, (x, y, a, b, step) in enumerate(lobes):
        u, v = (XX - x) / a, (YY - y) / b
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed) - 0.05 * np.sin(9 * turn + 2.9 * i)
        face = np.hypot(u + 0.42, v + 0.60)
        tone = np.select([face < 0.48, face < 0.82, face < 1.12, face < 1.42], [2.0, 1.0, -0.5, -2.0], -2.5)
        here = (d < 1) & (YY <= base)
        if on is not None:
            here &= on
        T.put(here, ramp, whole(np.clip(step + tone + light, 0.5, 9.6), 2))
        cloud |= here
    first = base - 2 - np.round(1.6 * vn(XX, 0 * XX, 6.0, seed + 12))
    shade_ = cloud & (YY >= first)
    T.step = np.where(shade_, np.where(YY == first, 3.0, 2.0) + light, T.step)
    T.name = np.where(shade_, k, T.name)


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14, ramp='sk_spruce'):
    """A narrow spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'sk_fur', max(0.6, 2.4 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, ramp, whole(3.4 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + light, 1))


def sh(pts, dy):
    """Hand-laid (column, row) points moved down by dy rows."""
    return [(x, y + dy) for x, y in pts]


def stroke(T, pts, ramp, step, dy=0):
    """A 1 px line through hand-laid points."""
    for x, y in along(sh(pts, dy)):
        T.dot(x, y, ramp, step)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the far shore and the reach above the rapid

def far_shore(T, P):
    """The far shore of the reach, about 150 m off: a low wall of spruce with a few gold crowns among them, pointed tips at unlike heights, a broken pale line of rock at the water; its dark mirror under it."""
    w, x0 = P['shore'], P['shore_from']
    top = w - 3.0 - 1.6 * vn(XX, 0 * XX, 5.0, 21)
    for x, h in P['tips']:
        top = np.minimum(top, np.where(np.abs(XX - x) <= 0.5, w - h, np.where(np.abs(XX - x) <= 1.5, w - h + 2.5, 99)))
    if 'tips_low' in P:
        a, b, r = P['tips_low']
        top = np.where((XX >= a) & (XX <= b), np.maximum(top, r), top)
    top = np.round(top)
    wood = (XX >= x0) & (YY >= top) & (YY < w)
    lit = vn(XX * 1.3, YY, 2.0, 22)
    T.put(wood, 'sk_spruce', whole(2.2 + 1.2 * (YY == top) + 0.8 * (lit > 0.6) - 0.6 * (YY >= w - 1), 2))
    gold = wood & (vn(XX, YY * 1.6, 2.2, 23) > 0.68) & (YY > top) & (YY < w - 1)
    T.put(gold, 'sk_aspen', whole(4.4 + 1.2 * (lit > 0.5), 2))
    T.put((XX >= x0) & (YY == w) & (vn(XX, 0 * XX, 1.4, 24) > 0.35), 'sk_churchill_granite', 6.0)


def river(T, P):
    """The river from the far shore down to our shelf: the reach far off pale with the sky, darkening toward us and toward the gap; the spruce mirrored dark under the far shore, and a few level bars of light, broken."""
    d = P['dy']
    s = np.interp(YY - d, [22, 25, 31, 38, 48], [6.2, 5.6, 4.6, 3.8, 3.2])
    on = YY > P['shore']
    T.put(on, 'sk_churchill_river', whole(s, 4))
    w = P['shore']
    mirror = (YY > w) & (YY <= w + 2) & (XX >= P['shore_from']) & (vn(XX * 0.7, YY * 3, 1.5, 25) > 0.25)
    T.put(mirror, 'sk_churchill_river', whole(s - 2.2 + 0.6 * (YY == w + 2), 4))
    for r, a, b in P['bars']:
        y = r + d
        for x in range(a, b):
            if not (x in (a, b - 1) and (x + r) % 2):
                T.dot(x, y, 'sk_churchill_river', float(whole(s[y, x] + 1.5, 4)))


# ---- rock and trees

def slabs(T, faces, dy=0, ramp='sk_churchill_granite', seed=31):
    """Granite laid by hand: faces of (corners, step), painted in order from far to near, each one flat tone with a faint grain of half a step; its top row is a lit lip a step paler and its last row the shadow
    of the step down to the next face, 2.5 steps darker, so the shelves break in straight steps and never round into flesh."""
    for i, (pts, step) in enumerate(faces):
        on = poly(sh(pts, dy))
        g = vn(XX * 1.2, YY * 2.0, 1.6, seed + i)
        lip = on & ~np.roll(on, 1, axis=0)
        foot = on & ~np.roll(on, -1, axis=0)
        T.put(on, ramp, whole(step + 0.5 * (g > 0.72) - 0.5 * (g < 0.2), 2))
        T.put(lip, ramp, step + 1.0)
        T.put(foot, ramp, step - 2.5)


def cracks(T, lines, dy=0, ramp='sk_churchill_granite', step=1.6):
    for pts in lines:
        stroke(T, pts, ramp, step, dy)


def lichen(T, on, seed=33):
    """Lichen and moss on the rock: a few flat grey-green patches, and single rust-orange specks kept apart."""
    n = vn(XX, YY * 1.5, 2.4, seed)
    T.put(on & (n > 0.74), 'sk_churchill_lichen', whole(5.0 + 1.4 * (vn(XX, YY, 1.2, seed + 1) > 0.5), 2))


def humps(T, humps_, dy=0, ramp='sk_churchill_granite', seed=35):
    """The near shelf: rounded humps of Shield granite worn smooth by ice, each a flattened dome (column, row of its middle, half width, half height, how high it is lit) lit from the upper left and rounded to
    whole steps, so its faces stay flat; painted far to near, each nearer hump with a dark seam where it overlaps the one behind, and a few straight cracks running down it."""
    L = np.array([-0.55, -0.62, 0.56])
    for i, (cx, cy, rx, ry, top) in enumerate(humps_):
        u, v = (XX - cx) / rx, (YY - cy - dy) / ry
        r2 = u * u + v * v
        on = r2 < 1.0
        z = np.sqrt(np.clip(1 - r2, 0, 1)) * 0.8
        lum = np.clip((u * L[0] + v * L[1] + z * L[2]) / np.sqrt(u * u + v * v + z * z + 1e-6), -1, 1)
        g = vn(XX * 1.3, YY * 2.0, 1.8, seed + i)
        st = whole(top - 2.6 + 3.2 * lum + 0.5 * (g > 0.74) - 0.5 * (g < 0.18), 1)
        rim = on & ~np.roll(on, 1, axis=0)
        T.put(on, ramp, st)
        T.put(rim & (YY > 40 + dy), ramp, 2.0)


def plants(T, tufts, dy=0):
    """Small September plants in the cracks of the rock: (column, row, kind); 'red' a mat of bearberry, small dark leaves and a few red berries, 'grass' a tuft of pale grass."""
    for x, y, kind in tufts:
        y += dy
        if kind == 'red':
            T.sprite(['.gGg.', 'gRgRG', '.ggg.'], x, y, dict(g=('sk_churchill_green', 1.6), G=('sk_churchill_green', 3.0), R=('sk_red', 5.4)))
        else:
            T.sprite(['g..g.', '.gGkG'], x, y, dict(g=('sk_churchill_lichen', 7.2), G=('sk_churchill_lichen', 5.2), k=('sk_churchill_lichen', 3.0)))


def birch(T, x, foot, top, light=0.0, wide=2, seed=0):
    """A white birch trunk from row `foot` up to row `top`: cream on the sunny left, pearl on the right, short dark marks on alternate sides at unlike heights."""
    for y in range(int(top), int(foot) + 1):
        for i in range(wide):
            T.dot(x + i, y, 'sk_white', (6.8 if i == 0 else 4.8) + light)
        if (y * 7 + seed * 3) % 6 == 0:
            T.dot(x + ((y // 3 + seed) % 2) * (wide - 1), y, 'sk_fur', 1.2 + light)


def crowns(T, blobs, light=0.0, on=None, seed=41):
    """Gold birch leaves in small ragged clumps along the boughs: hand-laid (column, row, radius across, radius up), each lit at its upper left and shaded underneath, with gaps of sky and bark between,
    painted in order."""
    for i, (x, y, a, b) in enumerate(blobs):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.45 * (vn(XX, YY, 1.2, seed + i) - 0.5)
        here = d < 1.0
        if on is not None:
            here &= on
        face = np.hypot(u + 0.45, v + 0.55)
        st = np.select([v > 0.45, face < 0.8, face < 1.1], [4.2, 7.6, 6.4], 5.2)
        T.put(here, 'sk_aspen', whole(st + light + 0.8 * (vn(XX, YY, 1.0, seed + 9 + i) > 0.72), 2))


# ---- the rapid

def side(p1, p2, dy=0):
    """Signed distance in pixels from the line p1-p2 (positive to its left, walking from p1 to p2) and how far along it each pixel lies (0 at p1, 1 at p2)."""
    (x1, y1), (x2, y2) = p1, (p2[0], p2[1])
    y1, y2 = y1 + dy, y2 + dy
    ex, ey = x2 - x1, y2 - y1
    L = np.hypot(ex, ey)
    return ((XX - x1) * ey - (YY - y1) * ex) / L, ((XX - x1) * ex + (YY - y1) * ey) / L ** 2


def rapid(T, P, p):
    """The rapid at pose p. Between the far shelf (its waterline P['far_edge']) and our shelf (P['near_edge']) the river drops through a gap A-B as a smooth dark tongue, a V pointing downstream to C. Above the
    gap the water runs smooth and fast toward it, with a pale lip where it bends over; outside the tongue white water spills off the rock and boils on down, thickest and brightest right beside it; below
    C the water piles into standing waves whose crests stay put, white on top and blue on their lower faces, with a dark hollow opening to the side. The foam slides with the water, 1 px a pose, in streaks longer
    than they are deep and repeating every 32 columns, so the loop has no seam and no pixel turns over faster than once a second and a half."""
    d = P['dy']
    A, B, C = sh([P['A'], P['B'], P['C']], d)
    far = curve(sh(P['far_edge'], d), XX)
    near = curve(sh(P['near_edge'], d), XX)
    water = (YY > far) & (YY < near)
    up, ut = side(A, C)                      # the tongue's far arm: positive below it
    lo, lt = side(C, B)                      # its near arm: positive above it
    mouth, _ = side(B, A)                    # the lip: positive downstream of it
    below = water & (mouth > 0)
    tongue = below & (up > 0) & (lo > 0)
    rough = below & ~tongue
    # smooth fast water above the gap: a few pale streaks converging on it
    above = water & (mouth <= 0) & (XX < 64)
    T.put(above, 'sk_churchill_river', whole(4.2 - 0.4 * np.clip(1 - np.abs(mouth) / 6, 0, 1), 4))
    for r, a0, a1 in P['slick']:
        for x in range(a0, a1):
            y = int(round(r + d + (A[1] + B[1]) / 2 - r - d + (r + d - (A[1] + B[1]) / 2) * min(1.0, (x - A[0]) / 14.0))) if x > A[0] else r + d
            if 0 <= y < N and above[y, x] and (x + p) % 7 < 4:
                T.dot(x, y, 'sk_churchill_river', 5.2)
    lip = above & (mouth > -1.2)
    T.put(lip, 'sk_churchill_river', 6.0)
    # white water outside the tongue: streaks stretched along the flow, thickest at the rock and along the tongue's edges
    flow = float(p)
    n = 0.75 * vnp(XX + flow, YY, 4.0, 0.67, 51, 8) + 0.25 * vnp(XX + flow, YY, 2.0, 0.4, 52, 16)
    on_up, on_lo = (ut > 0) & (ut < 1.05), (lt > -0.05) & (lt < 1)     # beside each arm, and only as far as the point: past it they would run on and cross
    edge = np.minimum(np.where(on_up, np.abs(up), 9), np.where(on_lo, np.abs(lo), 9))
    fade = np.clip((np.hypot(XX - C[0], YY - C[1]) - 4.0) / 5.0, 0, 1)   # the edges' foam thins out before the point, so the two never meet there
    rock = np.minimum(np.abs(YY - far), np.abs(YY - near))
    hug = np.clip(3.0 - edge, 0, 3) / 3.0 * fade         # right beside the tongue the white water is thickest
    t = 0.60 - 0.22 * hug - 0.12 * np.clip(2.0 - rock, 0, 1) / 2.0 + 0.10 * np.clip((C[0] - XX) / 12, 0, 1)
    white = rough & (n > t)
    T.put(rough, 'sk_churchill_river', whole(2.8 + 2.0 * np.clip((n - t + 0.2) / 0.2, 0, 1) + 0.4 * (vnp(XX + flow, YY, 4.0, 3.0, 54, 8) > 0.6), 4))
    fs = np.clip(3.6 + 16.0 * (n - t) + 1.2 * hug, 3.6, 8.8)
    fs = np.where((XX + int(flow)) % 5 == 0, np.minimum(fs, 5.0), fs)   # a blue break in every streak, so no white band runs on
    open_below = ~np.roll(white, -1, axis=0)
    T.put(white, 'sk_churchill_foam', whole(np.where(open_below, fs - 1.8, fs), 4))
    seam = np.zeros_like(below)                     # no white line of its own along the tongue: its edge is where the white water starts, or the two arms read as a cross
    # the tongue: glassy and dark at the gap, a little paler toward its point, with long sheen streaks sliding down it
    along_ = np.clip((A[0] - XX) / max(1.0, A[0] - C[0]), 0, 1)
    T.put(tongue & ~seam, 'sk_churchill_river', whole(1.8 + 1.0 * along_, 4))
    for r, a0, long in P['sheen']:                   # each row's dashes repeat every 16 columns and slide 1 px a pose, so the loop has no seam
        y = r + d
        for x in range(N):
            if tongue[y, x] and not seam[y, x] and (a0 - x - p) % 16 < long:
                T.dot(x, y, 'sk_churchill_river', float(T.step[y, x]) + 1.25)
    # standing waves below the point: short rounded crests standing in rows across the current (column, row below the point, half width), each white on top, blue down its upstream face, with a dark
    # trough opening downstream of it; they stay put while the foam slides through
    base = C[1]
    for cx, dyc, w in P['crests']:
        cy = int(round(base + dyc))
        for x in range(int(np.floor(cx - w)), int(np.ceil(cx + w)) + 1):
            if not 0 <= x < N:
                continue
            u = (x - cx) / w
            top = cy - (1 if abs(u) < 0.55 else 0)
            for y in range(top, cy + 2):
                if 0 <= y < N and below[y, x]:
                    if y == top:
                        T.dot(x, y, 'sk_churchill_foam', 8.6 if -0.6 < u < 0.3 else 7.4)
                    elif x >= cx:
                        T.dot(x, y, 'sk_churchill_foam', 5.6)
                    else:
                        T.dot(x, y, 'sk_churchill_river', 2.2)


# ---- the canoes

# a plain tripping canoe from the side, a little from above, bow to the left: q its sunlit bow stem (3 rows above the gunwale, leaning forward), r the lower stern stem, i the inside in shade, G the near gunwale
# (pale ash), H the hull's upper side, h its lower side. No name, no mark. The dark waterline is laid under it in the water.
CANOE = ['q.......................',
         'qq.....................r',
         'qqGiiiiiiiiiiiiiiiiiiiGr',
         '.qGGGGGGGGGGGGGGGGGGGGr.',
         '..HHHHHHHHHHHHHHHHHHHH..',
         '...hhhhhhhhhhhhhhhhhh...']
RAIL = 3                              # the gunwale's row in CANOE
HULLS = {'green': dict(q=('sk_churchill_green', 6.6), r=('sk_churchill_green', 4.4), i=('sk_churchill_green', 1.2), G=('sk_timber', 7.6), H=('sk_churchill_green', 5.0), h=('sk_churchill_green', 3.4)),
         'orange': dict(q=('sk_orange', 6.4), r=('sk_orange', 4.2), i=('sk_orange', 1.0), G=('sk_timber', 7.6), H=('sk_orange', 5.0), h=('sk_orange', 3.2))}
# paddlers facing left, kneeling, cut off by the inside row: h hair, l its lit top, s skin, c a cheek in shade, V life vest lit, v its shade, u sleeve; the last row is hidden by the hull
CREW = {'short': ['.lhh.', '.sshh', '.sch.', '..VVv', 'uuVVv', 's.VVv'],
        'long': ['.lhh.', 'sshhh', '.schh', '..VVh', 'uuVVv', 's.VVv']}
LOOKS = [dict(kind='short', h=('sk_fur', 0.8), l=('sk_fur', 3.0), s=('sk_skin', 2.6), c=('sk_skin', 1.6), V=('sk_red', 6.4), v=('sk_red', 4.2), u=('sk_denim', 4.6)),
         dict(kind='long', h=('sk_fur', 4.4), l=('sk_fur', 6.4), s=('sk_skin', 8.4), c=('sk_skin', 7.0), V=('sk_yellow', 6.6), v=('sk_yellow', 4.4), u=('sk_timber', 6.6)),
         dict(kind='long', h=('sk_fur', 1.6), l=('sk_fur', 4.0), s=('sk_skin', 6.2), c=('sk_skin', 5.0), V=('sk_teal', 5.8), v=('sk_teal', 3.6), u=('sk_plum', 5.6)),
         dict(kind='short', h=('sk_fur', 0.8), l=('sk_fur', 3.2), s=('sk_skin', 4.4), c=('sk_skin', 3.2), V=('sk_denim', 5.6), v=('sk_denim', 3.4), u=('sk_red', 5.0))]
# the pack lashed in between them: P canvas lit, p a strap, Q its shade
PACK = ['.PPPQ', 'PPpPQ']
PACKS = {'green': dict(P=('sk_timber', 6.4), p=('sk_timber', 2.6), Q=('sk_timber', 4.4)), 'orange': dict(P=('sk_spruce', 5.6), p=('sk_timber', 2.6), Q=('sk_spruce', 3.6))}
SEATS = (5, 16)                       # the paddlers' first columns in the canoe
# the bow paddle by stroke pose: (column, row) from the lower hand, down to the blade (the last two marks, each 2 px wide); it slants ahead of the paddler, never across the body
STROKE = [[(-1, 1), (-2, 2), (-3, 3), (-4, 4), (-5, 5)],
          [(-1, 1), (-1, 2), (-2, 3), (-2, 4), (-3, 5)],
          [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)],
          [(-1, 0), (-2, 1), (-3, 1), (-4, 2), (-5, 2)]]


def canoe(T, x, y, hull, looks, stroke, wet=None):
    """A loaded canoe with its left end at column x and its gunwale on row y. The stern paddler paddles on the far side, so the hull hides that blade; the bow paddler's goes in on our side, ahead of the knees,
    its shaft darker than the gunwale. wet: the river's mask, where the blade under the surface and the dark waterline may go."""
    far = STROKE[(stroke + 2) % 4][:2]
    for a, b in far:
        T.dot(x + SEATS[1] + a, y - 2 + b, 'sk_timber', 3.6)
    for seat, look in zip(SEATS[::-1], looks[::-1]):
        T.sprite(CREW[look['kind']], x + seat, y - 1, look)
    T.sprite(PACK, x + 10, y - 2, PACKS[hull])
    T.sprite(CANOE, x, y + len(CANOE) - 1 - RAIL, HULLS[hull])
    for q in range(3, 21):
        if wet is None or (0 <= x + q < N and wet[y + 3, x + q]):
            T.dot(x + q, y + 3, 'sk_churchill_river', 0.8)
    for j, (a, b) in enumerate(STROKE[stroke % 4]):
        cx, cy = x + SEATS[0] + a, y - 2 + b
        if cy >= y + 3:
            continue
        blade = j >= len(STROKE[0]) - 2
        T.dot(cx, cy, 'sk_timber', 7.0 if blade else 3.8)
        if blade:
            T.dot(cx - 1, cy, 'sk_timber', 6.0)


# the canoes' way through the loop: each moves STEP columns on every second pose, the green canoe on the changes into odd poses and the orange one on the changes into even ones, so only one canoe moves at a
# time; 16 moves a loop take each exactly once round its lap of LAP columns (the panel, the canoe's length and a little hidden behind the edges), back to its own place.
STEP, LAP, BACK = 6, 96, -31          # BACK: the bow's column when a canoe has just left on the left; it comes back on the right at BACK + LAP


def travel(P, hull, p):
    """The bow's column and the number of moves made, for a canoe at pose p."""
    moves = (p + 1) // 2 if hull == 'green' else p // 2
    x = P['bows'][hull] - STEP * moves
    return (x - BACK) % LAP + BACK, moves


def surface(P, x):
    """The gunwale's row for a canoe whose middle is at column x: level above the gap, down two rows through the tongue, and up one row on each standing wave."""
    A, C = P['A'], P['C']
    y = np.interp(x, [C[0], A[0] + 2], [P['rail'] + 2, P['rail']])
    for cx, h, w in P['waves']:
        if abs(x - cx) <= 3:
            y -= 1
    return int(round(y)) + P['dy']


def canoes(T, P, p, wet):
    for hull, looks in (('green', LOOKS[:2]), ('orange', LOOKS[2:])):
        x, moves = travel(P, hull, p)
        if x >= N or x + len(CANOE[0]) <= 0:
            continue
        canoe(T, x, surface(P, x + 12), hull, looks, moves + (0 if hull == 'green' else 2), wet)


# ---- the otter

# a river otter lying on the rock, facing left toward the rapid: a long low body, a small round head on a thick neck, short dark legs and a thick tail tapering along the rock. O its sunlit back and crown,
# o its brown coat, k the legs and shade, t its pale throat and muzzle, n the nose, e the eye. The body stays the same in both poses and only the head moves.
OTTER = {'up': ['................',
                '..OO............',
                '.OeOO...........',
                'nOOoO...........',
                '.ttoOOOOOOOOO...',
                '..toooooooooOO..',
                '..kooooooooooOO.',
                '..kk...k.kk...ok'],
         'tall': ['.OO.............',
                  'OeOO............',
                  'nOoO............',
                  '.ttO............',
                  '..toOOOOOOOOO...',
                  '..toooooooooOO..',
                  '..kooooooooooOO.',
                  '..kk...k.kk...ok']}
OTTER_INK = dict(O=('sk_churchill_otter', 5.2), o=('sk_churchill_otter', 3.4), k=('sk_churchill_otter', 1.6), t=('sk_churchill_otter', 7.6), n=('sk_churchill_otter', 0.4), e=('sk_churchill_otter', 0.2))


def otter_pose(P, p):
    """Raised high on its forelegs while a canoe runs the tongue or the waves in front of it; lower, still watching, while the next one waits above the gap."""
    for hull in ('green', 'orange'):
        if -12 <= travel(P, hull, p)[0] <= 36:
            return 'tall'
    return 'up'


def otter(T, P, p):
    x, foot = P['otter']
    T.sprite(OTTER[otter_pose(P, p)], x, foot + P['dy'], OTTER_INK)
    for q in range(2, 16):                                         # its shadow on the rock, a few broken pixels a step darker
        y = foot + P['dy'] + 1
        if q % 4 != 1 and 0 <= y < N and T.name[y, x + q] == T.index('sk_churchill_granite'):
            T.dot(x + q, y, 'sk_churchill_granite', float(T.step[y, x + q]) - 1.5)


# ---- the picture

PLAN = {
    True: dict(
        dy=0,
        sky=[(0, 0.0), (10, 1.25), (20, 2.75), (24, 4.0)],
        cloud=(((30, 9, 7, 5, 6.4), (39, 5, 6, 5, 7.2), (46, 9, 6, 4, 6.0), (25, 13, 5, 3, 5.4), (36, 13, 7, 3, 5.6)), 15),
        shore=22, shore_from=12, tips=((24, 7), (31, 6), (37, 7), (45, 6), (52, 7), (58, 6)),
        bars=((25, 30, 38), (27, 46, 55), (29, 22, 27)),
    ),
}
PLAN[False] = dict(
    dy=8,
    sky=[(0, 3.0), (4, 5.0), (24, 5.0), (30, 5.5)],
    cloud=None,
    shore=30, shore_from=10, tips=((14, 5), (22, 4), (31, 4), (40, 4), (48, 4), (53, 6)), tips_low=(12, 52, 26),
    bars=((25, 30, 38), (27, 46, 55)),
)
for _v in PLAN.values():
    _v.update(
        A=(41, 32), B=(45, 45), C=(23, 40),
        far_edge=[(0, 32.6), (20, 32.6), (38, 32.3), (44, 31.4), (64, 29.0)],
        near_edge=[(0, 47.2), (14, 47.0), (26, 46.6), (34, 46.0), (40, 45.6), (46, 45.3), (50, 46.0), (56, 47.0), (64, 47.4)],
        sheen=((36, 40, 5), (38, 44, 7), (41, 46, 4)),
        slick=((35, 46, 63), (38, 48, 63), (42, 47, 62)),
        waves=((16, 4, 4.6), (6, 3, 4.2), (-3, 3, 4.0)),        # where a hull lifts a row
        crests=((17, 1, 2.0), (16, 5, 2.0), (11, -1, 2.0), (10, 3, 2.0), (11, 7, 2.0), (5, 1, 2.0), (4, 5, 2.0), (-1, -1, 2.0), (-1, 3, 2.0), (-2, 7, 2.0)),
        covers=((-3, 41, 8, 12, 6.6), (66, 40, 9, 13, 6.2)),   # a boulder of our shelf at each edge: the canoes come out from behind one and go behind the other
        rail=39, bows=dict(green=3, orange=36),
        far_front=[(0, 29), (30, 29.4), (36, 30.6), (42, 31.2), (41, 32.6), (0, 32.6)],
        far_tops=(([(0, 26), (9, 25), (16, 26), (15, 29.2), (0, 29.2)], 7.4), ([(15, 26), (26, 26.4), (32, 28.2), (29, 29.6), (14, 29.4)], 6.6),
                  ([(29, 27.6), (37, 29.0), (42, 31.0), (36, 30.8), (29, 29.6)], 7.8)),
        far_cracks=([(9, 29.4), (10, 32.2)], [(21, 29.6), (21, 32.2)], [(31, 30.2), (32, 32.2)]),
        birches=((2, 28, -1), (6, 28, 3), (12, 28, 8), (17, 29, 15)),
        spruces=((9, 28, 26), (21, 29, 14)),
        far_leaves=((0, 2, 3, 3), (4, 4, 3, 2.5), (8, 6, 3, 2.5), (1, 9, 3, 2.5), (10, 10, 2.5, 2), (5, 12, 2.5, 2), (14, 13, 3, 2.5), (0, 15, 2.5, 2.5), (7, 16, 3, 2.5),
                    (11, 16, 2.5, 2), (17, 17, 3, 2.5), (3, 20, 2.5, 2), (10, 20, 2.5, 2), (15, 21, 2.5, 2), (20, 21, 2.5, 2), (6, 23, 2.5, 2), (17, 24, 2.5, 2), (1, 24, 2.5, 2)),
        near_wet=[(0, 47.2), (26, 46.6), (34, 46.0), (46, 45.3), (50, 46.0), (64, 47.4), (64, 50), (0, 50)],
        humps=((6, 58, 22, 10, 6.6), (37, 54, 20, 9, 7.4), (62, 57, 16, 9, 6.6), (20, 68, 24, 9, 6.6), (52, 69, 20, 9, 6.2)),
        near_cracks=([(14, 50), (12, 55)], [(31, 59), (29, 63)], [(60, 51), (61, 54)]),
        plants=((18, 51, 'red'), (2, 50, 'grass'), (42, 63, 'red'), (30, 60, 'grass')),
        otter=(35, 55),
        near_birch=(61, 60, 0),
        near_leaves=((59, 1, 3, 2.5), (63, 3, 3, 3), (52, 2, 3, 2.5), (48, 0, 2.5, 2), (57, 5, 2.5, 2), (61, 8, 3, 2.5), (51, 7, 2.5, 2), (63, 12, 2.5, 2.5)),
    )

# the face: the far birches and spruce kept in the left column and the near birch's leaves in the right one, so the clock and date have open sky
PLAN[False].update(
    birches=((1, 28, -1), (5, 28, 6)),
    spruces=((9, 28, 20),),
    far_leaves=((0, 2, 3, 3), (5, 5, 3, 2.5), (1, 9, 3, 2.5), (6, 12, 2.5, 2), (0, 15, 2.5, 2.5), (5, 18, 3, 2.5), (1, 21, 2.5, 2), (7, 23, 2.5, 2), (3, 25, 2.5, 2)),
    near_leaves=((59, 1, 3, 2.5), (63, 3, 3, 3), (57, 5, 2.5, 2), (61, 8, 3, 2.5), (63, 12, 2.5, 2.5)),
)

def scene(art, p=0):
    P = PLAN[art]
    d = P['dy']
    T = Tones()
    sky(T, P['sky'])
    if P['cloud']:
        lobes, base = P['cloud']
        cumulus(T, lobes, base, light=-1.2)
    far_shore(T, P)
    river(T, P)
    T.put(poly(sh(P['far_front'], d)), 'sk_churchill_granite', 4.0)
    slabs(T, P['far_tops'], d)
    cracks(T, P['far_cracks'], d)
    for x, foot, top in P['birches'][:2]:
        birch(T, x, foot + d, top + d, seed=x)
    for x, foot, tall in P['spruces']:
        spruce(T, x, foot + d, tall, seed=x)
    for x, foot, top in P['birches'][2:]:
        birch(T, x, foot + d, top + d, seed=x)
    crowns(T, [(x, y + d, a, b) for x, y, a, b in P['far_leaves']], on=None if art else (XX <= 10) | (YY >= 28))
    T.put(YY > curve(sh(P['near_edge'], d), XX), 'sk_churchill_granite', 3.6)
    T.put(poly(sh(P['near_wet'], d)), 'sk_churchill_granite', 2.6)
    humps(T, P['humps'], d)
    cracks(T, P['near_cracks'], d, step=2.0)
    plants(T, P['plants'], d)
    x, foot = P['otter']
    lichen(T, (T.name == T.index('sk_churchill_granite')) & (T.step >= 5.5) & (YY > 48 + d) & ~((XX >= x - 3) & (XX <= x + 17) & (YY >= foot + d - 8) & (YY <= foot + d + 3)))
    rapid(T, P, p)
    far = curve(sh(P['far_edge'], d), XX)
    near = curve(sh(P['near_edge'], d), XX)
    canoes(T, P, p, (YY > far) & (YY < near))
    humps(T, P['covers'], d, seed=81)
    otter(T, P, p)
    x, foot, top = P['near_birch']
    birch(T, x, foot + d, top, wide=3, seed=5)
    crowns(T, P['near_leaves'], seed=71, on=None if art else (XX >= 55))
    uncross(T)                        # a paddle shaft over the gunwale, or a birch mark against white water, can make a small plus in one pose: break it
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rapid')


if __name__ == '__main__':
    skies = {'september day': [(y, pk.shade('sk_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
