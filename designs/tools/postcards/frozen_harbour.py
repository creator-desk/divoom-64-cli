"""frozen-harbour: gulls on the ice of a city harbour edge away from a boat's winter cover that breathes in the wind; Illinois, held for 2028, on a 64x64 LED panel.

The picture. We look west over a frozen harbour from about two and a half metres above the ice. The sun has just gone down behind the city: towers of no known outline stand in dusty pink and violet with the first few windows lit, and hang broken in the ice. A teal boat lies frozen in at the left, wrapped in a pale blue cover, three ropes round it at unlike gaps;
the fourth, at the bow, has come off. Her mast is down and lies along the ridge under the cover. Behind her are a red boat under a white cover and a blue one, and a wooden pier with snow on it runs away at the right. Four gulls stand on the ice in a loose row with their bills to the wind, which blows from the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The wind creeps under the loose corner and the cover swells, slowly, like something breathing. Behind their backs: one gull after another looks round, stretches its neck and edges away in small steps; the last, asleep on one leg, wakes when the others come close. The cover sinks and they edge back. A second gust peels the loose corner up,
and there on the foredeck sits a fifth gull, which had been asleep in there out of the wind. It opens an eye, yawns and shuts it again, and the corner falls. The yawn is catching: the last gull on the ice yawns too.

How the loop closes. The last gull nods off after its yawn, on one leg: that is how the loop finds it, asleep while the others stand awake. The sleeper never leaves its deck. Every gull that steps aside steps back in view. Both gusts die away before the end, and the loose snow that runs over the ice moves two columns a pose in a strip of 64, so it is back in its place after 32 poses.

The face. The horizon lies 19 rows lower than in the art, on row 39, and the towers keep 0.72 of their height; nothing changes at x 10-54 above row 28, and the swollen cover stops there. The clock and the date have plain dusk sky behind them and the light text pair. The boats, the birds and the tale are the same in both.

Facts, from written sources (the Chicago harbours' winter storage pages, sailors' forums on winter covers, a naturalist's page on why gulls all face one way, and the bird guides named in lakefront_sea_smoke.py). Sailors lay the mast along the boat as a ridge pole, draw the cover over it, pass ropes round at several places and leave the ends open to the air. Gulls on the ground stand with their bills
to the wind, and on ice often on one leg. A herring gull is 55 to 66 cm long.

Sizes. At the near boat 10 px come to a metre: her ridge is 2.1 m over the ice, 2.8 when the cover is full, and 4.8 m of her length are in the picture. Where the two large gulls stand it is about 16 px to the metre and at the small ones 13. The red boat is 13 px long, about 4 m, the blue one 11 px, about 8 m.

Where it departs from them. The gulls are drawn about a third too large and the sleeper more, so that a turned head can be read. The city takes nearly all its boats out of the water in autumn and stores them ashore; here three have stayed in the ice, as the subject asks. A winter gull's head is streaked with brown; here it stays white. Nobody is on the ice.

New here: the ramps il_harbourice, il_pinktower, il_tarp, il_tarpwhite and il_hullteal; `cover` and `near_boat`, `ice` with cracks and broken images, `streams`, `pier`, and gulls in two sizes put together from heads, necks, bodies and legs.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'frozen-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Winter Harbour", "category": "creative",
        "description": "In a frozen city harbour at pink dusk the wind creeps under a boat's winter cover, and it breathes. The gulls edge away, until the corner lifts and somebody yawns. "
                       "#chicago #winter #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'il_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'il_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'il_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'il_harbourice': pk.make_ramp(['#2A3052', '#4C4E72', '#82738F', '#B092A6', '#DCB2B4', '#FBDACB']),
    'il_pinktower': pk.make_ramp(['#35345C', '#55497A', '#7C5F88', '#A67A94', '#CE9CA2', '#F2C6B4']),
    'il_tarp': pk.make_ramp(['#2E3860', '#4E6490', '#7E98BC', '#AABFD6', '#D6DAE4', '#FBE8E2']),
    'il_tarpwhite': pk.make_ramp(['#38365E', '#64628C', '#9692B2', '#C2B8CC', '#E6D6DC', '#FFEEE4']),
    'il_hullteal': pk.make_ramp(['#0C1C34', '#143650', '#1E5468', '#3E7C86', '#7CAAA8', '#C8DCD0']),
    'il_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'il_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'il_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'il_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'il_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'il_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
FINE = ('il_harbourice', 'il_dusk', 'il_snow', 'il_snowshade')   # quarter steps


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


# ---- the plan of each version

# hor: the horizon's row; wl: the row of the ice at the near boat's side; tall: how much of their height the towers keep
PLAN = {
    True: dict(hor=20, wl=45, tall=1.0, near=1.0, sky=[(0, 1.4), (4, 2.6), (8, 4.6), (12, 6.8), (19, 9.0)]),
    False: dict(hor=39, wl=56, tall=0.72, near=0.4, sky=[(0, 0.9), (12, 1.8), (23, 3.2), (26, 4.8), (31, 7.2), (38, 9.2)]),
}


def ground(art, r):
    """The row on the ice of something that stands `r` rows below the horizon in the art, `r` = 24 at the near boat."""
    P = PLAN[art]
    return P['hor'] + r * (P['wl'] - P['hor']) / 24.0


# ---- the city: columns, width, height in the art, how the roof steps; far blocks first, then near ones
FAR = [(0, 4, 5, 0), (4, 5, 11, 1), (9, 5, 7, 0), (16, 4, 13, 0), (20, 5, 9, 2), (25, 4, 6, 0), (31, 5, 8, 1), (36, 4, 15, 0), (40, 4, 10, 0), (48, 5, 6, 0), (53, 4, 12, 2), (57, 5, 8, 0), (62, 2, 5, 0)]
NEAR = [(1, 5, 4, 0), (12, 5, 6, 1), (22, 6, 4, 0), (28, 3, 7, 0), (33, 4, 5, 2), (43, 6, 7, 1), (50, 3, 4, 0), (59, 5, 6, 0)]
LAMPS = [(2, 2), (13, 4), (15, 2), (24, 2), (29, 5), (35, 3), (45, 5), (47, 2), (61, 4), (6, 8), (17, 10), (38, 12), (54, 9)]


def city(T, art):
    P = PLAN[art]
    H = P['hor']
    for blocks, tone in ((FAR, 4.8), (NEAR, 3.4)):
        for i, (x, w_, h, roof) in enumerate(blocks):
            h = int(round(h * P['tall']))
            t = tone + 0.8 * (float(_hash(i, 3, 5)) - 0.5)
            up = np.clip((H - YY) / 14.0, 0, 1)
            T.put(box(x, H - h, x + w_ - 1, H - 1), 'il_pinktower', t + 0.8 * (1 - up))
            if roof:
                T.put(box(x + (roof == 2), H - h - 1, x + w_ - 2, H - h - 1), 'il_pinktower', t)
            T.put(box(x + w_ - 1, H - h, x + w_ - 1, H - 1), 'il_pinktower', t + 1.4)     # the side that sees the last light
    for x, up in LAMPS:
        T.dot(x, H - max(1, round(up * P['tall'])), 'il_window', 5.6 if up < 8 else 4.6)


# ---- the ice

CRACKS = [[(64, 30), (54, 33), (50, 32.6), (41, 37), (30, 38), (24, 41)], [(41, 37), (38, 43), (30, 46)], [(0, 34), (8, 36), (15, 35.4), (24, 41)], [(55, 44), (64, 41)]]


def line(pts, step=0.4):
    """Points along a line of (x, row) corners."""
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        n = max(1, int(np.hypot(xb - xa, yb - ya) / step))
        for i in range(n + 1):
            yield xa + (xb - xa) * i / n, ya + (yb - ya) * i / n


def across(x, pts):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def ice(T, art):
    P = PLAN[art]
    H = P['hor']
    d = (YY - H) * 24.0 / (P['wl'] - H)                  # rows below the horizon, counted as in the art
    on = YY >= H
    tone = np.interp(d, [0, 3, 9, 16, 26, 44], [6.8, 5.6, 4.4, 4.9, 3.7, 2.8])
    tone = tone + 0.9 * (vn(XX / 13.0, YY / 1.7, 1.0, 5) - 0.5) + 0.8 * (vn(XX / 17.0, YY / 5.0, 1.0, 6) - 0.5)
    tone = tone + 0.8 * (d < across(XX, [(0, 34), (15, 35.4), (24, 41), (30, 38), (41, 37), (54, 33), (64, 30)])) * (d > 12)    # a plate that lies a little higher shines more
    T.put(on, 'il_harbourice', tone)
    # the towers stand in it upside down, broken into level strokes
    for blocks, dark in ((FAR, 1.2), (NEAR, 2.0)):
        for i, (x, w_, h, _) in enumerate(blocks):
            for r in range(int(h * 1.6)):
                y = H + 1 + int(round(r * (P['wl'] - H) / 24.0))
                a, b = _hash(i, r, 11), _hash(i, r, 12)
                if a > 0.24 + 0.4 * r / (h * 1.6):
                    T.lift(box(x + round(2 * b - 1), y, x + w_ - 1 + round(2 * a - 1), y) & on, -dark * (1 - 0.5 * r / (h * 1.6)) * (24.0 / 24.0))
    for x, up in LAMPS[:8]:
        y = H + 2 + int(up * 1.1 * P['tall'])
        T.put(box(x - 1, y, x + (up % 2), y), 'il_harbourice', 8.6)
    for pts in CRACKS:
        for x, r in line(pts):
            x, y = int(x), int(round(ground(art, r)))
            if 0 <= x < N and 0 <= y < N:
                T.dot(x, y, 'il_harbourice', 2.4)
    # the far bank: a low white line of snow
    T.put(YY == H, 'il_snowshade', 7.4 + 1.2 * (vn(XX / 5.0, 0 * XX, 1.0, 9) - 0.5))
    # drifts: long, low, soft at the lee end
    for x, r, half, high in ((46, 40, 17, 3.0), (6, 43, 14, 2.6), (30, 9, 9, 1.4), (60, 24, 8, 1.6)):
        y = ground(art, r)
        u = (XX + 0.5 - x) / half
        top = y - high * np.clip(1 - u * u, 0, 1) * (0.7 + 0.6 * vn(XX / 4.0, 0 * XX, 1.0, int(x)))
        low = y + 0.5 * high * np.clip(1 - u * u, 0, 1)
        m = (YY >= top) & (YY <= low) & (abs(u) < 1)
        T.put(m, 'il_snowshade', 8.2 - 1.3 * (YY - top) / np.maximum(1, low - top))


def gust(p):
    """How hard the wind blows at a pose: two gusts a loop, the second short."""
    return max(swell(p, 1, 6, 10, 15), 0.8 * swell(p, 16, 19, 23, 28))


def streams(T, art, p):
    """Loose snow running over the ice before the wind, from right to left: a strip that repeats after 64 columns and moves two a pose."""
    H = PLAN[art]['hor']
    d = (YY - H) * 24.0 / (PLAN[art]['wl'] - H)
    n = pvn((XX + 2 * p) / 8.0 + 0.0 * YY, YY * 1.0, 8, 41)
    lane = _hash(0 * XX, YY, 17) > 0.45
    m = (d > 7) & lane & (n > 0.86 - 0.18 * gust(p)) & T.isa('il_harbourice', 'il_snowshade')
    T.put(m, 'il_snowshade', 6.6)


# ---- the pier and the farther boats

def pier(T, art):
    """A wooden pier that runs away from us at the right: snow on its deck, a dark edge beam, piles in the ice."""
    P = PLAN[art]
    vx, H, k = 42.0, P['hor'], (P['wl'] - P['hor']) / 24.0
    u = (XX + 0.5 - vx) / (64 - vx)                       # 0 at the point it runs to, 1 at the panel's edge
    y = YY + 0.5
    near, back, foot = (H + c * u * k for c in (18.0, 8.6, 26.5))
    on = u > 0.3
    T.put(on & (y >= near) & (y < foot), 'il_timber', 1.4)                                    # the shade under it
    T.put(on & (y >= foot) & (y < foot + 1), 'il_harbourice', 2.6)
    for g, wide_ in ((0.42, 1), (0.54, 1), (0.70, 1), (0.90, 2)):
        x = int(round(vx + g * (64 - vx)))
        m = (XX >= x) & (XX < x + wide_) & (y >= near) & (y < foot + 1)
        T.put(m, 'il_timber', 3.8 + 1.4 * (XX == x))
    T.put(on & (y >= back) & (y < near), 'il_snowshade', 8.0 + 1.6 * (vn(XX / 4.0, YY / 1.3, 1.0, 71) - 0.5))
    T.put(on & (y >= near) & (y < near + np.maximum(1, 2.2 * u * k)), 'il_timber', 5.0)
    T.put(on & (y >= near) & (y < near + 1), 'il_timber', 6.0)


def bollard(T, art):
    """The post on the pier that holds the near boat's line: snow on its head."""
    x, y = 60, int(round(ground(art, 13.6)))
    T.put(box(x, y - 4, x + 1, y), 'il_timber', 3.6)
    T.put(box(x, y - 4, x, y), 'il_timber', 5.2)
    T.put(box(x, y - 5, x + 1, y - 5), 'il_snowshade', 9.0)
    return x - 1, y - 2


SMALL = {
    # bow to the left, rudder at the right: white cover over a red hull with a cream line
    'red': ['...TTTTTTT...',
            '..tttRttttRt.',
            '.ttttRtttRtt.',
            'tttuRutttRutt',
            'uuuuRuuuRuuuu',
            'cccccccccccc.',
            '.hhhhhhhhhhhr',
            '..HHHHHHHHHHr'],
    # farther off, bow to the right: blue cover over a dark blue hull
    'blue': ['..bBBbB....',
             '.bbbbbbbb..',
             '.ddbddbddb.',
             '.cccccccccc',
             '.nnnnnnnnn.'],
}
PAINT = dict(T=('il_tarpwhite', 8.6), t=('il_tarpwhite', 6.8), u=('il_tarpwhite', 4.8), R=('il_drygrass', 4.6), r=('il_timber', 3.4), c=('il_tarpwhite', 7.6), h=('il_paint_red', 4.2), H=('il_paint_red', 2.8),
             B=('il_tarp', 8.0), b=('il_tarp', 6.0), d=('il_tarp', 4.2), n=('il_paint_blue', 2.2))


def far_boats(T, art):
    for name, x, r in (('blue', 54, 3.4), ('red', 45, 7.4)):
        y = int(round(ground(art, r)))
        T.sprite(SMALL[name], x, y, PAINT)
        w_ = len(SMALL[name][0])
        T.put(box(x + 1, y + 1, x + w_ - 2, y + 1), 'il_harbourice', 3.4)


# ---- the near boat: rows are counted from the ice at its side, upward negative

ROPES = [(3, 1), (13, 10), (24, 21)]                      # where each rope lies over the cover: column at the ridge and at the hem
SHEER = [(-2, -10.0), (16, -10.4), (30, -12.0), (48, -16.0)]
RIDGE = [(-2, -21.8), (5, -22.6), (17, -21.0), (26, -22.0), (33, -22.2)]
HEM = 2.4


def cover(infl):
    """The cover's top and hem in rows for each column, the place between two ropes from -1 to 1, and the column where its front meets the deck."""
    x = np.arange(N) + 0.5
    knots = [-9.0] + [0.5 * (a + b) for a, b in ROPES] + [43.0]
    u = np.zeros(N)
    for a, b in zip(knots, knots[1:]):
        m = (x >= a) & (x < b)
        u[m] = (x[m] - a) / (b - a) * 2 - 1
    belly = np.sqrt(np.clip(1 - u * u, 0, 1))
    top = across(x, RIDGE) - 5.6 * infl * (0.66 + 0.34 * belly) + 1.5 * (1 - infl) * belly
    end = 42.0 + 1.6 * infl
    front = 33.0 + 1.0 * infl
    nose = -21.0 - 5.4 * infl
    top = np.where(x > front, np.interp(x, [front, front + 4.5 + infl, end], [nose, nose + 3.0 + 0.6 * infl, -14.0]), top)
    top = np.round(top)
    top[1:-1] = np.maximum(top[1:-1], np.minimum(top[:-2], top[2:]))                          # no lone tip where a rope lies
    return top, across(x, SHEER) + HEM, u, end


def near_boat(T, art, p, infl, flap, who):
    W = PLAN[art]['wl']
    r, x = YY + 0.5 - W, XX + 0.5
    sheer = across(x, SHEER)
    # her line runs from the bow to the pier
    bx, by = bollard(T, art)
    for q in np.linspace(0, 1, 50):
        T.dot(46 + (bx - 46) * q, W - 15.6 + (by - W + 15.6) * q + 12.0 * q * (1 - q), 'il_drygrass', 4.4)
    stem = 36.0 + 11.5 * np.clip(-r / 16.0, 0, 1) ** 0.72
    hull = (r >= sheer) & (r < 0) & (x < stem)
    T.put(hull, 'il_hullteal', 3.4 + 1.8 * np.clip((x - 10) / 34.0, 0, 1) - 0.10 * (r + 10) + 0.5 * (vn(XX / 7.0, YY / 1.4, 1.0, 81) - 0.5))
    T.put(hull & (r >= sheer + HEM + 1.0) & (r < sheer + HEM + 2.0), 'il_paint_cream', 5.0)      # a painted line under the cover's edge
    T.put(hull & (r >= -2), 'il_paint_red', 3.4)
    T.put(hull & ~shifted(hull, -1, 0) & (r < -2), 'il_hullteal', 6.6)                         # light down the stem
    T.put(hull & (r < sheer + 1.0), 'il_snowshade', 8.6)                                        # snow on the bare foredeck and the rail
    # the pole along the ridge: the mast, taken down for the winter
    for px in range(30, 41):
        T.dot(px, W - 21, 'il_timber', 6.4)
        if px < 39:
            T.dot(px, W - 20, 'il_timber', 3.8)
    top, hem, u, end = cover(infl)
    top, hem, u = top[None, :], hem[None, :], u[None, :]
    on = (r >= np.round(top)) & (r < np.round(hem + 0.8 * infl * (1 - u * u))) & (x < end)
    t = np.clip((r - top) / np.maximum(1, hem - top), 0, 1)
    fold = vn((XX + 0.30 * (YY - W) * np.sign(u)) / 2.3, (YY - W) / 12.0, 1.0, 83) - 0.5
    flat = 5.8 - 2.2 * t + 3.4 * fold - 1.0 * (1 - u * u)
    full = 8.4 - 5.2 * t ** 1.4 + 0.8 * u - 1.8 * u ** 4 + 0.8 * fold
    T.put(on, 'il_tarp', whole(flat * (1 - infl) + full * infl, 2))
    T.put(on & ~shifted(on, 0, 1), 'il_tarp', 8.8)
    T.put(on & ~shifted(on, 0, -1), 'il_tarp', 2.6)
    for a, b in ROPES:
        for q in np.linspace(0, 1, 50):
            c = a + (b - a) * q
            i = int(c)
            yy = int(np.floor(W + top[0, i] + (hem[0, i] + 1.0 - top[0, i]) * q))
            if on[min(63, yy), min(63, i + 1)]:
                T.dot(i + 1, yy, 'il_tarp', 3.6)
            T.dot(i, yy, 'il_drygrass', 4.4 if q > 0.1 else 6.0)
    # the corner by the bow, where the rope has come off
    if flap > 0:
        C = (end + 0.5, W - 12.6)
        A = (C[0] + (23.0 - C[0]) * flap, C[1] + (W - 9.0 - C[1]) * flap)                       # it peels back from its tip
        b_ = C[0] + (31.5 - C[0]) * flap
        B = (b_, W + float(np.interp(b_, XX[0] + 0.5, top[0])))
        hole = poly([A, B, (end + 1, B[1]), C]) & on
        F = (C[0] + (22.0 - C[0]) * flap, C[1] + (W - 24.0 - C[1]) * flap)
        lifted = poly([A, B, F])
        T.put(hole, 'il_hullteal', 0.3 + 0.9 * vn(XX / 3.0, YY / 2.0, 1.0, 85))
        T.put(hole & ~shifted(hole, -1, 1), 'il_tarp', 2.6)                                    # the far side of the cover
        if who:
            seen = T.copy()
            m = T.sprite(SLEEPER[who], 29, W - 12, INK)
            out = m & on & ~hole                                                              # what the cover still hides
            T.step[out], T.name[out] = seen.step[out], seen.name[out]
        T.put(lifted, 'il_tarp', whole(5.0 + 0.2 * (XX - 24) - 0.10 * (YY - W + 18), 2))
        T.put(lifted & ~(shifted(lifted, 1, 0) & shifted(lifted, 0, 1)), 'il_tarp', 8.6)
        T.put(lifted & ~shifted(lifted, -1, 0), 'il_tarp', 3.0)
    else:
        sway = 3.0 * gust(p)
        for q in np.linspace(0, 1, 14):                                                       # the loose rope's end
            T.dot(int(40.5 - sway * q * q - 1.4 * q), int(np.floor(W - 11.6 + 5.0 * q)), 'il_drygrass', 5.6)
    # snow the wind has laid along the hull
    deep = np.round(1.6 + 1.6 * vn(XX / 5.0, 0 * XX, 1.0, 87) - 0.05 * np.maximum(0, x - 20))
    T.put((r >= -np.round(deep * 0.6)) & (r < deep) & (x < 38 - 0.6 * (r + 2)), 'il_snowshade', 7.6 - 0.9 * (r + 1))
    T.put((r >= deep) & (r < deep + 1) & (x < 39), 'il_harbourice', 2.8)


SLEEPER = {
    'shut': ['..www....',
             '.wwwww...',
             '.wwxxwyy.',
             '.wwwwwyr.',
             'gvwwwv...',
             'ggvwwwv..',
             'ggvwwwv..'],
    'on': ['..www....',
           '.wwwww...',
           '.wwwewyy.',
           '.wwwwwyr.',
           'gvwwwv...',
           'ggvwwwv..',
           'ggvwwwv..'],
    'yawn': ['......yy.',
             '..wwwyy..',
             '.wwxxmm..',
             '.wwwwmyy.',
             '.vwwwyy..',
             'gvwwwv...',
             'ggvwwwv..'],
}

# ---- the gulls on the ice, drawn looking right, into the wind

HEADS = {
    'L': {'fwd': ['.......www...',
                  '......wwwww..',
                  '......wwwewyy',
                  '......wwwwwr.'],
          'shut': ['.......www...',
                   '......wwwww..',
                   '......wwxxwyy',
                   '......wwwwwr.'],
          'back': ['......www....',
                   '.....wwwww...',
                   '...yywewww...',
                   '....rwwwww...'],
          'yawn': ['.........yy..',
                   '.......wwy...',
                   '......wxxmm..',
                   '......wwwmyy.',
                   '......wwww...']},
    'S': {'fwd': ['......ww..',
                  '.....wwew.',
                  '.....wwwyy'],
          'shut': ['......ww..',
                   '.....wwxw.',
                   '.....wwwyy'],
          'back': ['.....ww...',
                   '....weww..',
                   '...yywww..'],
          'yawn': ['.......yy.',
                   '.....wwy..',
                   '.....wxm..',
                   '.....wwyy.']},
}
NECKS = {'L': '......wwww...', 'S': '.....www..'}
BODY = {
    'L': ['..gggGvwwv...',
          '.ggggggvwwv..',
          'kggggggvwwv..',
          'kkkGGGvvwv...',
          '...vvvvvvs...',
          '.....sss.....'],
    'S': ['.gggGvwv..',
          'kggggvwwv.',
          'kkGGvvwv..',
          '...vvvs...'],
}
LEGS = {
    'L': {'two': ['.....l.l.....', '.....l.l.....'], 'wide': ['....l...l....', '...l....l....'], 'one': ['......l......', '......l......']},
    'S': {'two': ['....l.l...', '....l.l...'], 'wide': ['...l..l...', '...l...l..'], 'one': ['.....l....', '.....l....']},
}
INK = dict(w=('il_gull', 7.6), v=('il_gull', 5.0), s=('il_gull', 3.2), g=('il_gullback', 5.4), G=('il_gullback', 4.0), k=('il_gullback', 0.2), y=('il_paint_yellow', 5.6), r=('il_paint_yellow', 3.4), e=('il_hair', 0.0), x=('il_gullback', 3.2), l=('il_gullleg', 5.0),
           m=('il_paint_red', 3.4))


def gull(T, art, size, x, r, name, wind):
    """A gull with its feet at column x; name: head, rows of neck, legs. A strong wind lifts a feather on its back."""
    head, neck, legs = name.split()
    foot = int(round(PLAN[art]['wl'] + r * PLAN[art]['near']))
    wide_ = 13 if size == 'L' else 10
    x0 = x - wide_ // 2
    T.put(box(x0 + 1, foot + 1, x0 + wide_ - 4, foot + 1), 'il_harbourice', 3.2)            # its shade, then its image, both thin and broken
    bare = T.isa('il_harbourice')
    T.put(box(x0 + 5, foot + 2, x0 + wide_ - 5, foot + 2) & bare, 'il_harbourice', 7.2)
    T.put(box(x0 + 4, foot + 4, x0 + wide_ - 5, foot + 4) & bare, 'il_harbourice', 6.8)
    if wind > 0.55:
        T.dot(x0 + (3 if size == 'L' else 2), foot - len(BODY[size]) - 2, 'il_gullback', 6.6)
    T.sprite(HEADS[size][head] + [NECKS[size]] * int(neck) + BODY[size] + LEGS[size][legs], x0, foot, INK)


# size, column, row under the near boat's waterline
FLOCK = {'A': ('L', 12, 15), 'B': ('S', 25, 7), 'C': ('L', 37, 13), 'D': ('S', 52, 8)}
# pose by pose from which each holds: columns moved, drawing
ACT = {
    'A': {0: (0, 'fwd 0 two'), 5: (0, 'back 1 two'), 8: (2, 'back 1 wide'), 9: (2, 'back 1 two'), 11: (4, 'back 1 wide'), 12: (4, 'back 1 two'), 16: (4, 'fwd 0 two'), 17: (2, 'fwd 0 wide'), 18: (2, 'fwd 0 two'), 19: (0, 'fwd 0 wide'), 20: (0, 'fwd 0 two'),
          21: (0, 'back 1 two'), 29: (0, 'fwd 0 two')},
    'B': {0: (0, 'fwd 0 two'), 6: (0, 'back 1 two'), 9: (3, 'back 1 wide'), 10: (3, 'back 1 two'), 12: (5, 'back 1 wide'), 13: (5, 'back 1 two'), 16: (3, 'back 0 wide'), 17: (3, 'fwd 0 two'), 18: (0, 'fwd 0 wide'), 19: (0, 'fwd 0 two'), 21: (0, 'back 1 two'), 30: (0, 'fwd 0 two')},
    'C': {0: (0, 'fwd 0 two'), 7: (0, 'back 1 two'), 10: (3, 'back 1 wide'), 11: (3, 'back 1 two'), 13: (5, 'back 1 wide'), 14: (5, 'back 1 two'), 17: (5, 'fwd 0 two'), 18: (3, 'fwd 0 wide'), 19: (3, 'fwd 0 two'), 20: (0, 'fwd 0 wide'), 22: (0, 'back 1 two'), 28: (0, 'fwd 0 two')},
    'D': {0: (0, 'shut 0 one'), 11: (0, 'fwd 1 two'), 12: (0, 'back 1 two'), 14: (3, 'back 1 wide'), 15: (3, 'back 1 two'), 18: (3, 'fwd 0 two'), 19: (0, 'fwd 0 wide'), 20: (0, 'fwd 0 two'), 23: (0, 'back 1 two'), 27: (0, 'yawn 0 two'), 29: (0, 'shut 0 two'), 30: (0, 'shut 0 one')},
}
FLAP = {17: 0.25, 18: 0.5, 19: 0.75, 20: 1.0, 21: 1.0, 22: 1.0, 23: 1.0, 24: 1.0, 25: 1.0, 26: 1.0, 27: 0.72, 28: 0.45, 29: 0.2}
WHO = {17: 'shut', 18: 'shut', 19: 'shut', 20: 'shut', 21: 'shut', 22: 'on', 23: 'on', 24: 'yawn', 25: 'yawn', 26: 'shut', 27: 'shut', 28: 'shut', 29: 'shut'}


def breath(p):
    """How full the cover stands at a pose."""
    return max(swell(p, 2, 9, 10, 16), 0.3 * swell(p, 16, 20, 25, 30))


def at(table, p):
    return table[max(k for k in table if k <= p)]


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'il_dusk', sky_steps(PLAN[art]['sky'], YY))
        city(T, art)
        ice(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    streams(T, art, p)
    pier(T, art)
    far_boats(T, art)
    near_boat(T, art, p, breath(p), FLAP.get(p, 0), WHO.get(p))
    for name in sorted(FLOCK, key=lambda n: FLOCK[n][2]):
        size, x, r = FLOCK[name]
        dx, drawing = at(ACT[name], p)
        gull(T, art, size, x + dx, r, drawing, gust(p))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'winter harbour')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('il_dusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
