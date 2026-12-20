"""sheep-mountain-road: a river of sheep comes down a mountain road from the high pastures, a herder on horseback and two dogs behind, a car waiting, gold aspens; for the Idaho series on a 64x64 LED panel.

The picture: a clear autumn morning in the Idaho high country, the sun low on the left. Under a deep blue sky a snow-dusted range stands in the day's haze; below it, tawny hills of grass and sage
with patches of gold aspen and dark fir, and a far road traversing the right-hand slope. A two-lane road comes down out of the hills from the right, bends, and runs off the panel at the bottom
left, and filling it from edge to edge a band of cream range ewes walks down toward us: several hundred backs lit on their upper left, shaded between, here and there a dark face lifted and a
single black ewe. The tail of the band is ragged; behind it on the road a herder in a red jacket and a felt hat rides a bay horse, a black and white dog stands at the horse's side, and another
works the band's outer edge. On the near shoulder a small blue car has pulled over and waits, its driver a shape behind the glass; the shade of trees off the panel's left edge lies across the
road's near corner, and in the art two gold aspens frame the right edge.

The story, once a loop on the shared beat of three frames, while the band flows on: the near dog waits at the band's tail, darts down its outer edge toward the car to turn in the stragglers,
stands, and trots back; as it comes back the herder lifts a hand to the driver, then the horse rests a hind leg. The flock is one tile of eight ewes 1.6 m long, laid at random with a ewe's
room round each and repeated down the road; it moves its own length in a loop (0.17 m a second, a slow amble), so the loop closes with no seam and no ewe passes another. Each ewe weaves a
little across the road by where she is, so the tile's copies never line up into rows. The shade between the bodies is a still bed of wool tones, never a dark gap.

The face: the same morning from further back and lower, so the range sits low and the sky's quiet top half holds the clock and date (both on id_day 4.9 and up). Nothing changes there: the band,
the herder, the dogs and the car all sit below row 28.

One true scale (the camera's pixels a metre at each one's distance): a ewe 0.8 m tall and 1.3 m long, 7 rows by 12 px at 8 px a metre at the bottom edge, 3 rows by 4 px at the band's tail
(3 px a metre); the herder 2.5 m to the hat's crown on a horse 1.55 m at the withers, 9 rows at 2.9 px a metre (art) and 2.4 (face), drawn a row large so the rider reads; a dog 0.55 m, 3
rows; the car 1.5 m tall and 4 m long, 9 rows by 24 px at 6.2 px a metre (art) and 7 rows by 20 px at 5 px a metre (face).

Helpers from the opener (sawtooth_stanley_dawn.py on idaho-a): beat, _hash, vn, ease, colours, whole, curve, Tones, uncross, inks, along, sky, the series' ramps. Its own: the road camera
(Camera, Road), the hills, woods, firs, meadow, aspens and traverse, the flock, the herder, dogs and car, the shade."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sheep-mountain-road'
FRAMES, SPEED = 48, 200
META = {"title": "Sheep on the Road", "category": "nature",
        "description": "A river of sheep comes down a mountain road in Idaho from the high pastures, a herder on horseback and two dogs behind, while a car waits among the gold aspens. "
                       "#idaho #sheep #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

# the series' ramps (from the opener, sawtooth_stanley_dawn.py), those this picture uses: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # high clear day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8-9), warm haze (10)
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    # lodgepole and fir: ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # dry meadow grass and straw: teal shade (0-1), olive (2-3), khaki (4-5), straw (6-7), pale straw (8-9), pale (10)
    'id_grass': pk.make_ramp(['#283A34', '#4E6440', '#8A9050', '#C4B464', '#E8D898', '#FFF6D4']),
    # aspen gold and green: shade (0-1), green (2-3), lime (4-5), gold (6-7), lemon (8-9), pale (10)
    'id_aspen': pk.make_ramp(['#2E3A28', '#4E6A30', '#8CA034', '#D8B830', '#FFDC5A', '#FFF4BC']),
    # sagebrush: slate (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale (8-9), silver (10)
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    # dark loam, turned soil: ink (0-1), dark brown (2-3), umber (4-5), brown (6-7), tan (8-9), dust (10)
    'id_loam': pk.make_ramp(['#140E14', '#2E2024', '#4C3632', '#725444', '#A08068', '#D8C0A4']),
    # fieldstone, chimneys, walls: ink (0-1), slate (2-3), grey (4-5), warm grey (6-7), pale (8-9), sunlit (10)
    'id_stone': pk.make_ramp(['#1E1E30', '#3E3E52', '#666478', '#928C98', '#C2BAB8', '#EEE6DC']),
    # steel, tyres, black paint: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # white paint, aspen bark: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # bay and chestnut coats, hair, bark: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # red paint, a truck, a boat: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
})
# this picture's own: sheep's wool in the sun, warm cream, and the far range in the day's haze
pk.register_ramps({
    # range-ewe wool by day: violet shade (0-2), warm grey (3-4), oatmeal (5-6), cream (7-8), sunlit cream (9-10)
    'id_sheeproad_wool': pk.make_ramp(['#3A3450', '#625A70', '#8C8290', '#B8AA9C', '#DCCCB4', '#FFF4DE']),
    # far ridges in the day's haze: blue shade (0-2), blue grey (3-4), haze (5-6), pale haze (7-8), snow (9-10)
    'id_sheeproad_haze': pk.make_ramp(['#2C3C78', '#4C64A0', '#7890C0', '#A6B8DA', '#D4DEEE', '#FAFAF6']),
    # asphalt in the sun: blue black (0-2), slate (3-4), grey (5-6), warm grey (7-8), pale (9-10)
    'id_sheeproad_road': pk.make_ramp(['#1A1C2E', '#363A52', '#5C5E72', '#868494', '#B4ACB0', '#E2DAD4']),
})
# the lowest step of each ramp, and every step above it, on which both text colours hold 4.5:1 (checked below)
SAFE = {'id_day': 4.9, 'id_lodgepole': 8.2, 'id_grass': 4.4, 'id_aspen': 3.9, 'id_sage': 4.8, 'id_loam': 8.5, 'id_stone': 6.3, 'id_steel': 7.3, 'id_white': 1.6, 'id_fur': 7.3,
        'id_denim': 5.5, 'id_red': 7.0, 'id_skin': 5.4, 'id_sheeproad_wool': 4.8, 'id_sheeproad_haze': 4.2, 'id_sheeproad_road': 6.7}
FINE = ('id_day', 'id_sheeproad_haze')


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade are laid along each material's own ramp and never turn grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone and haze of the corner above it. Run on the still land, and again on each pose, where sheep meet."""
    for _ in range(rounds):
        g = hazed(T) @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x], T.haze[y + 1, x] = T.step[y, x], T.name[y, x], T.haze[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def sky(T, stops, ramp='id_day'):
    """The sky from stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the camera and the road

class Camera:
    """A camera over the valley floor: horizon on row H, the eye e metres up, f px focal length. The road's plan is (X across, Z ahead) in metres; it climbs from Z 15 on."""

    def __init__(self, H, e, f):
        self.H, self.e, self.f = H, e, f

    @staticmethod
    def rise(Z):
        z = np.clip(np.asarray(Z, float) - 15, 0, None)
        return 0.10 * z + 0.0016 * z * z

    def at(self, X, Z, up=0.0):
        """Screen column, row and px a metre of a point `up` metres above the road's ground at (X, Z)."""
        return 32 + self.f * X / Z, self.H + self.f * (self.e - self.rise(Z) - up) / Z, self.f / Z


ROAD = [(-16, 6.2), (-7.5, 7.6), (-1.8, 10.0), (2.0, 13.0), (3.0, 16.0), (4.8, 17.9), (8.5, 18.9), (14, 19.8), (22, 21.4), (32, 24)]
HALF = 3.1                       # half the road's width in metres: two lanes
SHOULDER = 0.6


class Road:
    """The road's centre line in plan, by distance u (metres from its near end); each point's left-hand normal; and the pixels the road covers with their u, v (across) and distance."""

    def __init__(self, cam):
        C = along(ROAD, 400)
        seg = np.hypot(*np.diff(C, axis=0).T)
        self.u = np.concatenate([[0], np.cumsum(seg)])
        self.C = C
        t = np.gradient(C, axis=0)
        t /= np.hypot(*t.T)[:, None]
        self.T = t
        self.Nl = np.stack([-t[:, 1], t[:, 0]], 1)        # to the left, walking up the road
        self.cam = cam
        # splat the road and its shoulders: nearest wins
        us = np.arange(0, self.u[-1], 0.04)
        vs = np.arange(-HALF - SHOULDER, HALF + SHOULDER + 0.01, 0.04)
        U, V = np.meshgrid(us, vs)
        X, Z = self.plan(U, V)
        x, y, s = cam.at(X, Z)
        xi, yi = np.round(x).astype(int), np.round(y).astype(int)
        ok = (xi >= 0) & (xi < N) & (yi >= 0) & (yi < N)
        xi, yi, Zs, Us, Vs = xi[ok], yi[ok], Z[ok], U[ok], V[ok]
        order = np.argsort(-Zs)                            # far first, so near overwrites
        self.Z = np.full((N, N), np.inf)
        self.pu = np.full((N, N), np.nan)
        self.pv = np.full((N, N), np.nan)
        self.Z[yi[order], xi[order]] = Zs[order]
        self.pu[yi[order], xi[order]] = Us[order]
        self.pv[yi[order], xi[order]] = Vs[order]
        self.on = np.isfinite(self.Z)

    def plan(self, u, v):
        """Plan (X, Z) of road coordinates (u along, v to the left)."""
        u = np.asarray(u, float)
        cx = np.interp(u, self.u, self.C[:, 0])
        cz = np.interp(u, self.u, self.C[:, 1])
        nx = np.interp(u, self.u, self.Nl[:, 0])
        nz = np.interp(u, self.u, self.Nl[:, 1])
        return cx + v * nx, cz + v * nz

    def screen(self, u, v, up=0.0):
        X, Z = self.plan(u, v)
        return self.cam.at(X, Z, up)


# ---- the land

def ranges(T, pts, lit=4.0, shade=2.6, snow=7, seed=1):
    """The far range in the day's haze: a skyline through (column, row) points, roughened a pixel; each summit's face toward the sun (left) lit, the other side in blue shade, split along a ridge that
    leans down from each summit; fresh snow dusting the tops above row `snow` in broken patches."""
    top = curve(pts, XX[0]) + np.round(1.0 * (vn(XX[0], 0 * XX[0], 1.6, seed) - 0.5))
    on = YY >= top[None, :]
    peaks = [(x, y) for i, (x, y) in enumerate(pts) if 0 < i < len(pts) - 1 and y < pts[i - 1][1] and y < pts[i + 1][1]]
    near = np.argmin([np.abs(XX - x - 0.45 * (YY - y)) for x, y in peaks], axis=0)
    px = np.array([x for x, _ in peaks])[near]
    py = np.array([y for _, y in peaks])[near]
    left = XX < px + 0.45 * (YY - py) + 0.8 * (vn(XX, YY, 2.0, seed + 1) - 0.5)
    s = np.where(left, lit, shade) + 0.8 * (vn(XX * 0.7, YY * 1.4, 1.5, seed + 2) - 0.5) + 0.06 * (YY - top[None, :])
    T.put(on, 'id_sheeproad_haze', whole(s, 4))
    dust = on & (YY <= snow + 1.5 * (vn(XX, 0 * XX, 2.5, seed + 3) - 0.5)) & (YY - top[None, :] < 3.2) & (vn(XX, YY, 1.4, seed + 4) > 0.35)
    T.put(dust, 'id_sheeproad_haze', whole(np.where(left, 9.0, 7.4), 4))
    return top


def hill(T, pts, seed, haze=0.0, light=0.0, sage=0.6, foot=N):
    """A hill of the valley below a skyline through (column, row) points: tawny grass with sage in soft drifts, a lit rim along the skyline. haze: how far it is laid toward the sky's haze (0-1), kept in
    T.haze. Returns its mask and its skyline."""
    top = curve(pts, XX[0]) + np.round(0.8 * (vn(XX[0], 0 * XX[0], 1.3, seed) - 0.5))
    on = (YY >= top[None, :]) & (YY < foot)
    fold = vn(XX * 0.8 + 0.5 * YY, YY * 0.6, 4.0, seed + 1)
    grass = 4.8 + 1.4 * (fold - 0.5) + 0.5 * (vn(XX, YY * 2, 2.0, seed + 4) > 0.7) + light
    T.put(on, 'id_grass', whole(grass, 2))
    T.put(on & (vn(XX * 0.8, YY * 1.4, 2.0, seed + 6) > sage), 'id_sage', whole(4.2 + 0.6 * (fold > 0.5) + light + 0 * XX, 2))
    T.put(on & (YY - top[None, :] < 1), 'id_grass', 6.6 + light)
    T.haze[on] = haze
    return on, top


def woods(T, on, seed, fir=0.5, cover=0.5, light=0.0, scale=4.5):
    """Patches of wood on a hillside, inside `on`: about `cover` of it, in soft patches `scale` px across with ragged edges; each patch either dark fir, its top a row of narrow points lit on
    their left, or gold aspen in billows lit at their upper left. Firs keep to the shaded folds."""
    n = vn(XX * 0.9, YY * 1.4, scale, seed) + 0.18 * (vn(XX, YY, 1.2, seed + 1) - 0.5)
    here = on & (n > 1 - cover)
    kind = vn(XX * 0.7, YY, scale * 1.4, seed + 2) < fir
    # firs: each column a tree whose top stands a little above or below its neighbours'
    tip = np.round(2.0 * _hash(XX[0], 5.0, seed))[None, :]
    edge = here & ~np.roll(here, 1, axis=0)
    first = np.where(here, YY, 99).min(axis=0)[None, :]
    f = here & kind & (YY >= first + tip * (XX % 2 == 0))
    fl = 1.4 + 1.2 * ((XX + YY // 3) % 3 == 0) + 0.8 * (vn(XX, YY, 1.0, seed + 3) > 0.7) + 0.5 * light
    T.put(f, 'id_lodgepole', whole(fl, 2))
    b = vn(XX, YY * 1.2, 2.0, seed + 4)
    blit = vn(XX + 0.9, YY + 1.1, 2.0, seed + 4)
    a = here & ~kind
    T.put(a, 'id_aspen', whole(4.8 + 1.6 * (b > blit) - 1.0 * (b < 0.35) + light, 2))
    T.put(edge & ~kind, 'id_aspen', 6.6 + light)
    return here


def grove(T, x, y, rx, ry, seed, light=0.0, on=None):
    """An aspen grove in autumn: an irregular round mass of gold crowns, each billow lit at its upper left with a darker underside, and a gold-green shaded foot; on: where it may lie."""
    d = np.hypot((XX - x) / rx, (YY - y) / ry) + 0.35 * (vn(XX, YY, 1.3, seed) - 0.5)
    here = d < 1
    if on is not None:
        here &= on
    # billows: overlapping rounds about 2.5 px across
    b = vn(XX, YY * 1.2, 2.2, seed + 1)
    blit = vn(XX + 0.9, YY + 1.1, 2.2, seed + 1)
    s = 5.2 + 1.6 * (b > blit) - 1.4 * np.clip((YY - y) / ry, 0, 1) + 0.6 * (d < 0.5) + light
    T.put(here, 'id_aspen', whole(s, 2))
    return here


FIR = {5: ['.p.', '.o.', 'pom', '.om', 'onm'], 6: ['.p.', '.o.', 'pon', 'oom', '.om', 'onm'], 4: ['p.', 'om', 'onm', '.n'], 7: ['.p.', '.o.', 'pom', '.om', 'oonm', '.om.', 'oonm']}


def firs(T, trees, light=0.0):
    """Hand-placed firs: (column, foot row, height 4-7), each a narrow dark spire with a lit left edge; drawn far to near."""
    for x, foot, h in sorted(trees, key=lambda t: t[1]):
        T.sprite(FIR[h], x, foot, inks('id_lodgepole', light=light - 1.6 + 0.0), flip=False)


def meadow(T, R, edge, seed=41, light=0.0):
    """The near land round the road: dry straw grass with sage in clumps that grow toward us, below the road's upper edge (or the row `edge` past the road's end); returns its mask."""
    rtop = np.array([np.min(np.where(R.near[:, x])[0]) if R.near[:, x].any() else 99 for x in range(N)], float)
    line = np.where(rtop < 99, rtop, curve(edge, XX[0]))
    line = np.minimum(line, np.where(XX[0] > 40, curve(edge, XX[0]), 99))
    on = YY >= line[None, :]
    q = np.clip((YY - 24) / 40, 0, 1)
    n = (1 - q) * vn(XX, YY * 1.8, 1.6, seed) + q * vn(XX * 0.6, YY * 1.0, 1.6, seed + 1)
    s = 4.6 + 0.6 * q - 0.8 * (n < 0.3) + 0.6 * (n > 0.7) + light
    T.put(on, 'id_grass', whole(s, 2))
    m = (1 - q) * vn(XX, YY * 1.8, 1.4, seed + 3) + q * vn(XX * 0.55, YY * 0.9, 1.4, seed + 4)
    m2 = (1 - q) * vn(XX + 0.8, YY * 1.8 - 1.2, 1.4, seed + 3) + q * vn(XX * 0.55 + 0.5, YY * 0.9 - 0.7, 1.4, seed + 4)
    T.put(on & (m > 0.6), 'id_sage', whole(3.4 + 1.8 * (m2 < m) + light, 2))
    return on


# ---- the flock

# sheep seen from the side walking left, from the front, and three quarters (front left), by size: a its back, round and lit on top, b wool, c the shaded underside, d the soft shadow line
# under the body that parts it from the ewe behind, k a small dark head held forward, g its two small ears, l legs (shown on the front row only; elsewhere the shadow line). Far ewes (6 px and
# less) have one soft brown pixel for a head and no ears or legs, so the far band never gathers brown strokes that read as writing. Six in ten show a head; far ones only where no other
# head is within a pixel.
SHEEP = {
    'side': {12: ['.....aaa....', '....aaaaaa..', 'g.gaaabbbbb.', '.kkabbbbbbbc', '.kkbbbbbbbcc', '...cccccccc.', '....lddddl..'],
             10: ['.....aaa..', 'g.gaaaaab.', '.kkabbbbbc', '.kkbbbbbcc', '...cccccc.', '....ldddl.'],
             8: ['....aa..', 'g.gaaab.', '.kkbbbbc', '...cccc.', '...lddl.'],
             6: ['..aaa.', '.aabbb', 'kbbbcc', '..ddd.'],
             5: ['.aaa.', 'kbbbc', '.ddd.'],
             4: ['.aa.', 'kbbc', '.dd.']},
    'quarter': {12: ['.....aaa...', '....aaaaab.', 'g.gaaabbbbb', '.kkabbbbbbc', '.kkbbbbbbcc', '..cccccccc.', '...lddddl..'],
                10: ['.....aaa.', 'g.gaaaab.', '.kkabbbbc', '.kkbbbbcc', '..ccccc..', '...lddl..'],
                8: ['....aa.', 'g.gaaab', '.kkbbbc', '..cccc.', '..lddl.'],
                6: ['.aaa.', 'kabbc', '.bccc', '.ddd.'],
                5: ['.aa..', 'kbbbc', '.ddd.'],
                4: ['.aa.', 'kbbc', '.dd.']},
    'front': {8: ['.aaaa.', 'aaaaab', 'gbkkbg', '.ckkc.', '.l..l.'],
              6: ['.aaa.', 'aaabb', '.bkb.', '.ddd.'],
              5: ['.aa.', 'abbc', '.kc.'],
              4: ['.aa.', 'abbc', '.k..']},
}
# a sheep is 0.8 m tall and 1.3 m long: at 8 px a metre 7 rows (legs included) and 12 px with its head, at 6.5 px 6 rows and 10 px, at 5.5 px 5 rows and 8 px, at 4.5 px 4 rows and 6 px,
# at 3.5 px 3 rows and 5 px, at 3 px and less 3 rows and 4 px.
MID = 16.0                        # beyond this far along the road (the band's middle) a ewe is drawn far: one soft head pixel at most


def far_rows(rows):
    """A near drawing made far: ears to wool, legs to the shadow line, and of the head only its lowest pixel nearest the front."""
    ks = [(y, x) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == 'k']
    keep = max(ks, key=lambda q: (q[0], -q[1])) if ks else None
    out = []
    for y, r in enumerate(rows):
        out.append(''.join('b' if ch == 'g' else 'd' if ch == 'l' else ('k' if (y, x) == keep else 'c') if ch == 'k' else ch for x, ch in enumerate(r)))
    return out


def sheep_inks(dark=False, light=0.0, far=False):
    """A ewe's legend, in small steps so the band's motion stays soft; far: one beyond the band's middle, whose head is a soft brown."""
    w = 'id_sheeproad_wool'
    if dark:                       # the odd black ewe, near ones only: brown-black wool lit dull brown
        return dict(a=('id_fur', 3.6 + light), b=('id_fur', 2.6 + light), c=('id_fur', 1.8 + light), d=('id_fur', 1.2), k=('id_fur', 0.4), g=('id_fur', 1.2), l=('id_fur', 0.6))
    if far:
        return dict(a=(w, 8.6 + light), b=(w, 7.6 + light), c=(w, 6.6 + light), d=(w, 5.6 + light), k=('id_fur', 5.0), g=(w, 7.6 + light), l=(w, 5.6 + light))
    return dict(a=(w, 9.4 + light), b=(w, 8.2 + light), c=(w, 5.4 + light), d=(w, 4.2 + light), k=('id_fur', 1.8), g=('id_fur', 4.0), l=('id_fur', 2.4))


WIDE = 2.45                       # how far the flock reaches each side of the centre line, in metres; the asphalt's edges show beyond it
ALONG, ROOM = 1.5, 0.7               # a ewe's room along and across the road, in metres: enough that each back shows round
BED = 4.4                         # the shade between the bodies, on id_sheeproad_wool
TILE = 1.6                        # the length of asphalt after which the flock repeats, in metres; it moves that far in a loop: 0.17 m a second, a slow amble


class Flock:
    """A band of sheep on the road, walking down it toward us. They stand in a tile TILE metres long and the road's width across, laid at random with a sheep's room round each (ALONG by ROOM,
    1.5 by 0.7 m), repeated along the road; the tile moves its own length in a loop, so the flock flows on with no seam, and since all walk together none passes another and no two stack into
    a face. The flock's tail is ragged; its head runs off the panel."""

    def __init__(self, R, tail=27.0, seed=13, count=14):
        rng = np.random.default_rng(seed)
        self.R = R
        put = []
        tries = 0
        while len(put) < count and tries < 20000:
            tries += 1
            u, v = TILE * rng.random(), -WIDE + 2 * WIDE * rng.random()
            ok = True
            for q, w, _, _ in put:
                du = min(abs(u - q), TILE - abs(u - q))
                if (du / ALONG) ** 2 + ((v - w) / ROOM) ** 2 < 1:
                    ok = False
                    break
            if ok:
                put.append((u, v, rng.random() < 0.02, rng.random() < 0.6))
        self.sheep = put
        self.tail = tail
        self.seed = seed

    def end(self, v):
        """The flock's tail at v across: ragged, shorter at the edges."""
        return self.tail + 1.4 * (vn(np.asarray(v, float) * 2.0, 0.0, 1.0, self.seed) - 0.5) - 0.7 * (np.asarray(v, float) / WIDE) ** 2

    def at(self, p):
        """Every sheep at pose p: (u, v, dark, face showing), u from the near end of the road. Each weaves a little across the road as it walks, by where it is, so the copies of the tile
        never line up in rows and the loop still closes."""
        out = []
        shift = TILE * p / BEATS
        for o, v, dk, face in self.sheep:
            u = (o - shift) % TILE
            end = float(self.end(v))
            while u < end:
                if u > 8:
                    out.append((u, v + 0.16 * np.sin(2 * np.pi * u / 3.7 + 6.3 * o), bool(dk), bool(face)))
                u += TILE
        return out

    def bed(self, T, light=0.0):
        """The shade between the bodies: the road under the flock in a warm wool grey, its edge ragged, so the flock reads as one mass and never as lumps with dark gaps."""
        R = self.R
        u = np.nan_to_num(R.pu, nan=999.0)
        v = np.nan_to_num(R.pv, nan=0.0)
        side = WIDE + 0.15 + 0.35 * (vn(u * 1.5, v, 1.0, 3) - 0.5)
        on = R.near & (u < self.end(v) - 0.6) & (np.abs(v) < side)
        T.put(on, 'id_sheeproad_wool', whole(BED + 1.4 * np.clip((u - 14) / 8, 0, 1) + 0.6 * (vn(XX, YY, 1.2, 4) > 0.55) + light, 2))
        return on

    def draw(self, T, p, light=0.0):
        R = self.R
        here = self.at(p)
        put = []
        for u, v, dk, face in here:
            x, y, s = R.screen(u, v)
            x2, y2, _ = R.screen(u - 0.5, v)
            dx, dy = float(x2 - x), float(y2 - y)
            view = 'side' if abs(dx) > 1.6 * abs(dy) else ('quarter' if abs(dx) > 0.5 * abs(dy) else 'front')
            size = 12 if s >= 7.6 else 10 if s >= 6.2 else 8 if s >= 5.0 else 6 if s >= 4.0 else 5 if s >= 3.2 else 4
            rows = SHEEP[view].get(size, SHEEP[view][8] if size > 8 else None)
            far = u > MID or size <= 6
            if far:
                rows = far_rows(rows)
            front = not any(0 < u - q < 2.4 and abs(v - w) < 0.8 for q, w, _, _ in here)   # nothing close ahead: the front row, whose legs show
            put.append((float(R.plan(u, v)[1]), x, y, rows, dk and not far, face, dx > 0, far, front))
        heads, marks = [], np.zeros((N + 4, N + 4), bool)
        for Z, x, y, rows, dk, face, right, far, front in sorted(put, key=lambda q: -q[0]):
            w = len(rows[0])
            ink = sheep_inks(dk, light, far=far)
            if not front:                  # legs hidden by the ewe in front: the shadow line runs on
                ink = dict(ink, l=ink['d'])
            if not face:                   # its head is down behind the ewe in front
                ink = dict(ink, k=ink['c'], g=ink['b'])
            x0, y0 = int(round(x - w / 2)), int(round(y))
            if not far:                    # the ewe behind is in shade where this one's back meets her: a soft line one step deeper along the top of the back
                wool = T.index('id_sheeproad_wool')
                for i in range(w):
                    col = [j for j, r in enumerate(rows) if (r[::-1] if right else r)[i] != '.']
                    if col:
                        py, qx = y0 - len(rows) + col[0], x0 + i
                        if 0 <= py < N and 0 <= qx < N and T.name[py, qx] == wool:
                            T.step[py, qx] = max(0.0, T.step[py, qx] - 1.2)
            T.sprite(rows, x0, y0, ink, flip=right)
            if face:
                heads.append((rows, x0, y0, {c: ink[c] for c in 'kg'}, right, far))
        for rows, x, y, ink, right, far in sorted(heads, key=lambda h: h[5]):   # the heads that show stand out between the bodies, near ones first
            w = len(rows[0])
            px = [(y - len(rows) + 1 + j, x + (w - 1 - i if right else i)) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch in 'kg']
            px = [(py, qx) for py, qx in px if -1 <= py <= N and -1 <= qx <= N]
            if far and any(marks[py + 1:py + 4, qx + 1:qx + 4].any() for py, qx in px):
                continue                   # no two marks join into a stroke
            T.sprite(rows, x, y, ink, flip=right)
            for py, qx in px:
                marks[py + 2, qx + 2] = True


# ---- the herder, the dogs and the car

# the herder on a bay horse, side on, walking left behind the flock, 12 x 9 px at 2.9 px a metre (withers 5 px, 1.55 m; the rider's hat 9 px up, 2.5 m, a row large so the rider reads): h felt hat, H its brim, s skin, S skin in
# shade, j jacket, J its shade, q jeans, m horse, M its lit back, n its shade, k mane, tail and lower legs, z muzzle. Three poses: standing, a hand lifted, a hind leg rested.
RIDER = {
    'stand': ['.....hh.....',
              '....HHHH....',
              '.kk..sS.....',
              'kmmk.jJ.....',
              'zmmmMjJMM...',
              '..mmmqmmmmmk',
              '...nmmmmmmnk',
              '...m.n..m.nk',
              '...k..k.k..k'],
    'rest': ['.....hh.....',
             '....HHHH....',
             '.kk..sS.....',
             'kmmk.jJ.....',
             'zmmmMjJMM...',
             '..mmmqmmmmmk',
             '...nmmmmmmn.',
             '...m.n..mn.k',
             '...k..k.k...'],
    'wave': ['...s.hh.....',
             '...jHHHH....',
             '.kk.jsS.....',
             'kmmk.jJ.....',
             'zmmmMjJMM...',
             '..mmmqmmmmmk',
             '...nmmmmmmnk',
             '...m.n..m.nk',
             '...k..k.k..k'],
}
RIDER_INK = dict(h=('id_loam', 3.0), H=('id_loam', 2.0), s=('id_skin', 6.6), S=('id_skin', 5.0), j=('id_red', 4.6), J=('id_red', 3.0), q=('id_denim', 2.6),
                 m=('id_fur', 3.8), M=('id_fur', 5.0), n=('id_fur', 2.4), k=('id_fur', 0.8), z=('id_fur', 1.4))

# a working dog, black with a white chest and blaze, 6 x 3 px at 3-3.7 px a metre (0.55 m at the shoulder, drawn a row large to read): running left, stretched and gathered, and standing with its head up
DOG = {
    'stretch': ['kk....', '.wkkkt', 'k...k.'],
    'gather': ['kk....', '.wkkk.', '..kk.t'],
    'stand': ['kk....', 'wkkkkt', '.k..k.'],
    'sit': ['kk....', 'wkkt..', 'kkk...'],
}
DOG_INK = dict(k=('id_steel', 1.2), w=('id_white', 6.0), t=('id_steel', 2.4))

# the small car, invented: long hood, set-back cabin, short boot; no grille, badge or wheel star. 20 x 7 px facing right at 5 px a metre (1.5 m tall, 4 m long). r paint, R its lit top, p its
# shade, g glass, G glass lit, d the driver barely seen, o tyre, i hub, x the sill's shadow.
CAR = ['......RRRRRR........',
       '.....RgggdgGR.......',
       '....RggggdGGgRRR....',
       '.RRRrrrrrrrrrrrrRRR.',
       'prrrrrrrrrrrrrrrrrrr',
       'pppoiopppppppppoiopx',
       '...ooo.........ooo..']
# the same car nearer, 24 x 9 px at 6.2 px a metre (1.45 m, 3.9 m)
CAR_NEAR = ['.......RRRRRRRR.........',
            '......RggggdgggGR.......',
            '.....RgggggdggGGGR......',
            '..RRRRrrrrrrrrrrrrRRRR..',
            '.Rrrrrrrrrrrrrrrrrrrrrrr',
            'prrrrrrrrrrrrrrrrrrrrrrr',
            'pppppppppppppppppppppppx',
            'pppoiiopppppppppppoiiopx',
            '...oooo..........oooo...']
CAR_INK = dict(R=('id_denim', 5.2), r=('id_denim', 3.6), p=('id_denim', 2.2), g=('id_steel', 5.4), G=('id_steel', 7.0), d=('id_steel', 3.4), o=('id_steel', 1.0), i=('id_steel', 5.0),
               x=('id_steel', 1.6))


# ---- the story, once a loop on the shared beat: the flock flows on all the while. The near dog waits at the tail, then darts down the flock's outer edge toward the waiting car to turn in the
# stragglers, stops, and trots back; as it comes back the herder lifts a hand to the driver, then the horse rests a hind leg. Quiet before and after.

def dog_at(p):
    """The darting dog at pose p: (u along the road, its drawing, facing back up the road)."""
    out, stop, home = (5, 11), (11, 14), (14, 22)
    if out[0] <= p < out[1]:
        return 26.0 - 7.0 * ease((p - out[0] + 1) / (out[1] - out[0])), ('stretch', 'gather')[p % 2], False
    if stop[0] <= p < stop[1]:
        return 19.0, 'stand', p >= stop[0] + 2
    if home[0] <= p < home[1]:
        return 19.0 + 7.0 * ease((p - home[0] + 1) / (home[1] - home[0])), ('stretch', 'gather')[p % 2], True
    return 26.0, 'stand', p >= home[1]


def herder_pose(p):
    if 17 <= p < 23:
        return 'wave'
    if 25 <= p < 30:
        return 'rest'
    return 'stand'


def aspen(T, x, foot, top, crown, seed, light=0.0):
    """A near aspen in autumn: a white trunk 2 px wide from `foot` up to row `top`, lit on its left, with dark knots and a fork into its crown; the crown a dark gold-green body (centre column, row,
    radius across, radius up) under 30-40 overlapping billows each lit at its upper left. Never separate clumps (broccoli)."""
    cx, cy, rx, ry = crown
    rng = np.random.default_rng(seed)
    for y in range(top, foot + 1):
        lean = (foot - y) * 0.06
        X = int(round(x + lean))
        T.dot(X, y, 'id_white', 7.4 + light)
        T.dot(X + 1, y, 'id_white', 4.6 + light)
        if (y * 7 + seed) % 6 == 0:
            T.dot(X + (y % 2), y, 'id_stone', 2.2 + light)
    body = np.hypot((XX - cx) / rx, (YY - cy) / ry) + 0.3 * (vn(XX, YY, 1.5, seed) - 0.5) < 1
    T.put(body, 'id_aspen', 3.4 + light)
    for i in range(int(30 + 10 * rng.random())):
        t, r = 2 * np.pi * rng.random(), np.sqrt(rng.random())
        bx, by = cx + 0.95 * rx * r * np.cos(t), cy + 0.95 * ry * r * np.sin(t)
        br = 1.1 + 0.9 * rng.random()
        d = np.hypot(XX - bx, YY - by)
        lit = np.hypot(XX - bx + 0.6 * br, YY - by + 0.6 * br)
        here = (d < br) & body
        up = 0.9 - 0.5 * (by - cy) / ry - 0.4 * (bx - cx) / rx                   # the crown's upper left takes the sun
        T.put(here, 'id_aspen', whole(np.where(lit < 0.75 * br, 6.4 + up, np.where(d < 0.7 * br, 5.4 + 0.6 * up, 4.4)) + light, 2))


def traverse(T, pts, ramp='id_sheeproad_road', step=5.0, haze=0.2):
    """A far stretch of the road on a hillside: a level-ish line 1 px deep through hand-laid points, with a pale cut bank above it."""
    P = along(pts, 30)
    for x, y in P:
        T.dot(x, y, ramp, step)
        T.dot(x, y - 1, 'id_grass', 7.0)
        if 0 <= int(round(y)) < N and 0 <= int(round(x)) < N:
            T.haze[int(round(y)), int(round(x))] = haze


PLAN = {
    True: dict(cam=(9.0, 7.5, 56.0),
               sky=[(0, 1.2), (8, 2.4), (16, 3.6), (24, 4.6)],
               range=[(-4, 10), (3, 7), (9, 8), (15, 3), (21, 6), (26, 5), (31, 9), (37, 7), (44, 2), (50, 5), (55, 4), (60, 8), (68, 6)],
               back=[(-4, 15), (6, 12), (16, 14), (24, 17), (30, 16), (38, 14), (48, 13), (58, 12), (68, 14)],
               right=[(22, 24), (30, 19), (38, 16), (46, 14), (56, 11), (68, 10)],
               traverse=[(34, 19.6), (42, 18.4), (50, 16.8), (58, 15.6), (66, 14.6)],
               left=[(-4, 14), (4, 16), (12, 19), (20, 22), (28, 26), (34, 30), (40, 34)],
               edge=[(40, 30), (52, 26), (60, 23), (68, 22)],
               groves=[(6, 22, 6, 3.5), (18, 27, 4, 2.6), (2, 30, 4, 3), (40, 21, 4, 2.4), (58, 18, 6, 2.6), (27, 31, 3, 2)],
               back_groves=[(10, 16, 4, 2), (36, 17, 3, 1.6), (52, 14, 3, 1.4)],
               firs=[(9, 19, 5), (12, 20, 6), (15, 21, 5), (24, 24, 4), (33, 22, 4), (6, 36, 6), (11, 35, 7), (16, 37, 5)],
               clear=[(4, 30, 18, 39)],
               aspens=[(61, 63, 34, (61, 36, 5, 7), 3), (63, 63, 28, (64, 30, 3, 6), 4)],
               herder=28.6, car=18.4, land=-1.1,
               shade=[(30, -8), (42, 0), (54, 8), (64, 14)],
               far_road=33),
    False: dict(cam=(22.0, 7.0, 46.0),
                sky=[(0, 4.2), (4, 5.0), (26, 5.2), (34, 6.0)],
                range=[(-4, 26), (3, 23), (9, 25), (14, 21), (20, 25), (28, 27), (36, 26), (44, 26), (50, 24), (56, 20), (62, 23), (68, 21)],
                back=[(-4, 26), (6, 27), (16, 28), (24, 29), (30, 29), (38, 28), (48, 28), (58, 27), (68, 26)],
                right=[(24, 35), (34, 31), (42, 29), (50, 28), (58, 26), (68, 25)],
                traverse=[(40, 31.6), (50, 30.4), (58, 29.2), (66, 28.4)],
                left=[(-4, 27), (4, 28), (12, 30), (20, 32), (28, 35), (34, 38), (40, 42)],
                edge=[(40, 38), (52, 34), (60, 32), (68, 31)],
                groves=[(6, 32, 5, 3), (2, 38, 4, 3), (58, 29, 5, 3)],
                back_groves=[],
                firs=[(10, 31, 4), (13, 32, 5), (8, 37, 5), (27, 40, 4)],
                clear=[(4, 33, 18, 39), (23, 35, 33, 42)],
                aspens=[],
                herder=28.6, car=18.4, land=-1.5,
                shade=[(34, -8), (46, 0), (58, 8), (66, 14)],
                far_road=33),
}


def shade(edge, deep=1.0, soft=2.5, seed=8):
    """The shade of the aspens beyond the panel's left edge, thrown across the near road by the low morning sun: steps taken off every ramp left of a line through (row, column) points, its
    edge dappled by the leaves and `soft` px wide. Still, so the sheep walk into it."""
    line = curve(edge, YY[:, 0])[:, None] + 2.4 * (vn(0 * XX + 3, YY, 2.0, seed) - 0.5) + 1.2 * (vn(XX, YY, 1.0, seed + 1) - 0.5)
    return deep * ease((line - XX) / soft + 0.5) * (YY >= edge[0][0] - 2)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    T.haze = np.zeros((N, N))
    sky(T, P['sky'])
    R = Road(Camera(*P['cam']))
    u0 = P['far_road']
    R.near = R.on & (R.pu <= u0)
    ranges(T, P['range'], snow=8 if art else 24)
    back, _ = hill(T, P['back'], seed=11, haze=0.3)
    for i, g in enumerate(P['back_groves']):
        grove(T, *g, seed=50 + i, on=back)
    right, _ = hill(T, P['right'], seed=21, haze=0.12, light=-0.8 + P['land'])
    hx, hy, _ = R.screen(P['herder'], 0.4)
    open_ = (np.abs(XX - hx) <= 11) & (YY >= hy - 14) & (YY <= hy + 10)     # open grass behind the herder, so horse and rider stand clear of the dark firs
    woods(T, right & ~open_, 22, fir=0.45, cover=0.36, scale=6.5)
    traverse(T, P['traverse'])
    left, _ = hill(T, P['left'], seed=31, light=-1.4 + P['land'])                  # its slope faces away from the sun
    for x0, y0, x1, y1 in P['clear']:                                     # open slope where a wood's patch would lie like an animal
        open_ |= (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    woods(T, left & ~R.near & ~open_, 32, fir=0.6, cover=0.36, light=-0.8, scale=7.0)
    land = meadow(T, R, P['edge'], light=-1.0 + P['land'])
    for i, g in enumerate(P['groves']):
        grove(T, *g, seed=60 + i, on=~R.near)
    firs(T, P['firs'])
    T.put(R.near & (np.abs(R.pv) <= HALF), 'id_sheeproad_road', 4.0)
    T.put(R.near & (np.abs(R.pv) > HALF), 'id_loam', 6.0)
    T.haze[R.near | land] = 0
    uncross(T)                     # the land is still: no fir top makes a plus
    F = Flock(R)
    F.bed(T)
    F.draw(T, p)
    x, y, sc = R.screen(P['herder'], 0.4)
    T.sprite(RIDER[herder_pose(p)], int(round(x)) - 5, int(round(y)), RIDER_INK)
    u, pose, back = dog_at(p)
    x, y, sc = R.screen(u, -3.0)
    T.sprite(DOG[pose], int(round(x)) - 3, int(round(y)), DOG_INK, flip=back)
    x, y, sc = R.screen(P['herder'] - 2.0, 3.0)                         # the other dog holds the band's far edge, clear of the horse's head
    T.sprite(DOG['stand' if p % 16 < 9 else 'sit'], int(round(x)) - 3, int(round(y)), DOG_INK)
    x, y, sc = R.screen(P['car'], -HALF - 0.9)
    car = CAR_NEAR if sc > 5.6 else CAR                                # the car at its true size: 1.5 m tall
    T.sprite(car, int(round(x)) - len(car[0]) // 2, int(round(y + 7 - len(car))), CAR_INK)
    for x, foot, top, crown, seed in P['aspens']:
        aspen(T, x, foot, top, crown, seed)
    T.step = np.where(T.step >= 0, np.clip(T.step - shade(P['shade']), 0, 10), -1)
    uncross(T)                     # and where heads, legs and ears meet between the bodies
    return T, R


def hazed(T):
    """The picture laid so far, with the day's haze over the far land."""
    im = np.zeros((N, N, 3))
    T.lay(im)
    hz = colours('id_sheeproad_haze', np.full((N, N), 7.0))
    return im + (hz - im) * T.haze[..., None]


def frame_at(p, art):
    return hazed(scene(art, p)[0])


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flock')


if __name__ == '__main__':
    steps = {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, r in steps.items() for i in r) >= 4.55
    skies = {'mountain day': [(y, pk.shade('id_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
