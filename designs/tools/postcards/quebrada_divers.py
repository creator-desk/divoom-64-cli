"""quebrada-divers: a diver leaves the high cliff at La Quebrada, Acapulco, at dusk with arms spread, the swell fills the narrow cleft just in time, and the one still waiting on the ledge takes the bows; for 15 March 2029, on a 64x64 LED panel.

The picture. Dusk over the open Pacific, deep blue above and tangerine at the horizon. On the left a high dark cliff with a flat ledge; on the right a lower wall with three terraces, seven people on them, each with one small light, and two lamps that burn all evening. Between them a narrow cleft; rocks close it at the back but for one gap, through which the sea comes in.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The first diver, in turquoise trunks, is in the air, arms spread in a V, while the swell rises below; the body tips over, the arms close, and the hands go in first, with the water at its highest. The water sinks again, and the head comes up. The crowd's lights go up one after another, and the second diver, in yellow trunks and perfectly dry, raises both arms and bows to them, three times. Meanwhile the first one swims to the rock and climbs it hand over hand. When a head comes up over the ledge beside the third bow, the second one straightens and raises an open hand toward the one who jumped, and the lights go up again.

How the loop closes. The first diver stands at the edge again, looks down at the empty cleft, raises both arms, crouches and pushes off as the swell comes in: that is the pose before the first frame. Nobody leaves the picture except under water, for two poses.

The face. Clock and date stand on plain dusk sky with the light text pair. The upper ledge is only as wide as the strip left of the clock, so the first diver stands, stretches and crouches at x 0-9; the push-off is a flat leap that crosses x 10 below row 28. The second diver waits on a lower ledge of the same cliff, and the way back up runs behind that one. The tale is the same in both versions.

Facts, each from a page that was read. Guinness World Records on the highest regularly performed head-first dives: 35 m; the rocks at the foot stand 6.4 m out from the take-off, so a diver has to leap 8.22 m out; the water is 3.65 m deep. The magazine Mexico Desconocido: 35 m, divers who go in on the crest of the wave, and who climb to the top along the cliff; its travel pages: cliffs of 45 m, dives from 35 m, shows by day and in the evening. The newspaper El Comercio: about three seconds in the air, a channel about 4 m deep, and a wait for the wave. Wikipedia: divers go from 30 or 41 m, the channel is 12.8 to 14.6 m wide and 4.8 to 5.8 m deep with the waves; its article rests on one source. The pages disagree on the channel's depth, and the 7 m often given for its width was found on none of the pages read.

Sizes. A diver is 13 rows, 7.6 px to the metre. At that scale a fall of 35 m would be 268 rows; from the ledge to the high water it is 35 rows in the art, one to the metre, and 24 on the face. The cleft is 18 to 21 px wide at the water in the art, about 2.5 m by the divers and 20 m by the cliff. The swell is 6 rows in the art and 5 on the face. So divers, cliff and cleft are not to one scale: the divers are drawn seven to eight times too large for the cliff, so that arms and bows can be read. The crowd, across the cleft, is drawn at about two thirds of the divers.

Where it departs from them. The flight takes about two seconds. The image of the Virgin on the cliff top is left out, and so are the torches of the night dives. The terraces are invented and stand closer than the real lookouts. The rocks at the back and the gap in them are a means to show the two levels of the water.

New here: the ramps `mx_pacificdusk`, `mx_cleftrock`, `mx_cleftwater`; the helpers `diver` (one jointed body with fixed bones for every pose), `line`, `flight`, `cliff` with `EDGE` and `CRAGS`, `sill`, `terraces`, `crowd`, `level`, `water`, `swimmer`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'quebrada-divers'
FRAMES, SPEED = 48, 200
META = {"title": "The Cliff Divers", "category": "creative",
        "description": "Dusk at La Quebrada in Acapulco. A diver leaps from a high dark cliff with arms spread and folds together above the narrow cleft just as the swell fills it. The crowd's lights go up on the terraces, and the second diver, still dry, takes the bows. Then the first one climbs back up. "
                       "#acapulco #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_pacificdusk': pk.make_ramp(['#0E1C46', '#1C4470', '#4C7A90', '#C09C88', '#F2A262', '#FFDE9C']),
    'mx_cleftrock': pk.make_ramp(['#181630', '#2C2644', '#4A3E58', '#7E5C64', '#C48A70', '#F6C898']),
    'mx_cleftwater': pk.make_ramp(['#081A30', '#0E3A4E', '#1E6672', '#4E9A98', '#A4CEC2', '#F4F6E6']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mx_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('mx_pacificdusk', 'mx_cleftwater',)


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

# sky: steps by row; sea: the horizon's row; sill: the rocks at the back of the cleft; high, low: rows of the water's far edge when the swell is in and when it is out;
# one, two: hips and feet rows where the first and the second diver stand; walls: the parapet rows of the three terraces
PLAN = {
    True: dict(sky=[(0, 1.2), (10, 2.4), (20, 4.2), (28, 6.4), (37, 8.6)], sea=37, sill=45, high=50, low=56, one=(15, 15), two=(6, 15), walls=(28, 39, 51)),
    False: dict(sky=[(0, .6), (12, 1.2), (25, 2.3), (32, 4.6), (41, 8.4)], sea=41, sill=49, high=54, low=59, one=(4, 30), two=(13, 49), walls=(35, 45, 55)),
}


def at_pose(table, p):
    """The last entry of a {pose: value} table at or before pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, for what tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 bends it below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def line(T, a, b, name, step):
    """A line one pixel wide without corners doubled."""
    n = max(1, int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))))
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, name, step)


# ---- the rocks
# the outline of the high cliff on the left, from the top down: (column of its edge, row)
EDGE = {
    True: [(5, 0), (5, 6), (4, 10), (4, 15), (17.6, 15.5), (17.6, 18), (16, 21), (17.5, 26), (16.5, 31), (19, 35), (18.6, 40), (22, 45), (22.6, 50), (26, 55), (27, 63)],
    False: [(3, 0), (2.4, 8), (1.6, 14), (1.0, 24), (1.0, 30), (9.6, 30.5), (9.6, 33), (8, 36), (9.4, 41), (8.6, 48.8), (17.6, 49.5), (17.6, 51), (21, 55), (23, 63)],
}
# crags: darker clefts and lighter faces, as polygons in the cliff's own rows
CRAGS = {
    True: dict(dark=[[(0, 20), (5, 24), (3, 36), (6, 48), (0, 52)], [(9, 17), (12, 17), (10, 27), (12, 38), (9, 46), (8, 33)], [(13, 44), (16, 41), (17, 52), (21, 60), (14, 63), (12, 54)]],
               lit=[[(13, 17), (17, 17), (15, 22), (16, 29), (13, 34), (12, 26)], [(4, 26), (8, 28), (7, 38), (9, 47), (5, 45)], [(15, 33), (18, 36), (18, 41), (21, 47), (17, 47), (14, 39)], [(1, 54), (6, 50), (9, 55), (8, 63), (2, 63)], [(18, 50), (22, 52), (25, 58), (25, 63), (20, 63)]]),
    False: dict(dark=[[(0, 34), (3, 36), (2, 46), (4, 56), (0, 60)], [(9, 51), (12, 51), (11, 57), (14, 63), (8, 63)]],
                lit=[[(4, 32), (9, 32), (7, 37), (8, 43), (5, 46), (3, 39)], [(13, 51), (17, 51), (18, 54), (20, 58), (17, 59), (13, 55)], [(4, 50), (8, 48), (8, 57), (5, 60)]]),
}


def cliff(T, art):
    """The high cliff: big crags in flat tones with a lit edge on the side of the sea, a rim where it stands against the evening, and the flat ledge."""
    E = EDGE[art]
    on = poly([(-1, -1)] + E + [(E[-1][0], 65), (-1, 65)])
    v = 2.1 + 1.1 * (vn(XX + YY / 5.0, YY / 1.7, 4.0, 31) - .5)
    for k, by in (('dark', -.9), ('lit', 1.0)):
        for q in CRAGS[art][k]:
            m = poly(q)
            v = v + by * m
            v = v + (.9 if by > 0 else 0) * (m & ~shifted(m, -1, 0))            # the edge that turns to the sea
    v = v - .4 * np.clip((YY - 48) / 14, 0, 1)
    T.put(on, 'mx_cleftrock', whole(np.clip(v, .9, 4.4), 2))
    for i, by in ((0, 0.0), (1, 1.3)):                                          # the last light wraps round the edge, uneven
        rim = on & ~shifted(on, -1 - i, 0) & (vn(XX / 2.0, YY / 2.6, 1.0, 33 + i) > .25 * i + .1)
        T.put(rim & (YY > 1) & (YY < PLAN[art]['low'] + 2), 'mx_cleftrock', np.where(YY < PLAN[art]['sea'] + 5, 5.4, 4.2) - by)
    top = on & ~shifted(on, 0, 1) & (YY > 1)
    T.put(top, 'mx_cleftrock', 6.4)
    return on


GAP = {True: (36.0, 3.4), False: (35.0, 3.4)}                                  # where the sea comes in between the rocks at the back: middle and half width


def sill(T, art):
    """The low rocks at the back of the cleft, wet and dark, with the gap through which the swell comes."""
    P = PLAN[art]
    m, w = GAP[art]
    top = np.round(P['sill'] + 2.6 * (vn(XX / 3.2, 0 * XX, 1.0, 41) - .5) + (P['high'] + 2 - P['sill']) * np.clip((w + 1.5 - np.abs(XX - m)) / 2.5, 0, 1))
    on = YY >= top
    T.put(on, 'mx_cleftrock', whole(1.9 - .06 * (YY - top) + 1.2 * (vn(XX / 2.4, YY / 1.6, 1.0, 42) - .5), 2))
    T.put(on & (YY == top), 'mx_cleftrock', 4.4)


# left end of each terrace's parapet
REACH = {True: (50, 46, 47), False: (51, 47, 48)}


def terraces(T, art):
    """The lower wall across the cleft: rock with three terraces, each a parapet with a lit edge, stepping down toward the water."""
    P = PLAN[art]
    a0, t0 = REACH[art][0], P['walls'][0]
    body = poly([(a0 + 1, t0 - .5), (65, t0 - 2.5), (65, 65), (43, 65), (44, 57), (44, P['walls'][2] + 1), (45.5, t0 + 13), (a0 - 2, t0 + 8)])
    v = 1.9 + 1.2 * (vn(XX + YY / 4.0, YY / 1.5, 3.4, 51) - .5)
    for x, y, r in LAMPS[art]:                                                 # a lamp on the wall that burns all evening
        v = v + 2.4 * np.clip(1 - np.hypot(XX - x, (YY - y) * .8) / r, 0, 1)
    T.put(body, 'mx_cleftrock', whole(v, 2))
    rim = body & ~shifted(body, 1, 0)
    T.put(rim & (vn(XX, YY / 2.0, 1.0, 52) > .2), 'mx_cleftrock', 4.0)
    for k, (t, a) in enumerate(zip(P['walls'], REACH[art])):
        up = np.round(t - (XX - a) * .10)                                      # every parapet climbs a little toward us
        T.put((XX >= a) & (YY >= up) & (YY < up + 2), 'mx_haywood', 2.6)
        T.put((XX >= a) & (YY == up), 'mx_haywood', 5.0)
        T.put((XX == a) & (YY > up) & (YY < up + 3), 'mx_haywood', 4.0)
    for x, y, r in LAMPS[art]:
        T.dot(x, y, 'mx_lamp', 7.6)


LAMPS = {True: [(62, 44, 5.0), (55, 55, 6.0)], False: [(62, 48, 5.0), (55, 59, 6.0)]}


def parapet(art, k, x):
    return int(round(PLAN[art]['walls'][k] - (x - REACH[art][k]) * .10))


# ---- the crowd: terrace, column of the head, hair, skin, ramp and step of the shirt, turn in the wave
CROWD = [(0, 54, .4, 4.0, ('mx_wallpink', 2.6), 2), (0, 60, 2.6, 5.4, ('mx_cloth_teal', 2.8), 3), (1, 50, 4.0, 5.0, ('mx_paint_yellow', 2.8), 1), (1, 56, .4, 3.6, ('mx_wallblue', 2.4), 2), (1, 62, .8, 4.6, ('mx_cloth_white', 2.2), 3),
         (2, 52, .4, 4.6, ('mx_jacaranda', 2.8), 0), (2, 59, 6.8, 5.4, ('mx_wallpink', 3.0), 1)]
WAVES = ((10, 17), (24, 28))                                                  # first and last pose of the two waves, for the first in turn


def crowd(T, art, p):
    glow = []
    for k, x, hair, skin, shirt, turn in CROWD:
        r = parapet(art, k, x)
        up = any(a + turn <= p <= b + turn for a, b in WAVES)
        T.sprite(['.hh', 'shh', 'ss.'], x - 1, r - 3, dict(h=('mx_hair', hair), s=('mx_skin', skin)))
        T.sprite(['.ccc', 'cccc'], x - 1, r - 1, dict(c=shirt))
        a = (x - 1, r - 2)
        b = (x - 2, r - 6) if up else (x - 4, r - 2)
        e = elbow(a, b, 2.1, -1)                                               # each half of an arm 2.1 px, up or down
        for q, w in ((a, e), (e, b)):
            line(T, q, w, shirt[0], shirt[1] + 1.6)
        T.dot(*b, 'mx_skin', skin + .6)
        glow.append((b[0], b[1] - 1))
    for x, y in glow:
        d = np.hypot(XX - x, YY - y)
        T.lift((d > .5) & (d < 1.6) & T.isa('mx_cleftrock'), 1.6)
        T.dot(x, y, 'mx_lamp', 9.0)


# ---- the two divers. One body for both, all lengths fixed, in pixels: hip to shoulder, shoulder to the middle of the head, hip to knee, knee to foot, and each half of an arm
TORSO, NECK, THIGH, SHIN, BONE = 4.0, 2.3, 2.8, 2.8, 2.7
ARMS = {}                                                                     # the length of every arm drawn, for the report
ONE = dict(who='one', skin=4.6, hair=.4, trunks=('mx_cloth_teal', 6.4))
TWO = dict(who='two', skin=4.0, hair=.2, trunks=('mx_marigold', 6.0))


# the head in side view, looking right: upright, and leaning forward by an eighth of a turn; the other ways are these two turned by quarters. NAPE: from behind
HEAD = ['hhh', 'hhs', 'hss', '.ss']
LEAN = ['.hh.', 'hhhs', 'hhss', '.ss.']
NAPE = ['hhh', 'hhh', 'hhh', '.s.']


def way(deg):
    """Direction of an angle: 0 up, 90 right, 180 down."""
    a = np.radians(deg)
    return np.array([np.sin(a), -np.cos(a)])


def diver(T, who, hip, torso, legs, arms, head=None, face=1, only=None):
    """legs: (thigh, shin) angles, far leg first; arms: ((hand's direction, how far out 0-1, side of the elbow), far one first); face: 1 looks right, -1 left, 0 seen from behind."""
    B = Tones()
    s = who['skin']
    hip = np.array(hip, float)
    u = way(torso)
    sh = hip + TORSO * u
    hd = sh + NECK * way(torso if head is None else head)

    def limb(i):
        d, out, side = arms[i]
        c = sh + 2 * BONE * out * way(d)
        e = np.array(elbow(sh, c, BONE, side))
        ARMS.setdefault(who['who'], set()).add(round(float(np.hypot(*(e - sh)) + np.hypot(*(c - e))), 1))
        for a, b in ((sh, e), (e, c)):
            line(B, a, b, 'mx_skin', s - 1.0 if i == 0 else s + .5)
        B.dot(*c, 'mx_skin', s + 1.2 if i else s)

    limb(0)
    for i, (a, b) in enumerate(legs):
        k = hip + THIGH * way(a)
        f = k + SHIN * way(b)
        B.put(along(hip, k, .8, .7) | along(k, f, .7, .5), 'mx_skin', s - .9 if i == 0 else s)
    B.put(along(hip + .8 * u, sh - .3 * u, 1.15, 1.2), 'mx_skin', s)
    out = (XX - hip[0]) * u[0] + (YY - hip[1]) * u[1]
    B.put((np.abs((XX - hip[0]) * u[1] - (YY - hip[1]) * u[0]) < 1.15) & (out > -1.5) & (out < 1.1), *who['trunks'])
    ang = (torso if head is None else head) % 360
    q = int(np.floor((ang + 22.5) / 45)) % 8
    rows = NAPE if face == 0 else LEAN if q % 2 else HEAD
    grid = np.rot90(np.array([list(r) for r in rows]), -(q // 2))
    if face < 0:                                                               # only used upright
        grid = np.fliplr(grid)
    hh, ww = grid.shape
    B.sprite([''.join(r) for r in grid], round(hd[0] - (ww - 1) / 2 + .01), round(hd[1] + (hh - 1) / 2 - .01), dict(h=('mx_hair', who['hair']), s=('mx_skin', s + .4)))
    # the last light from the sea lies on the upper and right edges
    m = B.step >= 0
    rim = m & (~shifted(m, 0, 1)) & B.isa('mx_skin')
    B.step[rim] += .9
    limb(1)
    m = (B.step >= 0) if only is None else (B.step >= 0) & only
    for i, n in enumerate(B.names):
        T.put(m & (B.name == i), n, B.step)
    return m


STAND = [(194, 184), (166, 176)]
WAIT = [(184, .60, 1), (188, .97, 1)]                                         # one hand on the hip, the elbow out behind; the other arm hangs on the body: nothing in front of it below the chest
FLY = {
    # pose: (hip of the art version, hip on the face, turn of the body in each, arms)
    31: ((21.0, 11.4), (14.2, 32), (52, 90), 'swing'),
    0: ((26.6, 11.6), (21.5, 34), (68, 92), 'wide'),
    1: ((31, 14.6), (26.4, 36), (92, 106), 'wide'),
    2: ((33.4, 21.6), (30.4, 39.0), (116, 124), 'wide'),
    3: ((34.8, 30.4), (33, 43), (142, 146), 'fold'),
    4: ((35.6, 40.4), (34.4, 46.0), (166, 168), 'shut'),
    5: ((36, 51.5), (35, 56.0), (174, 174), 'shut'),
}


def flight(T, art, p, only=None):
    a, b, turn, arms = FLY[p]
    t = turn[0 if art else 1]
    if arms == 'wide':
        arms = [(t - 52, .985, -1), (t - 124, .985, -1)]
    elif arms == 'fold':
        arms = [(t + 16, .985, 1), (t - 20, .985, -1)]
    elif arms == 'swing':
        arms = [(t + 2, .96, 1), (t - 22, .96, -1)]
    elif arms == 'shut':
        arms = [(t + 3, .99, 1), (t - 3, .99, -1)]
    diver(T, ONE, a if art else b, t, [(t + 180, t + 184), (t + 180, t + 180)], arms, only=only)


def level(art, p):
    """The row of the water's far edge."""
    P = PLAN[art]
    out = at_pose({0: .7, 1: .4, 2: .15, 3: 0, 8: .15, 9: .35, 10: .55, 11: .75, 12: .9, 13: 1, 30: 1, 31: .9}, p)
    return P['high'] + round((P['low'] - P['high']) * out)


def water(T, art, p):
    """The water in the cleft: a broken line of foam where it meets the rocks, darker toward us, slow ripples."""
    P = PLAN[art]
    w = level(art, p)
    left = np.interp(YY, [r for _, r in EDGE[art]][-6:], [c for c, _ in EDGE[art]][-6:])
    right = np.interp(YY, [P['high'], 57, 63], [44, 44, 43]) + .8 * (vn(0 * XX, YY / 1.5, 1.0, 53) - .5)
    on = (YY >= w) & (XX > left - 1) & (XX < right)
    full = (P['low'] - w) / (P['low'] - P['high'])
    v = 3.7 - .2 * (YY - w) + .7 * full
    n = vn(XX / 3.4 + .35 * (p // 4) + 5 * np.floor(YY / 2), YY / 1.0, 1.0, 61)
    T.put(on, 'mx_cleftwater', whole(v + 1.2 * (n > .7) - .8 * (n < .24), 4))
    f = vn(XX / 2.2, 0 * XX + p // 3, 1.0, 62)
    T.put(on & (YY == w), 'mx_cleftwater', np.where(f > .4, 8.8, 6.0))
    T.put(on & (YY == w + 1) & (f > .7), 'mx_cleftwater', 7.4)
    for edge, d in ((left, 1), (right - 1, -1)):                               # foam where it laps at both walls, thin and broken
        reach = .2 + 1.6 * vn(0 * XX, YY / 1.4 + p // 4, 1.0, 64 + d) + .5 * full - .8 * (d < 0)
        near = on & ((XX - edge) * d < reach) & (YY < w + 7)
        T.put(near & (vn(XX, YY + p // 4, 1.3, 63) > (.34 if d > 0 else .56)), 'mx_cleftwater', 7.4 - .08 * (YY - w))
    m, wide = GAP[art]                                                         # what runs back out over the rocks in the gap: a low broken sheet, two rows at most, darker than the foam
    lip = P['high'] + 2
    for y, a, z, step in ((lip, -2, 3, 5.0), (lip + 1, -1, 1, 4.0)):
        T.put((YY == y) & (y < w) & (XX >= m + a) & (XX <= m + z) & (XX != m + a + 1 + 2 * (y - lip)), 'mx_cleftwater', step)
    return w


# the way back up: pose: (hip of the art version, hip on the face, which hand is high)
SWIM = {8: ((35, 0), (33, 0)), 9: ((34, 0), (32, 0)), 10: ((32, 0), (30, 0)), 11: ((30, 0), (28, 0)), 12: ((28, 0), (26, 0))}
CLIMB = {13: ((20, 53), (19.5, 57), 0), 14: ((18.4, 49), (14.5, 57), 1), 15: ((17, 45), (9.6, 55), 0), 16: ((15.4, 41), (6.4, 52), 1), 17: ((14, 37), (5.4, 49.2), 0), 18: ((13, 33), (5.2, 46.2), 1), 19: ((12.4, 29), (5, 43.2), 0),
         20: ((12.4, 25.4), (5, 40.2), 1), 21: ((12.6, 22), (5, 37), 0), 22: ((13, 18.6), (5, 33.6), 1)}


def first(T, art, p):
    """The one who dives, on the ledge or on the way back to it."""
    P = PLAN[art]
    x, foot = P['one']
    if p in CLIMB:
        a, b, hand = CLIMB[p]
        hip = a if art else b
        arms = [(-28, .97, -1), (38, .62, 1)] if hand else [(28, .97, 1), (-38, .62, -1)]
        legs = [(214, 170), (160, 184)] if hand else [(146, 190), (200, 176)]
        if p == 21:                                                            # both hands on the edge of the ledge
            arms = [(38, .66, 1), (-38, .66, -1)]
        elif p == 22:                                                          # pushing up from it, elbows out
            arms = [(112, .62, -1), (-112, .62, 1)]
        diver(T, ONE, hip, 0, legs, arms, face=0)
    elif p >= 23 and p < 31:
        hip, turn, legs, arms, head = (x, foot - 5.6), 0, STAND, [(190, .97, 1), (186, .97, 1)], None
        if p == 23:
            hip, turn, legs, arms, head = (x - 1, foot - 4.4), 20, [(140, 214), (136, 212)], [(222, .7, 1), (222, .7, 1)], 20
        elif p in (27, 28):
            head = 26
        elif p == 29:
            turn, arms = 0, [(34, .97, 1), (16, .97, -1)]
        elif p == 30:
            hip, turn, legs, arms, head = (x - 1, foot - 4.4), 28, [(140, 214), (136, 212)], [(238, .92, -1), (226, .92, -1)], 46
        diver(T, ONE, hip, turn, legs, arms, head)


ACT = {0: 'watch', 3: 'down', 8: 'watch', 11: 'arms', 13: 'bow', 15: 'arms', 17: 'bow', 19: 'arms', 20: 'bow', 22: 'caught', 24: 'show', 28: 'watch', 30: 'down'}


def second(T, art, p):
    """The one who waits, watches, and takes the bows."""
    x, foot = PLAN[art]['two']
    act = at_pose(ACT, p)
    hip, turn, legs, arms, head = (x, foot - 5.6), 0, STAND, WAIT, None
    face = -1 if not art and act in ('caught', 'show') else 1                 # on the face the first one comes out above, on the left
    if act == 'down':
        turn, head, arms = 10, 44, [WAIT[0], (206, .97, 1)]
    elif act == 'arms':
        arms, head = [(40, .97, 1), (-46, .97, -1)], 0
    elif act == 'bow':
        turn, legs, arms, head = 52, STAND, [(248, .99, 1), (176, .95, -1)], 88
    elif act == 'caught':
        turn, head = (-8, 6) if art else (4, 0)
        if face < 0:
            arms = [(360 - a, r, -side) for a, r, side in WAIT]                # turned round, so the elbow is behind again
    elif act == 'show':
        arms, head = [(184, .60, 1), (52, .97, 1)] if art else [(176, .60, -1), (-44, .95, -1)], 0
    diver(T, TWO, hip, turn, legs, arms, head, face)


def splash(T, art, p, w):
    q = p - 5
    if 0 <= q <= 6:
        x, y = 36 if art else 35, w + 3
        d = np.hypot(XX - x, (YY - y) * 2.8)
        r = 1.2 + 1.5 * q
        if q < 5:
            T.put((np.abs(d - r) < 1.0) & (vn(XX / 1.6, YY, 1.0, 70 + q) > .22) & (YY > w), 'mx_cleftwater', 9.0 - .7 * q)
        for dx, dy in {0: [(-2, -1), (2, -1), (-3, -2), (2, -2)], 1: [(-2, -1), (-1, -2), (0, -1), (1, -1), (2, -3), (1, -2), (-3, -4), (1, -5), (4, -3)], 2: [(0, -1), (1, -2), (-2, -2)]}.get(q, []):
            T.dot(x + dx, y + dy, 'mx_cleftwater', 9.4)


def swimmer(T, art, p, w):
    """The first diver in the water: head and shoulders up, then a few strokes to the foot of the cliff."""
    if p not in SWIM:
        return
    x, y = SWIM[p][0 if art else 1][0], w + 4
    T.put((box(x - 3, y + 1, x - 2, y + 1) | box(x + 5, y + 1, x + 6, y + 1) | box(x + 1, y + 2, x + 3, y + 2)) & T.isa('mx_cleftwater'), 'mx_cleftwater', 6.6)
    T.sprite(['hhh', 'shh', 'ssh', '.s.'], x - 1, y, dict(h=('mx_hair', .4), s=('mx_skin', 5.4)))
    T.put(box(x - 1, y + 1, x + 3, y + 1) if p == 8 else box(x, y, x + 4, y), 'mx_skin', 5.0)
    a = (x + 1, y)
    hand = {8: None, 9: (x - 4, y - 1), 10: (x + 3, y - 4), 11: (x - 4, y - 1), 12: (x - 3, y - 3)}[p]
    if hand:
        e = elbow(a, hand, BONE, -1 if hand[0] > x else 1)
        for q, r in ((a, e), (e, hand)):
            line(T, q, r, 'mx_skin', 5.8)


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'mx_pacificdusk', whole(sky_steps(P['sky'], YY), 4))
        far = YY >= P['sea']
        T.put(far, 'mx_cleftwater', whole(4.6 - .25 * (YY - P['sea']) + 1.4 * (vn(XX / 4.0, YY, 1.0, 21) > .6), 4))
        T.put(YY == P['sea'], 'mx_cleftwater', 6.6)
        sill(T, art)
        terraces(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    w = level(art, p)
    water(T, art, p)
    cliff_over(T, art, w)
    crowd(T, art, p)
    splash(T, art, p, w)
    second(T, art, p)
    if p in FLY:
        flight(T, art, p, YY <= w + 2 if p == 5 else None)
    swimmer(T, art, p, w)
    first(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def cliff_over(T, art, w):
    """The cliff with its foot in the water: painted down to the waterline at its edge."""
    B = Tones()
    cliff(B, art)
    m = B.step >= 0
    T.put(m, 'mx_cleftrock', B.step)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cliff divers')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('mx_pacificdusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
