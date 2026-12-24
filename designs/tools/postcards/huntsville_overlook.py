"""huntsville-overlook: blue dusk on a mountain overlook in northern Alabama, a couple under one blanket on an old stone wall, the lights of Huntsville in the valley below and a barred owl in the oak beside them; a 64x64 LED panel.

The picture. We stand a few steps behind the wall. Two adults sit on it with one rust-coloured blanket round both of them, a pair of pale stripes running across both backs, one's hand holding its edge round the other's arm.
Beyond them the sun has gone behind long low hills and left a band of rose and amber, which edges their cheeks and the oak's bark. Below lies the valley: streets of warm lamps and a few cool ones that follow it and close up
in the middle of town, a pond with the last of the sky in it, then dark woods and the mountain's own shoulder with a road. On the oak's limb near us sits the owl. The overlook is an invented one on the mountain east of the town.
A mountain about 300 m high would leave the town only a few rows deep, so the valley is stretched in height.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The one on the right sits up to drink from a paper cup, and the blanket slides from their shoulder; the other draws it up again and they lean back in.
Meanwhile the owl turns its head far round and back. Then it calls softly, its white throat swelling; first one of the couple and then the other turn to it, it turns its head to them, blinks once, and they look back at the lights
while it ruffles its feathers. The town's lights never change.

How the loop closes. Everybody ends in the pose they began in: what the sip undoes, the hand puts right. One car climbs the mountain road, out from behind the oak's trunk and down out of sight behind the wall; then the road is
empty until the next loop. That is a second car, not the first one come back, and there are never two at once.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'huntsville-overlook'
FRAMES, SPEED = 48, 200
META = {"title": "Above Huntsville", "category": "nature",
        "description": "Blue dusk on a mountain overlook in Alabama: a couple share one blanket on an old stone wall while the lights of Huntsville spread through the valley below, "
                       "and a barred owl calls from the oak beside them. #alabama #dusk #pixelart"}
# the series' light text pair, for dusk skies
TEXT_LIGHT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    # ---- this place
    # blue dusk: deep blue overhead (0-3), blue violet (4-5), rose (6-7), amber (8-9), the last light (10)
    'al_bluedusk': pk.make_ramp(['#1A2A62', '#28407E', '#48609C', '#94789E', '#E0907E', '#FFC884']),
    # the hills beyond the valley: blue (0-4), rose where the light still lies behind them (6-8)
    'al_duskhill': pk.make_ramp(['#1A2450', '#2A3666', '#46487A', '#6E5C86', '#A87C8C', '#DCA692']),
    # the valley floor: night blue (0-2), plum (3-4), the town's own glow (5-7)
    'al_valley': pk.make_ramp(['#131E42', '#1E2E5A', '#363C6C', '#6A4E6E', '#A86C5E', '#E8A860']),
    # street lamps and windows, warm: ember (0-4), amber (5-7), cream (8-10)
    'al_townlight': pk.make_ramp(['#4A3258', '#8A4E50', '#CC7C48', '#F6AE52', '#FFD688', '#FFF2CC']),
    # the few cool ones
    'al_coollight': pk.make_ramp(['#2A3C70', '#466498', '#6E98BC', '#9CC8D4', '#CCE8E6', '#F2FCF4']),
    # rough limestone at dusk: blue shade (0-3), violet grey (4-6), rose cream (8-10)
    'al_duskstone': pk.make_ramp(['#1E2448', '#363E66', '#5A5C80', '#84809A', '#B8A4A8', '#EACCB4']),
    # a barred owl's feathers at dusk
    'al_barred': pk.make_ramp(['#241E38', '#443A50', '#6E5E68', '#9C8A84', '#CEBCA6', '#F6E8CE']),
    # ---- from the opener
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_rust': pk.make_ramp(['#2A1632', '#582838', '#924030', '#C4643A', '#E89A62', '#FFD2A0']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
FINE = ('al_bluedusk', 'al_duskhill', 'al_valley')   # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies (0..1), how far off its middle (-1 upper or left edge, 1 lower or right edge) and whether it is inside."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        r = r1 + (r0 - r1) * (1 - s) ** 0.8
        d_ = np.hypot(ex, ey) / r
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the plan of each version: rows and columns on the panel

# seat: the row of the wall's top; pair: the column of the taller one's middle and the row of the crown of their head; far: the row where the valley floor begins; owl: its first column and the row of the limb under its feet
PLAN = {
    True: dict(seat=52, pair=(14, 26), far=33, owl=(44, 25), town=(45, 38.0, 15, 4.6),
               sky=[(0, 0.0), (10, 1.0), (18, 2.7), (24, 5.1), (29, 7.8), (33, 9.2)],
               stars=[(6, 5, 5.4), (21, 10, 4.4), (14, 3, 3.6), (9, 17, 3.8), (38, 13, 4.0)],
               limbs=[([(66, 60), (63, 48), (62, 36), (60, 27), (61, 14), (58, 2), (59, -6)], 4.6, 2.6, 3), ([(61, 31), (54, 27.4), (46, 26.2), (39, 26.6), (33, 24.4), (28, 24.8)], 2.4, 0.5, 5),
                      ([(60, 10), (50, 4), (40, 3.4), (30, 0)], 1.9, 0.6, 7), ([(50, 4), (45, -1)], 1.0, 0.6, 8), ([(40, 3.4), (34, 7), (30, 7.4)], 0.8, 0.4, 9)],
               leaves=[(29, 24, 1), (32, 26, 2), (36, 26, 3), (31, 7, 1), (34, 8, 2), (41, 4, 3), (46, 5, 1), (52, 1, 2), (36, 1, 3), (57, 7, 1), (39, 27, 2), (31, 1, 1)],
               pond=(50, 45.4, 5.4, 1.6), road=[(64, 45.6), (59, 46.6), (54, 47.0), (50, 48.4), (46, 48.8), (42, 50.4), (38, 51.0), (33, 53)]),
    False: dict(seat=57, pair=(13, 35), far=43, owl=(45, 41), town=(43, 47.4, 14, 3.4),
                sky=[(0, 0.0), (12, 0.5), (25, 1.6), (30, 3.3), (35, 6.0), (40, 8.6), (43, 9.4)],
                stars=[(4, 4, 5.4), (7, 25, 3.8), (2, 15, 4.2)],
                limbs=[([(67, 64), (63.6, 54), (62.6, 44), (61.6, 34), (62.4, 20), (60.4, 8), (62, -4)], 4.0, 1.7, 3), ([(62, 46.6), (55, 43.0), (47, 42.2), (41, 41.8), (36, 38.6)], 2.0, 0.4, 5),
                       ([(61, 14), (57.6, 9), (57.4, 3), (55, -3)], 1.0, 0.5, 7), ([(62, 24), (58, 20)], 0.9, 0.5, 8)],
                leaves=[(57, 8, 1), (56, 1, 2), (58, 20, 3), (57, 14, 1), (35, 35, 2), (38, 38, 3), (60, 2, 3), (58, 26, 2)],
                pond=(48, 52.4, 4.6, 1.3), road=[(64, 52.0), (58, 52.8), (54, 53.0), (49, 54.4), (45, 54.6), (40, 56), (36, 56.4), (32, 58)]),
}

_STILL = {}


# ---- sky, hills, the valley and its lights

def sky(art):
    P = PLAN[art]
    T = Tones()
    side = 0.5 * np.clip(1 - np.abs(XX - 34) / 30.0, 0, 1) * (YY > 28 if not art else YY > 14)
    T.put(YY >= 0, 'al_bluedusk', whole(sky_steps(P['sky'], YY) + side, 4))
    for x, y, s in P['stars']:
        T.dot(x, y, 'al_coollight', s)
    # long low hills on the far side of the valley, the farthest the palest
    f = P['far']
    for k, (base, up, wide, step) in enumerate(((f - 1.4, 2.6, 17.0, 5.6), (f - 0.2, 2.2, 12.0, 4.0))):
        top = np.round(base - up * vn(XX / wide, 0 * XX, 1.0, 11 + k) ** 1.4 * 1.5)
        T.put(YY >= top, 'al_duskhill', whole(step - 0.35 * (YY - top), 4))
    return T


def lights(art):
    """The town as steps of glow on the ground and as single lamps: {(x, row): (ramp, step)}. Streets run along the valley and out of it, close together in the middle, and stop in dark woods."""
    P = PLAN[art]
    f, low = P['far'], P['seat'] + 2
    cx, cy, rx, ry = P['town']
    glow, lamps = np.zeros((N, N)), {}

    def street(pts, seed, bright, gap, cool=0.0):
        pts = np.array(pts, float)
        t = np.linspace(0, 1, 160)[:, None]
        way = (1 - t) ** 2 * pts[0] + 2 * t * (1 - t) * pts[1] + t ** 2 * pts[2]
        left, i, last = 0.0, 0, way[0]
        for q in way:
            left -= float(np.hypot(*(q - last)))
            last = q
            x, y = int(round(q[0])), int(round(q[1]))
            if not (0 <= x < N and f <= y < low):
                continue
            near = (y - f) / (low - f)
            thick = np.exp(-((x - cx) / (rx * 1.25)) ** 2 - ((y - cy) / (ry * 2.6)) ** 2)
            glow[y, x] = max(glow[y, x], (1.3 + 2.4 * thick) * bright)
            if left <= 0:
                i += 1
                left = gap * (0.75 + 0.9 * near) * (0.7 + 0.9 * float(_hash(i, seed, 5)))
                if float(_hash(i, seed, 6)) < 0.42 + 0.55 * thick:
                    s = 4.4 + 2.2 * float(_hash(i, seed, 7)) + 2.6 * thick * bright
                    lamps[(x, y)] = ('al_coollight' if float(_hash(i, seed, 8)) < cool else 'al_townlight', s)

    for i in range(9):                                          # farms and houses on their own, out in the dark
        x, y = int(8 * float(_hash(i, 1, 9))), f + 1 + int(9 * float(_hash(i, 2, 9)))
        if i % 2 == 0:
            lamps[(x, y)] = ('al_townlight', 3.0 + 1.6 * float(_hash(i, 3, 9)))
    for k, s in enumerate(STREETS[art]):
        street(s[:3], 20 + k, *s[3:])
    # none beside a face, where they would hang from a nose
    ax, ay = P['pair']
    lamps = {q: v for q, v in lamps.items() if not (6 < q[0] < ax + 20 and q[1] < ay + 13)}
    return glow, lamps


STREETS = {
    # three (x, row) points of a bend, how bright, the gap between lamps, the share of cool ones
    True: [((26, 34.4), (44, 36.0), (64, 34.2), 1.0, 1.5, 0.1), ((28, 36.6), (43, 39.2), (64, 36.6), 1.15, 1.6, 0.2), ((36, 43.4), (46, 41.8), (64, 38.6), 0.9, 1.9, 0.1),
           ((38, 46.0), (47, 45.6), (62, 41.4), 0.7, 2.8, 0.1), ((43, 33.6), (40, 36), (31, 38), 0.9, 1.7, 0.1), ((48, 33.6), (47, 38), (37, 43), 1.1, 1.7, 0.3), ((49, 33.6), (53, 38), (64, 43), 0.9, 1.8, 0.1)],
    False: [((25, 44.4), (43, 45.8), (62, 44.2), 1.0, 1.5, 0.1), ((27, 46.4), (43, 48.6), (62, 46.6), 1.15, 1.6, 0.2), ((34, 50.8), (46, 50.8), (62, 48.8), 0.85, 2.0, 0.1),
            ((40, 43.6), (37, 46), (30, 48), 0.9, 1.7, 0.1), ((45, 43.6), (44, 47), (35, 50), 1.1, 1.7, 0.3), ((46, 43.6), (50, 47), (61, 51), 0.9, 1.8, 0.1)],
}


def valley(art):
    P = PLAN[art]
    f = P['far']
    cx, cy, rx, ry = P['town']
    T = Tones()
    on = YY >= f
    t = np.clip((YY - f) / (P['seat'] - f), 0, 2)
    haze = 3.0 * np.exp(-((XX - cx) / rx) ** 2 - ((YY - cy) / (ry * 1.5)) ** 2)
    woods = vn(XX / (3.4 + 3 * t), YY / (1.1 + 0.8 * t), 1.0, 31) - 0.5
    T.put(on, 'al_valley', whole(2.9 - 1.5 * t + haze + 1.5 * woods, 2))
    glow, lamps = lights(art)
    T.lift(on & (glow > 0), whole(glow * 0.75, 2))
    # a pond that holds a little of the sky, with two lamps mirrored in it
    px, py, prx, pry = P['pond']
    pond = np.hypot((XX - px - 1.6 * (YY - py)) / (prx * (0.75 + 0.5 * vn(YY / 1.1, 0 * YY, 1.0, 41))), (YY - py) / pry) < 1
    for q in [q for q in lamps if pond[q[1], q[0]]]:
        del lamps[q]
    T.put(pond, 'al_bluedusk', whole(5.2 + 1.3 * (YY <= py) - 0.7 * (vn(XX / 3.0, YY, 1.0, 43) > 0.6), 4))
    for (x, y), (name, s) in lamps.items():
        T.dot(x, y, name, s)
    for x, name in ((px - 3, 'al_townlight'), (px + 2, 'al_townlight')):
        T.dot(x, py - pry - 0.6, name, 8.4)
        T.put(box(x, int(py + 0.6), x + 1, int(py + 0.6)), name, 4.4)
    # the mountain's own wooded shoulder under us, the road cut into it
    way = P['road']
    ridge = curve([(x, y - (1.8 if art else 1.4)) for x, y in way] + [(24, way[-1][1] + 2)], XX)
    crown = np.round(ridge + 1.6 * (vn(XX / 2.3, 0 * XX, 1.0, 51) - 0.5))
    slope = YY >= crown
    n = vn(XX / 2.2, YY / 1.5, 1.0, 53) - 0.5
    T.put(slope, 'al_pine', whole(1.1 + 2.2 * n + 0.8 * (YY - crown < 1), 2))
    rust = slope & (vn(XX / 5.0, YY / 2.6, 1.0, 55) > 0.62)
    T.put(rust, 'al_copper', whole(1.2 + 1.6 * n + 0.8 * (YY - crown < 1), 2))
    # what shows of the road between the trees
    for i in range(121):
        x, y = road_at(art, i / 120.0)
        if float(vn(np.array(x / 3.0), np.array(0.0), 1.0, 57)) > 0.36:
            T.dot(x, y, 'al_duskstone', 3.4)
    return T


def road_at(art, u):
    """A place on the mountain road, u from 0 (far down) to 1 (gone behind the oak or the wall)."""
    way = np.array(PLAN[art]['road'], float)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way, axis=0).T))])
    return np.interp(u * run[-1], run, way[:, 0]), np.interp(u * run[-1], run, way[:, 1])


# ---- oak and wall

LEAF = {1: ['rr.', '.Rr', '.d.'], 2: ['rR', 'dr', '.d'], 3: ['.rR', 'rr.', 'd..']}
LEAF_INK = dict(R=('al_copper', 6.6), r=('al_copper', 5.0), d=('al_copper', 3.2))


def oak(T, art):
    """The oak, bare but for a few russet leaves: plum bark, its left edge touched by the afterglow."""
    P = PLAN[art]
    for i, (pts, r0, r1, seed) in reversed(list(enumerate(P['limbs']))):
        along, off, best = tube(pts, r0, r1)
        on = best <= 1.0 + 0.2 * (vn(along / 3.0, np.sign(off), 1.0, seed) - 0.5)
        plate = vn(along / 3.4, off * 0.5 * (r0 + r1), 1.0, seed + 2) - 0.5
        T.put(on, 'al_bark', whole(2.0 + 1.0 * off * (i == 0) + 2.6 * plate, 2))
        T.lift(on & ~shifted(on, 1, 0) & (i == 0) & (vn(YY / 2.4, 0 * YY, 1.0, seed + 5) > 0.3), 2.6)
        if i:
            T.lift(on & ~shifted(on, 0, -1), 1.6)
    for x, y, k in P['leaves']:
        T.sprite(LEAF[k], x, y + 2, LEAF_INK)


def wall(T, art):
    """A low wall of rough limestone laid dry: long flat capstones, no two alike, over stones of unlike height whose joints wander."""
    s = PLAN[art]['seat']
    grain = vn(XX / 2.6, YY / 1.3, 1.0, 63) - 0.5
    T.put(YY >= s, 'al_duskstone', 1.2)
    for c, (y, h) in enumerate(((s + 4, 4), (s + 8, 5), (s + 13, 4))):
        x, i = -2 - 3 * c, 0
        while x < N:
            w = 5 + int(8 * float(_hash(c, i, 66)))
            up, down = int(2 * float(_hash(c, i, 68))), int(2 * float(_hash(c, i + 1, 69)))
            on = box(x, y - up, x + w - 2, y + h - 2 - down) & ~(box(x, y - up, x, y - up) | box(x + w - 2, y + h - 2 - down, x + w - 2, y + h - 2 - down))
            tone = 2.0 + 2.2 * float(_hash(c, i, 67))
            T.put(on, 'al_duskstone', whole(tone + 1.8 * grain + 0.9 * (YY == y - up), 2))
            x, i = x + w, i + 1
    x, i = -5, 0
    while x < N:
        w = 10 + int(8 * float(_hash(i, 1, 61)))
        up, thin, tone = int(1.9 * float(_hash(i, 2, 61))) * (x > 34), int(2 * float(_hash(i, 4, 61))), 3.4 + 1.2 * float(_hash(i, 3, 61))
        T.put(box(x, s - up, x + w - 1, s + 3), 'al_duskstone', 1.6)
        T.put(box(x, s - up, x + w - 2, s + 2 - thin), 'al_duskstone', whole(tone + 1.8 * grain, 2))
        T.put(box(x + 1, s - up, x + w - 3, s - up), 'al_duskstone', whole(tone + 1.7 + 1.6 * grain, 2))
        x, i = x + w, i + 1


# ---- the couple

# A, the taller: deep brown skin, short black curls. o: looking out, seen from behind three-quarters; t: turned to the owl, in profile
A_HEAD = {
    'out': ['..hhHhH..',
            '.hhhhhhH.',
            'hhhhhhhhH',
            'hhhhhhsSg',
            'hhhheesSg',
            '.hhhefSSg',
            '.hhhsSSg.',
            '...ssSS..',
            '...sssS..'],
    'owl': ['..hhHhH..',
            '.hhhhhhH.',
            'hhhhhSSS.',
            'hhheSSSg.',
            'hhefSkSg.',
            '.hhsSSSSG',
            '..ssSSmg.',
            '...sSSSg.',
            '...sss...'],
}
A_INK = dict(h=('al_hair', 0.6), H=('al_hair', 3.2), s=('al_skin', 1.9), S=('al_skin', 2.9), g=('al_skin', 4.6), G=('al_skin', 3.8), e=('al_skin', 2.3), f=('al_skin', 1.2), k=('al_hair', 0.0), m=('al_skin', 1.5))
# B, leaning: fair skin, fair hair gathered low with a teal tie
B_HEAD = {
    'out': ['..cCCCC..',
            '.ccccCCC.',
            'cccccccCC',
            'cccccccSg',
            'cccccceSg',
            '.cccccfSg',
            '.dccccSg.',
            '..ddcsS..'],
    'owl': ['..cCCCC..',
            '.ccccCCC.',
            'ccccccSSS',
            'cccccSSSg',
            'ccceSSkSg',
            'ccccfSSSGg',
            '.dcccpSmg.',
            '..dcsSSg.'],
    'sip': ['...cCCCC..',
            '..ccccCCC.',
            '.ccccccCSS',
            '.cccccSSSg',
            '.ccceSSqqg',
            '.ccccfSSSG',
            '..dccccSSS',
            '..ddcsSSg.'],
}
B_INK = dict(c=('al_hair', 6.2), C=('al_hair', 8.0), d=('al_hair', 5.0), S=('al_skin', 7.4), s=('al_skin', 5.8), g=('al_skin', 9.0), G=('al_skin', 8.2), e=('al_skin', 6.4), f=('al_skin', 5.6), k=('al_hair', 0.4),
             q=('al_skin', 5.0), m=('al_skin', 4.8), p=('al_skin', 6.8))


def drape(x, c, w, top, drop):
    """The row of a shoulder line round the column c: `w` to each side, `top` its row at the neck, falling `drop` rows at the arm."""
    u = np.abs(x - c) / w
    return top + drop * u ** 2.4 + 60.0 * (u > 1)


def couple(T, art, st):
    P = PLAN[art]
    ax, ay = P['pair']
    s = P['seat']
    bx = ax + 11
    lean = st['lean']                       # 1: B's head lies on A's shoulder
    sa, sb = ay + 9, ay + 12
    grow = 1.6 if art else 0.4
    # their coats, seen only where the blanket is not
    ta, tb = drape(XX, ax, 8.4 + grow, sa, 5.0), drape(XX, bx + 0.6, 7.4 + grow, sb, 4.6)
    T.put((YY >= ta) & (YY <= s), 'al_cloth_yellow', whole(2.6 + 0.10 * (XX - ax), 2))
    raised = (st['b'] == 'sip') & (YY > sb + 5) & (XX > bx + 5 + int(grow))         # while B drinks no sleeve hangs at the blanket's edge
    T.put((YY >= tb) & (YY <= s) & ~raised, 'al_cloth_teal', whole(2.2 + 0.16 * (XX - bx), 2))
    T.put((YY >= tb) & (YY <= tb + 1) & (XX > bx + 1), 'al_cloth_teal', 4.4)
    # the blanket: one cloth from arm to arm, a fold where it hangs between two backs
    slip = st['slip']
    ba = np.where(np.abs(XX - ax) < 3.0, ta + 1.4, ta)
    away = np.clip((XX - bx + 1.0) / 5.0, 0, 1)
    bb = tb + 1.0 * (np.abs(XX - bx) < 3) + slip * 4.6 * away
    top = np.minimum(ba, bb)
    span = (XX >= ax + 3) & (XX <= bx - 2)                      # it hangs straight across from one back to the other
    top = np.round(np.where(span, np.minimum(top, sa + 1.4 + (sb + 0.6 - sa - 1.4) * (XX - ax - 3) / 6.0 + 0.5), top))
    left, right = ax - 8.6 - grow - 0.10 * (YY - sa), bx + 5.8 + grow + 0.04 * (YY - sb) - 0.6 * slip
    hem = s + (5 if art else 3) + 0.8 * np.sin(XX / 3.6) + 0.04 * (XX - ax)
    on = (YY >= top) & (XX >= left) & (XX <= right) & (YY <= hem)
    mid = (ax + bx) / 2.0 + 0.8
    xa, xb = (XX - ax) / 9.0, (XX - bx) / 8.0
    round_ = np.where(XX < mid, 0.9 * xa, 0.3 + 1.2 * xb)
    d = YY - top
    fold = 0.9 * np.sin((XX - mid) * (0.95 - 0.012 * d) + 0.10 * d) * np.clip(d / 8.0, 0.1, 1)
    step = 3.2 + 0.9 * round_ + fold - 0.05 * d
    crease = np.abs(XX - mid + 0.12 * d - 0.6) < 0.9
    step = step - 0.8 * crease * np.clip(d / 6.0, 0, 1)
    T.put(on, 'al_rust', whole(step + 0.3, 2))
    band = np.minimum(np.where(np.abs(XX - ax) < 9.6, ta, 99), np.where(np.abs(XX - bx) < 9, tb + slip * 3.0 * away, 99))
    h = YY - np.round(band * 0.55 + 0.45 * (sa + 3 + 0.12 * (XX - ax)))
    for a, name, by in ((6, 'al_canvas', 0.6), (7, 'al_canvas', 0.2), (9, 'al_canvas', 0.2)):
        T.put(on & (h == a + art), name, whole(step + by, 2))
    # the taller one's arm lies round the other's back, under the cloth
    if st['hand'] is not None:
        u = np.clip((XX - ax - 4) / (bx + 2.0 - ax), 0, 1)
        arm = sa + 4.5 + (sb + 5.0 + 3 * slip - sa - 4.5) * u
        T.lift(on & (XX > ax + 4) & (np.abs(YY - arm) < 1.1), 0.7)
        T.lift(on & (XX > ax + 5) & (np.abs(YY - arm - 2.4) < 1.0), -0.7)
    T.lift(on & (YY == top), 1.5)
    T.put(on & (YY > hem - 1) & (XX % 2 == 0), 'al_canvas', whole(step - 0.4, 2))
    # collars, then heads
    T.put(box(ax - 2, sa, ax + 2, sa), 'al_cloth_yellow', 4.0)
    sips = st['b'] == 'sip'
    nx, ny = bx - 4 - lean + sips, ay + 3 + (lean > 0)
    T.put(box(nx + 3, ny + 8, nx + 7, ny + 9), 'al_cloth_teal', 3.4)
    T.put(box(nx + 4, ny + 8, nx + 6, ny + 8), 'al_cloth_teal', 4.4)
    T.sprite(A_HEAD[st['a']], ax - 4, ay + 8, A_INK)
    hx, hy = nx, ny
    T.sprite(B_HEAD[st['b']], hx, hy + 7, B_INK)
    T.put(box(hx + 2, hy + 8, hx + 3, hy + 8), 'al_cloth_teal', 6.4)
    for j, (a, b) in enumerate(((1, 3), (1, 3), (1, 3), (2, 3), (2, 2))):
        T.put(box(hx + a, hy + 9 + j, hx + b, hy + 9 + j), 'al_hair', 5.0)
        T.dot(hx + b, hy + 9 + j, 'al_hair', 6.6)
    # A's hand holding the blanket's edge round B's arm
    if st['hand'] is not None:
        gx, gy = bx + 5 + int(grow), sb + 5 + int(round(3.4 * slip))
        T.put(box(gx, gy, gx + 2, gy), 'al_skin', 5.0)
        T.put(box(gx, gy + 1, gx + 2, gy + 1), 'al_skin', 2.8)
        T.dot(gx + 1, gy + 2, 'al_skin', 2.6)
    # B's cup
    x, y = bx + 9 + int(grow), s - 4
    if sips:
        cx, cy = hx + 10, hy + 5
        for k, (u, v) in enumerate(((8, 9), (8, 10), (8, 10), (7, 11), (7, 11), (7, 10))):          # the sleeve, bent at the elbow
            T.put(box(bx + u, sb + k, bx + v, sb + k), 'al_cloth_teal', 4.2 - 0.3 * k)
        T.put(box(cx, cy, cx + 2, cy + 2), 'al_cloth_red', 5.0)
        T.put(box(cx, cy, cx + 2, cy), 'al_cloth_white', 8.0)
        T.put(box(cx + 1, cy + 3, cx + 2, cy + 3), 'al_skin', 7.4)
    else:
        T.put(box(x - 2, y + 1, x - 1, y + 2), 'al_cloth_teal', 3.6)
        T.put(box(x, y, x + 2, y + 3), 'al_cloth_red', 5.0)
        T.put(box(x, y, x + 2, y), 'al_cloth_white', 8.0)
        T.put(box(x - 1, y + 1, x, y + 2), 'al_skin', 7.4)


# ---- the owl

# a barred owl: round head without tufts, dark eyes in pale discs, bars across the throat, streaks down the belly
O_HEAD = {
    'front': ['...DDDDD...',
              '.DDbmDmbDD.',
              '.DmcmDmcmD.',
              'DmcccDcccmD',
              'DcKkcmcKkcD',
              'DckkcYckkcD',
              '.DmccYccmD.',
              '.DDmcccmDD.'],
    'left': ['...DDDDD...',
             '..DbmDmbDD.',
             '.DmcDmcmbD.',
             'DcccDcccmbD',
             'DKkcmcKkcmD',
             'DkkcYckkcbD',
             '.DccYccmbD.',
             '.DDmccmmDD.'],
    'right': ['...DDDDD...',
              '.DDbmDmbD..',
              '.DbmcmDcmD.',
              'DbmcccDcccD',
              'DmcKkcmcKkD',
              'DbckkcYckkD',
              '.DbmccYccD.',
              '.DDmmccmDD.'],
    'far': ['...DDDDD...',
            '.DDmmbmmD..',
            '.DmbmmmDcD.',
            'DmmmbmmDccD',
            'DbmmmbDcKkD',
            'DmmbmmDckkY',
            '.DmmmbmDcY.',
            '.DDmmmmmDD.'],
    'back': ['...DDDDD...',
             '.DDmmbmmDD.',
             '.DmbmmmbmD.',
             'DmmmbmbmmmD',
             'DbmmmmmmmbD',
             'DmmbmmmbmmD',
             '.DmmmbmmmD.',
             '.DDmmmmmDD.'],
}
O_BODY = ['.BmbwbwbmB.',
          '.BwbwbwbwB.',
          'BmwswwwswmB',
          'BbwswswswbB',
          'BmwwwswwwmB',
          'BbswwswwsbB',
          '.BswswwwsB.',
          '..BwswswB..',
          '...yy.yy...']
O_TAIL = ['....Bmb....', '....BbB....', '....mB.....']
O_INK = dict(D=('al_barred', 2.4), m=('al_barred', 5.4), b=('al_barred', 3.4), c=('al_barred', 7.4), r=('al_barred', 5.0), k=('al_barred', 0.0), K=('al_barred', 1.8), Y=('al_paint_yellow', 4.8), w=('al_barred', 7.6), s=('al_barred', 4.0), B=('al_barred', 2.8),
             y=('al_paint_yellow', 3.0), P=('al_barred', 9.2))


def owl(T, art, st):
    x, foot = PLAN[art]['owl']
    body = list(O_BODY)
    if art:
        body = body[:5] + ['BbswwwswwbB', 'BmswswswwmB'] + body[5:]
    else:
        body = body[:5] + body[7:]
    n = len(body)
    if st['ruffle']:
        body = [('.b'[j % 2] + 'm' + r[1:-1] + 'm' + 'b.'[j % 2]) if 0 < j < n - (1 if n < 9 else 2) else '.' + r + '.' for j, r in enumerate(body)]
        T.sprite(body, x - 1, foot, O_INK)
    else:
        T.sprite(body, x, foot, O_INK)
    T.sprite(O_TAIL, x, foot + 4, O_INK)
    head = list(O_HEAD[st['owl']])
    if st['blink']:
        head = [r.replace('K', 'k').replace('k', 'c' if j == 4 else 'b') for j, r in enumerate(head)]
    down = st['call'] > 0
    T.sprite(head, x, foot - n + 1 + down, O_INK)
    if st['call']:
        c = {'left': -1, 'front': 0, 'right': 1}[st['owl']]
        y = foot - n + 2 + down
        for j, row in enumerate(('wPPPw', 'PPwPwPP', '.PwPwP.')[:1 + st['call']]):          # the white throat swells
            T.sprite([row], x + 5 + c - len(row) // 2, y + j, O_INK)
        T.dot(x + 5 + c, y - 1, 'al_barred', 0.6)


# ---- the story, pose by pose

def story(p):
    st = dict(a='out', b='out', lean=1, slip=0.0, hand=0, owl='front', blink=False, ruffle=False, call=0)
    if 3 <= p <= 8:
        st.update(lean=0, slip={3: 0.0, 4: 0.6}.get(p, 1.0 if p < 7 else 0.5 if p == 7 else 0.0))
    if 4 <= p <= 6:
        st['b'] = 'sip'
    if 14 <= p <= 23:
        st['b'] = 'owl'
    if 15 <= p <= 24:
        st['a'] = 'owl'
    st['owl'] = 'right' if p in (5, 11) else 'far' if p in (6, 7, 10) else 'back' if p in (8, 9) else 'left' if 17 <= p <= 25 else 'front'
    st['call'] = {12: 1, 13: 2, 14: 2, 15: 1}.get(p, 0)
    st['blink'] = p in (20, 21)
    st['ruffle'] = p in (27, 28)
    return st


def car(im, art, p):
    """One car climbs the mountain road once a loop: two lamps side by side and the bit of road they light."""
    u = p / 26.0
    if u > 1:
        return
    x, y = road_at(art, u)
    x2, y2 = road_at(art, min(1, u + 0.06))
    x, y = int(round(x)), int(round(y))
    d = 1 if x2 > x else -1
    for k, w in ((1, 0.6), (2, 0.42), (3, 0.24)):
        q = x + d * (k + (d > 0)), y + (1 if k > 1 else 0)
        if 0 <= q[0] < N and 0 <= q[1] < N:
            im[q[1], q[0]] = im[q[1], q[0]] * (1 - w) + colours('al_townlight', np.array(6.0)) * w
    for k in (0, 1):
        if 0 <= x + k < N:
            im[y, x + k] = colours('al_townlight', np.array(9.6 if k == (d > 0) else 8.6))


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(art).lay(im)
        valley(art).lay(im)
        T = Tones()
        wall(T, art)
        oak(T, art)
        _STILL[art] = (im, T)
    return _STILL[art]


def scene(p, art):
    back, near = still(art)
    im = back.copy()
    car(im, art, p)
    T = near.copy()
    st = story(p)
    owl(T, art, st)
    couple(T, art, st)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_bluedusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 29)) >= 4.55
    skies = {'dusk': [(y, pk.shade('al_bluedusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
