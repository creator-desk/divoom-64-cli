"""horn-island: sanderlings follow each wave out and race the next one home, and one of them stays too long over a find; the Gulf beach of Horn Island, Mississippi, for 21 February 2029, on a 64x64 LED panel.

The picture. An empty white beach at sunrise, seen from low down and looking east along the shore: dunes with sea oats and the dune's shade on the left, the Gulf on the right, the sun just out of the water. A dead pine, silver and broken, leans back over the dunes from a foot drifted with sand. A small orange tent stands on open sand with the light coming through it, a blue-green kayak lies above the tide line with its paddle beside it and a faint mark where it was drawn up. Nobody is seen. Four sanderlings keep to the wet sand.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Three waves of different reach. The birds run down behind the water, peck, and are back up before the next one, always just dry. In front of the big wave the nearest bird has found something and does not look up; the water goes round its legs, it hops, and it is the last one home. By then the water has turned, so the last one up is the first one down again.

How the loop closes. The three waves follow each other round the loop without a seam, each one starting far out as a fold in the water; the wash smooths the sand, so there is no trace to lose. The sun stands still: in ten seconds it climbs a small part of its own width, less than a pixel. Only the dashes of its light on the water drift a pixel to and fro.

The face. The same beach with the horizon at row 32; clock and date stand in the light text pair on the clear blue sky, and nothing changes above row 28. On the art version the horizon is at row 23, the pine taller and thin bars of cloud are lit from below.

Facts, each from a page that was read. National Park Service, Gulf Islands National Seashore: Horn Island is wilderness, about 10 miles long and at most a mile wide, its highest point about 20 feet; it is reached by private boat only; camping is not allowed on or beyond the dunes, on vegetation or in posted areas, so the tent stands on bare sand between the tide line and the dunes; sea oats build the foredunes; sanderlings are 7 to 8 inches long, forage there in fall and winter and pick and probe the wet sand left by waves. Outdoor Alabama: on the Gulf Coast sanderlings are common in winter, pale grey and white with black bill and legs, running down with the water and back before the next wave. The National Parks Conservation Association: Horn Island lies 8 miles offshore, some reach it by kayak, and there are ghost forests of dead trees. Wikipedia: the winter sanderling's dark shoulder; sea oats and tall pines on the island; slash pine 18 to 30 m high, 0.6 to 0.8 m thick; solo sea kayaks 3.0 to 5.5 m long.
The sun: at 30.2 degrees north it rises on 21 February at a bearing of about 103 degrees, 13 south of east (computed). Looking east along the beach it comes up to the right of where the beach runs out of sight, over the water, as drawn.

Sizes. The eye is about 1.2 m above the sand, which gives the scale at every row. At the tent's foot a metre is about 8 px: the tent, 1.1 m by general knowledge, is 9 px high and 2 m wide. The pine is a broken snag of 31 px, 4 m on the art version and 6 m on the face, with a trunk of half a metre; a whole slash pine would be 18 m or more.

Not to that scale. The sanderlings are too large, or they would be dots: 0.19 m would be 5 to 6 px for the nearest and 2 for the farthest, and they are 10 and 6 px long with the bill, so from 1.6 times life size near the eye to three times far off. The kayak is too small: 4.5 m at the tent's scale would be 36 px and it is 22, partly because it lies turned from the eye. The sun's disc is many times too wide. The wash runs up and back in about three seconds, faster than a real one.

New in the series: the ramps ms_firstblue, ms_gulfdawn, ms_wetshine, ms_sandlingback, ms_deadpine, ms_tentglow; `across`, `wave_at`, `front`, `tracks`, `glitter`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'horn-island'
FRAMES, SPEED = 48, 200
META = {"title": "Horn Island", "category": "nature",
        "description": "Sunrise on an empty white barrier island off Mississippi: a small tent, a kayak drawn up on the sand, a dead pine leaning over the dunes. Sanderlings chase every wave out and race the next one home. One stays too long over a good find and gets its feet wet, and so it is the first one down again. "
                       "#mississippi #beach #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ms_whitesand': pk.make_ramp(['#54548A', '#8E84AC', '#C8AEB8', '#F0D0BC', '#FFEAD0', '#FFFAEE']),
    'ms_firstblue': pk.make_ramp(['#203C78', '#35609C', '#7C96C0', '#D8A8B4', '#FFC890', '#FFF2C4']),
    'ms_gulfdawn': pk.make_ramp(['#10304C', '#1C5470', '#3C7E90', '#84AEB0', '#F0D0A4', '#FFF6D8']),
    'ms_wetshine': pk.make_ramp(['#34365E', '#5C5684', '#8C789C', '#C29CA4', '#F8C898', '#FFF4D0']),
    'ms_sandlingback': pk.make_ramp(['#14141E', '#3E4256', '#787E8C', '#B0B4B8', '#E6E6E2', '#FFFEF8']),
    'ms_deadpine': pk.make_ramp(['#241E3A', '#463E5C', '#746A7E', '#A89C9E', '#E4CCB0', '#FFF0CC']),
    'ms_tentglow': pk.make_ramp(['#4A1C38', '#93382E', '#D2642C', '#F69A40', '#FFCC78', '#FFF2C0']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'ms_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'ms_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('ms_firstblue', 'ms_gulfdawn', 'ms_wetshine', 'ms_foam',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: hz, the horizon; vp, the column where the beach runs out of sight; sun, its column
PLAN = {
    True: dict(hz=23, vp=44, sun=55, sky=[(0, .4), (8, 1.2), (14, 2.6), (19, 4.8), (23, 7.2)],
               dune=[(0, 17), (5, 16), (11, 18), (17, 20), (25, 21.2), (34, 22.2), (44, 23)], foot=[(0, 35), (14, 31), (28, 26), (44, 23)],
               pine=[(12.6, 32), (10.6, 24), (8.6, 15), (6.6, 7), (5.4, 1.6)], tent=(16, 33), kayak=(0, 43)),
    False: dict(hz=32, vp=44, sun=55, sky=[(0, .4), (12, .9), (24, 1.6), (26, 2.6), (29, 5.2), (32, 7.6)],
                dune=[(0, 27), (4, 26), (9, 28), (15, 29.4), (24, 30.4), (33, 31.4), (44, 32)], foot=[(0, 41), (14, 38), (28, 35), (44, 32)],
                pine=[(11, 38), (8.8, 30), (6.6, 20), (4.6, 12), (3.6, 7)], tent=(16, 41), kayak=(0, 48)),
}
BASE = .34                                                                    # slope of the waterline between two waves; larger is farther out to sea
TIDE = -.68                                                                   # the highest the water comes in this loop


def ground(art):
    """Rows below the horizon, 0 at the horizon to 1 at the lowest row."""
    hz = PLAN[art]['hz']
    return np.clip((YY + .5 - hz) / (N - hz), 0, 1)


def across(art, k, rows=None, seed=0):
    """The column of a line along the beach at each row: all of them meet where the beach runs out of sight. k: its slope; seed: its own scallops."""
    g = PLAN[art]
    d = (YY[:, 0] if rows is None else np.asarray(rows, float)) + .5 - g['hz']
    u = d / (N - g['hz'])
    s = 2.4 * u * np.sin(9.5 * u + 2.1 * seed) + 1.2 * u * np.sin(21 * u + 4.0 * seed)
    return g['vp'] + d * k * (.86 + .14 * u) + s


# ---- the three waves: the pose in which each is born far out, and the slope of the line it reaches
WAVES = [(16, -.12), (26, -.28), (5, -.57)]
AWAY = 8                                                                      # poses from far out to the waterline
UP = 5                                                                        # poses up the sand
STAY = 1
DOWN = 5


def wave_at(i, p):
    """Where wave i stands in pose p: ('sea'|'up'|'stay'|'down'|None, slope, share of that part)."""
    born, top = WAVES[i]
    a = (p - born) % BEATS
    if a < AWAY:
        t = a / AWAY
        return 'sea', 2.3 + (BASE - 2.3) * (1 - (1 - t) ** 1.5), t
    a -= AWAY
    if a < UP:
        t = (a + 1) / UP
        return 'up', BASE + (top - BASE) * (1 - (1 - t) ** 1.8), t
    a -= UP
    if a < STAY:
        return 'stay', top, 1
    a -= STAY
    if a < DOWN:
        t = (a + 1) / DOWN
        return 'down', top + (BASE - top) * t ** 1.4, t
    return None, BASE, 0


def front(p):
    """The slope of the water's edge on the sand in pose p, and the wave that makes it."""
    out = (BASE, 0, None, 0)
    for i in range(3):
        what, k, t = wave_at(i, p)
        if what in ('up', 'stay', 'down') and k < out[0]:
            out = (k, i, what, t)
    return out


def dawn(art):
    """Sky, sun, sea and beach: all that never changes."""
    g = PLAN[art]
    hz = g['hz']
    T = Tones()
    s = sky_steps(g['sky'], YY)
    glow = np.exp(-(((XX - g['sun']) / 15) ** 2 + ((YY - hz) / (6 if art else 4)) ** 2))
    T.put(YY < hz, 'ms_firstblue', s + 2.2 * glow)
    if art:
        for x, y, w in ((22, 13, 16), (46, 10, 12), (28, 16, 9), (54, 15, 9)):          # thin bars of cloud, lit from below
            T.lift(box(x, y, x + w, y), 1.3)
            T.lift(box(x + 3, y - 1, x + w - 5, y - 1), -.5)
    T.sprite(['..sss..', '.sssss.', 'sssssss'], g['sun'] - 3, hz - 1, dict(s=('ms_firstblue', 10)))
    # the sea
    u = ground(art)
    sea = YY >= hz
    T.put(sea, 'ms_gulfdawn', 3.2 - 1.2 * u)
    path = np.abs(XX - g['sun']) < 1.5 + 3 * u
    T.put(sea & ~path & (_hash(np.floor((XX + 5 * YY) / 4), YY, 9) > .84), 'ms_gulfdawn', 4.4 - .8 * u)
    # wet sand up to the highest reach of the water, then dry sand
    wet = sea & (XX < across(art, BASE)[:, None])
    gold = np.exp(-((XX - g['sun']) / 12) ** 2)
    T.put(wet, 'ms_wetshine', whole(3.6 + 2.4 * gold + 1.6 * (1 - u) ** 3 + .8 * (vn(XX, YY * 2.4, 9, 3) - .5), 2))
    T.lift(wet & (_hash(np.floor((XX + 5 * YY) / 5), YY, 12) > .87), 1.0)
    dry = sea & (XX < across(art, TIDE, seed=2)[:, None])
    T.put(dry, 'ms_whitesand', whole((4.8 if art else 5.6) - .7 * u + 1.9 * (vn(XX * .8, YY * 2.2, 8, 7) - .5) + .03 * (XX - 16), 2))
    edge = dry & ~shifted(dry, -1, 0)
    T.put(edge, 'ms_whitesand', 3.0)
    for x, y, c, v in SHELLS[art]:                                            # what the last tide left along its line
        T.dot(x, y, c, v)
    return T


WRACK, PINK, PALE = ('ms_drygrass', 1.6), ('ms_tentglow', 7.4), ('ms_foam', 9.6)
SHELLS = {True: [(10, 53, *PALE), (11, 53, *PINK), (17, 59, *WRACK), (18, 59, *WRACK), (19, 59, *WRACK), (13, 57, *PALE), (6, 62, *PINK), (5, 62, *PALE)],
          False: [(18, 57, *WRACK), (19, 57, *WRACK), (12, 56, *PALE), (13, 56, *PINK), (15, 62, *WRACK), (16, 62, *WRACK), (11, 60, *PALE), (4, 62, *PINK), (3, 62, *PALE)]}


def dunes(T, art):
    g = PLAN[art]
    top = np.interp(XX[0], *zip(*g['dune']))
    low = np.interp(XX[0], *zip(*g['foot']))
    on = (YY >= np.round(top)) & (YY < np.round(low)) & (XX <= 44)
    d = (YY - top) / np.maximum(1, low - top)
    T.put(on, 'ms_whitesand', whole(1.6 + 2.6 * d + 1.5 * (vn(XX + YY, YY * 2, 7, 4) - .5), 2))
    T.put(on & (YY < np.round(top) + 1), 'ms_whitesand', 7.4)                 # the sun on the crest
    for x, h, lean in g.get('oats', OATS[art]):
        y = int(np.interp(x, *zip(*g['dune'])))
        for j in range(h):
            T.dot(x + lean * (j / h) ** 2 * 2, y - j, 'ms_drygrass', 2.0 + 3 * j / h)
        xx = x + lean * 2
        T.dot(xx, y - h, 'ms_drygrass', 6.6)
        T.dot(xx + lean, y - h, 'ms_drygrass', 7.4)
        T.dot(xx + lean, y - h + 1, 'ms_drygrass', 6.0)


OATS = {True: [(0, 4, 1), (19, 4, 1), (22, 3, 1), (26, 3, 1)], False: [(0, 5, 1), (16, 4, 1), (19, 3, 1), (23, 3, 1)]}


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


# broken limbs: share of the trunk from the foot where each leaves it, then its pixels as steps outward and upward
LIMBS = {True: [(.40, [(3, 0), (4, 1), (5, 1), (6, 2), (6, 3)]), (.56, [(-2, 0), (-3, 1), (-4, 1), (-5, 2), (-6, 3), (-6, 4)]), (.73, [(2, 0), (3, 1), (4, 2), (4, 3)]), (.88, [(-2, 0), (-3, 1)])],
         False: [(.36, [(2, 0), (3, 1), (4, 1)]), (.54, [(-2, 0), (-3, 1), (-4, 1), (-5, 2)]), (.75, [(2, 0), (3, 1), (3, 2), (4, 3)]), (.90, [(-2, 0)])]}


def pine(T, art):
    pts = PLAN[art]['pine']
    q = np.linspace(0, 1, len(pts))
    for t, way in LIMBS[art]:
        x, y = np.floor(np.interp(t, q, [a for a, _ in pts])), np.floor(np.interp(t, q, [b for _, b in pts]))
        for i in range(1, abs(way[0][0])):
            T.dot(x + np.sign(way[0][0]) * i, y, 'ms_deadpine', 4.0)
        for dx, up in way:
            T.dot(x + dx, y - up, 'ms_deadpine', 5.8 if dx > 0 else 4.2)
    r = np.linspace(1.7, .7, len(pts))
    for a, b, ra, rb in zip(pts, pts[1:], r, r[1:]):
        T.put(along(a, b, ra, rb), 'ms_deadpine', 3.2)
    for a, b, ra, rb in zip(pts, pts[1:], r, r[1:]):
        T.put(along((a[0] + ra * .75, a[1]), (b[0] + rb * .75, b[1]), .5), 'ms_deadpine', 7.0)
    x, y = pts[0]
    T.put(along((x + .6, y - 1), (x + 4.4, y + .8), .8, .4), 'ms_deadpine', 5.6)
    T.put(along((x, y - 1), (x - 3.4, y + .6), .8, .4), 'ms_deadpine', 2.8)
    drift = ((XX + .5 - x) / 6.5) ** 2 + ((YY + .5 - y - 2.0) / 2.0) ** 2 <= 1  # sand drifted over the root
    T.put(drift, 'ms_whitesand', 4.5)
    T.put(drift & ~shifted(drift, 0, 1) & (XX > x), 'ms_whitesand', 7.0)


TENT = ['......yll.......',
        '....oooylll.....',
        '...ooooyyllll...',
        '..oooofoyyllll..',
        '..ooofdfoyylll..',
        '.ooofdddfoyylll.',
        '.ooofdddffoyyll.',
        'oooofdddddfoyyll',
        'ooofdddddddfoyyl',
        'ssssssssssssssss']
TENTS = dict(l=('ms_tentglow', 8.0), y=('ms_tentglow', 6.4), o=('ms_tentglow', 4.6), f=('ms_tentglow', 7.4), d=('ms_deadpine', 1.2), s=('ms_whitesand', 1.4))


KAYAK = ['hhh...................',
         '.dhhhhhrrrrrhh........',
         '..ddddrkkkkkkrhhhhh...',
         '...mmmmrrrrrrmdddddhhh',
         '.....smmmmmmmmmmmmms..',
         '........ssssssss......']
HULL = {c: ('ms_cloth_teal', v) for c, v in dict(h=8.0, d=5.6, r=9.4, k=.2, m=3.8, s=2.2).items()}


def camp(T, art):
    g = PLAN[art]
    x, y = g['tent']
    # long shadows away from the sun
    sx, sy = g['sun'], g['hz']
    def shade(x0, x1, yy, far, by):
        a, b = (x0, yy), (x1, yy)
        T.lift(poly([a, b, (b[0] + (b[0] - sx) * far, b[1] + (b[1] - sy) * far), (a[0] + (a[0] - sx) * far, a[1] + (a[1] - sy) * far)]) & T.isa('ms_whitesand'), by)
    shade(x, x + 15, y, .5, -2.6)
    T.sprite(TENT, x, y, TENTS)
    # the kayak, drawn up at an angle to the eye, its stern to the water, and the mark it left in the sand
    kx, ky = g['kayak']
    m = along((kx + 21, ky - 1.5), (46, ky + 4), .9) & T.isa('ms_whitesand')
    T.lift(m, -2.0)
    T.lift(along((kx + 3, ky + .6), (kx + 20, ky + .6), 1.2) & T.isa('ms_whitesand'), -2.6)
    T.sprite(KAYAK, kx, ky, HULL)
    T.sprite(['ooo.............', '.oosssssss...oo.', '.........ssssooo'], kx, ky + 6, dict(o=('ms_tentglow', 5.4), s=('ms_deadpine', 1.6)))      # the paddle lies flat beside it


def glitter(T, art, p):
    """The sun's path on the water: level dashes of unequal width, each drifting a pixel to and fro, slowly."""
    g = PLAN[art]
    for r in range(g['hz'] + 1, N, 2):
        u = (r + .5 - g['hz']) / (N - g['hz'])
        a, b, c = (float(_hash(r, 7, q)) for q in (6, 9, 21))
        if a < .4:
            continue
        x = g['sun'] + 4.4 * (b - .5) * (.2 + u) + round(.9 * np.sin(2 * np.pi * (p / BEATS + c)))
        on = (np.abs(XX - x) < .9 + 3.6 * u * c) & (YY == r)
        T.put(on & T.isa('ms_gulfdawn'), 'ms_gulfdawn', 8.8 - 2.2 * u - 1.2 * (a < .6))


def sea_line(T, art, i, p):
    """A wave on its way in: a low swell with a light crest and a dark foot, whiter and more whole the nearer it comes."""
    what, k, t = wave_at(i, p)
    if what != 'sea' or t == 0:
        return
    x = across(art, k, seed=i)[:, None]
    u = ground(art)
    sea = T.isa('ms_gulfdawn') & (u > .04)
    wide = (.6 + 3.4 * u) * (.5 + .7 * abs(k)) * min(1, 2 * t)
    back = sea & (XX >= x) & (XX < x + wide + 1.6 * t)
    T.lift(back, .5 + 1.0 * t)
    T.lift(sea & (XX >= x - 1.4) & (XX < x), -.8)
    if t > .5:                                                               # the crest breaks, in pieces that grow together
        broken = vn(YY, 0 * YY, 4, 20 + i) < .1 + .9 * t
        edge_ = sea & (XX >= x) & broken
        T.put(edge_ & (XX < x + .7 + 1.6 * u), 'ms_gulfdawn', 4.8 - 1.2 * u)


def wash(T, art, p):
    """The sheet of water on the sand with its foam."""
    k, i, what, t = front(p)
    u = ground(art)
    base = across(art, BASE)[:, None]
    if what is None:
        T.put((np.abs(XX - base) < .6) & (YY >= PLAN[art]['hz'] + 1), 'ms_foam', 7)
        return
    x = across(art, k, seed=i)[:, None]
    on = (XX >= x) & (XX < base + 1) & (YY >= PLAN[art]['hz'])
    gold = np.exp(-((XX - PLAN[art]['sun']) / 8) ** 2)
    T.put(on, 'ms_gulfdawn', whole(5.0 + 1.4 * gold - .9 * u + 1.3 * (vn(XX, YY * 3, 7, 14) - .5), 2))
    wide = {'up': 2.0 + 1.4 * u, 'stay': 1 + u, 'down': 1.0 + 0 * u}[what]
    lace = _hash(np.floor(YY / 2), np.zeros((N, N)), 31 + i) < {'up': 1, 'stay': .8, 'down': .75 - .7 * t}[what]
    T.put(on & (XX < x + wide) & lace, 'ms_foam', 3.0)                        # soft foam behind, one bright row before it
    T.put(on & (XX < x + 1) & lace, 'ms_foam', 8.8 if what == 'up' else 7.6)


# ---- the birds
# a round head, the bill as long as the head and one row under the crown, a pale pixel between it and the eye; thin legs under the middle of the body
BIG = {'stand': ['.....ggg..', '....ggewbb', '..ggggwww.', '.GGGDDwww.', 'kGGGDwwww.', '..kwwwww..', '....l.l...', '....l.l...'],
       'a': ['.....ggg..', '....ggewbb', '..ggggwww.', '.GGGDDwww.', 'kGGGDwwww.', '..kwwwww..', '....ll....', '...l..l...'],
       'b': ['.....ggg..', '....ggewbb', '..ggggwww.', '.GGGDDwww.', 'kGGGDwwww.', '..kwwwww..', '.....l....', '....l.....'],
       'peck': ['..........', '..ggg.....', '.GGGGgg...', 'kGGGDDggg.', '.kGGDwwegw', '..wwwww.wb', '...l.l...b', '...l.l....'],
       'hop': ['kk........', 'kGk..ggg..', '.GvGggewbb', '.kGvggwww.', '..GGDDwww.', '.kGGDwwww.', '...wwwww..', '....l.l...']}
MID = {'stand': ['....gg..', '..ggewbb', '.GGDDww.', 'kGGwwww.', '..wwww..', '...l.l..'], 'a': ['....gg..', '..ggewbb', '.GGDDww.', 'kGGwwww.', '..wwww..', '...ll...'],
       'b': ['....gg..', '..ggewbb', '.GGDDww.', 'kGGwwww.', '..wwww..', '....l...'], 'peck': ['........', '..ggg...', '.GGDDgg.', 'kGGwwegw', '..wwww.b', '..l.l..b']}
SMALL = {'stand': ['...gg..', '.ggewbb', 'kGDwww.', '..www..', '..l.l..'], 'a': ['...gg..', '.ggewbb', 'kGDwww.', '..www..', '..ll...'],
         'b': ['...gg..', '.ggewbb', 'kGDwww.', '..www..', '...l...'], 'peck': ['.......', '.ggg...', 'kGDgegw', '..www.b', '..ll..b']}
LIL = {'stand': ['..gg..', '.Ggewb', 'kGwww.', '..l.l.'], 'a': ['..gg..', '.Ggewb', 'kGwww.', '..ll..'], 'b': ['..gg..', '.Ggewb', 'kGwww.', '...l..'], 'peck': ['......', '.GGg..', 'kGwegw', '..l..b']}
INK = dict(v=('ms_sandlingback', 9.0), g=('ms_sandlingback', 6.4), G=('ms_sandlingback', 5.0), D=('ms_sandlingback', 2.2), k=('ms_sandlingback', 1.2), w=('ms_sandlingback', 9.6), e=('ms_sandlingback', .2), b=('ms_sandlingback', .2), l=('ms_sandlingback', 1.6))
# (sprites, row of the feet, clear sand kept before the water, most columns a pose, the farthest up it goes, the slope of the line it does not cross on the way out)
FLOCK = {True: [(LIL, 34, 2, 2, 33, .1), (MID, 43, 3, 3, 24, -.08), (BIG, 52, 2, 4, 18, -.22), (BIG, 62, 2, 5, 22, .22)],
         False: [(LIL, 40, 2, 2, 33, .1), (SMALL, 46, 2, 3, 24, .2), (MID, 53, 3, 4, 24, -.3), (BIG, 62, 2, 5, 22, .22)]}
LATE = -1                                                                     # the one that stays too long over a find
FIND, HOP, HOME = 11, 15, 20                                                   # poses: it finds something; it jumps; it is up and turns at once
REST = 22                                                                     # until this pose the others stay up


def edge(art, row, p):
    k, i, _, _ = front(p % BEATS)
    return float(across(art, k, [row], seed=i)[0])


def tracks(art):
    """For each bird the column of its tail end in every pose: as far out as the next poses allow, and never faster than it can run."""
    out = []
    for n, (S, row, gap, fast, least, out_to) in enumerate(FLOCK[art]):
        w = len(S['stand'][0])
        want = [min(edge(art, row, p), edge(art, row, p + 1)) - gap - w for p in range(BEATS)]
        far = across(art, out_to, [row])[0] - w
        x = [max(least, min(v, far)) for v in want]
        for _ in range(3):
            for p in reversed(range(BEATS)):
                x[p] = min(x[p], x[(p + 1) % BEATS] + fast)
            for p in range(BEATS):
                x[(p + 1) % BEATS] = min(x[(p + 1) % BEATS], x[p] + fast * .7)
        if n == len(FLOCK[art]) + LATE:
            for p in range(FIND - 4, HOP):                                    # out behind the water, then it stays where it is
                x[p] = x[FIND - 4] + (3 if art else 4) * min(p - FIND + 4, 4)
            for p in range(HOP, HOME):
                x[p] = x[FIND] + (x[HOME] - x[FIND]) * (p + 1 - HOP) / (HOME + 1 - HOP)
        else:
            for p in range(HOME - 2, REST + 1):
                x[p] = min(x[HOME - 2], x[p])
            for p in range(REST, REST + 6):
                x[p + 1] = min(x[p + 1], x[p] + fast * .7)
        out.append([int(np.floor(v)) for v in x])
    return out


def birds(T, art, p):
    if art not in _TRACK:
        _TRACK[art] = tracks(art)
    for n, (S, row, *_) in enumerate(FLOCK[art]):
        X = _TRACK[art][n]
        x, nxt, was = X[p], X[(p + 1) % BEATS], X[p - 1]
        go = x - was if x != was else 0
        coming = nxt < x or go < 0
        name = ('a', 'b')[p % 2] if go else ('peck' if (p // 2 + n) % 2 and not coming else 'stand')
        w = len(S['stand'][0])
        up, late = 0, n == len(FLOCK[art]) + LATE
        if late and FIND <= p < HOME + 1:
            coming = p >= HOP
            name = 'hop' if p == HOP else 'peck' if p < HOP - 1 else 'stand' if p < HOP or p == HOME else name
            up = 3 * (p == HOP)
        T.lift(box(x + 2, row + 1, x + w - 4, row + 1) & T.isa('ms_wetshine', 'ms_whitesand'), -1.6)
        T.sprite(S[name], x, row - up, INK, flip=coming)
        if late and HOP - 1 <= p < HOME:                                 # water round its feet
            for dx, dy in {HOP - 1: ((2, 0), (3, 0), (7, 0), (8, 0)), HOP: ((1, 0), (2, -1), (4, 0), (6, -1), (8, 0))}.get(p, ((2, 0), (7, 0), (8, 0), (9, -1))):
                T.dot(x + dx, row + dy, 'ms_foam', 9.4)


_TRACK = {}


def still(art):
    if art not in _STILL:
        T = dawn(art)
        dunes(T, art)
        pine(T, art)
        camp(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    glitter(T, art, p)
    for i in range(3):
        sea_line(T, art, i, p)
    wash(T, art, p)
    birds(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sanderlings')


if __name__ == '__main__':
    skies = {'first blue': [(r, pk.shade('ms_firstblue', s)) for r, s in PLAN[False]['sky'] if r < 25] + [(25, pk.shade('ms_firstblue', float(sky_steps(PLAN[False]['sky'], 25))))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
