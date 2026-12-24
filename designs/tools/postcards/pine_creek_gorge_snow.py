"""pine-creek-gorge-snow: Pine Creek Gorge under snow, the creek black and winding far below an overlook rail, a bald eagle gliding past at eye height; Pennsylvania, on a 64x64 LED panel.

The picture. Slate noon on the east rim. The gorge drops away between long wooded shoulders that overlap and turn bluer with distance; far down a thin black creek bends twice between white banks and runs out of sight under our feet. Dark hemlocks stand in the folds
and close beside us, bare grey-violet woods cover the slopes, and snow lies on the ledges and the level plateau. A low rail of timber with one iron rod crosses in front. One break in the cloud lets a patch of pale sun travel down the far wall to the bend of the creek.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A grown-up searches the gorge to the right through field glasses while the eagle glides past on the left, right behind them. A child points and tugs at the coat. The grown-up turns a beat too late:
the eagle has gone behind the hemlocks. While the glasses search the sky it comes round again far below, small, and the child points down at it. It passes under the overlook, the grown-up turns to watch the place where it must come out, and it climbs back up behind them.

How the loop closes. The eagle flies one closed circle: past us to the left, behind the hemlocks, back below us to the right, under the rim, and up again. The grown-up ends the loop looking where the bird was last heading, which is how the loop begins. The sun patch closes at the creek before the next one opens high on
the far wall, where it began.

The face. The horizon lies 14 rows lower than in the art, on row 28, and nothing changes at x 10-54 above row 28: clock and date stand on plain slate cloud with the light text pair. The camera takes in a wider angle, the rail hides the nearest reach of the creek, and the two people stand three rows lower to leave its bend open.

Facts, from written sources (the Wikipedia article on the gorge and pages on Leonard Harrison State Park): 47 miles long; more than 240 m deep and about 1200 m from rim to rim at the two parks that face each other there, 440 m at its deepest; cut into the level Allegheny Plateau; its old forest was hemlock, white pine and large hardwoods, and woods cover it again; bald eagles live along it. The main overlook is on the east rim.

The camera. `survey` lays the gorge out in metres round the creek and sends a ray through each pixel from one point 26 m above the rim; columns are bearings.

Where it departs from them. The gorge is 360 m deep here, between the two figures, so that the creek lies well below us, and its bends are regular ones of 1500 m. The creek is 30 to 45 m wide so that it shows. The hemlocks, the rail and the overlook are invented. The people are about 21 px a metre, cut off at the hip by the edge
of the panel, with heads somewhat large. The eagle near us is 21 px from bill to tail, true to the same scale for a bird of 0.9 to 1 m, with its two metres of wing foreshortened; far below it is 9 to 12 px, larger than it would be, to stay a bird.

New here for the series: the ramps pa_farwood, pa_midwood, pa_sunwood and pa_sunhemlock; the helpers `creek`, `ground`, `survey`, `walls`, `cloud`, `patch`, `sunlight`, `hemlock`, `rim`, `eagle`, `people`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pine-creek-gorge-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Pine Creek Gorge", "category": "nature",
        "description": "Pine Creek Gorge in Pennsylvania under snow. A child points at the bald eagle gliding past behind a grown-up who is searching the gorge with binoculars, the wrong way every time. "
                       "#pennsylvania #baldeagle #pixelart"}
# the series' text pairs: light for dusk, blue hour, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the opener
    'pa_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'pa_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'pa_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'pa_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'pa_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'pa_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'pa_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'pa_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    # ---- new here
    'pa_farwood': pk.make_ramp(['#2A3558', '#46557A', '#66769A', '#8C9AB4', '#B8C2CE', '#E2E6E4']),   # fine: wooded walls far up the gorge, blue with distance
    'pa_midwood': pk.make_ramp(['#22284A', '#3A4166', '#585C7E', '#7E7E98', '#ACAAB6', '#E0DCD6']),   # fine: wooded walls half-way, between the blue and the near grey violet
    'pa_sunwood': pk.make_ramp(['#3E3A54', '#6E6068', '#A48E78', '#D0B894', '#F0DEB8', '#FFF6DE']),   # fine: bare woods and snow in a patch of pale sun
    'pa_sunhemlock': pk.make_ramp(['#1A2430', '#344438', '#5C6A48', '#8E9464', '#C2C08E', '#EEE6C4']),   # hemlocks in the same patch
})
FINE = ('pa_slate', 'pa_blackwater', 'pa_ice', 'pa_snow', 'pa_snowshade', 'pa_farwood', 'pa_midwood', 'pa_sunwood')   # quarter steps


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


# ---- the gorge, laid out in metres round the creek and seen from the rim. x: across, to the right; y: away from us, up the gorge; z: height, the rim at 0

DEPTH = -360.0
VIEW = {True: dict(cam=(330.0, -60.0, 26.0), f=52.0, look=-20.0, level=14.0, drop=1.0,
                   sky=[(0, 1.0), (7, 1.9), (10, 3.0), (13, 6.0), (15, 8.0)]),
        False: dict(cam=(330.0, -60.0, 26.0), f=42.0, look=-25.0, level=28.5, drop=0.72,
                    sky=[(0, 0.8), (12, 1.2), (24, 1.9), (26, 3.6), (28, 6.5), (30, 8.0)])}


PH, WL = 330.0, 1500.0                  # where a bend begins, and how long one is


def creek(y):
    """Where the creek runs at each distance: long bends, x in metres."""
    return 250 * np.sin((y - PH) / WL * 2 * np.pi) * np.clip(1.15 - y / 9000, 0.5, 1)


def ground(x, y):
    """The land's height: a winding floor, two walls cut by side hollows into long shoulders, a level plateau above."""
    c = creek(y)
    u = x - c
    hollow = 1 - np.abs(np.sin(2 * np.pi * (y - PH - 380) / WL)) ** 0.6
    n = 70 * (vn(x, y, 210, 3) - 0.5)
    w = np.where(u < 0, c + 640 + 150 * hollow, 600 - c + 150 * hollow) + n
    s = np.clip((np.abs(u) - 20) / (np.maximum(w, 150) - 20), 0, 1.0)
    h = DEPTH * (1 - s ** 0.95)
    gully = np.abs(vn(x * 0.45, y, 105, 7) - 0.5) * 2                     # small side ravines that run down the walls
    return h + 14 * (vn(x, y, 420, 5) - 0.5) * s - 150 * (1 - gully) ** 2 * (s * (1 - s)) ** 0.8


def survey(art, fine=3):
    """What the camera sees through each pixel: columns are bearings. How far, where, how high, how the ground leans."""
    V = VIEW[art]
    cx, cy, cz = V['cam']
    s = (np.arange(N * fine) + 0.5) / fine
    X, Y = np.meshgrid(s, s)
    a = np.radians(V['look']) + (X - 32) / V['f']
    rise, dx, dy = (V['level'] - Y) / V['f'], np.sin(a), np.cos(a)
    t, hit = np.full(X.shape, 60.0), np.zeros(X.shape, bool)
    for _ in range(700):
        h = ground(cx + dx * t, cy + dy * t)
        z = cz + rise * t
        hit |= (z <= h)
        t = np.where(hit | (t > 9000), t, t + np.maximum(1.5, np.minimum(0.35 * (z - h), t * 0.02)))
        if (hit | (t > 9000)).all():
            break
    x, y, z = cx + dx * t, cy + dy * t, cz + rise * t
    e = 6.0
    gx = (ground(x + e, y) - ground(x - e, y)) / (2 * e)
    gy = (ground(x, y + e) - ground(x, y - e)) / (2 * e)
    cells = lambda v: v.reshape(N, fine, N, fine).swapaxes(1, 2).reshape(N, N, fine * fine)      # noqa: E731
    return {k: cells(v) for k, v in dict(hit=hit, t=t, x=x, y=y, z=z, gx=gx, gy=gy, u=x - creek(y)).items()}


_SEEN = {}


def seen(art):
    if art not in _SEEN:
        _SEEN[art] = survey(art)
    return _SEEN[art]


def walls(T, art):
    """The gorge itself: sky, plateau, wooded walls that turn bluer with distance, hemlocks in the folds, snow on the ledges, the creek between its white banks."""
    S, V = seen(art), VIEW[art]
    mid = {k: v[..., 4] for k, v in S.items()}
    T.put(YY >= 0, 'pa_slate', whole(cloud(art), 4))
    land = S['hit'].mean(-1) >= 0.5
    t, x, y, z = mid['t'], mid['x'], mid['y'], mid['z']
    u = np.abs(S['u'])
    n = np.sqrt(S['gx'] ** 2 + S['gy'] ** 2 + 1)
    lit = ((S['gx'] * 0.62 - S['gy'] * 0.45 + 0.62) / n).mean(-1)
    down = np.clip(-z / 360, 0, 1)
    grain = vn(XX, YY * 0.55, 1.5, 12) - 0.5
    broad = vn(XX, YY, 6.0, 13) - 0.5
    step = 2.0 + 4.6 * np.clip(lit, 0, 1) - 0.6 * down + 0.5 * grain + 0.5 * broad
    near_, mid_ = t < 1150, t < 2300
    T.put(land & ~mid_, 'pa_farwood', whole(step + 2.6, 4))
    T.put(land & mid_ & ~near_, 'pa_farwood', whole(step + 1.1, 4))
    T.put(land & near_, 'pa_midwood', whole(step + 0.7, 4))
    T.put(land & (t < 620), 'pa_hillside', whole(step + 0.3, 2))
    # hemlocks: dark in the side hollows and down by the creek
    fold = 1 - np.abs(np.sin(np.pi * (y - PH - 380) / WL * 2)) ** 0.6
    size = np.interp(t, [500, 1200, 3000], [3.4, 2.4, 1.5])
    clump = vn(XX / size, YY / (size * 0.8), 1.0, 14)
    plain = np.clip((31 + 7 * vn(0 * XX, YY, 2.4, 30) - XX) / 6, 0, 1) * np.clip((YY - V['level'] - 12 * V['drop']) / 3, 0, 1)      # the wall behind the eagle stays plain
    wood = np.clip(1.25 - np.hypot((x - 70) / 170.0, (y - 1010) / 300.0) - 0.9 * (vn(XX, YY, 3.6, 34) - 0.5), 0, 0.7) * (mid['u'] < 0)                                # one broad stand inside the bend
    clump = clump * (1 - 0.5 * (wood > 0)) + wood * (0.55 + 0.9 * vn(XX, YY, 2.2, 29)) - plain
    dark = land & (down > 0.12) & (clump + 0.75 * fold + 0.25 * down > 1.10) & (vn(x, y, 260, 21) > 0.3) & (u.min(-1) > 30) & ((XX < 30) | (YY < V['level'] + 36 * V['drop']))
    if not art:
        dark &= ~(box(47, 38, 59, 47) | box(28, 49, 40, 56))             # no tree right over a hat
    dark = tidy(tidy(dark))
    T.put(dark & (t < 2300), 'pa_hemlock', whole(1.8 + 1.4 * lit + 1.2 * grain + 1.6 * np.clip((t - 700) / 1200, 0, 1), 2))
    T.lift(dark & (t < 2300) & (vn(XX, YY, 1.7, 28) > 0.58), 0.9)          # crowns
    T.lift(dark & ~shifted(dark, 0, 1) & (t < 2300), 1.6)                # the light on the stand's top
    T.put(dark & ~mid_, 'pa_farwood', whole(step - 1.0, 4))
    # snow: on the ledges near the rim, on each shoulder's crest, on the banks
    ledge = land & (np.abs(z + 46 + 16 * vn(x, y, 300, 15)) < np.maximum(5, t * 0.007)) & (vn(XX, 0 * YY, 4.0, 16) > 0.42)
    T.put(ledge, 'pa_snowshade', whole(5.6 + np.clip(t / 2500, 0, 1.4), 4))
    reach = np.where(land, t, 9e9)
    up = np.maximum(np.vstack([np.full((1, N), 9e9), reach[:-1]]), np.vstack([np.full((2, N), 9e9), reach[:-2]]))
    crest = land & (up > 1.3 * t) & (t < 6000) & ((t > 1100) | (vn(XX, YY, 3.4, 27) > 0.42))
    T.put(crest, 'pa_snowshade', whole(6.6 + 1.0 * (vn(XX, YY, 3.0, 17) - 0.5), 4))
    inside = np.clip(-np.sign(mid['u']) * creek(y) / 250, 0, 1)            # gravel under snow lies inside each bend; on the outside the water runs along the dark foot of the wall
    bank = land & (u.min(-1) < 14 + np.maximum(0, t - 900) * 0.012 + (12 + 46 * vn(x, y, 130, 19)) * inside ** 1.5)
    T.put(bank, 'pa_snow', whole(3.4 + 1.4 * (vn(XX, YY, 3.0, 18) - 0.5), 4))
    creek_ = land & ((u < 13 + 11 * vn(x, y, 90, 24)[..., None]).mean(-1) >= 0.34)
    T.put(creek_, 'pa_blackwater', whole(1.6 + 0.9 * np.clip((t - 700) / 1500, 0, 2), 4))
    rime = creek_ & (vn(XX / 2.6, YY / 1.4, 1.0, 25) > 0.80) & ~(shifted(creek_, 0, 1) & shifted(creek_, 0, -1) & shifted(creek_, 1, 0) & shifted(creek_, -1, 0))
    T.put(rime, 'pa_ice', 3.4)                                            # ice that reaches out from the banks


def cloud(art):
    """The sky's steps: a slate lid in long soft billows, brighter where it ends above the plateau."""
    V = VIEW[art]
    roll = pvn(XX / 16.0, YY / 4.2, 4, 22) - 0.5 + 0.5 * (pvn(XX / 8.0, YY / 2.4, 8, 23) - 0.5)
    return sky_steps(V['sky'], YY) + 0.9 * roll * np.clip((V['level'] - 3 - YY) / 4, 0, 1)


# ---- the break in the cloud: one patch of pale sun that slides down the far wall

def patch(p):
    """The patch at a pose: it opens high on the far wall, slides down across the woods to the bend of the creek, and closes there before the next one opens where it began. Returns its strength and its middle on the ground."""
    q = ((p + 15) % BEATS) / BEATS
    s = float(ease(q))
    return min(1.0, q / 0.16, (1 - q) / 0.16), -640 + 830 * s, 1500 - 760 * s


def sunlight(T, art, p):
    """How much sun each pixel has, 0 to 1 in five steps, and the picture's colours as they are in it."""
    S = seen(art)
    k, cx, cy = patch(p)
    k = float(np.clip(k, 0, 1))
    wide = 0.30 + 0.70 * k                                                  # the break closes in from its edges
    d = np.hypot((S['x'] - cx) / 250.0, (S['y'] - cy) / 330.0) / wide + 0.35 * (vn(S['x'], S['y'], 120, 31) - 0.5)
    w = np.clip((1.25 - d) / 0.5, 0, 1).mean(-1) * (S['hit'].mean(-1) > 0.5) * min(1.0, 1.8 * k)
    U = T.copy()
    for a, b, by in (('pa_farwood', 'pa_sunwood', 1.2), ('pa_midwood', 'pa_sunwood', 1.5), ('pa_hillside', 'pa_sunwood', 1.8), ('pa_hemlock', 'pa_sunhemlock', 1.6), ('pa_snowshade', 'pa_snow', 1.4), ('pa_snow', 'pa_snow', 3.4), ('pa_blackwater', 'pa_blackwater', 3.4)):
        m = T.isa(a)
        U.name[m] = U.index(b)
        U.step[m] = np.clip(T.step[m] + by, 0, 9.6)
    water = T.isa('pa_blackwater')
    glint = water & ~(shifted(water, 1, 0) & shifted(water, -1, 0)) & (_hash(XX, YY, 33 + p // 4) > 0.86)
    U.step[glint], U.name[glint] = 8.6, U.index('pa_snow')
    return whole(w, 5), U


# ---- the overlook: hemlocks on the shoulder beside us, tops of others below the rim, the rail

def hemlock(T, x, top, foot, wide, seed):
    """A hemlock: a drooping tip and long feathery boughs, left and right by turns, that hang at their ends; snow lies on them in cushions, dark needles show under it."""
    boughs = []
    r, i = 3, 0
    while top + r < min(N + 6, foot):
        boughs.append((top + r, 1 if i % 2 else -1, min(wide, 1.4 + 0.36 * r) * (0.75 + 0.45 * float(_hash(i, seed, 3)))))
        r += 2 if i % 2 == 0 else 1 + int(_hash(i, seed, 4) > 0.4)
        i += 1
    T.put((XX == x) & (YY >= top + 1) & (YY <= foot), 'pa_hemlock', 1.0)
    T.dot(x, top, 'pa_hemlock', 2.4)
    T.dot(x + 1, top + 1, 'pa_hemlock', 2.0)
    for y, s, w in reversed(boughs):
        n = int(round(w))
        for c in range(0, n + 1):
            yy = y + int(round(0.42 * c + 0.05 * c * c))
            cx = x + s * c
            for d in range(1, 4 if c < n else 3):
                if d < 3 or _hash(cx, yy, seed) > 0.45:
                    T.dot(cx, yy + d, 'pa_hemlock', 2.8 - 0.7 * d - 0.4 * (s > 0) + 0.5 * (c == n))
            T.dot(cx, yy, 'pa_hemlock', 3.0 - 0.4 * (s > 0))
            if n >= 2 and 1 <= c and _hash(y, seed, 6) > 0.22:
                T.dot(cx, yy, 'pa_snowshade', 7.2 - 0.9 * (s > 0) - 0.5 * (c == n))
                if n >= 4 and 1 < c < n:
                    T.dot(cx, yy - 1, 'pa_snowshade', 8.0 - 0.9 * (s > 0))


# x, tip, foot, half width, seed; rows against the horizon
TREES = {True: [(11, 31, 60, 5, 5), (17, 38, 60, 4, 9), (2, 14, 60, 7, 2), (8, 22, 60, 6, 3)],
         False: [(10, 24, 40, 4, 5), (15, 28, 40, 4, 9), (1, 6, 40, 6, 2), (6, 15, 40, 5, 3)]}
RAIL = {True: 55, False: 56}


def rim(T, art):
    H = int(VIEW[art]['level'])
    for x, top, foot, w, seed in TREES[art]:
        hemlock(T, x, H + top, 63, w, seed)
    r = RAIL[art]
    edge = r + 5 + 1.2 * (vn(XX, 0 * XX, 7.0, 51) - 0.5)
    T.put(YY >= edge, 'pa_snowshade', whole(5.4 - 0.45 * (YY - edge) + 0.6 * (vn(XX, YY, 4.0, 52) - 0.5), 4))
    T.put((YY >= edge) & (YY < edge + 1), 'pa_snowshade', 7.4)
    for x in range(3, 64, 14):
        T.put(box(x, r + 1, x + 1, r + 6), 'pa_timber', 2.6)
        T.put(box(x, r + 1, x, r + 6), 'pa_timber', 4.0)
        T.put(box(x - 1, r + 6, x + 2, r + 6), 'pa_snowshade', 6.4)
    T.put(box(0, r, 63, r), 'pa_timber', 3.4)
    T.put(box(0, r - 1, 63, r - 1), 'pa_snow', whole(4.2 + 0.8 * (vn(XX, 0 * XX, 5.0, 53) - 0.5), 4))
    for x in range(3, 64, 14):
        T.put(box(x + 3, r + 3, x + 12, r + 3), 'pa_steel', 1.6)


# ---- the eagle, drawn by hand in three sizes. N near wing, L its lit leading edge, n its trailing feathers, F far wing, k finger tips, B back, b belly, W head, w its shade, e eye, y bill, T tail, t its shade
GLIDE = ['.................kkk....',
         '...............kFFFkk...',
         '.............FFFFFFk....',
         '...........FFFFFFF......',
         '..WWW....FFFFFFF........',
         '.WeWWW.BBFFFF...........',
         'yyWWWWBBBBBBBBbbTTT.....',
         'y.wWwwBBBBBBBBBTTTTT....',
         '....bBBBBBBBBbb.TTTTT...',
         '...LNNNNNNb......ttT....',
         '...LNNNNNNNn............',
         '....LLNNNNNNNn..........',
         '......LLNNNNNNNnn.......',
         '.........LLNNNNNNkk.....',
         '.............kNNk.k.....',
         '...............kk.......']
UP = ['.........k..k...........',
      '........kNk.k...........',
      '........LNNkNk.kk.......',
      '........LNNNNkFFk.......',
      '........LNNNNnFFF.......',
      '.......LNNNNnFFF........',
      '.......LNNNNnFF.........',
      '..WWW..LNNNNnF..........',
      '.WeWWWBLNNNNBb..........',
      'yyWWWWBBNNNBBBbbTTT.....',
      'y.wWwwBBBBBBBBBTTTTT....',
      '....bbBBBBBBBb..TTTTT...',
      '......bbbbbb.....ttT....']
DOWN = ['..WWW...................',
        '.WeWWWBBBBBBb...........',
        'yyWWWWBBBBBBBBbbTTT.....',
        'y.wWwwLNNNNBBBBTTTTT....',
        '....LNNNNNNnBb..TTTTT...',
        '....LNNNNNNnF....ttT....',
        '.....LNNNNNnFF..........',
        '......LNNNNnFF..........',
        '......LNNNNNnFk.........',
        '.......LNNNNnkk.........',
        '........NNNNnk..........',
        '........kNkNk...........',
        '.........k.k............']
MIDDLE = ['...kk.......',
          '..kFFF......',
          '...FFFF.....',
          '....FFF..WW.',
          'TTBBBBBBWWWy',
          'TTTBBBBBBW..',
          '.T.nNNNNNL..',
          '..nNNNNNL...',
          '.kNNNN......',
          '.kk.........']
MIDDLE_UP = ['....k.k.....',
             '....NNkFk...',
             '....NNNFF...',
             '....NNNNF...',
             '....NNNNBWW.',
             'TTTBBNNBBWWy',
             'TTTBBBBBBww.',
             '.T..bbbb....']
SMALL = ['..kFF....',
         'TTBBFFWW.',
         'TTBBBBWWy',
         '..NNNNL..',
         '.kNNN....']
SMALL_UP = ['..k.k....',
            '..NNFk...',
            '..NNNF...',
            '..NNNBWW.',
            'TTBBBBWWy',
            'TT.bbb...']
SMALL_DOWN = ['......WW.',
              'TTBBBBWWy',
              'TTNNNNB..',
              '..NNNN...',
              '..kNNF...',
              '..k.k....']
EAGLE = dict(N=('pa_eagle', 2.6), L=('pa_eagle', 5.0), n=('pa_eagle', 1.4), k=('pa_eagle', 0.2), F=('pa_eagle', 1.2), B=('pa_eagle', 3.8), b=('pa_eagle', 1.6), W=('pa_eagle', 9.4), w=('pa_eagle', 7.4), e=('pa_hair', 0.0), y=('pa_paint_yellow', 5.6), T=('pa_eagle', 9.2), t=('pa_eagle', 7.0))

# pose: drawing, column of its middle, row of its middle against the horizon, facing right. It rises out of the depth beside us, glides away behind the hemlocks, comes round far below and passes under our feet
NEAR_ = {25: (UP, 30.5, 45), 26: (GLIDE, 32.5, 36), 27: (DOWN, 30.5, 32), 28: (GLIDE, 28, 28.5), 29: (UP, 26, 26), 30: (GLIDE, 24, 24.5), 31: (DOWN, 21.5, 23.5), 0: (GLIDE, 19, 23), 1: (GLIDE, 16, 22.8), 2: (GLIDE, 12.5, 22.6), 3: (GLIDE, 9, 22.5), 4: (GLIDE, 5, 22.5), 5: (GLIDE, 0.5, 22.5), 6: (GLIDE, -4.5, 22.5)}
FAR_ = {10: (SMALL, 12, 22), 11: (SMALL_UP, 15, 20.5), 12: (SMALL, 18, 24), 13: (SMALL_DOWN, 21, 25.6), 14: (MIDDLE, 24, 27), 15: (MIDDLE_UP, 27, 28.4), 16: (MIDDLE, 30, 34), 17: (MIDDLE, 32.5, 39)}


def eagle(T, art, p):
    H = VIEW[art]['level']
    for table, flip in ((NEAR_, False), (FAR_, False)):
        if p in table:
            rows, x, y = table[p]
            y = H + y * VIEW[art]['drop']
            x0, foot = int(round(x - len(rows[0]) / 2)), int(round(y + len(rows) / 2))
            assert art or foot - len(rows) + 1 >= 28, p
            T.sprite(rows, x0, foot, EAGLE, flip)
# ---- the two at the rail, drawn by hand. Adult: U u v hat, g hair, l s S skin from light to shade, a ear, e eye, n nose, m mouth, c scarf, i j J coat, r R z sleeve, M mitten, k K o field glasses
BODY = ['.ijjjjjjjJ......',
        '.ijjjjjjjJ......',
        'ijjjjjjjjJ......',
        'zzzzzzzzzz......',
        'ijjjjjjjjJ......',
        'ijjzzzjjjJ......',
        'ijjjjjjjjJ......',
        'ijjjjjjjJJ......',
        'ijjjjjjjJJ......']
HAT = ['...UUuuu........',
       '..UUuuuuuu......',
       '..Uuuuuuuu......',
       '..vVvVvVvV......']
GROWN = {
    'peer': HAT + ['..ggsslll.......',
                   '..ggaslkKKK.....',
                   '..gSsslMMKKKo...',
                   '...SsslMMrKKo...',
                   '....SSssrrR.....',
                   '...cccccrrR.....',
                   '..jcccczrrz.....',
                   '.ijjjjzrrRz.....',
                   '.ijjjzrrRz......',
                   '.ijjjzrRz.......'] + BODY[1:],
    'rest': HAT + ['..ggsslll.......',
                   '..ggaslel.......',
                   '..gSssslln......',
                   '...Sslsml.......',
                   '....SSss........',
                   '...ccccc........',
                   '..jcccccj.......',
                   '.ijzrrjjjkK.....',
                   '.ijzrrRjMMKK....',
                   '.ijjzrrRMMKo....'] + BODY[1:],
    'front': HAT + ['..gllllllg......',
                    '..alellela......',
                    '...llnllS.......',
                    '...llmmlS.......',
                    '....llSS........',
                    '...cccccc.......',
                    '..jcccccjj......',
                    '.irzjjjjzrJ.....',
                    '.irrzjjzrrJ.....',
                    '.izrrMMrrzJ.....',
                    '.ijzKMMKzjJ.....',
                    '.ijjkKKkjjJ.....'] + BODY[3:]}
GROWN['up'] = ['....UUuuu.......',
               '...UUuuuuu......',
               '..UUuuuuuV......',
               '..vVvVvVvlKKo...',
               '..ggsslkKKKKo...',
               '..ggaslkKKMM....',
               '..gSssslMMMM....',
               '...SssslrRr.....'] + GROWN['peer'][8:]
# the child: T t q hat, g hair, x X coat, w W sleeve, the rest as above
SMALL_BODY = ['.....xxxxxxX....',
              '.....xxxxxxX....',
              '.....xxxxxxX....',
              '.....xxxxxXX....']
CAP = ['......Tttt......',
       '.....TTtttt.....',
       '.....Tttttt.....',
       '.....qQqQqQ.....']
FACE = ['.....llssgg.....',
        '.....lelsag.....',
        '....nllssSg.....',
        '.....lmssS......',
        '......lsS.......']
CHILD = {
    'point': ['......Tttt......',
              '.....TTtttt.....',
              '.....Tttttt.....',
              '.....qQqQqQ.....',
              'M....llssgg.....',
              'MM...lelsag.....',
              '.wwwnllssSg.....',
              '.wwwwlmmsS......',
              '..wwwwlsS.......',
              '...wwwcccxxz....',
              '....wwxxxxwwwwwMM',
              '.....Xxxxxzwwww.',
              '.....xxxxxxz....'] + SMALL_BODY[1:],
    'low': CAP + FACE + ['....wwcccxx.....',
                         '..wwwwxxxxxX....',
                         'MMww.xxxxxxX....',
                         'MM...xxxxxxX....'] + SMALL_BODY[1:],
    'watch': CAP + FACE + ['.....xcccxx.....',
                           '.....xwwxxX.....',
                           '....xwwxxxX.....',
                           '...MMwxxxxX.....'] + SMALL_BODY[1:],
    'laugh': CAP + ['.....gllllg.....',
                    '.....lellel.....',
                    '.....llnllS.....',
                    '.....llmmlS.....',
                    '......llS.......',
                    '.....xcccxx.....',
                    '.....wxxxxw.....',
                    '.....wwMMww.....',
                    '.....xxMMxX.....'] + SMALL_BODY[1:]}


def outfit(hat, rim, hair, skin, coat, scarf, tone):
    return dict(U=(hat[0], hat[1] + 1.2), u=hat, v=rim, V=(rim[0], rim[1] - 1.4), Q=(rim[0], rim[1] - 1.2), T=(hat[0], hat[1] + 1.2), t=hat, q=rim, g=hair, l=('pa_skin', skin + 0.8), s=('pa_skin', skin), S=('pa_skin', skin - 0.8), a=('pa_skin', skin - 0.4), n=('pa_skin', skin + 1.0), m=('pa_skin', skin - 1.8), e=('pa_hair', 0.0),
                c=scarf, i=(coat, tone + 1.2), j=(coat, tone), J=(coat, tone - 1.4), r=(coat, tone + 1.0), R=(coat, tone - 0.4), z=(coat, tone - 1.6), x=(coat, tone), X=(coat, tone - 1.4), w=(coat, tone + 1.0), W=(coat, tone - 1.0), M=('pa_wool', 3.0),
                k=('pa_hair', 0.2), K=('pa_hair', 1.6), o=('pa_ice', 6.0))


ADULT = outfit(('pa_denim', 4.0), ('pa_denim', 6.0), ('pa_hair', 3.0), 3.8, 'pa_cloth_rust', ('pa_wool', 6.0), 4.2)
KID = dict(outfit(('pa_cloth_red', 5.0), ('pa_cloth_red', 7.0), ('pa_hair', 4.4), 5.6, 'pa_cloth_teal', ('pa_cloth_yellow', 3.2), 3.8), M=('pa_cloth_yellow', 5.8), w=('pa_cloth_teal', 5.2))

# pose: the grown-up's drawing and way (1 right), the child's drawing and way
ACT = {}
for a, b, who in ((0, 4, ('peer', 1)), (5, 5, ('rest', 1)), (6, 6, ('front', 1)), (7, 8, ('rest', -1)), (9, 14, ('up', -1)), (15, 15, ('rest', -1)), (16, 16, ('front', 1)), (17, 18, ('rest', 1)), (19, 31, ('peer', 1))):
    for p_ in range(a, b + 1):
        ACT[p_] = [who]
for a, b, who in ((0, 5, ('point', -1)), (6, 8, ('watch', -1)), (9, 10, ('laugh', -1)), (11, 16, ('low', -1)), (17, 17, ('laugh', -1)), (18, 24, ('watch', 1)), (25, 25, ('laugh', -1)), (26, 26, ('watch', -1)), (27, 31, ('point', -1))):
    for p_ in range(a, b + 1):
        ACT[p_].append(who)


def people(T, art, p):
    (a, way), (c, to) = ACT[p]
    foot = 63 if art else 66                             # lower on the face, to leave the bend of the creek open
    T.sprite(GROWN[a], 47 if way > 0 else 42, foot, ADULT, way < 0)
    T.sprite(CHILD[c], 30 if to < 0 else 32, foot, KID, to > 0)
    if p in (1, 3):                                       # two tugs at the coat
        for x, (name, step) in ((44, KID['M']), (45, KID['M']), (46, ADULT['i'])):
            T.dot(x, foot - 5, name, step)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        walls(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    im, sun = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    w, U = sunlight(T, art, p)
    T.lay(im)
    U.lay(sun)
    im = im + (sun - im) * w[..., None]
    F = Tones()
    eagle(F, art, p)
    rim(F, art)
    people(F, art, p)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gorge')


if __name__ == '__main__':
    skies = {'slate': [(y, pk.shade('pa_slate', s)) for y, s in VIEW[False]['sky'] if y <= 24]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
