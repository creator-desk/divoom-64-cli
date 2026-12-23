"""hoover-dam-arch: Hoover Dam's curved wall falling into Black Canyon, the highway's arch bridge beyond, a red-tailed hawk on the updraft; Nevada, on a 64x64 LED panel.

The picture. We stand high on the Nevada rim, just behind the dam's end, on an early afternoon in December. The crest road sweeps away from our feet in a deep curve and back to the Arizona side. Outside the curve lies the lake, with
two intake towers and the pale band on the rock above the waterline; inside it the wall falls away, cream where the sun strikes and blue violet where the canyon's shade climbs it, to a powerhouse and a dark green river. Downstream
a slender twin-ribbed arch carries a level deck across the gap.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The hawk glides one circle down out of the sky, past the crest and in front of the wall to the edge of the shade, then circles up again on the warm air. It is
pale from below while it is over us and brown from above once it is under us. A woman points it out to a child; an older man watches too. Their heads tip back while it is high and bend when it is low, and her arm goes with them. Two
vehicles cross the far bridge as specks, and the outflow slides away.

How the loop closes. The hawk flies one closed line, two circles long, and never leaves the panel. Each vehicle comes out from the rock at one end of the bridge and goes behind the rock at the other. The gleams on the river each move up
to the next one's place.

The face. The same place seen from nearer the crest, with its horizon between rows 33 and 34 and the bridge's deck on row 30, so that clock and date have plain deep blue sky and nothing moves above row 29. The crest road runs down the
left and out at our feet, and the wall fills the curve down to the bottom edge. The hawk keeps to a smaller pair of circles in front of the wall, always below us and so always brown. The man is left out.

Facts, from written sources. Dam 221 m high, 379 m along the crest, 14 m wide on top, crest arch about 154 m in radius (505 ft); lake to the north and outside the curve, river to the south and inside it; four intake towers, of which
the two on the Arizona side are in view; bridge about 460 m downstream, main span 323 m, rise 84 m, deck about 270 m above the river, eight pairs of columns standing on two ribs.

The camera. `survey` lays the canyon, the dam and the water out in metres and sends a ray through every pixel from one point 62 m above the crest (45 m on the face). Columns are bearings, as in a photograph taken by turning on the spot: one
turn of about 126 degrees (118 on the face) holds lake, wall and bridge together, and upright things stay upright.

What is not to scale. The bridge is drawn a fifth larger than it would be from here (27 px for 323 m, not 22), square to us, and about 20 degrees nearer to the dam than its true bearing, so that it clears the near
rim and its columns stand three pixels apart. The canyon's walls are
invented to fit the known widths and heights. The hawk is a few metres away: 16 px for 1.2 m. It has five drawings and their mirrors, an eighth of a circle each. The visitors are 12 rows, about 4 m away. Of the dam's towers only the two for its elevators are shown, and none of its sculpture.

New here for the series: the ramps nv_damshade and nv_canyonshade; the helpers `survey`, `see`, `land`, `towers`, `crest`, `gap`, `bridge`, `lookout`, `visitors`, `hawk`, `current`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hoover-dam-arch'
FRAMES, SPEED = 48, 200
META = {"title": "The Great Dam", "category": "creative",
        "description": "Hoover Dam's great curved wall drops from its crest road into Black Canyon, half in sun and half in blue shade. A red-tailed hawk circles up on the warm air, and beyond it a slender concrete arch carries the highway across the gap. "
                       "#hooverdam #nevada #pixelart"}
# the series' light text pair, for the deep blue noon sky
TEXT_LIGHT = ('#FFF8EA', '#FFE09A')

pk.register_ramps({
    # ---- copied from the opener
    'nv_noon': pk.make_ramp(['#0E2458', '#173C82', '#2256A4', '#3D7CC0', '#7DB0D6', '#CFE2E4']),
    'nv_lake': pk.make_ramp(['#0C1E4A', '#14397A', '#225EA6', '#4E8EC4', '#94C0DA', '#E2EEEA']),
    'nv_river': pk.make_ramp(['#0E2230', '#1A3E40', '#325E50', '#5E866A', '#9CB48E', '#DEE2C6']),
    'nv_foam': pk.make_ramp(['#46648A', '#7C9CB4', '#B0C8D0', '#D6E2E0', '#F0F0E6', '#FFFDF4']),
    'nv_cream': pk.make_ramp(['#4C4A7E', '#7C78A0', '#B0A2AE', '#DCC4AA', '#F8E0B4', '#FFF6D8']),
    'nv_redshade': pk.make_ramp(['#1E1A44', '#38295E', '#583872', '#7E4C7C', '#AA6C86', '#D29A98']),
    'nv_canyon': pk.make_ramp(['#1A1830', '#322A42', '#544250', '#7E6460', '#AE907C', '#DCC4A4']),
    'nv_clay': pk.make_ramp(['#3A2E50', '#665064', '#967A74', '#C2A486', '#E4CCA2', '#FAEECC']),
    'nv_range': pk.make_ramp(['#1E2C64', '#30468A', '#4C68A8', '#7690BE', '#A6B8CE', '#DCE0DC']),
    'nv_sage': pk.make_ramp(['#263448', '#445660', '#6C7E74', '#98A68C', '#C4CAA8', '#ECEAD0']),
    'nv_bark': pk.make_ramp(['#1E182C', '#3C2C3A', '#64483E', '#92704E', '#C2A07A', '#EAD6B4']),
    'nv_concrete': pk.make_ramp(['#3A4260', '#667086', '#98A0A8', '#C6C4BC', '#E8DEC8', '#FCF6E4']),
    'nv_steel': pk.make_ramp(['#1A2440', '#38465E', '#627488', '#94A2AC', '#C8CCC8', '#F2EEDE']),
    'nv_asphalt': pk.make_ramp(['#161A30', '#2C3248', '#4A5062', '#72767E', '#A4A29E', '#D8D0C0']),
    'nv_copper': pk.make_ramp(['#341828', '#6A3030', '#A6543A', '#D4824E', '#F2B47C', '#FFE6BE']),
    'nv_paint_red': pk.make_ramp(['#361030', '#701A34', '#AE2C34', '#DE4C42', '#F68E70', '#FFD4B8']),
    'nv_paint_yellow': pk.make_ramp(['#4C2E3A', '#94602E', '#D89A2C', '#FAC848', '#FFE68E', '#FFF9D6']),
    'nv_hawk': pk.make_ramp(['#24162A', '#4E2C30', '#844A36', '#B67A50', '#DEB486', '#F8E8CA']),
    'nv_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nv_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nv_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- added here
    # the dam's concrete out of the sun: deep blue violet (0-2), slate violet (4), up to where the sunlit wall takes over
    'nv_damshade': pk.make_ramp(['#1E2350', '#343C74', '#525F9A', '#7C8AB8', '#A9B2CC', '#D6D8DC']),
    # the canyon's rock out of the sun: ink violet to plum
    'nv_canyonshade': pk.make_ramp(['#141436', '#232048', '#38305A', '#54466C', '#7A6680', '#A68E98']),
})
FINE = ('nv_noon', 'nv_lake', 'nv_river', 'nv_foam')   # quarter steps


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


# ---- the place, in metres. x runs east to Arizona, y north to the lake, z up from the crest road; the middle of the crest's circle is at (0, 0)

RADIUS, CREST = 154.0, 14.0             # the crest's arch and the width of its road
LAKE, RIVER = -58.0, -179.0             # the water on either side
SUN = (214.0, 23.5)                     # early afternoon in December: bearing and height in degrees
BEND = 0.30                             # how far the canyon leans east below the dam, metres a metre
# how far the canyon's wall stands from its middle at each height
SECTION = [(-180, 46), (-150, 62), (-110, 84), (-60, 112), (0, 143), (30, 160), (56, 180), (70, 225), (82, 320), (90, 460)]

# cam: where the eye stands; f: pixels a radian; left: the bearing of the left edge; level: the row of the horizon
VIEW = {True: dict(cam=(-160.0, 82.0, 62.0), f=29.0, left=45.5, level=23.5, sky=[(0, 1.2), (8, 2.6), (16, 4.6), (24, 6.8)],
                   deck=20, ends=(29, 63), look=(39, 58), path=(19.0, 28.0, 10.0, 17.0), shade=[(12, 53), (31, 42.5)]),
        False: dict(cam=(-155.0, 73.0, 45.0), f=31.0, left=45.5, level=33.5, sky=[(0, 1.1), (12, 2.1), (25, 3.6), (29, 4.8), (36, 6.8)],
                    deck=30, ends=(29, 63), look=(45, 60), path=(18.5, 47.0, 4.6, 3.6), shade=[(9, 65.6), (31, 51.6)])}
ARCH = 46.5                             # the bridge's middle column, in both versions


def ground(x, y):
    """The canyon's height at a place: two walls, buttressed and stepped, that open to the lake in the north and to the desert in the south."""
    far_ = np.clip((np.abs(y) - 60) / 220, 0, 1)
    n1, n2, n3 = vn(x, y, 58, 3) - 0.5, vn(x, y, 24, 5) - 0.5, vn(x, y, 9, 6) - 0.5
    rough = np.clip((np.hypot(np.abs(x) - 100, y - 51) - 70) / 160, 0.04, 1)          # quiet where the dam is keyed in
    x = x - BEND * np.clip(-60 - y, 0, 400)
    u = np.abs(x) + (14 * np.sin(y / 95.0) + 9 * np.sin(y / 41.0 + 1) + 40 * n1 + 24 * n2 * (1 - 0.4 * far_) + 9 * n3 * (1 - far_)) * rough
    u = np.where(y > 190, u - np.clip((y - 190) * 0.75, 0, 1400) * np.where(x > 0, 1, 0.5), u)
    h = np.interp(u, [w for _, w in SECTION], [z for z, _ in SECTION], left=-190)
    h = h + 7 * np.sin(h / 10.0 + 4 * n1) * np.clip(rough * 2 - 0.1, 0, 1)
    h = np.where(y > 150, np.minimum(h, 44 + 40 * n1), h)
    return np.where(y < -330, np.minimum(h, np.maximum(10 + 40 * n1 + 0.10 * (y + 330), -120)), h)


def dam(x, y):
    """The dam's height: a road on top, upright towards the lake, falling away and out in one smooth curve towards the river; and the powerhouse along its foot."""
    r, a = np.hypot(x, y), np.arctan2(x, y)
    d = np.clip(RADIUS - CREST - r, 0, None)
    z = np.where(r > RADIUS, -999.0, np.where(d <= 0, 0.0, -180 * np.clip(d / 112.0, 0, 1.6) ** 0.645))
    return np.where(np.abs(a) < 1.36, z, -999.0)


ROCK, DAM, POND, STREAM, POWER = range(5)


def height(x, y, cam):
    near = np.hypot(x - cam[0], y - cam[1])
    g = ground(x, y)
    g = np.where((x < -60) & (near < 130), np.minimum(g, np.maximum(cam[2] - 18 - 0.55 * near, -8)), g)       # the slope the lookout stands on
    pond = np.where((np.hypot(x, y) > RADIUS) & (y > 30), LAKE, -999.0)
    stream = np.where(y < 60, RIVER, -999.0)
    wing = np.where((x > 30) & (x < 52) & (y > -118) & (y < 26), -148.0, -999.0)
    hs = np.stack([g, dam(x, y), pond, stream, wing])
    return hs.max(0), hs.argmax(0)


def survey(art, fine=3):
    """What the one camera sees: it stands on the Nevada rim and turns, so that columns are bearings. For each sample of each pixel: the material, how squarely the sun strikes it, whether it is shaded, and where it is."""
    V = VIEW[art]
    cam = V['cam']
    s = (np.arange(N * fine) + 0.5) / fine
    X, Y = np.meshgrid(s, s)
    a = np.radians(V['left']) + X / V['f']
    rise, dx, dy = (V['level'] - Y) / V['f'], np.sin(a), np.cos(a)
    t, hit, mat = np.full(X.shape, 6.0), np.zeros(X.shape, bool), np.full(X.shape, -1)
    for _ in range(900):
        h, k = height(cam[0] + dx * t, cam[1] + dy * t, cam)
        z = cam[2] + rise * t
        new = ~hit & (z <= h) & (t < 5000)
        hit |= new
        mat[new] = k[new]
        t = np.where(hit, t, t + np.maximum(0.8, np.minimum(0.25 * (z - h), t * 0.02)))
        if (hit | (t >= 5000)).all():
            break
    x, y, z = cam[0] + dx * t, cam[1] + dy * t, cam[2] + rise * t
    e = 1.5
    gx = (height(x + e, y, cam)[0] - height(x - e, y, cam)[0]) / (2 * e)
    gy = (height(x, y + e, cam)[0] - height(x, y - e, cam)[0]) / (2 * e)
    b, up = np.radians(SUN)
    S = (np.sin(b) * np.cos(up), np.cos(b) * np.cos(up), np.sin(up))
    lit = np.clip((-gx * S[0] - gy * S[1] + S[2]) / np.sqrt(gx ** 2 + gy ** 2 + 1), 0, 1)
    dark, q = np.zeros(X.shape, bool), 3.0
    while q < 700:
        dark |= height(x + S[0] * q, y + S[1] * q, cam)[0] > z + S[2] * q + 1.0
        q *= 1.07
    cells = lambda v: v.reshape(N, fine, N, fine).swapaxes(1, 2).reshape(N, N, fine * fine)      # noqa: E731
    return {k: cells(v) for k, v in dict(mat=mat, lit=lit, dark=dark | (lit < 0.03), x=x, y=y, z=z, t=np.minimum(t, 5000)).items()}


def see(art, x, y, z):
    """The column and row where a place in metres stands, and the pixels a metre there."""
    V = VIEW[art]
    dx, dy = x - V['cam'][0], y - V['cam'][1]
    d = np.hypot(dx, dy)
    return (np.degrees(np.arctan2(dx, dy)) - V['left']) * np.pi / 180 * V['f'], V['level'] - V['f'] * (z - V['cam'][2]) / d, V['f'] / d


def middle(v, on):
    """The mean of a sample over the samples of `on` in each pixel."""
    return (v * on).sum(2) / np.maximum(on.sum(2), 1)


def land(T, art):
    V, s = VIEW[art], survey(art)
    m = s['mat']
    # each pixel takes the material most of its samples fall on
    count = np.stack([(m == k).sum(2) for k in range(5)] + [(m < 0).sum(2)])
    k = count.argmax(0)
    for _ in range(2):                                    # no lone pillars on the skyline
        air = k == 5
        k[(shifted(air, 1, 0) & shifted(air, -1, 0) | shifted(air, 0, 1) & shifted(air, 2, 0) & shifted(air, -2, 0)) & (YY < V['level'] + 4)] = 5
    own = m == np.where(k == 5, -1, k)[..., None]
    lit, dark = middle(s['lit'], own), middle(s['dark'].astype(float), own) > 0.5
    x, y, z, t = (middle(s[c], own) for c in 'xyzt')
    r, a = np.hypot(x, y), np.arctan2(x, y)
    # rock: warm brown in the sun, ink violet out of it, bluer with distance
    rock = k == ROCK
    grain = vn(x + 0.6 * y, z * 0.6, 26, 21) - 0.5
    ring = rock & (y > 120) & (z < -3 + 5 * grain)
    T.put(rock & ~dark, 'nv_canyon', whole(3.0 + 4.6 * lit + 1.6 * grain, 2))
    face = np.floor((x + 0.5 * y + 30 * vn(y, z, 40, 27)) / 26)
    T.put(rock & dark, 'nv_canyonshade', whole(2.5 + 2.2 * (_hash(face, np.floor(z / 45 + _hash(face, 0 * face, 28)), 29) - 0.5) + 1.2 * grain + 0.0016 * t, 2))
    # the pale band the lake has left on the rock above its waterline
    T.put(ring & ~dark, 'nv_clay', whole(5.0 + 1.6 * lit + 1.0 * grain, 2))
    T.put(ring & dark, 'nv_damshade', whole(4.4 + 1.2 * grain, 2))
    T.put(k == POND, 'nv_lake', whole(3.6 + 0.9 * (vn(XX / 5.0, YY * 1.7, 1.0, 22) - 0.5), 4))
    T.put(k == STREAM, 'nv_river', whole(np.where(dark, 2.0, 4.0) + 0.9 * (vn(XX / 4.0, YY * 1.4, 1.0, 23) - 0.5), 4))
    power = k == POWER
    T.put(power, 'nv_concrete', whole(np.where(dark, 4.2, 6.4), 2))
    T.put(power & (z < -152), 'nv_damshade', whole(np.where(np.mod(XX, 2) == 0, 4.6, 0.8), 2))        # its river front: tall windows between piers
    wall = (k == DAM) & (r < RADIUS - CREST - 0.5)
    k[np.isin(k, (DAM, POND)) & (XX > 38)] = ROCK
    k[(k == POWER) & (x < 0)] = ROCK
    T.put((k == ROCK) & ((T.step < 0) | ~rock), 'nv_canyonshade', 2.0)
    # the wall: brightest where it faces the sun squarely, dimmer where it curves away to either side; a few long stains; and the canyon's own shade climbing its foot
    run = vn(a * 9, z / 200.0, 1.0, 24) - 0.5
    stain = -1.0 * (run > 0.14) * (z < -10 - 60 * _hash(np.floor(a * 9), 0 * a, 25)) + 0.5 * (run < -0.22)
    face = np.clip(1.15 - 1.5 * np.abs(a - 0.62) ** 1.6, 0, 1)
    edge = curve(V['shade'], XX + 0.5)
    sun = wall & (YY + 0.5 < edge)
    T.put(sun, 'nv_concrete', whole(4.6 + 3.4 * face + stain, 2))
    T.put(wall & ~sun, 'nv_damshade', whole(4.9 - 0.13 * (YY - edge) + 0.6 * stain + 1.4 * (YY + 0.5 < edge + 1), 2))
    dark = np.where(wall, ~sun, dark)
    T.lift(shifted(wall, 1, 0) & (k == ROCK), -1.8)                           # the dark notch the wall is keyed into
    # the road on top, between its two low walls
    top = (k == DAM) & ~wall
    T.put(top, 'nv_asphalt', whole(np.where(dark, 2.4, 5.0), 2))
    T.put(top & (a > -0.35), 'nv_concrete', 9.2)              # far off, only the wall's bright edge: no loose dots of road
    turn = np.linspace(-1.16, 1.23, 900)
    line = {}
    for name, rim in (('out', RADIUS), ('in', RADIUS - CREST)):
        for b in turn:
            c, q, _ = see(art, rim * np.sin(b), rim * np.cos(b), 0.6)
            c, q = int(np.floor(c)), int(np.floor(q))
            if 0 <= c < 39 and 0 <= q < N:
                line[name, c, q] = b
    for (name, c, q), b in line.items():
        shade = q > curve(V['shade'], c) + 1
        far_ = b > -0.35                                  # past the bend the road is thinner than a row: one dark row of it over the bright wall
        if name == 'out' and (far_ or ('in', c, q) not in line):
            T.dot(c, q, 'nv_asphalt' if far_ else 'nv_concrete', 3.6 if far_ else 4.0 if shade else 8.2)
        if name == 'in':
            T.dot(c, q, 'nv_concrete', 4.4 if shade else 9.2)
            if far_:
                T.dot(c, q - 1, 'nv_asphalt', 3.6)
    return k, dark, wall


def towers(T, art, k):
    """The two intake towers on the Arizona side, standing in the lake: round, ribbed, stepped in under a small cap."""
    for x, y in ((100, 312), (100, 252)):
        c, foot, _ = see(art, x, y, LAKE)
        c, top, foot = int(round(c)), int(round(see(art, x, y, 18)[1])), int(round(foot))
        for r in range(top, foot + 3):
            for q in ((c,) if r == top else (c - 1, c, c + 1)):
                if not (0 <= q < N and 0 <= r < N) or k[r, q] == DAM:
                    continue
                if r > foot:                               # a dim double in the water
                    T.dot(q, r, 'nv_lake', 5.4 - 0.8 * (r - foot))
                else:
                    T.dot(q, r, 'nv_concrete', 8.6 if r == top else 3.0 if r == top + 2 else 1.6 if q < c else 8.6 if q > c else 6.6)


def crest(T, art):
    """What stands on the crest: the two elevator towers on its river side, and a few people on the walk."""
    for a in (0.36, -0.36):
        r = RADIUS - CREST - 1
        x, foot, q = see(art, r * np.sin(a), r * np.cos(a), 0)
        w, h = max(2, int(round(11 * q))), max(3, int(round(16 * q)))
        x0, foot = int(round(x - w / 2)), int(round(foot))
        for c in range(x0, x0 + w):
            for r in range(foot - h, foot + h + 1):          # it stands out from the wall and runs down it a little way
                T.dot(c, r, 'nv_concrete', 9.4 if r == foot - h else 2.6 if c == x0 else 7.8)
    for a, name, st in ((-0.62, 'nv_cloth_red', 6.4), (-0.16, 'nv_cloth_teal', 5.6), (0.62, 'nv_cloth_red', 6.0)):
        r = RADIUS - CREST / 2
        x, row, q = see(art, r * np.sin(a), r * np.cos(a), 1.0 if a < 0 else 9.0)
        T.dot(x, row, name, st)
        if a < -0.5:
            T.dot(x, row - 1, 'nv_skin', 5.0)


def gap(T, art):
    """What shows under and round the bridge: the far blue range, and the rock its two ends stand on."""
    d = VIEW[art]['deck']
    sky = [(33, d + 6.4), (38, d + 5.9), (43, d + 5.4), (54, d + 5.4), (57, d + 6.1), (61, d + 6.4)]
    hills = [(33, d + 7), (37, d + 7.6), (42, d + 7.2), (47, d + 7.8), (52, d + 7), (57, d + 7.6), (61, d + 7)]
    floor = [(33, d + 8.5), (38, d + 10.4), (44, d + 12), (49, d + 13), (55, d + 11), (60, d + 8.5)]
    on = (XX >= 33) & (XX <= 60)
    T.put(on & (YY < curve(sky, XX + 0.5)) & (YY > d - 3), 'nv_noon', whole(sky_steps(VIEW[art]['sky'], YY), 4))
    T.put(on & (YY + 0.5 >= curve(sky, XX + 0.5)) & (YY + 0.5 < curve(floor, XX + 0.5)), 'nv_range', whole(3.6 + 0.9 * (_hash(np.floor(XX / 3), 0 * XX, 44) - 0.5), 2))
    T.put(on & (YY + 0.5 >= curve(hills, XX + 0.5)) & (YY + 0.5 < curve(floor, XX + 0.5)), 'nv_canyon', whole(4.4 + 2.2 * (vn(XX / 2.4, YY / 6.0, 1.0, 41) - 0.5) - 0.16 * (YY - d - 6), 2))
    left = poly([(24, d + 3), (26, d + 1), (29, d + 0.4), (31, d + 3), (33.4, d + 6), (34.6, d + 8.4), (39, d + 11), (36, d + 14), (24, d + 12)])
    T.put(left & (T.isa('nv_canyon', 'nv_canyonshade', 'nv_noon', 'nv_range')), 'nv_canyon', whole(5.2 + 2.0 * (vn(XX / 2.2, YY / 5.0, 1.0, 42) - 0.5) - 0.12 * (YY - d), 2))
    right = poly([(64, d + 0.6), (62.6, d + 1), (61, d + 5), (59.4, d + 8.2), (56, d + 11), (54, d + 14), (64, d + 16)])
    T.put(right & ~T.isa('nv_river'), 'nv_canyonshade', whole(3.4 + 2.0 * (vn(XX / 2.0, YY / 4.0, 1.0, 43) - 0.5), 2))


def bridge(T, art):
    """The highway's bridge, far down the canyon: a level deck, eight even columns, and two slender ribs in one symmetrical arch."""
    d, (x0, x1) = VIEW[art]['deck'], VIEW[art]['ends']
    half = 13.5
    arch = lambda c: d + 1.5 + 7.0 * ((c - ARCH) / half) ** 2               # noqa: E731
    for c in range(33, 61):
        r = arch(c)
        lo = int(np.floor(r + 0.5))
        nxt = int(np.floor(arch(c + (1 if c > ARCH else -1)) + 0.5))
        for q in range(lo, max(lo, nxt - 1) + 1):
            T.dot(c, q, 'nv_damshade', 8.6)
        T.dot(c, max(lo, nxt - 1) + 1, 'nv_damshade', 5.0)                  # the second rib, behind and in shade
    for i in range(-5, 5):
        c = int(ARCH + 0.5 + 3 * i + 1)
        end = int(np.floor(arch(c) + 0.5)) if 33 <= c <= 60 else d + 5
        for q in range(d + 1, end):
            T.dot(c, q, 'nv_damshade', 7.4)
    for c in range(x0, x1 + 1):
        T.dot(c, d, 'nv_concrete', 8.0)


FLOOR = 63


def lookout(T, art):
    """The rim we stand on: a paved terrace with a low wall at its edge."""
    x0, y0 = VIEW[art]['look']
    T.put(poly([(x0 + 1, y0 + 4), (64, y0 + 3), (64, 64), (x0 - 2, 64)]), 'nv_concrete', whole(4.4 + 0.10 * (YY - y0) + 0.8 * (vn(XX / 5.0, YY / 1.6, 1.0, 51) - 0.5), 2))
    T.put(box(x0, y0, 63, y0), 'nv_concrete', 7.6)
    T.put(box(x0, y0 + 1, 63, y0 + 3), 'nv_concrete', whole(2.6 - 0.3 * (YY - y0 - 1), 2))
    T.put(box(x0, y0, x0 + 2, y0 + 5) & (YY > y0), 'nv_concrete', 3.4)


# ---- the visitors, looking out to the left. H lit hair, h hair, s lit skin, S shaded skin, e eye, n nose, m mouth, a ear, c C cap, j J jacket, d D trousers, k shoes
HEAD = {'level': ['.HHhh.',
                  'sHhhhh',
                  'sessah',
                  'nsssSh',
                  '.mssS.'],
        'up': ['..HHh.',
               'ssHhhh',
               'sessah',
               'nsssSh',
               '..msS.'],
        'down': ['.HHhh.',
                 'HHhhhh',
                 'sssahh',
                 'sessS.',
                 'nssS..']}
CAPPED = {'level': ['.cccC.',
                    'cccccC',
                    'sessah',
                    'nsssSh',
                    '.mssS.'],
          'up': ['..ccC.',
                 'sccccC',
                 'sessah',
                 'nsssSh',
                 '..msS.'],
          'down': ['.cccC.',
                   'cccccC',
                   'sssahh',
                   'sessS.',
                   'nssS..']}
BODY = ['..sS..',
        '.jjjJ.',
        'jjjjJJ',
        'jjjjJJ',
        '.jjjJ.',
        '.dddD.',
        '.dd.D.',
        '.kk.kk']
CHILD = ['.jjJ.',
         'jjjJJ',
         '.jjJ.',
         '.d.D.',
         'kk.kk']
CHILD_HEAD = {'level': ['.HHh.',
                        'sHhhh',
                        'sesah',
                        'nssS.'],
              'up': ['..HHh',
                     'ssHhh',
                     'sesah',
                     'nssS.'],
              'down': ['.HHh.',
                       'HHhhh',
                       'sesah',
                       'nssS.']}


ARM = {'up': ['s.......',
              'ss......',
              '.ss.....',
              '..jjJjjj',
              '...jjjj.'],
       'level': ['ss......',
                 '.sssjJjj',
                 '....jjjj'],
       'down': ['.....jjj',
                '.ssjjjj.',
                '.s......']}                                # shoulder on the right, then the elbow, the forearm, the hand


def ink(hair, skin, jacket, trousers, cap='nv_cloth_red', cloth=6.2):
    return dict(H=('nv_hair', hair + 1.6), h=('nv_hair', hair), s=('nv_skin', skin), S=('nv_skin', skin - 1.0), n=('nv_skin', skin + 0.8), a=('nv_skin', skin - 0.5), m=('nv_skin', skin - 2.4), e=('nv_hair', 0.0),
                c=(cap, 6.6), C=(cap, 5.0), j=(jacket, cloth), J=(jacket, cloth - 1.6), d=(trousers, 5.0), D=(trousers, 3.4), k=('nv_bark', 1.6))


WOMAN, CHILD_INK, MAN = ink(1.8, 3.8, 'nv_cloth_yellow', 'nv_denim'), ink(3.4, 5.4, 'nv_cloth_red', 'nv_denim'), ink(8.4, 7.6, 'nv_cloth_teal', 'nv_clay', 'nv_clay', 5.4)


def visitors(T, art, p):
    x0, floor = VIEW[art]['look'][0] + 5, FLOOR if art else FLOOR + 2         # lower on the face, to leave the river open
    gap_ = path(art, p)[1] - VIEW[art]['level']                    # how far the hawk is below the eye
    head = 'up' if gap_ < -1 else 'down' if gap_ > (8 if art else 12) else 'level'
    T.sprite(BODY, x0, floor, WOMAN)
    T.sprite(HEAD[head], x0, floor - 7, WOMAN)
    cx = x0 + (7 if art else 8)
    T.sprite(CHILD, cx, floor, CHILD_INK)
    T.sprite(CHILD_HEAD[head], cx, floor - 5, CHILD_INK)
    if art:
        T.sprite(BODY, x0 + 13, floor, MAN)
        T.sprite(CAPPED[head], x0 + 13, floor - 7, MAN)
    arm = dict(WOMAN, j=('nv_cloth_yellow', 7.8), s=('nv_skin', 4.6))
    T.sprite(ARM[head], x0 - 5, floor - 3, arm)


# ---- the hawk, five drawings and their mirrors. N near wing, L its darker leading edge, n its trailing feathers, F far wing, k finger tips, b back or breast, h head, y bill, t tail
SIDE = ['......k.k.......',
        '.....kFFFk......',
        '......FFFF......',
        '.......FFFF.....',
        'ttt.....FFFbhh..',
        'tttttbbbbbbbhhy.',
        '.ttttbbbbbbbh...',
        '.tt..nNNNNNL....',
        '....nNNNNNNL....',
        '...nNNNNNNL.....',
        '..nNNNNLL.......',
        'kkNNNL..........',
        '.k.kk...........',
        'k..k............']
LEAVING = ['...k.k..........',
           '..kFFFk.........',
           '...FFFFF...hh...',
           '...kFFFFFbhhhy..',
           '......FFbbbhh...',
           '.....bbbbbbL....',
           '.tt.bbbbbNNNL...',
           'ttttbbb.nNNNNL..',
           '.tttt....nNNNNk.',
           '..tt......nNNNk.',
           '...........kk.k.']
AWAY = ['...........kk.k.',
        '..........NNNNk.',
        '.......hLNNNNNk.',
        '..FFF.hhhNNNn...',
        '.FFFFFbbbnn.....',
        'kFFFFFbbbb......',
        'kk.FF.bbbb......',
        '.k....tttt......',
        '.....tttttt.....',
        '......tttt......']
COMING = ['..........k.k...',
          '.........FFFFk..',
          '.tt....FFFFFk...',
          '.tttbbFFFF......',
          'ttttbbbbbb......',
          '..nnnbbbbbhh....',
          '.nNNNNNbbhhhy...',
          'NNNNNNNLL.hh....',
          'kkNNNLL.........',
          '.k.kk...........']
TOWARDS = ['.k.k............',
           'kNNNnn..........',
           'kNNNNNn.tt......',
           'kNNNNNNbbbb.....',
           '.kNNLLNbbbbFFFF.',
           '..k...bbhhbFFFFF',
           '.......hhhh.FFFk',
           '.......hyh...kFk',
           '........y.....k.']
TURN = [(SIDE, 0), (LEAVING, 0), (AWAY, 0), (LEAVING, 1), (SIDE, 1), (COMING, 1), (TOWARDS, 0), (COMING, 0)]        # an eighth of a circle each: right, away, left, towards us
OVER = dict(N=('nv_hawk', 3.8), L=('nv_hawk', 2.6), n=('nv_hawk', 5.4), k=('nv_hawk', 0.4), F=('nv_hawk', 2.4), b=('nv_hawk', 3.0), h=('nv_hawk', 4.8), t=('nv_copper', 5.4), y=('nv_hair', 0.0))
UNDER = dict(N=('nv_hawk', 9.0), L=('nv_hawk', 5.6), n=('nv_hawk', 7.8), k=('nv_hawk', 1.6), F=('nv_hawk', 7.0), b=('nv_hawk', 9.6), h=('nv_hawk', 4.2), t=('nv_copper', 6.4), y=('nv_hair', 1.0))
CROSSING = dict(UNDER, N=('nv_hawk', 5.6), L=('nv_hawk', 3.6), n=('nv_hawk', 6.6), F=('nv_hawk', 6.4), b=('nv_hawk', 8.0))         # over the crest, where rock and pale wall meet: tan, clear of both


def path(art, p):
    """Where the hawk is and how far round: two circles a loop, the first gliding down into the canyon, the second climbing out of it, on one closed line."""
    cx, cy, ax, lift = VIEW[art]['path']
    q = 2 * np.pi * p / BEATS
    turn = 2 * q
    low = 0.5 - 0.5 * np.cos(q)                          # the lower circle is tighter and keeps to the pale wall
    return cx - 0.8 * low + (ax - 1.6 * low) * np.sin(turn), cy - lift * np.cos(q) + 2.4 * np.cos(turn), turn


def hawk(T, art, p):
    """Brown from above while it is below the eye, pale from below once it is over it."""
    x, y, turn = path(art, p)
    rows, flip = TURN[int(np.round(turn / (np.pi / 4))) % 8]
    high = VIEW[art]['level'] - y
    foot = int(round(y + len(rows) / 2))
    assert art or foot - len(rows) >= 27, p              # on the face nothing moves behind the date
    T.sprite(rows, max(1, int(round(x - 8))), foot, UNDER if high > 1 else CROSSING if high > -3 else OVER, bool(flip))


def current(T, art, p):
    """The outflow, sliding quietly away towards the bridge: short level gleams, each moving up to the next one's place in a loop."""
    a, b = ((38.0, 57.0), (54.0, 35.0)) if art else ((41.0, 62.0), (53.0, 47.0))
    n = 7
    for i in range(n):
        t = (i + p / BEATS) / n
        c, r = a[0] + (b[0] - a[0]) * t + 1.6 * np.sin(5.3 * i), a[1] + (b[1] - a[1]) * t
        for q in range(3 if t < 0.5 else 2):
            on = box(int(round(c)) + q, int(round(r)), int(round(c)) + q, int(round(r))) & T.isa('nv_river')
            T.lift(on, 1.3 * np.sin(np.pi * t) ** 0.5)


CARS = [(2, 1, 'nv_cloth_white', 8.0), (13, -1, 'nv_cloth_red', 6.4)]      # the pose each sets out, which way, its paint


def cars(T, art, p):
    d, (x0, x1) = VIEW[art]['deck'], VIEW[art]['ends']
    for start, way, name, st in CARS:
        go = 3 * ((p - start) % BEATS)
        c = x0 + 2 + go if way > 0 else x1 - 1 - go      # never right over a column: that would make a cross
        if x0 < c < x1:
            T.dot(c, d - 1, name, st)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'nv_noon', whole(sky_steps(VIEW[art]['sky'], YY), 4))
        k, _, _ = land(T, art)
        towers(T, art, k)
        crest(T, art)
        gap(T, art)
        bridge(T, art)
        lookout(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    current(T, art, p)
    cars(T, art, p)
    hawk(T, art, p)
    visitors(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nv_noon', i / 10))) for t in TEXT_LIGHT for i in range(0, 41)) >= 4.55
    skies = {'noon': [(y, pk.shade('nv_noon', s)) for y, s in VIEW[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
