"""stromboli-sparks: Stromboli goes up over a calm night sea, and the one watcher who had turned away to pour misses it; Italy, for 27 May 2028, on a 64x64 LED panel.

The tale: four sit in a small open boat with one lamp and look at the dark cone. The one beside the lamp turns to it to pour a cup of tea, and exactly
then the craters throw up a fountain of sparks. The other three gape, the child points. The pourer hears it, turns round, and it is over: only the last
embers bounce down the bare slope and go out at the water. Now that one stares without blinking and goes on pouring; the tea runs over the cup, over the
rail and down the planks, and two of the others watch that instead. A wet hand: so back to the lamp, tip out the cup, pour again, and up it goes.
How the loop closes: the stare causes the spill, and the spill causes the next turn away. Sparks die in the air, embers go out on the slope or at the
water's edge, the spilt tea runs off the planks into the sea, the cup is emptied before it is filled again.

The place: the island from the north. The summit is 924 m high; the craters lie on a terrace at about 750 m, below the summit and to one side, and the
Sciara del Fuoco, a bare scree slope, falls from them to the sea. An ordinary outbreak throws glowing pieces up a few minutes apart, to 100-200 m and
at times a few hundred. Boats are kept off that shore, lately by two nautical miles, so the island stands far behind these watchers. Sources: the
Italian Civil Protection Department, the Global Volcanism Program, Natural Hazards and Earth System Sciences, Scientific Data (a survey of the
island from the air), the harbour office's notice as sailing sites report it. Departures: the cone is
drawn steeper than it is, the fountain stands about 400 m high at the cone's scale, the minutes between two outbreaks are a few seconds here, and the
boat is 5 to 6 m long. No lava stream, no village lights, no name on the boat.

Comfort: every spark draws a short trail along its curve, and no pixel of the fountain goes dark between two bright moments, so each swells and
fades once in 9.6 seconds. On the face everything that moves stays below row 28.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stromboli-sparks'
FRAMES, SPEED = 48, 200
META = {"title": "Stromboli at Night", "category": "nature",
        "description": "Stromboli throws up a fountain of red sparks over a calm night sea, and embers roll down its bare slope to the water. Four watchers in a small boat with one lamp see it all, except the one who had just turned away to pour. "
                       "#stromboli #volcano #pixelart"}
# the series' text pair for evening, night and lamplight
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'it_seagreen': pk.make_ramp(['#0A2C40', '#14505C', '#2C7E7C', '#66AC98', '#ACD4B4', '#F0F6D6']),
    'it_spark': pk.make_ramp(['#1A0818', '#5E1224', '#B82A22', '#F06428', '#FFB648', '#FFF2B8']),
    'it_deepnight': pk.make_ramp(['#080E2C', '#122456', '#20407C', '#34609A', '#7C9CC0', '#F4F0E0']),
    'it_darkwater': pk.make_ramp(['#06122A', '#0C2C4C', '#16506E', '#2E7A92', '#7EB0B4', '#E0EAD8']),
    'it_scoria': pk.make_ramp(['#0A0814', '#1C1830', '#322A42', '#4E4252', '#74626A', '#AC9890']),
    'it_curls': pk.make_ramp(['#06060E', '#14101C', '#2A1C26', '#4A3030', '#7A5040', '#B88860']),
    'it_silverhair': pk.make_ramp(['#34364E', '#5A5E74', '#878B9A', '#B0B4BC', '#D2D6D8', '#F2F2EC']),
    'it_raspberry': pk.make_ramp(['#36103E', '#7A1C58', '#BC2C6C', '#E65C8E', '#F8A6BC', '#FFE6E2']),
    'it_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'it_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'it_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('it_seagreen', 'it_deepnight', 'it_darkwater', 'it_scoria', 'it_lampamber')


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# sea: the row where the sea begins; vent: the crater on its terrace; rail: the row of the boat's gunwale amidships
PLAN = {
    True: dict(sea=42, vent=(40, 17), rail=54, high=(6, 15), wide=17, sky=[(0, 1.9), (14, 2.5), (30, 3.5), (42, 4.3)], glow=(19, 21), top=0),
    False: dict(sea=49, vent=(42, 38), rail=57, high=(4, 9.6), wide=15, sky=[(0, 1.2), (12, 1.7), (25, 2.5), (37, 3.4), (49, 4.2)], glow=(17, 11), top=28),
}
# the island from the north: a steep uneven cone with its summit left of the middle, the crater terrace below it on the right shoulder, and the bare slope down to the sea
CREST = {
    True: [(-2, 36), (0, 34.4), (3, 33), (5, 30), (8, 27.6), (10.4, 26.8), (12, 23), (14, 21), (16, 16.6), (18, 14.4), (20, 10), (21.4, 8), (24, 7.6), (25.4, 9.6), (27, 10.4), (28.6, 9.4), (30, 10.4), (31.4, 13), (32.6, 13.6), (34, 16.6), (35.4, 17.6), (46, 17.8), (47, 19.4), (48.6, 23), (51, 26.2),
           (54, 30.4), (57, 34), (60, 38), (62, 40.6), (64, 42)],
    False: [(-2, 47), (0, 46), (4, 44), (8, 41), (11, 38.6), (14, 35.6), (17, 32.4), (19.6, 30.4), (21, 30), (22.6, 30.8), (24.4, 30.6), (27, 32.6), (30, 34.4), (33, 36.4), (36, 38), (38, 38.6), (46, 38.8), (48.6, 40.4), (52, 43), (56, 45.6), (60, 48), (62, 49)],
}
# the scree under the craters, and the ridges that shut it in
SCREE = {
    True: [(36.6, 18), (46.4, 18), (48.6, 23), (54, 30.8), (60, 38.4), (62, 42), (46, 42), (44.4, 38.6), (42.6, 36.4), (42, 32), (40.4, 29.6), (40, 25.4), (38.4, 23)],
    False: [(38.6, 39), (47, 39), (52, 43.2), (56, 45.8), (60, 49), (43, 49), (42, 46.6), (40.4, 45), (40, 42)],
}
# clefts in shade and ribs that catch the light of the sky, by hand
CLEFT = {
    True: [[(23, 9), (24.4, 8.6), (24, 14), (21.4, 19), (21.8, 24), (18.6, 31), (19, 36), (15, 42), (11.6, 42), (15, 34), (15.6, 28), (19, 22), (19.6, 15)], [(27, 10), (28.6, 10), (30, 16), (29.4, 21), (32.6, 27), (32, 33), (35.4, 42), (29.4, 42), (29, 34), (27.4, 28), (27.8, 19)],
           [(33.4, 15), (35.4, 17.4), (36.4, 23), (39, 28), (39.4, 34), (43, 39), (43.6, 42), (39.4, 42), (37, 35), (35.4, 28), (33.6, 22)], [(9.4, 27), (11, 25), (9.6, 31), (7, 36), (6.4, 42), (1.6, 42), (4.6, 35)]],
    False: [[(20, 31), (21.6, 30.6), (21, 35), (18, 39), (17.6, 43), (14, 49), (9, 49), (13.4, 42), (16.6, 37)], [(25, 31.6), (26.8, 32.6), (28, 37), (31, 42), (32.4, 49), (27.6, 49), (26.4, 41)], [(34, 37), (36.6, 38.4), (39, 43), (40, 46), (42, 49), (36.6, 49), (35.4, 43)]],
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def late(p):
    """Poses counted from the first sparks: the eruption begins at 21, is at its height from 29 to 0, and runs over the loop's end."""
    return (p - 21) % BEATS


def heat(p):
    """How strongly the fire lights slope, haze and sea: 0 between two eruptions, 1 at the height; it swells and sinks over many poses."""
    q = late(p)
    return float(ease(q / 8.0) * (1 - ease((q - 11) / 11.0)))


# ---- the island

def island(T, art, p):
    P = PLAN[art]
    top = np.interp(XX + .5, [a for a, _ in CREST[art]], [b for _, b in CREST[art]])
    on = (YY + .5 >= top) & (YY < P['sea'])
    d = YY + .5 - top
    u = P['sea'] - P['vent'][1]
    dark = np.zeros((N, N), bool)
    for pts in CLEFT[art]:
        dark |= poly(pts)
    crag = vn((XX + .3 * YY) / 2.6, YY / 2.0, 1.0, 41) - .5
    broad = vn(XX / 6.0, YY / 7.0, 1.0, 43) - .5
    h = 3.1 + 1.0 * broad + 1.7 * crag
    h = np.where(~dark & shifted(dark, 1, 0), h + 1.0, h)                       # the rib beside each cleft
    h = np.where(dark, 1.5 + .9 * crag, h)
    h = np.where(d < 1.1, h + .9, h)
    T.put(on, 'it_scoria', whole(h, 4))
    s = poly(SCREE[art]) & on
    streak = vn((XX - .62 * (YY - P['vent'][1])) / 1.5, YY / 9.0, 1.0, 47) - .5
    T.put(s, 'it_scoria', whole(4.7 + 1.7 * streak - .8 * (YY - P['vent'][1]) / u, 4))
    lip = box(P['vent'][0] - 3, P['vent'][1], P['vent'][0] + 4, P['vent'][1] + 1) & on
    T.put(lip, 'it_scoria', 2.0)
    foot = on & (YY == P['sea'] - 1)                                           # black boulders along the water
    T.put(foot & (vn(XX / 1.7, 0 * XX, 1.0, 59) > .45), 'it_scoria', 1.0)
    return on, s


# ---- what is thrown up

ARCS = {                                                                       # every spark: launch (poses after the outbreak), sideways reach at the vent's own height, height; small ones first, then wide and high ones round them
    True: [(0, 5, 3), (.7, -5, 4.6), (1.3, 9, 5.5), (2, -2, 8), (2.6, 13, 8), (3.2, -13, 8.5), (4, 6, 10.5), (4.6, -8, 11.5), (5.4, 19, 11), (6, -20, 11.5), (6.6, 1.5, 14.6), (7.3, 12, 14), (7.8, -15, 14.4), (8.4, 25, 12.6), (8.8, -4.5, 16), (9.3, 7, 15.6), (9.9, 18, 14.6), (10.8, -10, 9), (11.6, 9, 8), (12.2, -3, 5)],
    False: [(0, 5, 2.4), (.8, -6, 3.4), (1.5, 9, 4), (2.4, -1.5, 6), (3, 14, 5.6), (3.8, -14, 6), (4.6, 6, 7.4), (5.4, -8, 7.8), (6.2, 20, 7.6), (6.8, -21, 7.6), (7.4, 1.5, 9.8), (8, 12, 9), (8.6, -14, 9.2), (9.2, 25, 8.4), (10, 7, 6.4), (11, -5, 5.4), (12, 2, 3.4)],
}


def ground(art, x):
    return float(np.interp(x, [a for a, _ in CREST[art]], [b for _, b in CREST[art]]))


ROLL = {                                                                       # embers on the scree: start (x, row), end column at the sea, first pose after the outbreak, poses it takes
    True: [(42, 20, 49, 4.5, 12), (46, 21, 58, 7, 11), (40, 21, 46, 9, 13), (44, 20, 54, 11, 13), (47, 22, 61, 13.5, 11), (42, 21, 50, 15, 13), (45, 22, 56, 17.5, 12)],
    False: [(47, 40, 52, 5, 8), (50, 41, 59, 9, 8), (46, 40, 51, 13, 9), (49, 41, 56, 18, 9)],
}


def rolls(art):
    """The way of each ember down the scree, as a function of time: it bounces in ever smaller hops and gathers speed."""
    P = PLAN[art]
    for x0, y0, x1, t0, n in ROLL[art]:
        def at(t, x0=x0, y0=y0, x1=x1, t0=t0, n=n):
            q = (t - t0) / n
            if not 0 <= q <= 1:
                return None
            s = .75 * q + .25 * q * q
            hop = abs(np.sin(np.pi * (.4 + 4.6 * q))) * (2.8 - 1.8 * q) * (1 if art else .7)
            return x0 + (x1 - x0) * s + .3 * hop, y0 + (P['sea'] - .6 - y0) * s - hop
        yield at


_FIRE = {}


def fire(art):
    """Brightness (0-1) of every pixel of the fire at each pose. Each spark draws a short trail along its curve that cools behind it.
    No pixel of the fountain may lie dark between two bright moments of one eruption: it swells once and fades once a loop."""
    if art in _FIRE:
        return _FIRE[art]
    P = PLAN[art]
    vx, vy = P['vent']
    V, R = np.zeros((BEATS, N, N)), np.zeros((BEATS, N, N))

    def mark(V, q, x, y, v):
        i, j = int(np.floor(x)), int(np.floor(y))
        if 0 <= i < N and 0 <= j < N and 0 <= q < BEATS:
            V[q, j, i] = max(V[q, j, i], v)
    trail = 3.6
    for t0, way, h in ARCS[art]:
        up = 1.5 + .62 * np.sqrt(h) * (1 if art else 1.15)                     # poses to the top of its curve
        for q in range(BEATS):
            for a in np.arange(0, trail, .06):
                t = q - t0 - a
                if t < 0:
                    continue
                s = t / up
                x, y = vx + .5 + way * s / 2, vy + .4 - h * (1 - (s - 1) ** 2)
                if s > 1.78 or s > 1 and y > ground(art, x) + 1.2:
                    continue
                if y < P['top'] and 10 <= x < 55:
                    continue
                cool = (.94 - .14 * min(s, 1) - .72 * max(0, s - 1)) * min(1, .55 + .08 * t0)
                mark(V, q, x, y, cool * (1 - a / trail) ** 1.1)
    for at in rolls(art):
        for q in range(BEATS):
            for a in np.arange(0, 1.1, .05):
                w = at(q - a)
                if w is not None:
                    mark(R, q, w[0], w[1], (.62 - .16 * (w[1] - vy) / (P['sea'] - vy)) * (1 - a / 1.25))
    V = np.minimum(np.maximum.accumulate(V, 0), np.maximum.accumulate(V[::-1], 0)[::-1])
    back = np.stack([R[max(0, q - 2):q + 1].max(0) for q in range(BEATS)])       # an ember only needs the short gaps closed, so that it stays a dot and draws no stream
    ahead = np.stack([R[q:q + 3].max(0) for q in range(BEATS)])
    V = np.maximum(V, np.minimum(back, ahead))
    _FIRE[art] = V
    return V


def lay_fire(im, art, p):
    v = fire(art)[late(p)]
    c = colours('it_spark', whole(1.8 + 8.0 * v, 4))
    a = np.clip(v * 2.6, 0, 1)[..., None]
    im[:] = im * (1 - a) + c * a
    x, y = PLAN[art]['vent']                                                   # the craters always glow a little
    for dx, s in ((-2, 2.6), (-1, 3.6), (0, 4.4), (1, 4.0), (2, 3.0), (3, 2.2)):
        k = colours('it_spark', np.array(s + 3.0 * heat(p)))
        im[y, x + dx] = k if v[y, x + dx] < .4 else im[y, x + dx]


def glow(im, art, p, on):
    """Red light in the thin haze over the craters, on the slope and on the water."""
    P = PLAN[art]
    x, y = P['vent']
    rx, ry = P['glow']
    r = np.hypot((XX - x) / rx, (YY - y + 5) / ry)
    a = np.clip(1 - r, 0, 1) ** 1.3 * (.14 + .50 * heat(p))
    if not art:
        a = a * np.clip((YY - 27) / 5.0, 0, 1)
    a = np.where(on, a * .8, a)
    a[YY >= P['sea']] = 0
    a = np.round(a * 24)[..., None] / 24
    im[:] = im * (1 - a) + np.array([176, 44, 52.0]) * a


# ---- the sea

def sea(im, art, p):
    P = PLAN[art]
    d = np.clip((YY - P['sea']) / (63.0 - P['sea']), 0, 1)
    long = vn(XX / (5 + 7 * d), YY / 1.0, 1.0, 19)
    s = 3.5 - 1.3 * d + 1.0 * (long - .5) + .25 * np.sin(2 * np.pi * (p / BEATS + 2 * vn(XX / 9.0, YY, 1.0, 23)))
    on = YY >= P['sea']
    im[on] = colours('it_darkwater', whole(s, 4))[on]
    x = P['vent'][0] + 9                                                       # the fire's broken path on the water
    w = np.hypot((XX - x) / (13 - 4 * d), 0)
    dash = vn(XX / 3.2, YY * 1.0, 1.0, 29) + .25 * np.sin(2 * np.pi * (p / BEATS * 2 + YY * .37))
    a = np.clip(1 - w, 0, 1) * (1 - d) * (.10 + .75 * heat(p)) * np.clip((dash - .42) * 5, 0, 1)
    a = np.round(np.where(on, a, 0) * 16)[..., None] / 16
    im[:] = im * (1 - a) + np.array([206, 62, 50.0]) * a
    b = np.clip(1 - np.abs(XX - 30) / 11.0, 0, 1) * (YY >= P['rail'] + 6) * np.clip((vn(XX / 3.0, YY * 1.0, 1.0, 31) - .4) * 4, 0, 1) * .5
    im[:] = im * (1 - b[..., None]) + np.array([226, 160, 84.0]) * b[..., None]


STARS = {True: [(4, 4, 7), (9, 13, 5), (13, 3, 6), (2, 20, 5), (31, 4, 5), (60, 5, 7), (62, 17, 5), (57, 13, 5), (17, 8, 4.6)], False: [(3, 6, 7), (7, 17, 5), (2, 29, 6), (58, 9, 6), (62, 20, 7), (60, 31, 5), (5, 38, 4.6)]}


# ---- the boat and its four

def thick(a, b, ra, rb):
    """The pixels along a line from a to b, ra wide at a and rb at b (half widths)."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    t = np.clip(((XX - a[0]) * d[0] + (YY - a[1]) * d[1]) / max(1e-6, float(d @ d)), 0, 1)
    return np.hypot(XX - a[0] - t * d[0], YY - a[1] - t * d[1]) <= ra + (rb - ra) * t


def hull(T, art, p):
    """A small open wooden boat, side on: the bow at the right, a pale strake under the rail, no name."""
    y = PLAN[art]['rail']
    sheer = y - np.round(np.clip((XX - 44) / 18.0, 0, 1) ** 1.6 * 4 + np.clip((8 - XX) / 8.0, 0, 1) ** 1.5 * 1.2)
    low = np.where(XX < 5, y + 2 + 2 * (XX - 1), y + 7 - np.clip((XX - 50) / 12.0, 0, 1) ** 1.4 * 9)
    lit = np.exp(-((XX - 32) / 12.0) ** 2)
    on = (XX >= 1) & (XX <= 62) & (YY >= sheer) & (YY <= low) & (YY < y + 7)
    T.put(on, 'it_seagreen', whole(3.0 - .32 * (YY - y), 2))
    T.put(on & (YY == sheer + 1), 'it_cloth_white', whole(1.3 + 2.0 * lit, 2))
    T.put(on & (YY == sheer), 'it_honeywood', whole(1.8 + 4.4 * lit, 2))
    T.put((YY == y + 7) & (XX > 3) & (XX < 53), 'it_darkwater', .4)
    foot = (YY == y + 6) & on
    T.put(foot, 'it_seagreen', .8)


LAMP = ['.kk.', 'k..k', 'kkkk', 'YYYy', 'YWYy', 'YYYy', 'kkkk']


def lamp(T, art, p):
    T.sprite(LAMP, 28, PLAN[art]['rail'] - 1, dict(k=('it_steel', 1.6), Y=('it_lamp', 8.0), y=('it_lamp', 6.4), W=('it_lamp', 9.8)))


# heads: h hair, H hair in the lamp's light, S skin, L skin in the light, s neck, E ear, e eye, m mouth; in profile they look to the right
HEAD = {'level': ['..hhhh..', '.hhhhhH.', 'hhhhhhH.', 'hhhhhLL.', 'hhhSLeL.', 'hhESSLLL', '.hSSSLm.', '..SSSL..', '..sSs...'],
        'up': ['..hhh...', '.hhhhhH.', 'hhhhhLL.', 'hhhhSeL.', 'hhESSLLL', 'hhSSSLm.', '.hSSSL..', '..sSs...', '..sSs...'],
        'gasp': ['..hhh...', '.hhhhhH.', 'hhhhhLL.', 'hhhhSeL.', 'hhESSLLL', 'hhSSSmm.', '.hSSSL..', '..sSs...', '..sSs...'],
        'down': ['........', '..hhhh..', '.hhhhhH.', 'hhhhhhH.', 'hhhhhLL.', 'hhESLeL.', 'hhSSSLLL', '.SSSSLm.', '..SSSL..'],
        'back': ['..hhhh..', '.hhhhhH.', 'hhhhhhHH', 'hhhhhhHH', 'hhhhhhHH', '.EhhhhE.', '..hhhH..', '..ssSs..', '..ssSs..'],
        'far': ['..hhhh..', '.hhhhhH.', 'hhhhhhHH', 'hhhhhhHL', 'hhhhhHLL', 'hhhhhELL', '.hhhhSL.', '..ssSs..', '..ssSs..']}


def cast(name):
    """The inks of one of the four: hair, skin, clothes (shade and light)."""
    hair, dark, light, skin, cloth, c0, c1 = PEOPLE[name]
    return dict(h=(hair, dark), H=(hair, light), L=('it_skin', skin + 1.0), S=('it_skin', skin), s=('it_skin', skin - 1.2), E=('it_skin', skin + .4), e=('it_curls', 0), m=('it_skin', max(1.4, skin - 2.4)),
                c=(cloth, c0), C=(cloth, c1), d=(cloth, max(0, c0 - 1.4)))


PEOPLE = {'elder': ('it_silverhair', 5.0, 7.6, 7.0, 'it_paint_blue', 2.2, 4.0),
          'plait': ('it_hair', 4.4, 6.4, 6.4, 'it_cloth_plum', 4.0, 6.0),
          'child': ('it_curls', 2.0, 5.4, 4.6, 'it_cloth_yellow', 3.2, 5.4),
          'pourer': ('it_curls', 1.4, 5.0, 4.2, 'it_seagreen', 5.6, 7.4)}
TORSO = {'wide': ['.ccccCC.', 'cccccCCC', 'cccccCCCC', 'dccccCCCC', 'dcccccCCC', 'dcccccCCC'],
         'small': ['.ccCC.', 'cccCCC', 'cccCCC', 'dccCCC', 'dccCCC']}


def sleeve(T, a, b, c, cloth, step, skin, wide=1.15):
    """An arm from shoulder a over elbow b to the wrist c, with a cuff and a hand."""
    on = thick(a, b, wide, wide) | thick(b, c, wide, wide * .85)
    T.put(on, cloth, step)
    T.put(on & ~shifted(on, 0, -1), cloth, step - 1.6)
    d = (np.array(c, float) - b) / max(1e-6, np.hypot(*(np.array(c, float) - b)))
    q = np.array(c, float) + 1.3 * d
    T.put(thick(q - .2 * d, q + .5 * d, .95, .9), 'it_skin', skin + .8)


def crew(T, art, p):
    """The three on the left of the lamp. Between two eruptions they look away from us; at the height one points, one gapes and the child gets to its feet."""
    y = PLAN[art]['rail'] - 1
    e, a, c = cast('elder'), cast('plait'), cast('child')
    k = at_pose(ELDER, p)
    T.sprite(TORSO['wide'], 3, y, e)
    T.put(box(5, y - 6, 9, y - 6), 'it_cloth_white', 4.6)
    on = T.sprite(HEAD[k], 3, y - 6, e)
    T.lift(on & T.isa('it_silverhair') & (vn(XX * 1.0, YY / 3.0, 1.0, 71) > .56), -1.2)
    k = at_pose(PLAIT, p)
    T.sprite(TORSO['wide'], 12, y, a)
    on = T.sprite(HEAD[k], 12, y - 6, a)
    T.lift(on & T.isa('it_hair') & (vn(XX * 1.0, YY / 3.0, 1.0, 73) > .6), -.9)
    x = 15 if k == 'back' else 13
    for j in range(7):                                                         # the plait down her back
        T.dot(x + (j % 2), y - 7 + j, 'it_hair', 5.6)
        T.dot(x + 1 - (j % 2), y - 7 + j, 'it_hair', 3.4)
    k, up = at_pose(CHILD, p)
    T.sprite(TORSO['small'], 21, y - up, c)
    T.put(box(21, y - up, 26, y) & (T.step < 0), 'it_denim', 3.0)
    T.put(box(23, y - 4 - up, 23, y - 1 - up), 'it_paint_blue', 4.6)
    T.sprite(KID[k], 20, y - 5 - up, c)
    if at_pose(POINT, p):
        sleeve(T, (26.8, y - 3 - up), (28.7, y - 7 - up), (28.9, y - 12 - up), 'it_cloth_yellow', 5.4, 4.2, .8)


KID = {'back': ['..hhh..', '.hhhhH.', 'hhhhhHH', 'hhhhhHH', '.EhhhE.', '..hhH..', '..sSs..'],
       'gasp': ['..hhh..', '.hhhhH.', 'hhhhLL.', 'hhhSeL.', 'hESSLLL', '.hSSmm.', '..sSs..'],
       'far': ['..hhh..', '.hhhhH.', 'hhhhhHL', 'hhhhHLL', 'hhhhELL', '.hhhSL.', '..sSs..']}
KETTLE = ['...kk..', '..Rff..', '.rRff..', '.rRRfr.', 'hrrRrrr', 'hrrrr.r', '.hrr...']     # it pours: spout down over the cup, the handle at the back; drawn as it is held to the right
STOOD = ['...kk...', '.hrRfr..', 'h.rRff.r', 'hrrRffrr', '.hrRffr.', '..rrrr..']              # set down by the bow
TIPPED = ['.cc.', 'ccCu', 'cCCu', '..Cu']
MUG = ['uuuu', 'cccC', 'cccC', '.cC.']

ENAMEL = dict(r=('it_raspberry', 4.0), R=('it_raspberry', 5.0), f=('it_raspberry', 6.4), k=('it_raspberry', 2.6), h=('it_cloth_white', 5.4))


def pourer(T, art, p):
    """The one at the right of the lamp, who pours, misses it, and then stares."""
    y = PLAN[art]['rail'] - 1
    k = at_pose(POUR, p)
    left = k in ('pour', 'start', 'tip', 'shake')
    x = 40
    i = cast('pourer')
    T.sprite(TORSO['wide'], x, y, i, True)
    head = {'half': 'back', 'stare': 'up', 'spill': 'up', 'start': 'gasp', 'pour': 'level', 'tip': 'down', 'shake': 'down', 'wet': 'down'}[k]
    if not left:                                                               # the lamp is behind this head
        i = dict(i, H=i['h'], L=('it_skin', 4.8), S=('it_skin', 4.6), E=('it_skin', 5.6))
    T.sprite(HEAD[head], x, y - 6, i, left)
    if not left:
        hair = T.isa('it_curls') & (YY < y - 5) & (XX >= x) & (XX < x + 8)
        T.lift(hair & ~shifted(hair, 1, 0) & (XX < x + 3), 3.4)
    if 18 <= p < 25:                                                           # between two cups the kettle stands by the bow
        T.sprite(STOOD, x + 14, y - 2, ENAMEL)
    if k == 'half':
        return
    at = (lambda c, w: x + 7 - c - w + 1 if left else x + c)                    # the column of a thing w wide that starts c columns from his back
    full = k not in ('tip', 'shake')
    ink = dict(c=('it_cloth_white', 8.0), C=('it_cloth_white', 6.0), u=('it_lampamber', 4.6) if full else ('it_hair', 2.0))
    s0 = x + (1.5 if left else 6)
    pours = k in ('pour', 'start', 'stare', 'spill')
    if pours:
        T.sprite(KETTLE, at(8, 7), y - 6, ENAMEL, left)
        for r in range(4, 7):                                                  # the tea, from the spout into the cup
            T.dot(at(14, 1), y - r, 'it_lampamber', 7.2)
        sleeve(T, (s0, y - 4), (at(7, 1), y - 4.4), (at(8, 1), y - 5.6), 'it_seagreen', 4.6, 4.0, 1.0)
        for r in (7, 8):                                                       # the hand on the handle
            T.dot(at(8, 1), y - r, 'it_skin', 4.0 + (r - 7))
    c = 11 if pours else 9
    T.sprite(TIPPED if k == 'tip' else MUG, at(c, 4), y, ink, left)
    sleeve(T, (s0, y - 3), (at(c - 2, 1), y - .4), (at(c - 1, 1), y - .6), 'it_seagreen', 6.4, 4.2)
    if k == 'tip':                                                             # the rest goes over the side
        for r in range(3):
            T.dot(at(13, 1), y - 1 + r, 'it_lampamber', 6.6 - .5 * r)


def spill(T, art, p):
    """Tea over the rim of the cup, down its side, over the rail and down the planks; it runs off again while he turns away."""
    y = PLAN[art]['rail'] - 1
    n = p - 11
    for t, x, r in ((1, 51, 3), (1, 54, 3), (2, 54, 2), (2, 51, 2), (3, 54, 1), (3, 51, 1), (4, 51, 0), (4, 52, 0), (5, 52, -1), (6, 52, -2), (7, 52, -3), (8, 52, -4), (9, 52, -5)):
        if t <= n and p < 18 or r < 1 and t <= n and p < 20 + max(0, -r):
            T.dot(x, y - r, 'it_lampamber', 6.8 if r > 0 else 5.6 + .4 * min(0, r))


ELDER = {0: 'gasp', 5: 'up', 8: 'back', 26: 'gasp'}
PLAIT = {0: 'gasp', 4: 'back', 15: 'level', 20: 'back', 25: 'gasp'}
POINT = {0: True, 3: False, 28: True}
CHILD = {0: ('gasp', 1), 4: ('gasp', 0), 7: ('back', 0), 16: ('far', 0), 20: ('back', 0), 24: ('gasp', 0), 29: ('gasp', 1)}
POUR = {0: 'pour', 3: 'start', 5: 'half', 6: 'stare', 18: 'wet', 20: 'half', 21: 'tip', 23: 'shake', 25: 'pour'}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    im[:] = colours('it_deepnight', whole(sky_steps(P['sky'], YY), 4))
    for x, y, s in STARS[art]:
        im[y, x] = colours('it_deepnight', np.array(s))
    T = Tones()
    on, scree = island(T, art, p)
    T.lay(im)
    glow(im, art, p, on)
    sea(im, art, p)
    bare = im.copy()
    lay_fire(im, art, p)
    if at_pose(POUR, p) == 'stare':                                            # no ember right over the lid: it would look like a flame on it
        y = P['rail'] - 1
        near = box(50, y - 15, 53, y - 13)
        im[near] = bare[near]
    B = Tones()
    crew(B, art, p)
    pourer(B, art, p)
    hull(B, art, p)
    spill(B, art, p)
    lamp(B, art, p)
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sparks over the sea')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('it_deepnight', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
