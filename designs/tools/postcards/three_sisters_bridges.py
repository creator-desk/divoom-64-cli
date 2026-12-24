"""three-sisters-bridges: three like yellow suspension bridges stand one behind another over the Allegheny in Pittsburgh on a pale snowy morning, and a deckhand on a barge shields a snowman from the snow their buses throw down; Pennsylvania, the ninth design, on a 64x64 LED panel.

The picture. Pewter water, snowy banks, a quiet city of plain blocks in haze, and three golden bridges, each with two towers, a hanging chain, even hangers and a level road. In front lies a little towboat with one warm window and a barge at its bow. On the barge stand a deckhand and a snowman in the same orange vest, the snowman with a plum cap.

The bridges, by number. One camera and one set of measures in metres: 131 between the towers, 66 for each side span, water to deck 14, deck to tower tops 24. `see` projects them at 150, 360 and 570 m, so the second is 0.42 and the third 0.26 of the first; `haze` mixes their paint, stone and snow with the morning's air by the same distances (0, 39% and 62%).
The chains are parabolas on whole pixels, mirrored about the middle. The near one has a hanger every 6 columns, the second every 4, the third none.

Where it departs from the place. Upright measures are drawn 1.75 times too tall. In fact the three cross a nearly straight reach, a few blocks from each other; the even 210 m between them is this drawing's round figure, and here the river bends, so that the second stands a little to the left and the third to the right, and both can be seen whole inside the first one's chain. The eye is as high as 43 m (31 m on the face), near the height of the tower tops: from
the water the three fall into one tangle at this size. People, bus and bicycle on the near bridge are drawn several times too large, and the boat larger still, because it lies close to us.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A bus crosses the farthest bridge and throws a lump of snow over the edge: it splashes into the river, and the deckhand looks up. A bus crosses the second bridge, and that lump falls short too. When the third bus comes, right overhead, the deckhand reaches both arms straight up from the shoulder, mittens spread over the snowman's cap, and takes the whole
load. Now there are two snowmen. A cyclist with a red scarf stops at the rail and waves; the deckhand blinks, shakes the snow off and puts a hand on the snowman's shoulder again.

How the loop closes. The boat holds its place in the stream and is never out of sight. The snow comes from the roads, thrown by the wheels, so no ledge has to fill again. Buses run left to right and the next one follows as in any timetable; the cyclist comes in at the right end, rides off at the left end, and is on the bridge from the last pose into the first, at columns picked so that the near chain never runs into the profile; on the one step that has to cross it the cyclist looks at us. What is shaken off lies on the barge's
white deck. The water's strokes drift 64 columns in 32 poses and repeat every 64, the ice (art only) 80 and repeats every 80.

The face. Clock and date have plain pale sky and the dark text pair. All of the bridges stand below row 25 but the two near towers, which rise beside the date. The horizon lies on row 28, in the art on row 9 with more river between the bridge and the boat.

Facts, from the encyclopedia article on the three bridges: built 1924-1928, self-anchored, hung from steel eyebars instead of cables, main spans of 410 to 442 feet, side spans of 215 to 221, towers that rise 78 to 83 feet over the deck, and 40 feet of clear height over the water, footways outside the girders. That is why the cyclist passes in front of the chain.

New here: ramps pa_palemorning, pa_pewter, pa_far, pa_carrot; `see`, `haze`, `chain`, `plan`, `hung`, `towers`, `middle` and `shore` (a bending river between banks, in metres).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'three-sisters-bridges'
FRAMES, SPEED = 48, 200
META = {"title": "Three Sisters", "category": "creative",
        "description": "Three yellow bridges stand in a row over the Allegheny in Pittsburgh, and every bus that crosses throws some snow over the edge. A deckhand shields the snowman on the barge and becomes a snowman too. "
                       "#pittsburgh #snow #pixelart"}
# the series' text pair for pale skies: clock and date
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the series' opener (duquesne_incline_snow.py)
    'pa_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_bridgeyellow': pk.make_ramp(['#3C2C38', '#80592E', '#CC942E', '#F4C24A', '#FFE28A', '#FFF7D0']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'pa_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'pa_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'pa_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'pa_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'pa_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'pa_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'pa_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'pa_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- new here
    'pa_palemorning': pk.make_ramp(['#6A8096', '#8A9FB0', '#ABBAC4', '#CACFCE', '#E6DECC', '#FBF1DC']),    # a pale winter morning: grey blue (0-3), pearl (5-6), warm cream (8-10)
    'pa_pewter': pk.make_ramp(['#22304A', '#3C4E68', '#5E7088', '#8896A6', '#B4BCC2', '#E6E2D6']),         # the river on a grey morning: dark steel (0-3), pewter (4-6), the sky in it (8-10)
    'pa_far': pk.make_ramp(['#4C5E78', '#66788E', '#7F8F9F', '#98A5AE', '#B2BABD', '#D2D3CE']),               # the far city and its hills in this air: blocks (1-4), snow on roofs and banks (6-8)
    'pa_carrot': pk.make_ramp(['#4A1C2C', '#94402A', '#DC6C28', '#FA9A3C', '#FFC878', '#FFECC4']),
})
FINE = ('pa_palemorning', 'pa_pewter', 'pa_snow')   # quarter steps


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


# ---- one camera for the three bridges, in metres

VERT = 1.75                                                                 # upright measures are drawn this much too tall
SPAN, SIDE, DECK, TOWER = 131.0, 66.0, 14.0, 24.0                           # one bridge: between the towers, each side span, the road over the water, a tower over the road
GAP = 210.0                                                                 # from one bridge to the next
BEND = (0.0, -57.0, 143.0)                                                  # each bridge's middle, metres right of straight ahead
STEP = (6, 4, 99)                                                           # columns between hangers
# focal: pixels to the unit; hor: the horizon's row; van: the column straight ahead; near: metres to the first bridge; eye: the eye's height over the water
PLAN = {
    True: dict(focal=0.44 * 150, hor=9, van=31.5, near=150.0, eye=43.0, sky=[(0, 2.0), (4, 4.2), (9, 8.0)]),
    False: dict(focal=0.43 * 150, hor=28, van=31.5, near=150.0, eye=31.0, sky=[(0, 1.1), (22, 1.9), (25, 4.0), (28, 7.0)]),
}


def away(i):
    """Metres to bridge i."""
    return 150.0 + GAP * i


def see(art, x, z, h):
    """The column and row (both as numbers) of a place: metres right of straight ahead, metres away, metres over the water."""
    P = PLAN[art]
    return P['van'] + P['focal'] * x / z, P['hor'] - P['focal'] * VERT * (h - P['eye']) / z


def haze(name, base, share, mist):
    """A ramp seen through `share` of mist."""
    pk.register_ramps({name: [hexc([a * (1 - share) + b * share for a, b in zip(rgb(c), rgb(mist))]) for c in pk.paint_kit.RAMPS[base]]})


MIST = '#B9C3C9'
AIR = 430.0                                                                 # metres of this morning's air that hide 63%
SHARE = [1 - np.exp(-GAP * i / AIR) for i in range(3)]
for i_ in range(3):
    for part in ('bridgeyellow', 'stone', 'snow'):
        haze(f'pa_{part}_{i_}', f'pa_{part}', SHARE[i_], MIST)
FINE = FINE + ('pa_snow_0', 'pa_snow_1', 'pa_snow_2')


def ground(art):
    """For each pixel below the horizon the place on the water's level it shows: metres to the right, metres away."""
    P = PLAN[art]
    z = P['focal'] * VERT * P['eye'] / np.maximum(YY + 0.5 - P['hor'], 0.2)
    return (XX + 0.5 - P['van'] - 0.5) * z / P['focal'], z


def middle(z):
    """The middle of the river, metres right of straight ahead, at a distance: it swings left, then away to the right."""
    return np.interp(z, [0, 150, 250, 360, 460, 570, 700, 1100], [0, 0, -34, -57, 0, 143, 360, 1500])


def shore(art):
    """The snowy banks on both sides of the river, and how far off each pixel of them lies."""
    x, z = ground(art)
    half = 112 + 10 * (vn(z / 40.0, 0 * z, 1.0, 3) - 0.5)
    return (YY >= PLAN[art]['hor']) & (abs(x - middle(z)) > half), z


def blocks():
    """The city: plain blocks along both banks, far rows first: metres away, metres right, width, height."""
    out, rnd = [], np.random.RandomState(5)
    for z in (1000, 820, 680, 570, 480, 400):
        for side in (-1, 1):
            u = 128.0 + rnd.randint(0, 20)
            while u < 620:
                w = int(rnd.randint(34, 80))
                x = float(middle(z)) + side * (u + (w if side < 0 else 0))
                out.append((z, x, w, int(rnd.randint(16, 46)), len(out)))
                u += w + int(rnd.choice([0, 0, 0, 60]))
    return out


BLOCKS = blocks()


def city(T, art):
    on, z = shore(art)
    far = 1 - np.exp(-z / AIR)
    T.put(on, 'pa_far', whole(6.6 + 1.0 * far + 0.9 * (vn(XX / 3.0, YY / 1.2, 1.0, 12) - 0.5), 2))
    H = PLAN[art]['hor']
    hill = H - 0.5 - (3.4 if art else 1.2) * (0.5 + 0.5 * np.sin(XX / 11.0 + 0.6)) - 1.2 * vn(XX / 4.0, 0 * XX, 1.0, 7)
    hill = np.minimum(hill, H - 1)
    T.put((YY >= hill) & (YY < H + 2), 'pa_far', whole(5.6 - 0.5 * vn(XX / 2.0, YY / 1.0, 1.0, 9), 2))
    for z, x, w, h, n in BLOCKS:
        a, foot = see(art, x, z, 0)
        b, top = see(art, x + w, z, h)
        a, b, foot, top = int(round(a)), int(round(b)) - 1, int(round(foot)), int(round(top))
        if b < a:
            continue
        tone = 1.6 + 0.9 * float(_hash(n, 1, 3)) + 1.6 * (1 - np.exp(-(z - 300) / AIR))
        T.put(box(a, top, b, foot), 'pa_far', whole(tone, 2))
        T.put(box(b, top, b, foot) if b > a + 1 else YY < 0, 'pa_far', whole(tone - 0.6, 2))
        T.put(box(a, top, b, top), 'pa_far', 6.0 if art else 4.5)


def chain(art, i):
    """The row of a bridge's chain at every column: a parabola between the towers' tops, half of one over each side span; where it stands is the second value."""
    z = away(i)
    ax, bx = (see(art, BEND[i] + s * SPAN / 2, z, 0)[0] for s in (-1, 1))
    lx, rx = (see(art, BEND[i] + s * (SPAN / 2 + SIDE), z, 0)[0] for s in (-1, 1))
    top, low = see(art, 0, z, DECK + TOWER - 0.8)[1], see(art, 0, z, DECK)[1] - (2.0, 1.0, 1.0)[i]
    x, ax, bx = np.arange(N, dtype=float), round(ax), round(bx)
    u = np.where(x < ax, np.clip((x - lx) / (ax - lx), 0, 1), np.where(x > bx, np.clip((rx - x) / (rx - bx), 0, 1), abs(x - (ax + bx) / 2) / ((bx - ax) / 2)))
    return low + (top - low) * np.where((x < ax) | (x > bx), 0.35 * u + 0.65 * u * u, u * u), (x >= lx) & (x <= rx)


def plan(art, i):
    """The whole pixels of bridge i: columns of its towers, rows of its deck, tower tops and waterline."""
    z = away(i)
    r = lambda x, h: [int(round(c)) for c in see(art, x, z, h)]            # noqa: E731
    return dict(a=r(BEND[i] - SPAN / 2, 0)[0], b=r(BEND[i] + SPAN / 2, 0)[0], deck=r(0, DECK)[1], top=r(0, DECK + TOWER)[1], sea=r(0, 0)[1], left=r(BEND[i] - SPAN / 2 - SIDE, 0)[0], right=r(BEND[i] + SPAN / 2 + SIDE, 0)[0],
                thick=(3, 2, 1)[i], wide=(3, 2, 2)[i])


def hung(T, art, i):
    """The chain and its hangers."""
    B, Y = plan(art, i), f'pa_bridgeyellow_{i}'
    row, there = chain(art, i)
    x = np.arange(N)
    far = np.minimum(abs(x - B['a']), abs(x - B['b']))
    if STEP[i] < 50:
        T.put(((far % STEP[i] == 0) & there)[None, :] & (YY > row[None, :]) & (YY < B['deck']), Y, 3.5)
    on = np.zeros((N, N), bool)
    r = np.round(row).astype(int)
    for c in np.nonzero(there)[0]:
        near = [r[q] for q in (c - 1, c + 1) if 0 <= q < N and there[q]]
        lo = max([r[c]] + [(r[c] + q) // 2 for q in near if q > r[c]])
        for y in range(r[c], lo + 1):
            if 0 <= y < N:
                on[y, c] = True
    T.put(on, Y, 5.0)
    if i == 0:
        T.put(shifted(on, 0, 1) & ~on & (YY < B['deck']), Y, 2.5)


def road(T, art, i):
    B, Y = plan(art, i), f'pa_bridgeyellow_{i}'
    on = (XX >= B['left']) & (XX <= B['right'])
    d, t = B['deck'], B['thick']
    T.put(on & (YY > d) & (YY <= d + t), Y, 4.5)
    T.put(on & (YY == d + t), Y, 2.6 if i < 2 else 4.0)
    T.put(on & (YY == d), f'pa_snow_{i}', 5.4)


def towers(T, art, i):
    B, Y, S = plan(art, i), f'pa_bridgeyellow_{i}', f'pa_stone_{i}'
    d, w, t = B['deck'], B['wide'], B['thick']
    for x in (B['a'], B['b']):
        a = x - w // 2
        o = i == 0
        T.put(box(a - o, d + t + 1, a + w - 1 + o, B['sea']), S, 5.5)
        T.put(box(a + w - 1, d + t + 1, a + w - 1 + o, B['sea']), S, 3.5)
        T.put(box(a - o, d + t + 1, a + w - 1 + o, d + t + 1), f'pa_snow_{i}', 4.6) if o else None
        T.put(box(a, B['top'], a + w - 1, d + t), Y, 5.5)
        T.put(box(a + w - 1, B['top'], a + w - 1, d + t), Y, 2.8)
        T.put(box(a, B['top'] - 1, a + w - 1, B['top'] - 1), f'pa_snow_{i}', 6.0)


# ---- the river

def river(T, art, p):
    """Pewter water in long level strokes that drift past the boat, the sky and the yellow steel broken in it, and a few pans of ice."""
    P, B = PLAN[art], plan(art, 0)
    wet = T.isa('pa_pewter')
    d = YY - P['hor']
    far = np.clip(d / 26.0, 0.12, 1.3)
    q = p / BEATS
    n = pvn((XX + 64.0 * q) / 8.0, YY, 8, 21) - 0.5                       # drifts its whole eight cells a loop
    T.lift(wet, whole(0.9 * n * far, 4))
    b = YY - B['sea']                                                       # the near bridge in the water
    gold = np.zeros((N, N), bool)
    for x in (B['a'], B['b']):
        for r, dx, w in ((1, -1, 4), (2, 0, 3), (4, -1, 3), (5, 1, 3), (7, 0, 2), (9, -1, 3), (11, 1, 2)):
            gold |= (b == r) & (XX >= x + dx - (r + p // 4) % 2) & (XX < x + dx - (r + p // 4) % 2 + w)
    T.put(gold & wet, 'pa_bridgeyellow', whole(3.6 - 0.10 * b, 2))
    for i, (x, y, w, h) in enumerate(PANS[art]):                          # ice, carried down the river past the boat, once round a loop
        at = (x - 80.0 * q) % 80 - 12
        for j in range(h):
            in_ = (0, 1, 0)[(j + i) % 3]
            on = (YY == y + j) & (XX >= round(at) + in_ + (j == h - 1)) & (XX < round(at) + w - in_)
            T.put(on & wet, 'pa_snow', 3.0 if j < h - 1 else 1.0)


PANS = {True: [(6, 39, 11, 3), (40, 43, 7, 2), (60, 37, 8, 2)], False: []}


# ---- who is on the boat

# the arms are 6 px long, mitten included, in every drawing; what they reach for, the deckhand walks up to
# heads look right: two rows of hat, then five of skin (brow, eye, nose, mouth, chin); the nose alone stands a column out
HAND = {
    'pat': ['..hhhH.......',
            '..bbbbb......',
            '..ggsll......',
            '..gslel......',
            '..gsllln.....',
            '..Sslml......',
            '...slll......',
            '...cccc......',
            '.CCooOcc...tt',
            'CC.rrrOcccct.',
            'CC.oooO......',
            '.CCdddd......',
            '.ttdd.dd.....',
            '...kk.kkk....'],
    'up':  ['..hhbll......',
            '.hhhblel.....',
            '.hhbgslln....',
            '..bgSsml.....',
            '...gSsll.....',
            '....sss......',
            '...cccc......',
            '.CCooOcc.....',
            'CC.rrrcc..t..',
            'CC.ooocccctt.',
            '.CCdddd......',
            '.ttdd.dd.....',
            '...kk.kkk....'],
    # close by and leaning in, both arms straight up from the shoulder, the near one lit, the mittens flat on the snowman's cap
    'shield': ['..hhhH.......',
               '..bbbbb...TTT',
               '..ggsll..ttt.',
               '..gslel.Ca...',
               '..gslllnaa...',
               '..Sslml.aa...',
               '...slll.a....',
               '...cccaaa....',
               '..CcooOa.....',
               '.CCrrrO......',
               '..CoooO......',
               '..ddddd......',
               '.ddd..dd.....',
               'kkk...kkk....'],
    'hit': ['...ww...wwww.ww.',
            '..wwhH.wwwwwwwwW',
            '..bbbbbwwwTTTwW.',
            '..ggsll..ttt....',
            '..gslxl.Ca......',
            '..gslllnaa......',
            '..Sslml.aa......',
            '...slll.a.......',
            '..wcccaaa.......',
            '.wwwooOaw.......',
            'wwCrrrOw........',
            '..CoooO.........',
            '..ddddd.........',
            '.ddd..dd........',
            'kkk...kkk.......'],
    'twin': ['...ww........',
             '..wwhHW......',
             '..bbbbb......',
             '..ggsll......',
             '..gslel......',
             '..gsllln.....',
             '..Sslml......',
             '...slll......',
             '..wwwwwW.....',
             '.wwoooOwW....',
             '.wwrrrOwW....',
             '.wwoooOwW....',
             'wwwwwwwwwW...',
             'wwwwwwwwWW...',
             '.wkkwkkwW....'],
    'shake': ['...ww..W.....',
              '.ww..........',
              '.W.hhhH..ww..',
              '...bbbbb.wW..',
              '...ggsll.....',
              'ww.gslxl.....',
              'wW.gsllln....',
              '...Sslml..ww.',
              '....slll..W..',
              '...Ccccc.....',
              '..CCooOcc..tt',
              'wCC.rrrOccct.',
              'WCC.oooO.....',
              '..ttdddd..ww.',
              '...dd.dd..W..',
              '...kk.kkk....'],
    'last': ['..hhhH.......',
             '..bbbbb......',
             '..ggsll......',
             '..gslxl......',
             '..gsllln.....',
             '..Sslml......',
             '...slll......',
             '...cccc......',
             '.CCooOcc.....',
             'CC.rrrcc..t..',
             'CC.ooocccctt.',
             'wCCdddd...w..',
             'wttdd.dd.www.',
             'www.kk.kkkwww'],
}
HAND['shake'] = HAND['shake'][1:]
HAND['wink'] = [r.replace('e', 'x') for r in HAND['twin']]
SNOWMAN = ['...PPQ.....',
           '..PPPPQ....',
           '..wwwwwW...',
           '..wewweW...',
           '..wwwqpW...',
           '..wwwwWW.i.',
           '..ooooO.i..',
           '..ooooOOi..',
           '.wrrrrrWW..',
           '.wooooOWW..',
           '.wwwwwwWW..',
           '..wwwwWW...']
BOATINK = dict(a=('pa_denim', 2.4), T=('pa_cloth_teal', 5.4), x=('pa_skin', 2.8), h=('pa_cloth_red', 2.4), H=('pa_cloth_red', 3.4), b=('pa_cloth_red', 1.2), g=('pa_hair', 4.4), G=('pa_hair', 4.4), s=('pa_skin', 4.6), l=('pa_skin', 5.4), S=('pa_skin', 3.8), e=('pa_hair', 0.0), n=('pa_skin', 5.8), m=('pa_skin', 3.4),
               o=('pa_carrot', 4.6), O=('pa_carrot', 3.4), r=('pa_paint_cream', 7.0), c=('pa_denim', 2.0), C=('pa_denim', 1.0), t=('pa_cloth_teal', 6.2), d=('pa_denim', 0.4), k=('pa_hair', 0.4),
               P=('pa_cloth_plum', 3.6), Q=('pa_cloth_plum', 2.4), w=('pa_snow', 6.4), W=('pa_snow', 3.6), q=('pa_carrot', 4.0), p=('pa_carrot', 5.0), i=('pa_iron', 1.6))

# the tale of the boat, by pose: which drawing of the deckhand and how far it stands from its place
TALE = [('pat', 0)] * 5 + [('up', 0)] * 2 + [('pat', 0)] * 4 + [('up', 0), ('up', 1), ('up', 2), ('up', 2)] + [('shield', 3)] * 4 + [('hit', 3), ('hit', 2)] + [('twin', 1), ('twin', 0), ('twin', -1), ('wink', -2), ('twin', -2), ('twin', -2), ('twin', -2)] + [('shake', -2), ('shake', -1), ('last', -1)] + [('pat', 0)]
FEET, BOWX, HANDX = 60, 41, 31                                              # the row they stand on, the snowman's and the deckhand's first columns


def boat(T, art, p):
    """The little towboat, the barge lashed to its bow, the snowman and the deckhand."""
    f = FEET
    # barge
    T.put(box(17, f + 1, 56, f + 3) & (XX <= 58 - (YY - f)), 'pa_iron', whole(4.2 - 0.7 * (YY - f - 1), 2))
    T.put(box(17, f, 57, f), 'pa_snow', 5.0)
    T.put(box(17, f + 1, 57, f + 1), 'pa_iron', 2.0)
    # towboat
    T.put(box(0, f, 16, f + 3), 'pa_cloth_teal', whole(2.0 - 0.4 * (YY - f), 2))
    T.put(box(0, f, 16, f), 'pa_paint_cream', 5.0)
    T.put(box(0, f - 7, 13, f - 1), 'pa_paint_cream', 4.6)
    T.put(box(13, f - 7, 13, f - 1), 'pa_paint_cream', 3.0)
    T.put(box(2, f - 5, 4, f - 3) | box(6, f - 5, 6, f - 3), 'pa_glass', 2.4)
    T.put(box(9, f - 5, 11, f - 1), 'pa_cloth_teal', 2.0)
    T.put(box(0, f - 8, 14, f - 8), 'pa_snow', 5.4)
    T.put(box(3, f - 13, 13, f - 9), 'pa_paint_cream', 5.0)
    T.put(box(13, f - 13, 13, f - 9), 'pa_paint_cream', 3.4)
    T.put(box(5, f - 12, 13, f - 10), 'pa_window', 6.0)
    T.put(box(9, f - 12, 9, f - 10), 'pa_paint_cream', 3.4)
    T.put(box(2, f - 14, 14, f - 14), 'pa_snow', 5.6)
    T.put(box(3, f - 15, 13, f - 15), 'pa_snow', 6.4)
    T.put(box(0, f - 13, 1, f - 9), 'pa_cloth_red', 2.6)
    T.put(box(15, f - 3, 16, f - 1), 'pa_iron', 2.0)                       # the pushing knee
    T.sprite(SNOWMAN, BOWX, f - 1, BOATINK)
    name, dx = TALE[p % BEATS]
    T.sprite(HAND[name], HANDX + dx, f - 1, BOATINK)


# ---- traffic

def bus(T, art, i, x):
    """A plain town bus on bridge i with its nose at column x; the first bridge's chain hangs in front of it."""
    y = plan(art, i)['deck']
    if i == 0:
        L, H = 19, 8
        a = x - L + 1
        T.put(box(a, y - H, x, y - 2), 'pa_cloth_teal', 3.0)
        T.put(box(a, y - 3, x, y - 3), 'pa_cloth_teal', 3.6)
        T.put(box(a + 1, y - H + 2, x, y - H + 4), 'pa_glass', 1.8)
        for c in range(a + 4, x - 1, 4):
            T.put(box(c, y - H + 2, c, y - H + 4), 'pa_cloth_teal', 3.0)
        T.put(box(a + 1, y - H, x - 1, y - H), 'pa_snow', 2.6)
        T.put(box(a + 3, y - 2, a + 5, y - 1) | box(x - 5, y - 2, x - 3, y - 1), 'pa_hair', 0.6)
    elif i == 1:
        T.put(box(x - 7, y - 3, x, y - 1), 'pa_cloth_teal', 3.0)
        T.put(box(x - 6, y - 2, x, y - 2), 'pa_glass', 2.0)
    else:
        T.put(box(x - 4, y - 2, x, y - 1), 'pa_cloth_teal', 3.6)


RIDER = {
    'a': ['....uUu......',
          '...uuuuu.....',
          '...lelss.....',
          '..nlllsS.....',
          '...lmrrrr....',
          '...jjjjrrrr..',
          '..jjjjjj..rr.',
          '.tk..ddjj.kk.',
          'k.fkf.ddfk..k',
          'k..kfffdkk..k',
          '.kk...ff..kk.'],
    'b': ['....uUu......',
          '...uuuuu.....',
          '...lelss.....',
          '..nlllsS.....',
          '...lmrrr.....',
          '...jjjjrrrrr.',
          '..jjjjjj....r',
          '.tk.dddjj.kk.',
          'k.fkdd..fk..k',
          'k..kfdffkk..k',
          '.kk.ff....kk.'],
    'look': ['....uUu......',
             '...uuuuu.....',
             '...lelel.....',
             '...lllll.....',
             '...rmmrrrr...',
             '...jjjj.rrrr.',
             '..jjjjjj.....',
             '.tk..ddjj.kk.',
             'k.fkf.ddfk..k',
             'k..kfffdkk..k',
             '.kk...ff..kk.'],
    'stop': ['....uUu......',
             '...uuuuu.....',
             '...lelel.....',
             '...lllll.....',
             '...rmmrr.....'.replace('mm', 'mm'),
             '..jjrrjjj....',
             '..jjjrjjj....',
             '.kjjdrdjj.kk.',
             'k.ftd.dtfk..k',
             'k..kdfdfkk..k',
             '.kk.f.f...kk.'],
    'wave': ['....uUu......',
             '...uuuuu.tt..',
             '...lelel.tt..',
             '...lllll.jj..',
             '...rmmrrjj...',
             '..jjrrjjj....',
             '..jjjrjjj....',
             '.kjjdrdjj.kk.',
             'k.ftd.dffk..k',
             'k..kdfdfkk..k',
             '.kk.f.f...kk.'],
}
RIDEINK = dict(u=('pa_cloth_teal', 5.4), U=('pa_cloth_teal', 6.6), l=('pa_skin', 7.6), s=('pa_skin', 6.8), n=('pa_skin', 7.8), m=('pa_skin', 5.8), S=('pa_skin', 6.0), e=('pa_hair', 2.2), r=('pa_cloth_red', 5.0), j=('pa_cloth_plum', 3.4), t=('pa_cloth_red', 6.4), d=('pa_denim', 1.6), f=('pa_steel', 5.0),
               k=('pa_hair', 0.4))
STOP = 20                                                                   # the column where the rider halts


# where the rider is, pose by pose from the 18th: the columns are picked so that the chain never runs into the profile; on the one step that must cross it the rider looks at us
COURSE = [(56, 'b'), (51, 'a'), (42, 'b'), (36, 'a'), (30, 'b'), (25, 'a'), (STOP, 'stop'), (STOP, 'wave'), (STOP, 'wave'), (STOP, 'wave'), (STOP, 'stop'), (STOP, 'stop'), (18, 'a'), (12, 'look'), (5, 'a'), (-1, 'b'), (-7, 'a')]


def ride(p):
    """The rider's first column at pose p, and the drawing: in from the right, a halt at the rail, out at the left."""
    q = (p - 20) % BEATS
    return COURSE[q] if q < len(COURSE) else None


# buses: bridge: (pose at which the nose stands on the panel's edge or the bridge's end, columns a pose)
BUSES = {2: (0, 5), 1: (6, 6), 0: (12, 8)}


def nose(art, i, p):
    """The column of the bus's nose on bridge i at pose p, or None while there is no bus."""
    B = plan(art, i)
    start, step = BUSES[i]
    x = max(B['left'], 0) + step * ((p - start) % BEATS)
    return x if x < min(B['right'], N) + 20 else None


# the snow each bus throws over the edge: bridge: (pose at which it goes over, column)
THROW = {2: (3, 47), 1: (10, 21), 0: (17, 42)}
LUMP = ['..www.......',
        '.wwwwwww.ww.',
        'wwwwwwwwwww.',
        '.WwwwWwwwWW.',
        '...WW..WW...']


def lumps(T, art, p):
    """Snow in the air, and the small splash where a far lump meets the water."""
    for i in (2, 1):
        when, x = THROW[i]
        B, q = plan(art, i), p - when
        S = f'pa_snow_{i}'
        if 0 <= q <= 2:
            y = B['deck'] + int(round((B['sea'] - B['deck']) * (0, .45, .9)[q]))
            T.put(box(x, y, x + i % 2 + 1, y) | box(x + 1, y + 1, x + i % 2 + 1, y + 1), S, 7.0)
            T.put(box(x - 1, y + 1, x - 1, y + 1) if q else YY < 0, S, 6.0)
        elif q in (3, 4):
            y = B['sea']
            T.put(box(x - 1, y, x + 3 - (i == 2), y), S, 6.0 if q == 3 else 4.0)
            if q == 3:
                T.put(box(x + 1, y - 1, x + 1, y - 1), S, 6.0)
    when, x = THROW[0]
    q = p - when
    if q in (0, 1):
        top = (plan(art, 0)['deck'] - 2, None)[0] if q == 0 else (plan(art, 0)['deck'] + FEET - 14) // 2
        T.sprite(LUMP, x - 5, top + 4, BOATINK)


_STILL = {}


def still(art):
    """Everything that never moves but the near bridge's chain, which hangs in front of its bus."""
    if art not in _STILL:
        T = Tones()
        P = PLAN[art]
        T.put(YY >= 0, 'pa_palemorning', whole(sky_steps(P['sky'], YY), 4))
        T.put(YY >= P['hor'], 'pa_pewter', np.interp(YY - P['hor'], [0, 6, 16, 30, 54], [6.0, 5.0, 4.0, 3.0, 2.4]))
        city(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    river(T, art, p)
    for i in (2, 1, 0):
        road(T, art, i)
        x = nose(art, i, p)
        if x is not None:
            on = T.copy()
            bus(on, art, i, x)
            B = plan(art, i)
            m = (XX >= B['left']) & (XX <= B['right'])
            for k in range(len(on.names)):
                T.index(on.names[k])
            T.step[m], T.name[m] = on.step[m], on.name[m]
        hung(T, art, i)
        towers(T, art, i)
    r = ride(p)
    if r:
        T.sprite(RIDER[r[1]], r[0], plan(art, 0)['deck'] - 1 + 1, RIDEINK)
    lumps(T, art, p)
    boat(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crossing')


if __name__ == '__main__':
    skies = {'pale morning': [(y, pk.shade('pa_palemorning', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
