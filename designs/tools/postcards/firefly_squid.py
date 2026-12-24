"""firefly-squid: before dawn in Toyama Bay a boat's crew hauls in a net full of glowing firefly squid, the snowy Tateyama mountains behind them; Japan, on a 64x64 LED panel.

The picture. The net is worked from two boats with the mesh between them. We look across from the smaller one: the large boat lies broadside, its crew of four leans over the near rail, and the net runs from their hands down
the boat's side and out toward us to its edge rope with orange floats. The last dark lies overhead; a thin line of lilac and rose stands behind the mountains, and the two highest tops have just caught it.

Facts, from the prefecture's fishery reports, news of the season's first haul and guides to the bay: fixed nets stand one to two kilometres off Namerikawa; the boats leave about three in the morning and haul about four, by hand,
so that the squid are not hurt; six boats carried about fifty people. The squid are 5 to 7 cm long, so here each is a point or a short dash of light.

Two lights. A small warm lamp at the stern stands still and picks out the side of each face, back and arm turned to it. The squid light the hull, the hands, the chins and the undersides of the arms in blue, more strongly the lower
a thing is (`lit`); that light rises and sinks with the net.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The crew leans over the net at its brightest. The bearded man lifts one squid on his palm and shows it to the youngest, who laughs and puts out a hand.
He tips it back over the side; it drops and swims away. Then they ease the net: the glow sinks, and squid that slip under the edge rope spread out in trails. Two long pulls, lean, draw, hold, bring the mesh to their chests and the
blue back.

How the loop closes. The net ends exactly as high as it began, and the glow of the last pull is the glow of frame 0. The squid that swam off do not come back; they dim with depth, and the next pull gathers others from below.

Comfort. Each squid keeps its place on the panel. Nothing twinkles: whole shoals brighten and dim by parts of a ramp step, and the spreading trails are a slow wave of light over points that stand still. The two pairs of people move
on alternate poses.

The face. The mountains begin below the date and are drawn lower there; the boat and its people are the same size as in the art.

Scale. The people are about 14 px a metre: 15 to 17 rows from the rail to the crown. At that scale the true boat, 10 to 15 m, would be about three times as long as the panel is wide; ours is 62 px, a little over 4 m.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'firefly-squid'
FRAMES, SPEED = 48, 200
META = {"title": "Firefly Squid", "category": "nature",
        "description": "Before dawn in Toyama Bay, Japan, a boat's crew hauls in a net full of firefly squid. Blue light fills the mesh and spreads through the dark sea below the snowy Tateyama mountains. "
                       "#japan #squid #pixelart"}
# the light pair of the series: for dusk, night, dark sea and lamplit rooms
TEXT_LIGHT = ('#FFF7EC', '#FFDB96')

pk.register_ramps({
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    'jp_lamp': pk.make_ramp(['#3E1E3C', '#823A3C', '#D07434', '#FAB048', '#FFDC88', '#FFF8DC']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_rope': pk.make_ramp(['#3A2A34', '#6C5444', '#A0845A', '#CCB07C', '#E8D4A6', '#FAF0D2']),
    'jp_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'jp_bean': pk.make_ramp(['#1E0C1C', '#421A28', '#6E3034', '#9C5248', '#C88468', '#F0C09C']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    # ---- added here
    # the last dark before dawn: ink (0), deep blue (2-4), slate blue (6), lilac rose (8), peach (10)
    'jp_foredawn': pk.make_ramp(['#0A1030', '#101C4C', '#1A2E6C', '#38508E', '#8E8CBC', '#F2C4B6']),
    # far snow before sunrise: blue in the folds, blue lilac, pale lilac where the sky reaches it
    'jp_farsnow': pk.make_ramp(['#141E4C', '#273A70', '#455C94', '#7086B4', '#A6B2D2', '#E2DCE8']),
    # the first rose on the highest snow
    'jp_firstrose': pk.make_ramp(['#4A4478', '#7A6496', '#AC84A8', '#DCA2AE', '#F6C6B8', '#FFE6D4']),
    # sea full of firefly squid: black blue (0-1), cobalt (3-5), clear blue (6-7), blue white (9-10)
    'jp_glowsea': pk.make_ramp(['#060E2A', '#0A2058', '#0C3C9C', '#1470DE', '#58BEFA', '#E4FBFF']),
    # a working boat's painted side in the dark: ink blue to pale blue
    'jp_nighthull': pk.make_ramp(['#0A1030', '#16244C', '#27406E', '#40649A', '#7CA6D0', '#CCE4F4']),
    # wet net twine: dark green blue to pale
    'jp_twine': pk.make_ramp(['#0A1A30', '#143444', '#2A5A66', '#5A8E92', '#9AC6C2', '#E2F4EC']),
    'jp_oilskin_orange': pk.make_ramp(['#3E1632', '#7E2C2C', '#C4501E', '#F07E2A', '#FFB464', '#FFE8C0']),
})
FINE = ('jp_foredawn', 'jp_farsnow', 'jp_glowsea', 'jp_darksea')   # quarter steps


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
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies, how far off its middle and whether it is inside (below 1)."""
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
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the plan of each version: rows on the panel

# rail: the row of the gunwale; wet: the row where the hull meets the sea; shore: the row where the far coast meets the sea; ridge: the skyline as (column, row) points
PLAN = {
    True: dict(rail=38, wet=46, shore=33, sky=[(0, 1.4), (4, 2.6), (8, 4.2), (12, 6.0), (15, 8.0), (18, 9.0)],
               ridge=[(-1, 17.6), (2, 15.8), (5, 16.4), (8, 12.6), (10, 13.2), (12, 9.4), (13, 8.0), (15, 10.6), (17, 11.4), (19, 14.6), (23, 17.4), (27, 16.6), (31, 14.4), (35, 13.6), (38, 10.8), (40, 11.4), (42, 9.8), (45, 12.0), (48, 12.6),
                      (52, 15.8), (56, 17.0), (60, 16.4), (64, 18.2)]),
    False: dict(rail=45, wet=52, shore=40, sky=[(0, 1.6), (12, 2.4), (23, 4.4), (26, 6.6), (30, 8.6)],
                ridge=[(-1, 32.4), (2, 31.0), (5, 31.4), (8, 28.8), (10, 29.2), (12, 27.4), (13, 26.8), (15, 28.4), (17, 28.8), (19, 30.6), (23, 32.2), (27, 31.8), (31, 30.4), (35, 29.8), (38, 28.2), (40, 28.6), (42, 27.4), (45, 28.8),
                       (48, 29.4), (52, 31.2), (56, 32.0), (60, 31.6), (64, 32.6)]),
}
# the spurs: the column each starts at, how far down the slope (0 at the skyline), how far it drifts sideways for each row it falls, how wide its lit side is
SPURS = [(3, 0, -0.25, 3.2), (8, 0, -0.5, 2.4), (13, 0, -0.12, 4.0), (17, 0, 0.75, 2.4), (31, 0, -0.75, 2.6), (38, 0, -0.42, 2.6), (42, 0, 0.12, 4.4), (48, 0, 0.8, 2.6), (60, 0, 0.6, 3.0),
         (16.5, 0.42, 0.42, 2.0), (27, 0.40, -0.2, 2.0), (46, 0.36, 0.5, 2.0), (35, 0.45, -0.2, 1.8), (55, 0.34, -0.3, 2.0)]


def mountains(T, art):
    """The long snowy wall across the bay: jagged unequal tops, spurs that splay out below them with a pale and a dark side, dim blue at the foot."""
    P = PLAN[art]
    top = curve(P['ridge'], XX)
    on = (YY + 0.5 >= top) & (YY < P['shore'])
    deep = (YY - top) / (P['shore'] - top)
    tall = 1.0 if art else 0.62                                            # the face's range is lower, so its spurs fall faster
    best, tone = np.full((N, N), 99.0), np.zeros((N, N))
    for i, (x, low, drift, wide) in enumerate(SPURS):
        crest = curve(P['ridge'], np.float64(x))
        start = crest + low * (P['shore'] - crest)
        line = x + drift * (YY - start) / tall + 0.9 * (vn(0 * XX, YY / 2.6, 1.0, 80 + i) - 0.5)
        d = XX - line
        near = np.abs(d)
        new = (near < best) & (YY + 0.5 >= start) & (near < (99 if low == 0 else 2.6))
        best = np.where(new, near, best)
        tone = np.where(new, np.where(d >= 0, 1.0 - 0.10 * near, np.where(near < wide, -1.0, -0.35)), tone)
    step = 5.2 + 1.5 * tone - 4.6 * np.clip(deep, 0, 1) ** 1.1 + 0.7 * (vn(XX / 2.6, YY / 2.2, 1.0, 9) - 0.5)
    T.put(on, 'jp_farsnow', whole(step, 2))
    # bare rock too steep for snow, on the dark sides only
    T.lift(on & (tone < 0) & (vn(XX / 1.4, YY / 1.9, 1.0, 14) > 0.72) & (deep < 0.55), -1.2)
    # the first rose on the two highest tops
    for x, wide in ((13, 3.0), (42, 3.4)):
        high = YY - curve(P['ridge'], np.float64(x))
        rose = on & (np.abs(XX - x) < wide) & (high < (4.4 if art else 3.0)) & (tone > 0)
        T.put(rose, 'jp_firstrose', whole(7.6 - 0.9 * np.clip(high, 0, 9), 2))
    # the low coast, one dark uneven line
    T.put((YY >= P['shore'] - 1.6 - 1.3 * vn(XX / 5.0, 0 * XX, 1.0, 17)) & (YY < P['shore']), 'jp_foredawn', whole(1.6 + 0.6 * (YY < P['shore'] - 1), 4))


# ---- the light of the squid

def pulse(p, up, full, down, end):
    """`swell` for a span that may run over the loop's end."""
    return max(swell(p + k * BEATS, up, full, down, end) for k in (-1, 0, 1))


# how bright the bag is at each pose: brightest over the loop's join, sinking while the net is eased, coming back in two pulls
BRIGHT = np.array([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, .98, .95, .90, .83, .75, .66, .57, .49, .43, .39, .38, .41, .47, .54, .58, .61, .65, .72, .81, .89, .95, .99])
# how far the mesh has come up over the rail, in pixels
HAUL = [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0, 0, 0, 0, 0, 1, 2, 2, 2, 2, 2, 3, 4, 4, 4]
TIES = [8, 14, 25, 37, 43, 52]                                               # where the mesh is gathered at the rail
CORKS = [1.5, 9.5, 15, 25.5, 36, 40, 50.5, 58]                               # the floats along the net's near edge: unlike gaps


def rim(art, x, up=4):
    """The row of the net's near edge at a column: a long uneven curve from the bow round to the stern, drawn in toward the boat as the mesh comes `up`."""
    P = PLAN[art]
    u = np.clip(np.abs((np.asarray(x, float) - 30.5) / 33.0), 0, 1)
    return P['wet'] + 1 + (62.8 - 0.6 * up - P['wet'] - 1) * np.sqrt(1 - u ** 2.6) + 0.9 * np.sin(np.asarray(x, float) / 4.7 + 0.6)


def strands(art):
    """The mesh as strands: each a list of (column, row) from the rail to the net's near edge, fanning out of the gathers."""
    r = PLAN[art]['rail']
    out = []
    m = 3                                                                    # strands to a gather
    n = len(TIES) * m
    for i in range(n):
        top = TIES[i // m] + (i % m - 1) * 1.2
        foot = 0.5 + 61.0 * (i + 0.5) / n
        end = int(rim(art, foot, 0))
        wet = PLAN[art]['wet'] - r
        out.append([(top + (foot - top) * (0.75 * ease(d / (end - r) * 1.25) + 0.25 * d / (end - r)) + 1.3 * np.sin(0.62 * (d - wet) + 0.5 * i) * min(max(d - wet, 0) / 3.0, 1), r + d) for d in range(end - r + 1)])
    return out


def lip(art):
    """The upper edge of the mesh: it hangs in curves between the gathers."""
    x = XX[0]
    y = np.full(N, 99.0)
    for a, b in zip(TIES, TIES[1:]):
        u = (x - a) / (b - a)
        on = (u >= 0) & (u <= 1)
        y[on] = PLAN[art]['rail'] + 1 + (4 * u * (1 - u) * min(4.6, 0.45 * (b - a)))[on]
    return y


_FIELD = {}
SHOAL = {True: 44, False: 49}                                                # which way the shoals lie: compared, and none of these makes a letter


def field(art):
    """What stays the same in the glow: the nearness of a strand at each pixel, the bag's shape and where each squid hangs."""
    if art in _FIELD:
        return _FIELD[art]
    P = PLAN[art]
    S = strands(art)
    near = np.full((N, N), 9.0)
    for s in S:
        for x, y in s:
            near[y] = np.minimum(near[y], np.abs(XX[0] - x))
    inside = (YY >= P['wet']) & (YY < rim(art, XX, 0))
    cx, cy = 31.0, P['wet'] + 0.42 * (62 - P['wet'])
    r = np.hypot((XX - cx) / 27.0, (YY - cy) / (0.56 * (62 - P['wet'])))
    core = np.exp(-(r ** 2.2) * 1.0)
    wide = np.exp(-np.hypot((XX - cx) / 40.0, (YY - cy) / 13.0) ** 2)
    # squid under water: in short runs along the strands, thickest in the middle, and a few loose between them
    swarm = ease((vn((XX + 0.8 * YY) / 6.5, YY / 3.4, 1.0, SHOAL[art]) - 0.22) / 0.5)          # they gather in shoals with darker water between
    squid = {}
    for i, s in enumerate(S):
        for x, y in s:
            x = int(round(x))
            run = float(_hash(i, (y + 7 * i) // 3, 33))
            if y >= P['wet'] and 0 <= x < N and run < 0.10 + 0.62 * core[y, x] * swarm[y, x] and _hash(x, y, 37) < 0.78:
                squid[x, y] = 0.35 + 0.65 * float(_hash(i, (y + 7 * i) // 3, 34))
    for y in range(P['wet'], N):
        for x in range(N):
            if inside[y, x] and (x, y) not in squid and _hash(x, y, 39) < 0.30 * core[y, x] * swarm[y, x]:
                squid[x, y] = 0.3 + 0.4 * float(_hash(x, y, 34))
    squid = [(x, y, k) for (x, y), k in sorted(squid.items())]
    # and on the mesh that hangs down the boat's side: the strand, how far along it, how bright
    held = [(i, d, 0.4 + 0.6 * float(_hash(i, d, 36))) for i in range(len(S)) for d in range(0, 20) if _hash(i, d, 35) < 0.10 + 0.030 * d]
    _FIELD[art] = dict(near=near, core=core, swarm=swarm, wide=wide, squid=squid, held=held, strands=S)
    return _FIELD[art]


# squid that slip free: each trail a curve from the bag out into the sea, (columns, rows below the hull's waterline)
TRAILS = [((12, 2), (5, -1), (-1, -4)), ((9, 9), (4, 12), (-1, 16)), ((52, 2), (58, -1), (64, -3)), ((53, 9), (59, 12), (64, 16)), ((22, 11), (14, 15), (5, 17)), ((42, 11), (50, 15), (60, 17))]


def sea(art, p):
    """The near sea: black blue, lit from inside. Everything keeps its place; only the light swells, sinks and spreads, a part of a step at a time."""
    P, F = PLAN[art], field(art)
    b = BRIGHT[p]
    out = pulse(p, 11, 19, 20, 29)                                          # the light let go, spreading
    age = (p - 11) / 9.0
    ring = np.hypot((XX - 31) / 40.0, (YY - P['wet'] - 3) / 13.0)
    wave = out * np.exp(-((ring - 0.35 - 0.7 * np.clip(age, 0, 1.3)) / 0.4) ** 2)
    inside = (YY >= P['wet']) & (YY < rim(art, XX, HAUL[p]))
    long = vn(XX / 7.0, YY / 1.2, 1.0, 51) - 0.5
    far = np.clip((P['wet'] - YY) / 8.0, 0, 1)
    step = 1.5 + 1.1 * long - 0.4 * far + inside * b * (0.5 + F['core'] * (2.0 + 2.2 * F['swarm']) + 0.8 * F['core'] * (np.exp(-F['near'] ** 2 * 2.0) - 0.35)) + 1.2 * F['wide'] * (YY >= P['wet']) + 1.3 * wave * (YY >= P['wet'] - 4)
    st = whole(step, 4)
    for x, y, k in F['squid']:
        st[y, x] = step[y, x] + (1.0 if inside[y, x] else 0.4) * (0.6 + 3.6 * k ** 1.4 * (0.5 + 0.5 * F['core'][y, x])) * (0.45 + 0.55 * max(b, wave[y, x]))
    for j, pts in enumerate(TRAILS):
        a = np.array(pts, float)
        for i in range(9):
            t = i / 8.0 * 2
            q = int(min(t, 1.999))
            u = t - q
            x = round(float(a[q][0] * (1 - u) + a[q + 1][0] * u + 1.4 * (_hash(i, j, 61) - 0.5)))
            y = P['wet'] + round(float(a[q][1] * (1 - u) + a[q + 1][1] * u + 2.4 * (_hash(i, j, 62) - 0.5)))
            if 0 <= x < N and P['wet'] - 3 <= y < N:
                late = pulse(p, 11 + i * 0.8, 15 + i * 0.8, 18 + i * 0.7, 26 + i * 0.5)
                st[y, x] = max(st[y, x], step[y, x] + (1.6 + 1.0 * float(_hash(i, j, 63))) * (0.45 + 1.55 * late) - 0.05 * i)
    return np.clip(whole(st, 4), 0, 9.75)


def corks(im, art, p):
    """The net's near edge: a thin wet rope with floats at uneven gaps, their undersides blue."""
    b = BRIGHT[p]
    y = rim(art, XX[0], HAUL[p])
    for x in range(1, 62):
        r = int(round(y[x]))
        if r < N and vn(x / 2.3, 0.0, 1.0, 91) > 0.3:
            im[r, x] = colours('jp_twine', whole(np.array(3.4 + 1.6 * b), 2))
    for c in CORKS:
        x, r = int(round(c)), int(round(float(rim(art, c, HAUL[p]))))
        for dx, dy, s in ((0, -1, 6.4), (1, -1, 5.6), (-1, 0, 4.6), (0, 0, 5.0), (1, 0, 4.6), (2, 0, 3.8)):
            if 0 <= x + dx < N and 0 <= r + dy < N:
                im[r + dy, x + dx] = colours('jp_oilskin_orange', np.array(s - 0.4))


# ---- the boat

BOW, STERN = 1, 62


def sheer(x):
    """How far the gunwale rises above its middle at a column: a high bow at the left, a little lift at the stern."""
    u = np.clip((12 - x) / 10.0, 0, 1)
    v = np.clip((x - 52) / 8.0, 0, 1)
    return 3.4 * u ** 2 + 0.9 * v ** 2


def hull(T, art, p):
    P = PLAN[art]
    top = np.round(P['rail'] - sheer(XX))
    raked = BOW + 0.55 * np.clip(YY - P['rail'] + 3, 0, 20)                  # the stem slants back to the waterline
    stern = STERN - 0.16 * (YY - P['rail'])
    on = (YY >= top) & (YY < P['wet'] + 1) & (XX >= raked) & (XX <= stern)
    d = (YY - P['rail']) / float(P['wet'] - P['rail'])
    glow = BRIGHT[p] * np.exp(-((XX - 31) / 24.0) ** 2)
    T.put(on, 'jp_nighthull', whole(4.6 + 0.5 * vn(XX / 9.0, YY / 2.0, 1.0, 5) + np.clip(d, 0, 1) ** 1.5 * (0.3 + 1.6 * glow), 2))
    T.put(on & (YY == top + 2), 'jp_oilskin_orange', whole(1.8 + 2.0 * np.clip((XX - 20) / 40.0, 0, 1), 2))        # one painted stripe
    T.put(on & (YY == top), 'jp_rope', whole(2.8 + 3.6 * np.clip((XX - 6) / 50.0, 0, 1) ** 1.3, 2))                # the gunwale, lamplit toward the stern
    T.put(on & (YY == top + 1), 'jp_timber', 2.2)


def lamp(T, art):
    """A working lamp with a dark shade, low on a short thick post at the stern."""
    r = PLAN[art]['rail']
    T.put(box(60, r - 9, 61, r - 2), 'jp_steel', 2.6)
    T.put(box(61, r - 9, 61, r - 2), 'jp_steel', 1.6)
    T.sprite(['.ddddd', 'dddddd', 'wwwwy.', '.wwy..'], 57, r - 9, dict(d=('jp_steel', 2.2), w=('jp_lamp', 9.4), y=('jp_lamp', 7.0)))


def halo(im, art):
    """The lamp's small warm breath on the dark behind it, through rose."""
    r = PLAN[art]['rail'] - 9
    d = np.hypot(XX - 59, (YY - r) * 1.1)
    q = np.round(np.clip(1 - d / 9.0, 0, 1) ** 1.6 * 6) / 6 * 0.34
    im += (np.array([255, 170, 110.0]) - im) * q[..., None]


# ---- the crew

HEADS = {
    # an older man: short grey hair, tanned
    'a': {'on': ['..hhhh..', '.hihihh.', '.hhhsss.', 'hhhssel.', '.hESssln', '..Sssll.', '..Sssms.', '...SSs..'],
          'down': ['..hhhh..', '.hihihh.', '.hhhhhs.', 'hhhhsss.', '.hEssel.', '..Sssssn', '...Ssms.', '...SSs..'],
          'glad': ['..hhhh..', '.hihihh.', '.hhhsss.', 'hhhssel.', '.hESssln', '..SssMM.', '..Sssms.', '...SSs..']},
    # a woman with deep brown skin, her curls gathered high at the back
    'b': {'on': ['hh.hhhh..', 'hihhihhh.', 'hhhhhlll.', '.hhhslel.', '..hEsslln', '...Sssll.', '...Ssslm.', '....SSs..'],
          'down': ['.h.hhhh..', 'hihhihhh.', 'hhhhhhhl.', 'hhhhhsll.', '..hEslel.', '...Ssslln', '....Sslm.', '....SSs..'],
          'glad': ['hh.hhhh..', 'hihhihhh.', 'hhhhhlll.', '.hhhslel.', '..hEsslln', '...SssmM.', '...Ssslm.', '....SSs..']},
    # the youngest: a black bob to the jaw
    'c': {'on': ['..hhhh..', '.hihhhh.', '.hhhhss.', 'hhhhsel.', 'hhhEssln', 'hhhSssl.', '.hhSsms.', '...SSs..'],
          'down': ['..hhhh..', '.hihhhh.', '.hhhhhs.', 'hhhhsss.', 'hhhEsel.', 'hhhSsssn', '.hh.Sms.', '...SSs..'],
          'glad': ['..hhhh..', '.hihhhh.', '.hhhhss.', 'hhhhsel.', 'hhhEssln', 'hhhSsmM.', '.hhSsms.', '...SSs..']},
    # a man of middle age: dark brown hair, a short beard along the jaw
    'd': {'on': ['..hhhh..', '.hihihh.', '.hhhsss.', '.hhssel.', '.hESssln', '.hBSsml.', '..BBBBB.', '...BBs..'],
          'down': ['..hhhh..', '.hihihh.', '.hhhhhs.', '.hhhsss.', '.hhEsel.', '..BSsssn', '..BBBmB.', '...BBB..'],
          'glad': ['..hhhh..', '.hihihh.', '.hhhsss.', '.hhssel.', '.hESssln', '.hBSsmM.', '..BBBBB.', '...BBs..']},
}
BODY = ['..kkkk.....',
        '.kccccc....',
        '.ccccccc...',
        '.Ccccccc...',
        '.Ccccccc...',
        '.CCccccc...',
        '.CCccccc...',
        '.CCccccc...']
LEAN = ['...kkkkk...',
        '..kcccccc..',
        '..ccccccc..',
        '.Cccccccc..',
        '.Ccccccc...',
        '.CCccccc...',
        '.CCccccc...']
INK = {
    'a': dict(h=('jp_hair', 7.6), i=('jp_hair', 8.8), s=('jp_skin', 6.0), l=('jp_skin', 6.8), S=('jp_skin', 4.6), E=('jp_skin', 5.0), n=('jp_skin', 7.0), e=('jp_hair', 0.0), m=('jp_skin', 4.0), M=('jp_bean', 2.4),
              c=('jp_oilskin_orange', 5.4), C=('jp_oilskin_orange', 3.6), k=('jp_oilskin_orange', 4.4)),
    'b': dict(h=('jp_hair', 0.5), i=('jp_hair', 2.4), s=('jp_skin', 3.0), l=('jp_skin', 3.8), S=('jp_skin', 2.0), E=('jp_skin', 3.4), n=('jp_skin', 4.2), e=('jp_hair', 0.0), m=('jp_skin', 2.0), M=('jp_bean', 1.8),
              c=('jp_paint_yellow', 5.6), C=('jp_paint_yellow', 3.8), k=('jp_paint_yellow', 4.6)),
    'c': dict(h=('jp_hair', 0.6), i=('jp_hair', 2.6), s=('jp_skin', 7.4), l=('jp_skin', 8.2), S=('jp_skin', 5.6), E=('jp_skin', 6.2), n=('jp_skin', 8.4), e=('jp_hair', 0.0), m=('jp_skin', 5.0), M=('jp_bean', 2.6),
              c=('jp_cloth_teal', 5.4), C=('jp_cloth_teal', 3.4), k=('jp_cloth_teal', 4.4)),
    'd': dict(h=('jp_hair', 3.0), i=('jp_hair', 4.4), B=('jp_hair', 4.0), s=('jp_skin', 6.8), l=('jp_skin', 6.4), S=('jp_skin', 7.4), E=('jp_skin', 6.6), n=('jp_skin', 6.8), e=('jp_hair', 0.0), m=('jp_skin', 4.4), M=('jp_bean', 2.4),
              c=('jp_paint_yellow', 5.0), C=('jp_paint_yellow', 6.4), k=('jp_paint_yellow', 4.2)),
}
INK['d'].update(c=('jp_cloth_red', 5.2), C=('jp_cloth_red', 6.4), k=('jp_cloth_red', 4.2))
SLEEVE = {'a': ('jp_oilskin_orange', 6.2), 'b': ('jp_paint_yellow', 6.6), 'c': ('jp_cloth_teal', 6.4), 'd': ('jp_cloth_red', 6.0)}
PALM = {'a': 6.2, 'b': 3.4, 'c': 7.6, 'd': 6.6}


BONE = 3.65                                                               # half an arm: 7.3 px from the shoulder over the elbow to the hand, near and far, in every pose


def elbow(a, b, side):
    """The elbow of an arm between shoulder a and hand b, behind and below the line between them for somebody who faces `side` (1 right, -1 left); the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, pts, ramp, step, skin=None):
    """An arm: shoulder, elbow, hand, two pixels thick, darker beneath, the hand in skin at its end."""
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    for x, y, steep in path:                                               # the second pixel lies under a level part and beside a hanging one
        T.dot(round(x) + (1 if steep else 0), round(y) + (0 if steep else 1), ramp, step - 1.2)
    for x, y, _ in path:
        T.dot(round(x), round(y), ramp, step)
    if skin is not None:
        x, y = pts[-1]
        for dx, dy, s in ((0, 0, 0.6), (1, 0, 0.6), (0, 1, -0.4), (1, 1, -0.4)):
            T.dot(x + dx, y + dy, 'jp_skin', skin + s)


# what each does at each pose. L leaning over the rail, hands low on the mesh; M half way; P pulled back, the mesh at the chest; E easing it out
ACTS = 'LLLLLLLLLLMMMMEEEELLMMPPLLMMPPLL'
assert len(ACTS) == BEATS
WHO = [('a', 3, False, 0), ('b', 15, False, 0), ('c', 27, False, 1), ('d', 45, True, 1)]        # who, the body's column, facing left, poses late
STANCE = {'L': ('down', 3), 'M': ('on', -1), 'P': ('on', -3), 'E': ('on', 1)}             # the head, the hands' rows below the rail


def stance(who, q):
    """What one does at a pose: the act, the head, the hands' row from the rail."""
    q %= BEATS
    face, hand = STANCE[ACTS[q]]
    act = ACTS[q]
    if who == 'c' and 4 <= q <= 12:
        return 'M', 'glad' if 6 <= q <= 11 else 'on', 0
    if who == 'd' and 2 <= q <= 13:
        return 'M', 'glad' if 8 <= q <= 12 else 'on', 0
    if who == 'b' and 7 <= q <= 11:
        return 'M', 'glad', 1
    return act, face, hand


def crew(T, art, p):
    """All four, waist up behind the rail: the bodies and heads; the arms come later, in front of the rail (`arms`)."""
    r = PLAN[art]['rail']
    for (who, x, left, late), warm in zip(WHO, (0.6, 0.8, 0.9, 1.1)):
        act, face, _ = stance(who, p - late)
        rows, bent = (LEAN, 1) if act == 'L' else (BODY, 0)
        back = -1 if act == 'P' else 0
        s = -1 if left else 1
        body = T.sprite(rows, x + s * back, r, INK[who], flip=left)
        T.lift(body & ~shifted(body, -1, 0), warm)                              # the lamp stands at the right: it picks out each back or chest on that side
        head = HEADS[who][face]
        w = len(head[0])
        off = back + (4 if bent else 1) - (w - 8)
        T.sprite(head, x + off if not left else x + 11 - w - off, r - len(rows) + 1 + bent, INK[who], flip=left)


def palm(p):
    """Where the open hand with the one squid is, from the rail; None when it is on the mesh."""
    return {3: -1, 4: -3, 5: -5, 12: -4, 13: -1}.get(p, -6 if 6 <= p <= 11 else None)


def reaches(art, p):
    """Both arms of each at a pose: who, then the far and the near arm as (column, row) points: shoulder, elbow, hand."""
    r = PLAN[art]['rail']
    out = []
    for who, x, left, late in WHO:
        act, _, hand = stance(who, p - late)
        q = palm(p)
        m = (lambda a, x=x: x + a) if not left else (lambda a, x=x: x + 9 - a)      # a column from the back forward; a hand is two wide
        if act == 'L':
            far, near = [(9, -4), (10, hand)], [(4, -4), (4, hand)]
        elif act == 'E' or hand > 0:
            far, near = [(6, -5), (10, hand)], [(3, -4), (6, hand + 1)]
        elif act == 'P':
            far, near = [(6, -5), (10, hand)], [(2, -5), (6, hand + 2)]
        else:
            far, near = [(6, -5), (11, hand)], [(2, -5), (6, hand + 1)]
        if who == 'd' and q is not None:
            far = [(6, -5), (10, q + 1)]
        if who == 'c' and 8 <= p <= 11:                                     # she puts out a hand to the little light
            far = [(6, -5), (12, -5)]
        arm = []
        for a, b in (far, near):
            a, b = (m(a[0]), r + a[1]), (m(b[0]), r + b[1])
            arm.append([a, elbow(a, b, -1 if left else 1), b])
        out.append((who, *arm))
    return out


def arms(T, art, p):
    """The arms, from the shoulder over the rail to the mesh."""
    for who, far, near in reaches(art, p):
        ramp, st = SLEEVE[who]
        limb(T, far, ramp, st - 0.8, PALM[who])
        limb(T, near, ramp, st, PALM[who])


def handfuls(im, art, p):
    """The mesh each has pulled up to the chest: a gathered wet handful between the hand and the rail, squid caught in its folds."""
    r, b = PLAN[art]['rail'], BRIGHT[p]
    for k, (who, far, near) in enumerate(reaches(art, p)):
        for j, pts in enumerate((far, near)):
            x, y = pts[-1]
            if y > r - 2 or (palm(p) is not None and who in 'cd'):          # an open hand holds no mesh
                continue
            for row in range(y + 1, r + 2):
                wide = 1 + (row > y + 2)
                for dx in range(-(wide - 1), wide + 1):
                    c = int(x) + dx
                    s = 4.6 - 1.4 * ((c + row // 2) % 2)
                    im[row, c] = colours('jp_twine', np.array(s))
                    if _hash(c - x, row - r, 90 + 2 * k + j) < 0.30:
                        im[row, c] = colours('jp_glowsea', whole(np.array(6.4 + 2.2 * b), 2))


def spark_bodypalm(p):
    """The one squid while it lies on the hand: its column, and its row from the rail."""
    q = palm(p)
    return None if q is None else (44, q)


def let_go(art, p):
    """The same squid tipped back over the side: it drops, and swims off out of the net's open edge, dimmer as it goes down. Its column, row and strength."""
    P = PLAN[art]
    low = 62 - P['wet']
    way = {14: (43, P['rail'] + 3, 9.0), 15: (43, P['rail'] + 6, 9.0), 16: (44, P['wet'] + 1, 9.6), 17: (46, P['wet'] + 0.2 * low, 9.4), 18: (48, P['wet'] + 0.3 * low, 9.2), 19: (51, P['wet'] + 0.42 * low, 8.8),
           20: (54, P['wet'] + 0.55 * low, 8.4), 21: (57, P['wet'] + 0.7 * low, 7.6), 22: (60, P['wet'] + 0.82 * low, 6.6), 23: (62, P['wet'] + 0.95 * low, 5.4)}
    return way.get(p)


# ---- the mesh over the boat's side

def mesh(im, art, p):
    """The net from the hands over the rail and down the boat's side: dark wet twine with a thin blue glow in it and the squid that hang on it. The hull shows through."""
    P, F = PLAN[art], field(art)
    r, b, up = P['rail'], BRIGHT[p], HAUL[p]
    edge = lip(art)
    on = (YY >= edge) & (YY < P['wet'] + 1) & (XX >= TIES[0] - 1) & (XX <= TIES[-1] + 1)
    d = np.clip((YY - r) / float(P['wet'] - r), 0, 1)
    veil = whole(1.4 + 3.4 * b * d ** 1.4, 2)
    im[on] = (im * 0.22 + colours('jp_glowsea', veil) * 0.78)[on]
    for i, s in enumerate(F['strands']):
        for x, y in s:
            x = int(round(x))
            if y <= P['wet'] and 0 <= x < N and y >= edge[min(max(x, TIES[0]), TIES[-1])] - 0.5:
                im[y, x] = colours('jp_twine', whole(np.array(4.0 + 1.6 * b * d[y, x] - 1.2 * (i % 2)), 2))
    for x in range(TIES[0], TIES[-1] + 1):                               # the edge rope, hanging in curves from hand to hand
        im[int(round(edge[x])), x] = colours('jp_twine', np.array(6.4 if x % 5 else 4.4))
    for i, j, q in F['held']:
        y = r + j - up
        if r + 1 < y <= P['wet'] and y - r < len(F['strands'][i]):
            x = int(round(F['strands'][i][y - r][0]))
            if 0 <= x < N and y >= edge[min(max(x, TIES[0]), TIES[-1])] - 0.5:
                im[y, x] = colours('jp_glowsea', whole(np.array(5.6 + 3.6 * q * (0.4 + 0.6 * b)), 2))


# ---- light on people

def lit(T, art, p):
    """The blue from below on whoever stands over the net, strongest low down and on what faces down; and near the one squid on the palm."""
    r = PLAN[art]['rail']
    im = np.zeros((N, N, 3))
    T.lay(im)
    on = T.step >= 0
    high = np.clip((r - YY) / 16.0, 0, 1)
    under = on & ~shifted(on, 0, -1)
    k = BRIGHT[p] * (0.62 * (1 - high) ** 1.7 + 0.22 * under)
    s = spark_bodypalm(p)
    if s:
        k = k + 0.42 * np.clip(1 - np.hypot(XX - s[0], YY - r - s[1]) / 7.0, 0, 1)
    skin = T.isa('jp_skin')
    k = np.where(skin, 0.42 * k + 0.20 * BRIGHT[p] * under * (1 - high), k)
    k = np.round(np.clip(k, 0, 1) * 8) / 8
    add = np.array([10, 95, 215.0]) * (0.30 + 0.70 * im / 255.0) * k[..., None]
    return np.clip(im * (1 - 0.18 * k[..., None]) + add, 0, 255), on


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'jp_foredawn', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        mountains(T, art)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _STILL[art] = im
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    im = still(art).copy()
    water = YY >= P['shore']
    im[water] = colours('jp_glowsea', sea(art, p))[water]
    halo(im, art)
    H = Tones()
    lamp(H, art)
    H.lay(im)
    C = Tones()
    crew(C, art, p)
    col, on = lit(C, art, p)
    im[on] = col[on]
    s = spark_bodypalm(p)
    if s:                                                                  # its small light on the dark air round the hand
        q = np.round(np.clip(1 - np.hypot(XX - s[0], YY - P['rail'] - s[1]) / 4.6, 0, 1) * 4) / 4 * 0.55
        q = np.where(on, 0, q)[..., None]
        im = im * (1 - q) + colours('jp_glowsea', np.full((N, N), 5.6)) * q
    H = Tones()
    hull(H, art, p)
    H.lay(im)
    mesh(im, art, p)
    corks(im, art, p)
    handfuls(im, art, p)
    A = Tones()
    arms(A, art, p)
    col, on = lit(A, art, p)
    im[on] = col[on]
    if s:
        x, y = s[0], P['rail'] + s[1]
        for dx, dy, v in ((0, 0, 9.75), (1, 0, 8.6), (-1, 0, 6.6)):
            im[y + dy, x + dx] = colours('jp_glowsea', np.array(v))
    s = let_go(art, p)
    if s:
        x, y = s[0], int(round(s[1]))
        for dx, v in ((0, 0), (-1, -1.6)) if p > 16 else ((0, 0),):
            im[y, x + dx] = colours('jp_glowsea', np.array(s[2] + v))
    return im


def dark_marks(art, p):
    """The pixels of the mouths and of the deep brown face's shaded side at a pose."""
    C = Tones()
    crew(C, art, p)
    r = PLAN[art]['rail']
    return [(int(y), int(x)) for y, x in np.argwhere(C.isa('jp_bean') | (C.isa('jp_skin') & (C.step <= 2.1) & (YY < r)))]


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '087A 156F 3B65 0880 1780 4180 0880 1980 4780 0980 1C82 4C7E 0A77 1E91 526E 0A80 2486 607D 0A84 27A8 696E 0A96 20A9 5875 0B81 2A99 726A 0B82 2E96 7A7D 0B82 3289 8279 0C80 3580 8B80 0C80 3880 9480 0C80 3C80 9C80 0D80 4280 A480 0E80 4980 AC80 0EA4 19A4 45EC 0F80 5080 B580 1080 5680 BD80 1180 5C80 C580 1271 1E83 4F38 1280 637E CE7E 1380 6A80 D680 1480 7080 DE80 15D4 31FF 70E9 15FE 3914 800E 1629 2B62 63F4 172A 3ECE 8DC8 179E 1610 2E5D 183F 1255 2455 1852 202C 4610 1880 1A80 3880 189A 4622 9CFA 192C 2568 559F 1B5C 51C3 AA3A 1B80 8980 9F80 1B80 8E80 AF80 1B80 9380 BE80 1B80 9880 CE80 1C80 7A80 E280 1DB8 5C55 B7B8 1EBC 2C87 5E43 205B 4937 56C9 22B0 33B0 67D0 2480 5080 5E80 2593 8493 E586 27BC 3AFD 7201 2850 BE9C FF80 2874 2914 4BA8 2880 B880 F180 2980 AE80 D080 2980 B380 E080 2A80 5A80 6680 2A80 A480 B080 2AAB 52C5 9A54 2B58 A9FE BFEF 2DBE 35AC 5F5E 2E2A 425B 7A13 2E80 2080 2880 2E80 8D80 E880 346A C5FE FAE9 3478 5274 849F 3480 C080 EA80 3580 BB80 D980 35EF 4B56 830E 363D 2788 3215 3680 6781 7180 3680 9780 EC80 3680 B680 C880 3A7D 5B78 8F88 3D91 3676 498C 3E76 5434 8B23 3E7E A17D F07E 3EFD 4A12 6CCE 3F4C D480 FF80 3F80 3080 3880 4080 2C80 2E80 4080 CD80 F380 4099 63FB 9B03 4180 1E80 3280 4180 C880 E280 4280 7480 7C80 4280 C280 D180 4380 BD80 C080 4580 5C80 9480 4783 AA84 F381 4B80 2780 4080 4C80 2380 3580 4E80 8180 8780 4FC9 4953 570A 5081 B483 F681 50DB 65BE 9BDF 50E6 59FC 840E 5233 4119 4300 5382 3C75 3665 5880 BE80 FA80 5B52 7142 A483 5E83 E74C FF80 605B 4136 3212 6180 DD80 F180 6280 D780 DF80 6380 4280 5080 6480 D280 CE80 6580 3E80 4580 6680 3A80 3B80 669B 7C51 AC25 6780 9980 9C80 6880 3680 3080 6A80 C680 FA80 7339 85E2 B302 7480 7340 8F40 7BB1 CD95 FB80 7D80 5C80 6180 7E80 2C80 2C80 7E80 9180 BC80 7F80 5880 5680 8280 5480 4C80 8480 4F80 4180 8680 4B80 3680 8680 6C80 4F80 8C8D D486 FC80 9068 8E88 BC8B 9080 3580 2880 9380 7880 5480 94ED 57A4 3CA4 9E80 6980 5280 9E80 DC80 FC80 A022 4BA7 802D A080 8480 5A80 A180 3E80 2580 A180 6580 4780 A180 9C80 A280 A328 9F01 B3DD A480 6080 3C80 A480 9780 9380 A690 4314 6898 A780 9280 8480 AA89 531E 3C0B AB80 3C80 5680 AB80 8F80 6280 AE9C 7203 51F7 AF61 3752 4943 AFC9 45DB 22BF B07A E47D FD80 B0DD 8768 A93A B180 6E80 4680 B280 6180 8A80 B380 6680 4E80 B580 5C80 7F80 B680 9A80 6B80 B780 6180 4480 B980 5880 7480 BA80 5D80 3B80 BC80 5480 6980 BD72 813A 5C79 BE05 58D9 3054 BE80 7B80 4F80 C080 5080 5D80 C169 EC6F FE79 C180 A580 7480 C380 4B80 5280 C780 4780 4780 C780 7E80 5680 C7F0 6534 36C4 C87C 557B 1F7F C904 8DAA 654D C934 AADE 9774 CB80 6080 2B80 CB80 7980 4C80 CB80 CB80 D080 CD40 6CD0 7C40 CD80 A580 8980 CD80 B380 5880 CE0C 5610 57BD CE99 8988 5904 CF80 7580 4280 CF80 C580 BE80 CF9C B480 80F1 D052 C4B9 6BFE D080 6880 7080 D180 5180 4A80 D180 5E80 2280 D180 A080 7C80 D180 AD80 4D80 D280 F380 FE80 D29E 9C07 ACF8 D30D 6FF2 371E D480 6380 6480 D480 9B80 6F80 D480 A880 4380 D480 BF80 6080 D580 8580 4F80 D680 7880 7E80 D880 A380 3880 D880 B980 5580 D936 9680 614F D937 5E9A 5758 D980 8180 4580 DA49 C4A3 B8D3 DA80 7480 7280 DC80 A780 7E80 DC80 B480 4B80 DD38 BCFE AB1E DD80 7C80 3B80 DE80 6C80 2580 DF70 6E8F 63AD DF80 9180 5380 DF80 DC80 7C80 E080 A280 7080 E080 AF80 4080 E080 B980 9B80 E168 F722 AC0B E180 7780 3180 E280 9A80 9B80 E380 8D80 4980 E380 D780 7180 E480 B380 8D80 E4FB E7BD 85E1 E680 9580 8E80 E6F4 EFB7 9B9B E780 D180 6580 E880 8880 3E80 E880 AE80 7E80 E8EB C514 AB21 E9BC EB34 8FDA EA80 9080 8180 EB80 CC80 5A80 EC80 BF80 9B80 EE80 8B80 7380 EF0E E404 8055 F02E 7EE6 2B4C F080 BA80 8C80 F080 C680 4E80 F0D4 D242 BA4F F180 DA80 C980 F28E DE1C 72C8 F480 CC80 AA80 F68B D744 636C F880 C680 9A80 FF80 F180 C780'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dawn')


if __name__ == '__main__':
    skies = {'foredawn': [(y, pk.shade('jp_foredawn', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    # the small darks of the faces keep their own colours through the palette fit
    faces = sorted({hexc(film(v)[k][y, x]) for v in (True, False) for k in range(FRAMES) for y, x in dark_marks(v, beat(k))})
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies, keep=faces)
    pk.finish(problems, code)
