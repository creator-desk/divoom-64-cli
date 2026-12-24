"""water-gap-eagles: the Delaware Water Gap in low winter sun, a pair of bald eagles on a bare snag above the drifting ice; Pennsylvania, on a 64x64 LED panel.

The picture. We look up the river from our own bank, a clear afternoon in December with the sun low behind us on the left. One long level ridge is cut to the water by the river: the right wall of the gap glows rose and gold down to the shadow line, the left one keeps the sun only on its crest. The beds of rock in both tilt
the same way, up to the right. The valley, the near bank and the river lie in blue shade; the light of the sky in the gap and of the lit wall lies on the water between the floes. A dead tree stands at the left edge, and on its one long limb sit two small eagles.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). Both watch a stick float off on a floe; they look at each other, and one leaves across the gap. It comes back with a stick far too long, whose end shoves the other bird along the limb. That one gives it a look, while the bringer looks away;
then it takes the other end, they lift the stick together and lay it down, and it slides off, falls and lands on a floe. Both heads follow it.

How the loop closes. The stick that falls at the end is the one that drifts out of the picture at the beginning of the next loop, on the same floe; the empty floe that will catch the next one comes down a loop behind it. All the ice moves 192 m a loop and repeats after exactly that far. The eagle leaves and returns past the same edge.

The face. The horizon lies 13.5 rows lower than in the art and the view is wider, so the crest is on row 27 to 28 and clock and date stand on plain deep blue sky with the light text pair. Nothing changes at x 10-54 above row 28.

Facts, from written sources (the National Park Service's geodiversity atlas and winter eagle newsletter, Wikipedia's article on the gap, a field guide to the geology of the region): the river has cut 370 m deep through one long ridge of nearly even height; the gap is up to 400 m wide at the river and 1.6 km between the two summits; the ridge is hard
grey quartzite and conglomerate whose beds are tilted, about 50 degrees on the north side and 25 on the south; ten to twenty bald eagles winter there from early December on, because the river never freezes over entirely.

The camera. `survey` lays ridge, gap and river out in metres and sends nine rays through each pixel from a point 56 m above the water. `flow` gives each point its place along and across the river, so that the floes follow its bends.

Where it departs from them. The walls slope 50 to 58 degrees where the real ones average about 32, so that the level crest still shows on both sides of the notch. The beds tilt by one angle on both sides. The course of the river below the gap is invented. The river is about 210 m wide in the gap. The eagles are 11 to 13 px tall for 0.85 m, and the stick 25 px, near 2 m.
The floe with the stick is drawn several times larger than it would be so far away, so that it can be followed, and moves a little faster than the ice around it.

New here for the series: the ramps pa_gapsky, pa_gaprock, pa_gapwood, pa_gapshade, pa_gapsnow, pa_gapwater, pa_floe and pa_snag; the helpers `flow`, `ground`, `survey`, `beds`, `walls`, `mirror`, `floes`, `level`, `ice`, `raft`, `stroke`, `snag`, `bird`, `stick`, `pair`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'water-gap-eagles'
FRAMES, SPEED = 48, 200
META = {"title": "Delaware Water Gap", "category": "nature",
        "description": "Low winter sun lights the great notch the Delaware cut through its ridge. On a bare snag a bald eagle brings home a stick far too long, its mate helps lay it down, and the river takes it, once again. "
                       "#pennsylvania #baldeagle #pixelart"}
# the series' text pairs: light for dusk, blue hour, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the opener
    'pa_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'pa_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'pa_cliff': pk.make_ramp(['#362848', '#6C4854', '#A8705C', '#D8A070', '#F4CC94', '#FFF0CC']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    # ---- new here
    'pa_gapsky': pk.make_ramp(['#163E66', '#2A6288', '#5492A8', '#A2C2B8', '#ECD8AE', '#FFEDCC']),   # fine: a clear winter afternoon: deep teal blue (0-3), pale aqua (5-6), straw and cream low down (7-10)
    'pa_gaprock': pk.make_ramp(['#4A2C50', '#7E4658', '#B8685C', '#E2946A', '#F8C48C', '#FFE8C0']),   # fine: quartzite beds in the last low sun, rose to gold
    'pa_gapwood': pk.make_ramp(['#3C2C54', '#644460', '#8E6068', '#B88474', '#DCAE8C', '#F6D8B4']),   # fine: bare woods in the same sun
    'pa_gapshade': pk.make_ramp(['#1E2E58', '#32487A', '#4C6696', '#6E88B0', '#9CB0C8', '#D2DCE0']),   # fine: woods and rock in blue shade, hazed by distance
    'pa_gapsnow': pk.make_ramp(['#5A4A7E', '#907094', '#C894A0', '#F0BCA4', '#FCDCB8', '#FFF4DC']),   # fine: snow on ledges in the same sun
    'pa_gapwater': pk.make_ramp(['#10244A', '#1E4068', '#3E6888', '#8E8896', '#E4AC88', '#FFE4B8']),   # fine: the river in shade with the gap's light in it: deep blue (0-3), steel (4), rose grey (6), gold (8-10)
    'pa_floe': pk.make_ramp(['#2C4672', '#4C6C96', '#7C98B8', '#A8BCD0', '#D2DAE0', '#FFF0DC']),   # fine: ice floes in blue shade
    'pa_snag': pk.make_ramp(['#262440', '#4A465C', '#767080', '#A49C9C', '#D2C6B4', '#F8ECD2']),   # a dead tree, barkless and silver, warm where the light finds it
})
FINE = ('pa_river', 'pa_ice', 'pa_snow', 'pa_snowshade', 'pa_gapsky', 'pa_gaprock', 'pa_gapwood', 'pa_gapshade', 'pa_gapsnow', 'pa_gapwater', 'pa_floe')   # quarter steps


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


# ---- the ridge and its gap, laid out in metres. x: across, to the right; y: away from us, up the river; z: height above the water. The ridge runs along x at y = 0

CREST = 350.0
VIEW = {True: dict(cam=(-330.0, -1900.0, 56.0), f=140.0, look=9.8, level=30.0, slope=(1.50, 1.62)),
        False: dict(cam=(-330.0, -1960.0, 56.0), f=103.0, look=7.4, level=43.5, slope=(1.2, 1.34))}
SKY = {True: [(0, 1.4), (6, 2.4), (13, 4.4), (20, 6.6), (28, 8.4), (34, 9.2)],
       False: [(0, 0.5), (12, 1.1), (24, 1.9), (26, 2.6), (29, 4.4), (34, 6.8), (40, 8.4), (45, 9.2)]}
# the middle of the river, downstream: out of the hills on the left, straight through the gap, across the flats towards us, then away to the right in front of our bank
COURSE = [(-1500, 2300), (-700, 1500), (-120, 900), (50, 420), (60, 0), (55, -350), (-10, -800), (-140, -1100), (-285, -1350), (-270, -1545), (40, -1655), (500, -1700), (1500, -1720)]


def _course():
    """The river's middle line in 8 m pieces: x, y and the distance along it."""
    q = np.array(COURSE, float)
    out = []
    for i in range(len(q) - 1):
        a, b, c, d = q[max(0, i - 1)], q[i], q[i + 1], q[min(len(q) - 1, i + 2)]
        for t in np.arange(0, 1, 8.0 / np.hypot(*(c - b))):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    out = np.array(out)
    return out, np.concatenate([[0], np.cumsum(np.hypot(*np.diff(out, axis=0).T))])


_MAP = {}


def flow(x, y):
    """For points of the plain: how far down the river they lie, and how far from its middle (negative on our left as we look up it)."""
    if not _MAP:
        c, s = _course()
        gx, gy = np.arange(-1700, 1700, 12.0), np.arange(-2300, 2500, 12.0)
        X, Y = np.meshgrid(gx, gy)
        k = np.stack([((c[:, 0] - a) ** 2 + (c[:, 1] - b) ** 2).argmin() for a, b in zip(X.ravel(), Y.ravel())])
        d = c[np.minimum(k + 1, len(c) - 1)] - c[np.maximum(k - 1, 0)]
        d /= np.hypot(*d.T)[:, None]
        r = np.stack([X.ravel(), Y.ravel()], 1) - c[k]
        _MAP['s'] = (s[k] + (r * d).sum(1)).reshape(X.shape)
        _MAP['u'] = (-d[:, 1] * r[:, 0] + d[:, 0] * r[:, 1]).reshape(X.shape)
    fx, fy = np.clip((x + 1700) / 12.0, 0, 281.9), np.clip((y + 2300) / 12.0, 0, 397.9)
    i, j = fx.astype(int), fy.astype(int)
    a, b = fx - i, fy - j
    return [(m[j, i] * (1 - a) + m[j, i + 1] * a) * (1 - b) + (m[j + 1, i] * (1 - a) + m[j + 1, i + 1] * a) * b for m in (_MAP['s'], _MAP['u'])]


def half(s):
    """Half the river's width at a distance along it, wandering a little."""
    return np.interp(s, [0, 2300, 3300, 4300, 6000], [120, 106, 118, 140, 150]) + 7 * np.sin(s / 170.0)


def ground(x, y, art):
    """The land's height: one long level ridge, cut to the water by the river; low ground before it, hazy hills far behind."""
    s, u = flow(x, y)
    au = np.abs(u) - half(s)
    r = 1 - np.where(y < 0, np.clip(-(y + 40) / 640, 0, 1.2), np.clip((y - 60) / 760, 0, 1.2))
    rough = vn(x, y, 130, 3) - 0.5
    gully = 1 - np.abs(vn(x + 0.25 * y, y * 0.12, 105, 7) - 0.5) * 2                 # small side valleys that run down the ridge's face
    ridge = CREST * np.clip(r, 0, 1) ** 0.9 - 60 * gully ** 3 * np.clip(r * (1 - r) * 4, 0, 1) + 4 * (vn(x, y * 0.3, 210, 4) - 0.5)
    sl = np.where(u < 0, VIEW[art]['slope'][0], VIEW[art]['slope'][1])
    bed = np.sin((z_bed(x, y, 0) + au * sl) / 30.0)                                   # hard beds stand out as steps
    wall = np.maximum(0, au) * sl * (1 + 0.16 * rough) + 7 * bed * np.clip(au / 40, 0, 1)
    k = 26.0
    hill = np.minimum(ridge, wall) - k * 0.25 * np.clip(1 - np.abs(ridge - wall) / k, 0, 1) ** 2
    plain = np.minimum(8 + 20 * vn(x, y, 340, 6), np.maximum(0, au) * 0.25)
    far = np.where(y > 2400, 210 * np.clip((y - 2400) / 2600, 0, 1) * (0.55 + 0.6 * vn(x, y * 0.4, 1500, 8)), 0)
    return np.where((au <= 0) & (y < 2400), 0.0, np.maximum(np.maximum(hill, plain * (y < 2400)), far))


def z_bed(x, y, z):
    """Where a point lies in the pile of beds, which all tilt one way, up to the right and down away from us, on both sides of the gap alike."""
    return z - 0.38 * x + 0.30 * y


def survey(art, fine=3):
    """What the camera sees through each pixel: how far, where, how high, how the ground leans, where the water is."""
    V = VIEW[art]
    cx, cy, cz = V['cam']
    g = (np.arange(N * fine) + 0.5) / fine
    X, Y = np.meshgrid(g, g)
    a = np.radians(V['look'])
    px, rise = (X - 32) / V['f'], (V['level'] - Y) / V['f']
    dx, dy = np.sin(a) + px * np.cos(a), np.cos(a) - px * np.sin(a)
    t, hit = np.full(X.shape, 120.0), np.zeros(X.shape, bool)
    for _ in range(900):
        h = ground(cx + dx * t, cy + dy * t, art)
        z = cz + rise * t
        hit |= (z <= h)
        t = np.where(hit | (t > 9000), t, t + np.maximum(0.5, np.minimum(0.3 * (z - h), t * 0.02)))
        if (hit | (t > 9000)).all():
            break
    x, y, z = cx + dx * t, cy + dy * t, cz + rise * t
    e = 6.0
    gx = (ground(x + e, y, art) - ground(x - e, y, art)) / (2 * e)
    gy = (ground(x, y + e, art) - ground(x, y - e, art)) / (2 * e)
    s, u = flow(x, y)
    wet = hit & (np.abs(u) < half(s)) & (y < 2400)
    flat = np.where(rise < -1e-6, cz / np.maximum(1e-6, -rise), 9000)                 # water is level: take it exactly
    x, y, t = np.where(wet, cx + dx * flat, x), np.where(wet, cy + dy * flat, y), np.where(wet, flat, t)
    s, u = flow(x, y)
    cells = lambda v: v.reshape(N, fine, N, fine).swapaxes(1, 2).reshape(N, N, fine * fine)      # noqa: E731
    return {k: cells(v) for k, v in dict(hit=hit, t=t, x=x, y=y, z=z, gx=gx, gy=gy, wet=wet, s=s, u=u).items()}


_SEEN = {}


def seen(art):
    if art not in _SEEN:
        _SEEN[art] = survey(art)
    return _SEEN[art]


def shade_top(x, y):
    """How high the shadow of the hills behind us still reaches: low on the right wall, almost to the crest on the left."""
    return np.interp(x - 0.15 * y, [-900, -250, 60, 420, 900], [300, 262, 140, 52, 30]) + 26 * (vn(x, y, 150, 9) - 0.5)


# the pile of beds from the bottom up: (thickness in metres, hard rock or woods, tone)
BEDS = [(40, 0, 0.0), (62, 1, 0.5), (34, 0, -0.3), (96, 1, 0.0), (28, 0, 0.2), (44, 1, 0.9), (52, 0, 0.0), (80, 1, -0.4), (30, 0, 0.3)]


def beds(b):
    """Which bed a height in the pile belongs to: (hard, tone, how far up inside the bed from 0 to 1)."""
    b = np.mod(b, sum(t for t, _, _ in BEDS))
    hard, tone, part = np.zeros(b.shape), np.zeros(b.shape), np.zeros(b.shape)
    lo = 0.0
    for t, h, s in BEDS:
        m = (b >= lo) & (b < lo + t)
        hard[m], tone[m], part[m] = h, s, ((b - lo) / t)[m]
        lo += t
    return hard, tone, part


def walls(T, art):
    """The gap itself: sky, far hills, the two shoulders of one ridge with their tilted beds, sun above and blue shade below."""
    S = seen(art)
    T.put(YY >= 0, 'pa_gapsky', whole(sky_steps(SKY[art], YY), 4))
    land = S['hit'].mean(-1) >= 0.5
    land = land | (shifted(land, 1, 0) & shifted(land, -1, 0) | shifted(land, 0, -1) & shifted(land, 0, 1))
    land &= shifted(land, 1, 0) | shifted(land, -1, 0) | (XX < 1) | (XX > 62)
    wet = S['wet'].mean(-1) >= 0.5
    t, x, y, z, u = (np.median(S[k], -1) for k in ('t', 'x', 'y', 'z', 'u'))
    gx = np.median(S['gx'], -1)
    n = np.sqrt(S['gx'] ** 2 + S['gy'] ** 2 + 1)
    lit = np.clip(((S['gx'] * 0.72 + S['gy'] * 0.50 + 0.42) / n).mean(-1), 0, 1)
    ridge = land & (t < 4000) & ~wet
    sun = tidy(ridge & (z > shade_top(x, y)) & (t < 3200) & ~((x < 0) & (z < 200)))
    hard, tone, part = beds(z_bed(x, y, z))
    grain = vn(XX, YY, 1.6, 12) - 0.5
    broad = vn(XX, YY, 5.0, 13) - 0.5
    face = (gx > 0.55) | (u < 0) & (gx < -0.55)                                      # the walls of the cut
    front = ridge & ~face & (z > 40)
    outcrop = front & (hard > 0) & (vn(x, y, 170, 15) > 0.52)
    rock = ridge & (z > 24) & ((hard > 0) & face | outcrop)
    haze = 1.0 * np.clip((t - 1300) / 1200, 0, 1)
    T.put(land, 'pa_gapshade', whole(2.7 + 2.0 * lit + 0.8 * grain + 0.7 * broad + haze, 4))
    T.put(rock & ~sun, 'pa_gapshade', whole(4.7 + 0.5 * tone + 0.6 * grain + haze, 4))
    T.put(sun, 'pa_gapwood', whole(2.8 + 3.6 * lit + 0.9 * grain + 0.6 * broad, 4))
    T.put(rock & sun, 'pa_gaprock', whole(3.4 + 3.4 * lit + 0.7 * tone + 0.7 * grain, 4))
    T.lift(front & ~sun & (hard > 0) & (x < 300), 0.8)                           # the same beds show through the woods in the shade
    # snow lies on top of the hard beds and on the crest
    ledge = ridge & (hard > 0) & (z > 24) & (part > 0.78) & (face & (vn(XX, YY, 3.0, 16) > 0.35) | outcrop)
    runs = (shifted(ledge, 1, 0) | shifted(ledge, 1, 1)) & (shifted(ledge, -1, 0) | shifted(ledge, -1, -1))      # long ones only, climbing to the right with their beds
    ledge &= runs | shifted(runs & ledge, 1, 0) | shifted(runs & ledge, -1, 0) | sun
    T.put(ledge & sun, 'pa_gapsnow', whole(6.4 + 1.6 * grain, 4))
    T.put(ledge & ~sun, 'pa_snowshade', whole(5.2 + 1.0 * grain, 4))
    far = land & (t > 4000)
    T.put(far, 'pa_gapshade', whole(6.8 + 0.8 * grain, 4))
    low = ridge & (z < 34) & (y < -250)
    T.put(low, 'pa_snowshade', whole(4.4 + 0.8 * grain - 0.6 * broad, 4))
    # bare woods and a few hemlocks at the foot of the ridge hide where the slope meets the flats
    foot = ridge & (y < -250) & (z < 40 + 60 * vn(XX, 0 * YY, 4.0, 17)) & (z > 9 + 16 * vn(XX, 0 * YY, 3.0, 18)) & (t > 800)
    T.put(foot, 'pa_gapshade', whole(1.9 + 1.3 * vn(XX, YY, 1.3, 19), 4))
    T.put(wet, 'pa_gapwater', 2.0)
# ---- the river: the gap's light lying on it, and ice floes that all drift at one speed

DRIFT = 192.0                            # how far the ice drifts in a loop, in metres; the floes repeat after it
CELL = 32.0
NEAR_BANK = -1                           # the sign of the river's side nearest to us, where less ice drifts


def mirror(T, art):
    """The river's own colour: each pixel shows what stands as far above the horizon as it lies below it, darkened and drawn into the water's ramp."""
    H = VIEW[art]['level']
    wet = T.isa('pa_gapwater')
    im = np.zeros((N, N, 3))
    T.lay(im)
    luma = im @ [0.299, 0.587, 0.114]
    warm = im[..., 0] - im[..., 2]
    up = 2 * H - (YY + 0.5) - 0.5
    row = np.clip(np.round(up), 0, N - 1).astype(int)
    a, w = luma[row, XX.astype(int)], warm[row, XX.astype(int)]
    step = np.interp(a, [60, 95, 120, 150, 200, 220], [1.8, 2.3, 2.8, 4.4, 7.4, 8.4]) + np.clip(w, 0, 90) / 90 * 1.2
    step = np.where(up < 0, 2.6, step)
    # each row smears its light sideways and slips a little against the next, as water does
    pad = np.pad(step, ((0, 0), (12, 12)), mode='edge')
    slip = np.round(5.0 * (_hash(0, YY[:, 0], 41) - 0.5)).astype(int)
    step = np.stack([np.mean([pad[y, 12 + slip[y] + d:12 + slip[y] + d + N] for d in range(-4, 5)], 0) for y in range(N)])
    step -= 3.0 * np.clip((14 - XX) / 14, 0, 1) * np.clip((step - 2.6) / 3, 0, 1)      # the lit crest on the left leaves only a trace
    streak = vn(XX / 11.0, YY, 1.0, 42) - 0.5
    T.put(wet, 'pa_gapwater', whole(step - 0.02 * (YY - H) + 1.3 * streak, 2))


def floes(art, p):
    """The ice at a pose: how much of each pixel it covers, and a tone for each floe. Cells of jittered points, angular where they touch, some left open."""
    S = seen(art)
    s, u = S['s'] - DRIFT * p / BEATS, S['u']
    n = int(DRIFT / CELL)
    i, j = np.floor(s / CELL), np.floor(u / CELL)
    d1, d2 = np.full(s.shape, 1e9), np.full(s.shape, 1e9)
    who, tone = np.zeros(s.shape), np.zeros(s.shape)
    lane = np.zeros(s.shape)
    for a in range(-2, 3):
        for b in range(-2, 3):
            ci, cj = i + a, j + b
            k = np.mod(ci, n)
            x = (ci + 0.15 + 0.7 * _hash(k, cj, 61)) * CELL
            y = (cj + 0.15 + 0.7 * _hash(k, cj, 62)) * CELL
            d = np.hypot(s - x, u - y) / (0.75 + 0.55 * _hash(k, cj, 63))
            near = d < d1
            d2 = np.where(near, d1, np.minimum(d2, d))
            who = np.where(near, _hash(k, cj, 64), who)
            tone = np.where(near, _hash(k, cj, 65), tone)
            lane = np.where(near, y, lane)
            d1 = np.where(near, d, d1)
    on = S['wet'] & (d2 - d1 > 4.0) & (d1 < 19) & (who < np.interp(lane * NEAR_BANK, [20, 60], [0.30, 0.16]))
    return on.mean(-1), np.median(tone, -1)


def level(on):
    """Only what runs at least three pixels along a row: ice lies flat, so uprights and specks go."""
    core = on & shifted(on, 1, 0) & shifted(on, -1, 0)
    return core | shifted(core, 1, 0) | shifted(core, -1, 0)


def ice(T, art, p):
    c, tone = floes(art, p)
    t = np.median(seen(art)['t'], -1)
    wet = T.isa('pa_gapwater')
    on = wet & (c >= np.where(t > 650, 0.7, 0.5))
    on |= wet & (shifted(on, 1, 0) & shifted(on, -1, 0) | shifted(on, 0, 1) & shifted(on, 0, -1))      # cracks one pixel wide would be teeth
    clear = np.ones((N, N), bool)
    for q, x, y in raft_at(art, p):                                          # open water round the floe that carries the stick
        clear &= np.hypot((XX - x) / 16.0, (YY - y - 2.0) / 11.0) > 1
    on = level(on & clear)
    some = wet & clear & ~on & (c >= 0.2) & (t < 520) & level(c >= 0.2)
    T.put(some, 'pa_floe', 2.2)
    T.put(on, 'pa_floe', whole(3.6 + 1.0 * tone + 1.2 * np.clip((t - 320) / 500, 0, 1), 4))
    edge = on & ~shifted(on, 0, -1) & (t < 520)
    T.lift(edge, -1.2)
    return on


# ---- the floe that carries the stick away

LANDS = 30                               # the pose at which the stick comes down on it
RAFT = ['..iiiiiiiiii....',
        'iiiiiiiiiiiiiii.',
        '.iijiiiiiiiiiiii',
        '...jjjj.jjjjjj..']


def raft_at(art, p):
    """Where that floe is, for the lap that carries a stick and the one behind it: poses since the stick came down, column, row."""
    x0, y0 = PLACE[art]['floe']
    return [(q, x0 + q * (2.6 + 0.035 * q), y0 + 0.17 * q - 0.004 * q * q) for q in (p - LANDS, p - LANDS + BEATS) if -14 <= q <= 16]


def raft(T, art, p):
    """One larger floe that drifts with the rest, empty as it comes down and with a stick on it from LANDS on; the next one follows a loop behind."""
    for q, x, y in raft_at(art, p):
        x, y = int(round(x)), int(round(y))
        F = Tones()
        F.sprite(RAFT, x - 8, y + 2, dict(i=('pa_floe', 5.2), j=('pa_floe', 3.0)))
        T.put((F.step >= 0) & T.isa('pa_gapwater', 'pa_floe'), 'pa_floe', F.step)
        if q >= 0:
            for i in range(11):
                T.dot(x - 5 + i, y - (1 if i > 5 else 0), 'pa_timber', 2.2)
            T.dot(x + 4, y - 2, 'pa_timber', 2.2)
            T.dot(x + 5, y - 3, 'pa_timber', 2.2)
# ---- the snag: a dead tree at our edge of the river, one long limb out over the water

PLACE = {True: dict(limb=35, floe=(37, 57)), False: dict(limb=47, floe=(37, 58))}


def stroke(T, pts, wide, step, name='pa_snag'):
    """A limb through (x, row) points, its width going from wide[0] to wide[1] pixels; lit along its upper and right-hand edge."""
    q = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    on = np.zeros((N, N), bool)
    for a in np.arange(0, d[-1] + 0.2, 0.25):
        x, y = np.interp(a, d, q[:, 0]), np.interp(a, d, q[:, 1])
        w = wide[0] + (wide[1] - wide[0]) * a / d[-1]
        n = max(1, int(round(w)))
        i, j = int(round(x - (n - 1) / 2)), int(round(y - (n - 1) / 2))
        flat = abs(q[-1, 0] - q[0, 0]) > abs(q[-1, 1] - q[0, 1])
        on |= box(i, j, i, j + n - 1) if flat else box(i, j, i + n - 1, j)
    T.put(on, name, step)
    return on


def snag(T, art):
    R = PLACE[art]['limb']
    bank = YY >= 57.5 + 0.30 * XX + 0.018 * XX ** 2 + 1.4 * (vn(XX, 0 * YY, 4.0, 73) - 0.5)               # the near bank, in shade
    T.put(bank, 'pa_snowshade', whole(4.2 - 0.25 * (YY - 58) + 0.9 * (vn(XX, YY, 3.0, 74) - 0.5), 4))
    T.put(bank & ~shifted(bank, 0, 1), 'pa_snowshade', 6.2)
    grain = vn(XX * 1.0, YY * 0.35, 1.2, 71) - 0.5
    on = stroke(T, [(5, R - 9), (7, R - 13), (11, R - 16), (12, R - 19)], (2, 1), 4.0)               # an upper limb, broken short
    on |= stroke(T, [(4, 61), (4, R + 14), (3.5, R + 4), (4.5, R - 6), (3, R - 14), (1, R - 21)], (5, 2), 3.8)
    on |= stroke(T, [(4, R + 6), (8, R + 2), (13, R), (30, R)], (4, 2), 5.0)
    on |= stroke(T, [(30, R), (33, R - 1), (35, R - 3)], (1, 1), 5.0)
    on |= stroke(T, [(3, R + 9), (0, R + 6)], (2, 1), 3.0)
    T.lift(on, 1.6 * grain)
    T.lift(on & ~shifted(on, -1, 0), 1.6)
    T.lift(on & ~shifted(on, 0, 1), 1.2)
    T.lift(on & ~shifted(on, 1, 0) & (XX < 8), -1.0)
    cap = shifted(on, 0, -1) & ~on & (vn(XX, 0 * YY, 2.6, 72) > 0.62) & (YY < R + 3) & (XX < 12)
    T.put(cap, 'pa_snowshade', 7.0)
# ---- the pair, drawn by hand facing right. W head, w its shade, e eye, y bill and feet, B body, N folded wing, n its darker feathers, m its lit fore-edge, b breast in shade, T tail, t its shade, F far wing, k finger tips, L leading edge
# standing drawings end with the feet; the row after them lies in front of the limb
STAND = ['...WWW..',
         '..WWWeW.',
         '..WWWWyy',
         '..wWWw.y',
         '.BBBbbL.',
         'mBBBBbL.',
         'NmBBBbb.',
         'NNmBBbb.',
         'nNNmBb..',
         '.nNNbb..',
         '..nny.y.',
         '.TTT....',
         '.TT.....']
DOWN_ = ['.........',           # looking down at the river
         '...BWWW..',
         '..BBWWWW.',
         '.BBBWWeWy',
         'mBBBwWWyy',
         'NmBBBb..y',
         'NNmBBbb..',
         'NNNmBbb..',
         'nNNNmb...',
         '.nNNbb...',
         '..nny.y..',
         '.TTT.....',
         '.TT......']
BACK = ['..WWW...',             # the head turned over the shoulder
        '.WeWWW..',
        'yyWWWW..',
        'y.wWWw..',
        '.BBBbbL.',
        'mBBBBbL.',
        'NmBBBbb.',
        'NNmBBbb.',
        'nNNmBb..',
        '.nNNbb..',
        '..nny.y.',
        '.TTT....',
        '.TT.....']
PREEN = ['........',            # the bill in the breast feathers
         '........',
         '..BBWWW.',
         '.BBBWWWW',
         'mBBBWWeW',
         'NmBBwyyW',
         'NNmBByb.',
         'NNNmBbb.',
         'nNNNmb..',
         '.nNNbb..',
         '..nny.y.',
         '.TTT....',
         '.TT.....']
TALL = ['...WWW..',             # neck stretched, watching something come
        '..WWWeW.',
        '..WWWWyy',
        '..wWWW.y',
        '..wWWw..',
        '..BBBbL.',
        '.mBBBbL.',
        '.NmBBbb.',
        '.NNmBb..',
        '.nNNbb..',
        '..nny.y.',
        '.TTT....',
        '.TT.....']
TOPPLE = ['.kk.........',       # knocked sideways, one wing thrown up for balance
          'kNNk........',
          '.NNNk.WWW...',
          '.nNNN.WWeW..',
          '..nNNmWWWyy.',
          '...nNmww..y.',
          '....BBBbb...',
          '...mBBBbL...',
          '..NmBBbb....',
          '..nNNBb.....',
          '.TT..y.y....',
          'TT..........']
FLY = ['..kkk..........',
       '...kFFF........',
       '.....FFFF......',
       '......FFFFWWW..',
       'TTT.BBBBBBWWeW.',
       'TTTBBBBBBBBWWyy',
       '.TT.bNNNNNNL..y',
       '...nNNNNNNL....',
       '..nNNNNNL......',
       '.kNNNN.........',
       '.kk............']
FLY_UP = ['.kk............',
          '..kNNk..kk.....',
          '...nNNNkFFk....',
          '....nNNNFFF....',
          '.....nNNNFWWW..',
          'TTT.BBNNNBWWeW.',
          'TTTBBBBBBBBWWyy',
          '.TT..bbbbb....y']
FLY_DOWN = ['..........WWW..',
            'TTT.BBBBBBWWeW.',
            'TTTBBBBBBBBWWyy',
            '.TT..bNNNNLb..y',
            '.....nNNNL.....',
            '.....nNNNLF....',
            '....nNNNLFF....',
            '....nNNLkF.....',
            '...kNNkk.......',
            '...k.k.........']
ALIGHT = ['.k.k........',        # wings high, feet out for the limb
          '.kNNk.kk....',
          '..NNNkFFk...',
          '..nNNNFFF...',
          '...nNNNFF.WW',
          '....NNNNBWeW',
          '....BBBBBWwy',
          '...BBBBBBb..',
          '..BBBBBBb...',
          '.TTBBbb.....',
          'TTT..y.y....',
          '.T..........']
EAGLE = dict(W=('pa_eagle', 9.2), w=('pa_eagle', 7.2), e=('pa_hair', 0.0), y=('pa_paint_yellow', 5.6), B=('pa_eagle', 3.7), m=('pa_eagle', 4.3), N=('pa_eagle', 2.4), n=('pa_eagle', 1.0), b=('pa_eagle', 2.6),
             T=('pa_eagle', 8.8), t=('pa_eagle', 6.8), F=('pa_eagle', 1.2), k=('pa_eagle', 0.2), L=('pa_eagle', 4.8))


def bird(T, rows, x, foot, flip=False):
    """An eagle with its middle on column x and its feet (or, in the air, its lowest row) on a row; the light from the gap edges its right-hand side."""
    F = Tones()
    on = F.sprite(rows, x - len(rows[0]) // 2, foot, EAGLE, flip)
    dark = on & F.isa('pa_eagle') & (F.step < 4)
    F.lift(dark & ~shifted(on, -1, 0), 1.5)
    for y, x_ in np.argwhere(on):
        T.dot(x_, y, F.names[F.name[y, x_]], F.step[y, x_])


# pose: (drawing, middle column, facing left); the one that stays, and the one that goes
STAYS = {0: (STAND, 13, 0), 3: (TALL, 13, 0), 10: (PREEN, 13, 0), 13: (TALL, 13, 0), 19: (TOPPLE, 10, 0), 20: (STAND, 8, 0),
         24: (DOWN_, 12, 0), 25: (STAND, 13, 0), 26: (DOWN_, 13, 0), 27: (STAND, 13, 0), 29: (DOWN_, 13, 0), 31: (STAND, 13, 0)}
GOES = {0: (DOWN_, 24, 0), 1: (BACK, 24, 0), 3: (DOWN_, 25, 0), 20: (STAND, 25, 1), 21: (BACK, 25, 1), 23: (DOWN_, 25, 1), 25: (STAND, 25, 1), 26: (DOWN_, 25, 1), 27: (BACK, 25, 1), 28: (DOWN_, 24, 0)}
# in the air: pose: (drawing, column of the middle, row of the middle against the limb, facing left)
AIR = {4: (FLY_UP, 31, -9, 0), 5: (FLY_DOWN, 36, -9, 0), 6: (FLY, 41, -8, 0), 7: (FLY_UP, 47, -8, 0), 8: (FLY, 52, -7, 0), 9: (FLY_DOWN, 58, -7, 0), 10: (FLY, 65, -6, 0),
       13: (FLY, 63, -11, 1), 14: (FLY_DOWN, 57, -10, 1), 15: (FLY_UP, 51, -9, 1), 16: (FLY, 46, -9, 1), 17: (FLY_DOWN, 39, -8, 1), 18: (ALIGHT, 29, -7, 1), 19: (ALIGHT, 28, -6, 1)}
# the stick: pose: (left end x, row; right end x, row), rows against the limb
STICK = {13: (47, -5, 73, -4), 14: (41, -4, 67, -5), 15: (36, -5, 62, -4), 16: (31, -4, 57, -5), 17: (24, -4, 50, -4), 18: (17, -5, 43, -3), 19: (14, -4, 40, -3), 20: (12, -2, 38, -2), 21: (12, -1, 38, -2), 22: (12, -1, 38, -2), 23: (12, -1, 38, -2),
         24: (16, -5, 41, -4), 25: (17, -8, 42, -9), 26: (16, -5, 41, -5), 27: (15, -1, 40, -1), 28: (26, 0, 45, 11)}
FALLS = {True: (34, 6, 39, 17), False: (34, 1, 39, 8)}                          # pose 29: half-way down, smaller with the depth


def held(table, p):
    return table[max(k for k in table if k <= p)]


def stick(T, x0, y0, x1, y1):
    """A bare branch, one pixel thick, with a fork near one end and a side twig."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 'pa_timber', 3.0 if i % 5 else 4.0)
    if n > 14:
        q = np.array([x0, y0]) + np.array([x1 - x0, y1 - y0]) * 0.78
        q = np.round(q)
        for i in (1, 2, 3):
            T.dot(q[0] + i, q[1] - i, 'pa_timber', 2.6)
        q = np.array([x0, y0]) + np.array([x1 - x0, y1 - y0]) * 0.2
        T.dot(q[0] - 1, q[1] + 1, 'pa_timber', 2.6)


def pair(T, art, p):
    R = PLACE[art]['limb']
    rows, x, left = held(STAYS, p)
    bird(T, rows, x, R + len(rows) - 12, bool(left))
    if p in AIR:
        rows, x, y, left = AIR[p]
        if p in STICK or p == LANDS - 1:
            a, b, c, d = STICK[p] if p in STICK else FALLS[art]
            stick(T, a, R + b, c, R + d)
        bird(T, rows, x, R + y + len(rows) // 2, bool(left))
        if 13 <= p < 18:                                                      # the feet that hold it
            for i in (x, x + 2):
                T.dot(i, R + b + (d - b) * (i - a) / (c - a), 'pa_paint_yellow', 5.6)
    else:
        if not 10 < p < 13:
            rows, x, left = held(GOES, p)
            bird(T, rows, x, R + len(rows) - 12, bool(left))
        if p in STICK or p == LANDS - 1:
            a, b, c, d = STICK[p] if p in STICK else FALLS[art]
            stick(T, a, R + b, c, R + d)
_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        walls(T, art)
        mirror(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    ice(T, art, p)
    raft(T, art, p)
    snag(T, art)
    pair(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gap')


if __name__ == '__main__':
    skies = {'gap sky': [(y, pk.shade('pa_gapsky', s)) for y, s in SKY[False] if y <= 24]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
