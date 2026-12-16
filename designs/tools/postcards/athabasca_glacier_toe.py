"""athabasca-glacier-toe: tiny walkers on the gravel below a huge tongue of blue-white ice, for the Alberta series on a 64x64 LED panel.

The picture. A clear cool day at the foot of the Athabasca Glacier. The ice spills over the rim of an icefield, drops between two mountain walls in broken blue steps, and widens into one broad tongue that ends in a low, rounded, cracked toe. Dark
moraines run down both sides with straight crests, steeper toward the ice. Threads of milky meltwater leave the edge, join on the grey gravel and run past us. Five walkers stand well back from the ice, and a raven sits on a boulder near us. The wall
on the left is in shade and the one on the right in sun. The shape follows the real glacier; every crevasse, block and stone is invented, and the lake that now lies at its foot is shown as one small pool.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The raven opens its wings, crosses low in front of the ice and leaves on the right, while one walker points at it. A soft cloud shadow follows over the ice. Then the raven
comes in from the left and settles on its boulder again. Glints slip down the meltwater all the time.

The face. The same glacier stands lower, with the rim of the icefield under the date and the mountains at the sides. Nothing at x 10-54 above row 28 changes.

Scale. The walkers are 5 px for 1.7 m; the boulder and the raven are about three times nearer, 10 px a metre, so a raven, 0.6 to 0.7 m, is 7 to 8 px long and the boulder stands 1.8 m high.

Text, the ab_ ramps and the small helpers (beat to peak) are the opener's (moraine_lake_canoes.py). This design's own:
- tongue: where each pixel lies across and along the ice, from two hand-laid edges and the bow of its bands; ice: the painted tongue with its icefalls, bands, cracks and toe;
- moraine: a long ridge of rubble with a straight crest; gravel: the ground; thread: meltwater with slipping glints;
- shade_at: the cloud's shadow; RAVEN, raven: the bird's hand-drawn poses and its way round; WALKERS."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'athabasca-glacier-toe'
FRAMES, SPEED = 48, 200
META = {"title": "Athabasca Glacier", "category": "nature",
        "description": "Tiny walkers stand on the gravel below the huge blue-white tongue of Alberta's Athabasca Glacier, between dark moraines, as a raven crosses the ice and meltwater slips past. "
                       "#alberta #glacier #pixelart"}
# the series' dark pair, from the opener (moraine_lake_canoes.py): a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')

pk.register_ramps({
    # clear mountain day: strong blue (0-2), azure (3-4), light blue (5-6), pearl (7-8), cream haze over the peaks (9-10)
    'ab_day': pk.make_ramp(['#2E80DE', '#489CEE', '#70BAF8', '#A6D8FA', '#DCF0F6', '#FFF6DC']),
    # clean white cloud: blue shade (0-2), pale blue (3-4), pearl (5-6), white (7-10)
    'ab_cloud': pk.make_ramp(['#78A0DE', '#A4C2EE', '#CEDFF6', '#ECF0F6', '#FFFAF0', '#FFFFFC']),
    # snow: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'ab_snow': pk.make_ramp(['#4474BE', '#74A4E0', '#AACEF2', '#DCECF8', '#FFF8E8', '#FFFFFC']),
    # limestone, one ramp from shade to sun: blue violet (0-1), blue grey (2-3), grey (4-5), warm grey (6), cream (7-8), pale cream (9-10)
    'ab_lime': pk.make_ramp(['#263468', '#4C609A', '#8090B8', '#BEB2B2', '#F0D6B4', '#FFF4DA']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # dark moraine and the gravel at the foot: ink (0-1), umber slate (2-3), grey brown (4-5), warm grey (6-7), pale stone (8-10)
    'ab_athabasca_till': pk.make_ramp(['#1E203E', '#403E58', '#69636E', '#968D8E', '#C4B9AE', '#EEE4D2']),
    # glacier ice on a clear day, less green than ab_ice so that it is never water: deep clear blue (0-1), blue (2-3), pale blue (4-6), cold white (7-8), white (9-10)
    'ab_athabasca_ice': pk.make_ramp(['#17529E', '#2F82C8', '#6CB2E4', '#AAD4F0', '#DCEBF4', '#FFFCF2']),
    # milky meltwater: slate blue (0-1), grey teal (2-4), milky aqua (5-7), shine (8-10)
    'ab_athabasca_melt': pk.make_ramp(['#33587E', '#4C8AA2', '#7CBEC4', '#B2DCD8', '#DEF2EA', '#FCFFF6']),
})
FINE = ('ab_day',)                                                        # ramps laid in quarter steps; the others in half steps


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


def mountain(T, outline_, ridge, foot, lit=6.7, dark=2.6, faces=(), tilt=0.25, light=0.0, beds=1.0, snow=0.0, gap=5, ramp='ab_lime', seed=5):
    """A broad limestone mountain of thick beds that all dip one way. outline_: (column, row) corners from left to right; ridge: the crooked line from the summit down between its sunny left side and its shaded right one; foot: the row it stands on;
    faces: (polygon, step) planes over it; tilt: rows the beds fall a column; snow: how far down, in rows under the summit, snow lies on the ledges."""
    top = min(q[1] for q in outline_)
    jog = np.round(1.7 * (vn(XX * 0.2, YY, 2.3, seed) - 0.5))
    on = poly(list(outline_) + [(outline_[-1][0], foot + 1), (outline_[0][0], foot + 1)], jog * (YY > top + 2)) & (YY <= foot)
    T.put(on, ramp, np.where(XX < np.interp(YY, [r[1] for r in ridge], [r[0] for r in ridge]) + jog, lit, dark))
    for pts, step in faces:
        T.put(on & poly(pts, jog), ramp, step)
    v = YY - tilt * XX + 1.2 * vn(XX, YY, 9.0, seed + 1)
    at, run = np.mod(np.floor(v), gap), vn(XX, np.floor(v / gap) * 7.0, 4.0, seed + 2)
    sun = T.step > 4.4
    T.step = np.where(on & (at == 2) & (run > 0.34), T.step - beds * np.where(sun, 1.6, 0.9), T.step)
    T.step = np.where(on & (at == 3) & (run > 0.50), T.step + beds * np.where(sun, 0.6, 0.9), T.step)
    if snow:
        lies = on & (at == 1) & (run > 0.34 + 0.5 * (YY - top) / snow) & (YY > top + 1)
        T.put(lies & sun, 'ab_snow', 8.8)
        T.put(lies & ~sun, 'ab_snow', 4.6)
    T.step = np.where(on, np.clip(T.step + light, 0, 10), T.step)


# ---- the ice

def tongue(P):
    """Where each pixel lies on the ice: u across it (0 left edge, 1 right edge), c the row its flow band crosses the middle of the tongue on, and the row of the toe's lip in each column."""
    a = np.interp(YY, [q[0] for q in P['edges']], [q[1] for q in P['edges']])
    b = np.interp(YY, [q[0] for q in P['edges']], [q[2] for q in P['edges']])
    bow = np.interp(YY, [q[0] for q in P['edges']], [q[3] for q in P['edges']])
    u = (XX - a) / (b - a)
    c = YY + bow * (2 * u - 1) ** 2
    lip = np.interp(np.arange(N), *zip(*P['lip']))
    return u, c, np.floor(lip + 0.5)


def ice(T, P):
    """The glacier: a white rim, falls of broken blocks between smooth steps, then the long tongue with its curved bands, hand-laid cracks and the low broken front of its toe."""
    u, c, lip = tongue(P)
    on = (u >= 0) & (u <= 1) & (YY >= np.interp(XX, *zip(*P['rim']))) & (YY <= lip[None, :])
    round_ = np.clip(1.5 * (u - 0.62), 0, 1) ** 1.2 * 2.2 + np.clip(0.16 - u, 0, 1) * 5        # the tongue is rounded: bluer toward the right edge
    s = P['tone'] - round_ + 0.5 * (vn(XX + 0.7 * c, 1.6 * c, 8.0, 12) > 0.56)
    for c0, c1, size in P['bands']:                                       # curved bands that bow downhill, wider apart toward us
        f = np.mod(c - c0, size) / size
        s = np.where((c >= c0) & (c < c1) & (f < 0.42) & (vn(XX, c * 1.6, 6.0, 3) > 0.30), s - 0.9, s)
    for k, (c0, tiers) in enumerate(P['falls']):                          # icefalls: tiers of leaning blocks, far ones first, each white on top and bluer down its face, with deep cracks between
        for i, (down, size, tall) in enumerate(tiers):
            x = XX / size + 0.10 * (c - c0) + 3.1 * i + 7.0 * k + 0.8 * vn(XX, 0 * XX, 5.0, 8 + i + 5 * k)
            cell, f = np.floor(x), np.mod(x, 1.0)
            h = _hash(cell, i + 10.0 * k, 6)
            d = np.floor(c - c0 - down - 1.9 * (h - 0.5) + 0.5)
            face = np.select([d < 1, d < 2, d < 3], [9.0, 6.6, 5.4], 4.2) - 1.3 * (_hash(cell, 3.0 + i, 4) < 0.35) - 0.6 * round_
            s = np.where((d >= 0) & (d < tall), np.where((f > 1 - 1.0 / size) & (d > 0) & (_hash(cell, 8.0 + i, 5) > 0.35), np.where(d == 1, 4.6, 3.2), face), s)
    T.put(on, 'ab_athabasca_ice', whole(np.clip(s, 1.4, 9.2), 2))
    for pts, tone in P['cracks']:                                         # crevasses, paler where they close
        Q = np.floor(along(pts, 20) + 0.5).astype(int)
        for i, (x, y) in enumerate(Q):
            if 0 <= x < N and 0 <= y < N - 1 and on[y, x]:
                T.dot(x, y, 'ab_athabasca_ice', tone + (1.4 if min(i, len(Q) - 1 - i) < 0.18 * len(Q) else 0))
    for x in range(N):                                                    # the front: a bright lip, two or three rows of deep clear blue, a dark wet line under it
        y = int(lip[x])
        if not on[y, x]:
            continue
        n = P['front'](x)
        T.dot(x, y, 'ab_athabasca_ice', 9.0 - 1.2 * (x > P['turn']))
        for j in range(1, n + 1):
            k = float(_hash(float(x // 2), float(j // 2), 9))
            T.dot(x, y + j, 'ab_athabasca_ice', (5.0 if j == 1 else 3.4) - 1.6 * (k < 0.35) + 1.2 * (k > 0.8) - 0.8 * (x > P['turn']))
        T.dot(x, y + n + 1, 'ab_athabasca_till', 1.6)
    for x, lean in P['clefts']:                                           # clefts that open at the lip and close a few rows up the ice, fanning outward
        for j, tone in enumerate((2.0, 2.6, 3.4, 4.8)):
            y = int(lip[min(N - 1, max(0, x))]) - j
            T.dot(x + math.floor(lean * j + 0.5), y, 'ab_athabasca_ice', tone)
            if j == 0:
                T.dot(x + 1, y, 'ab_athabasca_ice', 3.6)
    edge = on & (u > 0.90 + 0.06 * vn(YY, 0 * YY, 2.0, 7)) & (YY > P['dirt']) & (vn(XX, YY, 1.6, 15) > 0.34)      # rubble that has slid onto the ice along its right side
    T.put(edge, 'ab_athabasca_till', whole(6.0 - 1.6 * (vn(XX, YY, 1.3, 16) > 0.5), 1))
    for x, y, rows in P['caves']:
        T.sprite(rows, x, y, dict(k=('ab_athabasca_ice', 0.2), b=('ab_athabasca_ice', 1.6)))


def moraine(T, crest, inner, outer, sun, seed=3):
    """A lateral moraine: a straight crest of (column, row) points; inner: the foot of its steep side toward the ice; outer: the foot of its gentler side. sun: the steps of the two sides."""
    for foot, tone, side in ((outer, sun[1], 1), (inner, sun[0], 0)):
        on = poly(list(crest) + list(foot)[::-1])
        n = vn(XX + 0.5 * YY, YY * (0.5 if side == 0 else 1.0), 1.7, seed + side)
        T.put(on, 'ab_athabasca_till', whole(tone + 0.9 * (n > 0.68) - 0.8 * (n < 0.30), 2))
    for x, y in np.floor(along(crest, 24) + 0.5).astype(int):
        if 0 <= x < N and 0 <= y < N:
            T.dot(x, y, 'ab_athabasca_till', max(sun) + 1.6)


def gravel(T, top, seed=5):
    """Level ground of grey gravel: calm and fine far off, a few larger stones near us."""
    on = YY >= np.interp(XX, *zip(*top))
    n = vn(XX / 3.2, YY, 1.2, seed)
    s = 5.4 - 0.6 * (n > 0.72) + 0.5 * (n < 0.2) - 0.02 * (YY - 50)
    T.put(on, 'ab_athabasca_till', whole(s, 2))


def thread(T, pts, p, seed=1, light=0.0):
    """One thread of meltwater along hand-laid (column, row, width) points from the ice to us, milky and pale, a darker line under its far bank, and short glints that slip along it, two places a loop."""
    Q = along([q[:2] for q in pts], 30)
    W = np.interp(np.linspace(0, len(pts) - 1, len(Q)), range(len(pts)), [q[2] for q in pts])
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(Q[:, 0]), np.diff(Q[:, 1])))])
    d, run = np.full((N, N), 99.0), np.zeros((N, N))
    for (x, y), w, r in zip(Q, W, s):
        e = np.hypot((XX - x) / (w / 2 + 0.05), (YY - y) / max(0.5, w * 0.24))
        c = e < d
        d, run = np.where(c, e, d), np.where(c, r, run)
    wet = d < 1
    T.put(wet, 'ab_athabasca_melt', 6.2 + light)
    T.put(wet & ~np.roll(wet, 1, 0) & np.roll(wet, -1, 0), 'ab_athabasca_melt', 4.0 + light)
    n = np.mod(run - p + 5.0 * _hash(YY, 1.0, seed), 16)
    T.step = np.where(wet & (n < 4), T.step + 1.8, T.step)


# ---- who is there

RAVEN = {
    'sit': ['....KKK..', '...KKKKBB', '...KKKKb.', '..KKKKK..', '.KKKKKK..', 'KKKKKK...', 'KK.l.l...'],
    'crouch': ['.........', '....KKK..', '..KKKKKBB', '.KKKKKKb.', 'KKKKKKK..', 'KKKKKK...', 'K..l.l...'],
    'up': ['KKK.........', '.KKKK.......', '.KKKKK......', '..KKKKK.....', '...KKKK.KK..', 'KKKKKKKKKKBB', 'KK.KKKKKb...'],
    'mid': ['KKK.........', '.KKKKK......', '..KKKKK.KK..', 'KKKKKKKKKKBB', 'KK.KKKKKb...'],
    'down': ['KK......KK..', 'KKKKKKKKKKBB', '...KKKKKb...', '...KKKK.....', '..KKKK......', '.KKKK.......', 'KKK.........'],
}
RAVEN_INK = dict(K=('ab_steel', 0.3), k=('ab_steel', 1.4), s=('ab_steel', 4.2), B=('ab_steel', 2.6), b=('ab_steel', 1.4), l=('ab_steel', 1.0))

WALKERS = {
    'back': ['hh', 'cd', 'cd', 'tt', 'tq'],
    'side': ['.hs', 'pcc', 'pcd', '.tt', '.t.q'],
    'turn': ['sh', 'cd', 'cd', 'tq', 'tq'],
    'stand': ['hs', 'cd', 'cd', 'tt', 'tq'],
    'point': ['hs.s', 'ccc.', 'cd..', 'tt..', 'tq..'],
    'child': ['hs', 'cc', 'cd', 'tq'],
}
LOOKS = (dict(h=('ab_fur', 1.0), s=('ab_skin', 7.0), c=('ab_red', 5.4), d=('ab_red', 4.0), p=('ab_denim', 2.0), t=('ab_denim', 1.4), q=('ab_denim', 0.6)),
         dict(h=('ab_fur', 0.8), s=('ab_skin', 4.6), c=('ab_yellow', 6.4), d=('ab_yellow', 5.0), p=('ab_plum', 2.4), t=('ab_steel', 2.4), q=('ab_steel', 1.4)),
         dict(h=('ab_fur', 3.4), s=('ab_skin', 8.0), c=('ab_denim', 4.4), d=('ab_denim', 3.0), p=('ab_orange', 4.6), t=('ab_fur', 1.6), q=('ab_fur', 0.8)),
         dict(h=('ab_fur', 1.6), s=('ab_skin', 6.0), c=('ab_orange', 5.4), d=('ab_orange', 4.2), p=('ab_steel', 2.4), t=('ab_steel', 2.0), q=('ab_steel', 1.0)),
         dict(h=('ab_fur', 2.4), s=('ab_skin', 8.0), c=('ab_plum', 4.6), d=('ab_plum', 3.0), p=('ab_yellow', 5.4), t=('ab_steel', 2.4), q=('ab_steel', 1.2)))


# ---- the picture

# what both versions share: everything from the long tongue down to our feet
NEAR = dict(
    lip=((0, 44.5), (6, 46), (12, 47.6), (18, 48.6), (25, 49), (31, 48.6), (37, 48), (43, 46.4), (49, 44.6), (54, 42), (58, 39.4), (60, 37), (63, 34)), tone=7.2,
    front=lambda x: 2 + (10 < x < 34), turn=38, caves=((23, 52, ['.kk.', 'bkkk']),),
    ground=((0, 42), (8, 46), (20, 48), (40, 47), (52, 40), (58, 37), (66, 37)),
    threads=(((26, 52, 1), (28, 54, 1.4), (33, 56, 2), (34, 58, 2.6), (29, 61, 3.6), (25, 65, 5)), ((45, 49, 1), (43, 51, 1), (38, 53, 1.4), (34, 56, 2))), pool=((55, 31, 37), (56, 29, 38), (57, 31, 36)),
    walkers=((40, 59, 'point', 0), (46, 60, 'back', 1), (52, 56, 'side', 2), (58, 60, 'turn', 3), (61, 60, 'child', 4)),
    clefts=((16, -0.5), (22, -0.2), (33, 0.3), (40, 0.5), (47, 0.7)), boulder=((-1, 65), (-1, 50), (2, 47), (6, 45.4), (10, 46), (12, 49), (14, 54), (14, 59), (17, 65)), perch=(5, 45),
)
PLAN = {
    True: dict(
        NEAR,
        sky=[(0, 0.0), (6, 1.0), (12, 2.5), (18, 4.25)],
        cloud=(((29, 8, 2.0), (43, 7, 2.2), (32.4, 6.4, 2.8), (39.6, 6.6, 2.6), (36, 5.4, 3.0)), 8),
        walls=(
            dict(outline_=((41, 24), (44, 16), (48, 11), (51, 7), (54, 4), (56, 4), (59, 7), (64, 9), (70, 30)), ridge=((55, 4), (56, 10), (54, 18), (57, 40)), foot=36, lit=6.6, dark=3.0, seed=7, tilt=-0.25, snow=18,
                 faces=((((50, 12), (52, 18), (50, 30), (46, 30), (49, 20)), 4.8), (((60, 8), (62, 16), (61, 34), (58, 34), (59, 16)), 4.2))),
            dict(outline_=((-6, 8), (-2, 2), (2, -3), (6, -4), (9, 0), (12, 2), (14, 6), (18, 8), (21, 13), (25, 16), (29, 22)), ridge=((4, -4), (3, 4), (6, 12), (2, 40)), foot=36, lit=5.0, dark=2.5, seed=4, tilt=0.25, snow=22,
                 faces=((((10, 1), (13, 8), (12, 18), (9, 28), (8, 12)), 3.6), (((18, 9), (21, 15), (20, 26), (16, 26), (17, 16)), 3.4))),
        ),
        firn=((((20, 13), (24, 15), (29, 15), (29, 20), (25, 20)), 7.4), (((45, 17), (48, 13), (48, 17), (45, 22)), 8.6)),
        rim=((0, 17), (24, 16.6), (29, 15.6), (34, 15.2), (39, 14), (44, 13), (48, 12)),
        edges=((12, 25, 46, 0.0), (18, 24, 46, 1.0), (24, 21, 46, 2.0), (30, 14, 48, 3.0), (35, 6, 51, 4.5), (40, -2, 55, 6.0), (48, -6, 60, 7.0), (60, -6, 61, 7.0)),
        falls=((18, ((0, 3.0, 4), (2.4, 3.6, 4))), (27.5, ((0, 3.4, 4), (2.6, 4.4, 4), (5.0, 4.0, 4)))), bands=((37, 60, 4.2),), dirt=28,
        cracks=((((26, 41), (30, 42.6), (35, 43)), 4.4), (((10, 40), (14, 42), (19, 42.6)), 3.8), (((36, 38), (40, 37.4), (44, 35.4)), 4.6)),
        moraines=((((25, 19.6), (12, 26), (-2, 33)), ((24, 21), (15, 30), (8, 35), (0, 40), (0, 46)), ((24, 19), (10, 22), (-2, 28)), (1.6, 2.6)),
                  (((44.6, 19.6), (54, 27), (66, 35)), ((45, 22), (48, 31), (52, 37), (56, 41), (60, 46), (66, 49)), ((46, 19), (56, 22), (66, 28)), (3.0, 4.2))),
        path=((8, 41), (14, 41), (20, 40), (26, 39), (32, 37), (38, 34), (44, 30), (50, 25), (56, 20), (62, 16)),
    ),
    False: dict(
        NEAR,
        sky=[(0, 1.2), (4, 2.0), (16, 2.5), (28, 4.5)], cloud=None,
        walls=(
            dict(outline_=((40, 33), (46, 26), (50, 20), (53, 13), (56, 8), (58, 5), (60, 5), (62, 8), (70, 14), (72, 40)), ridge=((59, 5), (60, 12), (58, 20), (61, 40)), foot=40, lit=6.6, dark=3.0, seed=7, tilt=-0.25, snow=18,
                 faces=((((54, 14), (56, 20), (54, 34), (50, 34), (53, 22)), 4.8),)),
            dict(outline_=((-6, 8), (-2, 4), (1, 2), (3, 3), (5, 7), (8, 10), (9, 14), (12, 18), (14, 22.4), (18, 25), (24, 27.4), (29, 33)), ridge=((1.5, 2), (1, 8), (4, 16), (1, 40)), foot=40, lit=5.6, dark=2.5, seed=4, tilt=0.25, snow=22,
                 faces=((((6, 9), (9, 15), (8, 24), (5, 32), (5, 18)), 3.6), (((12, 18), (15, 23), (15, 32), (11, 32), (12, 24)), 3.4))),
        ),
        firn=((((17, 24.6), (22, 26), (28, 26.6), (28, 31), (24, 30)), 7.0), (((42, 27), (45, 25), (46, 27), (44, 31)), 8.6)),
        rim=((0, 28), (25, 27.6), (30, 26.6), (35, 26.2), (40, 25.2), (44, 24.6), (48, 24)),
        edges=((23, 26, 44, 0.0), (30, 25, 44, 1.0), (34, 19, 45, 2.0), (38, 9, 48, 3.5), (41, 0, 53, 5.5), (48, -6, 60, 7.0), (60, -6, 61, 7.0)),
        falls=((28, ((0, 2.8, 4), (2.2, 3.4, 4))), (35.4, ((0, 3.4, 4), (2.4, 4.4, 4)))), bands=((42, 60, 4.2),), dirt=34,
        cracks=((((26, 43), (30, 44), (35, 44)), 4.4), (((10, 41.6), (14, 43), (19, 43.6)), 3.8)),
        moraines=((((26, 27), (13, 32), (-2, 37)), ((27, 28.4), (25, 31), (20, 34.4), (10, 38), (0, 42), (0, 46)), ((25, 26.6), (11, 29), (-2, 33)), (1.6, 2.6)),
                  (((43, 26.6), (54, 33), (66, 39)), ((44, 29), (47, 36), (51, 39), (56, 42), (60, 46), (66, 49)), ((45, 26), (56, 29), (66, 33)), (3.0, 4.2))),
        path=((8, 41), (14, 42), (20, 42), (26, 41), (32, 40), (38, 39), (44, 37), (50, 35), (56, 33), (62, 31)),
    ),
}


def boulder(T, pts):
    """The near boulder, cut off by the panel's corner: a flat pale top, a lit face, a shaded one on the right, a crack and a little grit at its foot."""
    on = poly(pts, 0.7 * (vn(XX, YY, 2.0, 2) - 0.5))
    top = np.where(on, YY, 99).min(0)
    right = np.where(on, XX, -1).max(1)[:, None]
    s = np.where(YY - top < 1, 7.4, np.where(right - XX < 4 + 0.16 * (YY - 46), 1.6, 4.4))
    s = s - 0.8 * (vn(XX, YY, 2.6, 4) > 0.66)
    T.put(on, 'ab_athabasca_till', whole(s, 2))


def still(art):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    if P.get('cloud'):
        cloud(T, *P['cloud'])
    for q in P['walls']:
        mountain(T, **q)
    for pts, step in P['firn']:
        T.put(poly(pts), 'ab_athabasca_ice', step)
    gravel(T, P['ground'])
    for q in P['moraines']:
        moraine(T, *q)
    ice(T, P)
    uncross(T)
    return T


POINTS = range(9, 20)                                                     # the poses in which one walker points at the bird


def raven(T, P, p):
    """The raven's round: it sits, opens its wings at pose 6, crosses 6 px a pose with one slow beat every four poses, is gone for a while, comes in from the left and folds its wings on the boulder again."""
    x, y = P['perch']
    if p < 6 or p >= 27:
        return T.sprite(RAVEN['sit'], x, y, RAVEN_INK)
    if p in (6, 26):
        return T.sprite(RAVEN['crouch'], x, y, RAVEN_INK)
    if p < 7 + len(P['path']):
        (cx, cy), pose = P['path'][p - 7], ('up', 'mid', 'down', 'mid')[(p - 7) % 4]
    elif p >= 24:
        (cx, cy), pose = ((1, 41), (5, 41))[p - 24], ('mid', 'up')[p - 24]
    else:
        return None
    rows = RAVEN[pose]
    body = next(i for i, r in enumerate(rows) if 'B' in r)
    T.sprite(rows, cx - 5, cy + len(rows) - 1 - body, RAVEN_INK)


def shade_at(p, art):
    """Steps the cloud's shadow takes from the ice and the ground at each pixel: one broad soft patch that comes in on the left after the raven has left its boulder and is gone on the right before the loop ends."""
    if not 4 <= p <= 30:
        return np.zeros((N, N))
    x = -34 + 4.9 * (p - 4)
    d = np.abs(XX - x + 0.7 * (YY - 34) + 7 * (vn(XX, YY, 9.0, 21) - 0.5)) / 26
    return -1.5 * ease(1.25 * (1 - d)) * (1 if art else ease((YY - 27) / 6))


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = Tones()
    T.step, T.name, T.names = _STILL[art].step.copy(), _STILL[art].name.copy(), list(_STILL[art].names)
    for i, pts in enumerate(P['threads']):
        thread(T, pts, p, i + 1)
    for y, a, c in P['pool']:
        T.put((YY == y) & (XX >= a) & (XX <= c), 'ab_athabasca_melt', 5.6 + (y == P['pool'][0][0]) * -1.0)
    boulder(T, P['boulder'])
    under = np.isin(T.name, [T.index(n) for n in ('ab_athabasca_ice', 'ab_athabasca_till', 'ab_athabasca_melt')])
    T.step = np.where(under, np.clip(T.step + shade_at(p, art), 0, 10), T.step)
    for x, y, pose, look in P['walkers']:
        T.sprite(WALKERS['stand' if pose == 'point' and p not in POINTS else pose], x, y, LOOKS[look])
    raven(T, P, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'glacier day')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('ab_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems_, code_ = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems_, code_)
