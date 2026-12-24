"""tulip-heading: a grower's machine clips the flowers off a tulip bed and leaves one standing for the hare that follows it; the bulb fields of the Netherlands, for 25 April 2028, on a 64x64 LED panel.

The picture. Broad beds of red and yellow tulips, with a violet one far off, run away to the right over flat land to one point on the horizon, under a big blue sky with white clouds. A narrow machine on tall thin wheels stands over a red and yellow bed and rolls along it. Before its low cutting bar the bed is in flower; behind it there are only leaves, and red and yellow petals tumble into the furrow and lie there. A brown hare sits up on the grass beside the furrow, behind the machine and outside its track. The shadow of a cloud slides over the far beds.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The driver looks round at the hare, pulls a lever, the bar goes up for a moment and one pale pink tulip, a stray in the red and yellow, is left standing. The hare lopes along after the machine, sits up, and is there when the tulip comes past the wheel. It sniffs, bites the stem, sits up with the flower in its mouth and eats it bite by bite, and the driver raises a hand. Then it lopes after the machine again and sits up to watch. It knows how this goes.

How the loop closes. The view travels with the machine, so there is always a clipped field behind the bar and a flowering one before it, and nothing that was cut comes back. Petals and tulip are carried out of sight by the ground; the tulip is eaten in view. Every pattern on the ground repeats after 4.5 metres, which is what the machine drives in one loop. The hare falls back while it sits and makes it up with three short runs. In the art version each cloud drifts to the place of the next and takes its shape.

The face. The same picture four rows lower. The clock and the date stand on open blue sky with the dark text pair, and nothing changes at columns 10-54 above row 28: there the clouds stand still at the two edges.

Facts, each from a page that was read. Colorblends on the topping of tulips: the machine looks like a lawn mower on stilts, the blades are set as low as possible without harming the leaves, the leaves then feed the bulb, and growers first take out plants of the wrong variety, hence the stray. Robotics and Automation News: topping also takes away petals that could rot and spread disease. Bloembollenvisie, 8 April 2010: tulip beds 1.80 m wide. The Royal Horticultural Society: Tulipa 'Apeldoorn' stands to around 55 cm. Boom in Business, a trade journal, on portal tractors: 2.10 to 2.50 m free height, to 3 m on request. The Mammal Society: a brown hare is 52 to 59 cm long, with very long black-tipped ears and amber eyes. Wildlife Online: its ears are about 8 to 10 cm long.

Sizes. The eye is 2.8 m above the ground. At the machine's rear wheel that gives 8 px to the metre, at the driver 7, at the hare 11. From the ground to the driver's crown 23 px, 3.2 m; the beam 14 px, 1.8 m; a near wheel 8 px, 1.0 m; the tulips in the beds half a metre.

Where it departs from them. No page with the measures of a topping machine was found: its height is that of a portal tractor. The bed under it is 2.9 m wide instead of 1.80 m, and the machine is long, 5 m between the wheels, so that the bar and the clipped bed can be seen. The hare is about three times life with its ears, the driver's head four times, the one tulip two and a half times, or they could not be read. Blades are not shown; the bar is a closed guard. A real driver would not leave a tulip.

Set here for the series: the dark pair on nl_bigsky; `land` and `spot` (a level field seen in true perspective, moving under the eye), `cells`, `fallen`, `tumbling`, `tulips`, `wheel`, a soft rim for drifting clouds, and the hare in four poses.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tulip-heading'
FRAMES, SPEED = 48, 200
META = {"title": "Heading the Tulips", "category": "nature",
        "description": "Late April in the bulb fields: a tall narrow machine rolls down the stripes and clips off the flowers, and red and yellow petals tumble into the furrow behind it. A hare sits up to watch. The driver looks round, lifts the bar for a moment, and one tulip is left standing. The hare has been counting on that. "
                       "#tulips #hare #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'nl_bigcloud': pk.make_ramp(['#44587E', '#7286A6', '#A4B2C4', '#D2D8DA', '#F2F0E6', '#FFFEF6']),
    'nl_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'nl_tulipleaf': pk.make_ramp(['#0C2632', '#1C4E48', '#3A7E5C', '#7AAE7E', '#BCD8A8', '#F0F6DA']),
    'nl_punshade': pk.make_ramp(['#0A2226', '#18443A', '#3A6E46', '#74A05C', '#BCD086', '#F4F6CC']),
    'nl_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('nl_bigsky',)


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


def stack(T, B, dx=0, dy=0):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step."""
    on = B.step >= 0
    m = shifted(on, dx, dy)
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if k.any():
            T.put(k, n, np.where(m, _slid(B.step, dx, dy), 0))


def _slid(a, dx, dy):
    return np.roll(a, (dy, dx), (0, 1))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the lie of the land. All beds run to one vanishing point far to the right, on the horizon; the view travels with the machine.
VX, F = 110.0, 60.0                                                           # the vanishing point's column, the lens
EYE = 2.8                                                                     # metres from the ground to the eye
CX = 32.0
TURN = np.arctan((VX - CX) / F)
LOOP = 4.5                                                                    # metres driven in one loop; every pattern on the ground repeats after so many
STEP = LOOP / BEATS
PLAN = {True: dict(hy=27, sky=[(0, 3.6), (10, 4.3), (21, 5.8), (28, 7.0)]), False: dict(hy=31, sky=[(0, 4.6), (12, 5.0), (25, 6.0), (31, 6.8)])}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(k for k in table if k <= p)]


def land(x, y, hy, high=0.0):
    """Where the line of sight through a pixel meets a level plane `high` metres over the ground: metres along the beds and across them (nearer is smaller)."""
    z = F * (EYE - high) / np.maximum(y + .5 - hy, .02)
    u = (x + .5 - CX) * z / F
    return u * np.sin(TURN) + z * np.cos(TURN), z * np.sin(TURN) - u * np.cos(TURN)


def spot(s, t, hy, high=0.0):
    """The panel's column and row of a point s metres along and t across, `high` metres up, and the pixels to a metre there."""
    z = s * np.cos(TURN) + t * np.sin(TURN)
    u = s * np.sin(TURN) - t * np.cos(TURN)
    return CX + F * u / z, hy + F * (EYE - high) / z, F / z


def across(r):
    """Metres across for a line that drops r rows per column from the vanishing point."""
    return EYE * np.cos(TURN) / r


# the beds from near to far: metres across, ramp, step; between them leaf and bare furrows
NEAR = across(.42)
SPLIT = across(.60)                                                           # the nearest bed: red, then yellow at our feet
PATH = (across(.42), across(.314))
FURROW = (across(.314), across(.29))
BED = (across(.29), across(.195))
HALF = across(.236)
DONE = (across(.19), across(.108))
FAR = [(across(.104), across(.081), 'nl_tulipred', 4.6), (across(.078), across(.063), 'nl_tulipyellow', 4.4), (across(.060), across(.040), 'nl_tulippink', 2.6),
       (across(.038), across(.030), 'nl_tulipyellow', 5.0), (across(.028), across(.019), 'nl_tulipred', 5.0)]
BAR = 6.50                                                                    # metres along the beds to the cutting bar
LONE, TAKEN = 2, 24                                                           # the pose in which one tulip passes under the lifted bar, and the pose in which the hare takes it
ROW = across(.275)                                                            # how far across it stands
RUN = across(.325)                                                            # and where the hare sits


def cells(s, t, along_, across_, seed):
    return _hash(np.floor(np.mod(s, LOOP) / along_), np.floor(t / across_), seed)


def ground(T, art, p):
    """Beds in flower before the bar, clipped ones behind it."""
    hy = PLAN[art]['hy']
    go = STEP * p
    below = YY >= hy
    s, t = land(XX, YY, hy)
    fine = np.clip((YY - hy) / 14, 0, 1)                                      # far off everything is one even tone
    T.put(below, 'nl_tulipleaf', whole(2.6 + 1.0 * fine * (cells(s + go, t, .3, .35, 4) - .5), 2))
    # bare soil in the wheel's furrow, grass on the path
    T.put(below & (t > FURROW[0]) & (t < FURROW[1]), 'nl_haywood', whole(2.6 + .8 * (cells(s + go, t, .25, .3, 5) - .5), 2))
    T.put(below & (t > PATH[0]) & (t <= PATH[1]), 'nl_elmgreen', whole(2.7 + 1.0 * (cells(s + go, t, .15, .5, 6) - .5), 2))
    # leaves, a hand high: clipped beds
    s, t = land(XX, YY, hy, .22)
    for a, b in (BED, DONE):
        on = below & (t > a) & (t < b)
        n = cells(s + go, t, .1875, .30, 7)
        T.put(on, 'nl_tulipleaf', whole(3.3 + (1.5 * (n - .5) + .5 * (cells(s + go, t, .375, .6, 9) - .5)) * fine, 2))
        T.lift(on & (n > .86) & (fine > .6), .5)                             # the pale ends of clipped stems
        T.lift(on & (np.abs(t - (a + .42 * (b - a))) < .12) & (fine > .3), -.8)
    # flowers, half a metre high
    s, t = land(XX, YY, hy, .5)
    for a, b, name, step in FAR:
        T.put(below & (t > a) & (t < b), name, whole(step + .9 * fine * (cells(s + go, t, .375, .5, 11) - .5), 2))
    ahead = below & (s > BAR) & (t > BED[0]) & (t < BED[1])
    n = cells(s + go, t, .25, .42, 12)
    T.put(ahead & (t >= HALF), 'nl_tulipred', whole(4.6 + 1.6 * (n - .5), 2))
    T.put(ahead & (t < HALF), 'nl_tulipyellow', whole(4.6 + 1.6 * (n - .5), 2))
    T.lift(below & T.isa('nl_tulipred', 'nl_tulipyellow') & ahead & (t < BED[0] + .22), -1.0)


PETALS = [('nl_tulipred', 5.2), ('nl_tulipyellow', 5.4), ('nl_tulipred', 6.2), ('nl_tulipyellow', 6.6), ('nl_tulipred', 4.6), ('nl_tulipyellow', 5.0)]


def fallen(T, art, p):
    """Petals lying in the furrow behind the bar. None where the bar was up, and none between the clipped plants: a red dot there comes to stand at the hare's mouth."""
    hy = PLAN[art]['hy']
    x0, y0, how = stand(art, p)
    mx, my = next((x0 + row.index('n'), y0 - len(POSES[how]) + 1 + j) for j, row in enumerate(POSES[how]) if 'n' in row)
    for i in range(44):
        t = FURROW[0] + (FURROW[1] - FURROW[0]) * (-.3 + 1.2 * _hash(i, 1, 31))
        born = _hash(i, 2, 31) * LOOP                                         # metres since pose 0 at which it came down
        s = BAR - .55 - np.mod(STEP * p - born, LOOP)
        if -.6 < np.mod(born - STEP * LONE + LOOP / 2, LOOP) - LOOP / 2 < .1:
            continue
        x, y, k = spot(s, t, hy)
        name, step = PETALS[i % 6]
        x, y = int(np.floor(x)), int(np.floor(y))
        if i % 2 == 0 and mx - 5 <= x <= mx + 2 and my - 2 <= y <= my + 5:   # no red one at the hare's mouth
            continue
        T.dot(x, y, name, step)
        if k > 6.5:
            T.dot(x + 1, y, name, step + .6)


def tumbling(T, art, p):
    """Petals on their way down from the bar, each two pixels, red and yellow by turns; none while the bar is up."""
    dy = PLAN[art]['hy'] - 31
    for i in range(9):
        q = (p + i) % 4                                                       # four poses in the air
        if at_pose(LIFT, (p - q) % BEATS):
            continue
        name, step = PETALS[(i + i // 4 + (p - q) // 4) % 6]
        x = 41.6 - 1.8 * (i % 3) - (.6 + .7 * _hash(i, 3, 33)) * q
        y = 47.0 - .5 * (i % 3) + (0, 0, 2.2, 5.0)[q] + 1.6 * _hash(i, 4, 33)
        x, y = int(np.floor(x)), int(np.floor(y)) + dy
        flat = (q + i) % 2
        T.dot(x, y, name, step + .8)
        T.dot(x + (1 if flat else 0), y + (0 if flat else 1), name, step)


ONE = {'small': ['Y.y', 'YYy', 'yYy', '.g.', '.g.', 'gg.', '.g.'],
       'large': ['Y.Y.y', 'YYYyy', 'YYYyy', 'yYyy.', '..g..', '..g..', 'g.g..', '.gg.g', '..gg.', '..g..']}
FLOWER = dict(Y=('nl_tulippink', 8.4), y=('nl_tulippink', 7.0), g=('nl_tulipleaf', 6.8))


def lone(T, art, p):
    """The one tulip that was left standing: the ground carries it back to the hare."""
    if not LONE <= p < TAKEN:
        return
    x, y, _ = spot(BAR - STEP * (p - LONE), ROW, PLAN[art]['hy'])
    rows = ONE['small' if x > 32 else 'large']
    T.sprite(rows, round(x) - len(rows[0]) // 2, round(y), FLOWER)


CUP = {3: ['r.r', 'Rrr', 'Rrr', '.d.'], 4: ['r.rr', 'RRrr', 'RRrr', 'rrrd', '.dd.'], 5: ['r.r.r', 'RRrrr', 'RRrrr', 'rRrrd', '.rrd.']}


def tulips(T, art, p):
    """The nearest bed, its flowers one by one; row by row from far to near."""
    hy = PLAN[art]['hy']
    go = STEP * p
    s, t = land(XX, YY, hy, .30)
    on = (YY >= hy) & (t < NEAR)
    T.put(on, 'nl_tulipleaf', whole(2.3 + 1.2 * (cells(s + go, t, .1875, .25, 14) - .5), 2))
    T.put(on & (t < SPLIT + .1), 'nl_tulipyellow', whole(2.9 + .8 * (cells(s + go, t, .1875, .25, 14) - .5) + .4, 2))      # yellow shade between the yellow ones, so that they do not flicker
    some = []
    for j in range(9):
        t0 = NEAR - .12 - .42 * j
        for i in range(40):
            s0 = np.mod(i * .5 + .25 * (j % 2) + .16 * _hash(i % 9, j, 15), LOOP * 5) - go
            if t0 < .4 or SPLIT - .1 < t0 < SPLIT + .22 or s0 * np.cos(TURN) + t0 * np.sin(TURN) < 1.2:
                continue
            x, y, k = spot(s0, t0, hy, .5)
            some.append((y, x, k, (i % 9) * 9 + j, 'nl_tulipyellow' if t0 < SPLIT else 'nl_tulipred'))
    for y, x, k, i, name in sorted(some):
        w = 3 if k < 8.6 else 4 if k < 12.5 else 5
        q = .5 * int(_hash(i, 1, 16) * 2) - .25
        T.sprite(CUP[w], round(x - w / 2), round(y) + len(CUP[w]) - 2, dict(r=(name, 4.2 + q), R=(name, 5.0 + q), d=(name, 3.4 + q)))


def shade(T, art, p):
    """A cloud's shadow over the far stripes."""
    hy = PLAN[art]['hy']
    x = -24 + 112 * p / BEATS
    d = np.hypot((XX - x - 1.2 * (YY - hy - 7)) / 20, (YY - hy - 7) / 7.5) + .25 * (vn(XX - np.round(x), YY, 5.0, 3) - .5)
    on = (YY > hy) & (YY < hy + 15)
    T.lift(on & (d < 1), -.5)
    T.lift(on & (d < .86), -.5)
    T.lift(on & (d < .74), -.5)


# ---- the sky
CLOUDS = [[(-50, 9, 9, 4), (-42, 5, 8, 6), (-33, 9, 9, 4), (-56, 10, 5, 2.5), (-27, 10, 5, 2.5)],
          [(-3, 8, 8, 4), (4, 5, 7, 5), (12, 7, 8, 4), (-8, 10, 5, 2.5), (18, 10, 5, 2.5)],
          [(38, 9, 9, 5), (47, 4, 9, 7), (57, 8, 9, 5), (32, 10, 6, 2.5), (64, 10, 6, 2.5)],
          [(88, 8, 9, 5), (96, 5, 9, 6), (106, 8, 9, 4), (82, 10, 5, 2.5), (112, 10, 5, 2.5)]]


def cloud(T, puffs, base, soft=False):
    """One cloud with a level foot: round heads lit from above, a blue grey base."""
    best = np.full((N, N), 9.0)
    lit = np.zeros((N, N))
    for x, y, a, b in puffs:
        d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b)
        near = d < best
        best = np.where(near, d, best)
        lit = np.where(near, (y - YY - .5) / b, lit)
    on = (best < 1) & (YY < base)
    T.put(on, 'nl_bigcloud', whole(np.clip(8.0 + 1.6 * lit - 1.6 * (YY > base - 2.5), 5.4, 9.6), 2))
    if soft:                                                                  # a rim of two thin tones, so that a drifting cloud changes the sky by small steps
        solid = on | (XX < 1) | (XX > 62) | (YY < 1)
        inner = solid & shifted(solid, 1, 0) & shifted(solid, -1, 0) & shifted(solid, 0, 1) | (solid & ((XX < 1) | (XX > 62) | (YY < 1)))
        core = inner & (shifted(inner, 1, 0) | (XX < 1)) & (shifted(inner, -1, 0) | (XX > 62)) & (shifted(inner, 0, 1) | (YY < 1))
        T.lift(on & ~core, -1.8)
        T.put(on & ~inner, 'nl_bigcloud', 4.0)


def sky(T, art, p):
    P = PLAN[art]
    hy = P['hy']
    T.put(YY >= 0, 'nl_bigsky', whole(sky_steps(P['sky'], YY), 4))
    if art:                                                                   # in one loop every cloud drifts to the place of the next and takes its shape
        for A, B in zip(CLOUDS, CLOUDS[1:]):
            f = p / BEATS
            c = [tuple(u + (v - u) * f for u, v in zip(a, b)) for a, b in zip(A, B)]
            cloud(T, c, 12, True)
    else:                                                                     # beside the text they stand still
        cloud(T, [(62, 8, 6, 5), (65, 5, 6, 5), (59, 11, 4, 2.4)], 12)
        cloud(T, [(-1, 16, 6, 4), (3, 18, 5, 2.4)], 19)
    # a far row of trees and one long roof, pale with distance
    top = hy - 1 - (vn(XX, 0 * XX, 3.0, 21) > .5) - 1.0 * (vn(XX, 0 * XX, 2.0, 22) > .72)
    T.put((YY >= top) & (YY < hy + 1), 'nl_punshade', 4.2)
    T.put(box(8, hy - 2, 15, hy - 1), 'nl_hardstone', 5.4)
    T.put(box(9, hy - 3, 14, hy - 3), 'nl_vermilion', 3.4)


# ---- the machine, in the rows of the face; everything moves up with the horizon on the art version
WHITE = 'nl_hullwhite'


def wheel(M, x, foot, r, turn, far=False):
    """A tall narrow wheel, seen a little from behind; three lugs show that it turns."""
    y = foot - r
    d = np.hypot((XX + .5 - x) / (r * .88), (YY + .5 - y) / r)
    M.put(d <= 1.02, 'nl_blackiron', 2.6 if far else 2.0)
    if far:
        M.put(d <= .5, 'nl_blackiron', 3.6)
        return
    M.put(d <= .52, 'nl_hardstone', 4.4)
    M.put(d <= .24, 'nl_hardstone', 2.4)
    for i in range(3):
        a = turn + i * 2 * np.pi / 3
        M.dot(np.floor(x + .74 * r * .88 * np.cos(a)), np.floor(y + .74 * r * np.sin(a)), 'nl_blackiron', 4.6)


def farther(p):
    """What stands beyond the one tulip: the far wheels and the bar."""
    M = Tones()
    up = at_pose(LIFT, p)
    wheel(M, 27.6, 47.6, 3.2, 0, True)
    wheel(M, 51.5, 42.6, 3.0, 0, True)
    # the cutting bar under its guard, across the bed, on two arms
    a, b = (42.5, 47.8 - up), (34.6, 45.2 - up)
    M.put(along((42.0, 38), (41.5, a[1] - 1), .5) | along((36.5, 39), (36.2, b[1]), .5), 'nl_hardstone', 3.0)
    M.put(along(a, b, 1.1), 'nl_cloth_teal', 5.0)
    M.put(shifted(along(a, b, 1.1), 0, 1) & ~along(a, b, 1.1), 'nl_blackiron', 2.4)
    return M


def machine(p):
    M = Tones()
    turn = 2 * np.pi * p / BEATS
    # near wheels, legs and the long beam
    wheel(M, 32.5, 53.8, 4.0, turn)
    wheel(M, 55.5, 47.0, 3.4, turn + 1)
    M.put(along((32.5, 40), (32.5, 49), .8), WHITE, 6.4)
    M.put(along((55.5, 37), (55.5, 43), .6), WHITE, 6.4)
    beam = along((29.5, 40.4), (57.5, 37.4), 1.1)
    M.put(shifted(beam, 0, 1), 'nl_hardstone', 2.6)
    M.put(beam, WHITE, 7.6)
    # engine cover before the driver
    M.put(box(48, 33, 55, 37) & ~((XX == 55) & (YY == 33)), 'nl_cloth_teal', 3.8)
    M.put(box(48, 33, 54, 33), 'nl_cloth_teal', 5.6)
    M.put(box(50, 35, 50, 36) | box(52, 35, 52, 36), 'nl_cloth_teal', 2.4)
    driver(M, p)
    return M


# ---- people. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
AHEAD = ['..hhhh..',
         '.hHHhhh.',
         'hhhhhss.',
         'hhhsses.',
         'hhssssn',
         'h..smms.',
         '...ssss.']
ROUND = ['.hhhhh..',
         'hhHHhhh.',
         'hsssshh.',
         'sesseshh',
         'ssnssshh',
         '.smmss.h',
         '.ssss...']
SKIN = ('nl_skindeep', 6.0)
LOOKS = dict(h=('nl_hair', .5), H=('nl_hair', 1.8), s=SKIN, n=(SKIN[0], SKIN[1] + .7), m=(SKIN[0], SKIN[1] - .9), e=('nl_hair', 0))
BONE = 3.4
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, dim=0.0):
    """An arm of two bones of one length: a sleeve to the wrist, and a hand wider than the wrist."""
    e = elbow(a, c, BONE, side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    wrist = (c[0] - .8 * (c[0] - e[0]) / near, c[1] - .8 * (c[1] - e[1]) / near)
    on = along(a, e, .85) | along(e, wrist, .75)
    T.lift(shifted(on, 0, 1) & ~on & T.isa(cloth[0]) & (dim == 0), -1.6)      # the shade under a sleeve parts it from the jacket
    T.put(on, cloth[0], cloth[1] - dim)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y + 1), SKIN[0], SKIN[1] + .5 - dim)


def driver(M, p):
    """One who sits at the wheel, looks round at the hare, lifts the bar with the near hand and raises that hand to it."""
    x, y = 40, 35
    how, looks = at_pose(HANDS, p), at_pose(LOOK, p)
    coat = ('nl_denim', 4.2)
    M.put(box(36, 38, 43, 39), 'nl_blackiron', 3.0)                           # the seat and its back
    M.put(box(36, 36, 36, 38), 'nl_blackiron', 3.0)
    M.put(along((47.5, 38.5), (45.5, 34.5), .5), 'nl_blackiron', 3.6)         # the steering column, the wheel seen from the side
    M.put(along((44.2, 35.8), (46.8, 33.4), .6), 'nl_blackiron', 2.4)
    arm(M, 'far arm', (x + 1.6, y + 1.4), (x + 5.2, 34.2), 1, coat, 1.2)
    on = box(x - 2, y, x + 3, y + 4)
    M.put(on, *coat)
    M.put(on & (YY == y), coat[0], coat[1] + 1.0)
    if looks == 'ahead':
        M.sprite(AHEAD, x - 3, y - 1, LOOKS)
    else:
        M.sprite(ROUND, x - 3, y - 1, LOOKS)
    c = {'wheel': (x + 4.4, 35.6), 'lever': (x + 3.6, y + 4.2), 'wave': (x - 6.0, y - 3.5)}[how]
    if how == 'lever':
        M.put(along((x + 4.6, y + 5), (x + 5.0, y + 2.6), .5), 'nl_vermilion', 5.0)
    arm(M, 'near arm', (x - (1.8 if how == 'wave' else .8), y + 1.6), c, 1 if how != 'wave' else -1, (coat[0], coat[1] + 1.4))


# ---- the hare, looking right. k black, r brown, R lit, d dark, w white, o amber and e pupil of the eye, n nose
FUR = dict(k=('nl_hair', .6), r=('nl_dog', 5.0), R=('nl_dog', 6.2), d=('nl_dog', 3.6), w=('nl_dog', 8.4), o=('nl_varnish', 6.4), e=('nl_hair', 0), n=('nl_dog', 2.6))
POSES = {'up': ['.k..k........',
                '.kk.kk.......',
                '.kk.kk.......',
                '.dr.rr.......',
                '.drdrr.......',
                '.ddrrR.......',
                '..drrR.......',
                '..ddrrrrr....',
                '...rrroerr...',
                '...rrrrrrrrn.',
                '...drrrrRRw..',
                '....drrrww...',
                '...rrrrRw....',
                '..rrrrrrR....',
                '.rrrrrrrRR...',
                '.rrddrrrrR...',
                'rrdrrrrdrR...',
                'rrdrrrrdrR...',
                'wrdrrrdrdR...',
                'wrrdrrdddR...',
                '.rrrrrrddRR..',
                '..drrrrr.ddr.'],
         'bend': ['..kk.kk.........',
                  '..kk.kkk........',
                  '..drr.rrr.......',
                  '...drrrrR.......',
                  '....drrrR.......',
                  '.....drrrrr.....',
                  '......rroerrr...',
                  '....rrrrrrrrrn..',
                  '..rrrrrrrrRRw...',
                  '.rrrrrrrrrww....',
                  'rrrddrrrrR......',
                  'rrdrrrrdrR......',
                  'rrdrrrrdrR......',
                  'wrdrrrdrdR......',
                  'wrrdrrdddR......',
                  '.rrrrrrddRR.....',
                  '..drrrrr.ddr....'],
         'gather': ['..kk............',
                    '..kkkk..........',
                    '...drrrr........',
                    '....drrrrrr.....',
                    '.....drrroerr...',
                    '......rrrrrrrn..',
                    '..rrrrrrrrRRw...',
                    '.rrrrrrrrrrw....',
                    'wrrrdrrrrrR.....',
                    'wrrdrrrrrR......',
                    '..rdrrrdRR......',
                    '...drrrrdR......',
                    '....drrrdr......',
                    '.....drrrrr.....'],
         'stretch': ['....kkk.............',
                     '....kkkkr...........',
                     '......drrrrr........',
                     '.......drrrroerr....',
                     '........rrrrrrrrn...',
                     '..rrrrrrrrrrRRw.....',
                     '.wrrrrrrrrrrrw......',
                     'wwrrdrrrrrrrR.......',
                     '.rrrdrrrrrrRRRR.....',
                     'rrrd..wwwww..drRR...',
                     'rr.............drr..']}
HEEL = {'up': 6, 'bend': 6, 'gather': 6, 'stretch': 8}                        # the column of each drawing that stands over its place on the ground
# where it is: (first pose, metres along the beds at that pose, where it goes); sitting it stays on its spot and the ground carries it back
SITS = [(0, 6, 2.60), (10, 16, 2.60), (20, 28, 2.62)]
BITE = {24: 'whole', 26: 'half', 28: 'last', 29: ''}


def place(p):
    """The hare's place along the beds and what it does."""
    for i, (a, b, s) in enumerate(SITS):
        if a <= p <= b:
            return s - STEP * (p - a), 'bend' if i == 2 and p in (21, 22, 23) else 'up', 0
        if p < a or i == 2:
            a0, b0, s0 = SITS[i - 1] if p < a else SITS[2]
            q, start = p - b0, s0 - STEP * (b0 - a0)
            nxt = s if p < a else SITS[0][2]
            return start + (nxt - start) * (.22, .52, .82)[q - 1], ('gather', 'stretch', 'gather')[q - 1], (0, 2, 0)[q - 1]


def stand(art, p):
    """The hare's left column, its lowest row and its pose."""
    s, how, off = place(p)
    x, y, _ = spot(s, RUN, PLAN[art]['hy'])
    return int(round(x)) - HEEL[how], int(round(y)) - off, how


def hare(T, art, p):
    x, y, how = stand(art, p)
    T.sprite(POSES[how], x, y, FUR)
    left = at_pose({0: '', **BITE}, p)
    if left:                                                                  # the tulip across its mouth, shorter with every bite
        rows = {'whole': ['...YY.Y', 'gggYYYY', '...yYYy', '....yy.'], 'half': ['.YY.', 'gYYY', '.yYy', '..y.'], 'last': ['YY', 'Yy']}[left]
        T.sprite(rows, x + 11, y - 9 + (0 if left == 'last' else 2), FLOWER)


# ---- the tale, by pose
LIFT = {0: 2, 1: 4, 4: 2, 5: 0}
HANDS = {0: 'lever', 5: 'wheel', 24: 'wave', 29: 'wheel', 31: 'lever'}
LOOK = {0: 'round', 3: 'ahead', 22: 'round'}


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art, p)
    ground(T, art, p)
    shade(T, art, p)
    fallen(T, art, p)
    stack(T, farther(p), 0, PLAN[art]['hy'] - 31)
    lone(T, art, p)
    stack(T, machine(p), 0, PLAN[art]['hy'] - 31)
    tumbling(T, art, p)
    tulips(T, art, p)
    hare(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tulip heading')


if __name__ == '__main__':
    skies = {'big blue sky': [(y, pk.shade('nl_bigsky', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
