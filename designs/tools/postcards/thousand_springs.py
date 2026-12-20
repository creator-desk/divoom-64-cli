"""thousand-springs: white springs burst from a black canyon wall and fall into the turquoise Snake River, a small boat below, a heron; for the Idaho series on a 64x64 LED panel.

The picture. A clear September day in the Snake River canyon at Thousand Springs, near Hagerman, seen from a high rock on the south bank, looking upstream along the north wall. The wall is black
basalt, flow laid on flow: tall columns split by upright joints, broken ledges where one flow lies on the next, a thin cap of sage along the rim. Halfway down, where the old lava is porous, the
water of the plain's great aquifer comes out of the rock: a dark seep line, and from many points along it white springs burst out and fall down the lower slope into the river, some as wide veils
over green moss and watercress, some as narrow jets, each at its own height and width, larger near us and smaller as the wall runs away to the right, where the canyon bends and its far walls stand
pale in the haze. The river at the foot is still and turquoise, with white foam where each fall lands, a soft mist over it and the wall's dark mirror broken by the falls' pale bands; toward us it
shows its own colour. A small open motorboat lies on the water below the falls with two people in life jackets, and on a dark boulder at the left a great blue heron stands at the water's edge.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The falls run all the time: soft streaks travel down every veil and jet, the foam at each foot stirs, and the loop
joins. The boat rocks at rest, one end down a row and then the other. Early in the loop the person in the bow lifts an arm and points up at the springs, then lowers it; later the heron leans out
and reaches its neck low over the water, then draws back up into its S. Quiet before and after.

The face. The same view from a little farther off: the wall's rim lies below the date, a pale sky above it for the clock; the nearest part of the wall rises in the left column. Every fall that
moves starts below row 28 between x 10 and 54, and nothing there above row 28 changes.

Scale (a person is 1.7 m). Art: the eye is 4 m over the water on the bank's rock, the horizon on row 34; a point on the water lies 4 x (its px a metre) rows below it. The wall stands a few hundred metres off,
about 70 m from the river to the rim: 28 rows high at the left (0.4 px a metre) and 18 where it turns away (0.26), its foot 2-4 rows under the horizon, the rim on row 10 at the left and row 18 at
the turn. The springs come out 30-40 m up.
The boat lies about 40 m off at 5.5 px a metre: its waterline on row 56 (22 rows down), 4 m long (22 px), 0.5 m of freeboard (3 rows); the two seated people show 0.9-1.0 m above the rail (5-6
rows, head and life jacket); a standing person there would be 9 px. The heron is the nearest, about 20 m off at 10 px a metre, on a boulder 1.2 m out of the water whose top lies on row 62
((4 - 1.2) x 10 rows down): it stands 1.3-1.4 m to the crown (14 rows), the bill 3 px. The face: eye 3 m, horizon on row 42, the wall at 0.3-0.5 px a metre, the boat at 4.4 px a metre (waterline
row 55, 18 px long), the heron at 7.5 px a metre (foot on row 60, 11 rows).

Light: the sun is high behind us and a little to the left: the south-facing wall is in full light, the lit face of each column on its left; the black rock stays dark even so. Frame-0 luma sits in
the day band because the dark wall is held against bright white water, a pale sky strip, and a wide bright turquoise river that shows its own colour toward us.

Helpers from the opener (sawtooth_stanley_dawn.py on idaho-a): beat, _hash, vn, colours, whole, curve, Tones, uncross, sky, veil, the series' ramps. Its own: the basalt wall (columns, ledges, rim, seep
line and the green slope), the springs (veils and jets with streaks that run down them, the burst at each mouth, foam and mist at each foot), the far canyon, the river's mirror, the near rocks, the
boat, its two people and the heron."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'thousand-springs'
FRAMES, SPEED = 48, 200
META = {"title": "Thousand Springs", "category": "nature",
        "description": "White springs burst from a black basalt canyon wall and fall over green moss into the turquoise Snake River at Thousand Springs, Idaho, while a small boat rocks below and a great blue heron watches from a rock. "
                       "#idaho #waterfall #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

# the series' ramps (from the opener, sawtooth_stanley_dawn.py), those this picture uses: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # high clear day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8-9), warm haze (10)
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # turquoise water (Snake River, springs): deep teal (0-1), teal (2-3), jade (4-5), turquoise (6-7), pale aqua (8-9), shine (10)
    'id_turquoise': pk.make_ramp(['#0A2E48', '#0E5466', '#16888A', '#3CB8AA', '#94E0CC', '#E6FAF0']),
    # smoke, steam, breath and mist: blue violet (0-1), slate lilac (2-3), lilac grey (4-5), pearl (6-7), pale (8-9), white (10)
    'id_smoke': pk.make_ramp(['#2A2E5A', '#545A86', '#8A8CAE', '#B8B6CC', '#E0DAE2', '#FFF8F2']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # wool, grey and white coats: slate (0-1), grey violet (2-3), grey (4-5), silver (6-7), pale (8-9), cream (10)
    'id_wool': pk.make_ramp(['#2C2C48', '#545470', '#86849A', '#B4B0BC', '#DEDAD8', '#FFFCF4']),
    # white paint: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # red paint, a truck, a boat: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # bay and chestnut coats, hair, bark: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # yellow cloth, helmets: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # orange cloth, life jackets: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
})
# this picture's own
pk.register_ramps({
    # the canyon's basalt by day, warmer than the opener's cinder: ink (0-1), coal brown (2-3), dark umber grey (4-5), warm grey (6-7), pale ash (8-9), sunlit (10)
    'id_springs_basalt': pk.make_ramp(['#0E0C14', '#221C22', '#3A302E', '#5C4E46', '#8C7C6E', '#C8B8A4']),
    # moss, watercress and brush on the wet slope: ink green (0-1), deep green (2-3), moss (4-5), watercress (6-7), lime (8-9), pale (10)
    'id_springs_moss': pk.make_ramp(['#0C1A16', '#16362A', '#24583A', '#3C8040', '#7CB04A', '#D4E89A']),
    # spring water over dark rock: wet slate (0-1), blue grey (2-3), lilac grey (4-5), pearl (6-7), white water (8-9), white (10)
    'id_springs_water': pk.make_ramp(['#24304A', '#46587A', '#8496B4', '#C4D0DE', '#EEF2F2', '#FFFFFF']),
    # the far canyon in the day's haze: blue shade (0-2), blue grey (3-4), haze (5-6), pale haze (7-8), pale (9-10)
    'id_springs_haze': pk.make_ramp(['#2C3448', '#4C5468', '#727A8C', '#9CA4B2', '#C4CCD6', '#E8EEF2']),
})
# the lowest step of the sky's ramp on which both text colours hold 4.5:1 (checked below)
SAFE = {'id_day': 4.9}
FINE = ('id_day', 'id_turquoise', 'id_springs_haze', 'id_springs_water')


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
LUMA = np.array([0.299, 0.587, 0.114])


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def copy(self):
        T = Tones()
        T.step, T.name, T.names = self.step.copy(), self.name.copy(), list(self.names)
        return T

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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on still parts only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ LUMA
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def sky(T, stops, ramp='id_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def veil(im, thick, ramp='id_smoke', step=8.0, most=0.9, levels=5):
    """Lay mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# ---- the far canyon, beyond the bend

def far_canyon(T, rim, foot, x0, seed=11):
    """The canyon's far walls beyond the bend, pale in the haze: a ragged rim along `rim` points, a few lit ledges, the far river's pale strip on row `foot`; right of column x0 only (the near wall
    covers the rest)."""
    top = curve(rim, XX) + 0.8 * (vn(XX * 1.4, 0 * XX, 2.0, seed) - 0.5)
    on = (YY >= np.round(top)) & (YY < foot) & (XX >= x0)
    f = np.clip((YY - top) / np.maximum(foot - top, 1), 0, 1)
    ledge = (np.abs(((YY - top) % 4.3) - 0.4) < 0.5) & (vn(XX, YY, 2.0, seed + 1) > 0.45)
    s = 5.6 - 1.4 * f + 0.9 * ledge + 0.5 * (vn(XX, YY * 2, 1.5, seed + 2) - 0.5)
    T.put(on, 'id_springs_haze', whole(s, 4))
    T.put(on & (YY == np.round(top)), 'id_springs_haze', 7.0)


# ---- the north wall

class Wall:
    """The canyon's north wall, broadside but running away to the right: a rim and a foot (column, row) line, an end where it turns away from us, the spring line at a fraction of its height.

    Above the spring line: black basalt in tall columns, each with a lit left face, a body and an upright dark joint, narrowing to the right with distance; broken ledges where one flow lies on the
    next (a lit lip over a shadow row); a sage cap on the rim. At the spring line a dark seep band. Below it the slope of moss, watercress and brush the springs keep green, with dark blocks of rock in
    it and a wet black row along the river."""

    def __init__(self, P, seed=5):
        self.P = P
        self.rim = curve(P['rim'], XX[0])                                    # per column
        self.foot = np.round(curve(P['foot'], XX[0]))
        a, b = P['end']                                                     # the end column at the rim and at the foot
        r0, f0 = self.rim[int(a)], self.foot[int(a)]
        self.end = a + (b - a) * np.clip((YY - r0) / (f0 - r0), 0, 1)
        self.on = (YY >= np.round(self.rim)[None, :]) & (YY < self.foot[None, :]) & (XX <= self.end)
        h = self.foot - self.rim
        self.f = (YY - self.rim[None, :]) / h[None, :]                       # 0 at the rim, 1 at the foot
        self.spring = P['spring'] + 0.09 * (vn(XX, 0 * YY, 5.0, seed) - 0.5)
        self.seed = seed

    def spring_row(self, x):
        """The row of the spring line at column x."""
        x = int(np.clip(round(x), 0, N - 1))
        return self.rim[x] + self.spring[0, x] * (self.foot[x] - self.rim[x])

    def paint(self, T):
        P, seed, on, f = self.P, self.seed, self.on, self.f
        cliff = on & (f < self.spring)
        slope = on & (f >= self.spring)
        # columns: their width shrinks with distance (to the right); each leans a little, and is broken into lengths at unlike heights
        w = P['cols'][0] + (P['cols'][1] - P['cols'][0]) * XX[0] / N
        u = np.cumsum(1.0 / w)[None, :] * np.ones((N, 1)) + 0.012 * YY + 0.25 * _hash(np.floor(np.cumsum(1.0 / w))[None, :] + 0 * YY, 2.0, seed)
        col = np.floor(u)
        rel = u - col                                                         # 0 at a column's left edge .. 1 at its right
        tone = 3.0 + 0.8 * (_hash(col, 3.0, seed) - 0.5) + 0.5 * (vn(XX, YY * 0.3, 3.0, seed + 2) - 0.5)
        tone = tone + np.where(rel < 0.34, 1.3, np.where(rel > 0.7, -0.7, 0.0))  # the lit left face, the shaded right edge
        joint = np.roll(col, -1, axis=1) != col
        tone = np.where(joint, 1.4, tone)
        # broken ledges between the flows, and the rim's cap rock
        for lf, gap in P['ledges']:
            row = np.round(self.rim + lf * (self.foot - self.rim))[None, :]
            keep = vn(XX, 0 * YY, 3.0, seed + int(lf * 100)) > gap
            tone = np.where((YY == row) & keep, 6.0, tone)
            tone = np.where((YY == row + 1) & keep, 0.8, tone)
        r = np.round(self.rim)[None, :]
        tone = np.where(YY == r, 6.4, tone)
        tone = np.where(YY == r + 1, 1.2, tone)
        # the seep band at the spring line: dark, wet
        seep = cliff & (f >= self.spring - 0.06)
        tone = np.where(seep, 1.0 + 0.6 * (vn(XX, YY, 1.5, seed + 9) > 0.6), tone)
        T.put(cliff, 'id_springs_basalt', whole(tone, 2))
        # the green slope: moss and watercress in clumps, brush darker, blocks of rock showing
        n = vn(XX * 1.2, YY * 1.6, 2.2, seed + 3)
        n2 = vn(XX, YY, 1.2, seed + 4)
        g = 3.6 + 2.0 * (n - 0.5) + 1.0 * (n2 > 0.7) - 0.8 * (n2 < 0.2) + 0.8 * (f - self.spring) / (1 - self.spring)
        T.put(slope, 'id_springs_moss', whole(g, 2))
        rock = slope & (vn(XX * 1.5, YY * 1.1, 1.8, seed + 6) > 0.78)
        T.put(rock, 'id_springs_basalt', whole(2.2 + 1.6 * ~np.roll(rock, 1, axis=0), 2))
        # the wet black row at the river, broken
        wet = on & (YY == self.foot[None, :] - 1) & (vn(XX, 0 * YY, 1.5, seed + 8) > 0.35)
        T.put(wet, 'id_springs_basalt', 1.0)
        # sage along the rim: low rounded tufts on the skyline
        tuft = (YY == r - 1) & (vn(XX, 0 * YY, 1.6, seed + 10) > 0.42) & (XX <= self.end)
        T.put(tuft, 'id_sage', 4.6)
        # the wall's end, turning away: a shaded edge column
        edge = on & (XX >= np.floor(self.end) - 0.5) & (f < self.spring)
        T.put(edge, 'id_springs_basalt', 1.6)


# ---- the springs

FILM = 0.0                                      # how thick the film between a veil's threads is (0: none)


class Spring:
    """One spring: (column, rows below the spring line its mouth lies, width at the mouth, width at the foot, 'veil', 'thread' or 'jet', lean in columns at the foot, rows it falls (None: to the river)).

    Each is a fan of 1 px threads of white water from one narrow burst at the mouth: they leave the mouth one after another (the outer ones a row or two lower, so the top is a point, never a flat or
    round edge) and spread as they fall. In a veil a pearl film of thin water lies between them over the upper part, and below it the threads hang apart over the moss as a fringe, the outer ones
    letting go before the foot; every gap opens downward, so nothing encloses a hole (closed holes and sideways jogs read as letters). A thread is one or two strands; a jet starts high on the bare rock
    and thins as it falls. Streaks run down every thread, two a loop, so the loop has no seam. Each pixel's water is a thickness 0..1 laid on id_springs_water."""

    L = 8.0                                     # px between streaks

    def __init__(self, W, x, dy, w0, w1, kind, lean=0.0, fall=None, seed=0):
        self.x, self.kind, self.seed = x, kind, seed
        self.top = int(round(W.spring_row(x) + dy))
        foot = int(W.foot[int(np.clip(round(x + lean), 0, N - 1))])
        self.bot = min(foot, self.top + fall) if fall else foot
        n = {'veil': max(3, int(round(w1 / 1.2))), 'thread': 1, 'jet': 1}[kind]
        thick = np.zeros((N, N))
        lo, hi = np.full(N, 99.0), np.full(N, -99.0)                            # each row's outer threads: the fan's edges
        H = max(self.bot - self.top, 1)
        for i in range(n):
            u = 0.0 if n == 1 else i / (n - 1) - 0.5                           # -0.5 .. 0.5 across the fan
            h = _hash(float(i), 3.0, seed)
            a = u * w0
            b = u * w1 + 1.3 * (h - 0.5)                                       # unequal spacing at the foot
            start = self.top + int(round(abs(u) * 2 * (1.0 + 1.2 * h)))         # the outer threads leave the mouth lower: a pointed top
            end = self.bot if abs(u) < 0.3 or kind != 'veil' else self.bot - int(round(H * (0.15 + 0.3 * _hash(float(i), 4.0, seed))))
            for y in range(start, end):
                t = (y - self.top) / H
                xc = x + a + (b - a) * t ** 1.8 + lean * t ** 1.4
                cov = np.clip(1.0 - np.abs(XX[0] - xc), 0, 1)
                lo[y], hi[y] = min(lo[y], xc), max(hi[y], xc)
                fade = 1.0 - 0.35 * t * (abs(u) > 0.2)
                thick[y] = np.maximum(thick[y], cov * fade)
        if kind == 'veil':                                                      # a pearl film of thin water between the threads, ragged at the sides low down
            rag = 0.8 * (vn(XX * 1.3, YY * 0.7, 1.0, seed + 9) - 0.5) * ((YY - self.top) / H > 0.4)
            film = (XX >= lo[:, None] + 1.2 + rag) & (XX <= hi[:, None] - 1.2 - rag) & ((YY - self.top) / H < 0.55 + 0.25 * vn(XX * 2.0, 0 * YY, 1.0, seed + 8))   # open from below: a fringe
            thick = np.maximum(thick, np.where(film, FILM, 0))
        mouth = (YY >= self.top) & (YY < self.top + 2) & (np.abs(XX - x) <= np.maximum(0.5, w0 / 2 - 0.3 * (YY - self.top)))
        thick = np.where(mouth, 1.0, thick)                                     # the burst at the mouth, narrow
        if kind == 'jet':                                                       # a short jet thins out as it falls: no end cap
            t = np.clip((YY - self.top) / H, 0, 1)
            thick = thick * np.where(t > 0.25, 1.0 - 0.6 * (t - 0.25) / 0.75, 1.0)
        self.thick = thick
        self.on = thick > 0.4
        self.wet = np.zeros((N, N), bool)                                       # below a short jet: the wet streak it leaves down the rock to the slope
        if kind == 'jet' and fall:
            self.wet = (np.abs(XX - x) < 0.5) & (YY >= self.bot) & (YY < W.spring_row(x) + 1)
        self.phase = 2 * np.pi * _hash(XX, 11.0, seed)
        self.c_foot = x + lean
        self.w1 = w1 if not fall else 0.0
        self.lands = not fall
        self.lip = (YY == self.top - 1) & (np.abs(XX - x) <= w0 / 2)           # the dark lip of rock the water bursts from under, no wider than the mouth
        on2 = self.on | np.roll(self.on, 1, 1) | np.roll(self.on, -1, 1)
        self.cress = ~self.on & on2 & (YY > self.top + 2) & (YY < self.bot)     # bright watercress beside the water

    def steps(self, p):
        """The water's step at each of its pixels at pose p."""
        run = self.L * 2 / BEATS                                              # two streaks pass a loop: 0.5 px a pose
        streak = np.sin(2 * np.pi * (YY - run * p) / self.L + self.phase)
        t = np.clip((YY - self.top) / max(self.bot - self.top, 1), 0, 1)
        s = 4.8 + 4.4 * self.thick - 1.4 * t + 0.8 * streak * (self.thick > 0.6)
        return np.where((YY - self.top) < 2, np.maximum(s, 9.4), s)


def foam(W, springs, art, p, seed=21):
    """Foam where the falls land: a ragged white patch under each foot over the first rows of water, rings of froth stirring outward slowly; and a thickness of mist over each foot."""
    thick = np.zeros((N, N))
    mist = np.zeros((N, N))
    for k, s in enumerate(springs):
        if not s.lands:
            continue
        c, w = s.c_foot, s.w1
        y0 = int(W.foot[int(np.clip(round(c), 0, N - 1))])
        deep = (0.6 + 0.15 * w) * (1.0 if art else 0.8)
        d = np.hypot((XX - c) / (0.4 * w + 0.6 + 0.4 * np.maximum(YY - y0, 0)), (YY - y0 + 0.3) / deep)
        ring = 0.5 + 0.5 * np.sin(2 * np.pi * (d * 2.2 - 2 * p / BEATS) + k)        # two rings a loop
        here = (YY >= y0) & (d < 1.0 + 0.25 * (vn(XX, YY, 1.4, seed + k) - 0.5))
        thick = np.maximum(thick, np.where(here, (1 - d) * 0.9 + 0.25 * ring * (d > 0.35), 0))
        mist = np.maximum(mist, np.exp(-((XX - c) / (0.6 * w + 1.4)) ** 2 - ((YY - y0 + 1.2) / 1.6) ** 2) * min(1.0, 0.25 + 0.12 * w))
    return thick, mist


# ---- the river

def river(T, W, src, P, seed=31):
    """The still river from the wall's foot to the panel's foot: near the wall a soft, broken mirror of what stands over it, squashed, laid on id_turquoise by brightness (the dark wall teal, the falls
    pale bands); toward us the mirror gives way to the water's own bright turquoise; a few level calm streaks and darker ripples, long and ragged."""
    g = src @ LUMA
    g = (np.roll(g, 1, 1) + 2 * g + np.roll(g, -1, 1)) / 4
    step = np.full((N, N), -1.0)
    for x in range(N):
        y0 = int(W.foot[x]) if W.on[int(W.foot[x]) - 1, x] else P['far_foot']
        for y in range(y0, N):
            d = y - y0
            shift = int(np.round(0.9 * np.sin(1.3 * (d // 2) + seed)))
            xs = int(np.clip(x + shift, 0, N - 1))
            sy = int(np.clip(y0 - 1 - d * P['squash'], 0, N - 1))
            q = np.clip(d / (N - y0), 0, 1)
            own = P['water'][0] + (P['water'][1] - P['water'][0]) * q
            mir = 2.4 + 6.0 * g[sy, xs] / 255
            k = P['mirror'] * np.exp(-d / P['fade'])
            step[y, x] = own + (mir - own) * k
    for r, a, b in P['calm']:
        rag = 2.0 * vn(XX[0], float(r), 3.0, seed + r)
        here = (XX[0] >= a + rag) & (XX[0] <= b - rag) & (step[r] >= 0)
        step[r] = np.where(here, np.maximum(step[r], P['water'][1] + 0.8), step[r])
    for r, a, b in P['ripples']:
        rag = 1.5 * vn(XX[0], float(r), 2.0, seed + 2 * r)
        here = (XX[0] >= a + rag) & (XX[0] <= b - rag) & (step[r] >= 0)
        step[r] = np.where(here, step[r] - 1.0, step[r])
    water = step >= 0
    T.put(water, 'id_turquoise', whole(step, 4))
    return water


# ---- the boat and its two people

def boat(T, x0, wl, L, p, art, look):
    """A small open motorboat seen from the bank, side on, bow to the left: a far rail, the dark inside, a pale near rail rising to a high bow, a red hull with its forefoot cut up toward the stem and a
    low square stern, an outboard motor on the stern; two seated people in plain clothes and life jackets, the one in the bow pointing up at the springs in the `look` poses. The whole boat rides a
    row up and down on the slow swell from the falls, held between: every rail stays level for its whole length."""
    wl = wl - (1 if (p // 8) % 2 else 0)
    for i in range(L):
        x = x0 + i
        rail = wl - 3 - (max(0, 4 - i) + 1) // 2                             # the rail rises 2 rows over the first 4 columns: a high bow
        bottom = min(wl, rail + 1 + i)                                        # the stem slants back down to the waterline
        if 2 <= i:
            T.dot(x, rail - 1, 'id_wool', 6.6 if i < L - 1 else 5.0)         # the far rail
        T.dot(x, rail, 'id_white', 8.4 if 1 <= i <= L - 2 else 7.0)
        for y in range(rail + 1, bottom + 1):
            T.dot(x, y, 'id_red', 1.6 if y == wl else (3.0 if y == wl - 1 else 4.6))
    for i in range(3, L + 1):                                                # its mirror: the hull's shade in the water, broken toward its ends
        T.dot(x0 + i, wl + 1, 'id_turquoise', 3.4 if 4 < i < L - 2 else 4.2)
        if (i + 1) % 4:
            T.dot(x0 + i, wl + 2, 'id_turquoise', 4.4)
    for i in range(3, L - 1):                                                # the inside, between the rails
        T.dot(x0 + i, wl - 4 - (1 if i < 4 else 0), 'id_steel', 2.2)
    sx = x0 + L                                                              # the outboard: a dark cowl and its leg into the water
    for y in range(wl - 5, wl - 2):
        T.dot(sx, y, 'id_steel', 4.6 if y == wl - 5 else 2.6)
        T.dot(sx + 1, y, 'id_steel', 1.6)
    T.dot(sx, wl - 2, 'id_steel', 1.2)
    T.dot(sx, wl - 1, 'id_steel', 1.2)
    for k, (fx, pose) in enumerate(((x0 + L // 3, 'point' if p in look else 'sit'), (x0 + L - 5, 'tiller'))):
        T.sprite(PEOPLE[art][pose], fx - 1, wl - 4, PEOPLE_INK[k])


# seated people facing left (toward the springs), drawn down to the boat's inside row: h hair, s skin (lit cheek), e a soft eye, j life jacket, J its shade, a sleeve
PEOPLE = {
    True: {'sit': ['.hh..', 'esh..', '.jJ..', 'jjJ..', 'jjJ..', '.jJ..'],
           'point': ['s....', 'ahh..', 'ash..', '.jJ..', 'jjJ..', 'jjJ..', '.jJ..'],
           'tiller': ['.hh..', '.seh.', '.jJj.', '.jjJa', '.jjJ.', '.jJ..']},
    False: {'sit': ['.hh..', 'esh..', 'jjJ..', 'jjJ..', '.jJ..'],
            'point': ['s....', 'ahh..', 'ash..', 'jjJ..', 'jjJ..', '.jJ..'],
            'tiller': ['.hh..', '.seh.', '.jjJa', '.jjJ.', '.jJ..']},
}
PEOPLE_INK = [dict(h=('id_fur', 1.2), s=('id_skin', 6.6), e=('id_skin', 5.0), j=('id_yellow', 6.2), J=('id_yellow', 4.4), a=('id_denim', 4.4)),
              dict(h=('id_fur', 4.4), s=('id_skin', 4.6), e=('id_skin', 3.2), j=('id_orange', 5.4), J=('id_orange', 3.6), a=('id_denim', 3.2))]


# ---- the heron, facing right, on its rock

# k crest plume (black), h white face and crown, B the bill, n pale grey neck, f breast plumes, w lit back, W blue-grey body, G its shade, l legs. Standing: the neck in an S, head up; lean: the
# neck stretched forward and low over the water in a flat S, the dagger bill in line with it, the body slimmer and tipped forward, the legs as they stood.
HERON = {
    True: {
        'stand': ['.....kh....',
                  '....kkhBBB.',
                  '......n....',
                  '.....n.....',
                  '.....nn....',
                  '......nf...',
                  '..wwwWWf...',
                  '.wWWWWWW...',
                  'wWWWWWG....',
                  '...GG......',
                  '....l.l....',
                  '....l.l....',
                  '....l..l...',
                  '....l..l...'],
        'lean': ['...............',
                 '...............',
                 '...............',
                 '...............',
                 '...............',
                 '...............',
                 '...............',
                 '..wwww..nn.....',
                 '.wWWWWWn..nkh..',
                 'wWWWGGf.....hBB',
                 '....l.l........',
                 '....l.l........',
                 '....l..l.......',
                 '....l..l.......'],
    },
    False: {
        'stand': ['....kh...',
                  '...kkhBB.',
                  '.....n...',
                  '....n....',
                  '....nf...',
                  '.wwWWf...',
                  'wWWWWW...',
                  '..GG.....',
                  '...l.l...',
                  '...l.l...',
                  '...l..l..'],
        'lean': ['............',
                 '............',
                 '............',
                 '............',
                 '............',
                 '.www..nn....',
                 'wWWWWn..nkh.',
                 '..GGf....hBB',
                 '...l.l......',
                 '...l.l......',
                 '...l..l.....'],
    },
}
HERON_INK = dict(k=('id_steel', 0.8), h=('id_white', 7.6), B=('id_yellow', 4.0), n=('id_wool', 4.8), f=('id_wool', 7.2), w=('id_steel', 6.0), W=('id_steel', 4.4), G=('id_steel', 2.8),
                 l=('id_fur', 2.2))


def rocks(T, P, seed=41):
    """The near boulders: hand-laid (column, top row, half width, rows) humps of the warm basalt, lit on top, dark and wet at the sides."""
    for i, (cx, top, a, h) in enumerate(P['rocks']):
        bump = top + (np.abs(XX - cx) / a) ** 2 * h + 0.6 * (vn(XX, 0 * YY, 2.0, seed + i) - 0.5)
        on = (YY >= np.round(bump)) & (np.abs(XX - cx) <= a + 0.5)
        lit = (YY - bump) < 1.2
        s = np.where(lit, 5.6 - 0.8 * (XX > cx + a * 0.4), 2.6 - 0.8 * (vn(XX, YY, 1.4, seed + i + 5) > 0.6))
        T.put(on, 'id_springs_basalt', whole(s, 2))
        T.put(on & ~np.roll(on, 1, axis=0) & (XX < cx), 'id_springs_basalt', 7.0)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 4.4), (8, 5.2), (16, 6.0), (24, 7.0), (34, 7.6)],
        rim=[(-4, 10), (10, 11.5), (24, 13.5), (38, 15.5), (52, 18), (66, 20)], foot=[(-2, 38), (30, 37), (66, 36)], end=(51, 56), spring=0.50,
        cols=(3.4, 1.9), ledges=((0.27, 0.45),),
        far_rim=[(44, 23), (54, 24), (60, 22.5), (68, 24)], far_foot=35,
        springs=[(5, -9, 2, 10, 'veil', 2.5), (12, 1, 1, 2, 'thread', 0.0), (17, -9, 1, 1, 'jet', 0.0), (22.5, 0, 2.5, 13, 'veil', -3.0), (28, -6, 1, 2.5, 'thread', 0.5),
                 (33, 3, 1, 1.5, 'thread', 0.0), (38.5, -4, 2, 8, 'veil', 1.5), (44, 1, 1, 2, 'thread', 0.0), (47, -7, 1.5, 1.5, 'jet', 0.0, 6)],
        squash=1.5, fade=10.0, mirror=0.8, water=(5.6, 6.6),
        calm=((44, 2, 22), (47, 40, 63), (52, 0, 18), (59, 22, 46), (62, 44, 63)), ripples=((42, 30, 44), (50, 50, 62), (55, 2, 14), (61, 8, 24)),
        boat=(24, 56, 22), heron=(3, 62), rocks=((7, 61, 9, 3.0), (59, 62, 6, 2.0)),
        look=range(5, 13), lean=range(17, 25),
    ),
    False: dict(
        sky=[(0, 5.0), (4, 5.2), (16, 5.6), (26, 6.0), (42, 6.8)],
        rim=[(-2, 10), (8, 20), (14, 26.5), (24, 28.5), (40, 30), (54, 31.5), (66, 33)], foot=[(-2, 45), (30, 44), (66, 43)], end=(53, 57), spring=0.48,
        cols=(2.8, 1.7), ledges=(),
        far_rim=[(50, 34), (58, 35), (68, 34)], far_foot=43,
        springs=[(3.5, -6, 1.5, 7, 'veil', 2.0), (9.5, 1, 1, 1.5, 'thread', 0.0), (16, -1, 1.5, 8, 'veil', -2.0), (22, -4, 1, 2, 'thread', 0.0), (27.5, -4, 1, 1, 'jet', 0.0),
                 (31, 2, 1, 1.5, 'thread', 0.0), (36.5, -3, 1.5, 5, 'veil', 1.0), (43.5, 1, 1, 1.5, 'thread', 0.0)],
        squash=1.6, fade=7.0, mirror=0.8, water=(5.4, 6.6),
        calm=((49, 2, 20), (52, 36, 62), (58, 24, 44), (62, 40, 63)), ripples=((47, 26, 38), (54, 48, 60), (61, 14, 26)),
        boat=(22, 55, 18), heron=(2, 60), rocks=((6, 59, 8, 2.6), (58, 61, 7, 2.0)),
        look=range(5, 13), lean=range(17, 25),
    ),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
_BACK = {}


def backdrop(art):
    """The still parts and the springs' shapes: sky, far canyon, the wall."""
    if art not in _BACK:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far_canyon(T, P['far_rim'], P['far_foot'], P['end'][0] - 2)
        W = Wall(P)
        W.paint(T)
        uncross(T)
        springs = [Spring(W, *sp, seed=i * 3 + 1) for i, sp in enumerate(P['springs'])]
        for sp in springs:
            T.put(sp.cress & (T.name == T.index('id_springs_moss')), 'id_springs_moss', 6.4)
            T.put(sp.lip & W.on, 'id_springs_basalt', 0.6)
            T.put(sp.wet & W.on & (T.name == T.index('id_springs_basalt')), 'id_springs_basalt', 6.2)
        _BACK[art] = (T, W, springs)
    return _BACK[art]


def frame_at(p, art):
    P = PLAN[art]
    T0, W, springs = backdrop(art)
    T = T0.copy()
    for s in springs:
        T.put(s.on, 'id_springs_water', whole(s.steps(p), 4))
    im = np.zeros((N, N, 3))
    T.lay(im)
    R = Tones()
    wet = river(R, W, im, P)
    fthick, mist = foam(W, springs, art, p)
    froth = wet & (fthick > 0.32)
    R.put(froth, 'id_springs_water', whole(np.clip(5.0 + 5.0 * fthick, 0, 10), 2))
    rocks(R, P)
    x0, wl, L = P['boat']
    boat(R, x0, wl, L, p, art, P['look'])
    hx, hf = P['heron']
    R.sprite(HERON[art]['lean' if p in P['lean'] else 'stand'], hx, hf, HERON_INK)
    R.lay(im)
    return veil(im, np.where(wet | W.on, mist, 0), step=8.4, most=0.55)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:                                                       # the clock's space holds frame 0's pixels in every pose
            for p in poses:
                poses[p][CALM] = poses[0][CALM]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'thousand springs')


if __name__ == '__main__':
    steps = {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, r in steps.items() for i in r) >= 4.55
    skies = {'canyon day': [(y, pk.shade('id_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
