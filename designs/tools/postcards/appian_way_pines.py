"""appian-way-pines: a flock crosses the old road, one sheep stops to stare at the cyclist, and everybody comes back for it; Italy, held for 22 May 2029, on a 64x64 LED panel.

The picture. The Appian Way outside Rome just after sunrise. Umbrella pines line both sides of the straight road and grow smaller toward the low sun: tall bare trunks, ribs that fan out, flat crowns. The road is laid with big worn blue black stones, larger toward us, with the light on them in the middle. Nine sheep with dark faces cross from the right to the left. In front a cyclist of today sits astride a turquoise bicycle, in a red jumper, stone-coloured trousers and a plain helmet, one foot down.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The flock trots off behind the hedge at the left. The cyclist lifts the foot to the pedal. But the last sheep has stopped in the middle of the road; it looks at the cyclist, and calls. Foot down. At last it walks on, foot up again, and out of the hedge comes the whole flock, back to see where it has got to. Foot down, eyes shut, a long breath.

How the loop closes. The flock gathers round the one that stopped, they turn round one by one, and all set off to the left together: that is the first frame again. Nobody enters from anywhere but the hedge they went behind, and the one that stopped never leaves the picture.

Facts and sources, for shape and habit only. The roadway is about 14 Roman feet, 4.1 m, between its raised edges, and is laid with polygonal blocks of leucitite, a dark lava from the Alban Hills (Parco Archeologico dell'Appia Antica; SIGEA, the Italian society for environmental geology). Stone pines are 12-20 m tall as a rule and can pass 25 m, with a broad flat crown over 8 m wide when old, and they line the Via Appia (Wikipedia: Stone pine). Flocks of sheep still graze in the regional park, in the Caffarella valley beside the road (Radio Colonna; Wikipedia: Park of the Caffarella). Sizes: 16 px to the metre at the bicycle, 10 at the nearest sheep, 5 at the farthest. Departures: the sun stands near the road's far end, where in late May it would rise well to the left of it; the pines are drawn at 13-14 m and evenly spaced, so that whole trees fit; the low hedge that hides the flock is invented, and the ruins beside the road are left out.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'appian-way-pines'
FRAMES, SPEED = 48, 200
META = {"title": "The Old Road", "category": "nature",
        "description": "Umbrella pines line the worn black stones of the Appian Way outside Rome at sunrise while a flock of sheep crosses and a cyclist waits with one foot down. The last sheep stops to stare, and the whole flock comes back to fetch it. "
                       "#rome #sheep #pixelart"}
# the series' text pair for pale skies and lit walls
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_pinedawn': pk.make_ramp(['#0E1C2A', '#173432', '#2A5040', '#4E6C40', '#A08C44', '#F0C878']),          # umbrella pines before a low sun: ink green shade (0-2), deep green (3-5), olive with gold on the edge (7-10)
    'it_dawnbasalt': pk.make_ramp(['#1A1E34', '#3A4058', '#585E76', '#7E7A8C', '#C09A8E', '#F6CC9A']),          # the worn stones of an old road at sunrise: ink blue (0-1), blue grey (3-5), mauve sheen (6-7), rose gold light (8-10)
    'it_dawnfleece': pk.make_ramp(['#4A3E5E', '#7C6A80', '#AC9696', '#D2BCA6', '#F6DCAC', '#FFF4D2']),          # fleece with the sun behind it: plum shade (0-1), mauve cream (3-4), warm cream (5-6), gold edge (8-10)
    'it_lauro': pk.make_ramp(['#122430', '#1E3C3C', '#34563E', '#5E7A42', '#B0A450', '#F2D27C']),          # a low hedge in its own shade: blue green (0-3), leaf green (4-6), sun on the top leaves (8-10)
    'it_verge': pk.make_ramp(['#1E3444', '#345448', '#587244', '#94924C', '#D4B45E', '#F6DE98']),          # wayside grass at sunrise: blue green shade (0-3), green (4-5), straw gold (7-10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_goldsky': pk.make_ramp(['#54467C', '#A07498', '#E2A48E', '#F6C882', '#FCE2A6', '#FFF6DC']),
    'it_neonaqua': pk.make_ramp(['#06182E', '#0A4660', '#128C9C', '#3CCEC8', '#98F0DE', '#EEFFF6']),
    'it_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'it_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'it_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'it_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'it_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'it_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('it_goldsky',)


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


# ---- the plan of each version. One camera a version: a place s pixels to the metre lies on row far + eye * s, and m metres right of the road's middle on column mid + m * s.
# sun: column, row, radius; crowns: the pines, far to near: column of the trunk at the foot, row of the crown's flat under side, half width, height of the dome, trunk's width, lean at the top
PLAN = {
    True: dict(mid=48, far=33, eye=1.75, sun=(45.0, 27.0, 2.6), foot=61, rider=0,
               pines=[(50, 29, 2.6, 2, 1, 0), (44, 29, 2.4, 2, 1, 0), (52, 26.5, 4, 2.6, 1, 0), (41, 26.5, 4.4, 2.6, 1, 0), (54, 23.5, 5.4, 3, 1, 0), (37, 23, 6.4, 3.4, 1, -1), (57, 18, 8, 4.4, 2, 1), (33, 18, 8.6, 4.4, 2, -1), (62, 10, 12, 6, 2, 1), (25, 10, 13.6, 6, 2, -2)]),
    False: dict(mid=48, far=41, eye=1.35, sun=(45.0, 35.0, 2.6), foot=62, rider=0,
                pines=[(50, 38, 2.4, 1.6, 1, 0), (44, 38, 2.4, 1.6, 1, 0), (52, 36, 3.6, 2.2, 1, 0), (41, 36, 3.8, 2.2, 1, 0), (55, 33, 5.4, 3, 1, 1), (37, 33, 5.6, 3, 1, -1), (30, 30, 8.4, 3.6, 2, -1), (61, 25, 10, 5, 2, 1), (3, 22, 10, 5, 2, 0)]),
}
SKY = {True: [(0, 2.4), (10, 3.6), (20, 5.2), (28, 7.0), (33, 8.0)], False: [(0, 3.0), (12, 3.6), (25, 4.8), (32, 6.2), (40, 8.0)]}
WALL = 2.35          # metres from the road's middle to the hedge that hides who has crossed


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def scale_at(art, row):
    """Pixels to the metre of the ground at a row."""
    P = PLAN[art]
    return np.maximum((row - P['far']) / P['eye'], .01)


def sky(T, art):
    P = PLAN[art]
    x, y, r = P['sun']
    d = np.hypot((XX - x) * .8, YY - y)
    v = sky_steps(SKY[art], YY) + 2.2 * np.exp(-(d / 8.0) ** 2) * (YY > (0 if art else 27))
    T.put(YY >= 0, 'it_goldsky', np.minimum(v, 9.2))
    T.put(np.hypot(XX - x, YY - y) <= r, 'it_goldsky', 10)


def hills(T, art):
    """Low land in the morning haze; no edge of it runs level behind the trunks."""
    h = PLAN[art]['far']
    top = h - 2.4 - 1.6 * np.sin(XX * .11 + 1.0) - .9 * np.sin(XX * .23)
    on = YY >= np.round(top)
    T.put(on, 'it_goldsky', whole(6.4 - .35 * (h - YY), 4))


def pine(T, i, x, base, half, dome, wide, lean, foot):
    """One umbrella pine: a slim bare trunk that leans a little, ribs that fan out under the crown, and a flat crown of three or four clumps."""
    v = 2.2 if half > 9.5 else 3.0 if half > 7 else 3.9 if half > 5 else 4.8 if half > 3 else 5.4          # paler with distance, in the morning haze
    fork = base + max(1.5, half * (.62 if half > 9 else .52))
    k = lambda y: x + lean * np.clip((foot - y) / (foot - base), 0, 1) ** 1.6
    for y in range(int(fork), int(foot) + 1):
        for j in range(wide):
            T.dot(np.floor(k(y)) + j, y, 'it_bark', (2.6 if j == 0 else 4.6) + .8 * (half < 9) if wide > 1 else 4.2 + .6 * (half < 4))
    tx = np.floor(k(fork))
    if half > 4.5:
        for a in (-.74, .06, .74) if half < 9 else (-.8, -.42, .3, .78):
            end = (tx + wide / 2 + a * half, base + .4)
            for u in np.linspace(0, 1, 24):          # each rib leaves the trunk steeply and bends outward
                T.dot(tx + (end[0] - tx) * u ** 1.1, fork + (end[1] - fork) * u ** .9, 'it_bark', 2.8 + 1.2 * (half < 9) + (half < 7))
    cx = k(base)
    n = 4 if half > 9 else 3
    crown = np.zeros((N, N), bool)
    light = np.zeros((N, N))
    for j in range(n):
        u = (j - (n - 1) / 2) / ((n - 1) / 2) if n > 1 else 0
        w = half * (.52 if n == 3 else .42) * (.9 + .25 * _hash(i, j, 3))
        c = cx + u * (half - w)
        b = base - (.9 if abs(u) < .5 else 0) + round(1.1 * (_hash(i, j, 8) - .5)) * (half > 5)
        high = dome * (1.0 - .3 * u * u) * (.9 + .2 * _hash(i, j, 5))
        e = np.abs((XX - c) / w) ** 2.4 + (np.maximum(b - YY, 0) / high) ** 2.4
        ragged = b + (vn(XX, YY * 0, 1.7, 40 + i + j) > .62)
        on = (e <= 1) & (YY <= ragged)
        crown |= on
        light = np.where(on, (b - YY) / high, light)
    crown = tidy(crown) if half > 5 else crown
    top = crown & ~shifted(crown, 0, 1)
    T.put(crown, 'it_pinedawn', whole(v - .9 + 2.4 * light + (1.6 * (vn(XX, YY, 2.0, 70 + i) - .5) if half > 5 else 0), 2))
    T.lift(top, 1.2)
    return crown


def stones(art):
    """The paving: big stones of many corners, laid out in metres on the road and seen by the camera. Returns each pixel's scale, its metres from the middle, the tone of its stone and where a joint runs."""
    P = PLAN[art]
    s = scale_at(art, YY + .5)
    X, Z = (XX + .5 - P['mid']) / s, 64.0 / s
    wide, deep = .92, .92 * P['eye'] / 1.75 + .35 * (not art)
    gx, gz = np.floor(X / wide), np.floor(Z / deep)
    best, who, tone = np.full((N, N), 99.), np.zeros((N, N)), np.zeros((N, N))
    for a in (-2, -1, 0, 1, 2):
        for b in (-2, -1, 0, 1, 2):
            cx, cz = gx + a, gz + b
            px = (cx + .5 * (cz % 2) + .5 + .5 * (_hash(cx, cz, 1) - .5)) * wide
            pz = (cz + .5 + .5 * (_hash(cx, cz, 2) - .5)) * deep
            d = np.hypot((X - px) / wide, (Z - pz) / deep)
            near = d < best
            who, tone, best = np.where(near, cx * 97 + cz, who), np.where(near, _hash(cx, cz, 7), tone), np.where(near, d, best)
    joint = (who != shifted_value(who, 1, 0)) | (who != shifted_value(who, 0, 1))
    return s, X, tone, joint


def shifted_value(a, dx, dy):
    return np.roll(a, (dy, dx), (0, 1))


def ground(T, art):
    P = PLAN[art]
    h = P['far']
    on = YY >= h
    s, X, tone, joint = stones(art)
    near = np.clip((s - 5) / 5, 0, 1)
    T.put(on, 'it_verge', whole(3.4 + 1.3 * ((XX < 26) & (YY > h + 14)) + 1.6 * (vn(XX / 2.2, YY, 1.6, 12) - .5) + 1.4 * np.exp(-((XX - P['mid']) / 14.0) ** 2), 2))
    road = on & (np.abs(X) <= 2.05)
    glow = 2.3 * np.exp(-((XX - P['sun'][0]) / (7.0 + .16 * (YY - h))) ** 2) * np.clip(1.25 - (YY - h) / 38.0, 0, 1)
    T.put(road, 'it_dawnbasalt', whole(3.8 + 1.0 * (tone - .5) + glow, 2))
    T.put(road & joint & (near > 0), 'it_dawnbasalt', whole(4.2 + 1.4 * near + glow, 2))
    kerb = on & (np.abs(X) > 2.05) & (np.abs(X) <= 2.05 + 1.3 / s)
    T.put(kerb, 'it_drystone', whole(3.2 + glow, 2))
    # bushes and tall grass along the road's far end: they hide where land and sky meet, and the feet of the trunks
    high = np.round(1.6 + 2.2 * vn(XX, XX * 0, 3.4, 90) + .05 * np.abs(XX - P['mid'])) * np.clip(np.abs(XX - P['mid']) / 3 - .4, 0, 1)
    bush = (YY >= h - np.round(high)) & (YY <= h + 1) & (np.abs(XX - P['mid']) > 1)
    T.put(bush, 'it_lauro', whole(4.2 + 1.2 * (vn(XX, YY, 1.8, 91) - .5) - .035 * np.abs(XX - P['mid']), 2))
    T.put(bush & ~shifted(bush, 0, 1), 'it_lauro', whole(7.2 - .05 * np.abs(XX - P['mid']), 2))


def hedge(T, art, near):
    """Low hedges along both verges. The near one on the left ends where the flock crosses, and hides who has gone behind it."""
    P = PLAN[art]
    for side, a, b, high, seed in (((-1, 10.9, 40, 1.6 if art else 1.42, 7),) if near else ((-1, .6, 4.6, 1.25, 5), (1, .6, 40, .95, 6))):
        s = np.maximum((XX + .5 - P['mid']) * side / WALL, .01)
        bump = 1.0 * (vn(XX, XX * 0, 2.6, seed) - .4) * np.clip(s / 5, .2, 1.4)
        top = P['far'] + (P['eye'] - high) * s - bump
        foot = P['far'] + P['eye'] * s
        if near:          # grass in front of it, where the bicycle stands
            foot = np.minimum(foot, P['foot'] - 9 + np.round(1.4 * vn(XX, XX * 0, 3.0, 77)))
        on = (s >= a) & (s <= b) & (YY >= np.round(top)) & (YY <= np.round(foot))
        end = P['mid'] + side * WALL * (a if near else b)          # its round end
        k = (XX - end + 3.5) if near else (end + 3.5 - XX) if side < 0 else np.full((N, N), -1.0)
        k = np.maximum(k, 0)
        on &= YY >= np.round(top) + .35 * k ** 2
        T.put(on, 'it_lauro', whole(3.0 + 2.2 * (vn(XX, YY, 2.0, 31 + seed) - .5) + .9 * (YY < top + 3), 2))
        T.put(on & ~shifted(on, 0, 1), 'it_lauro', whole(np.where(near & (XX > 7), 4.6, 6.0), 2))
# ---- the flock. w fleece, l its lit edge, W its shade; f face, e ear, x eye; k near leg, K far leg. All look left as drawn.
# three sizes for three distances, the legs apart from the body: four stages of a walk
SHEEP = {
    'S': ['...lll..', '.ellwwl.', 'ffwwwwwl', 'ffwwwwww', '..WwwwW.'],
    'M': ['....llll...', '.eelwwwwll.', 'ffflwwwwwwl', '.ffwwwwwwww', '..wwwwwwwwW', '...WWwwwWW.'],
    'L': ['......lllll...', '.ee.llwwwwwll.', '.ffelwwwwwwwwl', 'fffflwwwwwwwww', 'fff.wwwwwwwwww', '....wwwwwwwwwW', '....WwwwwwwwWW', '.....WWWwwWWW.'],
}
STEP = {'S': [['...kKkK.', '..k.KkK.'], ['...kKkK.', '...kKkK.'], ['...KkKk.', '..K.kKk.'], ['...kKkK.', '...kKkK.']],
        'M': [['...kK..kK..', '..k..Kk..K.'], ['...kK..kK..', '...kK..kK..'], ['...Kk..Kk..', '..K..kK..k.'], ['...kK..kK..', '...kK..kK..']],
        'L': [['.....kK...kK..', '....k..K.k..K.'], ['.....kK...kK..', '.....kK...kK..'], ['.....Kk...Kk..', '....K..k.K..k.'], ['.....kK...kK..', '.....kK...kK..']]}
STAND = {'S': ['...kKkK.', '...kKkK.'], 'M': ['...kK..kK..', '...kK..kK..'], 'L': ['.....k.K..k.K.', '.....k.K..k.K.']}

# the large one that stops: it looks at us, and calls
LOOK = ['..lll..llll...', '.fffffwwwwwll.', 'efxfxfewwwwwwl', 'e.fff.ewwwwwww', '..fff.wwwwwwww', '...pWwwwwwwwwW', '....WwwwwwwwWW', '.....WWWwwWWW.']
CALL = ['.......lllll..', '.eell.wwwwwll.', 'fxfflwwwwwwwwl', 'fffffwwwwwwwww', '.mmffwwwwwwwww', '.ff.wwwwwwwwwW', '....WwwwwwwwWW', '.....WWWwwWWW.']


def fleece(v=0.0):
    return dict(w=('it_dawnfleece', 4.2 + v), l=('it_dawnfleece', 6.4 + v), W=('it_dawnfleece', 3.0 + v), f=('it_bark', 2.4), e=('it_bark', 3.4), x=('it_dawnfleece', 7), k=('it_bark', 2.4), K=('it_bark', 3.2), m=('it_flesh', 5), p=('it_bark', 5.6))


def sheep(T, size, x, foot, right, stage, v=0.0, rows=None):
    """One sheep, its left column and the row of its feet. stage: 0-3 of the walk, or None: it stands."""
    legs = STAND[size] if stage is None else STEP[size][stage % 4]
    rows = (rows or SHEEP[size]) + legs
    T.lift(box(x + 1, foot, x + len(rows[0]) - 2, foot + 1) | box(x + 3, foot + 2, x + len(rows[0]) - 4, foot + 2), -.8)
    was = T.isa('it_dawnfleece')
    on = T.sprite(rows, x, foot, fleece(v), flip=right)
    curl = on & T.isa('it_dawnfleece') & (T.step == whole(4.2 + v, 2)) & (_hash(XX - x, YY - foot, int(v * 10) + 30) > .80)          # curls: they walk with the sheep
    T.lift(curl, -.6)
    for a, b in ((1, 0), (-1, 0), (0, -1)):          # shade on the fleece behind it, so that two sheep stay two
        T.put(shifted(on, a, b) & was & ~on, 'it_dawnfleece', 2.0)


# ---- the cyclist. s skin, S its shade; h hair, H its light; c helmet, C its shade, d its slot; e eye; n nose; m mouth
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .6), S=('it_skin', v - .8), n=('it_skin', v + .9), m=('it_skin', v - 2.0), b=('it_skin', v - 1.6), e=('it_hair', 0))


HEAD = ['...gggg...',
        '.ccgcccgc.',
        'cccCcccCcg',
        'ccccCcccCc',
        'cccccccccc',
        '.hhhSssss.',
        'hhhSssses.',
        'hHhSssssln',
        '.hhSsssss.',
        '..hSssssm.',
        '....sssss.',
        '....SSs...']
INK = dict(skin(6.0), h=('it_hair', 1.8), H=('it_hair', 3.4), c=('it_neonaqua', 5.4), g=('it_neonaqua', 7.4), C=('it_neonaqua', 3.4))
RING = ['...#####...', '.##.....##.', '.#.......#.', '#.........#', '#.........#', '#.........#', '#.........#', '#.........#', '.#.......#.', '.##.....##.', '...#####...']


def line(T, a, b, name, v, r=.6):
    T.put(thick(a, b, r, r), name, v)


def bicycle(T, x, f):
    for c in (7, 24):
        T.sprite(RING, x + c - 5, f, {'#': ('it_iron', 1.0)})
        T.dot(x + c, f - 5, 'it_iron', 6)
    paint = ('it_neonaqua', 5.6)
    line(T, (x + 7, f - 5), (x + 15, f - 5), *paint)
    line(T, (x + 15, f - 5), (x + 21, f - 11), *paint)
    line(T, (x + 15, f - 5), (x + 12, f - 12), *paint)
    line(T, (x + 20.6, f - 13), (x + 24, f - 5), *paint)
    line(T, (x + 20.4, f - 15), (x + 20.6, f - 13), 'it_steel', 6.0)
    T.put(box(x + 9, f - 13, x + 13, f - 13), 'it_hair', 1.6)


def rider(T, art, p):
    x, f = PLAN[art]['rider'], PLAN[art]['foot']
    pose, eye = at_pose(R_AT, p)
    lean = int(pose == 'up')
    up = lean if art else 0          # on the face the helmet stays clear of the date
    red, cloth = 'it_cloth_red', 'it_wool'
    hip = (x + 12.5, f - 14.5 - up)
    # the far leg, its foot on the far pedal
    T.put(thick(hip, (x + 18, f - 11), 1.5, 1.3) | thick((x + 18, f - 11), (x + 17, f - 6), 1.2, 1.0), cloth, 3.4)
    T.put(box(x + 16, f - 5, x + 19, f - 5), 'it_cloth_white', 4.0)
    bicycle(T, x, f)
    knee, ankle = {'down': ((x + 15, f - 8), (x + 14.6, f - 2)), 'half': ((x + 17, f - 9.6), (x + 14.6, f - 4)), 'up': ((x + 17.4, f - 10.4), (x + 15.4, f - 5))}[pose]
    leg = thick(hip, knee, 2.0, 1.5) | thick(knee, ankle, 1.5, 1.1)
    T.put(leg, cloth, 5.8)
    T.lift(leg & ~shifted(leg, 1, 0), -1.4)
    ax, ay = int(round(ankle[0])), int(round(ankle[1]))
    T.put(box(ax - 1, ay + 1, ax + 3, ay + 1) | box(ax - 1, ay + 1, ax + 1, ay + 1), 'it_cloth_white', 7.4)
    T.put(box(ax - 1, ay + 2, ax + 3, ay + 2), 'it_cloth_white', 5.0)
    # body, head, arm
    b = f - (24 if art else 23) - up
    on = poly([(x + 9, f - 13 - up), (x + 9.4 + lean, b + 3), (x + 12 + lean, b + .6), (x + 17 + lean, b + .6), (x + 18.6 + lean, b + 3.4), (x + 16.6, f - 13 - up)])
    T.put(on, red, 5.2)
    T.lift(on & ~shifted(on, 1, 0), -1.4)
    T.put(on & ~shifted(on, -1, 0), red, 5.8)
    T.put(on & ~shifted(on, 0, -1) & (YY > b + 6), red, 3.2)
    T.put(box(x + 13 + lean, b, x + 17 + lean, b), 'it_paint_cream', 6.4)
    rows = [list(r) for r in HEAD]
    if eye == 'look':
        rows[6][7], rows[7][7] = 's', 'e'
    elif eye == 'shut':
        rows[6][7] = 's'; rows[7][7] = rows[7][6] = 'b'
    T.sprite([''.join(r) for r in rows], x + 9 + lean, b + (eye == 'shut'), INK)
    sh, el, ha = (x + 14 + lean, b + 3.6), (x + 16.4 + lean, b + 8), (x + 20, f - 15.6)
    arm = thick(sh, el, 1.6, 1.4) | thick(el, ha, 1.3, 1.1)
    T.put(arm, red, 6.4)
    T.lift(arm & ~shifted(arm, 0, -1), -1.6)
    T.put(box(x + 20, f - 17, x + 21, f - 15), 'it_skin', 6.0)
# ---- the tale by pose
# the cyclist: foot down, half way, up on the pedal; eye on, look (down at the sheep), shut
R_AT = {0: ('down', 'on'), 10: ('half', 'on'), 11: ('up', 'on'), 13: ('up', 'look'), 14: ('half', 'look'), 15: ('down', 'look'), 17: ('half', 'on'), 18: ('up', 'on'), 20: ('half', 'on'), 21: ('down', 'on'), 23: ('down', 'shut'), 27: ('down', 'on')}
# the flock: size, pixels to the metre where it crosses, column at frame 0, its own shade of cream, when it sets off, when it is back, when it has turned round again
FLOCK = [('S', 5.0, 24, 0.0, 1, 27, 27), ('S', 5.3, 34, -.3, 0, 28, 28), ('S', 5.0, 43, .2, 1.5, 28.5, 31), ('S', 5.2, 55, 0.0, 2, 25, 25),
         ('M', 7.4, 27, .2, 0, 30, 30), ('M', 7.7, 45, -.2, 0, 27.5, 28), ('M', 7.3, 56, .1, .5, 27, 27), ('L', 10.0, 54, .2, .5, 28, 28)]
PACE = 4.6, 5.4          # columns a pose, going and coming back
# the one that stops: columns left of home, how it stands
LONE = (37, 10.6)
L_AT = {0: (0, 'walk'), 1: (2, 'stand'), 6: (2, 'look'), 14: (2, 'call'), 16: (2, 'look'), 17: (4, 'walk'), 18: (7, 'walk'), 19: (10, 'stand'), 22: (8, 'back'), 24: (5, 'back'), 26: (2, 'back'), 28: (0, 'back'), 30: (0, 'stand')}


def flock(T, art, p):
    P = PLAN[art]
    row = lambda s: int(round(P['far'] + P['eye'] * s))
    for i, (size, s, x, v, off, home, turn) in enumerate(FLOCK):
        d = max(0.0, (p - off) * PACE[0]) if p < 15 else max(0.0, (home - p) * PACE[1])
        if x + len(SHEEP[size][-1]) - d < 18:          # behind the hedge
            continue
        moving = d > 0 or p == 0
        sheep(T, size, int(round(x - d)), row(s), p > 15 and p < turn, i + p if moving else None, v)
    left, how = at_pose(L_AT, p)
    rows = {'look': LOOK, 'call': CALL}.get(how)
    sheep(T, 'L', LONE[0] - left, row(LONE[1]), how == 'back', p if how == 'walk' or (how == 'back' and p < 28) else None, 0.0, rows)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    sky(T, art)
    hills(T, art)
    for i, (x, base, half, dome, wide, lean) in enumerate(P['pines']):
        pine(T, i, x, base, half, dome, wide, lean, P['far'] + 3)
    ground(T, art)
    hedge(T, art, False)
    flock(T, art, p)
    hedge(T, art, True)
    rider(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the old road')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('it_goldsky', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
