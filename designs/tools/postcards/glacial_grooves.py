"""glacial-grooves: a child sends a bark boat down the trickle in a groove that ice cut into pale limestone, walks beside it with one hand on the stone, frees it where it catches and carries it back up; Kelleys Island in Lake Erie, Ohio, for 10 March 2029, on a 64x64 LED panel.

The picture. We stand on the rim and look along a bend. Round troughs of unlike width swing together through the stone, along the wall as well as the floor, and run off to a strip of blue lake, pale crests in the sun, violet grey shade between them, a thread of bright water in the deepest. The child, in a yellow coat, walks the smooth ledge beside the water and strokes the round edge behind it with one flat hand, the other in the coat pocket. On the far rim a grown-up sits on a loose block and watches.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The boat, a curl of bark with a dry olive brown leaf for a sail, runs ahead. It leaves the water and tips up on the stone. The child crouches, pushes it free with a finger and follows it to the bend, picks it up there while the grown-up lifts a hand, and turns round.

How the loop closes. The child carries the boat back up the groove, the other hand trailing along the same edge, crouches where the walk began, puts it in and lets it go. The boat that runs in the first frame is the one carried back.

The face. Clock and date stand on plain sky with the dark text pair. The art version is the same view 12 rows higher, with a deeper sky and more grooves in front.

How the stone is made. `CUT` is a profile across the grooves in metres, `bend` lays it round a curve, and `carve` looks at that height field in perspective, with a sun at the left and the shade it casts. `spot` gives the pixel of any place in the groove, for the feet and the boat.

Facts, each from a page or paper that was read. The Ohio Geological Survey, GeoFacts 36: the last large trough on the island is about 130 m long, 10 m wide and as much as 3 m deep; inside it lie smaller grooves 10 to 90 cm deep and up to 40 m long, some of them winding, with fine scratches along them 1 to 2 mm wide; it was once more than twice as long and reached the north shore, and others like it were quarried away; the rock is Columbus Limestone of the Devonian, about 400 million years old; ice, stones held in the ice and perhaps meltwater under pressure cut it, and rock flour polished it; the polish went dull within years once rain reached it. The survey's guide to the island gives 120 m for the length and calls the main layers grey to light brown. The Ohio Department of Natural Resources' guide to public access on Lake Erie gives 430 by 35 feet and up to 15 feet deep, and says that a trail with stairs and overlooks circles the grooves; an earlier edition says that the bare limestone of the North Shore Alvar on the same island is open to foot traffic.

Where it departs from them. Visitors look at the kept trough from the trail round it, so this is not that trough: it is a groove of the same kind, imagined on the open rock of the north shore, where people may walk. No page read says that such a groove, or a trickle, is there today. The groove is about 1.6 m deep, between the small ones and the large one. The stone is paler than the grey of the real one. The crests are smoother than weathered rock.

Sizes. The scale falls with distance: 18 to 15 px to the metre where the child walks, 8 at the grown-up. The child is 20 px, 1.1 to 1.3 m. The wall behind is about 1.6 m, 24 px. The seated grown-up is 11 px, about 1.4 m with the block. The edge under the hand is a fifth of a metre above the path and half a metre behind it, which puts it at the height of the hip in the picture. The boat is 7 px, about 0.4 m, twice what it should be, or it would be a dot.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'glacial-grooves'
FRAMES, SPEED = 48, 200
META = {"title": "Glacier Tracks", "category": "nature",
        "description": "Early March on Kelleys Island, Ohio. Ice carved this pale limestone into long smooth grooves that swing round a bend toward Lake Erie. A child in a yellow coat sends a boat of bark down the trickle and walks beside it, one hand on the stone. It catches in a side scratch, a finger nudges it loose, and then it rides home up the groove for another run. "
                       "#kelleysisland #ohio #pixelart"}
# the series' text pair for a pale noon sky
TEXT = ("#0A1844", "#4A0C28")

pk.register_ramps({
    # ---- new in this series
    'oh_wingyellow': pk.make_ramp(['#4E2E16', '#9A6414', '#DC9E1C', '#FACA3C', '#FFE888', '#FFFBDC']),
    'oh_islandstone': pk.make_ramp(['#4A4E70', '#7E8094', '#B0ACA8', '#D8D0BC', '#F2EAD4', '#FFFDF2']),
    'oh_islandlake': pk.make_ramp(['#10386C', '#2464A0', '#4A96C4', '#88C2D6', '#C6E4E2', '#FAFEF4']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_salamander': pk.make_ramp(['#0E0E1E', '#242638', '#46464E', '#B49A2C', '#FADC48', '#FFF6B4']),
    'oh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ()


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the stone: a height field in metres, seen in perspective. The face shows it from row 0, the art version 12 rows higher
UP = {True: 12, False: 0}
ROWS = N + 12
EYE = dict(f=60, high=1.75, back=4.1, line=26, mid=30, yaw=np.radians(32))    # focal length in pixels, the eye above the floor and before the path, the row of the horizon
BEND = (1.0, 3.1, 2.9)                                                        # the middle of the bend and the radius of the path round it
SUN = np.array([-.64, -.1, .66]) / np.linalg.norm([.64, .1, .66])
# across the grooves: (metres from the path, outward positive; height). The child walks at .28, the water runs at .56
CUT = np.array([(-60, 1.2), (-4.2, 1.3), (-3.3, 1.72), (-2.75, 1.62), (-2.45, 1.2), (-2.25, 1.13), (-2.08, 1.2), (-1.96, 1.16), (-1.8, .86), (-1.72, .84), (-1.62, .9), (-1.52, .86), (-1.2, .3), (-1.02, .24), (-.92, .28), (-.88, .22), (-.76, -.1),
                (-.66, -.1), (-.46, .19), (-.24, .19), (-.06, .02), (.3, .02), (.42, -.13), (.7, -.13), (.98, .24), (1.25, .22), (1.45, -.06), (1.55, -.05), (1.7, .1), (1.78, .09), (1.98, -.14), (2.25, .32), (2.55, .3), (2.75, -.04), (2.88, .1),
                (2.98, .08), (3.2, -.2), (3.55, .42), (3.9, .4), (4.2, -.1), (4.4, .5), (5, .45), (5.4, -.1), (6.4, .3), (6.8, -.2), (7.6, .5), (8.4, -.4), (9.4, .5), (11, -.4), (60, -.5)])
CREST = -.34                                                                  # the round edge the child strokes


SHADE, LIT = (1.2, 1.5), (-1.55, 8.6)                                               # step in the ramp: shade with the floor's light in it, and what the sun adds


def soft(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def bend(x, y):
    """Metres outward from the path and metres along it, for places on the ground."""
    c, s = np.cos(EYE['yaw']), np.sin(EYE['yaw'])
    x, y = x * c + y * s, y * c - x * s
    cx, cy, r = BEND
    out = np.where(x < cx, cy - y, np.where(y > cy, x - cx, np.hypot(x - cx, y - cy))) - r
    way = np.where(x < cx, x - cx, np.where(y > cy, r * np.pi / 2 + y - cy, np.arctan2(x - cx, cy - y) * r))
    return out, way


def cut(out, way):
    """The height across the grooves: round crests and troughs of unlike width that wander a little on their way."""
    d = out + .07 * np.sin(way * .55 + 1) + .035 * np.sin(way * 1.3 + out * .8)
    i = np.clip(np.searchsorted(CUT[:, 0], d) - 1, 0, len(CUT) - 2)
    a, b = CUT[i], CUT[i + 1]
    return a[..., 1] + (b[..., 1] - a[..., 1]) * soft(a[..., 0], b[..., 0], d)


def height(x, y):
    """The stone sinks toward the lake."""
    out, way = bend(x, y)
    return cut(out, way) + .3 * (vn(way * 1.4, out * 1.6, 1, 4) - .5) * soft(-2.2, -3.0, out) - soft(6, 12, y) - 1.8 * soft(12, 16, y)


def spot(out, way):
    """Column and row (on the face) of a place given in metres outward and along."""
    cx, cy, r = BEND
    t = np.clip(way / r, 0, np.pi / 2)
    x, y = cx + min(way, 0) + (r + out) * np.sin(t), cy - (r + out) * np.cos(t) + max(0, way - r * np.pi / 2)
    c, s = np.cos(EYE['yaw']), np.sin(EYE['yaw'])
    x, y = x * c - y * s, x * s + y * c
    far = y + EYE['back']
    return EYE['mid'] + EYE['f'] * x / far, EYE['line'] + EYE['f'] * (EYE['high'] - float(cut(np.array(out), np.array(way)))) / far


def crest(x):
    """The row (on the face) of the edge that the child strokes, at column x."""
    at = np.array([spot(CREST - .07 * np.sin(m * .55 + 1), m) for m in np.linspace(-4, 0, 161)])
    return float(np.interp(x, at[:, 0], at[:, 1]))


def carve():
    """Look at the height field from the eye, three rays to a pixel each way: where stone is, its step in the ramp, and metres outward and along."""
    k = 3
    px, py = np.meshgrid((np.arange(N * k) + .5) / k, (np.arange(ROWS * k) + .5) / k)
    dx, dy = (px - EYE['mid']) / EYE['f'], (py - EYE['line']) / EYE['f']
    far, last, hit = np.full(px.shape, 60.0), 1.2, np.zeros(px.shape, bool)
    for t in np.geomspace(1.2, 60, 600):
        new = ~hit & (EYE['high'] - dy * t < height(dx * t, t - EYE['back']))
        far[new] = (t + last) / 2
        hit |= new
        last = t
    x, y, e = dx * far, far - EYE['back'], .03
    z = height(x, y)
    n = np.stack([(height(x - e, y) - height(x + e, y)) / 2 / e, (height(x, y - e) - height(x, y + e)) / 2 / e, np.ones_like(z)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    sun = np.clip(n @ SUN, 0, 1)
    dark = np.zeros(px.shape, bool)
    for q in np.linspace(.04, 2, 50):
        dark |= height(x + SUN[0] / SUN[2] * q, y + SUN[1] / SUN[2] * q) > z + q + .02
    out, way = bend(x, y)
    scratch = 1.5 * (vn(out * 11, way * .45, 1, 5) - .5) + .6 * (vn(out * 24, way * .9, 1, 9) - .5)
    step = np.where(dark, SHADE[0] + SHADE[1] * n[..., 2] ** 2 + 1.7 * scratch, np.maximum(SHADE[0] + SHADE[1] * n[..., 2] ** 2, LIT[0] + LIT[1] * sun) + 1.1 * scratch)
    bulge = z - (height(x - .08, y) + height(x + .08, y) + height(x, y - .08) + height(x, y + .08)) / 4
    step = step + np.clip(40 * bulge, -.6, 1.3)                              # crests catch the light, the troughs lose it
    step = step + 1.3 * np.exp(-((out + .07 * np.sin(way * .55 + 1) - CREST) / .13) ** 4) - 1.8 * soft(2.1, 3.6, out)   # the edge the child strokes is worn bright; the near corner stays quiet
    step += 1.7 * np.exp(-((out + 2.95) / .42) ** 4) + (.35 * (step - 4.4) + .7 * soft(2.1, 3.6, out)) * soft(1, 1.5, out)   # a lit rim on the wall, deeper shade in front
    step -= 1.4 * soft(5.5, 8, step)
    on = hit & (z > -1.8)

    def mean(v):
        return v.reshape(ROWS, k, N, k).mean((1, 3))
    w = np.maximum(mean(on * 1.0), 1e-6)
    land = mean(on * 1.0) > .5
    side = [np.any([np.pad(land, 3)[3:-3, 3 + q * d:3 + q * d + N] for q in (1, 2, 3)], 0) for d in (1, -1)]
    land |= side[0] & side[1]                                                 # no notches along the shore
    return land, np.where(w < .05, 6.0, mean(step * on) / w), mean(out * on) / w, mean(way * on) / w


_STONE = []


def stone():
    if not _STONE:
        _STONE.append(carve())
    return _STONE[0]


def shown(a, art):
    """The 64 rows of a picture of the stone that one version shows."""
    return a[UP[art]:UP[art] + N]


SKY = [(0, 4.1), (12, 4.3), (23, 5.2), (26, 6.4)]


def ground(T, art):
    """Sky, lake and stone."""
    up = UP[art]
    row = YY + up
    line = EYE['line']
    sky = [(0, 2.2), (6, 3.1), (13, 5.8)] if art else SKY
    T.put(YY < line - up, 'oh_islandlake', sky_steps(sky, YY))
    lake = row >= line
    T.put(lake, 'oh_islandlake', np.interp(row, [line, line + 9], [2.6, 3.8]) + .5 * (vn(XX + 9 * np.mod(row, 7), row * 11, 5, 3) > .74) * (row > line + 1))
    on, step, out, way = (shown(a, art) for a in stone())
    T.put(on, 'oh_islandstone', step)
    return on, out, way


# ---- the trickle
def water(T, art, p, out, way, on):
    """A thread in the deepest groove, a small pool where it turns, and glints that wander downhill."""
    wide = .13 + .04 * np.sin(way * 2.1) + .12 * np.exp(-((way - POOL) / .3) ** 2)
    thin = .95 * np.abs(np.gradient(out, axis=0))                             # never thinner than a pixel
    wet = on & (np.abs(out - .56 + .07 * np.sin(way * .55 + 1)) < np.maximum(wide, thin)) & (way < np.where(XX < 50, 2.5, 3.2)) & (YY + UP[art] > 31)
    T.put(wet, 'oh_islandlake', 6.2)
    T.put(wet & (np.mod(way * 1.7 - p / BEATS * 4, 1) < .22), 'oh_islandlake', 9.0)
    return wet


POOL = -.5


# ---- the child, 20 rows high. h hair, H its light, s skin, n nose, e eye, m mouth
HEADS = {'ahead': ['.hhhh...',
                   'hhHHhh..',
                   'hhhsss..',
                   'hhsess..',
                   'hsssssn.',
                   '.ssmms..',
                   '..sss...'],
         'down': ['..hhhh..',
                  '.hhHHhh.',
                  '.hhhhhh.',
                  '.hhhsss.',
                  '.hhsess.',
                  '..sssssn',
                  '..ssmms.']}
KID = dict(h=('oh_hair', 3.2), H=('oh_hair', 4.8), s=('oh_skinrose', 6.6), n=('oh_skinrose', 7.0), e=('oh_hair', 0), m=('oh_skinrose', 5.6))
SQUAT = ['.....yyyy...',
         '....dyyyyy..',
         '...dyyyyyy..',
         '...dyyyyyy..',
         '...dyyyyyTT.',
         '..dyyyyttttT',
         '..dddttttTT.',
         '...tttt.TT..',
         '...rr...RR..',
         '...rrr..RRR.']
FOLD = dict(y=('oh_wingyellow', 6.0), d=('oh_wingyellow', 3.6), t=('oh_cloth_teal', 4.0), T=('oh_cloth_teal', 2.8), r=('oh_varnish', 3.2), R=('oh_varnish', 2.0))
COAT, LEG, BOOT = 'oh_wingyellow', 'oh_cloth_teal', 'oh_varnish'
BONE = 3.7


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def arm(T, name, a, c, side, tone, r=.95, edge=0):
    """An arm of two equal bones from the shoulder a to the hand c, the elbow on the given side; the build stops when the hand is out of reach."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + .05:
        raise ValueError(f'{name} hand out of reach, {d:.1f}')
    h = np.sqrt(max(0, BONE ** 2 - d * d / 4)) * side
    e = ((a[0] + c[0]) / 2 - h * dy / d, (a[1] + c[1]) / 2 + h * dx / d)
    w = (c[0] - (c[0] - e[0]) * 1.3 / BONE, c[1] - (c[1] - e[1]) * 1.3 / BONE)
    if edge:                                                                  # a darker line round the sleeve, on the coat only
        T.put((along(a, e, r + 1) | along(e, w, r + .85)) & T.isa(COAT), COAT, edge)
    T.put(along(a, e, r) | along(e, w, r - .15), COAT, tone)
    return e


def palm(c):
    return int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))


def hand(T, c, lift=0.0):
    """Two pixels by two, wider than the wrist."""
    x, y = palm(c)
    T.put(box(x - 1, y - 1, x, y), 'oh_skinrose', 7.0 + lift)


BOAT = {0: ['..mo...', '..moo..', '..mooo.', '..moooo', 'bbbbbbb', '.BBBBB.'],        # afloat, and in the hand
        1: ['...mo..', '...moo.', '..mooo.', '..mooob', '.mbbbbb', 'bbbBB..']}        # tipped up on the stone
HULL = dict(o=('oh_salamander', 6.0), m=('oh_varnish', 1.4), b=('oh_varnish', 3.4), B=('oh_varnish', 2.0))


def boat(T, x, y, how=0, flip=False):
    """A curl of bark with a dry olive leaf for a sail; x, y: the middle of its keel."""
    T.sprite(BOAT[how], int(round(x)) - 3, int(round(y)), HULL, flip)


STEPS = (((2.6, 0), (-2.4, 0)), ((.8, 0), (-1.8, -1.0)), ((-2.2, 0), (2.4, 0)), ((-1.8, -1.0), (.8, 0)))


def child(T, cx, f, s, act, phase, edge):
    """cx: the middle of the body; f: the row under the soles; s: +1 facing right; act: walk, carry, stand, reach."""
    cx, f = float(cx), float(f)
    down = act in ('reach', 'push')
    if down:
        sh = (cx + 1.2 * s, f - 7.6)
    else:
        hip, sh = (cx, f - 6.0), (cx, f - 12.0)
        for (dx, dy), dim in zip(STEPS[phase % 4] if act != 'stand' else ((.9, 0), (-1.1, 0)), (1.2, 0)):
            T.put(along(hip, (cx + dx * s, f - 1.6 + dy), 1.3), LEG, 4.0 - dim)
            boot(T, cx + dx * s, f + dy, s, dim)
    if down:
        c = (sh[0] + 3.4 * s, sh[1] + 3.6)                                    # on the knee
        arm(T, 'far', (sh[0] + .5 * s, sh[1] + .6), c, s, 4.6, .9)
    else:
        c = edge
        arm(T, 'far', (sh[0] - .6 * s, sh[1] + (1.0 if s > 0 else .4)), (c[0], c[1] - .5), s, 4.6, .9)
        x, y = palm(c)
        T.lift(box(x - 2, y + 1, x + 1, y + 1) & T.isa('oh_islandstone'), -2.2)   # its shade on the stone
        T.put(box(x - 1, y - 1, x, y) | box(x - 1, y, x + 1, y) if s < 0 else box(x - 1, y - 1, x, y) | box(x - 2, y, x, y), 'oh_skinrose', 6.6)
    if down:
        T.sprite(SQUAT, np.floor(cx) - (5 if s > 0 else 6), f, FOLD, flip=s < 0)
    else:
        x = int(np.floor(cx))
        T.put(box(x - 2, f - 13, x + 2, f - 6), COAT, 6.0)
        T.put(box(x - 2, f - 13, x - 2, f - 13) | box(x + 2, f - 13, x + 2, f - 13), COAT, 5.0)
        T.put(box(x - 2, f - 6, x + 2, f - 6), COAT, 4.4)
    H = HEADS['down' if down or act == 'carry' else 'ahead']
    hx = (sh[0] + (1.6 if down else .4) * s)
    at = (np.floor(hx) - 3, np.floor(sh[1]) - 2)
    T.sprite(H, at[0] - (s < 0), at[1], KID, flip=s < 0)
    near = NEAR[act]
    c = (sh[0] + near[0] * s, sh[1] + near[1])
    a = (sh[0] - .4 * s, sh[1] + 1.0)
    if act in ('walk', 'stand'):                                              # in the pocket: no skin shows
        bent = arm(T, 'near', a, c, s, 7.6, .8, 3.8)
        T.put(along(bent, c, .8) & (YY < f - 6), COAT, 7.6)
        x, y = int(np.floor(cx)), np.floor(c[1])
        T.put(box(x + min(0, 2 * s), y, x + max(0, 2 * s), y), COAT, 2.2)      # the pocket's edge, over the wrist
        return c
    T.lift(along(a, c, 1.9) & T.isa(COAT), -1.2)
    arm(T, 'near', a, c, s, 7.6)
    hand(T, c)
    return c


def boot(T, x, f, s, dim):
    x = int(np.floor(x))
    T.put(box(x - 1, f - 1, x, f - 1), BOOT, 3.6 - dim)
    T.put(box(x - 1 + min(s, 0), f, x + max(s, 0), f), BOOT, 2.8 - dim)


NEAR = {'walk': (1.0, 4.6), 'stand': (1.0, 4.6), 'carry': (4.4, 6.6), 'reach': (3.6, 6.4), 'push': (4.9, 6.0)}


# ---- the grown-up on a loose block of the same stone at the far rim, facing left. a sleeve, A cuff in the pocket, K the block, k its shaded side
ADULT = {'pocket': ['...hhh..', '...ssh..', '...sss..', '..accca.', '..accca.', '..accca.', '..cAcAc.', '.tttttK.', '.t.tkkkk', '.t.tkkkk', 'bbbb.kkk'],
         'up': ['...hhh..', 'ss.ssh..', 'aa.sss..', '.aaccca.', '..cccca.', '..cccca.', '..cccAc.', '.tttttK.', '.t.tkkkk', '.t.tkkkk', 'bbbb.kkk']}
RIM = dict(h=('oh_hair', .6), s=('oh_skindeep', 5.4), c=('oh_cloth_plum', 4.0), a=('oh_cloth_plum', 5.4), A=('oh_cloth_plum', 7.4), t=('oh_denim', 2.4), b=('oh_hair', 1.4),
           K=('oh_islandstone', 7.0), k=('oh_islandstone', 2.6))
PLACE = (53, 39)


HOLD = {1: 5.5, -1: 7}                                                          # columns that the hand trails behind the body, by the way it faces


# ---- who is where: metres along the groove
START, SNAG, END = -2.25, -1.75, -1.03
# pose: (metres along, facing, act)
WALK = {0: (-1.92, 1, 'walk'), 1: (-1.83, 1, 'walk'), 2: (SNAG, 1, 'stand'), 4: (SNAG, 1, 'reach'), 5: (SNAG, 1, 'push'), 7: (SNAG, 1, 'stand'), 8: (-1.6, 1, 'walk'), 9: (-1.45, 1, 'walk'), 10: (-1.3, 1, 'walk'),
        11: (-1.15, 1, 'walk'), 12: (END, 1, 'stand'), 13: (END, 1, 'reach'), 15: (END, -1, 'carry'), **{16 + i: (END + (START - END) * (i + 1) / 8, -1, 'carry') for i in range(8)},
        25: (START, 1, 'reach'), 28: (START, 1, 'stand'), 30: (-2.12, 1, 'walk'), 31: (-2.02, 1, 'walk')}
# the boat on the water: (metres along, tipped up on the stone); in the hand when None
SAIL = {0: (-1.46, 0), 1: (-1.42, 1), 6: (-1.2, 0), 7: (-1.02, 0), 8: (-.86, 0), 9: (-.72, 0), 10: (-.66, 0), 11: (-.6, 0), 15: None, 25: (-1.92, 0), 28: (-1.76, 0), 29: (-1.66, 0), 30: (-1.57, 0), 31: (-1.49, 0)}
# how the grown-up holds the near arm
GREET = {0: 'pocket', 14: 'up', 19: 'pocket'}


def still(art):
    if art not in _STILL:
        T = Tones()
        _STILL[art] = T, ground(T, art)
    return _STILL[art]


_STILL = {}


def scene(p, art):
    p %= BEATS
    T, (on, out, way) = still(art)
    T = T.copy()
    water(T, art, p, out, way, on)
    T.sprite(ADULT[at_pose(GREET, p)], PLACE[0], PLACE[1] - UP[art], RIM)
    m, s, act = at_pose(WALK, p)
    x, y = spot(.28, m)
    fx, fy = round(x), round(y) - UP[art]
    T.lift(box(fx - 2, fy + 1, fx + 5, fy + 1) & T.isa('oh_islandstone'), -1.4)                                                # the shade under the boots
    ex = round(x) + .5 - HOLD[s] * s
    c = child(T, round(x) + .5, round(y) - UP[art], s, act, p, (ex, crest(ex) - UP[art]))
    b = at_pose(SAIL, p)
    if b:
        bx, by = spot(.66 if b[1] else .56, b[0])
        boat(T, bx, by - UP[art], b[1])
    else:
        boat(T, c[0] + 1.6 * s, palm(c)[1], 0, s > 0)
        hand(T, c)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'glacial grooves')


if __name__ == '__main__':
    skies = {'noon sky': [(y, pk.shade('oh_islandlake', float(sky_steps(SKY, y)))) for y in (0, 12, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
