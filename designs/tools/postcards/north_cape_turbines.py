"""north-cape-turbines: the point of North Cape late in the day, from the Prince Edward Island series on a 64x64 LED panel.

The picture. A low cape of red sandstone with a green top comes in from the right and narrows to a tip. A small white eight-sided lighthouse with a red lantern stands near its edge, and two wind turbines of no real model rise
far above it, the farther one smaller and paler. From the tip the rock goes on as one low reef of wet, duller rock in broken shelves toward us, with seaweed along its waterline and two shallow pools, where three harbour seals lie, silver and dark grey; one more looks out of the water of the cove. Off the tip two
tides meet: blue water beyond, greener water on our side, and between them a wandering seam of foam.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Each rotor makes a third of a turn, at its own phase, so that it ends as it began. The seam snakes a little and back, and wavelets leap one after
another along it. The dark seal at the reef's end leans, slips into the water, shows its head in the foam, looks the other way and hauls out again in the same place. Two gusts run over the grass.

The face. The horizon lies seven rows lower and the land falls away to the right, so that both turbines stand below the clock: nothing at x 10-54 above row 28 changes.

The turbines. Three blades 120 degrees apart, laid by coverage at a sixth of a pixel and then cut to whole pixels. `turned` hurries each rotor past the poses where a blade stands in line with the tower, so that none is an
upright Y, star or cross; a smaller rotor steps further. The middle one, of about 6 px, keeps to the slants in CLEAR.

Ramps `pe_*` and Tones, sky, cloud, cliff, turf, poly, uncross and along are the opener's (red_cliffs_cavendish.py). New here: the pe_cape_* ramps, rotor, turned, hurried and turbine, LIGHT, Seam, tides and foam, reef, SEAL."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'north-cape-turbines'
FRAMES, SPEED = 48, 200
META = {"title": "North Cape", "category": "nature",
        "description": "Wind turbines turn over a small white lighthouse at North Cape, Prince Edward Island, where two tides meet in a line of foam and harbour seals bask on the long red reef. "
                       "#pei #seals #pixelart"}
TEXT = ('#08342C', '#5C120E')         # the series' dark pair, for pale skies

# The series' ramps (the opener's), shadow .. full light, 11 steps (0-10), and this design's own pe_cape_* ones.
pk.register_ramps({
    'pe_day': pk.make_ramp(['#4690DA', '#70AEE8', '#9CCAF0', '#C8E0F4', '#EEE8E6', '#FFF0D4']),
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # the greener of the two tides, over red sand: deep sea green (0-2), green (3-4), jade (5-6), pale jade (7-8), shine (9-10)
    'pe_cape_green': pk.make_ramp(['#0A4A5E', '#12706E', '#2C9A86', '#62C2A0', '#A8E2BE', '#F4FAE4']),
    # white steel in late sun: blue shade (0-2), lilac (3-5), pearl (6-7), cream white (8-10)
    'pe_cape_steel': pk.make_ramp(['#4A68AC', '#7A94CC', '#AEBEE2', '#DCE0EE', '#FFF4E2', '#FFFFF8']),
    # a harbour seal's grey coat: ink (0-1), slate (2-4), silver (5-7), wet shine (8-10)
    'pe_cape_silver': pk.make_ramp(['#161832', '#343C5E', '#64708E', '#9CAAC0', '#D6DEE6', '#FFFFF4']),
    # wet seaweed: ink brown (0-2), brown olive (3-5), olive (6-8), straw (9-10)
    'pe_cape_weed': pk.make_ramp(['#1C1826', '#34301E', '#545020', '#7C7A30', '#AEAE58', '#E2DE9C']),
})
FINE = ('pe_day',)                     # ramps laid in quarter steps; the others in half steps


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='pe_cloud', sun=1, seed=3):
    """A cream cloud low over the sea. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


# ---- red rock

# the beds of the sandstone from the turf down: (share of the height where the bed starts, steps lighter or darker, how far it stands out in pixels)
BEDS = [(0.00, -0.4, 0), (0.07, 0.6, 1), (0.13, -1.6, -1), (0.17, 0.5, 1), (0.26, -0.9, 0), (0.29, 0.3, 0), (0.37, -2.0, -1), (0.41, 0.9, 2), (0.51, -0.7, 1), (0.55, 0.2, 1), (0.61, -1.8, -1), (0.65, 0.6, 1), (0.74, -0.5, 0),
        (0.80, 0.1, 0), (0.86, -2.6, -2)]


def cliff(T, faces, right=None, cuts=(), light=0.0, ramp='pe_cliff', beds=BEDS, seed=1, lip=1.4):
    """Low broken sandstone in level beds. faces: hand-laid upright faces from left to right, (first column, row of the edge there, row of the foot there, step: 6 to 7.5 toward the sun, 2.5 to 4 turned away), the last
    entry closing the wall; the edge and foot run straight between them, so the beds draw together with distance. Each face jogs by a pixel from bed to bed and carries the beds a little higher or lower than its
    neighbour. cuts: short upright breaks (column, share from, share to). right=(left end, right end) True where the wall ends in the open: the beds then step in and out. The last bed is the undercut foot."""
    xs = np.array([f[0] for f in faces], float)
    top, foot = np.interp(XX, xs, [f[1] for f in faces]), np.interp(XX, xs, [f[2] for f in faces])
    v = (YY - top + 0.5) / np.maximum(foot - top + 1, 1)
    v = v + 0.020 * (vn(XX, 0 * XX, 9.0, seed) - 0.5) * 2
    starts = np.array([b[0] for b in beds])
    ends = right or (False, False)

    def bed_of(v):
        return np.clip(np.searchsorted(starts, v, side='right') - 1, 0, len(beds) - 1)
    b = bed_of(v)
    jog = np.array([[(-1, 0, 0, 1)[int(4 * _hash(float(i), float(j), seed))] for i in range(len(faces))] for j in range(len(beds))])
    face = np.zeros((N, N), int)
    for i in range(1, len(faces) - 1):
        face[XX >= xs[i] + jog[b, i]] = i
    tilt = np.array([0.05 * (_hash(float(i), 3.0, seed) - 0.5) for i in range(len(faces))])
    v = v + tilt[face]
    b = bed_of(v)
    out = np.array([q[2] for q in beds])[b]
    lo = xs[0] - (out + jog[b, 0] * 0.5 if ends[0] else 0)
    hi = xs[-1] + (out + jog[b, -1] * 0.5 if ends[1] else 0)
    on = (XX >= np.round(lo)) & (XX <= np.round(hi)) & (YY >= np.round(top)) & (YY <= np.round(foot))
    tone = np.array([f[3] for f in faces])[face]
    lift = np.array([q[1] for q in beds])[b]
    s = tone + lift * np.where(tone > 4.5, 1.0, 0.6)
    above = np.vstack([b[:1], b[:-1]])
    s = s + lip * ((b != above) & (out > 0) & (tone > 4) & (vn(XX, YY, 3.0, seed + 5) > 0.22))          # the sun along a bed's upper edge, broken
    s = s + 1.5 * (vn(XX / 13.0 + 3.7 * b, 1.7 * b, 1.0, seed + 8) - 0.5)                                   # each bed changes tone slowly along its length
    T.put(on, ramp, whole(np.clip(s, 0.6, 8.6) + light, 1))
    for x, a, z in cuts:
        for y in range(N):
            if 0 <= x < N and on[y, x] and a <= v[y, x] <= z:
                T.dot(x, y, ramp, max(0.8, T.step[y, x] - 2.6))
                if x + 1 < N and on[y, x + 1] and tone[y, x + 1] > 4:
                    T.dot(x + 1, y, ramp, min(8.6, T.step[y, x + 1] + 0.8))
    return on


def turf(T, edge, back, light=0.0, ramp='pe_grass', deep='pe_field', seed=4, hang=2.4, blow=None):
    """Grass that runs to a cliff's edge and hangs over it. edge, back: (column, row) points of the near edge and of the skyline or far side. Mint in the sun, deep green in the hollows; a bright broken rim along the edge;
    under it uneven tongues up to `hang` px long. blow: an array of steps the wind adds."""
    c = np.arange(N, dtype=float)
    e = np.interp(c, *zip(*edge), left=99, right=99)
    b = np.interp(c, *zip(*back), left=99, right=99)
    e, b = np.floor(e + 0.5), np.floor(b + 0.5)
    e = np.where((c < edge[0][0] - 0.5) | (c > edge[-1][0] + 0.5), 99, e)
    on = (YY >= b) & (YY < e) & (e < 90)
    u = (YY - b) / np.maximum(e - b, 1)
    n = vn(XX + 1.5 * YY, YY * 2.0, 5.0, seed)
    s = 4.8 + 1.2 * u + 2.4 * (n - 0.5) + light + (blow if blow is not None else 0)
    T.put(on, ramp, whole(s, 1))
    T.put(on & (n < 0.30) & (u < 0.85), deep, whole(4.6 + light + 1.5 * n, 1))
    T.put((YY == e - 1) & on, ramp, whole(7.6 + light + (blow if blow is not None else 0) - 1.4 * (vn(XX, 0 * XX, 1.7, seed + 1) < 0.4), 1))
    for x in range(N):
        if e[x] < 90:
            long = int(round(hang * float(vn(x, 0, 1.9, seed + 2)) ** 1.5 + 0.55))
            for j in range(long):
                T.dot(x, e[x] + j, deep if j == long - 1 and j else ramp, (3.6 if j == long - 1 and j else 4.6) + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# the beds of the low cape, few and thick enough to stay whole on a face of 2 to 8 rows
CAPE_BEDS = [(0.00, -0.6, 0), (0.16, 0.7, 0), (0.40, -1.8, 0), (0.52, 0.4, 1), (0.80, -2.8, -1)]


# ---- the turbines

SUB = (np.arange(6) + 0.5) / 6 - 0.5


def rotor(hx, hy, r, deg, view=(0.86, 0.26), fat=0.06):
    """The share of each pixel that three blades 120 degrees apart cover, one blade `deg` clockwise from straight up. view: how far the rotor is narrowed because it is turned a little from us, and how far its right side
    drops, so that no pose is an upright star."""
    cover = np.zeros((N, N))
    narrow, drop = view
    for oy in SUB:
        for ox in SUB:
            u = (XX + ox - hx) / narrow
            v = (hy - YY - oy) + drop * u
            hit = np.zeros((N, N), bool)
            for b in range(3):
                a = math.radians(deg + 120 * b)
                far = (u * math.sin(a) + v * math.cos(a)) / r
                off = u * math.cos(a) - v * math.sin(a)
                wide = np.maximum(0.54 if r > 4.5 else 0.44, fat * r * np.interp(far, [0, 0.10, 0.28, 1.0], [0.7, 0.85, 1.1, 0.5]))
                hit |= (far >= 0) & (far <= 1) & (np.abs(off) <= wide)
            cover += hit
    return cover / len(SUB) ** 2


def turbine(T, x, foot, high, r, deg, tone, near=False, view=(0.86, 0.26)):
    """One turbine: a slim tower, lit on its right, a small nacelle and the rotor in front of it. tone: the blades' step of pe_cape_steel; the far ones stand paler in the haze."""
    s, hub = 'pe_cape_steel', foot - high
    if near:
        for y in range(hub, foot + 1):
            wide = 1 + (y > hub + 0.22 * high) + (y > hub + 0.66 * high)
            for i in range(wide):
                T.dot(x + (wide == 1) - (wide == 3) + i, y, s, tone - (4.8 if i == 0 and wide > 1 else 1.2))
        for i, q in ((1, 2.0), (2, 4.6)):
            T.dot(x + i, hub, s, tone - q)
    else:
        for y in range(hub, foot + 1):
            T.dot(x, y, s, tone - 2.2)
    c = rotor(x, hub, r, deg, view)
    T.put(c > (0.45 if r > 11 else 0.36), s, tone)
    if near:
        T.put((c > 0.45) & (c < 0.6) & (r > 11), s, tone - 1.8)
        for i, j, q in ((0, 0, 9.6), (1, 0, 6.6)):
            T.dot(x + i, hub + j, s, q)
    else:
        T.dot(x, hub, s, tone + 0.6)


def turned(deg, p, r):
    """The angle of a rotor at pose p, from `deg` at pose 0 through a third of a turn, when it looks the same again. It quickens as a blade passes straight up or straight down and idles between, so that no pose ever stands
    upright as a Y or a star: `skip` degrees either side are left out, more for a smaller radius r."""
    skip = float(np.interp(r, [7, 12], [16, 13]))          # a smaller rotor needs a wider step
    way = np.linspace(0, 120, 4801)
    def off(a):                                                           # degrees from the middle of the nearest pose to avoid: a blade up (with its level arm after it), or a blade down (with even arms before it)
        up, down = (a - 3 + 60) % 120 - 60, (a - 60 + 4 + 60) % 120 - 60
        return np.where(np.abs(up) < np.abs(down), up, down)
    near = np.abs(off(deg + way))
    pace = 1.0 / (1.0 + 3.0 * np.exp(-(near / 11.0) ** 2))
    t = np.concatenate([[0], np.cumsum((pace[1:] + pace[:-1]) / 2)])
    a = deg + float(np.interp(p / BEATS * t[-1], t, way))
    d = float(off(a))
    return a + (math.copysign(skip, d) - d if abs(d) < skip else 0.0)


# the slants, in degrees clockwise from straight up, at which a rotor of about 6 px reads as three blades; between them it stands as a cross (a blade up, the others near level) or a Y
CLEAR = [(26, 40), (70, 98)]


def hurried(deg, p):
    """The angle of the middle turbine's small rotor at pose p: it turns evenly through the CLEAR slants and passes the others between two poses, a third of a turn in all."""
    long = np.cumsum([0] + [b - a for a, b in CLEAR])
    i = next(i for i, (a, b) in enumerate(CLEAR) if a <= deg <= b)
    t = (long[i] + deg - CLEAR[i][0] + p / BEATS * long[-1]) % long[-1]
    i = int(np.searchsorted(long, t, side='right')) - 1
    return CLEAR[i][0] + t - long[i]


# ---- the lighthouse

# s its shaded side, m the front, w the sunny side, k a window, r red paint, R red in shade, o red in sun, g dark glass, y the sun in the glass
LIGHT = ['..Rr...', '.Rrro..', '.gyyg..', '.gyyg..', 'RRrrro.', '.smmw..', '.smmw..', '.smkw..', '.smmww.', 'ssmmww.', 'ssmmww.', 'ssmmwww', 'sskmwww', 'ssmmwww']
LIGHT_INK = dict(s=('pe_cape_steel', 2.8), m=('pe_cape_steel', 6.4), w=('pe_cape_steel', 9.0), k=('pe_mussel', 2.4), r=('pe_berry', 4.6), R=('pe_berry', 2.6), o=('pe_berry', 6.0), g=('pe_mussel', 3.0), y=('pe_butter', 7.6))


# ---- the two tides

class Seam:
    """The line where two tides meet. line: its hand-laid course from the tip of the point outward as (column, row, half width); swing: how far it sways, in pixels, a slow snake that runs along it once a loop. For every pixel:
    `at`, the way along it in pixels, `off`, the distance from its middle, `wide`, its half width there, and `blue`, whether the pixel lies on the bluer tide's side."""

    def __init__(self, line, close, swing, p):
        pts = along([q[:2] for q in line], 24)
        w = np.interp(np.linspace(0, len(line) - 1, len(pts)), range(len(line)), [q[2] for q in line])
        s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
        gx, gy = np.gradient(pts[:, 0]), np.gradient(pts[:, 1])
        g = np.maximum(np.hypot(gx, gy), 1e-6)
        sway = swing * ease(s / 14.0) * np.sin(2 * math.pi * (s / 34.0 - p / BEATS))
        pts = pts + np.stack([-gy / g, gx / g], 1) * sway[:, None]
        d = np.stack([np.hypot(XX - x, (YY - y) * 1.35) for x, y in pts])
        i = d.argmin(0)
        self.pts, self.s = pts, s
        self.at, self.off, self.wide = s[i], d.min(0), w[i]
        self.blue = poly(list(map(tuple, pts)) + list(close))

    def spot(self, s):
        return tuple(np.array([np.interp(s, self.s, self.pts[:, 0]), np.interp(s, self.s, self.pts[:, 1])]))


def tides(T, H, seam, p, seed=2):
    """Two waters of unlike tone either side of the seam, each with its own low swell: the bluer tide from the left, the greener from the right."""
    q = np.maximum(YY - H, 0)
    sea = YY >= H
    for name, on, stops, lean, way, sd in (('pe_sea', seam.blue, [(0, 5.4), (3, 4.4), (10, 3.2), (22, 2.2), (40, 2.2)], 0.10, 1, seed), ('pe_cape_green', ~seam.blue, [(0, 5.4), (6, 5.6), (16, 4.8), (28, 4.0), (40, 3.6)], -0.13, -1, seed + 7)):
        deep = 5.4 * np.log((q + lean * (XX - 32) * (q / 30.0)).clip(0) / 3.0 + 1)
        wander = 1.6 * np.clip(0.25 + q / 12, 0, 1) * (vn(XX / 8.0, YY / 2.4, 1.0, sd) - 0.5)
        roll = np.sin(2 * math.pi * (0.62 * deep + wander - way * p / BEATS))
        n = vn(XX / 5.0, YY / 1.3, 1.0, sd + 3)
        s = np.interp(q, *zip(*stops)) + np.where((roll > 0.5) & (n > 0.34), 1.0, np.where(roll < -0.62, -0.7, 0))
        T.put(sea & on, name, whole(s, 2))


# a steep little wavelet in the seam as it leaps and falls: W white, w white in shade, f foam, d the dark water under its crest, a green light through it
WAVELET = [['..ww..', '.wWWw.'], ['..Ww...', '.wWWa..', 'wWWfad.'], ['..W....', '.WWw...', '.wWWa..', 'wWWfad.', 'wWffadd'], ['.W..w..', 'WWw....', '.WWfa..', 'wWWfad.', 'wWfWadd'], ['..w....', '.WWw...', 'wWWfa..', 'wWfWad.'], ['.wWw..', 'wWfWw.'],
           ['.wfw..']]
WAVE_INK = dict(W=('pe_white', 9.6), w=('pe_white', 7.0), f=('pe_white', 8.2), d=('pe_sea', 1.4), a=('pe_cape_green', 6.4))


def foam(T, seam, p, leaps, sea, seed=11):
    """The seam itself: a broken rope of foam, dark water drawn along its bluer edge and paler water along the greener one, and a few wavelets that leap one after another along it."""
    s = seam.at + 1.3 * math.sin(2 * math.pi * p / BEATS)
    n, m = vn(s, 0 * s, 3.2, seed), vn(s, seam.off * 1.6 + 9 * seam.blue, 2.1, seed + 1)
    wide = seam.wide * (0.62 + 0.75 * n)
    T.put(sea & seam.blue & (seam.off > wide) & (seam.off < wide + 1.3), 'pe_sea', 1.6)
    T.put(sea & ~seam.blue & (seam.off < wide + 1.2) & (m < 0.62), 'pe_cape_green', 6.4)
    thread = vn(s, 0 * s, 2.4, seed + 5)                                  # a thin torn thread of foam beside it on the greener side
    T.put(sea & ~seam.blue & (np.abs(seam.off - wide - 3.6) < 0.6) & (thread > 0.56), 'pe_white', 6.2)
    body = sea & (seam.off <= np.maximum(wide, 0.55)) & (m > 0.24)
    T.put(body, 'pe_white', whole(7.4 + 2.2 * (m > 0.5) - 1.6 * (seam.blue & (seam.off > 0.6 * wide)), 1))
    for at, first in leaps:
        i = p - first
        if 0 <= i < len(WAVELET):
            x, y = seam.spot(at)
            T.sprite(WAVELET[i], int(round(x)) - 3, int(round(y)), WAVE_INK)


# ---- the reef

def held(pts, x):
    """Stepped line through hand-laid (column, row) points: each row holds until the next point, as rock breaks."""
    xs, ys = [q[0] for q in pts], np.array([q[1] for q in pts])
    return ys[np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 1)]


def reef(T, R, calm=(), seed=3):
    """The low reef of wet red rock, hand-laid in stepped points. R: back, its ragged upper edge; foot, its waterline; last, its last column; inlets, the pixels (row, first and last column) of narrow tongues of water cut in
    from the front; step, the broken ledge that slants across it from the upper shelf to the lower, as (column, its last row, rows high); beds, long soft patches of tone along the layers (column, row, half length, half
    height, steps); end, the broken ledge down to its seaward step
    (row, first and last column); glow, the sunlit patch round the silver seal; pools, (row, first and last column) of shallow water left on top. calm: boxes round the seals that no patch enters."""
    s, a, z = 'pe_cliff', held(R['back'], XX), held(R['foot'], XX)
    on = (XX >= R['back'][0][0]) & (XX <= R['last']) & (YY >= a) & (YY <= z)
    for y, x0, x1 in R['inlets']:
        on[y, x0:x1 + 1] = False
    above = np.vstack([np.zeros((1, N), bool), on[:-1]])
    edge = held([q[:2] for q in R['step']], XX)
    high = held([(q[0], q[2]) for q in R['step']], XX)
    ledge = on & (XX >= R['step'][0][0]) & (XX <= R['step_last']) & (YY <= edge) & (YY > edge - high)
    lower = (XX > R['step_last']) | ((XX >= R['step'][0][0]) & (YY > edge))
    free = np.ones((N, N), bool)
    for x0, y0, x1, y1 in calm:
        free[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = False
    tone = np.where(lower, 4.0, 4.5)
    x, y, rx, ry = R['glow']
    tone = np.where((((XX - x + 0.45 * (YY - y)) / rx) ** 2 + ((YY - y) / ry) ** 2 < 1.2) & ~lower, 5.0, tone)
    for y, x0, _ in R['end']:                                                               # the seaward end lies a step lower
        tone = np.where((YY == y) & (XX < x0), 4.0, tone)
    for x, y, rx, ry, q in R['beds']:
        tone = np.where((((XX - x) / rx) ** 2 + ((YY - y - 0.08 * (XX - x)) / ry) ** 2 < 1) & free, tone + q, tone)
    bed = np.round(YY - 0.10 * (XX - 20) + 0.8 * vn(XX, 0 * XX, 9.0, seed + 9))                # the rock's own thin layers, long broken lines a step darker with a lit one under some
    run = vn(XX, bed * 7.0, 5.0, seed + 10)
    tone = np.where((bed % 3 == 0) & (run > np.where(XX < 24, 0.24, 0.42)), tone - 1.0, tone)
    tone = np.where((bed % 3 == 1) & (run > np.where(XX < 24, 0.40, 0.60)), tone + 0.7, tone)
    T.put(on, s, tone)
    for y, x0, x1 in R['end']:
        T.put(on & (YY == y) & (XX >= x0) & (XX <= x1), s, 2.2)
    T.put(on & ~above, s, np.where(vn(XX, 0 * XX, 2.2, seed) > 0.30, 6.0, 4.5))               # the sun along the upper rim, broken
    T.put(ledge, s, np.where(YY == edge, 1.4, 2.2))
    tall = 1 + (vn(XX, 0 * XX, 3.0, seed + 1) > 0.4)                                         # the side over the water, 2 or 3 rows with the wet one
    side = np.zeros((N, N), bool)
    for k in (1, 2, 3):
        gone = np.zeros((N, N), bool)
        gone[:-k] = on[:-k] & ~on[k:]
        side |= gone & (k <= tall) & above
    T.put(side, s, 2.2)
    wet = np.zeros((N, N), bool)
    wet[:-1] = on[:-1] & ~on[1:]
    T.put(wet & above, s, 1.2)
    weed = vn(XX, 0 * XX, 2.3, seed + 6)                                                     # seaweed hanging in ragged strips at the waterline
    T.put(wet & above & (weed > 0.46), 'pe_cape_weed', 2.0)
    up = np.vstack([wet[1:], np.zeros((1, N), bool)])
    T.put(up & side & (weed > 0.60), 'pe_cape_weed', 4.4)
    for y, x0, x1 in R['pools']:
        T.put((YY == y) & (XX >= x0) & (XX <= x1), 'pe_sea', np.where(XX == x1, 6.4, 5.0))
    return on


def lap(T, rock, p, seed=5):
    """The foam at the foot of the reef: one row of white water, broken here and there, that brightens and dims softly."""
    low = np.zeros((N, N), bool)
    low[1:] = rock[:-1] & ~rock[1:]
    low &= np.isin(T.name, [T.index('pe_sea'), T.index('pe_cape_green')])
    a = np.sin(2 * math.pi * (p / BEATS + vn(XX, 0 * XX, 9.0, seed) * 2))
    T.put(low & (vn(XX, 0 * XX, 2.6, seed + 2) > 0.34), 'pe_white', whole(7.0 + 1.2 * a, 1))


# ---- the harbour seals

# facing left: l the lit back, g the coat, b the pale belly, n the nose, e the eye
SEAL = {
    'banana': ['.lll......', 'ngell...ll', '.ggggl.lg.', '.bggggggg.', '..bbbbbb..'],
    'up': ['..lll.....', '.ngell...l', '..ggggllg.', '..bgggggg.', '...bbbbb..'],
    'rest': ['.lll......', 'ngelll...l', '.ggggggllg', '.bbbbbbgg.'],
    'lean': ['......lll.', '....llgggl', '.lllgggg..', 'ngegggb...', '.bbbb.....'],
    'slide': ['.......l.l', '.....llgl.', '...llggg..', '.llgggb...', 'ngeggb....', '.bbb......'],
    'dive': ['.....l.l', '....lgl.', '..llgg..', '.lggb...'],
    'head': ['.lll.', 'ngegl', '.bggg'],
    'haul': ['.lll...', 'ngegl..', '.bgggl.', '..bgggl', '...bggg'],
}


def coat(l, g, b):
    s = 'pe_cape_silver'
    return dict(l=(s, l), g=(s, g), b=(s, b), n=(s, 0.0), e=(s, 0.0))


COATS = {'silver': coat(8.2, 6.8, 9.4), 'dark': coat(5.0, 2.8, 7.4)}


def seal(T, x, foot, pose='banana', look='silver', flip=False):
    """A harbour seal 8 to 10 px long on the rock: a soft shadow on the stone under it, then one of the SEAL poses in one of the COATS."""
    rows = SEAL[pose]
    low = rows[-1][::-1] if flip else rows[-1]
    for i, ch in enumerate(low):
        if ch != '.' and 0 <= foot + 1 < N and 0 <= x + i < N and T.name[foot + 1, x + i] == T.index('pe_cliff'):
            T.dot(x + i, foot + 1, 'pe_cliff', 3.4)
    T.sprite(rows, x, foot, COATS[look], flip=flip)


def ring(T, x, y, w, name='pe_white', step=7.4):
    """The water round a seal's head: a near arc and two ends, open behind."""
    for i in range(w):
        if i % 4 != 3:
            T.dot(x + i, y + 1, name, step)
    T.dot(x - 1, y, name, step - 1)
    T.dot(x + w, y, name, step - 1)


# ---- the picture

PLAN = {
    True: dict(
        H=26, sky=[(0, 0.0), (9, 0.75), (18, 2.0), (25, 4.75)],
        clouds=[([(4, 17, 6), (12, 19, 4), (-1, 13, 5), (18, 21, 2)], 22), ([(29.5, 6.6, 2.4), (21.5, 6.8, 2.2), (25.5, 5.6, 3.2)], 7)],
        seam=[(22, 44.4, 0.7), (17, 45.6, 0.8), (13, 48.6, 0.9), (14, 52, 1.0), (8, 53, 1.1), (3, 54.4, 1.2), (4, 58.4, 1.3), (-1, 60.6, 1.4), (-8, 60, 1.4)],
        close=[(-30, 58), (-30, -5), (70, -5), (70, 34), (33, 40)],
        land=[(20, 43.4, 44.4, 5.4), (24, 42.6, 45.5, 6.6), (30, 42, 47.6, 3.6), (33, 42, 48.4, 6.8), (42, 43, 49.4, 5.8), (46, 43.4, 49, 3.4), (49, 43.8, 49.6, 6.8), (58, 45, 51.4, 5.8), (64, 46, 53, 6.6)],
        back=[(20, 43), (24, 41), (28, 38), (34, 34), (42, 31), (53, 29.5), (64, 28.5)],
        light=(31, 40), near=(55, 43, 30, 12.6, 20.0), view=(0.86, 0.26),
        far=[(37, 33, 16, 6.8, 78.0, 7.6)],
        reef=dict(back=[(1, 59), (3, 57), (8, 55), (9, 51), (11, 49), (13, 48), (15, 49), (19, 47), (21, 49), (24, 48), (30, 50), (34, 49), (37, 51), (42, 52), (45, 53), (48, 52), (51, 54), (54, 57), (56, 59)],
                  foot=[(1, 59), (3, 60), (8, 62), (14, 61), (19, 62), (24, 61), (27, 64), (30, 67), (53, 63), (55, 62)], last=57, inlets=[(62, 21, 25), (61, 23, 27), (60, 25, 27)],
                  step=[(28, 63, 1), (31, 63, 2), (35, 62, 2), (38, 60, 2), (40, 58, 3), (42, 56, 2), (43, 55, 2)], step_last=44, glow=(32.5, 55, 9.0, 6.0),
                  beds=[(20, 49.6, 10, 1.3, 1.0), (7, 58.6, 6, 0.9, 1.0), (40, 61.6, 4, 1.3, 1.0), (41, 52.8, 5, 1.4, -1.0), (51, 54.4, 5, 1.3, 1.0)],
                  end=[(56, 8, 9), (57, 9, 9), (58, 9, 13), (59, 13, 14), (60, 14, 19)], pools=[(49, 25, 29), (54, 46, 49)]),
        seals=[(28, 57, 'banana', 'silver', False), (44, 61, 'rest', 'dark', True)],
        slider=(15, 56), sea=(2, 54), look=(58, 59)),
    False: dict(
        H=33, sky=[(0, 0.5), (4, 0.8), (16, 1.0), (24, 1.5), (32, 4.5)],
        clouds=[([(3, 27, 4), (9, 29, 3), (-1, 25, 4), (14, 30, 2)], 31)],
        seam=[(20, 46.4, 0.7), (15, 47.6, 0.8), (11, 50, 0.9), (11.5, 53.4, 1.0), (6, 54.4, 1.1), (2, 56, 1.2), (3, 59.6, 1.3), (-2, 61.6, 1.4), (-8, 61, 1.4)],
        close=[(-30, 59), (-30, -5), (70, -5), (70, 40), (31, 43)],
        land=[(18, 45.4, 46.4, 5.4), (22, 44.6, 47.5, 6.6), (28, 44, 49, 3.6), (31, 44, 49.6, 6.8), (40, 45, 50, 5.8), (44, 46, 51, 3.4), (47, 47, 52, 6.8), (56, 51, 56, 5.8), (64, 55, 60, 6.6)],
        back=[(18, 45), (22, 43), (26, 40.4), (32, 38), (40, 37.4), (52, 37.6), (64, 38.6)],
        light=(29, 42), near=(57, 51, 15, 8.2, 22.0), view=(0.86, 0.26),
        far=[(40, 44, 9, 6.2, 78.0, 7.6)],
        reef=dict(back=[(0, 60), (2, 58), (6, 56), (7, 52), (9, 50), (11, 49), (13, 50), (16, 49), (20, 50), (23, 49), (28, 51), (32, 50), (35, 52), (40, 53), (43, 52), (46, 53), (49, 55), (52, 58), (54, 60)],
                  foot=[(0, 60), (2, 61), (7, 62), (10, 63), (14, 62), (25, 65), (28, 67), (51, 63), (53, 62)], last=55, inlets=[(62, 19, 24), (61, 21, 25), (60, 24, 25)],
                  step=[(26, 64, 2), (30, 63, 1), (33, 62, 2), (36, 60, 2), (38, 58, 3), (40, 56, 2), (41, 55, 2)], step_last=42, glow=(30.5, 56, 9.0, 6.0),
                  beds=[(18, 50.6, 10, 1.3, 1.0), (5, 59.6, 6, 0.9, 1.0), (37.5, 61.6, 4, 1.3, 1.0), (39, 54, 5, 1.4, -1.0), (49, 55.4, 5, 1.3, 1.0)],
                  end=[(57, 6, 7), (58, 7, 7), (59, 7, 11), (60, 11, 12), (61, 12, 17)], pools=[(50, 23, 27), (54, 43, 46)]),
        seals=[(26, 58, 'banana', 'silver', False), (41, 61, 'rest', 'dark', True)],
        slider=(13, 57), sea=(1, 55), look=(56, 62)),
}
# the seal that slips off the reef and hauls out again in the same place, at each pose of the loop: (pose, turned to the right, columns and rows from where it lies); 'sea': its head shows in the foam instead
SLIDE = ([('banana', False, 0, 0)] * 4 + [('lean', False, 0, 0), ('lean', False, -2, 0), ('slide', False, -5, 1), ('dive', False, -11, -1)] + [None] * 2 + [('sea', False, 0, 0)] * 5 + [('sea', True, 0, 0)] * 5
         + [None] * 2 + [('haul', True, -9, 0), ('haul', True, -6, 0)] + [('up', True, -3, 0)] + [('up', True, 0, 0)] * 3 + [('up', False, 0, 0)] * 2 + [('banana', False, 0, 0)] * 2)
# small moves of the others: (the pose a seal lies in, pose of the loop) -> what it does then
MOVES = {('banana', p): 'up' for p in range(11, 19)}
LEAPS = [(10, 1), (19, 5), (29, 9), (39, 13), (24, 17), (14, 21), (34, 24)]


def gusts(p):
    """The steps two gusts add to the grass as they run over the cape from the left, softly, and are gone before the loop closes."""
    s = 0 * XX
    for first, top in ((2, 1.5), (14, 1.1)):
        u = (p - first) / 13.0
        if 0 < u < 1:
            s = s + top * np.exp(-((XX + 0.5 * YY - (6 + 92 * u)) / 6.0) ** 2)
    return s


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H = P['H']
    sky(T, P['sky'])
    for heads, base in P['clouds']:
        cloud(T, heads, base)
    seam = Seam(P['seam'], P['close'], 1.5, p)
    tides(T, H, seam, p)
    foam(T, seam, p, LEAPS, YY >= H)
    blow = gusts(p)
    cliff(T, P['land'], beds=CAPE_BEDS, right=(True, False), seed=2)
    turf(T, [(a, b) for a, b, _, _ in P['land']], P['back'], hang=1.6, blow=blow)
    for x, foot, high, r, deg, tone in P['far'][::-1]:
        turbine(T, x, foot, high, r, hurried(deg, p), tone)
    x, foot, high, r, deg = P['near']
    turbine(T, x, foot, high, r, turned(deg, p, r), 9.4, near=True, view=P['view'])
    T.sprite(LIGHT if art else LIGHT[:9] + LIGHT[10:12] + LIGHT[13:], P['light'][0] - 3, P['light'][1], LIGHT_INK)
    calm = [(x - 3, y - 7, x + 12, y + 3) for x, y in [q[:2] for q in P['seals']] + [P['slider']]]
    lap(T, reef(T, P['reef'], calm), p)
    for x, y, pose, look, flip in P['seals']:
        seal(T, x, y, MOVES.get((pose, p), pose), look, flip)
    if SLIDE[p]:
        pose, flip, i, j = SLIDE[p]
        x, y = P['slider']
        if pose == 'sea':
            x, y = P['sea']
            T.sprite(SEAL['head'], x, y + (p % 8 in (3, 4, 5)), COATS['dark'], flip=flip)
        elif pose in ('dive', 'haul') and i < -8:                         # half in the water
            T.sprite(SEAL[pose], x + i, y + j, COATS['dark'], flip=flip)
            ring(T, x + i - 1, y + j, 4)
        else:
            seal(T, x + i, y + j, pose, 'dark', flip)
    x, y = P['look']
    T.sprite(SEAL['head'], x, y, COATS['dark'], flip=14 <= p < 24)
    ring(T, x, y, 4)
    uncross(T)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tides')


if __name__ == '__main__':
    skies = {'late day': [(y, pk.shade('pe_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
