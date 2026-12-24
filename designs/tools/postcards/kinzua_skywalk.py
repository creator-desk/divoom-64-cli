"""kinzua-skywalk: a railed walkway on tall iron towers stops in the air over a snowy Pennsylvania valley, and three walkers disagree about its glass floor; on a 64x64 LED panel.

The picture. We look from the valley's shoulder straight at the side of the old viaduct. Rust-brown towers carry a level deck in from the right; it ends in a closed platform with three glass panes. Behind lie blue ridges, bare woods and a slope of open snow that faces us and the morning sun.
The deck's shadow lies across that slope, and the people's shadows stand on it; the sun comes through the panes and lands there as a pale patch. In front, two of the towers the storm of 2003 brought down lie on their sides, partly under the snow.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A child jumps for joy on the glass. The grown-up holds the rail post, reaches one toe onto the glass and takes it back. The child fetches the grown-up by the hand and they shuffle out together; the grown-up even waves, and the dog comes up to sniff the edge.
Then the grown-up looks down and hurries backwards to the post, the dog backs off too and sits, and the child has the glass to itself again. Their shadows far below do all of it with them.

How the loop closes. Nobody leaves and nobody is swapped: every walk out is walked back in view, and the last six poses rest in the pose of frame 0.

The face. The deck lies 20 rows lower than in the art, so that clock and date stand on plain deep blue sky with the light text pair; nobody rises above row 28 between columns 10 and 54. The slope, the shadow and the fallen iron are laid out again for the 23 rows below the deck. The art gives those rows to the height of the towers.

Facts, from written sources (Wikipedia on the bridge and on the state park, and the state's own history page). The viaduct was built in 1882 and again in steel in 1900, 625 m long and 92 m high at most. A tornado in July 2003 blew down eleven of its twenty towers; they still lie in the valley.
Since 2011 a walkway on six of the towers left standing leads to an observation deck about 69 m up, with a partly glass floor.

Where it departs from them. Two towers show instead of six. Seen square from the side the real towers are narrower against their height; here each one steps out alike on both sides. People stand about eleven times too tall against the towers, so that they can be read; the small hemlocks at the foot of the woods give the true scale.
The rail is drawn on the far side of the deck only, since the near one would cut through everybody. The shadow falls on the slope at the size of what casts it.

New here: the ramps pa_coldsky and pa_farwood; `tower`, `stroke`, `fallen` and `cast`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kinzua-skywalk'
FRAMES, SPEED = 48, 200
META = {"title": "Kinzua Skywalk", "category": "creative",
        "description": "High above a snowy Pennsylvania valley, the Kinzua Skywalk ends in a glass floor. The child jumps on it, the grown-up tries one toe, the dog would rather not. "
                       "#pennsylvania #winter #pixelart"}
# the series' light text pair: the clear winter sky overhead is deep blue
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- from the opener, unchanged
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'pa_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'pa_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'pa_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'pa_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'pa_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- new here
    'pa_coldsky': pk.make_ramp(['#163A7C', '#28569A', '#4E84C0', '#8CBADC', '#CFE0E2', '#FAEBCF']),
    'pa_farwood': pk.make_ramp(['#2A3F6C', '#46608E', '#6E89B0', '#9CB2CA', '#C8D2D8', '#EEE8DA']),
})
FINE = ('pa_snow', 'pa_coldsky', 'pa_farwood')   # quarter steps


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




# ---- the plan of each version. A long lens from the side, so the deck lies on one row and all towers are alike.

# deck: the row of the walking surface; tip: the first column of the platform; glass: first and last column of the glass panes; post: the rail post beside them; axes: the middles of the towers and the row each stands on;
# cast: how far left and down on the far slope the deck's shadow falls; sky: (row, step); far, mid, wood: the skylines behind; edge: where the woods end and the open snow begins; bay: rows between two level bars
PLAN = {
    True: dict(deck=18, tip=17, glass=(20, 30), post=31, axes=((39, 57), (54, 52), (69, 47)), top=2.6, spread=0.085, bay=7, cast=(-15, 20), sky=[(0, 0.2), (8, 1.4), (15, 3.6), (22, 6.4)],
               far=[(0, 21), (9, 19), (20, 21), (33, 18), (47, 20), (63, 17)], mid=[(0, 23), (12, 25), (26, 24), (40, 22), (52, 23), (63, 20)], wood=[(0, 26), (10, 27), (24, 26), (40, 25), (63, 23)], edge=[(0, 29), (12, 29), (24, 28), (40, 30), (63, 28)]),
    False: dict(deck=38, tip=17, glass=(20, 30), post=31, axes=((39, 61), (54, 58), (69, 55)), top=2.6, spread=0.085, bay=6, cast=(-15, 15), sky=[(0, 0.6), (14, 1.2), (25, 2.0), (32, 4.0), (38, 6.0)],
                far=[(0, 37), (9, 35), (20, 37), (33, 35), (47, 36), (63, 33)], mid=[(0, 39), (12, 40), (26, 39), (40, 38), (52, 39), (63, 36)], wood=[(0, 41), (10, 42), (24, 41), (40, 41), (63, 39)], edge=[(0, 43), (12, 43), (24, 43), (40, 44), (63, 43)]),
}


def sky(T, art):
    T.put(YY >= 0, 'pa_coldsky', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def hills(T, art):
    """Two wooded ridges, paler with distance, and the woods at the head of the open slope: broad soft masses, dark hemlocks in the folds."""
    P = PLAN[art]
    far = curve(P['far'], XX) - 0.8 * vn(XX / 3.0, 0 * XX, 1.0, 3)
    T.put(YY >= far, 'pa_farwood', whole(6.2 + 1.2 * (vn((XX + YY) / 5.0, YY / 2.0, 1.0, 5) - 0.5), 2))
    mid = curve(P['mid'], XX) - 1.2 * vn(XX / 2.6, 0 * XX, 1.0, 7)
    T.put(YY >= mid, 'pa_farwood', whole(4.2 + 1.6 * (vn((XX - YY) / 4.0, YY / 2.2, 1.0, 9) - 0.5), 2))
    wood = curve(P['wood'], XX) - 1.6 * vn(XX / 1.9, 0 * XX, 1.0, 15)
    T.put(YY >= wood, 'pa_hillside', whole(2.7 + 1.8 * (vn(XX / 1.4, YY / 2.6, 1.0, 16) - 0.5), 2))


def slope(T, art):
    """The open snow of the valley side that faces us and the sun: smooth, warm where it is lit, one soft blue shade in each fold; its upper edge is woods."""
    P = PLAN[art]
    top = curve(P['edge'], XX) + 1.8 * (vn(XX / 3.2, 0 * XX, 1.0, 11) - 0.5)
    fold = vn((XX + 1.5 * YY) / 15.0, (YY - 0.35 * XX) / 7.0, 1.0, 13)
    T.put(YY >= top, 'pa_snow', whole((4.4 if art else 5.4) + 4.6 * (fold - 0.5), 4))


FIR = {5: ['.t.', '.tt', 'ttt', '.tt', 'ttt'], 4: ['.t.', 'tt.', 'ttt', 'ttt'], 7: ['..t..', '..tt.', '.ttt.', '..ttt', '.tttt', 'tttt.', '.tttt']}
FIRS = {True: ((0, 31, 7), (4, 30, 5), (12, 30, 4), (44, 31, 5), (47, 32, 7), (60, 30, 7), (58, 31, 4)),
        False: ((0, 45, 5), (3, 44, 4), (46, 45, 5), (60, 44, 5), (62, 45, 4))}


def firs(T, art):
    """Far hemlocks at the foot of the woods, a few rows high: they say how tall the towers are."""
    for x, foot, tall in FIRS[art]:
        T.sprite(FIR[tall], x, foot, {'t': ('pa_hemlock', 2.4)})


def tower(art, i):
    """Masks of one tower: legs, level bars, braces. Two legs that lean in alike about the axis; the bars are counted down from the deck, so every tower is the same and the lower ground only shows more of it."""
    P = PLAN[art]
    cx, foot = P['axes'][i]
    top = P['deck'] + 3
    h = np.round(P['top'] + (YY - top) * P['spread'])
    up = (YY >= top) & (YY <= foot)
    legs = up & (np.abs(XX - cx) == h)
    j = (YY - top) % P['bay']
    bars = up & (j == P['bay'] - 1) & (np.abs(XX - cx) < h)
    whole_bay = YY - j + P['bay'] - 1 <= foot                                 # a bay cut short by the ground has no braces
    brace = up & ~bars & whole_bay & (np.abs(XX - cx) == np.round(j * h / (P['bay'] - 1))) & (np.abs(XX - cx) < h)
    return legs, bars, brace


def towers(T, art):
    P = PLAN[art]
    for i in range(len(P['axes']) - 1, -1, -1):
        legs, bars, brace = tower(art, i)
        cx, foot = P['axes'][i]
        T.put(brace, 'pa_iron', 6.0)
        T.put(bars, 'pa_iron', 4.6)
        T.put(legs & (XX < cx), 'pa_iron', 3.4)
        T.put(legs & (XX > cx), 'pa_iron', 5.6)
        for s in (-1, 1) if i < 2 else ():                                 # each leg on its own sandstone foot
            x = int(cx + s * np.round(P['top'] + (foot - P['deck'] - 3) * P['spread']))
            T.put(box(x - 1, foot, x + 1, foot + 1), 'pa_ledge', 5.6)
            T.put(box(x - 1, foot + 1, x + 1, foot + 1), 'pa_ledge', 4.0)


def deck(T, art):
    """The level walkway, its rail on the far side, the glass panes near its end and the closed end rail."""
    P = PLAN[art]
    d, a, (g0, g1) = P['deck'], P['tip'], P['glass']
    on = XX >= a
    T.put(on & (YY == d), 'pa_snow', 5.0)
    T.put(on & (YY == d + 1), 'pa_iron', 4.8)
    T.put(on & (YY == d + 2), 'pa_iron', 2.8)
    glass = (XX >= g0) & (XX <= g1)
    T.put(glass & (YY == d), 'pa_glass', 9.6)
    T.put(glass & (YY == d + 1), 'pa_glass', 8.6)
    T.put(glass & (YY == d + 2), 'pa_glass', 7.6)
    T.put(glass & (YY > d) & (YY <= d + 2) & ((XX - g0) % 4 == 3), 'pa_glass', 5.0)               # thin frames between the panes


def rail(T, art):
    P = PLAN[art]
    d, a = P['deck'], P['tip']
    T.put((XX >= a) & (YY == d - 5), 'pa_steel', 3.4)
    for x in (a, P['post'], P['post'] + 14, P['post'] + 28):
        T.put((XX == x) & (YY >= d - 5) & (YY < d), 'pa_steel', 3.4)


def stroke(a, b, half=0.75):
    """The pixels within `half` of the line from a to b."""
    (x0, y0), (x1, y1) = a, b
    t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
    return np.hypot(XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)) <= half


def cast(art, people):
    """The shadow on the far slope. The deck, the rail and everybody on it fall on ground that faces the sun, so their shadow is as large as they are, moved left and down; the glass lets the light through. Each tower's shadow runs from its foot back to the slope and then up it."""
    P = PLAN[art]
    d, a, (g0, g1) = P['deck'], P['tip'], P['glass']
    dx, dy = P['cast']
    full = (XX >= a) & (YY >= d) & (YY <= d + 2) & ~((XX >= g0) & (XX <= g1) & (YY <= d + 2))
    wide = shifted(full, dx, dy) | (XX > 63 + dx) & (YY >= d + dy) & (YY <= d + dy + 2)
    body = shifted(people, dx, dy)
    legs = np.zeros((N, N), bool)
    for cx, foot in P['axes'] + ((84, 2 * P['axes'][2][1] - P['axes'][1][1]),):
        y0, w = d + dy + 3, P['top'] + (foot - d - 3) * P['spread']
        for s in (-1, 1):
            turn = (cx + dx + 2.5 + s * (P['top'] + 0.6), y0 + 0.6 * (foot - y0))
            legs |= stroke((cx + dx + s * P['top'], y0 - 1), turn) | stroke(turn, (cx + s * w, foot))
    glow = shifted((XX >= g0) & (XX <= g1) & (YY >= d) & (YY <= d + 2), dx, dy)
    return wide, body, legs, glow


# fallen towers: the middle of the top end and of the foot end, half widths there, number of bays, how far the middle is bent up, the bays whose lower side is under the drift, tone
FALLEN = {True: ((1.0, 49.5, 28.0, 56.0, 2.0, 4.6, 5, 1.2, (1,), 0.0), (-12.0, 60.0, 15.0, 63.0, 2.4, 3.6, 5, 0.0, (), -0.7)),
          False: ((1.5, 58.0, 27.0, 61.0, 1.7, 3.0, 5, 0.3, (1,), 0.0),)}


def fallen(T, art):
    """What the storm of 2003 brought down: towers like those that stand, lying on their sides in the snow, bent where they struck, one side partly under the drift."""
    for x0, y0, x1, y1, h0, h1, bays, bend, under, dim in FALLEN[art]:
        L = np.hypot(x1 - x0, y1 - y0)
        up, low = [], []
        for k in range(bays + 1):
            q = k / bays
            x, y, h = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - bend * np.sin(np.pi * q), h0 + (h1 - h0) * q
            up.append((x + h * (y1 - y0) / L, y - h * (x1 - x0) / L))
            low.append((x - h * (y1 - y0) / L, y + h * (x1 - x0) / L))
        for k in range(bays):
            pair = (low[k], up[k + 1]) if k % 2 else (up[k], low[k + 1])
            T.put(stroke(*pair, 0.55), 'pa_iron', 4.6 + dim)
            if k not in under:
                T.put(stroke(low[k], low[k + 1], 0.5), 'pa_iron', 3.0 + dim)
        T.put(stroke(up[-1], low[-1], 0.5) | stroke(up[0], low[0], 0.5), 'pa_iron', 3.8 + dim)
        top = np.zeros((N, N), bool)
        for k in range(bays):
            top |= stroke(up[k], up[k + 1], 0.5)
        T.put(top, 'pa_iron', 5.2 + dim)
        T.put(shifted(top, 0, -1) & ~top & (vn(XX / 4.0, 0 * XX, 1.0, 5) > 0.5), 'pa_snow', 7.4)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        hills(T, art)
        slope(T, art)
        firs(T, art)
        _STILL[art] = T
    return _STILL[art]


# ---- the three on the deck: letters, drawn facing left; every sprite stands with its last row on the deck

CHILD = {
    # facing right, towards the grown-up
    'stand': ['...P....',
              '..pppp..',
              '..PPPP..',
              '..ssEl..',
              '..hslln.',
              '..yyyY..',
              '..yyyYm.',
              '..j..j..'],
    'joy': ['...P....',
            'm.pppp.m',
            'y.PPPP.y',
            'y.ssEl.y',
            '.yhsllY.',
            '..yyyY..',
            '..yyyY..',
            '..j..j..'],
    'tuck': ['...P....',
             'm.pppp.m',
             'y.PPPP.y',
             'y.ssEl.y',
             '.yhsllY.',
             '..yyyY..',
             '..yyyY..',
             '...jj...'],
    # facing left, leading the grown-up by the hand
    'lead': ['....P...',
             '..pppp..',
             '..PPPP..',
             '..lEss..',
             '.nllsh..',
             '..Yyyy..',
             '..Yyyyym',
             '..j..j..'],
    'lead2': ['....P...',
              '..pppp..',
              '..PPPP..',
              '..lEss..',
              '.nllsh..',
              '..Yyyy..',
              '..Yyyyym',
              '...jj...'],
}
GROWN = {
    'cling': ['...ggg..',
              '...GGGG.',
              '...lEsS.',
              '..nllSh.',
              '...cccd.',
              'mCCCCcd.',
              '...cccd.',
              '..jjjj..',
              '..jj.j..',
              '..b..b..'],
    'toe': ['.....ggg...',
            '.....GGGG..',
            '.....lEsS..',
            '....nllSh..',
            '.....cccd..',
            '..mCCCCcd..',
            '.....cccd..',
            '....jjjjj..',
            '..jjj..jj..',
            'bbj.....bb.'],
    'walk': ['........',
             '..ggg...',
             '..GGGG..',
             '..lEsS..',
             '.nllSh..',
             '..Cccd..',
             '..Cccd..',
             'mCCccd..',
             '..jjj...',
             '..b.b...'],
    'walk2': ['........',
              '..ggg...',
              '..GGGG..',
              '..lEsS..',
              '.nllSh..',
              '..Cccd..',
              '..Cccd..',
              'mCCccd..',
              '..jjjj..',
              '.b...b..'],
    'dare': ['........',
             '..ggg..M',
             '..GGGG.C',
             '..lEsS.C',
             '.nllShCC',
             '..CcccC.',
             '..Cccd..',
             'mCCccd..',
             '..jjj...',
             '..b.b...'],
    'look': ['........',
             '........',
             '..ggg...',
             '..GGGG..',
             '..lEsS..',
             '.nllSh..',
             '..Cccd..',
             'mCCccd..',
             '..jjj...',
             '..b.b...'],
}
DOG = {
    'sit': ['.oO....',
            'wEoO...',
            'kwoO...',
            '..woO..',
            '..wooO.',
            '..w.oOO'],
    'up': ['.oO....',
           'wEoO..O',
           'kwooooO',
           '..wooO.',
           '..o..o.'],
    'step': ['.oO....',
             'wEoO..O',
             'kwooooO',
             '..wooO.',
             '.o..o..'],
    'sniff': ['......O',
              '..ooooO',
              'oEooooo',
              'ww.o..o',
              'kw.o..o'],
}
INK = {
    'child': dict(p=('pa_cloth_plum', 5.0), P=('pa_cloth_plum', 6.6), s=('pa_skin', 4.4), l=('pa_skin', 5.4), n=('pa_skin', 5.8), E=('pa_hair', 0.0), h=('pa_hair', 4.4), y=('pa_cloth_yellow', 4.8), Y=('pa_cloth_yellow', 6.2), m=('pa_cloth_plum', 6.0), j=('pa_denim', 1.6)),
    'grown': dict(g=('pa_cloth_green', 2.0), G=('pa_cloth_green', 3.6), s=('pa_skin', 2.6), S=('pa_skin', 2.0), l=('pa_skin', 3.6), n=('pa_skin', 4.0), E=('pa_hair', 0.0), h=('pa_hair', 2.6), c=('pa_cloth_red', 4.6), C=('pa_cloth_red', 5.6), d=('pa_cloth_red', 3.4), m=('pa_wool', 4.6), M=('pa_wool', 6.0),
                  j=('pa_denim', 2.4), b=('pa_bark', 0.8)),
    'dog': dict(o=('pa_dog', 3.4), O=('pa_dog', 2.0), w=('pa_dog', 8.0), E=('pa_hair', 0.0), k=('pa_hair', 0.0)),
}

# who is where at each pose: sprite, column of the sprite's left edge, rows off the deck
TALE = {}


def tale():
    c = [('joy', 21, 0)] * 32
    g = [('cling', 31, 0)] * 32
    d = [('sit', 48, 0)] * 32
    for p in (1, 3, 5):
        c[p] = ('tuck', 21, 2)
    for p in (6, 7, 8, 9, 10):
        c[p] = ('stand', 21, 0)
    for p in (7, 8, 9):
        g[p] = ('toe', 29, 0)
    for p, s, x in ((11, 'stand', 22), (12, 'stand', 23), (13, 'lead', 23), (14, 'lead', 23), (15, 'lead2', 22), (16, 'lead', 21), (17, 'lead2', 20), (18, 'lead', 19)):
        c[p] = (s, x, 0)
    for p, s, x in ((14, 'walk', 31), (15, 'walk2', 30), (16, 'walk', 29), (17, 'walk2', 28), (18, 'walk', 27)):
        g[p] = (s, x, 0)
    for p in range(19, 24):
        c[p], g[p] = ('lead', 19, 0), ('walk', 27, 0)
    for p, s, x in ((21, 'dare', 27), (22, 'dare', 27), (23, 'look', 27), (24, 'walk2', 28), (25, 'walk2', 30)):
        g[p] = (s, x, 0)
    for p, x in ((24, 19), (25, 20), (26, 21)):
        c[p] = ('stand', x, 0)
    for p, x, s in ((16, 48, 'up'), (17, 46, 'step'), (18, 43, 'up'), (19, 40, 'step'), (20, 37, 'up'), (21, 35, 'sniff'), (22, 35, 'sniff'), (23, 38, 'step'), (24, 41, 'up'), (25, 44, 'step'), (26, 47, 'up')):
        d[p] = (s, x, 0)
    return c, g, d


CAST = tale()


def company(T, art, p):
    """Everybody on the deck at a pose. Returns the mask of all three."""
    d = PLAN[art]['deck']
    on = np.zeros((N, N), bool)
    for who, sheet, part in (('dog', DOG, CAST[2]), ('grown', GROWN, CAST[1]), ('child', CHILD, CAST[0])):
        name, x, up = part[p]
        on |= T.sprite(sheet[name], x, d - 1 - up, INK[who])
    return on


def scene(p, art):
    T = still(art).copy()
    P = PLAN[art]
    probe = Tones()
    people = company(probe, art, p)
    wide, body, legs, glow = cast(art, people)
    snow = T.isa('pa_snow')
    dark = (wide | body | legs) & snow
    T.put(dark, 'pa_snow', whole(np.where(wide | body, 1.0, 1.9), 4))
    T.lift((wide | body) & ~snow & (YY > P['deck'] + 2), -1.0)
    lit = glow & ~body & snow                                              # what comes through the glass: pale light with the frames' thin shadows in it
    T.put(lit, 'pa_glass', 9.5)
    T.put(lit & ((XX - P['glass'][0] - P['cast'][0]) % 4 == 3), 'pa_glass', 8.0)
    fallen(T, art)
    towers(T, art)
    deck(T, art)
    rail(T, art)
    company(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'walkers')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('pa_coldsky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
