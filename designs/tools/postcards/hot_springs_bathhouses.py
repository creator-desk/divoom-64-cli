"""hot-springs-bathhouses: dusk on Bathhouse Row in Hot Springs, Arkansas: a domed Spanish bathhouse, a brick one with a long copper marquee and a pale classical one beyond, steam rising from a hot stone fountain, and people out for a stroll, on a 64x64 LED panel.

The picture. We stand on the walk in front of the row and look north along it at a slant (22 degrees off its line), so that the fronts run away from us to the left. Nearest is the domed house: a
long cream arcade with lit arches, red tile roofs, a set-back upper storey, and over its middle a dome of glazed tile in zigzag bands with a small copper lantern on top. Next comes the brick
house, three storeys, arched windows upstairs, a green copper marquee along its porch; then the pale one with arched windows, mostly behind a magnolia. The wooded hill of copper oaks rises
straight behind and its shoulder comes down to the left, where the sky is rose. In front are lawn, a clipped hedge, wet brick paving and a stone fountain.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Steam billows and thins over the fountain, gold where a street lamp stands behind it and evening blue above. Someone in
a yellow coat holds their hands in it, rubs them, steps back, looks on and steps up again. A couple strolls by arm in arm. A small dog on its walk sniffs at the paving. Upstairs one lamp
goes out and another comes on. A few leaves cross the bricks.

The loop closes without a jump: every billow lives exactly one loop, so the steam at the end is the steam at the start; the couple walk out past the left edge, turn round out of sight, come back
the same way and turn about where they began; the light upstairs goes back to the first room; the leaves blow on through the join, each off the panel before it starts again.

The face. Plain dusk sky holds the clock and date in the light pair; the lantern's tip is on row 26 and still, and nothing moves above row 28.

The place. North to south the row runs Superior, Hale, Maurice, Fordyce, Quapaw, Ozark, Buckstaff, Lamar. These are Quapaw (1922), Fordyce (1915) and Maurice (1912), which do stand together in that order as we
look north. From the landmark nomination: a dome of chevron-patterned tile with a copper cupola on an octagonal base, arcade, central pavilion and curved parapets; brick in a lozenge pattern over cream
terracotta, with a marquee of copper and stained glass; a stucco front with a porch of arches between wings. Changed for the picture: the domed house's far wing is 17 m for about 27, the
gaps are closed up, the fountain is an invented one, and its paving is brick. The hill lies east of the row, so the rose is the band that stands opposite the sunset.

Scale. One pinhole camera per version, eye 2.4 m up so that heads stay below the lit fronts. Art: f = 100 px a metre at 1 m, horizon at row 41.5: the dome 8.6 m across is 18 px at 48 m, its lantern 18 m up;
the near figure 1.7 m at 13 m = 13 px, the couple at 20 m = 9 px, the dog's walker 10 px; the fountain 1.7 m high = 13 px. Face: f = 66, horizon at row 50, the fountain at 0.72; its people keep
the art's size, a quarter larger than true, so that their faces read.

From the opener (`hawksbill_crag.py`): the ar_* ramps, the light text pair, `Tones` and the painting helpers. New here: `View` (a street of upright sheets in metres), `arch`, `dome`, `fountain`,
`lay_steam` (billows with a lit side), `shine` (lamplight in wet paving)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hot-springs-bathhouses'
FRAMES, SPEED = 48, 200
META = {"title": "Bathhouse Row", "category": "creative",
        "description": "Dusk in Hot Springs, Arkansas: grand old bathhouses with a tiled dome and a long copper awning, lamps coming on, and steam rising from a hot stone fountain. "
                       "#arkansas #hotsprings #pixelart"}
# the series' light text pair, for dusk and night skies
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # the series' ramps, from its opener
    'ar_dusk': pk.make_ramp(['#17193A', '#2A2C56', '#484674', '#7C5E86', '#CE7C78', '#FBB888']),
    'ar_night': pk.make_ramp(['#080C1E', '#101A36', '#1C2C52', '#34486E', '#667A98', '#C6CCD0']),
    'ar_mist': pk.make_ramp(['#46587A', '#6C82A2', '#98AABE', '#C4C8C8', '#EADCC2', '#FFF3DA']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    'ar_brick': pk.make_ramp(['#28182C', '#542C3A', '#86463E', '#B26C50', '#D89C76', '#F6D2AC']),
    'ar_plaster': pk.make_ramp(['#363A54', '#666A80', '#9C9A9C', '#CCBEA8', '#EED8B0', '#FFF2D6']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_grass': pk.make_ramp(['#17262E', '#30483E', '#566A46', '#868C52', '#BEB674', '#ECE0AC']),
    'ar_river': pk.make_ramp(['#060A1A', '#0E1830', '#1A2C4A', '#344C6A', '#6C849A', '#C6D0D0']),
    'ar_steam': pk.make_ramp(['#3E4868', '#6A7694', '#9CA4B4', '#CEC8C2', '#F2DEBC', '#FFF6E2']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_millred': pk.make_ramp(['#280E20', '#5C1828', '#982A2A', '#C84C36', '#EA8A60', '#FFCCA2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    'ar_paint_green': pk.make_ramp(['#12242A', '#224840', '#3C6E56', '#6C9670', '#AAC29A', '#E6ECCA']),
    'ar_elk': pk.make_ramp(['#1E1620', '#42302E', '#6E5038', '#A27C50', '#D0AC7C', '#F4E2BC']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    # ---- this design's own
    # cream stucco at dusk: violet in the shade, rose grey, peach cream where the last light or a lamp lies on it
    'ar_row_stucco': pk.make_ramp(['#262650', '#4C4674', '#7E6C90', '#B8979E', '#EBC6A8', '#FFF0CE']),
    # wet brick paving: plum, rust, and lamplight lying in it
    'ar_row_walk': pk.make_ramp(['#17142E', '#33233F', '#583648', '#8E5546', '#D6934F', '#FFDF98']),
    # the dome's glazed tiles
    'ar_row_gold': pk.make_ramp(['#33284E', '#6A4A58', '#A87A54', '#DDB066', '#F8DC98', '#FFF6D8']),
    # verdigris copper: the marquee, the cornice and the cupola
    'ar_row_copper': pk.make_ramp(['#0E1C30', '#17383E', '#2A5E5A', '#4F8C7C', '#92BCA0', '#DCEBCC']),
    # steam: evening blue, lilac, rose cream, lamp gold
    'ar_row_steam': pk.make_ramp(['#2C3260', '#565C92', '#8C8AB4', '#C6AFB4', '#F6D49C', '#FFF2CE']),
})
FINE = ('ar_dusk', 'ar_night', 'ar_mist', 'ar_row_steam')   # quarter steps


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


# ---- the view

class View:
    """A pinhole at the eye beside the row. s: metres northward along the row from the eye; d: metres from the eye toward the fronts (the street is behind us at d < 0); h: height.
    The row runs away from us to the left: `turn` is the angle between it and the way we look."""

    def __init__(self, f, horizon, cx, turn, eye=2.4):
        self.f, self.h, self.cx, self.eye = f, horizon, cx, eye
        self.c, self.s = np.cos(np.radians(turn)), np.sin(np.radians(turn))

    def depth(self, s, d):
        return s * self.c + d * self.s

    def at(self, s, d, h=0.0):
        z = self.depth(s, d)
        return self.cx + self.f * (d * self.c - s * self.s) / z, self.h - self.f * (h - self.eye) / z

    def per(self, s, d):
        return self.f / self.depth(s, d)

    def ground(self):
        """The (s, d) of the level ground seen by each pixel, and its depth; far away at and above the horizon."""
        z = self.f * self.eye / np.maximum(YY + 0.5 - self.h, 1e-3)
        lat = (XX + 0.5 - self.cx) * z / self.f
        return z * self.c - lat * self.s, z * self.s + lat * self.c, z

    def wall(self, s0, s1, d0, d1, h0, h1):
        """The pixels of an upright sheet from (s0, d0) to (s1, d1), between heights h0 and h1 (h1 may be a pair)."""
        a, b = h1 if isinstance(h1, tuple) else (h1, h1)
        return poly([self.at(s0, d0, h0), self.at(s1, d1, h0), self.at(s1, d1, b), self.at(s0, d0, a)])

    def roof(self, s0, s1, d0, d1, h0, h1):
        """A slope from the eave (d0, h0) up to the ridge (d1, h1)."""
        return poly([self.at(s0, d0, h0), self.at(s1, d0, h0), self.at(s1, d1, h1), self.at(s0, d1, h1)])


def arch(T, V, s0, s1, d, h0, h1, name, step, edge=None):
    """An arched opening in a front, in whole pixels: the top row loses its corners when it is wide enough."""
    xa, xb = V.at(s1, d, h0)[0], V.at(s0, d, h0)[0]
    x0, x1 = int(round(xa)), max(int(round(xa)), int(round(xb)) - 1)
    for x in range(x0, x1 + 1):
        t = (x + 0.5 - xa) / max(xb - xa, 1e-6)
        s = s1 + (s0 - s1) * t
        top, foot = V.at(s, d, h1)[1], V.at(s, d, h0)[1]
        r0, r1 = int(round(top)), int(round(foot)) - 1
        if x1 - x0 >= 2 and x in (x0, x1):
            r0 += 1
        for r in range(r0, r1 + 1):
            st = step if not callable(step) else step((r - r0) / max(r1 - r0, 1), t)
            T.dot(x, r, name, st)
        if edge and x in (x0, x1) and x1 - x0 >= 2:
            T.dot(x, r0 - 1, *edge)
        elif edge:
            T.dot(x, r0 - 1, *edge)


# ---- the plan of each version

PLAN = {
    True: dict(view=(100.0, 41.5, 31.5, 22.0), front=19.0, dome=41.0, walk=9.5, bay=(3.0, 3, 6, 2.1), fountain=(31, 60, 1.0), lamps=[(4, 59), 25.0, 44.0], bough=(0, 0, 1.0),
               warmer=(39, 61), couple=(9, 53, 23), dog=(57, 57), steam=(42, 0), leaves=[(2, 60, 1.9, 0.04, 4), (30, 63, 1.7, -0.02, 15), (52, 60, 1.5, 0.08, 25)],
               sky=[(0, 2.0), (8, 3.4), (16, 5.3), (24, 7.4), (32, 8.8)]),
    False: dict(view=(66.0, 50.0, 31.5, 22.0), front=19.0, dome=41.0, walk=12.5, bay=(4.0, 2, 5, 2.6), fountain=(29, 62, 0.72), lamps=[(5, 62), 25.0, 46.0], bough=(-5, 0, 0.8),
                warmer=(34, 63), couple=(7, 56, 18), dog=(54, 60), steam=(26, 28), leaves=[(2, 63, 1.9, 0.0, 4), (30, 63, 1.7, -0.05, 15), (52, 61, 1.5, 0.05, 25)],
                sky=[(0, 2.2), (12, 3.6), (25, 4.9), (31, 6.0), (39, 7.6), (47, 8.6)]),
}
HALF, END, SOUTH = 17.5, 4.6, 26.0               # the domed house: from its middle to the far end and to the near one, an end pavilion
COURT = 4.0                                      # half the middle pavilion


def sky_steps(stops, rows):
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def hill(T, V, art):
    """The wooded hill straight behind the row: crown behind crown of copper oaks, its shoulder coming down to the left where the sky is rose."""
    rng = np.random.default_rng(5)
    k = 1.0 if art else 0.72
    base = V.h
    crest = [(-4, 9), (6, 12), (16, 18), (26, 23), (36, 26), (46, 28), (64, 30)]
    up = lambda x: np.interp(x, [a for a, _ in crest], [b for _, b in crest]) * k
    rows = np.linspace(1.0, 0.0, 9)
    for j, u in enumerate(rows):                 # far (the crest) to near (the foot)
        r = (2.0 + 1.6 * (1 - u)) * (1.0 if art else 0.85)
        for x in np.arange(-3 + 1.7 * (j % 2), 68, r * 1.35):
            cx = x + rng.uniform(-0.7, 0.7)
            cy = base - up(cx) * u + rng.uniform(-0.6, 0.6) + r * 0.6
            rr = r * rng.uniform(0.85, 1.2)
            q = rng.uniform()
            name = 'ar_pine' if q < 0.16 else 'ar_hickory' if q > 0.93 else 'ar_oak'
            a, b = (XX + 0.5 - cx) / rr, (YY + 0.5 - cy) / (rr * 0.85)
            on = a * a + b * b < 1 + 0.35 * (vn(XX, YY, 1.7, 20 + j) - 0.5)
            light = -0.45 * a - 0.75 * b + 0.8 * (vn(XX + 5 * j, YY, 1.8, 33) - 0.5)
            tone = rng.uniform(-0.4, 0.4)
            T.put(on, name, whole({'ar_oak': 3.5, 'ar_pine': 2.6, 'ar_hickory': 3.6}[name] + tone + 1.15 * light + 0.5 * u, 2))


def fordyce(T, V, P, s0):
    """The brick house with the long copper marquee: three storeys, its shaded end wall toward us."""
    D = P['front']
    s1 = s0 + 27
    T.put(V.wall(s0, s0, D, D + 17, 0, 12.6), 'ar_brick', 3.4)
    T.put(V.wall(s0, s0, D, D + 17, 11.6, 12.6), 'ar_row_stucco', 3.6)
    for a in (3.5, 8.0, 12.5):
        for h, st, nm in ((8.6, 1.4, 'ar_slate'), (5.4, 1.4, 'ar_slate')):
            T.put(V.wall(s0, s0, D + a, D + a + 1.6, h, h + 1.9), nm, st)
    T.put(V.wall(s0, s1, D, D, 4.2, 12.6), 'ar_brick', 5.4)
    T.put(V.wall(s0, s1, D, D, 11.5, 12.6), 'ar_row_stucco', 6.2)
    T.put(V.wall(s0, s1, D, D, 0, 4.4), 'ar_lamp', 5.0)
    T.put(V.wall(s0, s1, D - 1.0, D - 1.0, 12.6, 13.6), 'ar_row_copper', 3.0)
    T.put(V.wall(s0, s0, D - 1.0, D + 17, 12.6, 13.6), 'ar_row_copper', 2.2)
    for i, a in enumerate((2.0, 7.4, 12.8, 18.2)):
        arch(T, V, s0 + a, s0 + a + 2.6, D, 8.6, 11.2, 'ar_slate' if i != 1 else 'ar_lamp', 1.6 if i != 1 else 6.6)
        arch(T, V, s0 + a, s0 + a + 2.6, D, 5.6, 7.6, 'ar_slate' if i != 2 else 'ar_lamp', 1.6 if i != 2 else 6.0)
    T.put(V.wall(s0 + 1, s1 - 1, D - 4, D - 4, 3.4, 5.0), 'ar_row_copper', 5.6)
    T.put(V.wall(s0 + 1, s0 + 1, D - 4, D, 3.5, 4.8), 'ar_row_copper', 3.6)
    T.put(V.wall(s0, s1, D - 4, D - 4, 0, 1.0), 'ar_row_stucco', 4.6)


def maurice(T, V, P, s0):
    """The pale classical house: a porch of arched windows between two wings."""
    D = P['front']
    s1 = s0 + 30
    T.put(V.wall(s0, s1, D, D, 0, 10.5), 'ar_row_stucco', 6.0)
    T.put(V.wall(s0, s1, D, D, 9.8, 10.8), 'ar_row_copper', 3.6)
    for a in (2, 9, 16, 23):
        arch(T, V, s0 + a, s0 + a + 4, D, 0.8, 4.2, 'ar_lamp', 6.0)
        arch(T, V, s0 + a, s0 + a + 4, D, 5.8, 7.8, 'ar_slate', 1.8)


def quapaw(T, V, P):
    """The Spanish house: a long white arcade under red tiles, a set-back upper storey, and the dome of coloured mosaic over its middle."""
    D, S = P['front'], P['dome']
    # upper storey and its roof
    T.put(V.wall(S - SOUTH, S + HALF - 2.5, D + 3, D + 3, 4.6, 8.4), 'ar_row_stucco', 4.5)
    T.put(V.roof(S - SOUTH, S + HALF - 2.0, D + 2.4, D + 6, 8.2, 10.0), 'ar_millred', 3.6)
    for i in range(-7, 5):
        a = S + 1.2 + i * 2.9
        T.put(V.wall(a, a + 1.1, D + 3, D + 3, 6.0, 7.7), 'ar_lamp' if i in (-6, 0) else 'ar_slate', 5.6 if i in (-6, 0) else 1.8)
    dome(T, V, S, D + 6.5)
    # the arcade
    T.put(V.wall(S - SOUTH, S + HALF, D, D, 0, 4.7), 'ar_row_stucco', 5.3)
    T.put(V.roof(S - SOUTH, S + HALF, D - 0.5, D + 1.6, 4.6, 5.5), 'ar_millred', 3.4)
    bay, far, near, wide = P['bay']
    for side in (-1, 1):
        for i in range(far if side > 0 else near):
            a = S + side * (COURT + 0.3 + bay * (i + 0.5))
            arch(T, V, a - wide / 2, a + wide / 2, D, 0.7, 3.7, 'ar_lamp', lambda v, u: 5.4 - 1.4 * v)
    # the far end pavilion with its curved parapet
    a, b = S + HALF - END, S + HALF
    T.put(V.wall(a, b, D - 0.6, D - 0.6, 0, 5.6), 'ar_row_stucco', 6.2)
    T.put(V.wall(a + 1.2, b - 1.2, D - 0.6, D - 0.6, 5.6, 6.7), 'ar_row_stucco', 6.2)
    arch(T, V, a + 0.8, b - 0.8, D - 0.6, 0.8, 3.9, 'ar_lamp', 5.6)
    # the middle pavilion
    a, b = S - COURT, S + COURT
    T.put(V.wall(a, b, D - 1.2, D - 1.2, 0, 5.8), 'ar_row_stucco', 6.6)
    T.put(V.wall(a + 1.8, b - 1.8, D - 1.2, D - 1.2, 5.8, 7.4), 'ar_row_stucco', 6.6)
    arch(T, V, S - 1.5, S + 1.5, D - 1.2, 0, 4.3, 'ar_lamp', 6.4)
    arch(T, V, S + 2.2, S + 3.3, D - 1.2, 0.7, 3.2, 'ar_lamp', 5.0)
    arch(T, V, S - 3.3, S - 2.2, D - 1.2, 0.7, 3.2, 'ar_lamp', 5.0)


def windows(T, V, P, p):
    """Upstairs one lamp goes out and the next room's comes on; later the light goes back the other way."""
    away = float(np.interp(p, [8, 12, 24, 28], [0, 1, 1, 0]))
    there = float(np.interp(p, [11, 15, 21, 25], [0, 1, 1, 0]))
    D = P['front'] + 3
    for i, on in ((-2, 1 - away), (-4, there)):
        a = P['dome'] + 1.2 + i * 2.9
        T.put(V.wall(a, a + 1.1, D, D, 6.0, 7.7) & T.isa('ar_slate', 'ar_lamp'), *(('ar_lamp', 0.6 + 5.0 * on) if on > 0.02 else ('ar_slate', 1.8)))


def dome(T, V, s, d):
    x, foot = V.at(s, d, 10.6)
    k = V.per(s, d)
    r, tall = 4.3 * k, 4.6 * k
    base = box(np.floor(x - r), round(V.at(s, d, 11.2)[1]), np.floor(x + r), round(V.at(s, d, 9.6)[1]))
    T.put(base, 'ar_row_stucco', whole(5.6 - 2.4 * np.clip((XX + 0.5 - x) / r + 0.1, 0, 1), 2))
    top = V.at(s, d, 11.2)[1]
    u, v = (XX + 0.5 - x) / r, (top - YY - 0.5) / tall
    on = (u * u + v * v < 1.0) & (v > -0.02)
    lon = np.arcsin(np.clip(u / np.sqrt(np.maximum(1 - v * v, 0.05)), -1, 1))
    lit = 5.5 - 2.5 * u - 0.6 * np.abs(u) + 0.9 * v
    T.put(on, 'ar_row_gold', whole(lit, 2))
    # zigzag bands of glazed tile, and a plain band at the foot
    from_foot = np.floor(top - YY - 0.5 + 0.5)
    zig = np.round(np.abs((lon * (5.0 if k > 1.7 else 3.6) / np.pi * 2) % 2 - 1) * (2 if k > 1.7 else 1))
    for up, name, dim in ((1, 'ar_cloth_teal', 1.7), (4, 'ar_millred', 0.9), (6, 'ar_cloth_teal', 1.7)) if k > 1.7 else ((0, 'ar_cloth_teal', 1.7), (2, 'ar_millred', 0.9)):
        T.put(on & (from_foot == up + zig), name, whole(lit - dim, 2))
    # the lantern: a pale open drum, as wide as its copper cap, with a lamp in it
    x0, ty = int(np.floor(x)), int(round(top - tall))
    T.put(box(x0 - 1, ty - 1, x0 + 1, ty), 'ar_row_copper', 4.0)
    T.put(box(x0 - 1, ty - 3, x0 + 1, ty - 2), 'ar_row_stucco', whole(6.2 - 1.1 * (XX - x0), 2))
    T.put(box(x0, ty - 3, x0, ty - 2), 'ar_lamp', 5.4)
    T.put(box(x0 - 1, ty - 4, x0 + 1, ty - 4), 'ar_row_copper', 5.0)
    T.dot(x0, ty - 5, 'ar_row_copper', 4.4)


def land(T, V, P):
    """Lawn behind a clipped hedge, and the wet brick walk."""
    s, d, z = V.ground()
    g = YY + 0.5 > V.h
    T.put(g, 'ar_grass', whole(1.9 + 0.8 * vn(s, d, 3.0, 7), 2))
    walk = g & (d < P['walk'])
    n = vn(s * 1.2, d * 3.0, 1.6, 3)
    joint = (np.mod(d, 1.5) < 0.018 * z) & (z < 24)              # the courses run along the row, closer together as they go
    T.put(walk, 'ar_row_walk', whole(2.7 + 1.2 * n - 0.9 * joint, 2))
    hedge = V.wall(8, 200, P['walk'] + 0.4, P['walk'] + 0.4, 0, 0.8)
    T.put(hedge, 'ar_pine', 1.4)
    T.put(hedge & ~shifted(hedge, 0, 1), 'ar_pine', 3.4)


# ---- lamps, trees, the fountain

def tree(T, x, foot, wide, tall, seed, light=0.0):
    """A magnolia: a tall dark cone of glossy leaves, rounded at the top, its skirts near the ground."""
    top = foot - tall
    v = np.clip((YY + 0.5 - top) / tall, 0, 1)
    half = wide / 2 * np.sin(np.pi * np.clip(0.03 + 0.79 * v, 0, 1)) ** 0.75
    on = (np.abs(XX + 0.5 - x) < half + 1.6 * (vn(XX, YY, 2.0, seed) - 0.5)) & (YY + 0.5 > top) & (YY < foot)
    u = (XX + 0.5 - x) / (wide / 2)
    g = vn(XX, YY * 1.4, 1.7, seed + 1)
    T.put(on, 'ar_pine', whole(1.4 - 0.7 * u + 2.0 * (g > 0.62) + light, 2))


NEAR_LAMP = ['..WW..',
             '..Ww..',
             'WW.dWW',
             'Ww.dWw',
             '.dddd.',
             '..Dd..']
LAMP_INK = dict(W=('ar_lamp', 10.0), w=('ar_lamp', 8.4), d=('ar_row_copper', 1.0), D=('ar_row_copper', 3.0))


def lamps(T, V, P):
    """The row's street lamps: a bunch of round globes on one post. Returns where each one's light is: (x, row, reach)."""
    out = []
    for q in P['lamps'][:0:-1]:
        x, foot = V.at(q, 9.7)
        top = V.at(q, 9.7, 3.9)[1]
        x0, y0, y1 = int(round(x)), int(round(top)), int(round(foot)) - 2
        T.put(box(x0, y0, x0, y1), 'ar_row_copper', 1.4)
        big = V.per(q, 9.5) > 2.6
        T.put(box(x0 - (1 if big else 0), y0 - (1 if big else 0), x0 + (1 if big else 0), y0), 'ar_lamp', 9.0)
        if big:
            T.dot(x0, y0 - 2, 'ar_lamp', 9.6)
        out.append((x0 + 0.5, y0, 3.2 if big else 2.2))
    x, foot = P['lamps'][0]
    top = foot - (25 if V.f > 80 else 18)
    out.append((x + 1.0, top + 2.0, 6.5))
    return out


def near_lamp(T, V, P):
    x, foot = P['lamps'][0]
    top = foot - (25 if V.f > 80 else 18)
    T.put(box(x, top + 5, x, foot), 'ar_row_copper', 1.0)
    T.put(box(x + 1, top + 8, x + 1, foot), 'ar_row_copper', 3.2)
    T.put(box(x - 1, foot - 1, x + 2, foot), 'ar_row_copper', 1.6)
    T.sprite(NEAR_LAMP, x - 2, top + 5, LAMP_INK)


def oval(x, y, rx, ry):
    return ((XX + 0.5 - x) / rx) ** 2 + ((YY + 0.5 - y) / ry) ** 2 < 1


def fountain(T, x, foot, k, p):
    """A stone fountain: a small bowl on a stem in a broad round basin, hot water running over the bowl's rim into it."""
    u = p / BEATS
    big = k > 0.9
    side = np.clip((XX + 0.5 - x) / (10.5 * k), -1, 1)
    rx, ry, yb, wall = (10.5, 2.6, foot - 6.0, 3.4) if big else (8.0, 2.0, foot - 4.5, 2.4)
    drum = oval(x, yb + wall, rx - 0.8, ry) | (box(np.ceil(x - rx + 0.8), np.round(yb), np.floor(x + rx - 0.8) - 1, np.round(yb + wall)))
    joint = (YY == np.round(yb + 2.2 * k + 1.6 * np.sqrt(np.clip(1 - side ** 2, 0, 1)))) | (((XX + 2 * (YY > yb + wall)) % 5 == 1) & big & (YY > yb + ry))
    T.put(drum, 'ar_row_stucco', whole(3.4 - 1.9 * side - 0.7 * joint, 2))
    T.put(oval(x, yb, rx, ry), 'ar_row_stucco', whole(6.4 - 1.9 * side, 2))          # its broad rim
    T.put(oval(x, yb, rx - 1.7, ry - 0.9), 'ar_row_steam', whole(3.0 - 1.2 * side + 1.0 * np.sin(2 * np.pi * (XX / 7.0 + YY / 3.0 - 2 * u)), 2))
    bx, bh, by = (5.6, 1.6, foot - 13.0) if big else (4.2, 1.2, foot - 9.6)
    T.put(box(round(x - k), round(by), round(x + k) - 1, round(yb)), 'ar_row_stucco', whole(3.6 - 8 * side, 2))
    cup = (np.abs(XX + 0.5 - x) < bx * np.sqrt(np.clip(1 - ((YY + 0.5 - by) / (3.6 * k)) ** 2, 0, 1))) & (YY + 0.5 >= by)
    T.put(cup, 'ar_row_stucco', whole(4.0 - 3.4 * side - 0.6 * (YY - by) / k, 2))
    T.put(oval(x, by, bx, bh), 'ar_row_stucco', whole(7.4 - 3.0 * side, 2))
    T.put(oval(x, by, bx - 1.1, bh - 0.6), 'ar_row_steam', whole(6.4 - 2.0 * side + 0.8 * np.sin(2 * np.pi * (XX / 5.0 - 2 * u)), 2))
    # a thin curtain of spray between the bowl and the basin, so that the gap is water and not two dark holes
    gap = (YY + 0.5 > by + 1.2 * k) & (YY < np.round(yb)) & (np.abs(XX + 0.5 - x) < bx + 0.10 * (YY - by)) & ~cup & (np.abs(XX + 0.5 - x) > k)
    T.put(gap, 'ar_row_steam', whole(2.6 - 0.8 * side + 0.8 * (XX % 3 == 1) + 0.6 * np.sin(2 * np.pi * (YY / 5.0 - 4 * u + XX / 3.0)), 2))
    # the water: threads that leave the rim and fall clear of the stem, each at its own reach
    for i, (a, out, w) in enumerate(((-1.0, -1.0, 1), (-0.60, -0.4, 2), (0.42, 0.3, 1), (0.98, 0.9, 1)) if big else ((-1.0, -1.0, 1), (-0.45, 0, 1), (0.95, 0.9, 1))):
        y0 = int(round(by + bh * np.sqrt(max(0, 1 - a * a))))
        y1 = int(round(yb + 0.35 * ry * (1 - abs(a)) + 0.2 * i % 1))
        for r in range(y0, y1 + 1):
            c = int(np.floor(x + a * (bx - 0.3) + out * min(1.6, 0.6 * (r - y0))))
            for c1 in range(c, c + w):
                T.dot(c1, r, 'ar_row_steam', np.round(2 * (4.7 - 1.0 * a + 1.7 * np.sin(2 * np.pi * (r / 5.0 - 4 * u + 0.37 * i)))) / 2)
        for c1 in range(c - 1, c + w + 1):
            T.dot(c1, y1, 'ar_row_steam', 7.4 - a)


def glow(out, lights, on=None):
    """Lamplight in the damp air round each globe: five soft steps of gold."""
    for x, y, r in lights:
        d = np.hypot(XX + 0.5 - x, YY + 0.5 - y)
        a = np.round(np.clip(1 - d / (r * 1.7), 0, 1) ** 1.5 * 0.42 * 10) / 10
        a = (a * (1 if on is None else on))[..., None]
        out[:] = out * (1 - a) + np.array([255.0, 190, 104]) * a


# ---- the steam

def lay_steam(out, P, p, lights):
    """Steam in billows that leave the bowl one after another, swell, lean and thin away as they climb. Each is a soft lump with its own lit side: lamp gold low down where a lamp stands
    in it, evening blue above. A billow lives one loop, and strong ones follow weak ones, so the steam thickens and thins and is itself again at the end."""
    x0, foot, k = P['fountain']
    y0 = foot - (13.0 if k > 0.9 else 9.6)
    rise, roof = P['steam']
    n = 22
    top = np.clip((YY + 0.5 - roof) / 7.0, 0, 1) if roof else 1.0
    order = sorted(range(n), key=lambda i: -((p / BEATS + i / n) % 1.0))         # the oldest first: new billows cover old ones
    for i in order:
        q = (p / BEATS + i / n) % 1.0
        big = 0.66 + 0.34 * np.sin(2 * np.pi * i / n + 1.4)
        w, v = _hash(i, 3, 1), _hash(i, 1, 1)
        y = y0 - rise * q ** 0.9
        x = x0 + (2 * v - 1) * (2.5 + 5.0 * q) * k - 5.0 * k * q + 1.6 * np.sin(2 * np.pi * (q + w)) * q
        r = k * (2.9 + 6.8 * q ** 0.7 * (0.75 + 0.5 * w))
        a, b = (XX + 0.5 - x) / r, (YY + 0.5 - y) / (r * 0.84)
        d = np.sqrt(a * a + b * b) + 0.55 * (vn(XX - x + 9 * i, YY - y, 1.2 + 0.28 * r, 40 + i) - 0.5)
        body = ease((1.0 - d) / 0.55)
        thick = 1.25 * np.clip(q / 0.03, 0, 1) * (1 - q) ** 1.15 * big
        gold = np.zeros((N, N))
        for lx, ly, lr in lights:
            gold = np.maximum(gold, min(1.0, lr / 4.0) * np.exp(-(((XX + 0.5 - lx) / 1.15) ** 2 + (YY + 0.5 - ly) ** 2) / (4.0 + 2.0 * min(lr, 4.5)) ** 2 * 1.2))
        tone = 4.6 + 3.2 * gold - 1.1 * b - 0.5 * a - 1.0 * q
        t = (np.round(np.minimum(body * thick, 0.92) * top * 12) / 12)[..., None]
        out[:] = out * (1 - t) + colours('ar_row_steam', whole(tone, 2)) * t


def wisps(out, P, p):
    """Low steam off the hot basin on the near side, where the hands are held: small puffs that climb a few rows and are gone, each twice a loop."""
    x0, foot, k = P['fountain']
    n = 7
    for i in range(n):
        q = (2 * p / BEATS + i / n) % 1.0
        x, y = x0 + (7.5 + 2.0 * _hash(i, 5, 2)) * k + 1.2 * q * np.sin(i), foot - 6.5 * k - 11.0 * k * q
        r = k * (1.6 + 2.6 * q)
        d = np.hypot((XX + 0.5 - x) / r, (YY + 0.5 - y) / r) + 0.5 * (vn(XX - x + 7 * i, YY - y, 1.6, 70 + i) - 0.5)
        t = np.round(ease((1 - d) / 0.6) * 0.72 * np.clip(q / 0.08, 0, 1) * (1 - q) * 10) / 10
        out[:] = out * (1 - t[..., None]) + colours('ar_row_steam', np.full((N, N), 5.0 - 1.4 * q)) * t[..., None]


# ---- the people

WARMER = {                                         # an upright face with no nose sticking out: one hanging low was a snout
    'warm': ['...hhhh...', '...hhhhh..', '...TSSsh..', '...TeSss..', '....TSk...', 'gg.LLCCc..', '.gLLLCCcc.', '....LCCcc.', '....LCCcc.', '....LCCcc.', '....pP.pp.', '....pP.pp.', '...bb.bb..'],
    'rub': ['...hhhh...', '...hhhhh..', '...TSSsh..', '...TeSss..', '....TSk...', '....LCCc..', '.ggLLCCcc.', '..gLLCCcc.', '....LCCcc.', '....LCCcc.', '....pP.pp.', '....pP.pp.', '...bb.bb..'],
    'step': ['...hhhh...', '...hhhhh..', '...TSSsh..', '...TeSss..', '....TSk...', '....LCCc..', '...LLCCcc.', '...LcLCcc.', '....gCCcc.', '....LCCcc.', '....pPpp..', '...pP..pp.', '..bb...bb.'],
    'stand': ['...hhhh...', '...hhhhh..', '...TSSsh..', '...TeSss..', '....TSk...', '....LCCc..', '...LLCCcc.', '...LCcCcc.', '....LgCcc.', '....LCCcc.', '....pPpp..', '....pPpp..', '...bbbb...'],
}
WARMER_INK = dict(h=('ar_hair', 1.0), T=('ar_skin', 4.4), S=('ar_skin', 3.4), s=('ar_skin', 2.2), e=('ar_hair', 0.0), k=('ar_white', 6.4), C=('ar_cloth_yellow', 4.2), L=('ar_cloth_yellow', 5.6), c=('ar_cloth_yellow', 2.4),
                  g=('ar_skin', 4.4), p=('ar_cloth_navy', 1.6), P=('ar_cloth_navy', 3.0), b=('ar_bark', 1.4))
WARMER_STORY = [('warm', 0)] * 9 + [('rub', 0)] * 3 + [('step', 1)] * 1 + [('stand', 2)] * 9 + [('step', 1)] * 1 + [('rub', 0)] * 3 + [('warm', 0)] * 6

COUPLE = {
    0: ['.hh..kk.', 'Shh.Tkk.', 'SS..TT..', 'AAa.BBb.', 'AAaaBBb.', 'AAa.BBb.', '.pp..qq.', '.p.p.q.q', 'o..oo..o'],
    1: ['.hh..kk.', 'Shh.Tkk.', 'SS..TT..', 'AAa.BBb.', 'AAaaBBb.', 'AAa.BBb.', '.pp..qq.', '.pp..qq.', '.oo..oo.'],
}
COUPLE_BACK = {                                    # each has turned round where they stood: the same one is still on the left, arms still linked
    0: ['.hh..kk.', '.hhS.kkT', '..SS..TT', '.aAA.bBB', '.aAAbbBB', '.aAA.bBB', '..pp..qq', '.p.p.q.q', 'o..oo..o'],
    1: ['.hh..kk.', '.hhS.kkT', '..SS..TT', '.aAA.bBB', '.aAAbbBB', '.aAA.bBB', '..pp..qq', '..pp..qq', '..oo..oo'],
}
COUPLE_INK = dict(h=('ar_hair', 5.6), k=('ar_hair', 1.6), S=('ar_skin', 7.6), T=('ar_skin', 5.4), A=('ar_cloth_red', 5.2), a=('ar_cloth_red', 3.4), B=('ar_cloth_teal', 4.8), b=('ar_cloth_teal', 2.8),
                  p=('ar_cloth_navy', 2.6), q=('ar_bark', 2.6), o=('ar_hair', 1.0))
DOGGY = ['..ww..', '..www.', '..SSk.', '..CCc.', '.CCCcc', '.gCCcc', '..CCcc', '..pp.p', '..pp.p', '..bb.b']
DOGGY_INK = dict(w=('ar_cloth_green', 5.0), S=('ar_skin', 7.4), k=('ar_hair', 3.0), C=('ar_cloth_plum', 5.4), c=('ar_cloth_plum', 3.4), g=('ar_skin', 7.0), p=('ar_denim', 3.0), b=('ar_bark', 1.4))
DOG = {'up': ['.e....', 'Wee..t', 'NWWWWt', '..WWeW', '..w..w'], 'wag': ['.e...t', 'Wee..t', 'NWWWW.', '..WWeW', '..w..w'], 'sniff': ['.....t', '..WWWW', '.eWWeW', 'eW.w.w', 'N..w.w']}
DOG_STORY = ['up', 'up', 'wag', 'wag', 'up', 'up', 'wag', 'wag'] + ['up'] * 3 + ['sniff'] * 10 + ['up'] * 5 + ['wag', 'wag', 'up', 'up', 'up', 'up']
DOG_INK = dict(e=('ar_elk', 4.6), N=('ar_hair', 0.4), W=('ar_white', 7.2), w=('ar_white', 5.4), t=('ar_white', 6.6))


def couple_at(P, p):
    """The couple stroll off past the left edge, turn round out of sight, stroll back and turn about where they began. Returns (x, facing, stride)."""
    x, foot, far = P['couple']
    out = 13
    if p < out:
        return x - far * p / out, 'L', p % 2
    if p < 18:
        return -30, 'L', 0
    if p < 30:
        return x - far * (1 - (p - 17) / 13.0), 'R', p % 2
    return x, 'R' if p == 30 else 'L', 1


def people(T, P, p):
    x, foot, _ = P['couple']
    cx, face, st = couple_at(P, p)
    rows = (COUPLE if face == 'L' else COUPLE_BACK)[st]
    T.sprite(rows, round(cx), foot, COUPLE_INK)


def leaves(out, P, p):
    for i, (x0, y0, vx, vy, start) in enumerate(P['leaves']):
        q = (p - start) % BEATS
        x, y = x0 + vx * q, y0 + vy * q - 0.8 * abs(np.sin(q * 0.7 + i))
        for dx, dy, st in ((0, 0, 7.0), (1, 0, 5.4)) if (q + i) % 4 < 2 else ((0, 0, 6.6), (1, -1, 5.2)):
            c, r = int(round(x)) + dx, int(round(y)) + dy
            if 0 <= c < N and 0 <= r < N:
                out[r, c] = colours('ar_leaf', np.array(st))


def shine(T, lights, foots):
    """Lamplight lying in the wet brick below each lamp: broken level strokes under it, weaker with distance."""
    walk = T.isa('ar_row_walk')
    for i, ((x, y, r), foot) in enumerate(zip(lights, foots)):
        if i == len(lights) - 2:                               # this one stands behind the fountain
            continue
        d = YY - foot
        w = 1.2 + 0.32 * np.maximum(d, 0) * (r / 4.0)
        a = np.exp(-((XX + 0.5 - x) / w) ** 2) * np.clip((d + 3) / 3, 0, 1) * np.exp(-np.maximum(d, 0) / (2.2 * r))
        T.lift(walk, whole(a * (3.2 + 2.6 * vn(XX * 0.5, YY * 2.3, 1.6, 9)), 2))
        T.lift(walk, whole(1.4 * np.exp(-(((XX + 0.5 - x) / (r * 2.4)) ** 2 + (d / (r * 0.9)) ** 2)), 2))


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        V = View(*P['view'])
        T = Tones()
        T.put(YY < N, 'ar_dusk', whole(sky_steps(P['sky'], YY), 4))
        hill(T, V, art)
        q = P['dome'] + HALF
        maurice(T, V, P, q + 4 + 27 + 9)
        x, y = V.at(120, 14)
        tree(T, x - 3.5, y, 11, 15 if art else 12, 5)
        fordyce(T, V, P, q + 4)
        x, y = V.at(q + 2, P['front'] + 1)
        k = V.per(q + 2, P['front'])
        tree(T, x, y, 5.5 * k, 8.5 * k, 8)
        quapaw(T, V, P)
        land(T, V, P)
        L = lamps(T, V, P)
        shine(T, L, [V.at(q, 9.5)[1] for q in P['lamps'][:0:-1]] + [P['lamps'][0][1]])
        _STILL[art] = (V, T, L)
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    V, S, L = still(art)
    T = S.copy()
    windows(T, V, P, p)
    people(T, P, p)
    near_lamp(T, V, P)                                     # it stands nearer than the couple's way
    fx, ff, fk = P['fountain']
    fountain(T, fx, ff, fk, p)
    out = np.zeros((N, N, 3))
    T.lay(out)
    glow(out, L, YY >= (0 if art else 28))
    lay_steam(out, P, p, L)
    leaves(out, P, p)
    F = Tones()
    pose, step = WARMER_STORY[p]
    F.sprite(WARMER[pose], P['warmer'][0] + step, P['warmer'][1], WARMER_INK)
    x, foot = P['dog']
    F.sprite(DOGGY, x, foot, DOGGY_INK)
    F.sprite(DOG[DOG_STORY[p]], x - 7, foot, DOG_INK)
    F.lay(out)
    wisps(out, P, p)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'row')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'spa dusk': [(y, pk.shade('ar_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
