"""shimanami-bridges: three cyclists on the approach to a long suspension bridge over Japan's Inland Sea at gold hour, a ferry's wake below; Japan, held for 2029, on a 64x64 LED panel.

The picture. We ride beside a cycle path on the near shore and look across the railing to the sea. The sun is low at the left and the riders ride toward it, so their faces are lit. Behind them the bridge runs away
from the near tower at the right to a second tower and a wooded island at the left. More islands lie one behind another under the deck, from dark green violet to pale rose gold, and a broken path of light lies on
the water below the sun.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A small white ferry comes out from behind the wooded point and passes under the bridge. The girl in the middle rings her bell and lifts a
hand to it, and somebody on its stern deck waves back. The ferry sails off to the left, its wake opening behind it as far as the shore. The older man holds out a drinking bottle, the girl reaches back for it,
drinks, and hands it back.

How the loop closes. The riders keep their places on the panel and the ground travels: four railing posts, 16 pixels apart, move 2 pixels a pose, and 64 in a loop, which is exactly four posts. The pedals make four
whole turns. The ferry leaves over the left edge, its wake fades out, and the next crossing comes from behind the wooded point; nothing comes back by a way it did not go. The bottle ends where it began. The far shore
does not move, as a few metres of riding would not shift it by a pixel.

The face. The same camera a little further from the bridge: the near tower stands at the right edge with its top on row 15, and the main cable passes clear of the date. Behind the clock and the date is plain, still sky.

Scale. Riders about 9.6 px a metre: the woman and the older man 20 rows from the helmet to the road, the girl 18; bicycles 17 px = 1.75 m. The bridge is laid out in metres and seen by a pinhole camera 30 m above the
sea: main span about 600 m, towers 165 m (142 on the face), deck 65 m, hangers every 30 m. A bridge on this route has main spans of 600 to 1030 m and towers of about 180 m; this one is an invented bridge, not a likeness.
The ferry, 16 px long, is about twice the size a 50 m boat would have at its distance, so that somebody can wave from it. The railing is about 0.9 m high, lower than a real one, so that it stays below the faces.

New here for the series: the ramps jp_apricot (safe behind the dark text pair from step 2.7), jp_isle and jp_bridge; the helpers `see`, `along`, `cable`, `bridge`, `islands`, `glitter`, `wake`, `sails`, `bicycle`, `leg`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'shimanami-bridges'
FRAMES, SPEED = 48, 200
META = {"title": "Island Bridges", "category": "creative",
        "description": "Three cyclists ride beside Japan's Inland Sea at gold hour, a long suspension bridge behind them and islands fading one behind another. A small white ferry comes out from under the bridge and gets a wave. "
                       "#japan #cycling #pixelart"}
# the series' dark text pair
TEXT = ('#0B1A46', '#4C0C2C')

pk.register_ramps({
    # ---- water
    # the inland sea at gold hour
    'jp_sea': pk.make_ramp(['#1C3256', '#385472', '#6C7A88', '#B69884', '#EEBE84', '#FFEBBE']),
    'jp_cedar': pk.make_ramp(['#122030', '#20383E', '#365242', '#5C7450', '#92A06E', '#CED0A4']),
    # ---- ground
    # castle and moat walls
    'jp_stone': pk.make_ramp(['#1E2638', '#3A4454', '#606872', '#8C908E', '#BCB8AA', '#E8E0CC']),
    'jp_paving': pk.make_ramp(['#282A3E', '#4A4C60', '#74747E', '#A09C98', '#CAC2B2', '#EEE6D2']),
    'jp_earth': pk.make_ramp(['#2A1E2E', '#503C40', '#806450', '#AE8E6A', '#D4B890', '#F4E4C4']),
    # ---- made things
    # grey roof tiles
    'jp_tile': pk.make_ramp(['#182034', '#2E3A50', '#4E5C70', '#76838E', '#A6AEB0', '#D8D8CE']),
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    'jp_lamp': pk.make_ramp(['#3E1E3C', '#823A3C', '#D07434', '#FAB048', '#FFDC88', '#FFF8DC']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_steam': pk.make_ramp(['#4C5672', '#7E889E', '#AEB2BE', '#D4D0D0', '#F0E8DE', '#FFFBF2']),
    'jp_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'jp_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'jp_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    # ---- living things
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
    'jp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
pk.register_ramps({
    # gold hour, warmer than jp_gold: blue violet (0), dusty mauve (2), rose apricot (3-4), apricot (6), gold (8), cream (10)
    'jp_apricot': pk.make_ramp(['#3C4684', '#A47690', '#D69472', '#E8AC74', '#FBD190', '#FFEFC8']),
    # islands one behind another: green violet near (0-2), mauve (4), rose gold (6), pale gold haze (8-10)
    'jp_isle': pk.make_ramp(['#1E2E3E', '#3A4454', '#6E6474', '#A8847C', '#D8A67C', '#F6CE92']),
    # painted bridge steel against the light: slate violet (0-3), warm grey (5), gold on the edges (7-10)
    'jp_bridge': pk.make_ramp(['#2A2C50', '#4C4E74', '#7E7488', '#BC9C90', '#F4D09C', '#FFF0C8']),
})
FINE = ('jp_apricot', 'jp_isle', 'jp_sea', 'jp_steam')   # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- one camera for each version: the eye 30 m above the sea, f pixels to a unit of slope, the horizon on row `hz`

EYE = 30.0
PLAN = {
    True: dict(hz=35, f=50.0, near=(106.0, 211.0), far=(-150.0, 750.0), top=165.0,
               sky=[(0, 1.6), (9, 2.8), (19, 4.5), (28, 6.0), (35, 7.0)], sun=(5, 21), hill=61, side=0.08),
    False: dict(hz=36, f=50.0, near=(142.0, 270.0), far=(-150.0, 800.0), top=142.0,
                sky=[(0, 3.05), (14, 3.15), (25, 3.6), (31, 4.9), (36, 6.2)], sun=(4, 28), hill=61, side=0.09),
}
DECK, LOW = 65.0, 72.0                # metres above the sea: the deck and the main cable's lowest point


def see(art, x, z, h):
    """A point x metres right, z metres away and h metres above the sea, as (column, row) on the panel."""
    P = PLAN[art]
    return 32 + P['f'] * x / z, P['hz'] + P['f'] * (EYE - h) / z


def along(art, t):
    """A place on the bridge's middle line: 0 at the near tower, 1 at the far one; under 0 and over 1 on the side spans."""
    (x0, z0), (x1, z1) = PLAN[art]['near'], PLAN[art]['far']
    return x0 + (x1 - x0) * t, z0 + (z1 - z0) * t


def across(art):
    (x0, z0), (x1, z1) = PLAN[art]['near'], PLAN[art]['far']
    d = np.hypot(x1 - x0, z1 - z0)
    return (z1 - z0) / d, -(x1 - x0) / d


def cable(art, t):
    """The main cable's height in metres: one even parabola between the towers, straight down to the anchorages beyond them."""
    top = PLAN[art]['top']
    if 0 <= t <= 1:
        return LOW + (top - LOW) * (2 * t - 1) ** 2
    d = -t if t < 0 else t - 1
    return top - (top - DECK) * min(d / (0.30 if t > 1 else PLAN[art]['side']), 1)


def islands(T, art):
    """Islands one behind another, palest first; each its own shape, with peaks of unlike height and long feet that run into the water."""
    hz = PLAN[art]['hz']
    isles = [
        (6.7, [(12, 0), (17, 2), (22, 4.4), (25, 5.6), (28, 4.6), (32, 5), (35, 3), (40, 1.4), (44, 0)]),
        (5.7, [(32, 0), (36, 2.4), (39, 4.6), (41, 5), (44, 3.2), (48, 3.6), (52, 6), (55, 5.4), (60, 3), (66, 2)]),
        (4.6, [(24, 0), (27, 0.8), (30, 2.2), (33, 3.4), (35, 3), (38, 1.6), (43, 0.8), (46, 0)]),
        (3.7, [(44, 0), (47, 1.2), (50, 2.6), (53, 3), (57, 1.8), (66, 1)]),
        (2.9, [(-3, 5.4), (1, 5), (4, 6.2), (7, 9.2), (9, 10.2), (12, 8.6), (14, 6.2), (17, 5.4), (20, 3.6), (24, 2.2), (28, 1), (31, 0)]),
        (1.4, [(-3, 3.4), (0, 3.8), (3, 2.8), (6, 3), (9, 1.4), (13, 0.6), (15, 0)])]
    for i, (st, pts) in enumerate(isles):
        h = curve(pts, XX)
        h = h + (0.8 * (vn(XX, 0 * XX, 1.7, 11 + i) - 0.5) if st < 3.5 else 0)
        crest = np.round(hz - h)
        on = (YY < hz + (st < 3.5)) & (YY >= crest) & (h > 0.5)
        lit = 0.9 * (YY == crest) * (np.gradient(h, axis=1) > 0.15)          # the slopes toward the sun catch it along the top
        wood = 1.0 * (vn(XX, YY * 1.7, 2.6, 31 + i) - 0.5) * (st < 3.5)
        haze = 0.9 * np.clip((YY - (hz - 2)) / 2, 0, 1)
        T.put(on, 'jp_isle', whole(st + lit + wood + haze, 2))


def bridge(T, front, art):
    """The bridge laid out in metres and seen by the camera: two cable planes, even hangers, one slim deck, two towers of the same measures."""
    P = PLAN[art]
    ax, az = across(art)
    ts = np.linspace(-P['side'], 1.30, 2600)

    def pt(t, plane, h):
        x, z = along(art, t)
        return see(art, x + plane * ax * 14, z + plane * az * 14, h)

    legs = sorted((pt(0, -1, 0)[0], pt(0, 1, 0)[0]))
    high = int(round(pt(0, 0, P['top'])[1]))
    for t in ts:                                      # the far plane's cable: nearly the sky's own tone over the main span, and the one we see on the near side span
        x, y = pt(t, 1, cable(art, t))
        if t < 0 or (x < legs[0] - 1 and t < 0.55):
            T.dot(x, max(y, high), 'jp_bridge', 5.4 if t > 0 else 2.2)
    n = 20                                            # hangers every 30 m, drawn as far as the eye still tells them apart
    for i in range(1, n):
        t = i / n
        if t > 0.6:
            break
        x, y0 = pt(t, -1, cable(art, t))
        for q in range(int(round(y0)) + 1, int(round(pt(t, -1, DECK)[1]))):
            T.dot(x, q, 'jp_bridge', 4.0 + 1.6 * t)
    for t in ts:
        x, y = pt(t, -1, cable(art, t))
        if t < 0:
            continue
        T.dot(x, max(y, high), 'jp_bridge', 1.8 + 2.2 * np.clip(t, 0, 1))
    for t in ts:
        x, y = pt(t, -1, DECK)
        T.dot(x, round(y), 'jp_bridge', 1.8 + 1.8 * np.clip(t, 0, 1))
        if t < 0.34:
            T.dot(x, round(y) - 1, 'jp_bridge', 7.0)
    for near, t in ((False, 1.0), (True, 0.0)):
        if near:
            T = front                                 # the near tower stands nearer than the ferry
        top, foot = int(round(pt(t, 0, P['top'])[1])), int(round(pt(t, 0, 2)[1]))
        a, b = sorted((pt(t, -1, 0)[0], pt(t, 1, 0)[0]))
        a, b = int(round(a - near)), int(round(b - near))
        b = max(b, a + 2)
        wide, body = (2, 2.0) if near else (1, 4.4)
        deck = pt(t, 0, DECK)[1]
        for c in (a, b):
            for j in range(wide):
                for q in range(top, foot + 1):
                    T.dot(c + j, q, 'jp_bridge', 7.0 if near and j == 0 else 5.6 if c == a and not near else body)
        if not near:                                  # sky between the far tower's legs, down to the deck
            for q in range(top, int(round(deck)) + 1):
                T.dot(a + 1, q, *(('jp_apricot', 6.2) if q < int(round(deck)) - 1 else ('jp_bridge', 3.0)))
        beams = [top, top + 1, int(round(top + (deck - top) * 0.5)), int(round(deck + (foot - deck) * 0.55))] if near else [top]
        for q in beams:                               # cross-beams lie between the legs and never stick out
            for c in range(a + wide, b):
                T.dot(c, q, 'jp_bridge', 2.4 if near else body)
        if near:                                      # the pier the tower stands on
            for c in range(a - 1, b + wide + 1):
                T.dot(c, foot + 1, 'jp_bridge', 6.0 if c < a + 2 else 3.4)
                T.dot(c, foot + 2, 'jp_bridge', 1.4)


def hill(T, art):
    """The near shore's wooded point, where the bridge comes to land at the right."""
    P = PLAN[art]
    x0, hz = P['hill'], P['hz']
    h = curve([(x0 - 3, -9), (x0 - 1, -4), (x0, 2), (x0 + 1, 8), (x0 + 3, 13), (x0 + 5, 15.5), (x0 + 8, 17.5), (x0 + 12, 18)], XX) + 2.2 * (vn(XX, 0 * XX, 1.8, 77) - 0.5)
    on = (XX >= x0 - 3) & (YY >= np.round(hz - h)) & (YY <= hz + 9)
    st = 2.6 + 2.6 * (vn(XX, YY, 2.0, 78) - 0.45) + 1.6 * (YY < hz - h + 1.4) - 0.08 * (YY - hz + 10)
    T.put(on, 'jp_cedar', whole(np.clip(st, 0.6, 6), 2))
    T.put(on & (YY == hz + 9), 'jp_stone', 4.5)


# ---- the sea

def glitter(art, p):
    """The sun's path: level dashes in fixed places, wider and further apart toward us, that swell and dim in small steps."""
    P = PLAN[art]
    d = np.maximum(YY - P['hz'], 0.5)
    half = np.minimum(1.6 + 0.34 * d, 4.6)
    u = np.abs(XX - P['sun'][0])
    dash = pvn(XX / (1.6 + 0.10 * d), YY * 7.3, 64, 91)
    on = (d >= 0) & (u < half * (0.6 + 0.8 * vn(XX * 0, YY * 3.1, 1.0, 92)))
    own = _hash(np.floor(XX / 4), YY, 93)
    breathe = 0.7 * np.sin(2 * np.pi * (p / BEATS + own))
    lift = np.where(on & (dash > 0.42), 4.2 + breathe, np.where(on, 1.6, 0))
    return lift * np.clip(1.15 - 0.55 * u / np.maximum(half, 1), 0.3, 1)


START, PACE = 31, 2.6                  # the ferry's bow at frame 0, and the columns it makes in a pose


def sails(p, x0, out):
    """The column of something that sails left with the ferry: over the left edge by pose `out`, then again from behind the wooded point at the right."""
    return x0 - PACE * p if p <= out else x0 + PACE * (BEATS - p)


def wake(art, p):
    """How strongly the ferry's wake whitens the water, 0 to 1: two arms open slowly behind the stern with broken foam between them, and fade within the loop."""
    P = PLAN[art]
    row = P['hz'] + 5
    stern = START + 15
    t = (p + (XX - stern) / PACE) % BEATS                       # poses since the stern passed each column
    near, far = 0.7 + 0.60 * t, 0.3 + 0.12 * t
    d = YY - row
    inside = (d <= near) & (d >= -far)
    arm = np.exp(-((d - near + 0.5) / 0.75) ** 2) + 0.55 * np.exp(-((d + far - 0.3) / 0.6) ** 2)
    grain = vn(XX / 3.4, YY * 5.1, 1.0, 95)
    out = np.where(inside, np.maximum(0.42 * (grain > 0.52) * np.exp(-t / 5.0), 0.85 * arm * np.exp(-t / 12.0)), 0)
    return np.round(np.where((t < 28) & (XX <= P['hill'] + 1) & (YY >= P['hz']), out * np.clip((28 - t) / 8, 0, 1), 0) * 8) / 8


def sea(art, p):
    P = PLAN[art]
    d = np.maximum(YY - P['hz'], 0)
    st = curve([(0, 5.4), (2, 4.4), (5, 3.4), (10, 2.6), (20, 2.0), (30, 1.8)], d)
    st = st - 0.035 * np.clip(XX - 14, 0, 50) + 0.6 * np.exp(-((XX - P['sun'][0]) / 12.0) ** 2)
    swell_ = vn(XX / (3.5 + 0.35 * d), YY * 3.7, 1.0, 90)
    st = st + np.where(swell_ > 0.62, 0.9, np.where(swell_ < 0.3, -0.6, 0))
    return np.clip(st + glitter(art, p), 0.8, 9.4)


SHIP = ['......r.........',
        '......kr........',
        '....wwwww.......',
        '...wgwgwgw......',
        '..wwwwwwwwww....',
        'WWWWWWWWWWWWWWWW',
        '.bbbbbbbbbbbbbb.']
SINK = dict(w=('jp_cloth_white', 7.6), W=('jp_cloth_white', 6.4), g=('jp_tile', 2.6), b=('jp_cloth_green', 2.6), r=('jp_paint_red', 6.0), k=('jp_paint_red', 4.0))


def ferry(T, art, p):
    x, foot = int(round(sails(p, START, 18))), PLAN[art]['hz'] + 5
    T.sprite(SHIP, x, foot, SINK)
    # somebody on the open stern deck, who waves back
    T.dot(x + 13, foot - 4, 'jp_skin', 5.0)
    T.dot(x + 13, foot - 3, 'jp_paint_yellow', 6.0)
    T.dot(x + 13, foot - 2, 'jp_paint_yellow', 5.0)
    if p in (31, 0, 1, 2, 3, 4):
        T.dot(x + (14 if p in (31, 2, 3) else 12), foot - 5, 'jp_skin', 6.4)


# ---- the path and its railing

KERB = 57


def path(T, p):
    T.put(YY >= KERB, 'jp_paving', whole(curve([(57, 6.0), (58, 4.0), (60, 3.6), (63, 3.0)], YY), 2))
    T.put((YY == 63), 'jp_cloth_blue', 5.6)
    go = 2 * p
    for i in range(-1, 5):              # joints of the kerb pass with the posts
        T.dot((16 * i + go + 8) % 64, KERB, 'jp_paving', 4.8)


def railing(T, p):
    on = (YY == 52)
    T.put(on, 'jp_steel', 7.0)
    T.put(YY == 55, 'jp_steel', 4.2)
    for i in range(4):
        x = (16 * i + 2 * p + 12) % 64            # timed so that no post stands under the bottle while two hands hold it
        for r in range(53, KERB):
            T.dot(x, r, 'jp_steel', 5.4)


# ---- the riders

WHEEL = ['..ooo..', '.o###o.', 'o#####o', 'o##h##o', 'o#####o', '.o###o.', '..ooo..']
WINK = {'o': ('jp_steel', 0.6), '#': ('jp_paving', 4.6), 'h': ('jp_steel', 7.0)}


def stroke(T, a, b, ink, wide=False):
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1)))
    for i in range(n + 1):
        u, v = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
        T.dot(u, v, *ink)
        if wide:
            T.dot(u + 1, v, ink[0], ink[1] - 0.8)


CRANK = [(-2, 0), (0, 2), (2, 0), (0, -2)]     # the near pedal from the crank's middle: forward, down, back, up


def leg(T, hip, x, phase, ink, shoe, shin=None):
    px, py = x + 8 + CRANK[phase][0], 58 + CRANK[phase][1]
    ay = py - 1
    dx, dy = px - hip[0], ay - hip[1]
    d = min(np.hypot(dx, dy), 7.6)
    a = 3.9
    s = np.sqrt(max(a * a - (d / 2) ** 2, 0))
    nx, ny = dy / max(d, 0.1), -dx / max(d, 0.1)
    if nx > 0:
        nx, ny = -nx, -ny
    knee = (hip[0] + dx / 2 + nx * s, hip[1] + dy / 2 + ny * s)
    stroke(T, hip, knee, ink, True)
    stroke(T, knee, (px, ay), shin or ink, True)
    T.dot(px - 1, py, *shoe)
    T.dot(px, py, *shoe)
    T.dot(px + 1, py, *shoe)


FRAME = ['..bbb............',
         '....f............',
         '....ffffff.......',
         '....ff....f......',
         '...f..f..f.f.....',
         '...f...f.f..f....',
         '...f....ffffff...']


def bicycle(T, x, ink, foot=61):
    """A plain bicycle, 17 pixels long: two equal wheels, a diamond frame, fork and bars. The wheels are a tyre, a soft grey for the turning spokes and a hub, so nothing in them blinks."""
    T.sprite(WHEEL, x, foot, WINK)
    T.sprite(WHEEL, x + 10, foot, WINK)
    T.sprite(FRAME, x, foot - 3, dict(f=ink, b=('jp_steel', 1.4)))


# each rider: the bicycle's first column, colours, hip and shoulder, and a head drawn by hand
HEAD_GIRL = ['..ccc..',
             '.ccccC.',
             'ccccCCC',
             '.sssShh',
             '.sesShh',
             'nssSShh',
             '.smS.hh']
HEAD_WOMAN = ['..cccc..',
              '.ccccCC.',
              'ccccCCCC',
              '.sssShhH',
              '.sesShhH',
              'nsssShhH',
              '.smsSh..']
HEAD_ELDER = ['..cccc..',
              '.ccccCC.',
              'ccccCCCC',
              '.sssShhh',
              '.sesShh.',
              'nsssSS..',
              '.smsS...']
BODY_GIRL = ['..tttT..',
             '..ttttT.',
             '...tttT.',
             '....tttT']
BODY_WOMAN = ['..tttT...',
              '.ttttTT..',
              '..ttttTT.',
              '...ttttT.',
              '....ttttT']
BODY_ELDER = ['..ttttT...',
              '.tttttTT..',
              '.ttttttTT.',
              '.ttttttTT.',
              '..ttttttTT']


def ink(helmet, hair, skin, dark, cloth, h1=6.2, t1=6.0, hd=1.8, td=1.8):
    return dict(c=(helmet, h1), C=(helmet, h1 - hd), h=('jp_hair', hair), H=('jp_hair', hair + 1.8), s=('jp_skin', skin), n=('jp_skin', skin + 0.8), S=('jp_skin', dark), m=('jp_skin', dark - 0.6), e=('jp_hair', 0.0), t=(cloth, t1), T=(cloth, t1 - td))


GIRL = ink('jp_paint_yellow', 2.6, 6.4, 5.0, 'jp_cloth_green', 6.4, 6.4)
WOMAN = ink('jp_cloth_teal', 0.8, 3.6, 2.4, 'jp_cloth_red', 6.4, 6.2)
ELDER = ink('jp_cloth_blue', 8.6, 7.8, 6.2, 'jp_cloth_yellow', 6.4, 6.0)


def pedal(p, late):
    return ((p + late) // 2) % 4


# the bottle goes from the older man to the girl and back: where it is at each pose
HANDOVER = {**{p: 'offer' for p in (8, 9, 20, 21)}, **{p: 'both' for p in (10, 11, 18, 19)}, **{p: 'drink' for p in range(12, 18)}}


WAVE = (31, 0, 1, 2, 3, 4, 5)


def bottle(T, x, y, tip=0):
    """A drinking bottle three pixels high; tip leans its top to the left."""
    T.dot(x - tip, y - 1, 'jp_cloth_white', 8.0)
    T.dot(x, y, 'jp_paint_blue', 7.4)
    T.dot(x, y + 1, 'jp_paint_blue', 6.4)


BONE = 3.7                                     # half an arm, shoulder to elbow and elbow to hand, the same for every rider and in every pose
STOOP = {**{p: 1 for p in (7, 8, 21, 22)}, **{p: 2 for p in (9, 10, 11, 18, 19, 20)}}      # how far the older man leans over his bars to pass the bottle


def arm(T, a, b, cloth, step, hand, more=(1, 0)):
    """A sleeve from the shoulder a over its elbow, which hangs below, to the hand b, two pixels, the second one `more` from the first. The build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far * (1 if dx > 0 else -1)
    bend = (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out
    way = [(np.floor(x0 + (x1 - x0) * i / 8 + 0.5), np.floor(y0 + (y1 - y0) * i / 8 + 0.5)) for (x0, y0), (x1, y1) in ((a, bend), (bend, b)) for i in range(9)]
    for x, y in way[:9]:                       # the upper arm is thicker by its shade
        T.dot(x + (abs(bend[0] - a[0]) < abs(bend[1] - a[1])), y + (abs(bend[0] - a[0]) >= abs(bend[1] - a[1])), cloth, step - 2.4)
    for x, y in way:
        T.dot(x, y, cloth, step)
    T.dot(*b, *hand)
    T.dot(b[0] + more[0], b[1] + more[1], *hand)


def rider(T, x, p, who):
    act = HANDOVER.get(p)
    if who == 'woman':
        hands, ph, hip = ('jp_skin', 4.0), pedal(p, 0), (x + 10, 53)
        legs, dark, shoe, frame = ('jp_denim', 1.6), ('jp_denim', 0.6), ('jp_cloth_white', 7.4), ('jp_cloth_teal', 5.2)
    elif who == 'girl':
        hands, ph, hip = ('jp_skin', 6.8), pedal(p, 1), (x + 10, 54)
        legs, dark, shoe, frame = ('jp_denim', 4.8), ('jp_denim', 2.8), ('jp_cloth_red', 6.0), ('jp_cloth_plum', 5.0)
    else:
        hands, ph, hip = ('jp_skin', 7.8), pedal(p, 2), (x + 10, 53)
        legs, dark, shoe, frame = ('jp_earth', 4.8), ('jp_earth', 2.8), ('jp_timber', 3.0), ('jp_cloth_red', 5.0)
    leg(T, hip, x, (ph + 2) % 4, dark, (shoe[0], shoe[1] - 2))
    bicycle(T, x, frame)
    stroke(T, (x + 9, 54), (x + 12, 54), ('jp_timber', 1.0))
    leg(T, hip, x, ph, legs, shoe)
    grip, dim = (x + 3, 51), (hands[0], hands[1] - 1)       # the bars; the far arm holds them in every pose
    if who == 'woman':
        T.sprite(BODY_WOMAN, x + 4, 53, WOMAN)
        T.sprite(HEAD_WOMAN, x + 3, 48, WOMAN)
        arm(T, (x + 7, 50), grip, 'jp_cloth_red', 7.0, hands)
    elif who == 'girl':
        low = (x + 1, 53)                                # her grip: she is small, so her hand is round the end of the bars, clear of her chin
        if act or p in WAVE:
            arm(T, (x + 7.4, 51.6), low, 'jp_cloth_green', 4.4, dim, (0, -1))
        T.sprite(BODY_GIRL, x + 4, 54, GIRL)
        T.sprite(HEAD_GIRL, x + 2, 50, GIRL)
        sleeve = 'jp_cloth_green', 7.2
        if p in (28, 29, 30):                            # the bell on the bars catches the light as she rings it
            T.dot(x + 1, 51, 'jp_lamp', 7.0 + 1.6 * (p == 29))
        if p in WAVE:                                    # the lifted hand, clear of her face
            row = 48 + (p % 4 < 2)
            arm(T, (x + 5, 52), (x - 1, row), *sleeve, hands, (0, -1))
            T.dot(x - 2, row - (p % 4 < 2), *hands)
        elif act == 'both':                              # she turns her shoulder back to reach it
            arm(T, (x + 9, 52), (x + 15, 51), *sleeve, hands, (1, 0))
        elif act == 'drink':
            tip = 13 <= p <= 16
            bottle(T, x + 1 - tip, 50, -tip)
            arm(T, (x + 7, 52), (x + 1, 52), *sleeve, hands, (-1, 0) if tip else (1, 0))
        else:
            arm(T, (x + 7.4, 51.6), low, *sleeve, hands, (0, -1))
    else:
        far = STOOP.get(p, 0)
        if act in ('offer', 'both'):
            arm(T, (x + 6 - far, 50), grip, 'jp_cloth_yellow', 4.4, dim)
        for r, row in enumerate(BODY_ELDER):
            T.sprite([row], x + 3 - max(0, far - r // 2), 49 + r, ELDER)
        T.sprite(HEAD_ELDER, x + 3 - far, 48, ELDER)
        if act in ('offer', 'both'):
            hold = x - 1 - far
            bottle(T, hold - 1, 51)
            arm(T, (x + 6 - far, 50), (hold, 51), 'jp_cloth_yellow', 7.4, hands)
        else:
            arm(T, (x + 7 - far, 50), grip, 'jp_cloth_yellow', 7.4, hands)


# ---- the gulls: two hand-drawn poses, flying left

GULL = {'up': ['d......d', '.ww..ww.', '...wW...', '..wW....'],
        'level': ['.ww..ww.', 'd..wW..d', '..wW....']}
WINGS = ['up', 'up', 'level', 'level', 'level', 'level', 'level', 'level']


def gulls(T, art, p):
    """One goes ahead of the ferry, low over the water; one hangs on the breeze at the left."""
    legend = dict(w=('jp_cloth_white', 8.0), W=('jp_cloth_white', 5.4), d=('jp_tile', 3.0))
    T.sprite(GULL['level'], int(round(sails(p, START - 19, 9))), PLAN[art]['hz'] + 4 - (p % 8 in (3, 4, 5, 6)), legend)
    a = 2 * np.pi * p / BEATS
    x, y = (17 + 3 * np.sin(a), 12 + 1.5 * np.cos(a)) if art else (1, 15 + 1.5 * np.cos(a))
    T.sprite(GULL[WINGS[(p // 2 + 4) % 8]], int(round(x)), int(round(y)), legend)


def sun(T, art):
    x, y = PLAN[art]['sun']
    d = np.hypot(XX - x, (YY - y))
    glow = T.step + 2.6 * np.exp(-(d / 9.0) ** 1.3)
    T.put(T.isa('jp_apricot'), 'jp_apricot', whole(np.clip(glow, 0, 9.0), 4))
    T.put(d < 2.6, 'jp_apricot', 10)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'jp_apricot', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        sun(T, art)
        islands(T, art)
        B = Tones()
        H = Tones()
        bridge(B, H, art)
        hill(H, art)
        _STILL[art] = T, B, H
    return _STILL[art]


def scene(p, art):
    back, steel, wood = still(art)
    im = np.zeros((N, N, 3))
    T = back.copy()
    wet = (YY >= PLAN[art]['hz']) & ~T.isa('jp_isle')
    T.put(wet, 'jp_sea', whole(sea(art, p), 4))
    T.lay(im)
    foam = wake(art, p)[..., None] * wet[..., None]
    im = im * (1 - foam) + colours('jp_steam', np.full((N, N), 6.6)) * foam
    steel.lay(im)
    B = Tones()
    ferry(B, art, p)
    gulls(B, art, p)
    B.lay(im)
    wood.lay(im)
    F = Tones()
    railing(F, p)
    path(F, p)
    for x, who in ((1, 'woman'), (22, 'girl'), (43, 'elder')):
        F.put((YY == 62) & (XX > x + 2) & (XX < x + 18), 'jp_paving', 1.6)
        rider(F, x, p, who)
    F.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1680 2680 3480 1880 1E80 3C80 1980 2C80 3780 1C80 3280 3A80 1D80 2680 4580 2080 3880 3E80 2257 1872 23C2 2280 2D80 4E80 2280 2F80 4980 2480 5780 4080 2680 3F80 6080 2780 3480 5780 282A 40D5 3FD5 2A80 4380 6480 2A80 9E80 A080 2C80 3980 4980 2C80 3C80 6080 2E80 4780 6880 3080 4180 5B80 3180 4C80 6B80 3380 3E80 4E80 3380 4F80 4200 3480 5080 6E80 3680 2680 2F80 3680 4280 5880 3780 AB80 A780 3880 5480 7280 3A80 4480 5480 3A80 4E80 7480 3D80 5280 6F80 3E80 2B80 2D80 3E80 4B80 6080 3E80 5980 7580 3F80 6680 A480 4080 5680 7280 4080 5A80 4680 4080 7D80 4C80 4280 4480 5880 4380 5980 7580 4480 4680 6B80 458A 5E75 7880 4780 4C80 5C80 4880 6080 8880 4C58 6272 7A8D 4C80 4E80 7480 4D80 6480 7E80 5080 3C80 4080 5280 6980 8180 5287 6778 7D80 5480 5480 6480 5580 7C80 B680 587E 6C7D 80BD 5880 5880 7980 5C80 6E80 8580 5E80 7180 8580 5E80 7280 8880 5E80 7680 9880 5F80 6080 6F80 5F80 7080 8280 6180 5C80 6C80 6280 7880 9080 6280 9E80 5880 62F9 7580 8949 6580 6180 7E80 6680 7580 8580 6680 7880 8D80 6680 CC80 BC80 6880 3680 3080 6880 5080 4880 698A 797A 8A8A 6A80 6A80 7680 6B80 7280 7980 6BD8 7C53 8F53 6C80 7A80 8880 6E80 6480 7480 6F80 7D80 8D80 6F80 9480 C480 70AD 7F90 91AD 7280 6A80 8380 7380 A880 6380 7480 7480 7E80 7480 8180 8F80 74A8 8380 9458 7580 7E80 8880 7680 8580 9780 7780 4080 3380 7A05 86FA 93F0 7A80 8880 9980 7A80 A480 CD80 7C80 6C80 7680 7E80 7480 8880 7E80 8280 8780 7E80 8AD3 987B 7F80 7E80 8480 8080 6480 5080 8280 8980 9180 8326 8E80 9A8D 8480 B380 6E80 878B 914C 9CC7 8880 8580 8680 8880 9A80 A880 8970 9440 A143 8A80 6A80 8D80 8A80 8880 8B80 8A80 8C80 9180 8B80 7480 7880 8DF7 9808 A319 8E80 7E80 8A80 8F80 9480 9B80 9180 8980 8680 91C5 9A80 A5AE 9280 8F80 9080 9480 6380 A380 9580 5680 3980 9680 9780 9A80 9780 7080 8E80 9780 7980 5D80 982C 9F88 A88E 9880 BC80 D780 9A80 7C80 7A80 9A80 8D80 8680 9A80 9380 9080 9DBE A449 ACEA A085 9C75 98A4 A111 A778 AF59 A380 9680 8F80 A480 6080 3C80 A480 7680 9080 A480 9080 8580 A674 AB8F B255 A788 A46E A44B A880 8480 7C80 AA80 7A80 8C80 AB80 9980 8F80 AB80 9F80 9980 AC80 9280 8E80 AD65 B10E B65D AD80 9480 8480 AE80 BB80 BE80 B080 7E80 8880 B180 6E80 4680 B180 AE19 ADE6 B280 A280 9980 B380 9D80 8E80 B480 3080 3680 B480 8C80 7C80 B4B2 B734 BBDB B680 9880 8480 B780 8180 8580 B800 AAFF A380 B880 3080 3280 B980 A580 9880 BB8B BC8F BF49 BBC2 9F74 8F05 BC60 B860 B780 BD80 8580 8180 BD80 9D80 8480 BE80 7B80 4F80 BF80 3A80 3980 C015 B455 AD80 C180 A480 8E80 C249 A992 9880 C380 8980 7D80 C480 A280 8480 C540 C278 C1B0 C609 B16C A280 C780 A880 8E80 CA80 4380 3C80 CA80 8C80 7A80 CB80 8880 5880 CB80 A67B 847B CBE3 B055 9880 CC31 BA58 AD44 CD0F CA57 CA05 CD80 AC80 8E80 D080 9080 7680 D174 B8F4 A280 D280 AB80 8480 D380 B180 8E80 D680 9480 7280 D87E B6D7 96C9 D880 9680 6280 D880 9E80 3280 D964 98D7 7280 D980 B080 8480 D980 B580 8E80 DA95 C80A B680 DAB0 C390 AC80 DC73 D78C D4B1 DC77 C895 C669 DD5B C136 A280 DD80 9D80 7380 DE00 E180 E880 E080 5680 4280 E080 B480 8480 E080 B980 8E80 E15D A30C 7354 E180 D32A C32A E200 BF80 9880 E480 5280 4280 E480 AA80 3580 E680 BD80 8E80 E763 AAD4 7480 E780 B980 8480 E847 CE2A AE2A E880 AE80 7E80 EA72 C514 998D EA80 B080 7880 EC80 7680 5A80 EC80 B580 3C80 EC80 C180 8E80 ECFF E506 DF6B ED80 B580 7B80 EE80 D980 CA80 EEC0 BE80 845F EFB3 EB80 E880 F080 BA80 7E80 F080 BA80 8C80 F080 C480 8B80 F15D D066 A191 F23B C94C 92A2 F2D9 D9AC B2AC F2DD D38F A7C5 F41A CE43 9A94 F492 C3AD 869B F680 D480 A180 F880 C680 9A80 F880 DA80 A880 FA6C E073 B099 FA80 CA80 4E80 FA80 E780 D080 FC80 C680 6880 FC80 CC80 4A80 FD80 D380 5C80 FE2F F480 EAEB FE80 E080 8280 FF80 E380 9D80 FF80 EE80 D280 FF80 EF80 C880'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'goldhour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_apricot', i / 10))) for t in TEXT for i in range(31, 101)) >= 4.55
    skies = {'apricot': [(y, pk.shade('jp_apricot', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
