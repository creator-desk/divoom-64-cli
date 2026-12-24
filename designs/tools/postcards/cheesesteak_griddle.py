"""cheesesteak-griddle: a cook at a corner stand makes cheesesteaks on a hot griddle while a queue waits outside in the snow; Pennsylvania, on a 64x64 LED panel.

The picture. We stand behind the griddle, beside the cook. Black iron fills the lower half: a heap of thin browned steak with cheese slumping over it, a heap of onions with a few green peppers, and a long roll. Two hands in plum sleeves work two broad scrapers. Beyond the open hatch it is a cold blue night,
with low brick fronts, snow on their roofs, one lit window, a street lamp and four people in thick coats and knitted hats.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cook folds paper round a full roll and hands it out. The first in the queue does not step aside but eats it on the spot with closed eyes. The others lean out to look and begin to hope. Then a mitten goes up: another one, please. The rest of the queue sighs,
one after the other, and the cook fills the next roll.

How the loop closes. Because the first in the queue orders again, nobody moves up, and the same four people stand in the same places at the start. The griddle closes by work done in view: a new roll slides in, fresh pale steak is laid in the gap and browns, cheese is laid on it and melts, and the scraper lifts that part of the heap
into the roll. The heap is turned eight times, a quarter of its strips each time, and then lies as at first. Steam climbs by whole periods of its pattern, near flakes fall two rows a pose and far ones one row.

The face. The hatch is lower and the griddle shallower than in the art; the people are smaller. Nothing changes at x 10-54 above row 28: the clock and date stand on plain night sky in the light text pair. The art lifts the sill by 15 rows and gives the room to the heads and the iron.

Facts, from written sources (the visitphilly.com and Tasting Table articles on the sandwich, and a baker's list of rolls). A cheesesteak is a long crusty roll with thinly sliced beef and melted cheese; onions and peppers are common additions, and provolone is the traditional cheese. The rolls are 7 to 12 inches long. The first ones were
sold from a cart in South Philadelphia around 1930, without cheese.

Where it departs from them. The roll is 24 px long for about 25 cm; at that scale the griddle is only some 65 cm wide, so it shows one cook's end of a longer one. A slice browns in two seconds. The strips of steak are drawn thicker than they are cut. The stand and the street are nobody's in particular, and there is no name, sign, menu or
flag anywhere.

New here: the ramps `pa_griddle`, `pa_beef_fresh` and `pa_beef_half`; `heap` (strips that can be turned, swept and laid anew), `slices`, `onions`, `roll` (empty, part filled, full, wrapped, bitten), `hand`, `forearm` and `scraper`; `FRONT` and `SIDE` heads with moods, `HAT` for the knitted hats; `table` for a story told pose by pose; `puff` and `steam`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cheesesteak-griddle'
FRAMES, SPEED = 48, 200
META = {"title": "Cheesesteak", "category": "creative",
        "description": "A cheesesteak goes from a hot griddle out into a cold Philadelphia night, and the first in the queue eats it on the spot and asks for another. "
                       "#philadelphia #streetfood #snow #pixelart"}
# the series' light text pair, for the night sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- added for this stand
    'pa_griddle': pk.make_ramp(['#0C0B18', '#1B1822', '#33292E', '#5E453A', '#9C7048', '#F0C88A']),   # oiled black iron in warm light: bare (1-2), sheen (3-4), a glint of fat (7-9)
    'pa_beef_fresh': pk.make_ramp(['#2A1822', '#583430', '#8A5C4C', '#B58874', '#DCB89C', '#F8E0C8']),   # shaved steak just laid down: a pale rosy tan, never red
    'pa_beef_half': pk.make_ramp(['#241815', '#4E3426', '#835140', '#B07C5C', '#DAAC86', '#F8DCBA']),   # half browned
    # ---- skies
    'pa_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    # ---- snow
    'pa_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'pa_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    # ---- made things
    'pa_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'pa_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- food
    'pa_beef': pk.make_ramp(['#201612', '#46301F', '#7A4A30', '#AC7048', '#D8A272', '#F8DAAE']),
    'pa_onion': pk.make_ramp(['#5A3A34', '#9C6C3C', '#D2A050', '#EEC878', '#FAE6AE', '#FFFAE2']),
    'pa_roll': pk.make_ramp(['#4A2428', '#8A4C2C', '#C47E3C', '#E8AE60', '#FAD694', '#FFF2CC']),
    'pa_cheese': pk.make_ramp(['#6A4030', '#B27C34', '#E8B846', '#FAD870', '#FFEEA8', '#FFFCE0']),
    'pa_dough': pk.make_ramp(['#5A4A5E', '#947E82', '#C8AC98', '#E8D0B0', '#F8E8CC', '#FFFAEA']),
    'pa_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    # ---- living things
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'pa_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'pa_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'pa_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'pa_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'pa_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'pa_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
})
FINE = ('pa_night', 'pa_nightsnow', 'pa_lampsnow')   # quarter steps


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




# ---- what lies on the griddle

def limb(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def strip(x, y, length, angle, bend, r):
    """The pixels of a thin curled strip: its middle at (x, y), its run at an angle, bent over its length by `bend` radians, half width r."""
    on = np.zeros((N, N), bool)
    n = max(4, int(length * 2))
    a, px, py, pts = angle - bend / 2, 0.0, 0.0, []
    for _ in range(n + 1):
        pts.append((px, py))
        px, py, a = px + np.cos(a) * length / n, py + np.sin(a) * length / n * 0.8, a + bend / n
    mx, my = np.mean([p[0] for p in pts]), np.mean([p[1] for p in pts])
    for px, py in pts:
        on |= np.hypot(XX - x - px + mx, YY - y - py + my) <= r
    return on


def lay_strip(T, on, name, step, lit=1.9, dark=1.7, gap=1.0):
    """A strip in light from above: a dark gap under it, a lit upper edge, a shaded lower one."""
    under = shifted(on, 0, 1) & ~on
    T.put(under & (T.step >= 0), name, gap)
    T.put(on, name, step)
    T.lift(on & ~shifted(on, 0, 1), lit)
    T.lift(on & ~shifted(on, 0, -1) & shifted(on, 0, 1), -dark)


BEEF = ('pa_beef_fresh', 'pa_beef_half', 'pa_beef')


def dome(cx, base, wide, high, seed):
    """The outline of a heap: broad, uneven, a little lopsided."""
    u = (XX - cx) / (wide / 2.0)
    top = base - high * np.sqrt(np.clip(1 - np.abs(u) ** 2.2, 0, 1)) * (0.86 + 0.28 * vn(XX / 3.2, 0 * XX, 1.0, seed))
    return (np.abs(u) < 1) & (YY >= top) & (YY <= base + 0.6 - 1.2 * np.abs(u) ** 4)


def heap(T, cx, base, wide, high, seed, name, s, tone=4.0, thin=0.0, turns=0, cut=None, new=()):
    """A heap of thin curled strips: dark hollows first, then strips from the back to the front, each with a lit edge.
    turns: how often it has been turned; each turn lays every fourth strip another way, and after eight all lie as at first. cut: the share swept away at the left, with a ragged edge.
    new: ramps for fresh strips in the swept part, one for each quarter of them that has landed; None: not there yet."""
    keep = np.ones((N, N), bool) if cut is None else XX > cx - wide / 2.0 + cut * wide + 2.4 * (vn(YY / 2.0, 0 * XX, 1.0, 6) - 0.5)
    part = dome(cx, base, wide, high, seed)
    T.put(part & keep, name, 1.0)
    if new and new[-1]:
        T.put(part & ~keep, new[0], 1.0)
    rows = max(2, int(round(high / (2.1 * s ** 0.5))) + 1)
    for j in range(rows):
        q = j / (rows - 1.0)
        y = base - (high - 1.0) * (1 - q) - 0.4
        half = wide / 2.0 * np.sqrt(max(0.05, 1 - (1 - q) ** 2 * 0.92))
        n = max(1, int(round(2 * half / (4.3 * s))))
        for i in range(n):
            m = i + 7 * j
            sd = seed + (100 if (turns + m % 4) // 4 == 1 else 0)
            h1, h2, h3, h4 = (float(_hash(m, sd, z)) for z in (1, 2, 3, 4))
            x = cx - half + (i + 0.5 + 0.5 * (h1 - 0.5)) * 2 * half / n
            on = strip(x, y + (h2 - 0.5) * 1.2, (3.8 + 2.4 * h3) * s, (h4 - 0.5) * 1.5, (2.2 if h1 > 0.5 else -2.2) * (0.5 + h2 * 0.6), 0.72 + 0.16 * s - thin)
            mine = name
            if cut is not None and x < cx - wide / 2.0 + cut * wide:
                mine = new[(3 * m) % len(new)] if new else None
                if mine is None:
                    continue
            lay_strip(T, on, mine, tone + 1.5 * h2 + 0.5 * (1 - q), 1.9, 1.5, 0.8)


def slices(T, cx, base, wide, high, melt, s, seed=5, places=((-0.25, 0.80, 0.27), (0.22, 0.86, 0.27), (0.0, 0.50, 0.29))):
    """Pale cheese on a heap: slices with corners when just laid (melt 0), sagging over the steak in uneven tongues when melted (melt 1)."""
    for k, (dx, up, w) in enumerate(places):
        x0, half = cx + dx * wide, w * wide / 2.0
        u = (XX - x0) / half
        top = base - up * high + 1.3 * melt * u * u * s + 0.5 * u * (1 if k % 2 else -1) * s
        n = vn(XX / (1.5 * s), 0 * XX + 3 * k, 1.0, seed + k)
        run = (2.3 - 0.9 * melt) * s + melt * 5.2 * np.clip(n - 0.25, 0, 1) ** 1.4 * s
        on = (np.abs(u) <= 1) & (YY >= top - 0.5) & (YY < np.minimum(top - 0.5 + run, base))
        T.lift(shifted(on, 0, 1) & ~on, -1.8)
        T.put(on, 'pa_cheese', 7.4)
        T.lift(on & ~shifted(on, 0, 1), 1.0)
        T.lift(on & ~shifted(on, 0, -1), -1.7)


def onions(T, cx, base, wide, high, s, seed, turns=0):
    """A smaller heap of onion strips on their way from pale gold to brown, with a few strips of green pepper."""
    heap(T, cx, base, wide, high, seed, 'pa_onion', s, 2.9, 0.12, turns)
    for i, (dx, up, a, b) in enumerate(((-0.28, 0.35, -0.5, 1.0), (0.16, 0.66, 0.5, -1.0), (0.30, 0.12, -0.2, 0.8))):
        on = strip(cx + dx * wide, base - up * high, 3.6 * s, a, b, 0.62 + 0.1 * s)
        lay_strip(T, on, 'pa_greens', 4.6, 1.6, 1.4, 1.2)


def roll(T, cx, cy, long_, deep, tilt, fill, s, seed=2, bite=0.0, wrap=False):
    """A long roll split along its top and lying open side up, seen from above its front; its axis tilted by `tilt` radians. fill 0: empty, showing the crumb; in between: filled from its right end; 1: heaped with steak and cheese.
    bite: the share eaten from the left end; wrap: paper folded round its lower half."""
    before = T.copy()
    ca, sa = np.cos(tilt), np.sin(tilt)
    a, b = (XX - cx) * ca + (YY - cy) * sa, -(XX - cx) * sa + (YY - cy) * ca
    e = np.clip(np.abs(a) / (long_ / 2.0), 0, 1.2)
    half = deep / 2.0 * np.sqrt(np.clip(1 - e ** 3.6, 0, 1))
    body = (e < 1) & (np.abs(b) <= half + 0.2)
    v = b / np.maximum(half, 0.6)
    T.lift(shifted(body, 0, 1) & ~body & T.isa('pa_cloth_white', 'pa_griddle'), -1.2)
    T.put(body, 'pa_roll', whole(np.select([v < -0.55, v < 0.42, v < 0.72], [6.2, 7.6, 5.6], 4.2), 2))
    T.lift(body & (e > 0.86), -0.9)
    T.lift(body & (v > 0.42) & (v < 0.72) & (vn(a / 2.4 + 9, b * 0, 1.0, seed) > 0.62), 0.9)
    hollow = body & (e < 0.90) & (v > -0.62) & (v < 0.30)
    edge = (0.55 - 1.1 * fill) * long_                                                   # how far left the filling reaches
    if fill < 1:
        T.put(hollow, 'pa_dough', whole(5.6 + 1.8 * (v + 0.1) + 1.0 * (vn(a / 1.3, b / 0.9, 1.0, seed + 4) - 0.5), 2))
        T.put(hollow & (v < -0.62 + 2.2 / deep), 'pa_roll', 3.6)
        if not fill:
            return
    T.put(hollow & (a > edge), 'pa_beef', 1.2)
    n = int(long_ / (2.6 * s))
    for j in (0, 1, 2):
        for i in range(n):
            h = [float(_hash(i + 11 * j, seed, z)) for z in (1, 2, 3)]
            q = ((i + 0.5 + 0.3 * (h[0] - 0.5)) / n - 0.5) * long_ * 0.84
            if q < edge:
                continue
            rise = (-0.50 + 0.38 * j - 0.34 * (1 - (2 * q / long_) ** 2)) * deep / 2.0 * 1.25
            on = strip(cx + q * ca - rise * sa, cy + q * sa + rise * ca, 3.6 * s, (h[1] - 0.5) * 1.4 + tilt, 2.0 if h[2] > 0.5 else -2.0, 0.62 + 0.16 * s)
            if j == 2:                                                                   # the front row stays inside the crust
                on &= hollow
            lay_strip(T, on, 'pa_beef', 4.0 + 1.6 * h[1], 1.8, 1.5, 0.8)
    for i, (q, w, d) in enumerate(((-0.30, 0.15, 0.75), (-0.05, 0.17, 1.10), (0.24, 0.17, 0.62))):       # cheese that has run over the front crust
        c = q * long_
        if c < edge:
            continue
        u = (a - c) / (w * long_ / 1.6)
        top = -0.52 * deep + 0.8 * u * u - 0.3
        on = (np.abs(u) <= 1) & (b >= top) & (b <= top + 1.9 * s + d * deep * 0.52 * np.clip(1 - np.abs(u + 0.3 * (i - 1)) * 1.5, 0, 1))
        T.lift(shifted(on, 0, 1) & ~on, -1.4)
        T.put(on, 'pa_cheese', 7.4)
        T.lift(on & ~shifted(on, 0, 1), 1.0)
        T.lift(on & ~shifted(on, 0, -1), -1.6)
    if wrap:
        T.step[body & T.isa('pa_beef') & (T.step < 3.4)] = 3.4                          # in the paper a lone dark pixel would look like an eye
        on = (np.abs(a - 0.03 * long_) < long_ * 0.47 - 0.25 * np.abs(b)) & (b > -deep * 0.12 + 0.6 * np.cos(a * 0.9)) & (b < deep * 0.5 + 0.8)
        T.put(on, 'pa_cloth_white', 4.0)
        T.lift(on & ~shifted(on, 0, 1), 0.8)
        T.lift(on & ~shifted(on, 0, -1), -1.2)
        T.lift(on & (np.abs(a - long_ * 0.16 - b * 0.8) < 0.5), -0.8)                       # one fold
    if bite:
        gone = a < -long_ / 2.0 + bite * long_ + 0.9 * np.cos(b * 1.5)
        T.name[gone], T.step[gone] = before.name[gone], before.step[gone]


# ---- the cook's two hands

STEEL = 'pa_steel'
FIST = {True: ['..llll..',
               '.lssslll',
               'tlsllssl',
               'ttSsSslS',
               'tSsssssS',
               '.SssssS.',
               '..SSSS..'],
        False: ['.lll..',
                'tssll.',
                'tSslsl',
                'tsSssS',
                '.sssS.']}
PALM = {True: ['...l.l..',
               '.l.lslsl',
               '.lslslsl',
               'tsSsSsSl',
               'ttlssssS',
               '.tssssS.',
               '..ssSS..'],
        False: ['..l.l.',
                '.lslsl',
                'tsSsSl',
                'ttlssS',
                '.ssSS.']}
COOK, SLEEVE = 5.2, 2.2


def hand(T, kind, x, y, art, flip):
    """A hand round (x, y). As drawn it is the right one, its thumb to the left."""
    rows = (FIST if kind == 'fist' else PALM)[art]
    return T.sprite(rows, round(x) - len(rows[0]) // 2 + (1 if flip else 0), round(y) + len(rows) // 2, dict(s=('pa_skin', COOK), l=('pa_skin', COOK + 1.1), S=('pa_skin', COOK - 1.2), t=('pa_skin', COOK + 0.6)), flip)


def forearm(T, x, y, side, art, elbow=None):
    """The cook's forearm in a dark plum sleeve, from the wrist to the bottom edge. side: -1 the left arm, 1 the right one."""
    r = 2.8 if art else 2.2
    far = elbow or (x + side * (7 if art else 5), 69)
    y0 = y + (2 if art else 1)
    on = limb((x, y0), far, r * 0.9, r * 1.35) & (YY > y0 - 1)
    T.put(on, 'pa_cloth_plum', SLEEVE)
    T.lift(on & ~shifted(on, 1, 0), 0.7)
    T.lift(on & ~shifted(on, -1, 0), -0.7)
    wrist = limb((x, y0), far, r * 0.9, r * 1.35) & (YY <= y0 + (1 if art else 0)) & (YY > y0 - 1)
    T.put(wrist, 'pa_skin', COOK - 0.6)


def scraper(T, x, y, grip, art):
    """A broad steel scraper pushed straight ahead: a flat square-ended blade round (x, y), its front edge lit, and a handle from the middle of its back edge down to the hand on row `grip`."""
    x, y = int(round(x)), int(round(y))
    left, wide, deep, back = (x - 4, 8, 5, 2) if art else (x - 3, 7, 4, 1)                   # `back`: the handle's width
    top = y - (2 if art else 3)
    blade = box(left, top, left + wide - 1, top + deep - 1)
    T.put(box(left + (wide - back) // 2, top + deep, left + (wide - back) // 2 + back - 1, int(round(grip))), 'pa_timber', 7.4)
    T.lift(shifted(blade, 0, 1) & ~blade & T.isa('pa_griddle'), -1.0)
    T.put(blade, STEEL, 5.2)
    T.put(box(left, top, left + wide - 1, top), STEEL, 7.8)
    T.put(box(left, top + deep - 1, left + wide - 1, top + deep - 1), STEEL, 4.2)


# ---- the queue. Heads seen from the side are drawn facing right and used mirrored: the queue looks to the left, along the hatch

FRONT = {   # the first in the queue, seen from the front, in two sizes: the hat, then the face in each mood. The jaw tapers; a smile is a closed line with its corners up
    False: {'hat': ['...hghgh...',
                    '..ghghghG..',
                    '.hghghghgG.',
                    '.bbbbbbbbB.'],
            'look': ['.sllllllsS.',
                     '.slkllkssS.',
                     '.lllnlllsS.',
                     '.sllllllsS.',
                     '..slmmlsS..',
                     '...sllsS...'],
            'glad': ['.sllllllsS.',
                     '.slkllkssS.',
                     '.lnlnllnsS.',
                     '.slmllmlsS.',
                     '..slmmlsS..',
                     '...sllsS...'],
            'bliss': ['.sllllllsS.',
                      '.xxlllxxsS.',
                      '.lnlnllnsS.',
                      '.slmllmlsS.',
                      '..slmmlsS..',
                      '...sllsS...'],
            'chew': ['.sllllllsS.',
                     '.xxlllxxsS.',
                     '.lllnlnnsS.',
                     '.sllllnlsS.',
                     '..sllmmsS..',
                     '...sllsS...']},
    True: {'hat': ['....ghghg....',
                   '..hghghghgG..',
                   '.hghghghghGG.',
                   '.hghghghghgG.',
                   '.bbbbbbbbbbB.',
                   '.BBBBBBBBBBB.'],
           'look': ['.slddllddlsS.',
                    '.lllllllllsS.',
                    '.llkllllkssS.',
                    '.lllllllllsS.',
                    '.llllnnlllsS.',
                    '.sllllllllsS.',
                    '..sllmmllsS..',
                    '..sllllllsS..',
                    '...sllllsS...'],
           'glad': ['.sldlllldssS.',
                    '.lllllllllsS.',
                    '.llkllllkssS.',
                    '.lllllllllsS.',
                    '.lnllnnllnsS.',
                    '.sllmllmllsS.',
                    '..sllmmllsS..',
                    '..sllllllsS..',
                    '...sllllsS...'],
           'bliss': ['.sldlllldssS.',
                     '.lllllllllsS.',
                     '.lxxllllxxsS.',
                     '.xlllllllsxS.',
                     '.lnllnnllnsS.',
                     '.sllmllmllsS.',
                     '..sllmmllsS..',
                     '..sllllllsS..',
                     '...sllllsS...'],
           'chew': ['.sldlllldssS.',
                    '.lllllllllsS.',
                    '.lxxllllxxsS.',
                    '.xlllllllsxS.',
                    '.llllnnllnnS.',
                    '.sllllllnnsS.',
                    '..slllmmlsS..',
                    '..sllllllsS..',
                    '...sllllsS...']}}
SIDE = {   # rows of the face: forehead and chin nearly on one column, the nose one pixel ahead of them
    11: {'on': ['.rrrsslll..',
                '.rrrssldl..',
                '.rrEssskl..',
                '..rEslllln.',
                '..rssslll..',
                '..Sssslmm..',
                '...Ssslll..',
                '....Sssl...'],
         'glad': ['.rrrssldl..',
                  '.rrrsslll..',
                  '.rrEssskl..',
                  '..rEslllln.',
                  '..rsssmll..',
                  '..Sssssmm..',
                  '...Ssslll..',
                  '....Sssl...'],
         'wide': ['.rrrssldl..',
                  '.rrrsslll..',
                  '.rrEssskl..',
                  '..rEslllln.',
                  '..rssslll..',
                  '..Ssssslx..',
                  '...Ssslll..',
                  '....Sssl...'],
         'sigh': ['.rrrsslll..',
                  '.rrrsslll..',
                  '.rrEsxxll..',
                  '..rEslllln.',
                  '..rssslll..',
                  '..Ssssslx..',
                  '...Ssslll..',
                  '....Sssl...']},
    9: {'on': ['.rrsslll..',
                '.rrEsskl..',
                '..rssslln.',
                '..Sssslm..',
                '...Sssll..',
                '...Ssss...'],
         'glad': ['.rrsslll..',
                  '.rrEslkl..',
                  '..rssmlln.',
                  '..Ssssmm..',
                  '...Sssll..',
                  '...Ssss...'],
         'wide': ['.rrsslll..',
                  '.rrEsskl..',
                  '..rssslln.',
                  '..Sssslx..',
                  '...Sssll..',
                  '...Ssss...'],
         'sigh': ['.rrsslll..',
                  '.rrEsxxl..',
                  '..rssslln.',
                  '..Sssslx..',
                  '...Sssll..',
                  '...Ssss...']},
    8: {'on': ['.rsslll.',
                '.rEsskl.',
                '..ssslln',
                '..Ssslm.',
                '...Ssl..'],
         'glad': ['.rsslll.',
                  '.rEslkl.',
                  '..ssmlln',
                  '..Sssmm.',
                  '...Ssl..'],
         'sigh': ['.rsslll.',
                  '.rEsxxl.',
                  '..ssslln',
                  '..Ssslx.',
                  '...Ssl..']},
    7: {'on': ['Esssl.',
                'Esskl.',
                '.sslln',
                '.Sslm.'],
         'glad': ['Esssl.',
                  'Elskl.',
                  '.smlln',
                  '.Ssmm.'],
         'sigh': ['Esssl.',
                  'Esxxl.',
                  '.sslln',
                  '.Sslx.']}}
HAT = {   # knitted hats for the profiles, the band no wider than the head. b: a slouch that sags at the back; c: a soft crown with a bobble; d: a small ribbed one
    ('b', 11): ['..uuvv.....',
                '.uuvvvvv...',
                'uuvvvvvvG..',
                'vGbbbbbbB..',
                '.GBBBBBBB..'],
    ('b', 9): ['..uuvv....',
               '.uuvvvvG..',
               'vGbbbbbB..',
               '.GBBBBBB..'],
    ('c', 9): ['...oo.....',
               '...Oo.....',
               '..uuvvv...',
               '.uuuvvvG..',
               '.bbbbbbB..'],
    ('c', 8): ['...oo...',
               '..uvvv..',
               '.uuvvvG.',
               '.bbbbbB.'],
    ('d', 8): ['..ghgh..',
               '.ghghgG.',
               '.bbbbbb.'],
    ('d', 7): ['.ghg..',
               'ghghG.',
               'bbbbb.']}
WHO = {   # skin, hair, hat (and its band and bobble, if of another wool), coat, scarf
    'a': dict(skin=4.6, hair=('pa_hair', 1.0), hat=('pa_cloth_teal', 4.2), coat=('pa_cloth_yellow', 4.4), scarf=('pa_cloth_plum', 4.0), mitt=('pa_cloth_teal', 5.2)),
    'b': dict(skin=8.0, hair=('pa_hair', 8.6), hat=('pa_cloth_rust', 3.8), band=('pa_cloth_rust', 5.8), coat=('pa_cloth_green', 3.8), scarf=('pa_wool', 6.0), mitt=('pa_cloth_rust', 5.6)),
    'c': dict(skin=3.0, hair=('pa_hair', 1.6), hat=('pa_wool', 7.0), band=('pa_paint_blue', 5.4), coat=('pa_paint_blue', 4.0), scarf=('pa_cloth_red', 4.6), mitt=('pa_wool', 6.0)),
    'd': dict(skin=6.4, hair=('pa_hair', 3.4), hat=('pa_cloth_plum', 5.2), coat=('pa_cloth_red', 4.4), scarf=('pa_cloth_teal', 5.0), mitt=('pa_cloth_plum', 5.0)),
}


def ink(who):
    W = WHO[who]
    s, (hn, hs) = W['skin'], W['hat']
    bn, bs = W.get('band', (hn, hs + 1.0))
    return dict(s=('pa_skin', s), l=('pa_skin', s + 0.9), S=('pa_skin', s - 0.9), E=('pa_skin', s + 0.3), n=('pa_skin', s + 1.4), c=('pa_skin', s + 0.5), m=('pa_skin', s - 1.6), d=('pa_skin', s - 1.2), x=('pa_skin', max(0.2, s - 2.9)),
                k=('pa_hair', 0.0), r=W['hair'], h=(hn, hs), g=(hn, hs + 1.2), G=(hn, hs - 1.3), u=(hn, hs + 0.8), v=(hn, hs), b=(bn, bs), B=(bn, bs - 1.0), o=(bn, bs + 0.4), O=(bn, bs - 0.6))


def head(T, who, rows, mood, x, chin, flip=True):
    """A head with its hat; x: its left column, chin: its last row. The front view does not turn."""
    F = FRONT[rows == 'art'] if rows in ('art', 'face') else SIDE[rows]
    hat = [''.join('gh'[i % 2] if c in 'gh' else c for i, c in enumerate(r)) for r in (HAT[who, rows] if rows in SIDE else F['hat'])]              # upright ribs
    T.sprite(hat + F[mood], x, chin, ink(who), flip and rows not in ('art', 'face'))


def coat(T, who, cx, top, half, foot, lean=0):
    """A thick coat seen from the counter up: round shoulders, a quilted seam or two, a scarf at the neck. cx: its middle, top: the row of the neck, foot: its last row."""
    name, st = WHO[who]['coat']
    mid = cx + lean
    on = poly([(mid - half * 0.45, top), (mid + half * 0.45 + 1, top), (mid + half * 0.86 + 1, top + 1.6), (cx + half + 1, top + 4.5), (cx + half + 1.4, foot + 1), (cx - half - 0.4, foot + 1), (cx - half, top + 4.5), (mid - half * 0.86, top + 1.6)])
    T.put(on, name, st)
    T.lift(on & ~shifted(on, 0, 1), 1.0)
    T.lift(on & (XX > cx + half * 0.45), -0.9)
    T.lift(on & ~shifted(on, -1, 0), -0.8)
    for r in range(int(top) + 5, foot + 1, 4):                                     # quilting: a soft seam that sags a little
        T.lift(on & (YY == np.round(r + 0.6 * np.cos((XX - cx) / half * 1.5))), -0.8)
    sn, ss = WHO[who]['scarf']
    sc = on & (YY <= top + 1) & (np.abs(XX - mid - 0.5) <= half * 0.52 + 0.6)
    T.put(sc, sn, ss)
    T.lift(sc & (YY >= top + 1), -1.0)
    return on


MITT = {True: ['.gg.', 'gghh', 'hhhG', '.hG.'], False: ['gg.', 'ghh', 'hhG']}


def mitt(T, who, x, y, art, shoulder=None):
    """A mitten round (x, y), and the sleeve that leads to it from the shoulder."""
    if shoulder:
        name, st = WHO[who]['coat']
        r = 1.9 if art else 1.5
        on = limb(shoulder, (x, y + 0.6), r * 1.15, r)
        T.put(on, name, st + 0.3)
        T.lift(on & ~shifted(on, 0, 1), 0.9)
        T.lift(on & ~shifted(on, 0, -1), -1.2)
    n, s = WHO[who]['mitt']
    rows = MITT[art]
    T.sprite(rows, round(x) - len(rows[0]) // 2, round(y) + len(rows) // 2, dict(g=(n, s + 1.0), h=(n, s), G=(n, s - 1.2)))


# ---- the plan of each version, and what everybody does pose by pose

# iron: the griddle's back and front row; pile: the heap's middle column, foot row, width and height; roll: left column and foot row of the open roll; onions: left column, top row, width, depth
PLAN = {True: dict(iron=(31, 63), sill=28, pile=(38, 53, 30, 14), roll=(12, 42, 24, 11, -0.16), onions=(57, 46, 15, 9), s=1.3, roof=9,
                   queue=dict(a=dict(rows='art', x=5, chin=20, half=10, cx=11), b=dict(rows=11, x=27, chin=19, half=7, cx=32), c=dict(rows=9, x=42, chin=17, half=5.5, cx=46), d=dict(rows=8, x=52, chin=18, half=4.5, cx=55))),
        False: dict(iron=(45, 63), sill=43, pile=(36, 58, 22, 10), roll=(10, 53, 19, 8, -0.14), onions=(56, 55, 14, 7), s=1.0, roof=27,
                    queue=dict(a=dict(rows='face', x=5, chin=37, half=8, cx=10), b=dict(rows=9, x=25, chin=37, half=6, cx=29), c=dict(rows=8, x=39, chin=37, half=4.5, cx=42), d=dict(rows=7, x=49, chin=36, half=3.5, cx=51)))}
NIGHT = {True: [(0, 1.2), (8, 2.6), (18, 4.0), (28, 4.6)], False: [(0, 0.8), (14, 1.6), (27, 3.4), (43, 4.4)]}


def street(T, art):
    """Night over the street: a snowy kerb, low brick fronts with snow on the roofs, a lamp at the right."""
    r, sill = PLAN[art]['roof'], PLAN[art]['sill']
    T.put(YY <= sill, 'pa_night', whole(sky_steps(NIGHT[art], YY), 4))
    for x, y in ((3, 4), (8, 11), (57, 3), (61, 9), (5, 19)) + (((24, 3), (40, 5), (47, 2)) if art else ()):
        if y < r - 1:
            T.dot(x, y, 'pa_night', 7.6)
    # fronts across the street: left column, roof row, right column, lamps: (column, row, width, height)
    fronts = [(0, r + 1, 9, ()), (10, r - 1, 24, ((19, 5, 4, 5),)), (25, r + 1, 40, ()), (41, r, 63, ())]
    foot = r + (13 if art else 13)
    for i, (a, top, b, lit) in enumerate(fronts):
        T.put(box(a, top, b, foot), 'pa_brickshade', whole(1.6 + 0.35 * (i % 2) + 0.5 * vn(XX / 3.0, YY / 1.5, 1.0, 9 + i), 2))
        T.put(box(a, top, b, top), 'pa_nightsnow', 6.0)
        T.put(box(a + 1, top - 1, b - 2 - i, top - 1), 'pa_nightsnow', 5.0)
        T.lift(box(b, top + 1, b, foot), -0.8)
        for x, dy, w, h in lit:
            T.put(box(x, top + dy, x + w - 1, top + dy + h - 1), 'pa_window', 5.4)
            T.put(box(x, top + dy, x + w - 1, top + dy), 'pa_window', 4.0)
            T.put(box(x + 1, top + dy, x + 1, top + dy + h - 1), 'pa_window', 2.4)                       # one sash bar, off the middle
            T.put(box(x - 1, top + dy + h, x + w, top + dy + h), 'pa_nightsnow', 5.6)
    snow = (YY > foot) & (YY <= sill)
    T.put(snow, 'pa_nightsnow', whole(4.4 + 0.8 * (vn(XX / 6.0, YY / 1.5, 1.0, 4) - 0.5) + 1.6 * np.exp(-((XX - 61) / 9.0) ** 2), 4))
    T.put(snow & (YY == foot + 1), 'pa_nightsnow', 6.2)
    T.put(snow & (np.hypot((XX - 60) / 1.6, YY - sill + 2) < 5), 'pa_lampsnow', whole(5.0 - 0.5 * np.hypot((XX - 60) / 1.6, YY - sill + 2), 4))


def lamppost(T, art):
    """The street lamp at the right edge, with its soft round of light on the air."""
    r = PLAN[art]['roof']
    x, y = 61, (4 if art else 14)
    d = np.hypot(XX - x, (YY - y - 1) * 0.9)
    sky_ = T.isa('pa_night')
    T.lift(sky_ & (d < 10), 2.4 * np.clip(1 - d / 10.0, 0, 1))
    T.put(box(x, y + 3, x, r + 15), 'pa_shutter_black', 2.6)
    T.put(box(x - 1, y - 1, x + 1, y - 1), 'pa_shutter_black', 2.0)
    T.put(box(x - 1, y, x + 1, y + 2), 'pa_lamp', 7.6)
    T.put(box(x, y, x, y + 1), 'pa_lamp', 9.4)


def counter(T, art):
    """The hatch: a warm lit sill, thin posts, and the black griddle with its sheen."""
    P = PLAN[art]
    top, front = P['iron']
    c = P['sill']
    T.put(box(0, c, 63, c), 'pa_tin', 6.4)
    T.put(box(0, c + 1, 63, top - 1), 'pa_tin', 3.4)
    T.put(YY >= top, 'pa_griddle', 1.5)
    px, py, w, h = P['pile']
    sheen = np.exp(-((XX - px) / (w * 0.95)) ** 2 - ((YY - py + h * 0.2) / (h * 1.1)) ** 2)
    st = 1.5 + 2.0 * sheen + 1.1 * (vn((XX + 0.8 * YY) / 9.0, (YY - 0.2 * XX) / 2.6, 1.0, 17) - 0.5)
    T.put(YY >= top, 'pa_griddle', whole(st, 2))
    T.put(YY == top, 'pa_griddle', 3.6)


STILL = {}


def still(art):
    if art not in STILL:
        T = Tones()
        street(T, art)
        lamppost(T, art)
        T.put(box(0, 0, 63, 1), 'pa_timber', 2.6)
        T.put(box(0, 2, 63, 2), 'pa_timber', 4.4)
        STILL[art] = T
    return STILL[art]


def flakes(p, art):
    """Snow in the air at a pose: (column, row, near). Near flakes fall two rows a pose, far ones one, so each is back in its place after 32 poses."""
    out = []
    for i in range(20):
        close = i % 4 == 0
        x, y = 64 * float(_hash(i, 1, 90)), 64 * float(_hash(i, 2, 90))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def light(T, x, y):
    """L* of what is painted at a pixel."""
    c = np.array(rgb(pk.shade(T.names[T.name[y, x]], float(T.step[y, x]))), float) / 255
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(v) - 16


def flake(T, x, y, close):
    """A far flake is at most 19 L* lighter than what lies behind it; a near one is pale."""
    T.dot(x, y, 'pa_nightsnow', 9.0 if close else min(8.4, float(np.interp(light(T, x, y) + 18.5, [22, 29, 36, 44, 52, 59, 66, 72, 78], np.linspace(3, 9, 9)))))


# ---- the queue's part of the story

def table(*runs):
    """A list of 32, one for each pose, from (first pose, value) runs."""
    out = []
    for (a, v), (b, _) in zip(runs, runs[1:] + ((BEATS, None),)):
        out += [v] * (b - a)
    return out


MOOD = dict(a=table((0, 'look'), (7, 'glad'), (10, 'look'), (11, 'chew'), (13, 'bliss'), (15, 'chew'), (16, 'bliss'), (18, 'chew'), (20, 'bliss'), (22, 'chew'), (24, 'bliss'), (25, 'glad'), (30, 'look')),
            b=table((0, 'on'), (14, 'wide'), (21, 'on'), (23, 'glad'), (26, 'sigh'), (31, 'on')),
            c=table((0, 'on'), (23, 'glad'), (27, 'sigh')),
            d=table((0, 'on'), (24, 'glad'), (28, 'sigh')))
SHIFT = dict(b=table((0, (0, 0)), (13, (-1, 0)), (14, (-3, 0)), (15, (-4, 1)), (19, (-3, 0)), (20, (-2, 0)), (21, (-1, 0)), (26, (0, 1)), (31, (0, 0))),      # leans round to look; a hopeful step; the shoulders drop
             c=table((0, (0, 0)), (16, (0, -1)), (20, (0, 0))),
             d=table((0, (0, 0))))
SIGH = dict(b=26, c=27, d=28)
EATEN = table((0, None), (10, 0.0), (13, 0.30), (20, 0.60), (24, None))                  # the share of the cheesesteak gone while the first one has it
DIP = table((0, 0), (11, 2), (12, 3), (13, 0), (18, 1), (19, 3), (20, 0), (22, 1), (23, 2), (24, 0), (26, -1), (27, 0))            # the head bends to it to bite; a little hop with "another!"


def first(T, art, p):
    """The first in the queue: takes it, eats it there and then, eyes shut, and holds up a mitten for another."""
    q, sill = PLAN[art]['queue']['a'], PLAN[art]['sill']
    z = 1.0 if art else 0.76
    cx, chin = q['cx'], q['chin']
    dip = DIP[p] if art else {-1: 0, 2: 1, 3: 2}.get(DIP[p], 0)
    coat(T, 'a', cx, chin, q['half'], sill - 1)
    head(T, 'a', q['rows'], MOOD['a'][p], q['x'], chin + dip)
    low = sill - 1
    left, right = (cx - q['half'] * 0.72, chin + 4 * z), (cx + q['half'] * 0.80, chin + 4 * z)
    if EATEN[p] is not None:
        long_, deep = HELD[art]
        x, y = held_at(art)
        roll(T, x, y, long_, deep, -0.06, 1, 0.9 if art else 0.8, 2, EATEN[p], True)
        for u, sh in ((-0.30 + 0.6 * EATEN[p], left), (0.44, right)):
            mitt(T, 'a', x + u * long_ + 0.5, y + deep * 0.36, art, sh)
    elif 7 <= p <= 9:
        for d, sh in ((-1, left), (1, right)):
            mitt(T, 'a', cx + d * 7.5 * z, low - 2, art, sh)
    elif 25 <= p <= 29:
        mitt(T, 'a', cx - 4 * z, low, art)
        mitt(T, 'a', cx + 10.5 * z, chin - (5, 7, 7, 5, 2)[p - 25] * z, art, right)
    else:
        for d in (-1, 1):
            mitt(T, 'a', cx + d * 3.6 * z, low, art)


HELD = {True: (16, 8), False: (12, 6)}


def held_at(art):
    q = PLAN[art]['queue']['a']
    return q['cx'] + 0.5, q['chin'] + (4.2 if art else 4.0)


def queue(T, art, p):
    Q, sill = PLAN[art]['queue'], PLAN[art]['sill']
    for who in 'dcb':
        q = Q[who]
        dx, dy = SHIFT[who][p]
        if not art:
            dx, dy = int(round(dx * 0.75)), min(dy, 0) if who != 'b' else 0
        coat(T, who, q['cx'], q['chin'] + max(dy, 0), q['half'], sill - 1, dx)
        head(T, who, q['rows'], MOOD[who][p], q['x'] + dx, q['chin'] + dy)


def puff(im, x, y, age, art, keep):
    """A breath in the cold: at age 0 small and white at the lips, then wider and thinner as it drifts off to the left."""
    if not 0 <= age <= 4:
        return
    k = 1.0 if art else 0.8
    r = (1.1, 1.8, 2.3, 2.6, 2.8)[age] * k
    much = (0.75, 0.70, 0.50, 0.30, 0.14)[age]
    x, y = x - (0.5 + 1.1 * age) * k, y - 0.9 * age * k
    d = np.hypot((XX - x) / 1.25, YY - y) + 0.7 * (vn(XX / 1.6, YY / 1.4, 1.0, 40 + age) - 0.5)
    a = much * np.clip((r - d) / 1.2, 0, 1)
    a[keep] = 0
    if not art:
        a[YY < 29] = 0
    im += (colours('pa_steam', 6.5 + 0 * XX) - im) * a[..., None]


def steam(im, p, x, foot, high, half, seed_, much, keep, top):
    """A soft curl of steam over (x, foot) that climbs by whole periods, so that it closes with the loop; it stays off the pixels in `keep`."""
    up = foot - YY
    n = pvn((YY + 12 * p / BEATS) / 4.0, (XX - x + 0.4 * up) / 2.4 + 20, 3, seed_)
    mid = x + 1.3 * np.sin(up / 2.6 + 2 * np.pi * p / BEATS + seed_)
    a = np.exp(-((XX - mid) / (half + 0.10 * np.clip(up, 0, 20))) ** 2) * (0.25 + 1.1 * n) * np.clip((up + 1) / 1.5, 0, 1) * np.clip((high - up) / (high * 0.6), 0, 1)
    a = np.round(np.clip(a * much, 0, 0.7) * 8) / 8
    a[(up < 0) | (YY < top) | keep] = 0
    im += (colours('pa_steam', 6.5 + 0 * XX) - im) * a[..., None]


# ---- the cook's part. Places are given in the art's pixels; `at` carries them to the face's smaller griddle

def at(art, x, y):
    return (x, y) if art else (35 + (x - 37) * 0.745, 58 + (y - 53) * 0.72)


# the left hand, pose by pose: (what, x, y): 'tool' the scraper's blade at (x, y); 'roll' the full roll's middle; 'new' how far the next roll still has to slide; 'steak', 'cheese' and 'bare' the hand itself; None: out of the picture
LEFT = table((0, ('tool', 30, 51)), (2, ('tool', 24, 58)), (3, ('to', 0, 0)), (4, ('roll', 0, 0)), (10, ('back', 1.2, 0)), (11, ('back', 3, 0)), (12, None),
             (13, ('new', -18, 0)), (14, ('new', -11, 0)), (15, ('new', -5, 0)), (16, ('new', 0, 0)), (17, ('steak', 21, 59)), (18, ('steak', 26, 51)), (19, ('bare', 26, 51)), (20, ('bare', 23, 58)), (21, None),
             (22, ('cheese', 24, 58)), (23, ('cheese', 28, 51)), (24, ('bare', 28, 52)), (25, ('bare', 25, 59)), (26, ('tool', 24, 57)), (27, ('tool', 28, 52)), (28, ('load', 26.5, 50)), (29, ('load', 24, 48.5)), (30, ('tool', 22.5, 48.5)), (31, ('tool', 24, 49)))
RIGHT = table((0, (48, 52)), (2, (47, 51)), (12, (46, 50)), (21, (48, 52)))
TURNS = table((0, 0), (1, 1), (2, 2), (10, 3), (11, 4), (12, 5), (13, 6), (17, 7), (19, 8))        # how often the heap has been turned
F_, H_, B_ = 'pa_beef_fresh', 'pa_beef_half', 'pa_beef'
NEW = table((0, ()), (19, (F_, None, F_, None)), (20, (F_, F_, F_, F_)), (21, (H_, F_, H_, F_)), (22, (H_, H_, H_, H_)), (24, (B_, H_, B_, H_)), (25, (B_, B_, B_, B_)), (28, (B_, None, B_, None)), (29, ()))       # fresh steak in the swept part, browning
CHEESE = ((-0.27, 0.78, 0.27), (0.20, 0.90, 0.30), (-0.02, 0.60, 0.27))


def cook(T, art, p):
    """The heap, the roll and the cook's two hands at a pose."""
    P = PLAN[art]
    s = P['s']
    x, y, w, h = P['pile']
    rx, ry, rl, rd, rt = P['roll']
    onions(T, *P['onions'], s, 3, 0)
    act = LEFT[p]
    if p <= 3 or p >= 17:                                                                # the roll on the iron
        roll(T, rx, ry, rl, rd, rt, 1 if p <= 3 else {30: 0.4, 31: 0.75}.get(p, 0), s, 2, 0, p == 3)
    heap(T, x, y, w, h, 1, 'pa_beef', s, turns=TURNS[p] % 8, cut=0.25, new=NEW[p])
    melt = 1.0 if p < 20 else float(np.clip((p - 24) / 3.0, 0, 1))
    left = CHEESE[1:] if p < 12 else CHEESE[1:2] if p < 14 else () if p < 24 else CHEESE[1:] if p == 24 or p >= 28 else CHEESE
    slices(T, x, y, w, h, melt, s, 5, left)
    # the right hand and its scraper
    bx, by = at(art, *RIGHT[p])
    gx, gy = bx, by + (8.5 if art else 4.5)
    scraper(T, bx, by, gy, art)
    forearm(T, gx, gy, 1, art)
    hand(T, 'fist', gx, gy, art, False)
    if act is None:
        return
    what, ax, ay = act
    if what == 'new':                                                                    # the next roll slides in along the iron, pushed from the left
        ax *= s / 1.3
        hx, hy = rx - rl * 0.42 + ax, ry + rd * 0.55
        roll(T, rx + ax, ry, rl, rd, rt, 0, s)
        forearm(T, hx, hy, -1, art, (hx - 12 * s, hy + 12 * s))
        hand(T, 'palm', hx, hy, art, True)
        return
    hl, hd = HELD[art]
    ex, ey = held_at(art)
    if what in ('to', 'back'):                                                           # empty, on its way to the roll or back from the hatch
        ax, ay = (rx - 3, ry + rd * 0.62 + 7 * s) if what == 'to' else (ex - 1 - 2.0 * ax, ey + hd * 0.62 + (7.5 if art else 5.0) * ax)
    else:
        ax, ay = at(art, ax, ay)
    if what == 'roll':
        q = (0.06, 0.2, 0.38, 0.57, 0.77, 0.92)[p - 4]
        q2 = q * q * 0.35 + q * 0.65
        ax, ay = rx + (ex - rx) * q2, ry + (ey - ry) * q2 - 0.5
        roll(T, ax, ay, rl + (hl - rl) * q, rd + (hd - rd) * q, rt * (1 - q), 1, s + ((0.9 if art else 0.8) - s) * q, 2, 0, True)
        hx, hy = ax - 1, ay + (rd + (hd - rd) * q) * 0.62
        forearm(T, hx, hy, -1, art, (hx - 12 * s, 70))
        hand(T, 'palm', hx, hy, art, True)
        return
    if what in ('tool', 'load'):
        gx, gy = ax, ay + (8.5 if art else 4.5)
        scraper(T, ax, ay, gy, art)
        if what == 'load':
            heap(T, ax + 0.5, ay - (3.0 if art else 3.6), 10 * s, 4.4 * s, 21, 'pa_beef', s)
            slices(T, ax + 0.5, ay - (3.0 if art else 3.6), 10 * s, 4.4 * s, 1.0, s, 9, ((0.0, 0.95, 0.62),))
        forearm(T, gx, gy, -1, art)
        hand(T, 'fist', gx, gy, art, True)
        return
    forearm(T, ax, ay, -1, art, (ax - 12 * s, 70) if p < 17 else None)
    if what == 'steak':
        heap(T, ax + 1.5 * s, ay - 1.4 * s, 9 * s, 4.4 * s, 23, 'pa_beef_fresh', s, 3.6)
    if what == 'cheese':
        slices(T, ax + 1 * s, ay - 1 * s, 12 * s, 5 * s, 0.0, s, 7, ((-0.1, 0.9, 0.55), (0.14, 0.5, 0.55)))
    hand(T, 'palm', ax, ay + 1, art, True)


def sizzle(T, art, p):
    """Beads of hot fat round the heap: each brightens and fades slowly, once in sixteen poses."""
    x, y, w, h = PLAN[art]['pile']
    for i, (dx, dy) in enumerate(((-0.52, 0.30), (-0.30, 0.42), (0.06, 0.30), (0.34, 0.40), (0.60, 0.10), (-0.60, -0.30), (0.50, -0.75), (-0.05, 0.55), (0.72, 0.42))):
        X, Y = int(round(x + dx * w)), int(round(y + dy * h))
        if 0 <= X < 63 and 0 <= Y < N and T.names[T.name[Y, X]] == 'pa_griddle':
            v = 0.5 - 0.5 * np.cos(2 * np.pi * ((p + 5 * i) % 16) / 16.0)
            T.dot(X, Y, 'pa_griddle', 3.0 + 5.0 * v * v)
            if i % 2 == 0 and T.names[T.name[Y, X + 1]] == 'pa_griddle':
                T.dot(X + 1, Y, 'pa_griddle', 2.6 + 2.6 * v * v)


def scene(p, art):
    """The picture at a pose."""
    P = PLAN[art]
    T = still(art).copy()
    for f in flakes(p, art):
        if 3 <= f[1] < P['sill'] and T.names[T.name[f[1], f[0]]] != 'pa_lamp':
            flake(T, *f)
    queue(T, art, p)
    first(T, art, p)
    faces = T.isa('pa_skin', 'pa_hair', *[W[k][0] for W in WHO.values() for k in ('hat', 'band') if k in W]) & (YY < P['queue']['b']['chin'] + 1)
    counter(T, art)
    sizzle(T, art, p)
    cook(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    x, y, w, h = P['pile']
    top = 3 if art else 28
    steam(im, p, x + 0.12 * w, y - h, 20 if art else 14, 1.9 * P['s'], 3, 0.62, faces, top)
    if p <= 2 or p == 31:
        steam(im, p, P['roll'][0] + 4, P['roll'][1] - P['roll'][3] * 0.6, 10 if art else 8, 1.5, 8, 0.6 if p <= 2 else 0.3, faces, top)
    for who, t in SIGH.items():
        q = P['queue'][who]
        puff(im, q['x'] - 0.5, q['chin'] - (2 if art else 1), (p - t) % BEATS, art, faces)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('pa_night', s)) for y, s in NIGHT[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
