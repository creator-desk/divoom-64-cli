"""auvergne-volcanoes: a paraglider pilot borrows a buzzard's rising air over a row of old volcanoes, and pilot and bird try out each other's way of flying; France, held for 1 February 2029, on a 64x64 LED panel.

The picture. We fly beside the pilot, some hundreds of metres above the Chain of the Puys, at noon after a fall of snow. Round craters stand one behind the other to a blue horizon: green turf where the sun reaches, new snow in the bowls and on the shaded sides, woods and one footpath on their slopes. One has a broken rim, one is a plain dome of stiff lava without
a crater. Cloud lies between them, lilac blue and round-headed, while the snow is cream white with hard edges. The pilot, with a silver plait, sits in a harness under a slim tangerine wing with plum ends, feet forward, hands at the brakes: a teal and yellow helmet, a fuchsia flying suit. A buzzard circles over the largest crater.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The pilot has found no lift and watches a buzzard that rises on still wings over the crater's sunny side (0-2). One hand pulls the brake, the wing tips over, and the pilot comes into the same air and climbs beside the bird (3-9). The buzzard bends its head to look (10-11), then lets its legs hang
forward as if it sat in a seat too (12-13). The pilot laughs, lets go of the brakes and spreads both arms like wings (14-15); the two bank one way and the other side by side (16-20).

How the loop closes. Whoever flies with both arms out is not steering: the wing straightens and leaves the rising air. The buzzard draws in its legs, half shuts its wings and slides down to the crater (20-24), and the pilot sinks (24-29), takes the brakes again and looks round for the next bird (26-28). Down at the crater the same buzzard has opened its wings, turns, and
circles up on the warm air, in view all the time (24-31); at pose 0 pilot and bird are where they began. The cloud breathes once round a small circle in a loop.

The face. The horizon lies fourteen rows lower than in the art, so that pilot, wing and buzzard stay below row 27; the clock and date stand on plain azure with the light text pair, and nothing changes at x 10-54 above row 28.

Facts, from written sources (encyclopedia articles on the Chain of the Puys and the Puy de Pariou, the site page of a flying school at the Puy de Dome, the bird society LPO Auvergne's winter reports, a study comparing how birds and paragliders use thermals, winter flying advice by competition pilots). The chain is about 40 km long, with 48 cinder cones, eight domes and
15 maars; some cones have broken rims, some two craters. The Puy de Dome, 1464 m, is a dome without a crater. The Pariou stands about 250 m above its foot; its crater is about 200 m across and 90 m deep, with short grass round it. Paragliders take off from the Puy de Dome on all sides, in winter too, on some days; from 16 October to 14 March they may go up to 2590 m.
In winter thermals are weak and start on sunny slopes, often where bare ground meets snow. Buzzards winter on the plateaus of the chain, and pilots and soaring birds use the same part of a thermal.

Sizes. The pilot is 22 rows from helmet to boots, seated, about 17 px to the metre; the wing is 33 px wide, 2 m at that scale where a real one spans 8 to 12 m and hangs 7 m up. The buzzard is 24 px across, 1.4 m at that scale, a little more than life. The largest crater is 18 px wide.

Where it departs from them. Wing and lines are brought down to about a fifth of their size, or the pilot would be a dot. The bowls are wider for their cones than in life, the volcanoes stand closer together, and their row is not a map of the real one. Pilot and buzzard are closer to each other than a pilot should ever go on purpose; the bird comes and leaves as
it likes, and nobody follows it. That it copies a seat is a story: buzzards do hang their legs, but to brake or to show off.

Set here for the series: the ramps fr_noon, fr_turf, fr_valleycloud, fr_volcanowood, fr_buzzard, fr_wing and fr_suit; `cone`, `relief`, `land` and `ground` (a small height field seen from the air, turf or snow by the sun), `valley` with `heads` (cloud lying low), `distance` with `FAR`, `buzzard`, `pilot`, `glider` and `lines`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'auvergne-volcanoes'
FRAMES, SPEED = 48, 200
META = {"title": "Chain of Volcanoes", "category": "nature",
        "description": "Bright noon over the old volcanoes of Auvergne, green in the sun and white with new snow: a paraglider pilot borrows a buzzard's warm air, and the two of them try out each other's way of flying. "
                       "#volcano #paragliding #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'fr_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'fr_noon': pk.make_ramp(['#123F80', '#184F94', '#2468AC', '#5698C6', '#98C8DE', '#D8EEF0']),
    'fr_turf': pk.make_ramp(['#1C3840', '#30573E', '#4F7A40', '#7C9C48', '#AEB664', '#E4DFA4']),
    'fr_valleycloud': pk.make_ramp(['#5670A4', '#728ABA', '#92A8D0', '#B4C6E0', '#D4E0EE', '#F2F6F6']),
    'fr_buzzard': pk.make_ramp(['#1E1420', '#4A2C28', '#7C4C34', '#AE7C50', '#DAB88A', '#FBEED2']),
    'fr_wing': pk.make_ramp(['#4A1848', '#90284C', '#D84A34', '#F6863A', '#FCBC68', '#FFE8B4']),
    'fr_suit': pk.make_ramp(['#3C1238', '#741C58', '#B02C78', '#D85498', '#F094BC', '#FCD4DC']),
    'fr_volcanowood': pk.make_ramp(['#12202C', '#1E3838', '#345242', '#5C6E4C', '#96966C', '#D8D0B0']),
    'fr_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'fr_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'fr_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'fr_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'fr_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'fr_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'fr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'fr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'fr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
FINE = ('fr_noon', 'fr_valleycloud', 'fr_night', 'fr_snow')
        # quarter steps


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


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


# ---- the plan of each version
# hor: the row of the horizon; pilot: where the pilot's shoulders are at frame 0; bird: where the buzzard circles at frame 0
PLAN = {
    True: dict(hor=16, sky=[(0, 0.0), (5, 2.4), (11, 5.6), (16, 8.6)], pilot=(15, 27), rope=17, climb=1.0, bird=(50, 27)),
    False: dict(hor=30, sky=[(0, 2.0), (12, 3.0), (25, 3.6), (27, 5.4), (30, 8.4)], pilot=(13, 52), rope=17, climb=1.0, bird=(50, 45)),
}
EYE, LENS = 8.4, 52.0                # the eye's height over the plateau in hundreds of metres; pixels to a unit at a distance of one unit
SUN = np.array([-0.74, -0.42, 0.52]) / np.linalg.norm([-0.74, -0.42, 0.52])

# the near volcanoes: x, distance, foot radius, height, rim radius, depth of the bowl (0: a plain dome), seed, and the bearing in degrees at which the rim is broken (None: whole)
CONES = [
    (-3.7, 9.0, 3.2, 2.4, 1.45, 1.1, 3, None),
    (3.3, 12.0, 4.1, 2.75, 1.9, 1.5, 1, None),
    (0.1, 21.5, 4.5, 2.9, 2.2, 1.9, 2, -62),
    (11.4, 29.0, 4.9, 4.9, 0.9, 0.0, 4, None),
    (-11.4, 29.0, 5.2, 3.2, 2.7, 1.7, 5, None),
]


def cone(c, x, y):
    """The height of one volcano over the points (x, y), how deep they lie inside its bowl (0 to 1), and the share of its slope from foot to rim."""
    cx, cy, R, H, r, deep, seed, gap = c
    dx, dy = x - cx, y - cy
    a = np.arctan2(dy, dx)
    d = np.hypot(dx, dy * (1.0 + 0.10 * np.sin(seed * 2.1)))
    wob = 1 + 0.07 * np.sin(2 * a + seed) + 0.05 * np.sin(3 * a + 2.3 * seed) + 0.025 * np.sin(9 * a + 5 * seed) * np.clip(d / r - 1, 0, 1)
    d = d / wob
    if deep == 0:                                                           # a plug of stiff lava: steep, shouldered, no bowl
        t = np.clip(d / R, 0, 1)
        h = H * np.clip(1 - t ** 1.25, 0, 1) ** 1.25 * (1 + 0.05 * np.sin(5 * a + seed) * t)
        return h, 0 * d, 1 - t
    top = H * (1 + 0.07 * np.sin(a + 1.7 * seed) + 0.04 * np.sin(3 * a + seed))
    out = np.clip((R - d) / (R - r), 0, 1)
    ins = np.clip(d / r, 0, 1)
    h = np.where(d > r, top * out ** 1.22, top - deep * (1 - ins ** 2.2))
    if gap is not None:                                                     # the side the lava ran out of
        off = np.abs((np.degrees(a) - gap + 180) % 360 - 180)
        w = np.clip(1.5 - off / 26.0, 0, 1)
        w = w * w * (3 - 2 * w)
        floor = np.where(d < r, H - deep, (H - deep) * out ** 0.7)
        h = h * (1 - w) + np.minimum(h, floor) * w
    return h, np.where(d < r, 1 - ins ** 2.2, 0.0), out


def relief(x, y):
    """The land: height, depth inside a bowl, and which volcano (-1: the plateau) at each point."""
    h = 0.35 * (vn(x + 100, y + 100, 3.2, 41) - 0.3)
    bowl, who, share = np.zeros_like(h), np.full(h.shape, -1), np.zeros_like(h)
    for i, c in enumerate(CONES):
        near = np.hypot(x - c[0], y - c[1]) < c[2] * 1.25
        if near.any():
            a, b, s = cone(c, x[near], y[near])
            m = a > h[near]
            for full, part in ((h, a), (bowl, b), (who, i), (share, s)):
                full[near] = np.where(m, part, full[near])
    return h, bowl, who, share


SUB = 3
_LAND = {}


def rays(art):
    o = (np.arange(N * SUB) + 0.5) / SUB
    px, py = np.meshgrid(o, o)
    return (px - 32) / LENS, (py - PLAN[art]['hor']) / LENS


def land(art):
    """The land seen from the air, once per version: for each part of a pixel its distance, material and step."""
    if art in _LAND:
        return _LAND[art]
    u, v = rays(art)
    dist = np.full(u.shape, np.inf)
    todo = v > -0.055
    t, last = 4.0, 4.0
    while t < 110:
        i = np.nonzero(todo)
        if not len(i[0]):
            break
        z = EYE - v[i] * t
        hit = z <= relief(u[i] * t, np.full(z.shape, t))[0]
        lo, hi = np.full(hit.sum(), last), np.full(hit.sum(), t)
        ui, vi = u[i][hit], v[i][hit]
        for _ in range(7):
            mid = (lo + hi) / 2
            under = EYE - vi * mid <= relief(ui * mid, mid)[0]
            lo, hi = np.where(under, lo, mid), np.where(under, mid, hi)
        dist[i[0][hit], i[1][hit]] = hi
        todo[i[0][hit], i[1][hit]] = False
        last, t = t, t * 1.011
    got = np.isfinite(dist)
    d = np.where(got, dist, 1.0)
    x, y = u * d, d
    e = np.clip(d * 0.012, 0.05, 0.5)
    h, bowl, who, share = relief(x, y)
    nx = (relief(x - e, y)[0] - relief(x + e, y)[0]) / (2 * e)
    ny = (relief(x, y - e)[0] - relief(x, y + e)[0]) / (2 * e)
    lit = (nx * SUN[0] + ny * SUN[1] + SUN[2]) / np.sqrt(nx * nx + ny * ny + 1)
    shade = np.zeros(u.shape, bool)
    for k in range(1, 15):                                                  # does a rim or a neighbour stand in the sun's way?
        s = k * 0.16
        shade |= h + SUN[2] * s + 0.02 < relief(x + SUN[0] * s, y + SUN[1] * s)[0]
    _LAND[art] = dict(d=dist, x=x, y=y, h=h, bowl=bowl, who=who, share=share, lit=np.where(shade, np.minimum(lit, 0.1), lit), u=u, v=v)
    return _LAND[art]


def pixels(a):
    """The mean of the parts of each pixel."""
    return a.reshape(N, SUB, N, SUB).mean((1, 3))


def path(G):
    """The footpaths: one winds from the foot to the rim of each of the near volcanoes that has one."""
    on = np.zeros(G['d'].shape, bool)
    for i, start, turn, wide in PATHS:
        cx, cy, R, _, r = CONES[i][:5]
        a = np.degrees(np.arctan2(G['y'] - cy, G['x'] - cx))
        s = G['share']
        want = start + turn * s + 7 * np.sin(s * 9)
        off = np.abs((a - want + 180) % 360 - 180)
        on |= (G['who'] == i) & (G['bowl'] == 0) & (s > 0.05) & (s < 0.97) & (np.radians(off) * np.hypot(G['x'] - cx, G['y'] - cy) < wide)
    return on


PATHS = [(1, -128, 62, 0.13)]


def ground(T, art):
    """Turf where the sun reaches, new snow in the bowls and on the shaded sides, dark woods round the feet."""
    G = land(art)
    got = np.isfinite(G['d'])
    x, y, lit = G['x'], G['y'], G['lit']
    fine = vn(x * 2.6 + 60, y * 1.7 + 60, 1.0, 17)
    high = np.where(G['who'] >= 0, G['share'], 0)
    snow = (G['bowl'] > 0.02) | (high > 0.93) | ((lit + 0.16 * (fine - 0.5) < 0.40) & (high + 0.6 * (fine - 0.5) > 0.12)) | ((G['who'] < 0) & (fine > 0.66))
    clump = vn(x * 0.95 + 40, y * 0.62 + 40, 1.0, 23) + 0.22 * (vn(x * 3.4, y * 2.2, 1.0, 29) - 0.5)
    wood = (G['bowl'] == 0) & (clump > 0.36 + 0.75 * high)
    far = np.clip((np.where(got, G['d'], 0) - 12) / 75, 0, 1) ** 0.8
    cover_ = pixels(got.astype(float)) >= 0.5
    n = np.maximum(pixels(got.astype(float)), 1e-6)
    way = path(G) & ~wood
    s = pixels((snow & ~wood & got).astype(float)) / n
    w = pixels((wood & got).astype(float)) / n
    L = pixels(np.where(got, lit, 0)) / n
    deep = pixels(np.where(got, G['bowl'], 0)) / n
    sh = pixels(np.where(got, G['share'], 0)) / n
    F = pixels(np.where(got, far, 0)) / n
    turf = whole(np.clip(2.4 + 5.6 * L + 0.9 * (sh - 0.4), 1, 8), 2)
    white = whole(np.clip(np.where(L > 0.16, 3.4 + 6.0 * L, 1.9 + 3.4 * np.clip(L, -0.3, 0.2)) - 0.7 * deep * (L < 0.2), 0.8, 9.4), 2)
    dark = whole(np.clip(1.4 + 4.0 * np.clip(L, 0, 1), 1.0, 5.4), 2)
    flat = pixels((G['who'] < 0).astype(float)) >= 0.5
    T.put(cover_, 'fr_turf', np.where(flat, whole(turf - 1.5 + 1.6 * (pixels(vn(x * 0.8, y * 0.5, 1.0, 31)) - 0.5), 2), turf))
    white_on = tidy(cover_ & (s >= 0.5))
    T.put(white_on, 'fr_snow', white)
    rim = pixels(((G['bowl'] == 0) & (high > 0.88)).astype(float)) >= 0.4
    T.put(cover_ & rim & (s >= 0.4), 'fr_snow', np.maximum(white, 5.4))
    T.put(cover_ & (w >= 0.5), 'fr_volcanowood', np.clip(dark + np.where(_hash(XX, YY, 12) > 0.74, 1.0, 0) - np.where(_hash(XX, YY, 13) > 0.8, 0.5, 0), 0.5, 6))
    T.put(cover_ & (pixels(way.astype(float)) >= 0.34), 'fr_gravel', 7.0)
    return cover_, F


def heads(x, y):
    """Round heads of cloud crowded together: 1 on top of each, falling to the seams between them."""
    ix, iy = np.floor(x), np.floor(y)
    near = np.full(x.shape, 9.0)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            cx, cy = ix + i, iy + j
            near = np.minimum(near, (cx + 0.15 + 0.7 * _hash(cx, cy, 71) - x) ** 2 + (cy + 0.15 + 0.7 * _hash(cx, cy, 72) - y) ** 2)
    return np.clip(1 - 1.3 * near, 0, 1)


def valley(art, p):
    """Cloud lying between the cones, for each pose: where it covers the land, and its light."""
    G = land(art)
    u, v, d = G['u'], G['v'], G['d']
    a = 2 * np.pi * p / BEATS

    def top(x, y):
        k = 2.6 + 0.035 * y
        b = 0.55 * vn(x / k + 50 + 0.16 * np.cos(a), y / (k * 1.25) + 50 + 0.08 * np.sin(a), 1.0, 61) + 0.13
        far = np.clip((y - 23) / 16, 0, 1)                                  # farther off the banks close up, and only the volcanoes stand out of them
        return -1.85 + 1.25 * far + (3.9 - 1.6 * far) * b + 0.85 * heads(x / (1.5 + 0.02 * y) + 0.10 * np.cos(a), y / (2.0 + 0.03 * y) + 0.06 * np.sin(a))
    lo = np.full(u.shape, np.inf)
    with np.errstate(divide='ignore', invalid='ignore'):
        t0 = np.where(v > 0, (EYE - 2.6) / v, 130.0)
        t1 = np.where(v > 0, (EYE + 0.2) / v, 130.0)
    t0, t1 = np.clip(t0, 0, 130), np.clip(t1, 0, 130)
    found = np.zeros(u.shape, bool)
    for k in range(24):
        t = t0 + (t1 - t0) * k / 23
        in_ = ~found & (EYE - v * t <= top(u * t, t)) & (v > 0)
        lo[in_] = t[in_]
        found |= in_
    on = found & (lo < d)
    t = np.where(found, lo, 1.0)
    x, y = u * t, t
    e = np.clip(0.03 * t, 0.2, 1.4)
    slope = (top(x - e, y) - top(x + e, y)) / (2 * e) * SUN[0] + (top(x, y - e) - top(x, y + e)) / (2 * e) * SUN[1]
    n = np.maximum(pixels(on.astype(float)), 1e-6)
    light = pixels(np.where(on, 2.3 * slope + 1.6 * (top(x, y) - 0.9), 0)) / n
    F = pixels(np.where(on, np.clip((t - 12) / 75, 0, 1) ** 0.8, 0)) / n
    return pixels(on.astype(float)), light, F


# ---- outlines at any size: x forward (right), y up, from the middle of what is drawn

def cover(pts, x0, y0, scale, flip=False, tilt=0.0, sub=5):
    """The share of each pixel inside an outline placed at (x0, y0); `tilt` in degrees lifts its right end (the head)."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    P = [((-1 if flip else 1) * (x * c - y * s) * scale + x0, -(x * s + y * c) * scale + y0) for x, y in pts]
    o = (np.arange(sub) + 0.5) / sub
    X = (np.arange(N)[:, None] + o).ravel()
    gx, gy = np.meshgrid(X, X)
    on = np.zeros(gx.shape, bool)
    j = len(P) - 1
    for i, (xi, yi) in enumerate(P):
        xj, yj = P[j]
        if yi != yj:
            on ^= ((yi > gy) != (yj > gy)) & (gx < (xj - xi) * (gy - yi) / (yj - yi) + xi)
        j = i
    return on.reshape(N, sub, N, sub).mean((1, 3))


# ---- the buzzard, drawn looking right

BODY = [(-5.4, 0.4), (-2, 1.6), (2.0, 2.2), (5.0, 2.4), (6.2, 0.4), (4.0, -2.2), (0.0, -2.8), (-5.4, -1.2)]
BREAST = [(2.0, -0.2), (5.6, 0.6), (5.4, -0.8), (3.6, -2.6), (0.0, -2.9), (-1.0, -1.4)]
HEAD = [(4.4, 1.6), (5.4, 3.6), (7.0, 4.2), (8.8, 3.8), (9.4, 2.2), (8.8, 0.6), (6.8, -0.4), (4.8, -0.4)]
BILL = [(9.0, 2.8), (10.6, 1.9), (10.9, 0.4), (10.0, 0.7), (8.8, 0.9)]
TAIL = [(-4.4, 0.8), (-8.6, 3.2), (-10.8, 3.0), (-12.0, 0.0), (-11.8, -2.6), (-10.0, -4.6), (-4.4, -1.4)]
TAILEND = [(-9.4, 3.4), (-10.8, 3.2), (-12.2, 0.0), (-12.0, -2.6), (-10.0, -4.8), (-9.6, -3.8), (-10.6, -2.2), (-10.8, 0.0)]
# wings, near and far: outline, dark hand, lit front edge, the paler band behind it
NEARW = [(2.6, 0.8), (2.2, 4.4), (0.4, 8.0), (-1.6, 11.0), (-3.0, 14.6), (-4.6, 12.0), (-6.4, 14.4), (-7.0, 11.4), (-9.6, 12.4), (-8.8, 9.6), (-11.4, 9.4), (-8.6, 7.4), (-7.0, 4.4), (-5.0, 0.6)]
NEARTIP = [(-1.4, 10.6), (-3.0, 14.6), (-4.6, 12.0), (-6.4, 14.4), (-7.0, 11.4), (-9.6, 12.4), (-8.8, 9.6), (-11.4, 9.4), (-8.4, 7.4), (-6.0, 8.6), (-4.0, 9.8)]
NEAREDGE = [(2.6, 0.8), (2.2, 4.4), (0.4, 8.0), (-1.6, 11.0), (-2.6, 10.0), (-1.0, 7.0), (0.6, 3.8), (1.0, 0.8)]
BAND = [(-1.8, 1.4), (-2.6, 4.6), (-4.6, 8.0), (-6.4, 7.2), (-5.0, 4.0), (-4.0, 1.4)]
FARW = [(1.0, 1.8), (3.0, 6.2), (5.4, 9.4), (8.4, 13.2), (9.0, 10.8), (11.8, 12.0), (10.8, 9.4), (13.4, 9.0), (10.4, 7.4), (8.0, 5.4), (5.4, 2.4)]
FARTIP = [(6.4, 10.4), (8.4, 13.2), (9.0, 10.8), (11.8, 12.0), (10.8, 9.4), (13.4, 9.0), (10.4, 7.4), (8.6, 8.6)]
HALFN = [(3.2, 0.8), (3.4, 4.0), (1.6, 6.0), (-2.4, 6.2), (-10.0, 6.8), (-8.4, 5.2), (-12.0, 4.6), (-9.0, 3.4), (-6.4, 2.2), (-5.0, 0.6)]
HALFTIP = [(-6.0, 6.6), (-10.0, 6.8), (-8.4, 5.2), (-12.0, 4.6), (-9.0, 3.4), (-6.6, 4.2)]
HALFEDGE = [(3.2, 0.8), (3.4, 4.0), (1.6, 6.0), (-2.4, 6.2), (-2.0, 5.2), (1.0, 4.4), (1.8, 0.8)]
HALFF = [(2.4, 1.6), (5.2, 5.2), (6.4, 7.2), (4.2, 7.8), (0.8, 6.2), (1.0, 2.0)]
SHUT = [(3.8, 1.0), (2.6, 3.0), (-1.6, 3.4), (-6.4, 2.6), (-11.6, 0.2), (-8.0, -0.6), (-3.0, -0.8), (2.0, -0.6)]
SHUTEDGE = [(3.8, 1.0), (2.6, 3.0), (-1.6, 3.4), (-5.6, 2.8), (-1.6, 2.2), (2.0, 1.4)]


def spot(x, y, scale, flip, tilt, px, py):
    """The pixel in which a point of the outlines falls."""
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    return np.floor((-1 if flip else 1) * (px * c - py * s) * scale + x), np.floor(-(px * s + py * c) * scale + y)


def buzzard(T, x, y, scale=1.0, flip=False, tilt=0.0, wings='soar', nod=0.0, legs=False):
    """The buzzard on still wings, or with them shut. `nod` tips the head on its own, `legs` lets the feet hang forward like somebody in a seat."""
    def ink(pts, step, share=0.5):
        T.put(cover(pts, x, y, scale, flip, tilt) >= share, 'fr_buzzard', step)

    def head(pts):
        c, s = np.cos(np.radians(nod)), np.sin(np.radians(nod))
        return [(5.0 + (a - 5.0) * c - (b - 0.6) * s, 0.6 + (a - 5.0) * s + (b - 0.6) * c) for a, b in pts]
    if wings == 'soar':
        ink(FARW, 5.6)
        ink(FARTIP, 1.6)
    elif wings == 'half':
        ink(HALFF, 5.4)
    ink(TAIL, 6.4)
    ink(TAILEND, 2.2)
    if legs:
        for dx, dim in ((3.0, 1.6), (-1.0, 0.0)):                             # thigh forward, shin down, toes ahead: a seat without a seat
            ink([(dx - 2.6, -1.6), (dx + 1.4, -1.4), (dx + 2.4, -4.0), (dx + 0.6, -4.4), (dx - 1.4, -3.6)], 4.8 - dim)
            ax, ay = spot(x, y, scale, flip, tilt, dx + 1.6, -4.6)          # the bare shin and toes stay plumb, however the bird leans
            for i, j in ((0, 0), (0, 1), (0, 2), (1, 2), (2, 2)):
                T.dot(ax + (-i if flip else i), ay + j, 'fr_paint_yellow', 7.0 - dim)
    ink(BODY, 3.0)
    ink(BREAST, 7.6 if scale > 0.6 else 6.0)
    ink(head(HEAD), 3.6)
    if wings == 'soar':
        ink(NEARW, 4.0)
        ink(BAND, 5.6)
        ink(NEARTIP, 0.8)
        ink(NEAREDGE, 6.4)
    elif wings == 'half':
        ink(HALFN, 4.0)
        ink(HALFTIP, 1.0)
        ink(HALFEDGE, 6.4)
    else:
        ink(SHUT, 2.4)
        ink(SHUTEDGE, 4.6)
    ink(head(BILL), 1.0)
    if scale > 0.75:
        T.dot(*spot(x, y, scale, flip, tilt, *head([(7.6, 2.6)])[0]), 'fr_buzzard', 0.0)
        for q in ((9.6, 2.0),):
            T.dot(*spot(x, y, scale, flip, tilt, *head([q])[0]), 'fr_paint_yellow', 6.4)


# ---- the pilot, looking right; the sprites hang from the shoulders, whose middle is column 5 of row 10

HEADS = {
    'look': ['...HHHHH...',
             '..HHHHHHH..',
             '.oHHHHHHH..',
             '.oooooooo..',
             '.oooctttt..',
             '.ooocttet..',
             '.ooocttttn.',
             '.pocctttt..',
             '.pqcttttm..',
             'pq.cttttt..',
             'pq..ccss...'],
    'laugh': ['...HHHHH...',
              '..HHHHHHH..',
              '.oHHHHHHH..',
              '.oooooooo..',
              '.oooctttt..',
              '.ooocttkk..',
              '.ooocttttn.',
              '.pocctrtt..',
              '.pqctttMM..',
              'pq.cttttt..',
              'pq..ccss...'],
}
SEATED = ['...jjjjj...........',
          '..jJJJJJj..........',
          'nnjJJJJJJ..........',
          'nNnJJJJJJ..........',
          'nNnjJJJJJ..........',
          'nNnjjJJJjLLLL......',
          'nNNwjjjLLLLLLL.....',
          '.nNNwwwjjjjLLLL....',
          '..nnNNNNNnn.jLLL...',
          '....nnnnnn...jLL...',
          '..............LLbb.',
          '..............bbbb.']
PINK = dict(o=('fr_cloth_teal', 3.0), H=('fr_paint_yellow', 7.4), h=('fr_paint_yellow', 5.4), d=('fr_paint_yellow', 2.6), c=('fr_iron', 1.6), t=('fr_skin', 3.6), s=('fr_skin', 2.8), n=('fr_skin', 4.2), e=('fr_hair', 0.0), k=('fr_skin', 1.6), m=('fr_skin', 1.6), r=('fr_skin', 2.4), M=('fr_skin', 1.2),
            p=('fr_hair', 9.2), q=('fr_hair', 7.6))
BINK = dict(L=('fr_suit', 4.2), J=('fr_suit', 5.0), j=('fr_suit', 3.4), n=('fr_denim', 1.0), N=('fr_denim', 2.6), w=('fr_wing', 6.0), b=('fr_drygrass', 6.0))


def limb(T, pts, name, step):
    """An arm through its points (shoulder, elbow, wrist), two pixels thick."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
                T.dot(x + a, y + b, name, step)


# arms by pose, from the shoulders' middle: behind the head and in front of it (shoulder, elbow, wrist, hand's corner)
ARMS = {
    'up': (((-4, 1), (-8, 0), (-8, -4)), (-8, -6), ((3, 3), (7, 3), (9, -1)), (9, -3)),
    'steer': (((-4, 1), (-8, 0), (-8, -4)), (-8, -6), ((3, 3), (7, 5), (10, 4)), (12, 3)),
    'wide': (((-4, 1), (-8, 3), (-11, 6)), (-13, 7), ((3, 3), (8, 1), (11, -3)), (12, -5)),
    'wide2': (((-4, 1), (-8, 0), (-11, -3)), (-13, -5), ((3, 2), (8, 1), (11, 3)), (13, 4)),
}


def pilot(T, x, y, arms, head):
    back, bh, front, fh = ARMS[arms]
    limb(T, [(x + a, y + b) for a, b in back], 'fr_suit', 2.8)
    for i in range(2):
        for j in range(2):
            T.dot(x + bh[0] + i, y + bh[1] + j, 'fr_paint_yellow', 5.8 - j)
    T.sprite(SEATED, x - 5, y + len(SEATED) - 1, BINK)
    T.sprite(HEADS['look' if head == 'back' else head], x - (5 if head == 'back' else 4), y, PINK, flip=head == 'back')
    limb(T, [(x + a, y + b) for a, b in front], 'fr_suit', 6.0)
    for i in range(2):
        for j in range(2):
            T.dot(x + fh[0] + i, y + fh[1] + j, 'fr_paint_yellow', 7.0 - j)


SPAN = 16.5


def glider(T, x, y, bank):
    """The wing: a slim bow of cells seen from a little in front and below, its middle at (x, y), tipped by `bank` degrees (positive: the right end down)."""
    c, s = np.cos(np.radians(bank)), np.sin(np.radians(bank))
    X, Y = XX + 0.5 - x, YY + 0.5 - y
    u, v = X * c + Y * s, -X * s + Y * c                                    # along the span, and down from the middle
    q = np.clip(np.abs(u) / SPAN, 0, 1)
    arch = v - 6.0 * q ** 2.3
    thick = 2.6 * np.sqrt(np.clip(1 - q ** 2.6, 0, 1)) + 0.3
    on = (np.abs(u) <= SPAN) & (np.abs(arch) <= thick)
    under = arch > 0.5
    cell = np.floor((u + 40) / 3.4)
    tone = np.where(under, 4.6, 7.0) - 0.8 * (cell % 2 == 0) - 0.6 * (u > SPAN * 0.5)
    tone = np.where(np.abs(u) > SPAN * 0.70, np.where(under, 0.8, 2.0), tone)
    T.put(on, 'fr_wing', whole(tone, 2))
    return lambda a, b: (x + a * c - b * s, y + a * s + b * c)


def lines(T, x, y, at):
    """The lines, drawn before the pilot: from each shoulder one strap that parts into two threads to its half of the wing."""
    def thread(x0, y0, x1, y1):
        n = max(1, int(np.ceil(max(y0 - y1, abs(x1 - x0)))))
        for i in range(n):
            T.dot(np.floor(x1 + (x0 - x1) * (i + 0.5) / n), np.floor(y1 + (y0 - y1) * (i + 0.5) / n), 'fr_night', 1.6)
    for sx, kx, ends in ((-4.5, -6.5, (-13.0, -7.5)), (6.5, 7.5, (9.0, 13.5))):
        bx, by = at(0, 0)
        kx = x + kx + 0.25 * (bx - x - 1.5)
        thread(x + sx, y + 4, kx, y - 6)
        for a in ends:
            thread(kx, y - 6, *at(a, 6.0 * (abs(a) / SPAN) ** 2.3 + 2.6))


# pose by pose: the pilot's place (columns right, rows up), the bank of the wing, arms, head
FLY = {0: (0, 0, 0, 'up', 'look'), 3: (0, 0, 5, 'steer', 'look'), 4: (0, 0, 9, 'steer', 'look'), 5: (0, 1, 9, 'steer', 'look'), 6: (1, 1, 9, 'steer', 'look'), 7: (1, 2, 9, 'steer', 'look'), 8: (1, 3, 5, 'steer', 'look'),
       9: (1, 3, 0, 'up', 'look'), 13: (1, 3, 0, 'up', 'laugh'), 14: (1, 3, 0, 'wide', 'laugh'), 16: (1, 3, -6, 'wide', 'laugh'), 18: (1, 3, 6, 'wide2', 'laugh'), 20: (1, 3, 0, 'wide', 'laugh'),
       23: (1, 3, 0, 'wide', 'look'), 25: (1, 2, 0, 'wide', 'look'), 26: (1, 2, 0, 'up', 'back'), 27: (1, 1, 0, 'up', 'back'), 29: (1, 0, 0, 'up', 'look'), 31: (0, 0, 0, 'up', 'look')}
# the buzzard: place from where it circles at frame 0, size, looks left, tilt, wings, nod, legs
BIRD = {0: (0, 0, 1.0, 1, 0, 'soar', 0, 0), 1: (0, -1, 1.0, 1, 5, 'soar', 0, 0), 2: (1, -2, 1.0, 1, 0, 'soar', 0, 0), 10: (1, -2, 1.0, 1, 0, 'soar', -24, 0), 12: (1, -2, 1.0, 1, 0, 'soar', -24, 1), 14: (1, -2, 1.0, 1, 0, 'soar', 0, 1),
        17: (1, -2, 1.0, 1, 9, 'soar', 0, 1), 19: (1, -2, 1.0, 1, -5, 'soar', 0, 1), 20: (1, -2, 1.0, 1, 0, 'soar', 0, 0), 21: (1, -1, 1.0, 1, -8, 'half', 0, 0), 22: (0, 4, 0.8, 1, -24, 'half', 0, 0), 23: (-2, 10, 0.65, 1, -30, 'half', 0, 0),
        24: (-2, 13, 0.6, 1, 8, 'soar', 0, 0), 26: (0, 13, 0.6, 0, 8, 'soar', 0, 0), 28: (0, 6, 0.7, 1, 0, 'soar', 0, 0), 30: (0, 2, 0.9, 1, 0, 'soar', 0, 0)}


def held(table, p):
    return table[max(k for k in table if k <= p)]


def cast(p, art):
    P = PLAN[art]
    B, L, W, M = Tones(), Tones(), Tones(), Tones()
    dx, dy, size, left, tilt, wings, nod, legs = held(BIRD, p)
    buzzard(B, P['bird'][0] + dx, P['bird'][1] + dy, size, bool(left), tilt, wings, nod, bool(legs))
    dx, up, bank, arms, head = held(FLY, p)
    x, y = P['pilot'][0] + dx, P['pilot'][1] - up * P['climb']
    x, y = int(x), int(round(y))
    at = glider(W, x + 1.5 + 0.12 * bank, y - P['rope'], bank)
    lines(L, x, y, at)
    pilot(M, x, y, arms, head)
    return B, L, W, M


# the rest of the chain, drawn by hand: small craters that stand out of the cloud one behind the other, down to the horizon
FAR = [['....wwwwww.....',
        '...bwwwwwwwb...',
        '..GbbbwwwwwSb..',
        '..GGbbwwwwsSS..',
        '.GGGggggggsssS.',
        'GGGGgggdggsssSS',
        '.GGggddddggssS.'],
       ['...wwwww...',
        '..bbwwwws..',
        '.GgbbwwwsS.',
        'GGGggggssSS',
        '.GggggssS..'],
       ['..www...',
        '.bbwws..',
        '.GgggsS.',
        'GGgggssS'],
       ['..ww..',
        '.gwws.',
        'GggssS']]
# drawing, left column, rows of its foot below the horizon, share of haze
ROW = [(3, 40, 0, .66), (2, 32, 2, .52), (2, 57, 3, .52), (1, 26, 6, .36), (1, 43, 6, .36), (0, 32, 11, .20)]
FINK = dict(w=('fr_snow', 7.6), b=('fr_snow', 2.0), G=('fr_turf', 6.6), g=('fr_turf', 5.0), d=('fr_volcanowood', 3.0), s=('fr_snow', 3.2), S=('fr_snow', 2.0))


def distance(im, art):
    """The far volcanoes over sky and cloud, bluer the farther they stand."""
    for k, x, low, blue in ROW:
        T = Tones()
        on = T.sprite(FAR[k], x, PLAN[art]['hor'] + low, FINK)
        one = im.copy()
        T.lay(one)
        im[on] = one[on] * (1 - blue) + colours('fr_noon', np.full((N, N), 6.2))[on] * blue


_STILL = {}


def still(art):
    """Sky and land, the same in every pose."""
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'fr_noon', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        im = np.zeros((N, N, 3))
        T.lay(im)
        G = Tones()
        on, F = ground(G, art)
        ga = np.zeros((N, N, 3))
        G.lay(ga)
        k = (whole(F * 0.62, 12))[..., None]
        ga = ga * (1 - k) + colours('fr_noon', np.full((N, N), 5.0)) * k
        im[on] = ga[on]
        _STILL[art] = im
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    im = still(art)
    c, light, F = valley(art, p)
    cl = colours('fr_valleycloud', whole(np.clip(5.6 + 1.7 * light, 3.0, 8.5), 2))
    k = whole(F * 0.45, 12)[..., None]
    cl = cl * (1 - k) + colours('fr_noon', np.full((N, N), 7.4)) * k
    lies = tidy(c >= 0.5)
    im[lies] = cl[lies]
    cones = (pixels((land(art)['who'] >= 0).astype(float)) >= 0.5) & ~lies  # the near volcanoes hide the far ones
    back = im.copy()
    distance(back, art)
    im[~cones] = back[~cones]
    for T in cast(p, art):
        T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'chain of volcanoes')


if __name__ == '__main__':
    skies = {'noon': [(y, pk.shade('fr_noon', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
