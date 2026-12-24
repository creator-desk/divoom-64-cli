"""sardinia-cove: a wooden boat seems to hang in the air above its own shadow, and the shadow of a waving hand scares a small fish out of the boat's shade and in under a swimmer; Italy, held for 24 May 2029, on a 64x64 LED panel.

The picture. A cove in the west of Sardinia, late on a May afternoon. White limestone cliffs with a little green and two sea caves stand behind; swifts cross them. In front the water is so clear that it shows only as a pale turquoise tint and a soft net of light on the sand. An open wooden boat with a pointed bow lies on it as if in the air; its dark shadow, with the shadow of the one oar and of the person in it, lies on the sand a clear distance below. A swimmer in fuchsia goes by in an easy breaststroke, and the swimmer's own softer shadow goes along underneath.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Someone in the boat waves at their own shadow, and it waves back. A little gold fish stands in the boat's shade and looks. The hand comes down toward the water, and down on the sand its shadow comes down on the fish, which darts out into the light and in under the nearest other shadow, the swimmer's. The swimmer swims off, the fish keeps exactly below. It is a small shadow for a fish.

How the loop closes. The swimmer turns and swims back; as soon as the big shade is near, the fish slips home into it, turns round and looks out again, and the hand goes up to wave. The swimmer's lane is one there-and-back. The swifts on the art fly right through the picture; on the face they come in at an edge, turn beside the clock and leave as they came.

Shadows. One sun for all: every shadow on the sand is the outline of what casts it, moved by the same step (7 columns right, 21 rows down on the art, 19 on the face) and a little lower in height. Shade takes the net of light away.

The net of light. Seams between cells whose middles each go round a small circle once a loop: it sways by about half a pixel a pose, never shimmers and closes by itself.

Facts and sources, for shape and habit only. The limestone cliffs of Capo Caccia near Alghero look west over the sea, with sea caves at their foot; their height is given as 186 m for the cape and up to about 300 m for the highest walls (Sardegna Turismo; Expedia); griffon vultures and peregrines nest there (Sardegna Turismo). Pallid swifts have been photographed at the cape in April (the-birds.net); that they nest there was not confirmed. Small sea bream of the Mediterranean swim in midwater and rest in shaded places by day (Monaco Nature Encyclopedia). Open wooden boats of this kind are 4 to 6 m long, from general knowledge. Sizes: about 7 px to the metre, the boat 30 px for 4.2 m, the water about 7 m deep. Departures: the cove is invented and no particular one; heads and hands are drawn larger than the boat's scale, and the fish far larger than life; the bending of light at the surface is left out, so the hull shows whole and unbroken, as it seems to a viewer from above; the cliffs are shown only in their lowest part.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sardinia-cove'
FRAMES, SPEED = 48, 200
META = {"title": "The Turquoise Cove", "category": "nature",
        "description": "A wooden boat seems to float in the air over perfectly clear water, its shadow lying on the sand far below, under white limestone cliffs in Sardinia. The shadow of a waving hand scares a little fish out of the boat's shade, so it moves in under a swimmer. "
                       "#sardinia #cove #pixelart"}
# the series' text pair for deep skies
TEXT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_covesky': pk.make_ramp(['#225690', '#3474AC', '#5C98BE', '#9CC4CA', '#DCDCC2', '#FCEAC4']),          # the late blue sky over a west coast: deep blue (0-2), soft blue (4-5), pale (7), cream at the horizon (9-10)
    'it_whitecliff': pk.make_ramp(['#34506E', '#6484A0', '#A2B4B8', '#DCD0B8', '#F6E6C2', '#FFF8E0']),          # white limestone in late sun: slate blue clefts (0-1), blue grey shade (2-4), ivory (6-7), gold white in the sun (8-10)
    'it_clearsea': pk.make_ramp(['#0C3A5E', '#14648A', '#2C9CAC', '#68C6BC', '#AEE0C4', '#EEF2D0']),          # perfectly clear water over pale sand: a shadow on the sand (0-1), deep turquoise far off (3-4), pale turquoise (6), nets of light (7-8)
    'it_redwood': pk.make_ramp(['#2C1226', '#5C2428', '#96422A', '#C86E38', '#EEA860', '#FFE4AE']),          # an oiled wooden hull: plum shade (0-2), red brown (4-5), orange brown in the sun (6-7), rubbed edge (8-10)
    'it_auburn': pk.make_ramp(['#2A0E1C', '#5E2020', '#9C3E22', '#D06A30', '#F2A464', '#FFE0B4']),          # auburn curls: dark (0-2), copper red (4-6), lit (8)
    'it_fuchsia': pk.make_ramp(['#380A3C', '#7C125E', '#C81E84', '#F0509E', '#FF9CC0', '#FFE4EA']),          # a fuchsia swimsuit: wine (0-2), fuchsia (4-6), pink light (8)
    'it_seabream': pk.make_ramp(['#2A3440', '#6E6A40', '#C49A34', '#F4CA48', '#FFEC9C', '#FFFCE4']),          # a small gold and silver fish: olive (0-2), gold (4-6), pale (8-10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'it_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('it_covesky', 'it_clearsea')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version. shore: first row of the water; boat: row of the middle of the boat's rim; fall: how far to the right and below the boat its shadow lies on the sand; swim: row of the swimmer's shoulders
PLAN = {
    True: dict(shore=20, boat=31, fall=(7, 21), swim=33),
    False: dict(shore=32, boat=40, fall=(7, 19), swim=41),
}
SKY = {True: [(0, 1.0), (8, 2.2), (16, 4.4)], False: [(0, 0), (18, .5), (25, .8), (30, 3.4), (32, 5.0)]}
# the crest of the cliffs as (column, row)
CREST = {
    True: [(0, 13), (5, 12), (8, 9), (14, 9), (18, 7), (22, 7), (25, 3), (31, 2), (36, 2), (39, -1), (63, -4)],
    False: [(0, 20), (4, 19), (7, 22), (12, 25), (17, 28), (25, 29), (31, 28), (38, 26), (44, 25), (49, 22), (53, 17), (55, 11), (57, 8), (59, 3), (63, 1)],
}
# the clefts, drawn by hand: foot column, head column, first and last share of the wall's height, width at the foot, how dark
CLEFTS = {
    True: [(4, 6, .0, 1.0, 1.6, 2.4), (13, 12, .1, .8, 1.0, 1.6), (20, 23, .0, 1.0, 2.6, 2.8), (30, 29, .0, .62, 1.2, 2.0), (37, 40, .0, 1.0, 3.2, 3.0), (47, 46, .1, .7, 1.2, 1.8), (55, 58, .0, 1.0, 2.6, 2.6)],
    False: [(5, 6, .0, 1.0, 1.4, 2.2), (16, 16, .0, 1.0, 1.0, 1.4), (33, 34, .0, 1.0, 3.0, 2.4), (43, 44, .1, 1.0, 1.2, 1.6), (53, 56, .0, 1.0, 2.0, 2.8), (61, 61, .2, 1.0, 1.4, 2.2)],
}
# green on the ledges: column, row, width
GREEN = {
    True: [(9, 9, 5), (15, 8, 3), (26, 3, 6), (33, 2, 4), (41, 6, 4), (24, 16, 3), (60, 4, 4), (34, 15, 4), (56, 15, 3)],
    False: [(1, 20, 4), (10, 26, 4), (46, 26, 4), (60, 3, 4), (55, 20, 3), (59, 25, 4)],
}
CAVES = {True: [(8, 16, 3.4, 3.2), (49, 17, 5.2, 3.6)], False: [(58, 31, 3.6, 3.0)]}   # sea caves at the waterline: column, row, half width, height


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def cliffs(T, art):
    """White limestone: a broad wall, a few clefts of unlike width with their right sides in the sun, green on the ledges, sea caves at the foot."""
    s = PLAN[art]['shore']
    top = curve(CREST[art], XX) + 1.2 * (vn(XX / 1.4, 0 * XX, 1.0, 3) - .5)
    on = (YY >= np.round(top)) & (YY < s)
    v = (YY - top) / np.maximum(s - top, 1)
    n = vn(XX / 3.2, YY / 5.0, 1.0, 12) - .5
    T.put(on, 'it_whitecliff', whole(6.1 + 1.6 * n - .9 * v + .5 * (YY - top < 1.5), 2))
    for foot, head, a, b, wide, deep in CLEFTS[art]:
        mid = head + (foot - head) * v + 1.0 * (vn(YY / 2.4, 0 * YY + foot, 1.0, 21) - .5)
        d = XX - mid
        w = wide * (.45 + .55 * v)
        T.lift(on & (v >= a) & (v <= b) & (np.abs(d) <= w), -deep)
        T.lift(on & (v >= a) & (v <= b) & (d < -w) & (d >= -w - 1), .9)
    for y, amount in ((s - 5, .8), (s - 1, 2.6)):                             # an old waterline, and the notch the sea has cut
        T.lift(on & (YY == y) & (vn(XX / 5.0, YY, 1.0, 31) > (.4 if amount < 1 else 0)), -amount)
    for x, y, a, h in CAVES[art]:
        cave = on & (YY < s) & (((XX - x) / a) ** 2 + ((s - 1 - YY) / h) ** 2 <= 1)
        T.put(cave, 'it_glass', whole(1.0 + 1.0 * (XX > x + a * .3), 2))
    for x, y, w in GREEN[art]:
        for i in range(w):
            h = 1 + (_hash(x + i, y, 7) > .45) + (_hash(x + i, y, 9) > .75)
            for j in range(h):
                if on[min(N - 1, max(0, y + 1)), min(N - 1, x + i)] and y - j < s:
                    T.dot(x + i, y - j, 'it_greens', 4.6 - 1.3 * (j == 0) + 1.2 * (_hash(x + i, j, 5) > .6))


def ground(art):
    """The sand under the water in perspective: columns and rows of a place on the bottom, in units of a near pixel."""
    s = PLAN[art]['shore']
    k = .40 + .60 * (YY - s) / (N - 1 - s)
    rows = np.cumsum(1 / (.62 * k[:, 0]))
    return (XX - 32) / k, rows[:, None] * np.ones((1, N)), k


def net(art, p):
    """The net of light on the sand: the seams between cells whose middles each go round a small circle once a loop, so that it sways and closes."""
    u, v, _ = ground(art)
    size = 13.0
    cu, cv = np.floor(u / size), np.floor(v / size)
    d = []
    for i in range(-2, 3):
        for j in range(-2, 3):
            a, b = cu + i, cv + j
            turn = 2 * np.pi * (p / BEATS + _hash(a, b, 3))
            x = (a + .18 + .64 * _hash(a, b, 1)) * size + 2.6 * np.cos(turn)
            y = (b + .18 + .64 * _hash(a, b, 2)) * size + 2.6 * np.sin(turn)
            d.append(np.hypot(u - x, v - y))
    d = np.sort(np.array(d), 0)
    return np.clip(1 - (d[1] - d[0]) / 2.6, 0, 1)


def water(T, art, p, shade):
    """Clear water: far off its own turquoise, near us the pale sand with the net of light. shade: 0 to 1, how much of the sun is taken away at each place."""
    s = PLAN[art]['shore']
    on = YY >= s
    t = np.clip((YY - s) / (N - 1 - s), 0, 1)
    base = np.interp(t, [0, .10, .30, .60, 1.0], [2.9, 3.8, 5.0, 5.8, 6.2])
    base = base + .5 * (vn(XX / 9.0, YY / 3.0, 1.0, 41) - .5)
    lit = 1.1 * net(art, p) * np.clip((t - .10) / .30, 0, 1)
    v = base + lit * (1 - shade)
    T.put(on, 'it_clearsea', whole(v * (1 - shade) + 1.35 * shade, 4))


HULL = 30                                                                     # the boat's length in pixels: about 4.2 m


def lines(art):
    """The boat's lines for each column from the bow at the left: far edge of the rim, near edge, foot of the hull; rows from the middle of the rim."""
    t = np.arange(HULL) / (HULL - 1)
    beam = (4.0 if art else 3.4) * np.clip(t / .42, 0, 1) ** .62 * (1 - .24 * np.clip((t - .62) / .38, 0, 1) ** 1.5)
    rise = 5.0 * np.clip(1 - t / .55, 0, 1) ** 1.7 + .8 * np.clip((t - .7) / .3, 0, 1)
    depth = (5.0 if art else 4.4) * np.clip((t + .02) / .26, 0, 1) ** .55 - 1.2 * np.clip((t - .8) / .2, 0, 1) ** 2
    return -beam - rise, beam - rise, beam - rise + depth, beam


def boat_back(T, art, x0):
    """The inside of the boat: far planks, ribs, two thwarts, the boards."""
    r = PLAN[art]['boat']
    far, near, _, _ = lines(art)
    for i in range(HULL):
        a, b = int(round(r + far[i])), int(round(r + near[i]))
        for y in range(a, b + 1):
            v = 3.6 if y <= a + 2 else 2.4
            if (i in (6, 13, 20, 26)) and y <= a + 2:
                v += 1.0
            T.dot(x0 + i, y, 'it_redwood', v)
        T.dot(x0 + i, a, 'it_redwood', 8.4)
    for c in (9, 17):                                                         # the thwarts, a little slantwise
        for w in range(3):
            i = c + w
            for y in range(int(round(r + far[i])) + 2, int(round(r + near[i])) + 1):
                T.dot(x0 + i, y, 'it_redwood', 7.2 if w < 2 else 4.6)


def boat_front(T, art, x0):
    """The near side: a rubbed rim, one pale strake, planks that darken downward."""
    r = PLAN[art]['boat']
    far, near, foot, _ = lines(art)
    for i in range(HULL):
        b, c = int(round(r + near[i])), int(round(r + foot[i]))
        for y in range(b, c + 1):
            k = y - b
            v = 5.6 - .75 * k
            if y == c and k > 1:
                v = 1.6
            T.dot(x0 + i, y, 'it_redwood', v)
        if c - b >= 2:
            T.dot(x0 + i, b + 1, 'it_paint_cream', 6.6)
        T.dot(x0 + i, b, 'it_redwood', 8.6)
    T.dot(x0, int(round(r + far[0])) - 1, 'it_redwood', 8.4)                   # the stem stands a little above the rim
    for y in range(int(round(r + near[-1])) + 1, int(round(r + foot[-1])) + 1):
        T.dot(x0 + HULL - 1, y, 'it_redwood', 3.0)


def hull_shade(art, x0):
    """The boat's shadow on the sand: its outline from above, pointed at the bow, 0 to 1 with a soft edge."""
    P = PLAN[art]
    x0, r = x0 + P['fall'][0], P['boat'] + P['fall'][1]
    beam = lines(art)[3]
    i = np.clip(XX - x0, 0, HULL - 1)
    t = np.arange(HULL)
    half = np.interp(i, t, beam) + (.8 if art else .5)
    d = np.minimum(half - np.abs(YY - r), np.minimum(XX - x0 + .6, x0 + HULL - .4 - XX))
    return np.clip(d + .5, 0, 1)


OAR = {True: ((12, 2), (3, 7)), False: ((12, 2), (3, 4))}                                                     # from the lock on the rim to the tip of the blade: columns from the bow, rows from the middle of the rim


def oar(T, art, x0):
    """One oar in its lock on the near side, the blade resting toward the bow."""
    r = PLAN[art]['boat']
    (a, b), (c, d) = OAR[art]
    for k in range(int(a), c - 1, -1):
        y = int(round(r + b + (a - k) / (a - c) * (d - b)))
        T.dot(x0 + k, y, 'it_honeywood', 7.2 if k > c + 3 else 6.4)
        if k <= c + 3:
            T.dot(x0 + k, y + 1, 'it_honeywood', 5.0)


def oar_shade(art, x0):
    P = PLAN[art]
    (a, b), (c, d) = [(x + x0 + P['fall'][0], y + P['boat'] + P['fall'][1]) for x, y in OAR[art]]
    return .8 * thick((a, b), (c, d), .62, .62)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t
# ---- the two people. Heads look right: h hair, H its light, s skin, S its shade, l lit, e eye, n nose, m mouth
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .8), S=('it_skin', v - 1.0), n=('it_skin', v + .4), m=('it_skin', v - 1.5), d=('it_skin', v - 3.0), e=('it_hair', 0))


ROWER = dict(skin(7.2), h=('it_auburn', 3.8), H=('it_auburn', 6.0), t=('it_paint_blue', 1.8), T=('it_paint_blue', .8), o=('it_paint_cream', 7.0))
SWIMMER = dict(skin(3.4), h=('it_hair', .2), H=('it_hair', 2.0), t=('it_fuchsia', 5.0), T=('it_fuchsia', 3.4), o=('it_fuchsia', 6.8))
HEAD = {
    'look': ['..hHhh..', '.hhhhHh.', 'hHhhsss.', 'hhhsses.', '.hSssssn', '..Sssm..', '...ss...'],
    'down': ['..hHhh..', '.hhhhHh.', 'hHhhhss.', 'hhhssss.', '.hSssesn', '..Sssm..', '...ss...'],
    'laugh': ['..hHhh..', '.hhhhHh.', 'hHhhsss.', 'hhhsses.', '.hSssssn', '..Ssdm..', '...ss...'],
}
TORSO = ['..Sst..', '.Tottot', '.Tttttt', '.Sstttt', '.Sstttt', '..Ssttt', '..oSsoo']
# the arm toward the stern, from the shoulder: columns to the right, rows down
ARM = {
    'rest': [(0, 1), (1, 2), (2, 3), (3, 3), (4, 3), (5, 3)],
    'up': [(1, 0), (2, -1), (3, -2), (4, -3), (5, -4), (5, -5), (6, -6)],
    'wave': [(1, 0), (2, 0), (3, -1), (4, -1), (5, -2), (6, -3), (7, -4)],
    'reach': [(1, 1), (2, 1), (3, 2), (4, 3), (5, 4), (6, 5), (7, 6)],
}


def rower(T, art, x, pose, head, lean=0):
    """Somebody on the stern thwart who looks over the side. x: middle of the shoulders."""
    top = PLAN[art]['boat'] - 5
    for j, r in enumerate(TORSO):
        for i, ch in enumerate(r):
            if ch in ROWER:
                T.dot(x - 3 + i + (lean if j < 2 else 0), top + j, *ROWER[ch])
    for j, r in enumerate(HEAD[head]):
        for i, ch in enumerate(r):
            if ch in ROWER:
                T.dot(x - 3 + i + lean, top - 7 + j + (1 if lean else 0), *ROWER[ch])


def rower_arm(T, art, x, pose, lean=0):
    top = PLAN[art]['boat'] - 5
    pts = ARM[pose]
    for k, (i, j) in enumerate(pts):
        X, Y = x + 2 + lean + i, top + 1 + j
        T.dot(X, Y, 'it_skin', 7.4)
        if k < len(pts) - 2:
            T.dot(X, Y + 1, 'it_skin', 6.0)
    X, Y = x + 2 + lean + pts[-1][0], top + 1 + pts[-1][1]
    T.dot(X - 1, Y, 'it_skin', 7.8)
    T.dot(X, Y, 'it_skin', 7.8)


# how the upper body stands above the boat's shadow on the sand: only what sticks out of it, s shade; the last row lies on the shadow's far edge
CAST = {
    'rest': ['...ss.....', '..ssss....', '..ssss....', '..ssss....', '...ss.....', '.ssssss...', 'sssssssss.', 'ssssssssss'],
    'up': ['...ss......ss', '..ssss.....ss', '..ssss....ss.', '..ssss...ss..', '...ss...ss...', '.sssssssss...', 'sssssssss....', 'ssssssss.....'],
    'wave': ['...ss........', '..ssss.....ss', '..ssss....sss', '..ssss..sss..', '...ss.sss....', '.ssssssss....', 'ssssssss.....', 'ssssssss.....'],
    'reach': ['....ss.......', '...ssss......', '...ssss......', '...ssss......', '....ss.......', '.ssssssss....', 'sssssssssss..', 'ssssssss.sss.', 'ssssssss..sss', '..........sss', '...........ss'],
}


def cast(art, x, pose):
    P = PLAN[art]
    m = np.zeros((N, N))
    rows = CAST[pose]
    y0 = P['boat'] + P['fall'][1] - 11
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            X, Y = x - 1 + P['fall'][0] + i, y0 + j
            if ch == 's' and 0 <= X < N and 0 <= Y < N:
                m[Y, X] = .95
    return m


# the swimmer, seen through the clear water from a little above, head to the right
SWIM = {
    'turn': ['.....hhhhh......', '....hhHhhhh.....', '....hhlllhh.....', '....hlelelh.....', '.....ssnss......', '.....ssmss......', '......SsS.......', '.ssS.tttt.Sss...', 'sssssTttTsssss..', '......SS.SS.....'],
    'glide': ['.........hhh....', '........hhHhh...', '........hhhll...', '........hhsel...', '........hSssln..', '.........Sssm...', '.ss...Tto.ss....', 'SSssssTttossssss', '...SSSSTTt.SS...'],
    'pull': ['.........hhh....', '........hhHhh...', '........hhhll...', '........hhsel...', '........hSssln..', '.........Sssm...', '......Ttosss....', 'SSssssTttsss....', '.SSssSSTTsSsss..', '...........SS...'],
    'kick': ['.........hhh....', '........hhHhh...', '........hhhll...', '........hhsel...', '........hSssln..', '.........Sssm...', '.ss...Tto.ss....', '..sssSTttosss...', '.SSS.SSTTtSsss..', '..SS............'],
}
# its shadow is the same outline, a little lower: these rows of it
KEEP = {'glide': (0, 2, 3, 5, 6, 7, 8), 'pull': (0, 2, 3, 5, 6, 7, 8, 9), 'kick': (0, 2, 3, 5, 6, 7, 8), 'turn': (0, 2, 3, 5, 7, 8, 9)}


def swimmer(T, art, x, pose, left):
    y = PLAN[art]['swim'] - 7
    for j, r in enumerate(SWIM[pose]):
        for i, ch in enumerate(r[::-1] if left else r):
            if ch in SWIMMER:
                T.dot(x - 8 + i + (1 if left else 0), y + j, *SWIMMER[ch])


def swim_shade(art, x, pose, left):
    P = PLAN[art]
    m = np.zeros((N, N))
    for j, r in enumerate(SWIM[pose][k] for k in KEEP[pose]):
        for i, ch in enumerate(r[::-1] if left else r):
            X, Y = x - 8 + i + (1 if left else 0) + P['fall'][0], P['swim'] - 5 + P['fall'][1] + j
            if ch != '.' and 0 <= X < N and 0 <= Y < N:
                m[Y, X] = .7
    q = np.pad(m, 1)
    return np.maximum(m, .25 / .7 * np.maximum.reduce([q[:-2, 1:-1], q[2:, 1:-1], q[1:-1, :-2], q[1:-1, 2:]]))          # soft at the edge


FISH = ['f..ggg.', '.ffggkg', '.fggggg', 'f..ff..']


def fish(T, x, y, left):
    for j, r in enumerate(FISH):
        for i, ch in enumerate(r[::-1] if left else r):
            if ch != '.':
                T.dot(x - 3 + i, y - 2 + j, *dict(f=('it_seabream', 4.6), g=('it_seabream', 7.0), k=('it_hair', .4))[ch])


# swifts: sickle wings bent back from a short body, drawn by hand, flying to the right. d dark
SWIFT = {
    'climb': ['.ddd....', 'd..ddd..', '....ddd.', '...d..dd', '.......d'],
    'dive': ['.......d', '...d..dd', '....ddd.', 'd..ddd..', '.ddd....'],
}


def swift(T, x, y, view, left):
    for j, r in enumerate(SWIFT[view]):
        for i, ch in enumerate(r[::-1] if left else r):
            if ch != '.':
                T.dot(x + i, y + j, 'it_hair', 1.4)


# ---- the tale by pose
BOW = 2                                                                       # the column of the boat's bow
SEAT = BOW + 23
# the one in the boat: arm, head, lean
ROWER_AT = {0: ('up', 'down', 0), 2: ('wave', 'down', 0), 4: ('up', 'down', 0), 6: ('wave', 'down', 0), 8: ('reach', 'down', 1), 10: ('reach', 'laugh', 1), 13: ('rest', 'laugh', 0), 16: ('rest', 'look', 0), 25: ('rest', 'laugh', 0), 28: ('rest', 'down', 0), 30: ('wave', 'down', 0)}
# the swimmer's column, eased between these poses; to the left until pose 9, then to the right
LANE = [(-14, 51), (8, 45), (10, 45), (17, 51), (18, 51), (40, 45)]
# the fish: column and row from the middle of the boat's shadow, looks left; None: it keeps under the swimmer
FISH_AT = {0: (36, 1, 0), 3: (37, 1, 0), 6: (38, 1, 0), 8: (37, 1, 0), 9: (42, 3, 0), 10: (48, 3, 0), 11: None, 23: (47, 3, 1), 24: (41, 2, 1), 25: (35, 1, 1), 27: (34, 1, 0), 29: (35, 1, 0)}


def swim_at(p):
    """The swimmer's column, stroke and direction at a pose."""
    x = int(round(np.interp(p, [q for q, _ in LANE], [c for _, c in LANE])))
    if p in (9, 18):
        return x, 'turn', False
    left = not 9 < p < 18
    k = (p - 19) % BEATS // 2 if left else (p - 10) // 2
    return x, ('glide', 'pull', 'kick')[k % 3], left


# swifts: (first pose, first column, first row, columns and rows a pose, looks left). On the face they come in at an edge, turn beside the clock and leave as they came
FLIGHT = {
    True: [(29, -7, 1, 2.5, 0, False), (23, 64, 9, -2.5, 0, True), (11, 64, 8, -2.5, 0, True)],
    False: [(27, -8, 7, 1.6, -.6, False), (16, -8, 13, 1.6, -.6, False), (3, 64, 14, -1.6, -.6, True)],
}


def swifts(T, art, p):
    for at, x, y, dx, dy, left in FLIGHT[art]:
        q = (p - at) % BEATS
        way = left
        if not art and q > 5:
            way = not left
        k = q if art or q <= 5 else 10 - q
        if k >= 0:
            swift(T, int(round(x + dx * k)), int(round(y + dy * q)), 'climb' if p // 3 % 2 or not art else 'dive', way)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    T.put(YY >= 0, 'it_covesky', sky_steps(SKY[art], YY))
    cliffs(T, art)
    swifts(T, art, p)
    pose, head, lean = at_pose(ROWER_AT, p)
    sx, stroke, left = swim_at(p)
    shade = np.maximum.reduce([hull_shade(art, BOW), oar_shade(art, BOW), cast(art, SEAT, pose), swim_shade(art, sx, stroke, left)])
    water(T, art, p, shade)
    fx = at_pose(FISH_AT, p)
    x, y, back = fx or (sx + P['fall'][0] + (0 if left else -1), P['swim'] - P['boat'] + 1, left)
    fish(T, x, P['boat'] + P['fall'][1] + y, back)
    boat_back(T, art, BOW)
    rower(T, art, SEAT, pose, head, lean)
    boat_front(T, art, BOW)
    oar(T, art, BOW)
    rower_arm(T, art, SEAT, pose, lean)
    swimmer(T, art, sx, stroke, left)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the turquoise cove')


if __name__ == '__main__':
    skies = {'late': [(y, pk.shade('it_covesky', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
