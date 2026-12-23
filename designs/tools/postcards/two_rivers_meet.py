"""two-rivers-meet: a gull rides a drift log in the curl where the brown Mississippi and the greener Ohio meet, until a towboat's wash rolls the log over; Illinois, on a 64x64 LED panel.

The picture. We stand on the bank at the southern tip of the state on an overcast winter noon and look down the river that the two make together. The Ohio comes in at the left, grey green; the Mississippi at the right, coffee with milk. Both carry the pale sky in the same long level strokes. Between them runs a ragged seam that rolls up in curls and winds
away to where the far banks open and the horizon is bright. Bare pale cottonwoods stand at the left in dead grass. A boat crosses the seam at a slant, pushing nine barges, three long and three wide.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). In the big curl at the tip a log goes slowly round, with a gull on it; a second gull swims beside it. The tow passes behind them and its wash comes toward us in three long low ridges. It lifts the swimmer, who takes no notice, and then the log (8), which begins to roll (9-18). The rider trots on
the spot with its wings out. The stump of a bough comes up out of the water right in front of its breast (12-14), and it takes off (15). It hangs on the wind, bill first, and drifts back over the other gull, which paddles up to the empty log (17-20) and hops on (21). The first comes down where the second was swimming (24). The new owner calls out about it (27-29).

How the loop closes. The two have changed places, and that is the first picture again: one on the log, one in the water beside it, in the same drawings. The wash has turned the log half round, and it looks alike from both ends; it has also rolled over exactly once, so the stump is under water again. The tows are 96 columns apart and run 3 a pose, so after 32
poses the next of the line is where the last one was, and both can be seen at once between poses 7 and 16. The small curls drift down the river, each to the place of the next; the large one winds on without end; the ripples move by whole repeats.

The face. The horizon lies 16 rows lower than in the art, on row 29, and nothing changes at x 10-54 above row 28: the clock and date have plain grey sky and the dark text pair. Both versions share the birds, the log and the tale.

Facts, from written sources (the encyclopedia's page on Fort Defiance, the paddlers' guide Rivergator, a cruising guide's page on towboats, barge builders' and carriers' lists, the state's natural resources pages on gulls). The point lies south of Cairo; the Ohio is normally the clearer and greener of the two, the Mississippi muddy; tows turn at the point. A hopper
barge is 195 by 35 feet, 59.4 by 10.7 m, and travels three abreast; a towboat is some 150 feet long, 46 m, with a pilothouse on top and two upright knees at the bow to push with. Ring-billed gulls are common there in winter, herring gulls come too: these have the herring gull's pink legs.

Sizes. A barge is 15 px for 59 m, 0.25 px to the metre; the boat 16 px, which would be 63 m. A gull is 14 px long, 23 px to the metre, and the log comes to about 0.9 m.

Where it departs from them. The boat is a third too long and about twice too high, so that its decks can be read. Seen from the bank the raft would lie within a row or two of the horizon: we look at it from higher up than at the birds. A tow of the rivers is often five barges long, this one three. The rivers are over a kilometre wide and seldom mix in so few
curls. No boat, name, colour or number is a real one.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'two-rivers-meet'
FRAMES, SPEED = 48, 200
META = {"title": "Where the Rivers Meet", "category": "nature",
        "description": "The brown Mississippi and the greener Ohio curl into each other at the southern tip of Illinois. A towboat's wash rolls the log, and two gulls change places. "
                       "#illinois #mississippi #pixelart"}
# the series' dark text pair, for morning, late and overcast skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the series
    'il_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'il_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'il_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'il_cottonwood': pk.make_ramp(['#4A4450', '#746A6C', '#9E9288', '#C4B8A4', '#E2D8C2', '#F8F2E0']),
    'il_brownriver': pk.make_ramp(['#2C2024', '#4E3A32', '#785C44', '#A2825E', '#CCB08A', '#F0E0C0']),
    'il_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'il_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'il_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'il_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'il_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'il_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'il_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'il_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'il_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'il_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'il_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    # ---- new here
    'il_ohio': pk.make_ramp(['#1C302E', '#345049', '#56766A', '#86A394', '#BACABA', '#EEEFDE']),   # fine: the greener Ohio: bottle grey green (0-3), sage (5), the pale sky in it (8-10)
    'il_milkriver': pk.make_ramp(['#2F2422', '#574238', '#856650', '#AE8D6C', '#D2BFA2', '#F4EAD6']),   # fine: the Mississippi, coffee with milk: brown (0-3), tan (5), the pale sky in it (8-10)
    'il_driftlog': pk.make_ramp(['#1E1A20', '#40353A', '#67574E', '#978470', '#CDBEA2', '#F6EEDC']),   # a drift log, wet and grey brown
    'il_silversky': pk.make_ramp(['#74828E', '#96A2A8', '#B6BEBE', '#D2D3CA', '#ECE4CC', '#FFF4D2']),   # fine: winter overcast with a bright horizon: silver (0-5), pale gold (8-10)
    'il_farbank': pk.make_ramp(['#4A5058', '#686C70', '#878786', '#A6A29A', '#C6C0B0', '#E6DEC8']),   # bare woods a kilometre off, in haze
})
FINE = ('il_silversky', 'il_ohio', 'il_milkriver', 'il_foam', 'il_overcast')   # quarter steps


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


# ---- the plan of each version

# hor: the horizon's row; tow: the row of the raft's waterline where it leaves the middle of the picture; log: column and row of the log's middle on the water; sky: (row, step)
PLAN = {
    True: dict(hor=13, tow=29, log=(41, 52), swim=(20, 50), sky=[(0, 1.4), (5, 3.0), (9, 5.6), (12, 9.0)]),
    False: dict(hor=29, tow=42, log=(41, 56), swim=(21, 53), sky=[(0, 1.0), (12, 1.4), (23, 2.0), (25, 3.6), (28, 9.0)]),
}


def sky(T, art):
    P = PLAN[art]
    s = sky_steps(P['sky'], YY)
    s = s + 0.25 * (vn(XX / 15.0, YY / 1.0, 1.0, 5) > 0.62) - 0.25 * (vn(XX / 13.0, YY / 1.0, 1.0, 6) > 0.66)      # long level folds of cloud
    T.put(YY < P['hor'], 'il_silversky', s)


# ---- the far banks: they open where the one river goes on

def banks(T, art):
    H = PLAN[art]['hor']
    x = np.arange(N) + 0.5
    n = vn(x / 4.0, 0 * x, 1.0, 3) + 0.6 * vn(x / 1.7, 0 * x, 1.0, 4)
    left = np.clip((37 - x) / 12.0, 0, 1) ** 0.6 * (2.3 + 1.6 * (x < 24)) + (x < 36) * 0.7 * (n - 0.6)
    right = np.clip((x - 48) / 9.0, 0, 1) ** 0.6 * (2.8 + 1.2 * (x > 57)) + (x > 50) * 1.1 * (n - 0.6)
    top = np.round(np.maximum(np.maximum(left, right), 0))[None, :]
    up = H - 1 - YY
    on = (up >= 0) & (up < top)
    T.put(on, 'il_farbank', 4.4 - 1.0 * (up == 0) + 0.7 * (up >= top - 1) + 1.0 * (vn(XX / 1.6, YY / 1.5, 1.0, 9) - 0.5) - 0.8 * ((XX < 24) | (XX > 57)))


# ---- the two waters

def middle(art, d):
    """The column of the seam d rows under the horizon: it winds away from the tip to where the banks open."""
    P = PLAN[art]
    low = P['log'][1] - P['hor']
    return np.interp(d / low, [0, 0.1, 0.25, 0.42, 0.6, 0.8, 1.0, 1.15, 1.4], [43, 42.5, 45, 40, 37, 43, 41.5, 34, 28])


def wide(d):
    """How much larger things on the water are d rows under the horizon (1 at the log)."""
    return (d + 3.0) / 34.0


SHARE = 0.34                                                                # the distance from one curl to the next, as a share of the way to the horizon


def side(art, p):
    """Which water lies at each pixel: above 0 the brown, below 0 the green. The two shear along the seam and roll it up in curls, which drift away with the stream; one large curl stays where the bank ends, and turns the log."""
    P = PLAN[art]
    d = YY + 0.5 - P['hor']
    low = P['log'][1] - P['hor']
    x = XX + 0.5
    u = x - middle(art, np.maximum(d, 0))
    for k in range(-1, 5):
        at = low * 0.80 * (1 - SHARE) ** (k + p / BEATS)                    # one curl's place becomes the next one's after a loop
        full = float(ease((k + p / BEATS) / 0.8))
        if full <= 0 or at < 1.5:
            continue
        cx, r = middle(art, at), 0.40 * at + 1.0
        ox, oy = (x - cx) / (1.25 * r), (d - at) / (0.62 * r)
        rr = np.hypot(ox, oy)
        turn = 3.4 * full * np.exp(-1.6 * rr ** 2)
        u = np.where(rr < 2, u + (ox * np.cos(turn) - oy * np.sin(turn) - ox) * 1.25 * r, u)
    # the large curl winds on without end: two copies of it, half a round apart, each fading while the other is wound
    cx, cy = P['log'][0], low + 0.5
    ox, oy = (x - cx) / 13.0, (d - cy) / 6.0
    rr = np.hypot(ox, oy)
    out = 0.0
    for h in (0.0, 0.5):
        f = (2 * p / BEATS + h) % 1.0
        turn = (2.6 + 3.2 * f) * np.exp(-1.7 * rr ** 2)
        out = out + (1 - abs(2 * f - 1)) * (ox * np.cos(turn) - oy * np.sin(turn) - ox) * 13.0
    u = np.where(rr < 2, u + out, u)
    rag = (vn(XX / 3.0, YY * 1.0, 1.0, 17) - 0.5) * np.maximum(9.0 * wide(np.maximum(d, 0)), 3.6)
    return u + rag


def path(art, x):
    """The waterline's row of a boat whose middle is at column x: it heads across the seam and away."""
    return PLAN[art]['tow'] - int(np.floor((x - 32) / 17.0 + 1.0))


PACE, APART = 3, 96                                                         # columns a pose; columns from one tow of the line to the next
LEAD = 76                                                                   # the column of the raft's front in frame 0


def since(x, p):
    """Poses since the last raft's front passed column x."""
    return ((LEAD + PACE * p - x) / PACE) % (APART / PACE)


def wash(art, x, y, p):
    """The height of the water at (x, y), -1 to 1: the tow's wash runs toward us in three long low ridges and dies away."""
    P = PLAN[art]
    t = since(x, p)
    run = np.asarray(y, float) - (P['tow'] - (np.asarray(x, float) - 32) / 17.0)            # rows from the boat's path
    pace = (P['log'][1] - P['tow'] + 1) / 21.0
    s = t * pace - run                                                                      # rows behind the first ridge
    long_ = 4.4 if art else 3.6
    env = np.clip(1.15 - abs(s / long_ - 1.1) / 1.7, 0, 1) * np.clip(run / 2.0, 0, 1)
    return env * np.cos(2 * np.pi * s / long_)


def water(T, art, p):
    P = PLAN[art]
    H = P['hor']
    d = np.maximum(YY - H, 0)
    wet = YY >= H
    q = p / BEATS
    brown = side(art, p) > 0
    base = np.interp(d, [0, 1.5, 4, 10, 22, 40, 50], [8.6, 6.7, 5.3, 4.4, 3.6, 3.1, 2.9])
    # one sky lies on both: long level strokes that run on across the seam
    row = np.floor(YY)
    n = pvn((XX + 32.0 * q * np.where(row % 2 > 0, 1, -1)) / 8.0, row, 4, 21) * 0.7 + 0.5 * pvn((XX + 64 * q) / 4.0, row, 16, 23)
    s = base + 2.6 * (n - 0.6) * np.clip(d / 5.0, 0.2, 1)
    s = np.where(n > 0.84, s + 1.2, s)
    w_ = wash(art, XX, YY, p)
    s = s + 1.6 * np.where(w_ > 0.35, 1, 0) * w_ - 0.6 * (w_ < -0.4)
    # the screws' white water behind each boat, and the roll of water before each raft
    for k in (-1, 0, 1):
        front = LEAD + PACE * p + APART * k
        y = path(art, front - 54)
        back = front - 62 - XX
        on = wet & (back >= 0) & (back < 18) & (abs(YY - y + 0.5 - back / 15.0) < 1.6) & (pvn((XX - PACE * p) / 3.0, YY, 32, 27) > 0.30 + back / 40.0)
        s = np.where(on, s + 2.4 - back / 12.0, s)
        on = wet & (XX >= front - 2) & (XX < front + 2) & (abs(YY - path(art, front - 9)) < 1)
        s = np.where(on, s + 2.0, s)
    T.put(wet & ~brown, 'il_ohio', s - 0.1)
    T.put(wet & brown, 'il_milkriver', s + 0.4)
    # where they rub, a thin broken line of pale froth
    edge = wet & brown & (shifted(~brown, 1, 0) | shifted(~brown, 0, 1)) & (d > 2)
    T.put(edge & (vn(XX / 2.4, YY / 1.3, 1.0, 29) > 0.56), 'il_milkriver', s + 2.2)


# ---- the tow: a boat and nine barges, three long and three wide

BOAT = ['.......ggggggg..',
        '........nnnnn...',
        '.......wwwwwww..',
        '..kk...vvvvvvv..',
        '..bb.kk.wwwww...',
        '..bb.bb.wnwww...',
        '..bb.bbvvvvvvv.K',
        '.wwwwwwwwwwwwwKK',
        '.wwnwwnwwnwwww.K',
        '.vvvvvvvvvvvvvKK',
        'hhhhhhhhhhhhhhhK',
        'HHHHHHHHHHHHHHHK',
        '.HHHHHHHHHHHHHHK']
TOWN = dict(k=('il_iron', 1.0), b=('il_paint_yellow', 3.0), g=('il_trim', 4.6), w=('il_trim', 5.4), v=('il_trim', 3.8), n=('il_glass', 3.6), h=('il_steel', 4.4), H=('il_iron', 2.6), K=('il_steel', 2.8))
# the covers of the nine barges: from the front, for each the far, the middle and the near string: ramp and step
COVERS = [[('il_farbank', 6.0), ('il_iron', 5.6), ('il_farbank', 6.4)],
          [('il_iron', 5.2), ('il_farbank', 6.8), ('il_steel', 5.4)],
          [('il_steel', 5.0), ('il_iron', 6.0), ('il_farbank', 5.6)]]
LONG = 15


def tow(T, art, front):
    """One raft with its front at column `front`, and the boat that pushes it. The strings lie one behind another, each a little further on, as we see them at a slant."""
    for i, strings in enumerate(COVERS):
        x1 = front - LONG * i - 2
        x0 = x1 - LONG + 1
        y = path(art, (x0 + x1) / 2.0)
        for j, (name, tone) in enumerate(strings):
            a, b, top = x0 + 2 - j, x1 + 2 - j, y - 7 + 2 * j
            cut = 2 * (i == 0)                                              # the front barges are cut away like a sledge
            T.put(box(a, top, b - cut, top + 2), 'il_steel', 4.0)           # the hull's rim
            T.put(box(a + 1, top, b - 1 - cut, top), name, tone + 1.0)
            T.put(box(a + 1, top + 1, b - 1 - cut, top + 1), name, tone - 0.6)
            for m in (4, 9):
                T.put(box(a + m, top, a + m, top + 1), name, tone - 0.9)   # where one cover laps over the next
        T.put(box(x0, y - 1, x1, y - 1), 'il_iron', 4.4)
        T.put(box(x0, y, x1 - 2 * (i == 0), y), 'il_iron', 3.0)
    x0 = front - LONG * 3 - 2 - 15
    T.sprite(BOAT, x0, path(art, x0 + 8), TOWN)


# ---- the log, half under water; it turns with the curl, and a wave can roll it over

LOG = dict(half=10.5, r=2.7, flat=0.42)
STUB = (4.5, 9.4)                                                          # where along it the stump of a bough stands, and how far its tip is from the middle of the wood


def grain(a, ang):
    """The bark's tone, the same from either end, so that half a turn brings back the same log."""
    g = lambda a, t: vn(a / 2.8, np.abs(((t / np.pi) % 2) - 1) * 5.0, 1.0, 41) - 0.5
    return 1.6 * (g(a, ang) + g(-a, np.pi - ang))


def log(T, art, x, y, head, roll, p):
    """A drift log with its middle at (x, y) on the water, its axis turned by `head` and the wood rolled by `roll`. Returns the row of its top at the middle."""
    c, s, flat = np.cos(head), np.sin(head), LOG['flat']
    todo = []
    for a in np.arange(-LOG['half'], LOG['half'] + 0.01, 0.25):
        r = LOG['r'] - 0.5 * (abs(a) > 9.6) + 0.35 * np.sin(abs(a) * 0.9)
        for t in np.arange(0, np.pi + 0.01, np.pi / 14):                    # round the wood above the water, from the far side to the near
            side_, up = -np.cos(t) * r, np.sin(t) * r
            lit = 3.2 + 2.6 * np.sin(t) - 1.6 * (up < 0.7) + 1.5 * grain(a, t + roll)
            todo.append((a * s + side_ * c, a, a * c - side_ * s, up, lit))
    for z, a, across, up, lit in sorted(todo, key=lambda q: (q[0], q[3])):
        px, py = x + across, y + z * flat
        T.dot(px - 0.5, py - up - 0.5 - 0.9 * float(wash(art, px, py, p)), 'il_driftlog', lit)
    if abs(s) > 0.3:                                                        # the broken end that looks at us: pale wood, half a round
        a = LOG['half'] * np.sign(s)
        px, py = int(np.floor(x + a * c)), int(np.floor(y + a * s * flat - 0.9 * float(wash(art, x + a * c, y, p))))
        half = 2 if abs(s) > 0.75 else 1
        for v in range(-half, half + 1):
            for up in range(0, 3 - (abs(v) == half and half == 2)):
                T.dot(px + v, py - up, 'il_driftlog', 7.4 - 1.0 * (up == 0) - 0.8 * (v > 0))
    t = 1.5 * np.pi - roll                                                  # it comes up on our side, goes over and dips on the far one
    if np.sin(t) > -0.35:
        for l in np.arange(LOG['r'], STUB[1], 0.4):
            z = -np.cos(t) * l
            px, py = x + STUB[0] * c - z * s, y + (STUB[0] * s + z * c) * flat - np.sin(t) * l
            for w_ in (0, 1):
                T.dot(px + w_ - 0.5, py - 0.5, 'il_driftlog', 6.0 - 3.0 * w_ + 2.4 * (l > STUB[1] - 1.1))
    return y - LOG['r'] - 0.9 * float(wash(art, x, y, p))


# ---- the gulls, drawn looking right: they keep their bills to the wind

GULL = {
    'stand': ['........www...',
              '.......wwwww..',
              '.......wwwewyy',
              '.......wwwwwr.',
              '...ggggvwwwv..',
              '.gggggggvwww..',
              'kkGgggGGwwwv..',
              '.kkGGvvvwwv...',
              '...vvvvvvs....',
              '......l.l.....',
              '......l.l.....'],
    'swim': ['........www...',
             '.......wwwww..',
             '.......wwwewyy',
             '.......wwwwwr.',
             '...ggggvwwwv..',
             'kgggggggvwww..',
             '.kkGGGGvvwwv..',
             '..vvvvvvvvs...'],
    'call': ['............y.',
             '........wwwy..',
             '.......wwewmyy',
             '.......wwwww..',
             '.......vwwww..',
             '...ggggvwwwv..',
             '.gggggggvwww..',
             'kkGgggGGwwwv..',
             '.kkGGvvvwwv...',
             '...vvvvvvs....',
             '......l.l.....',
             '......l.l.....'],
    'fold': ['..kk....www...',
             '...ggg.wwwww..',
             '...gggGwwwewyy',
             '....gggwwwwwr.',
             '...ggggvwwwv..',
             'kgggggggvwww..',
             '.kkGGGGvvwwv..',
             '..vvvvvvvvs...'],
    'brace': ['.kk...........',
              '.kgg....www...',
              '..ggg..wwwww..',
              '..gggg.wwwewyy',
              '...gggvwwwwwr.',
              '...ggggvwwwv..',
              '.kgggGGvwwv...',
              'kkvvvvvvwv....',
              '....vvvvv.....',
              '....l..l......',
              '....l...l.....'],
    'run1': ['..kk...........',
             '..kgg...........',
             '...ggg...www..',
             '...gggg.wwwww.',
             '....ggg.wwwewyy',
             '....gggvwwwwwr.',
             '...ggggvwwwv..',
             'kkgggGGvwwv...',
             '.kvvvvvvwv....',
             '....vvvvv.....',
             '...ll...l.....',
             '..l......l....'],
    'run2': ['.........www..',
             '........wwwww.',
             'kk......wwwewyy',
             '.kkggg.vwwwwwr',
             '...ggggvwwwv..',
             '..gggggvwwwv..',
             '.kkgGGvvwwv...',
             '..kvvvvvwv....',
             '....vvvvv.....',
             '......ll......',
             '.....l.l......'],
    'up': ['...kk..........',
           '...kgg.........',
           '....ggg........',
           '....gggg.......',
           '.....ggg..www..',
           '.....gggvwwwww.',
           'kvv..gggvwwwewyy',
           '.kvvvggGvwwwwr.',
           '...vvvvvvvwwv..',
           '.....svvvvv....',
           '.....l.l.......'],
    'down': ['..........www..',
             '........vwwwww.',
             'kvv..ggggwwwewyy',
             '.kvvgggggvwwwr.',
             '...vgggggvwwv..',
             '....gggggvvv...',
             '....ggggs......',
             '....kgg........',
             '...kkg.........',
             '...kk..........'],
}
INK = dict(w=('il_gull', 7.4), v=('il_gull', 4.8), s=('il_gull', 3.2), g=('il_gullback', 5.4), G=('il_gullback', 4.0), k=('il_gullback', 0.2), y=('il_paint_yellow', 5.6), r=('il_paint_yellow', 3.4), e=('il_hair', 0.0), l=('il_gullleg', 5.0), m=('il_paint_red', 2.6))


def gull(T, name, x, foot, flip=False):
    """A gull with its feet over column x, the last row of its drawing on row `foot`."""
    return T.sprite(GULL[name], x - 7, foot, INK, flip)


# ---- the bank at the tip, with its cottonwoods

def stroke(T, pts, wide_, step, name='il_cottonwood'):
    """A limb along points (x, row), lit from the left and thinning to wide_[1]."""
    pts = [np.array(q, float) for q in pts]
    n = sum(int(np.hypot(*(b - a)) * 3) + 1 for a, b in zip(pts, pts[1:]))
    done = 0
    for a, b in zip(pts, pts[1:]):
        m = int(np.hypot(*(b - a)) * 3) + 1
        for i in range(m):
            q = a + (b - a) * i / m
            w_ = wide_[0] + (wide_[1] - wide_[0]) * (done + i) / n
            k = max(1, int(round(w_)))
            x0 = int(round(q[0] - (k - 1) / 2.0))
            for j in range(k):
                shade_ = 1.0 if j == 0 and k > 1 else -1.6 if j == k - 1 and k > 1 else 0.0
                T.dot(x0 + j, q[1], name, step + shade_ + 1.0 * (float(vn(q[0] + j, q[1] / 2.0, 1.4, 51)) - 0.5) * (k > 1))
        done += m


LIMBS = [([(3, 63), (3, 44), (4, 30), (6, 17), (5, 8), (7, -1)], (3.6, 1.6), 5.8),        # the great one: points, width at the foot and the tip, tone
         ([(4, 34), (1, 27), (-1, 20)], (1.8, 1), 5.0),
         ([(6, 20), (10, 13), (11, 6), (10, -1)], (1.8, 1), 5.4),
         ([(5, 12), (2, 7), (2, 0)], (1.4, 1), 5.2),
         ([(11, 9), (14, 5), (15, 0)], (1, 1), 4.4),
         ([(9, 15), (13, 13), (15, 9)], (1, 1), 4.2),
         ([(6, 6), (8, 2)], (1, 1), 4.4), ([(1, 27), (2, 21), (1, 15)], (1, 1), 4.0),
         ([(10, 63), (10, 50), (9, 40), (11, 29)], (2.2, 1.4), 4.8),                        # its young neighbour
         ([(11, 29), (10, 22), (12, 17)], (1, 1), 4.6), ([(10, 40), (13, 33), (13, 28), (15, 23)], (1.2, 1), 4.4),
         ([(9, 43), (7, 38), (6, 33)], (1, 1), 4.0), ([(13, 30), (16, 27)], (1, 1), 4.0)]


def trees(T, art):
    for pts, wide_, tone in LIMBS[8:] + LIMBS[:8]:
        stroke(T, pts, wide_, tone)


def bank(T, art):
    x = XX + 0.5
    top = 63 - 7.0 * np.clip((25 - x) / 25.0, 0, 1) ** 0.7 + 1.4 * (vn(XX / 3.0, 0 * XX, 1.0, 61) - 0.5) - 1.0 * (vn(XX / 1.3, 0 * XX, 1.0, 62) > 0.62)
    top = np.round(top) + 90 * (x > 25)
    d = YY - top
    T.put(d >= 0, 'il_drygrass', 3.7 - 0.25 * d + 2.8 * (vn((XX + 0.6 * d) / 1.3, YY / 2.6, 1.0, 63) - 0.5) + 0.7 * (d == 0))
    for x0, h, lean in ((13, 4, 1), (17, 5, 2), (6, 5, -1)):              # a few dead stalks stand out of it
        foot = int(top[0, x0])
        for j in range(h):
            T.dot(x0 + lean * j / (h - 1), foot - j, 'il_drygrass', 5.0 + 1.0 * (j == h - 1))


# ---- the story

def foam(im, x, y, rows, much):
    """Drops and froth: letters a to c for how thick, the middle of the last row at (x, y)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = int(x) - len(row) // 2 + i, int(y) - len(rows) + 1 + j
            if ch != '.' and 0 <= px < N and 0 <= py < N:
                a = much * (1 + 'abc'.index(ch)) / 3.0
                im[py, px] = im[py, px] * (1 - a) + np.array(rgb(pk.shade('il_foam', 6.4))) * a


def table(rows, p):
    """The entry of a table {pose: entry} that holds at pose p."""
    return rows[max(k for k in rows if k <= p)]


# the rider of the log: (drawing, columns from the log's middle, rows above its top)
RIDER = {0: ('stand', 0, 0), 8: ('brace', 0, 0), 10: ('run1', 0, 0), 11: ('run2', 0, 0), 12: ('run1', 0, 0), 13: ('run2', 0, 0), 14: ('run1', 0, 1), 15: ('up', 0, 4), 16: ('down', -1, 7), 17: ('down', -4, 9), 18: ('up', -7, 10),
         19: ('up', -10, 10), 20: ('down', -15, 8), 22: ('up', -20, 2)}
# the swimmer: (drawing, columns from its place, rows up, on the log?)
SWIMMER = {0: ('swim', 0, 0), 17: ('swim', 2, 0), 18: ('swim', 4, 0), 19: ('swim', 7, 0), 20: ('swim', 9, 0)}
ROLL = np.interp(np.arange(BEATS), [8, 9, 10, 17, 19], [0, 0.08, 0.18, 0.94, 1]) * 2 * np.pi
HEAD = np.interp(np.arange(BEATS + 1), [0, 14, 20, 32], [-0.32, 0.30, 1.1, np.pi - 0.32])


def mirrored(T, x, y):
    """The white of a gull on the water under it: a few short level strokes."""
    for dx, dy, w_ in ((-4, 1, 6), (-2, 2, 5), (0, 3, 3)):
        on = box(x + dx, y + dy, x + dx + w_ - 1, y + dy) & T.isa('il_ohio', 'il_milkriver')
        T.lift(on, 2.4 - 0.5 * dy)


def birds(T, art, p, x, top):
    P = PLAN[art]
    sx, sy = P['swim']
    bob = lambda x: -int(round(1.2 * float(wash(art, x, sy, p))))
    feet = int(round(top)) - 1
    if p < 24:
        name, dx, up = table(RIDER, p)
        gull(T, name, x + dx, feet - up)
    else:
        gull(T, 'fold' if p < 26 else 'swim', sx, sy + bob(sx))
        mirrored(T, sx, sy + bob(sx))
    if p < 21:
        name, dx, up = table(SWIMMER, p)
        gull(T, name, sx + dx, sy + bob(sx + dx) - up)
        mirrored(T, sx + dx, sy + bob(sx + dx))
    elif p < 23:
        gull(T, 'run2', x - 4, feet - 2)
    elif p < 25:
        gull(T, 'brace', x, feet)
    else:
        gull(T, 'call' if 27 <= p < 30 else 'stand', x, feet)


SPLASH = {0: ['.b.....a...b..', '...c..c..b....', '.ccccccccccc..', '..bbbbbbbb....'], 1: ['a.....b.....a.', '..b.......b...', '.bbcccccccbb..', '...aaaaa......'], 2: ['.aabbbbbbbaa..'], 3: ['a..aaaaaaaa..a']}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    sky(T, art)
    banks(T, art)
    water(T, art, p)
    for k in (-1, 0, 1):
        tow(T, art, LEAD + PACE * p + APART * k)
    x, y = P['log']
    top = log(T, art, x, y, HEAD[p], ROLL[p], p)
    birds(T, art, p, x, top)
    trees(T, art)
    bank(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    if 24 <= p < 28:                                                        # where it comes down on the water
        foam(im, P['swim'][0] + (p > 25), P['swim'][1] + 1, SPLASH[p - 24], 0.55)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'where the rivers meet')


if __name__ == '__main__':
    skies = {'overcast': [(y, pk.shade('il_silversky', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
