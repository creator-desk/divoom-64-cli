"""cheaha-tower: early morning on the top of Cheaha Mountain, an old stone lookout tower among bare oaks above a sea of fog, somebody on a boulder pouring a second cup from a flask; Alabama, on a 64x64 LED panel.

The picture. We sit among the pale boulders on the state's highest summit. The sun is out of the picture on the right: the tower's right face is warm cream, its left face plum. Beyond the edge lies the fog in broad
billows, with a far ridge, a hill and a nearer wooded top standing out of it. An older person in a knitted hat, silver hair under it, sits with a steaming cup, a flask on the flat rock beside them and a few crumbs
for the chickadee.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The chickadee pecks at the crumbs, looks up and goes as the hiker reaches for the flask, lifts it, pours, and stands it back. Steam rises
from the full cup. They raise it, drink with their eyes shut, lower it and smile at the view, and the bird comes back. Meanwhile the fog drifts slowly past the hills, and the light on the tower grows a little warmer.

How the loop closes. Hands, cup and flask end where they began. The bird leaves and returns over the same side of the picture, one bird, never two. Each bank of fog drifts by exactly the distance after which its heads
repeat, 22 columns far out to 40 near us. Two things are only made to fit: the warmth on the stones comes and goes once, as when thin haze passes the sun, and the steam thins out toward the pouring as the cup cools;
the cup's level is not seen.

The face. The picture is laid out again for it: the tower stands whole at the right edge, the oak keeps to the left one, and the clock and date have plain sky. Nothing moves above row 28 between columns 10 and 54.

The place, from written sources and two public photographs, for facts of shape only. Bunker Tower stands on the summit, 734 m above the sea, built of rubble quartzite by the Civilian Conservation Corps in 1933-36.
It is square and tapers, with small windows that climb with the stair, and on top a lookout room with a band of openings in green timber under a low four-sided roof with wide eaves; low wings with red roofs stand on
either side. Sources give its height as 50 feet and as 75. Here it is seen from a corner away from the gabled porch and its round-arched door, which would read as a chapel: the plain door at the tower's foot is
invented, one wing shows at the right in the art and none on the face, and the radio mast beside the tower is left out.

Scale. The tower, taken as 15 m, is 40 rows in the art (2.7 px a metre) and 36 on the face (2.4). The hiker sits 30 rows high, hat to soles, at about 22 px a metre, some eight times nearer than the tower. The flask is
9 rows, 0.4 m; the chickadee, 12 cm in life, is 6 rows, about twice its true size, so that it reads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cheaha-tower'
FRAMES, SPEED = 48, 200
META = {"title": "Cheaha", "category": "nature",
        "description": "Early morning on Cheaha Mountain, the highest point in Alabama: an old stone lookout tower among bare oaks above a sea of fog, a hiker pouring something hot from a flask, "
                       "a chickadee after the crumbs. #alabama #mountains #pixelart"}
# the series' dark text pair, for morning skies
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    # ---- this place
    # a clear early sky: cool blue (0-3), lilac (4-5), peach (7-8), gold peach at the horizon (10)
    'al_summit_sky': pk.make_ramp(['#5478AC', '#7696BE', '#98A6C0', '#CDB0B4', '#EFBE9C', '#FFDDA6']),
    # the sea of fog: plum blue in its hollows (0-2), lilac (4), rose cream where the sun lies on it (6-8)
    'al_fogsea': pk.make_ramp(['#5A5A86', '#827EA6', '#ABA2BA', '#D2BAB8', '#EFD0B2', '#FFEBCB']),
    # wooded ridges far below, hazy plum (0-3) to rust in the sun (6-8)
    'al_ridge': pk.make_ramp(['#2C3054', '#484A6C', '#6C6078', '#96706C', '#C48C68', '#EEBE8C']),
    # quartzite, the tower's stone and the summit's boulders: plum shade (0-3), warm cream (7-9)
    'al_quartzite': pk.make_ramp(['#2A2444', '#524864', '#82728A', '#B49A90', '#E4C49C', '#FFE8BE']),
    # ---- from the opener
    'al_leaflitter': pk.make_ramp(['#2A1C32', '#543438', '#8A543A', '#B87E4C', '#DEAE72', '#F8DEAC']),
    'al_moss': pk.make_ramp(['#142C2C', '#285038', '#4C7A3A', '#86A448', '#C2CC70', '#F0F0B4']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_brick': pk.make_ramp(['#281630', '#542838', '#8C403A', '#B86448', '#DE9A70', '#FAD2A8']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_glass': pk.make_ramp(['#101C36', '#20385A', '#3C6280', '#74949E', '#B8C4B4', '#F6ECC8']),
    'al_lamp': pk.make_ramp(['#42223E', '#86423A', '#CE7C36', '#FAB44E', '#FFDC8E', '#FFF8DE']),
    'al_paint_green': pk.make_ramp(['#0E2A36', '#18543F', '#307E4C', '#62A85C', '#A8D088', '#E8F4CC']),
    'al_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    'al_mockingbird': pk.make_ramp(['#22243A', '#484A5C', '#767478', '#A6A09A', '#D6CEBC', '#FCF4E2']),
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
FINE = ('al_summit_sky', 'al_fogsea')   # quarter steps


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


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies (0..1), how far off its middle (-1 upper or left edge, 1 lower or right edge) and whether it is inside."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        r = r1 + (r0 - r1) * (1 - s) ** 0.8
        d_ = np.hypot(ex, ey) / r
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the plan of each version: rows and columns on the panel

# far: the row of the horizon, at the height of our eyes; tower: rows of the roof's top, the eave, the sill of the lookout and the ground, and (left, corner, right) at the sill and at the ground;
# wing: the low wing beside the tower, first and last column and the rows of its ridge, eave and foot; sky: (row, step) stops
PLAN = {
    True: dict(far=33, tower=(3, 7, 12, 42, (43, 48, 57), (41, 47, 60)), wing=(59, 63, 35, 38, 42),
               sky=[(0, 0.8), (10, 2.0), (18, 3.6), (25, 6.0), (33, 9.0)]),
    False: dict(far=36, tower=(9, 12, 16, 44, (54, 57, 62), (53, 56, 64)),
                sky=[(0, 1.5), (13, 2.9), (25, 3.9), (30, 5.3), (36, 8.6)]),
}
_STILL = {}


def sky(art):
    """Clear early sky, cool blue overhead to peach at the horizon, a little warmer toward the sun, which is out of the picture on the right."""
    T = Tones()
    warm = 1.1 * np.clip((XX - 20) / 44.0, 0, 1) * np.clip((YY - (12 if art else 28)) / 8.0, 0, 1)
    T.put(YY >= 0, 'al_summit_sky', whole(sky_steps(PLAN[art]['sky'], YY) + warm, 4))
    return T


# ---- the fog and what stands out of it

# (rows below the horizon, columns it drifts in a loop, height of its heads, tone at its rim, its heads: middle as a part of that length, half width, height as a part)
BANKS = [(2.4, 22, 2.4, 5.8, [(0.10, 4, 0.6), (0.34, 3, 1.0), (0.52, 4, 0.5), (0.80, 5, 0.85)]),
         (7.0, 27, 4.4, 5.9, [(0.08, 5, 0.75), (0.26, 3.4, 0.45), (0.50, 6, 1.0), (0.70, 3.6, 0.6), (0.86, 3, 0.8)]),
         (14.0, 33, 6.4, 6.0, [(0.06, 5, 0.55), (0.24, 7, 1.0), (0.44, 4.4, 0.6), (0.62, 5, 0.85), (0.82, 6, 0.4)]),
         (20.0, 40, 7.0, 6.0, [(0.08, 7, 0.9), (0.26, 5, 0.5), (0.48, 8, 1.0), (0.68, 5, 0.6), (0.86, 6, 0.8)])]
# the ridges, each behind the bank of the same number: skyline points (column, rows below the horizon), tone, seed
RIDGES = [([(-2, 1), (5, -0.4), (12, -2.0), (17, -2.6), (22, -1.4), (28, 0.2), (34, 2)], 4.4, 5),
          ([(18, 7), (22, 3.0), (26, 0.4), (30, -3.0), (32, -3.6), (35, -2.4), (39, 0.0), (44, 1.0), (50, 3.4), (56, 7)], 2.6, 7),
          ([(13, 15), (16, 10.6), (20, 7.0), (23, 5.2), (26, 5.4), (30, 7.6), (35, 10.0), (40, 13), (42, 15)], 1.8, 9)]


def bank(T, y0, long, tall, tone, heads, p):
    """One bank of fog: broad low heads of unlike width, pale along the top where the sun lies on them and sinking softly to lilac; it drifts to the right by its own length in a loop and so ends as it began."""
    slide = long * p / BEATS
    top = np.full((N, N), y0 + 0.5)
    lean = np.zeros((N, N))                                              # which side of its head a column lies on: the right side faces the sun
    for at, half, high in heads:
        for lap in range(-2, int(64 / long) + 2):
            u = (XX + 0.5 - at * long - slide - lap * long) / half
            y = y0 + 0.5 - tall * high * np.sqrt(np.clip(1 - u * u, 0, 1))
            lean = np.where(y < top, np.clip(u, -1, 1), lean)
            top = np.minimum(top, y)
    top = np.round(top)
    deep = np.maximum(YY - top, 0)
    low = np.clip((top - (y0 - tall)) / tall, 0, 1.2)                      # hollows between the heads lie in shade
    step = tone - 1.5 * low - 2.7 * (1 - np.exp(-deep / (0.8 + 0.5 * tall))) + 0.9 * lean * np.exp(-deep / 4.0) + 0.6 * ((deep == 0) & (lean > -0.55)) + 0.8 * (XX - 28) / 32.0
    T.put(YY >= top, 'al_fogsea', whole(np.clip(step, 1.8, 7.4), 4))


def fogsea(T, art, p):
    far = PLAN[art]['far']
    for i, (down, long, tall, tone, heads) in enumerate(BANKS):
        if i < len(RIDGES):
            pts, dark, s = RIDGES[i]
            top = far + (curve(pts, XX - 1.4) + curve(pts, XX) + curve(pts, XX + 1.4)) / 3 + 1.2 * (vn(XX / 1.7, 0 * XX, 1.0, s) - 0.5) * (i > 0)
            on = (YY >= np.round(top)) & (XX >= pts[0][0]) & (XX <= pts[-1][0])
            slope = curve(pts, XX + 1.5) - curve(pts, XX - 1.5)                  # what falls away to the right faces the sun
            deep = YY - np.round(top)
            T.put(on, 'al_ridge', whole(dark + np.clip(1.3 * slope, -0.8, 1.9) + 1.8 * (vn(XX / 2.0, YY / 1.4, 1.0, s + 1) - 0.5) - 0.12 * deep + 0.9 * (deep == 0) * (slope > 0), 2))
            if i == 2:                                                           # the nearest is close enough to show its copper oaks
                T.put(on & ((vn(XX / 2.6, YY / 1.6, 1.0, s + 3) + 0.25 * np.clip(slope, -1, 1)) > 0.52), 'al_ridge', whole(3.6 + 2.0 * np.clip(slope, 0, 1) + 1.4 * (vn(XX / 1.5, YY / 1.2, 1.0, s + 4) - 0.5), 2))
        bank(T, far + down, long, tall, tone, heads, p)


# ---- the summit: stone, leaf litter, boulders

def rock(T, cx, cy, rx, ry, base=2.8, seed=0, square=3.0):
    """A boulder of quartzite, weathered and flat-topped: its front in plum shade, its top half lit, the end toward the sun warm, with some moss."""
    grain = 1.2 * (vn(XX / 3.2, YY / 1.8, 1.0, seed) - 0.5) + 0.7 * (vn(XX / 1.3, YY / 1.1, 1.0, seed + 1) - 0.5)
    u, v = (XX - cx) / rx, (YY - cy) / ry
    bump = 0.16 * (vn(XX / 3.0, YY / 3.0, 1.0, seed + 2) - 0.5)
    on = np.abs(u) ** square + np.abs(v) ** square < 1 + 2 * bump
    top = v + 0.16 * u + bump < -0.62
    end = (u - 0.32 * v + bump * 2 > 0.72) & ~top
    T.put(on, 'al_quartzite', whole(base + grain - 0.6 * v, 2))
    T.lift(on & top, 2.7)
    T.lift(on & end, 2.4)
    T.lift(on & ~shifted(on, 0, 1) & (vn(XX / 2.6, 0 * XX, 1.0, seed + 3) > 0.3), 1.2)
    moss = on & ~top & (vn(XX / 2.6, YY / 1.7, 1.0, seed + 9) > 0.84)
    T.put(moss, 'al_moss', whole(2.4 + grain, 2))
    return on


def path(T, art, g):
    """Flat stones let into the ground from the tower's door toward us."""
    d = PLAN[art]['tower'][5][1] + (5.5 if art else 3.5)
    t = np.clip((YY - g) / 13.0, 0, 1)
    mid, half = d - 5.0 * t ** 1.4, 1.2 + 2.6 * t
    on = (YY > g) & (np.abs(XX - mid) < half) & (vn(XX / 2.6, YY / 1.3, 1.0, 77) > 0.34)
    T.put(on, 'al_quartzite', whole(4.2 + 1.8 * (vn(XX / 2.6, YY / 1.3, 1.0, 78) - 0.5), 2))


def ground(T, art):
    """The top of the mountain: leaf litter and low russet scrub in the early light, ending at the edge over the fog."""
    g = PLAN[art]['tower'][3]
    a = 38 if art else 43
    top = curve([(a - 6, g + 14), (a - 4, g + 7), (a - 1, g + 3), (a + 3, g + 0.6), (a + 8, g - 0.2), (64, g - 0.8)], XX) + 1.0 * (vn(XX / 1.8, 0 * XX, 1.0, 71) - 0.5)
    on = (YY >= np.round(top)) & (XX >= a - 6)
    far = np.clip((YY - g) / 14.0, 0, 1)
    T.put(on, 'al_leaflitter', whole(4.8 - 1.8 * far + 2.4 * (vn(XX / 2.4, YY / 1.9, 1.0, 73) - 0.5) + 0.8 * (XX > 50), 2))
    for i in range(26):                                                  # tufts of straw grass and low scrub
        x, y = a - 2 + (66 - a) * float(_hash(i, 1, 75)), g + 1.5 + 11 * float(_hash(i, 2, 75))
        for dx, dy, d in ((0, 0, -1.6), (1, 0, -1.2), (0, -1, 1.2), (1, -1, 0.4), (-1, -1, 0.8))[:3 + i % 3]:
            if on[int(y) + dy, min(63, int(x) + dx)]:
                T.dot(int(x) + dx, int(y) + dy, 'al_leaflitter', 4.6 + d)
    path(T, art, g)
    rock(T, a + 3, g + 3.4, 4.2, 2.1, 3.2, 51, 2.4)
    rock(T, 61, g + 7.6, 5.0, 3.0, 3.0, 53, 2.4)


# ---- the tower

def stonework(T, on, base, seed):
    """Rough rubble in low courses: long and short stones, some rust, some lilac."""
    row = np.floor(YY / 1.0)
    cut = np.floor((XX + 5 * _hash(0 * XX, row, seed)) / (2.0 + 1.5 * _hash(0 * XX, row, seed + 1)))
    h = _hash(cut, row, seed + 2)
    T.put(on, 'al_quartzite', whole(base + 1.9 * (h - 0.5), 2))
    T.put(on & (h > 0.955), 'al_brick', whole(base - 0.9, 2))


def tower(T, art, p):
    """The lookout tower seen at a corner: square, tapering, of rough stone, its left face in shade and its right face in the sun; on top a lookout room with a row of openings under a low roof with wide eaves."""
    apex, eave, sill, foot, (l1, c1, r1), (l0, c0, r0) = PLAN[art]['tower']
    u = np.clip((YY - sill) / (foot - sill), 0, 1) ** 1.25
    L, C, R = (np.round(a + (b - a) * u) for a, b in ((l1, l0), (c1, c0), (r1, r0)))
    body = (YY >= sill) & (YY <= foot)
    shade, lit = body & (XX >= L) & (XX < C), body & (XX >= C) & (XX <= R)
    warm = 1.1 * swell(p, 6, 14, 20, 29) * np.clip(1.3 - np.abs(YY - (sill + 0.35 * (foot - sill))) / 18.0, 0, 1)
    stonework(T, shade, 2.7, 101)
    stonework(T, lit, 6.3 + warm, 102)
    T.lift(lit & (XX == C), 0.8)
    T.lift(body & (YY == sill), 0.9)
    # three small windows that climb with the stair inside
    mid = (c1 + r1) / 2.0
    for k, dx in enumerate((-2, 0, 2) if art else (-1, 1)):
        x, y = int(round(mid + dx + 0.4)), sill + 6 + (4 if art else 6) * k
        T.put(box(x, y, x, y + 1), 'al_glass', 1.6)
    # a plain green door
    T.put(box(c0 + 5, foot - 4, c0 + 6, foot) if art else box(c0 + 3, foot - 3, c0 + 4, foot), 'al_paint_green', 1.8)
    # the lookout room: a broad band of openings between green posts
    room = (YY > eave) & (YY < sill) & (XX >= l1) & (XX <= r1)
    T.put(room, 'al_glass', whole(2.2 + 1.4 * (YY - eave - 1) / max(1, sill - eave - 2) + 2.4 * (XX >= c1), 2))
    for x in range(l1, r1 + 1):
        if (x - l1) % 3 == 0 or x == r1 or x == c1:
            T.put(room & (XX == x), 'al_paint_green', 3.6 if x >= c1 else 1.8)
    # the roof: low, four-sided, its eaves wide of the walls
    x0, x1 = l1 - 2, min(63, r1 + 2)
    n = eave - apex
    for y in range(apex, eave + 1):
        t = (y - apex) / n
        k = 0.33 * (r1 - l1)
        a, b = l1 + k - (l1 + k - x0) * t, r1 - k + (x1 - r1 + k) * t
        ridge = c1 + 1 - 2 * t
        on = (YY == y) & (XX >= round(a)) & (XX <= round(b))
        T.put(on, 'al_brick', whole(np.where(XX < ridge, 2.0, 4.6) + 0.8 * (_hash(XX // 2, YY, 5) - 0.5), 2))
        if y == eave:
            T.put(on, 'al_paint_green', np.where(XX < ridge, 1.0, 2.2))


def wing(T, art):
    """The low wing beside the tower: stone, a red roof, and one window."""
    a, b, ridge, eave, foot = PLAN[art]['wing']
    n = eave - ridge
    for y in range(ridge, eave + 1):
        T.put((YY == y) & (XX >= a + round(2.0 * (eave - y) / n) - 1) & (XX <= b), 'al_brick', whole(3.8 + 0.5 * (YY - ridge) / n + 0.8 * (_hash(XX // 2, YY, 9) - 0.5), 2))
    wall = box(a, eave + 1, b, foot)
    stonework(T, wall, 3.6, 107)
    T.lift(wall & (YY == eave + 1), -1.4)
    T.put(box(a + 2, eave + 2, a + 2, eave + 2), 'al_glass', 1.8)


# ---- the bare oaks

def seg(T, pts, r0, r1, base=2.4):
    """A trunk or limb: plum bark, copper along the side toward the sun (right and top)."""
    along, off, best = tube(pts, r0, r1)
    on = best <= 1.0
    T.put(on, 'al_bark', whole(base + 2.6 * (vn(along / 2.5, off * 2.0, 1.0, int(r0 * 10)) - 0.5), 2))
    edge = on & ~shifted(on, -1, 0)
    T.lift(edge & (_hash(XX, YY // 2, 3) > 0.25), 2.6 if r0 > 1.2 else 1.4)
    return on


def twig(T, pts, tone=2.6):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for x, y in pk.line(x0, y0, x1, y1):
            T.dot(x, y, 'al_bark', tone)


def clump(T, spots):
    """The leathery russet leaves that an oak keeps into winter, in loose bunches along its twigs."""
    for x, y, n in spots:
        for dx, dy, d in ((0, 0, 0), (1, 0, 1.2), (0, 1, -1.0), (-1, 1, -0.6), (2, 1, 0.6))[:n]:
            T.dot(x + dx, y + dy, 'al_copper', 4.2 + d)


OAK = {
    True: dict(limbs=[([(-1, 60), (2, 48), (1, 38), (4, 28), (2, 18), (5, 9), (3, -2)], 2.9, 1.3), ([(3, 27), (9, 21), (13, 22), (19, 15), (24, 14)], 1.4, 0.55), ([(4, 12), (10, 8), (15, 9), (21, 3), (27, 3)], 1.2, 0.5),
                      ([(1, 36), (-3, 30)], 1.4, 0.8)],
               twigs=[[(13, 21), (15, 25), (18, 26)], [(19, 15), (21, 10), (20, 7)], [(24, 14), (28, 16), (31, 15)], [(24, 14), (27, 11)], [(9, 21), (10, 16), (13, 13)], [(27, 3), (31, 5), (35, 4)], [(27, 3), (29, 0)], [(15, 9), (17, 12)], [(10, 8), (9, 4), (12, 1)], [(21, 10), (24, 8)], [(4, 9), (0, 5)]],
               leaves=[(19, 11, 3), (22, 12, 5), (11, 17, 4), (16, 23, 5), (28, 4, 5), (30, 6, 2), (10, 5, 3), (21, 16, 3)]),
    False: dict(limbs=[([(-1, 62), (2, 50), (0, 40), (3, 30), (1, 20), (4, 10), (2, -2)], 2.7, 1.2), ([(2, 30), (7, 26), (10, 28), (14, 27)], 1.2, 0.5), ([(3, 14), (7, 9), (9, 4), (8, -1)], 1.1, 0.5)],
                twigs=[[(7, 26), (8, 22), (11, 20)], [(7, 9), (11, 8), (13, 5)], [(9, 4), (12, 1)], [(3, 19), (6, 17), (8, 14)], [(14, 27), (17, 29)]],
                leaves=[(8, 23, 5), (10, 9, 4), (6, 16, 3), (12, 28, 3), (9, 2, 3)]),
}
# a smaller one beside the tower: root, and its lines from there
SMALL = {True: (39, 45), False: (49, 47)}
SMALL_LINES = [[(0, 0), (0, -4), (-2, -7), (-6, -9), (-10, -9)], [(-2, -7), (-1, -11), (-4, -15)], [(-6, -9), (-8, -12)]]


def oak(T, art):
    O = OAK[art]
    for t in O['twigs']:
        twig(T, t)
    for pts, r0, r1 in O['limbs'][::-1]:
        seg(T, pts, r0, r1)
    clump(T, O['leaves'])


def small_oak(T, art):
    x0, y0 = SMALL[art]
    for t in SMALL_LINES:
        twig(T, [(x0 + a, y0 + b) for a, b in t], 2.4)
    twig(T, [(x0 + 1, y0), (x0 + 1, y0 - 3)], 4.4)
    clump(T, [(x0 - 8, y0 - 9, 4), (x0 - 3, y0 - 14, 3)])


# ---- the hiker

INK = dict(H=('al_cloth_red', 3.0), h=('al_cloth_red', 4.2), n=('al_cloth_red', 4.8), m=('al_cloth_red', 5.8), g=('al_hair', 9.6), G=('al_hair', 8.0),
           s=('al_skin', 3.4), S=('al_skin', 2.6), f=('al_skin', 4.4), e=('al_hair', 0.0), w=('al_skin', 1.5), u=('al_skin', 1.9),
           r=('al_cloth_teal', 5.0), R=('al_cloth_teal', 3.2), j=('al_cloth_yellow', 2.4), J=('al_cloth_yellow', 4.0), y=('al_cloth_yellow', 5.8),
           D=('al_denim', 2.0), d=('al_denim', 3.6), c=('al_denim', 5.2), b=('al_bark', 4.4), B=('al_bark', 6.4), k=('al_bark', 1.2))
HAT = ['...HHhhh..',
       '..HHHhhhh.',
       '..HHHhhhh.',
       '..nnnnmmm.']
FACE = {'smile': ['.ggGsssff.',
                  '.ggGsseff.',
                  '.gGSssffff',
                  '..GSsusff.',
                  '...Ssswf..'],
        'sip': ['.ggGsssff.',
                '.ggGsSSff.',
                '.gGSsssfff',
                '..GSsssss.',
                '...SSsss..']}
BODY = ['.....RRrrrr...........',
        '....jRRrrrrr..........',
        '...jJJRRrryy..........',
        '..jJJJJJJJyyy.........',
        '..jJJJJJJJJyy.........',
        '..jJJJJJJJJyy.........',
        '..jJJJJJJJJyy.........',
        '..jJJJJJJJJyy.........',
        '..jJJJJJJJJyy.........',
        '..jjJJJJJJJyydd.......',
        '..jjjJJJJJJyddddcc....',
        '...jjjjDDDddddddddc...',
        '....DDDDDDDDDdddddcc..',
        '.............DDdddcc..',
        '..............DDddcc..',
        '..............DDddcc..',
        '..............DDddcc..',
        '..............DDddc...',
        '..............bbbbB...',
        '..............bbbbbBB.',
        '..............kkkkkkk.']
HX, HY = 3, 33                         # the first column of the hiker's sprites and the row of the hat's top
FLASK = {'up': ['.kk..', '.aA..', 'aAAi.', 'GGgqm', 'GGgqm', 'GGgqm', 'GGgq.', 'GGgq.', 'aAAi.'],
         'lean': ['.aGmm.....', 'aGGGGmm...', '.qggGGGA..', '...qgggAAk', '.....qqiAk'],
         'pour': ['.aG.......', 'aGGGmm....', 'aGggGGm...', '.qgggGGA..', '...qggGAA.', '.....qgAAk', '.......iAk']}
FINK = dict(k=('al_bark', 1.4), a=('al_steel', 3.4), A=('al_steel', 5.6), i=('al_steel', 8.0), m=('al_paint_green', 1.0), G=('al_paint_green', 2.4), g=('al_paint_green', 3.8), q=('al_paint_green', 5.6))
CUP = {'level': ['itti', 'GggA', '.Gg.'], 'tip': ['ig..', 'tggA', '.Gg.']}
CINK = dict(FINK, t=('al_bark', 3.6), A=('al_paint_green', 5.6))

# what the hands do, pose by pose: the cup's left column and top row and how it is held, the flask's place and state, the near hand, the face
REST = dict(cup=(20, 48, 'level'), flask=(27, 46, 'up'), hand=(20, 50), face='smile')


def deed(p):
    d = dict(REST)
    if p in (5, 17):
        d.update(hand=(22, 51))
    elif p in (6, 16):
        d.update(hand=(26, 50))
    elif p in (7, 15):
        d.update(hand=(24, 48), flask=(25, 43, 'up'), cup=(20, 51, 'level'))
    elif p in (8, 14):
        d.update(hand=(20, 47), flask=(17, 43, 'lean'), cup=(26, 51, 'level'))
    elif 9 <= p <= 13:
        d.update(hand=(20, 45), flask=(17, 41, 'pour'), cup=(25, 51, 'level'))
    elif p in (19, 25):
        d.update(cup=(19, 45, 'level'))
    elif 20 <= p <= 24:
        d.update(cup=(14, 41, 'tip'), face='sip')
    return d


def arm(T, a, b, up, low, wide, ramp, tone):
    """An arm from the shoulder a to the hand b with the elbow below, as a sleeve that ends at the wrist."""
    ax, ay, bx, by = *a, *b
    d = max(0.1, np.hypot(bx - ax, by - ay))
    if d < up + low:
        t = (up * up - low * low + d * d) / (2 * d)
        h = np.sqrt(max(0, up * up - t * t))
    else:
        t, h = d * up / (up + low), 0
    ux, uy = (bx - ax) / d, (by - ay) / d
    ex, ey = ax + ux * t - uy * h, ay + uy * t + ux * h
    for (x0, y0), (x1, y1) in (((ax, ay), (ex, ey)), ((ex, ey), (bx - 0.8 * (bx - ex) / max(1, low), by - 0.8 * (by - ey) / max(1, low)))):
        q = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / max(1e-6, (x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        dx, dy = XX - x0 - q * (x1 - x0), YY - y0 - q * (y1 - y0)
        on = np.hypot(dx, dy) <= wide
        T.put(on, ramp, whole(tone + 0.9 * (dy < -0.4) - 1.0 * (dy > 0.6), 2))
    return ex, ey


def hand(T, x, y, tone=3.6):
    T.put(box(x - 1, y, x, y + 1), 'al_skin', tone)
    T.dot(x, y, 'al_skin', tone + 1.0)


def hiker(T, p):
    """The hiker without what is nearest to us: the far arm with the cup, the body and the head."""
    d = deed(p)
    x, y = HX, HY
    cx, cy, held = d['cup']
    far = (cx, cy + 1)
    # the far arm holds the cup
    arm(T, (14, 46), far, 6, 6, 1.3, 'al_cloth_yellow', 2.6)
    T.sprite(BODY, x, y + 29, INK)
    nod = 0
    T.sprite(FACE[d['face']], x + 2, y + 8 + nod, INK)
    T.sprite(HAT, x + 2, y + 3 + nod, INK)
    if held == 'level':
        arm(T, (15, 48), far, 5, 6, 1.1, 'al_cloth_yellow', 3.0)
    T.sprite(CUP[held], cx, cy + 2, CINK)
    hand(T, cx + 1 + (held == 'tip'), cy + 2, 2.8)


def near_arm(T, p):
    """The near arm and the flask, laid over the steam."""
    d = deed(p)
    cx, cy, _ = d['cup']
    fx, fy, state = d['flask']
    T.sprite(FLASK[state], fx, fy + len(FLASK[state]) - 1, FINK)
    if 9 <= p <= 13:
        for r in range(fy + 7, cy + 1):
            T.dot(fx + 9, r, 'al_bark', 3.4)
    hx, hy = d['hand']
    arm(T, (9, 46), (hx - 1, hy), 7, 7, 1.7, 'al_cloth_yellow', 4.6)
    hand(T, hx, hy)


def steam(im, p):
    """Steam from the cup: one soft wisp that leans with the air and frays; full after the pouring, thin before the next."""
    d = deed(p)
    cx, cy, held = d['cup']
    much = float(np.interp(p, [0, 8, 11, 14, 18, 25, 32], [0.62, 0.3, 0.3, 0.9, 1.0, 0.75, 0.62]))
    if held == 'tip':
        much *= 0.4
    tall = 5 + 7 * much
    for r in range(int(tall)):
        t = r / tall
        mid = cx + 1.6 + 1.5 * t * np.sin(2 * np.pi * (r / 9.0 - 2 * p / BEATS)) + 1.6 * t
        half = 0.7 + 0.9 * t
        a = np.clip(half + 0.5 - np.abs(XX - mid), 0, 1) * (YY == cy - 1 - r) * (1 - t) ** 0.7 * 0.85 * (0.45 + 0.55 * much)
        a = np.round(a * 4)[..., None] / 4
        im[:] = im * (1 - a) + colours('al_canvas', np.full((N, N), 8.4)) * a


# ---- the chickadee

BIRD = {'stand': ['..kk...', '.kkkk..', 'kwwwgg.', '.kkwggt', '..wbbgt', '...l.l.'],
        'look': ['...kk..', '..kkkk.', '.kwwwg.', '..kwggt', '..wbbgt', '...l.l.'],
        'peck': ['.......', '...ggg.', '.kkgggt', 'kkwwggt', 'k.wbb..', '...l.l.'],
        'open': ['....gg..', '.kk.ggg.', 'kkkggggt', '.wwwbbtt'],
        'shut': ['.kk.....', 'kkkgggtt', '.wwwgg..', '...ggg..']}
BINK = dict(k=('al_mockingbird', 0.4), w=('al_mockingbird', 9.6), g=('al_mockingbird', 3.8), t=('al_mockingbird', 2.2), b=('al_canvas', 5.6), l=('al_mockingbird', 1.0))
SEAT = {True: (37, 54), False: (41, 54)}                        # where it stands: its first column and the row of its feet
VISIT = {25: ('open', 58, 40), 26: ('shut', 49, 45), 27: ('open', 40, 51), 28: ('look',), 29: ('peck',), 30: ('stand',), 31: ('stand',), 0: ('stand',), 1: ('peck',), 2: ('peck',), 3: ('look',), 4: ('look',),
         5: ('open', 41, 50), 6: ('shut', 50, 44), 7: ('open', 59, 39)}


def bird(T, art, p):
    if p not in VISIT:
        return
    pose, *at = VISIT[p]
    x, foot = at or SEAT[art]
    T.sprite(BIRD[pose], x, foot, BINK, flip=not at == [] and p < 20)


# ---- near things

def near(T, art):
    """The boulders in front: the one the hiker sits on, and the flat one with the flask and the crumbs."""
    rock(T, 20, 67, 10, 5, 2.0, 45)
    rock(T, 5, 61, 14, 7.0, 2.4, 41)
    rock(T, 57, 63, 9, 5.4, 2.6, 47)
    rock(T, 36, 61.5, 13.4, 7.0, 2.6, 43, 4.0)
    for dx, dy in ((-4, 1), (-3, 2), (-1, 1)):
        T.dot(SEAT[art][0] + dx, SEAT[art][1] + dy, 'al_canvas', 7.6)

def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(art).lay(im)
        _STILL[art] = im
    return _STILL[art]


def scene(p, art):
    im = still(art).copy()
    T = Tones()
    fogsea(T, art, p)
    ground(T, art)
    if art:
        wing(T, art)
    tower(T, art, p)
    small_oak(T, art)
    oak(T, art)
    near(T, art)
    T.lay(im)
    T = Tones()
    hiker(T, p)
    T.lay(im)
    steam(im, p)
    T = Tones()
    near_arm(T, p)
    bird(T, art, p)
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
    skies = {'morning': [(y, pk.shade('al_summit_sky', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
