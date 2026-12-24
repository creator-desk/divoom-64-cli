"""afsluitdijk-headwind: a lone cyclist leans into the wind on the Afsluitdijk, sea on one side and lake on the other, beside a gull that gets no farther than they do; the Netherlands, for 23 April 2029, on a 64x64 LED panel.

The picture. The eye hangs over the lake side of the dike, a little above the rider's head. Everything that runs along the dike runs to one point on the horizon at the left: that is the way ahead, and it is long. From the near side to the far one: the lake, slate blue with level sheens; a foot of stone; a slope of grass; a pale path; grass; stone; and the sea, grey green, with short white crests. The rider is seen from the side, bent from the hip, in a raspberry coat with a yellow scarf that stands straight out behind. One wind blows through all of it, from the left to the right: scarf, hair, coat, grass, crests, spray and clouds.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Both work and neither gets on. The gull beats its wings and stays where it is, the cranks go round and the horizon comes no nearer. A gust runs up the grass toward them. The rider ducks; the gull is pushed back and down until its feet find the wicker basket over the front wheel, and there it folds its wings. It turns round to see whose basket this is. The rider looks back, and smiles, and pedals for two. The next gust gets under the wings and lifts the gull off again, and it beats its way back to its old place in the wind.

How the loop closes. In view. The gull is back in its place with its wings at the pose of frame 0, the cranks have made six whole turns, the ground repeats after what has passed by, and the clouds have come round once.

The face. The same rider two rows lower, with the horizon eleven rows lower and a flatter view of the dike. Clock and date stand in the dark pair on a still sheet of bright cloud: hard white light is the light of this picture, and the dark bank of cloud begins under the date, where the white gull and the rider's head need it. Nothing changes at columns 10-54 above row 28; what races there runs along the bank and over the water.

Facts, each from a page or table that was read. Wikipedia in English and Dutch on the Afsluitdijk: 32 km long, about 90 m broad, its top at 7.25 m above the sea; it runs from Den Oever in North Holland to Zurich in Friesland, the Wadden Sea outside and the IJsselmeer inside; the cycle path beside the motorway is four metres wide. Rijkswaterstaat's page on the works: the dam is being raised, and a new cycle path lies on the Wadden Sea side; its news of October 2026 expects the whole path to open in the third quarter of 2027. KNMI's climate tables for De Kooy near Den Helder, the nearest station with a table that was read: the mean wind in April is 5.3 m/s (1991-2020), 13.8 days of that month reach force 5 and 4.5 days force 6, and the mean direction over the year is 240 degrees, west-southwest (1981-2010). So whoever rides from Friesland to North Holland has the wind in front, the sea at the right hand and the lake at the left, as here. Bike Insights on a Dutch city bicycle: 1147 mm between the axles, 622 mm rims. Wikipedia on ISO 5775: a tyre adds twice its height to the rim, which makes 0.70 to 0.72 m. Wikipedia on the European herring gull: 55 to 67 cm long, 1.25 to 1.55 m across the wings, black wing tips, pink legs, a yellow bill.

Sizes, at about 15.7 px to the metre at the rider. A wheel is 11 px, 0.70 m; 19 px lie between the axles, 1.21 m; the bicycle is 30 px long, 1.91 m. The rider and the bicycle together stand 31 px high. The gull is 14 px from bill to tail in flight, 0.9 m, about a third too long, and 9 px, 0.57 m, when it sits.

Where it departs from them. The rider is some three times too large for the dike, or the sea and the lake would not both fit into the picture: at the rider's scale the whole dam would be more than 1400 px across. The path runs along the top; in life the paths lie lower, on either side of it, and the motorway beside them is left out, as are the sluices and the masts. The rider's head is about twice life size. The gull is of no exact kind; a herring gull has a pale eye, here it is dark so that it reads at one pixel. The basket sits over the front wheel, 8 px long, 0.51 m, and reaches no farther forward than the wheel. The gust that sets the gull down is luck: a wild gull would not often do it.

New for the series here: `lens` (the slope between a pixel and the end of the dike, which decides what lies there), `ground` (noise that repeats, for ground that passes by), `rider`, `basket`, `wheel`, `leg` (thigh and shin of one length on a turning crank) and `arm`, `gull` in seven hand-drawn poses, `sky` with racing clouds or a still sheet, `spray`, `gust`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'afsluitdijk-headwind'
FRAMES, SPEED = 48, 200
META = {"title": "Headwind", "category": "nature",
        "description": "Dead straight to the horizon, sea on one side, lake on the other, and the wind right in front. A cyclist and a gull both work with all their might and get nowhere. A gust sets the gull down in the front basket, and for a while somebody gets a lift. "
                       "#afsluitdijk #cycling #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_greyswell': pk.make_ramp(['#18222E', '#344650', '#5A7078', '#8CA0A0', '#C4CEC8', '#F6F8F0']),
    'nl_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'nl_hardlight': pk.make_ramp(['#4A6284', '#7E98B4', '#B0C2D0', '#DAE2E2', '#F6F6EE', '#FFFFFA']),
    'nl_diketurf': pk.make_ramp(['#1A2E30', '#385242', '#667C50', '#9CA66E', '#D2CE9E', '#F6F0D6']),
    'nl_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    'nl_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'nl_rosebloom': pk.make_ramp(['#3A0C2A', '#7C1C44', '#C23E62', '#EC7C8E', '#FCBABA', '#FFEEE6']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('nl_hardlight',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def stack(T, B, dx=0, dy=0):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step."""
    on = B.step >= 0
    m = shifted(on, dx, dy)
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if k.any():
            T.put(k, n, np.where(m, np.roll(B.step, (dy, dx), (0, 1)), 0))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The joint of a limb of two equal bones between its two ends; the build stops when the end is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the lie of the land: everything that runs along the dike runs to one point on the horizon at the left, the way ahead.
# m: the slope on the screen of each edge along it, from the horizon down: sea | stone foot | grass | path | grass | stone foot | lake
PLAN = {True: dict(hy=29, xv=3, dx=2, dy=-1, m=(.31, .37, .53, .96, 1.75, 2.15)),
        False: dict(hy=40, xv=3, dx=2, dy=1, m=(.19, .24, .36, .68, 1.30, 1.6))}
WAY = 12                                                                      # so many cells of the ground pass by in one loop, and the ground repeats after them


def ground(x, y, scale, period, seed):
    """Smooth noise like vn that repeats after `period` cells along x."""
    fx, fy = x / scale, y
    x0, y0 = np.floor(fx), np.floor(fy)
    u, v = fx - x0, fy - y0
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    a, b, c, d = (_hash(np.mod(x0 + i, period), y0 + j, seed) for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)))
    return (a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v


def lens(art):
    """Columns right of the point where the dike ends, rows under the horizon, and the slope between them."""
    P = PLAN[art]
    x, y = XX + .5 - P['xv'], YY + .5 - P['hy']
    return x, y, np.where(x > 0, y / np.maximum(x, .5), 99)


def runs(mask, on):
    """Only level runs of three pixels and more: no lone dots."""
    mask = mask & shifted(mask, 1, 0) & shifted(mask, -1, 0)
    return on & (mask | shifted(mask, 1, 0) | shifted(mask, -1, 0))


# ---- the sky. In the art version torn clouds race over; on the face the text stands on a still sheet of bright cloud
CLOUDS = [(6, 3, 17, 3.4), (18, 6, 9, 2.6), (45, 10, 15, 3.6), (57, 7, 8, 3.0), (74, 3, 12, 2.8), (88, 14, 13, 2.8), (24, 17, 11, 2.4), (62, 19, 12, 2.0)]      # middle, half width, half height
LOOP = 96                                                                     # the clouds come round after so many columns


def sky(T, art, p):
    hy = PLAN[art]['hy']
    if art:
        S = np.full((N, N), 1.5) + .5 * (YY < 5)
        for i, (cx, cy, w, h) in enumerate(CLOUDS):
            d = np.mod(XX + .5 - cx - 3 * p + LOOP / 2, LOOP) - LOOP / 2
            wob = 1 + .22 * np.sin(d / 2.3 + i) + .16 * np.sin(d / 1.1 + 2 * i)
            r = np.hypot(d / w, (YY + .5 - cy) / (h * np.where(YY + .5 < cy, wob, .6)))
            S = np.where(r < 1, np.maximum(S, 2.2), S)
            S = np.where(r < .8, np.maximum(S, 3.0), S)
            S = np.where((r < .62) & (YY + .5 < cy + .5), np.maximum(S, 4.0), S)
            S = np.where((r < .44) & (YY + .5 < cy), np.maximum(S, 5.6), S)
        T.put(YY < hy, 'nl_hardlight', S)
    else:
        T.put(YY < hy, 'nl_hardlight', whole(np.interp(YY, [0, 12, 25, 28], [2.4, 2.4, 2.8, 3.0]), 4))
    # low over the horizon a dark bank, calm behind the gull and the rider's head; heaps of unequal size stand in it, lean with the wind and lose their undersides in it
    up = hy - YY - .5                                                         # rows above the horizon
    for cx, w, h, foot in HEAPS:
        lean = XX + .5 - cx - .9 * np.maximum(up - foot, 0)
        wob = 1 + .16 * np.sin(lean / 1.7 + cx) + .10 * np.sin(lean / .8 + 2 * cx)
        r = np.hypot(lean / w, (up - foot) / (h * wob))
        for size, tone in ((1, 2.8), (.78, 3.6), (.5, 4.8)):
            on = (r < size) & (up > foot - 1) & (YY < hy)
            on &= (tone < 4) | (up > foot + .3 * h)
            T.put(runs(on, on), 'nl_hardlight', tone if art else tone + .4)
    top = 6.2 + .7 * np.sin(XX / (13 if art else 15) + 1.2) + (.4 * np.sin(XX / 5.1) if art else -.3)
    n = ground((XX - 2 * p) / 8, YY / 2.6 + 3, 1.0, 8, 41)
    T.put((up > 0) & (up < top + 1), 'nl_hardlight', 1.0)
    T.put((up > 0) & (up < top), 'nl_gatesteel', whole(np.interp(up, [.5, 1.5, 2.5, 4.5], [5.2, 4.6, 4.0, 3.2]) + np.where(n > .62, .5, 0), 2))


HEAPS = [(3, 7, 2.6, 7), (29, 15, 2.2, 6), (51, 9, 5.4, 6), (61, 5, 2.6, 6)]        # middle, half width, height, and the rows of haze under it


def gust(p):
    """Where along the picture the gust stands at pose p, or None: it runs from the way ahead to us."""
    for start in GUSTS:
        if 0 <= p - start < 5:
            return [8, 20, 36, 54, 72][p - start]
    return None


GUSTS = (9, 21)


def land(T, art, p):
    P = PLAN[art]
    M, hy = P['m'], P['hy']
    x, y, m = lens(art)
    low = YY >= hy
    # the lake: slate, smooth, long level sheens
    n = ground((XX - p) / 8, YY * .8, 1.0, 4, 3)
    T.put(low, 'nl_slatewater', whole(np.interp(y, [0, 6, 30], [4.6, 3.8, 3.0]) + .8 * (n > .62), 2))
    # the sea: grey, steep, short white crests that run with the wind
    sea = low & (x > 0) & (m < M[0])
    k = np.floor(y / 2)
    run = ground((XX - 2 * p + 9 * k) / (8 / 3), k * 1.0, 1.0, 24, 9)
    row = np.mod(y, 2) < 1
    T.put(sea, 'nl_greyswell', whole(2.4 + 1.8 * ground((XX - 2 * p) / 6.4, y * .9, 1.0, 10, 5), 2))
    white = sea & row & (run > .62) & (y > 1)
    face = box(28 + P['dx'], 27 + P['dy'], 41 + P['dx'], 38 + P['dy'])        # nothing bright lies before the rider's face
    white &= ~face & ~box(30 + P['dx'], 37 + P['dy'], 46 + P['dx'], 45 + P['dy'])
    T.put(shifted(white, 1, 1) & sea & ~face, 'nl_greyswell', 4.6)
    T.put(runs(white, sea) & ~face, 'nl_greyswell', 8.0)
    # the dike
    t = 60 / np.maximum(x, .7)
    move = WAY * p / BEATS
    near = np.clip((x - 6) / 16, 0, 1)
    edge = m * (1 + .10 * near * (ground(t * 5 + move, 0 * x, 1.0, WAY, 11) - .5))
    g = (ground(t * 2.5 + move / 2, m * 20, 1.0, WAY // 2, 13) - .5) * near   # long in the wind's direction, narrow across it: grass that lies flat
    fine = (ground(t * 5 + move, m * 44, 1.0, WAY, 17) - .5) * near
    wind = gust(p)
    glow = 0 if wind is None else .9 * np.clip(1 - np.abs(XX - wind) / 9, 0, 1)
    for i, (name, tone, a, b) in enumerate((('nl_hardstone', 2.6, 0, 1.6), ('nl_diketurf', 3.6, 1.0, 1.0), ('nl_hardstone', 5.4, .7, 0), ('nl_diketurf', 4.4, 1.9, .9), ('nl_hardstone', 3.4, 0, 2.0))):
        T.put(low & (x > 0) & (edge >= M[i]) & (edge < M[i + 1]), name, whole(tone + a * g + b * fine + (glow if 'turf' in name else 0), 2))
    # long grass at the near edge of the path, laid flat by the wind
    for j in range(9):
        tj = np.mod(j * WAY / 9 + .3 * np.sin(5 * j) - move, WAY) / 5
        if tj < .7:
            continue
        gx = 60 / tj
        gm = M[3] * (1.06 + .42 * np.mod(j * .618, 1))
        px, py, s = P['xv'] + gx, hy + gm * gx, gx / 40
        if s < .35:
            continue
        flat = 5 if wind is None else 6
        for q, (lx, ly) in enumerate(((flat, -1.6), (flat - 1, -.6), (flat + 1, -2.4))):
            T.put(along((px, py), (px + lx * s, py + ly * s), .5) & (y > 0) & (m > M[3]) & (m < M[4]), 'nl_diketurf', 7.2 - .8 * q)


def spray(T, art, p):
    """Where a crest strikes the stone foot on the sea side it bursts, and the wind tears it away to the right."""
    P = PLAN[art]
    for x0, start, size in ((59, 7, 1.2), (57, 15, .9), (58, 21, 1.2), (60, 29, .9)):
        q = np.mod(p - start, BEATS)
        if q > 4:
            continue
        y0 = P['hy'] + P['m'][0] * (x0 - P['xv'])
        for i in range(9):
            a = .5 + .28 * i
            w = [.5, 1, 1.35, 1.6, 1.8][q]
            sx = x0 + size * (1.2 * (i - 4) * .8 + 2.6 * w * w * (.4 + .1 * i))
            sy = y0 - size * (5.2 * np.sin(a) * w * (1 - .33 * w) * (.6 + .4 * np.sin(7 * i)) ** 1)
            T.put(along((sx, sy), (sx + [.4, .8, 1.2, 1.6, 1.6][q], sy), [.8, .7, .6, .5, .5][q]) & (YY < y0 + 1), 'nl_greyswell', [8.6, 8, 7, 6, 5][q])


# ---- rider and bicycle, in their own coordinates; the ground is under row 59
REAR, FRONT, R = (53.5, 54.5), (34.5, 54.5), 5.5                              # the middles of the wheels and their radius
CRANK, TURN = (45.4, 55.0), 2.6                                               # the bottom bracket and the length of a crank
HIP, NECK, GRIP = (49.0, 42.4), (41.0, 36.6), (36.4, 43.0)
THIGH, BONE = 7.4, 4.7                                                        # thigh and shin; upper arm and forearm
PEDALS = 6                                                                    # turns of the cranks in one loop
ARMS, LEGS = {}, {}
FRAME = ('nl_cloth_teal', 5.0)


def wheel(T, c, a):
    r = np.hypot(XX + .5 - c[0], YY + .5 - c[1])
    ring = (r <= R) & (r > R - 1.2)
    T.put(ring, 'nl_blackiron', 1.6)
    q = np.angle(np.exp(1j * (np.arctan2(YY + .5 - c[1], XX + .5 - c[0]) - a)))
    T.put(ring & (np.abs(q) < .3), 'nl_gatesteel', 2.4)                      # a glint that goes round
    T.put(r < .8, 'nl_hardstone', 7)


def leg(T, a, dim):
    """Thigh and shin of one length from the hip to the ankle over the pedal; the shoe stands on the pedal."""
    ped = (CRANK[0] + TURN * np.cos(a), CRANK[1] + TURN * np.sin(a))
    ank = (ped[0] + 1.0, ped[1] - 1.8)
    knee = elbow(HIP, ank, THIGH, 1)
    LEGS.setdefault('far' if dim else 'near', set()).add(round(float(np.hypot(knee[0] - HIP[0], knee[1] - HIP[1]) + np.hypot(ank[0] - knee[0], ank[1] - knee[1])), 1))
    T.put(along(CRANK, (CRANK[0] + .7 * (ped[0] - CRANK[0]), CRANK[1] + .7 * (ped[1] - CRANK[1])), .5), 'nl_blackiron', 3)
    T.put(along(HIP, knee, 1.6), 'nl_denim', 4.8 - dim)
    T.put(along(knee, ank, 1.25), 'nl_denim', 4.4 - dim)
    x, y = int(np.floor(ped[0])), int(np.floor(ped[1])) - 1
    T.put(box(x - 2, y, x + 1, y) | box(x, y - 1, x + 1, y - 1), 'nl_hullwhite', 7.4 - 3.1 * dim)


def arm(T, who, a, c, cloth, skin):
    """An arm of two bones of one length from the shoulder to the grip: a sleeve, and a hand wider than the wrist."""
    e = elbow(a, c, BONE, -1)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    T.put(along(a, e, 1.15), cloth[0], cloth[1])
    T.put(along(e, c, .95), cloth[0], cloth[1] - .4)
    x, y = int(np.floor(c[0])) - 1, int(np.floor(c[1])) - 1
    T.put(box(x - 1, y, x + 1, y + 1) | box(x - 1, y + 2, x, y + 2), skin[0], skin[1])      # the fingers close round the bar


COAT = 'nl_rosebloom'
FACE = {'work': ['...hhhh....',
                 '..hhHHhhhh.',
                 '..sshhHHhhh',
                 '..seshhhh..',
                 '.nssssh.hh.',
                 '..msssh....',
                 '..ssss.....'],
        'blown': ['...hhhh.hh.',
                  '..hhHHhhhhh',
                  '..sshhHHhh.',
                  '..seshhhhhh',
                  '.nssssh....',
                  '..msssh....',
                  '..ssss.....'],
        'glad': ['...hhhh....',
                 '..hhHHhhhh.',
                 '..sshhHHhhh',
                 '..seshhhh..',
                 '.nssssh.hh.',
                 '..mmssh....',
                 '..ssss.....']}
HEAD = dict(h=('nl_hair', 1.2), H=('nl_hair', 2.8), s=('nl_skin', 6.0), n=('nl_skin', 6.7), m=('nl_skin', 4.9), e=('nl_hair', 0))


def basket(T):
    """A shallow wicker basket over the front wheel, no longer than the wheel reaches, on a stay that slants down to the hub."""
    T.put(along((30.2, 48.4), (FRONT[0] - .6, FRONT[1] - .6), .5), 'nl_blackiron', 3.4)
    T.put(box(29, 46, 36, 46), 'nl_marshstraw', 6.6)                          # the rim
    T.put(box(29, 47, 36, 48), 'nl_marshstraw', np.where((YY < 48) & (XX % 2 < 1), 4.6, 3.4))
    T.put(box(29, 48, 29, 48) | box(36, 48, 36, 48), 'nl_marshstraw', 2.4)


def rider(T, p):
    T.put(box(32, 60, 55, 60) | box(36, 61, 52, 61), 'nl_hardstone', 3.6)     # the hard shadow under them, on the path
    a = -2 * np.pi * PEDALS * p / BEATS                                       # riding to the left, cranks and wheels go round against the clock
    windy = gust(p) is not None
    flap = np.sin(2 * np.pi * p / 4)
    arm(T, 'far', (NECK[0] - 1.6, NECK[1] + 1.4), (GRIP[0] - .4, GRIP[1]), (COAT, 2.6), ('nl_skin', 4.8))
    leg(T, a + np.pi, 1.8)
    for c in (REAR, FRONT):
        wheel(T, c, a)
    head = (38.0, 45.8)
    for u, v in ((REAR, CRANK), (CRANK, (48.8, 45.6)), (CRANK, (37.6, 47.4)), (REAR, (48.4, 47)), (head, FRONT), (head, (37.2, 44.4))):
        T.put(along(u, v, .6), *FRAME)
    T.put(along((47.4, 44.6), (52.4, 44.2), .8), 'nl_blackiron', 1.6)         # saddle
    basket(T)
    T.put(box(34, 44, 38, 44), 'nl_blackiron', 1.6)                           # the handlebar, under both fists
    leg(T, a, 0)
    back = along(HIP, (NECK[0] + 1.8, NECK[1] + 2.0), 2.9)
    T.put(along((49.5, 42), (55.0, 43.2 + .8 * flap), 1.5), COAT, 3.2)        # the coat's tail, blown out behind the saddle
    T.put(back, COAT, 4.2)
    T.put(back & ~shifted(back, 0, 1), COAT, 6.4)
    tip = 1.0 if windy else 1.7                                               # the scarf: a wave runs out along it, flatter in a gust
    y = 35
    for q in range(11):
        want = np.round(34.9 - .10 * q + tip * (q / 10) * np.sin(2 * np.pi * (q / 14 - p / 4)))
        y = y + np.clip(want - y, -1, 1)                                      # never more than one row a column, so that it hangs together
        T.put(box(43 + q, y, 43 + q, y), 'nl_amber', 5.6)
        T.put(box(43 + q, y + 1, 43 + q, y + 1), 'nl_amber', 4.0 if q < 10 else 5.0)
    T.put(box(38, 36, 43, 36) | box(41, 35, 43, 35), 'nl_amber', 5.6)
    T.put(box(39, 37, 42, 37), 'nl_amber', 3.6)
    T.put(box(47, 45, 52, 45), 'nl_blackiron', 1.6)                           # the saddle's edge under the coat
    T.sprite(FACE['glad' if 15 <= p <= 20 else 'blown' if windy or p % 4 < 2 else 'work'], 32, 36 if windy else 35, HEAD)
    arm(T, 'near', (NECK[0] + 1.0, NECK[1] + 2.4), GRIP, (COAT, 5.8), ('nl_skin', 6.4))


# ---- the gull. W white, w shade below, t tail, G lit grey, g grey, f the far wing, k black tip, y bill, e eye, o feet. Row and column 0 stand at the same spot of the bird in every pose of flight
GULL = {'up': (-7, ['..........kk..',
                    '......k..kGk..',
                    '......fk.GGg..',
                    '......ffGGGg..',
                    '......ffGGg...',
                    '.WWW..fGGGg...',
                    'yWeWW.GGGg....',
                    '..WWWWGGgWWWtt',
                    '...wwwwwwww...']),
        'mid': (-3, ['.........kk...',
                     '.......ffk....',
                     '......fff.....',
                     '.WWW.fGG......',
                     'yWeWWGGGg.....',
                     '..WWWWGGGgWWtt',
                     '...wwwwGGGgw..',
                     '........GGGkk.',
                     '..........kkk.']),
        'down': (0, ['.WWW..........',
                     'yWeWW.........',
                     '..WWWGGGgWWWtt',
                     '...wwGGGGgw...',
                     '......GGGGg...',
                     '.......GGGgk..',
                     '.........gkkk.',
                     '...........kk.']),
        'back': (-5, ['.........kkk..',
                      '......k.GGk...',
                      '......fkGGg...',
                      '.WWW..fGGg....',
                      'yWeWW.GGGg....',
                      '..WWWWGGgWW...',
                      '...wwwwwwWWt..',
                      '.....o.o..tt..']),
        'fold': (-3, ['........kk....',
                      '.WWW.GGgk.....',
                      'yWeWWGGgg.....',
                      '..WWWGGGgww...',
                      '...WWWWwwwtt..',
                      '....wwww......',
                      '....o.o.......']),
        'sit': (0, ['.WWW.......',
                    'yWeWW......',
                    '..WWWGGg...',
                    '..WWGGGGk..',
                    '..wWWGGgg..',
                    '...wwwwt...',
                    '.....o.o...']),
        'look': (0, ['...WWW.....',
                     '...WeWy....',
                     '..WWWW.....',
                     '..WWWGGg...',
                     '..WWGGGGk..',
                     '..wWWGGgg..',
                     '...wwwwt...',
                     '.....o.o...'])}
PLUME = dict(W=('nl_hullwhite', 9.4), w=('nl_hullwhite', 5.2), t=('nl_hullwhite', 7.6), G=('nl_gatesteel', 7.4), g=('nl_gatesteel', 6.0), f=('nl_gatesteel', 5.6), k=('nl_hair', .8), y=('nl_amber', 5.4), e=('nl_hair', .4), o=('nl_skinrose', 5.4))
BEAT = ('up', 'mid', 'down', 'mid')
# where the gull is, as shares of the way from its place (0, 0) to the basket (1, 1), across and down, and how it holds itself; None: the wings beat on
TRIP = {0: (0, 0, None), 9: (.08, 0, None), 10: (.21, .15, 'back'), 11: (.42, .6, 'back'), 12: (.72, .9, 'fold'), 13: 'sit', 15: 'look', 19: 'sit',
        22: (.68, .8, 'fold'), 23: (.40, .3, 'back'), 24: (.37, 0, None), 25: (.34, 0, None), 26: (.30, 0, None), 27: (.25, 0, None), 28: (.18, 0, None), 29: (.12, 0, None), 30: (.07, 0, None), 31: (0, 0, None)}


def gull(T, art, p):
    P = PLAN[art]
    x0, y0, x1, y1 = 11, P['hy'] - (4 if art else 5), 24 + P['dx'], 40 + P['dy']                                                              # its head in its place, and when it sits
    was = at_pose(TRIP, p)
    if isinstance(was, str):
        T.sprite(GULL[was][1], x1, 45 + P['dy'], PLUME)
        return
    fx, fy, how = was
    off, rows = GULL[how or BEAT[p % 4]]
    bob = 0 if how else (1, 0, -1, 0)[p % 4]
    T.sprite(rows, x0 + np.round(fx * (x1 - x0)), y0 + np.round(fy * (y1 - y0)) + bob + off + len(rows) - 1, PLUME)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art, p)
    land(T, art, p)
    spray(T, art, p)
    B = Tones()
    rider(B, p)
    stack(T, B, PLAN[art]['dx'], PLAN[art]['dy'])
    gull(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'headwind')


if __name__ == '__main__':
    skies = {'cloud sheet': [(y, pk.shade('nl_hardlight', s)) for y, s in ((0, 2.4), (12, 2.6), (25, 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
