"""sylvan-lake: smooth granite boulders standing in still Sylvan Lake in the Black Hills, for the South Dakota series on a 64x64 LED panel.

The picture. Five great rounded granite boulders stand straight out of clear blue water, two leaning together on the left and three on the right, each turned over in the lake below a thin dark waterline. Between them
one bright channel opens to a far shore of ponderosas. A yellow canoe with two paddlers crosses it. On a low rock near us sits a swimmer with a towel round the shoulders. Late morning sun from the left: warm left
faces, violet shade on the right; high thin clouds.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The canoe glides out of the channel behind the right-hand boulder, its ripples sliding the reflections aside until they heal; the swimmer
swings a foot and rings spread from it while a white gull flies by, low over the water; the canoe comes out from behind the left-hand boulder and glides back to where it began.

The face. The boulders stand in the two side columns with plain sky between them; everything else lies below the date. Nothing at x 10-54 above row 28 changes.

Helpers: stone (one smooth boulder from its edges, its line between sun and shade and its cracks), reflect (a boulder in the water on sd_sylvan_glass), ripple (how far the canoe's wake slides a reflection)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sylvan-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Sylvan Lake", "category": "nature",
        "description": "A yellow canoe slips between the great smooth granite boulders that stand in still Sylvan Lake, in the Black Hills of South Dakota, while a swimmer "
                       "dips a foot from a low rock. #southdakota #blackhills #pixelart"}
TEXT = ('#1C1250', '#520A30')         # the series' day pair, dark on pale

# The series' ramps (badlands_sunrise.py), shadow (0) to full light (10), and one of this design's own.
pk.register_ramps({
    # clear June day sky: deep blue (0-2), sky blue (3-4), pale blue (5-6), lilac pearl (7-8), cream (9-10)
    'sd_day': pk.make_ramp(['#4488D8', '#6CAEEC', '#9CCEF6', '#CCE2F8', '#F2E6F0', '#FFF2D4']),
    # thunderheads and haze: violet blue (0-2), lilac (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'sd_cloud': pk.make_ramp(['#5A62B0', '#8484CC', '#B4A2DA', '#E8BCD2', '#FFD8C0', '#FFF6E0']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # Black Hills granite: deep violet (0-2), grey violet (3-4), lilac grey (5-6), rosy stone (7-8), sunlit (9-10)
    'sd_granite': pk.make_ramp(['#2A2860', '#50488C', '#8272B0', '#B89CC6', '#ECC4C4', '#FFEED0']),
    # lake and river by day: deep blue (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'sd_water': pk.make_ramp(['#143070', '#1E5498', '#3280C0', '#66AEDC', '#AED8F0', '#FAF8EC']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
    # granite in still water: ink blue (0-2), blue violet (3-4), slate lilac (5-6), lilac (7-8), pale rose (9-10)
    'sd_sylvan_glass': pk.make_ramp(['#142A68', '#2C428C', '#5464AC', '#8890C6', '#BCB0D0', '#E8D2D2']),
})
FINE = ('sd_day',)          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)



class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


# ---- boulders

def edge(pts):
    """A hand-laid line down the panel: the column at each row, from (row, column) points."""
    return np.interp(YY, [q[0] for q in pts], [q[1] for q in pts])


def stone(T, S, plain=False):
    """One smooth boulder: S['left'] and S['right'] its edges and S['split'] the line where sun meets shade, all (row, column) points; its first row is its crest and its last its waterline. Broad flat
    tones, a warm crest, a cool light along the shaded edge, and a few long dark cracks ((row, column) points); plain leaves out cracks and worn patches, for the reflection."""
    a, b, m = (np.round(edge(S[q])) for q in ('left', 'right', 'split'))
    top, foot = S['left'][0][0], S['foot']
    on = (YY >= top) & (YY <= foot) & (XX >= a) & (XX <= b)
    wide = np.maximum(8, b - np.maximum(a, 0))
    q = (XX - m + 1.6 * (vn(XX, YY * 0.5, 5.0, S['seed']) - 0.5)) / wide
    tone = np.select([q < -0.26, q < -0.04, q < 0.08, q < 0.36], [7.8, 6.8, 5.4, 3.8], 2.8)
    worn = vn(XX + 0.25 * YY, YY * 0.45, 5.0, S['seed'] + 5)
    tone = tone + (0 if plain else 0.9) * ((worn > 0.70) * 1.0 - (worn < 0.24))                # a few broad worn patches a step apart
    up = on & ~np.roll(on, 1, 0) & (YY > 0)
    tone = np.where((up | np.roll(up, 1, 0)) & (q < 0.06), 9.0, np.where(up, 5.8, tone))
    tone = np.where(on & ~np.roll(on, -1, 1) & (XX < N - 1) & (q > 0.10), 4.4, tone)
    T.put(on, 'sd_granite', whole(tone - S.get('back', 0), 1))
    for crack in () if plain else S['cracks']:
        marks = {q for (ya, xa), (yb, xb) in zip(crack, crack[1:]) for q in pk.line(xa, ya, xb, yb)}
        for x, y in sorted(marks):
            if 0 <= x < N and on[y, x]:
                T.step[y, x] = 3.6 if T.step[y, x] > 5 else 1.4
    T.put(on & (YY == foot), 'sd_granite', 1.0)             # the thin dark waterline
    return on


def ripple(P, p, y, x):
    """How strongly the canoe's wake moves the water at a place (0 to 1) and how long ago it came: it spreads toward us from the canoe's line and dies away."""
    d = abs(y - P['canoe'])
    best = (0.0, 0.0)
    for stern, q in track(P, p):
        t = q - 0.55 * d - 0.15 * abs(x - stern)
        if 0 <= t < 9:
            hit = math.sin(math.pi * min(1, (t + 1) / 10)) * math.exp(-d / 9.0)
            best = max(best, (hit, t))
    return best


def reflect(T, stones, P, p):
    """Each boulder turned over about its own waterline, on the darker and bluer sd_sylvan_glass, pressed together a little so that its crest shows too; pairs of rows slip sideways and level pieces of open water show
    more and more toward us."""
    for S in stones:
        B = Tones()
        on = stone(B, S, True)
        foot = S['foot']
        for y in range(foot + 1, N):
            d = y - foot
            up = foot - int(round(d * P['press']))
            if up < S['left'][0][0]:
                break
            pair = d // 2
            for x in range(N):
                hit, t = ripple(P, p, y, x)
                sl = int(round((0.5 + 0.02 * d) * math.sin(pair * 2.3 + S['seed']))) if d > 2 else 0
                sl += int(round(3.6 * hit * math.sin(1.6 * pair + 0.9 * p)))
                c = min(N - 1, max(0, x + sl))
                if not on[up, c]:
                    continue
                if d % 3 == 2 and _hash(float((x + 3 * (y % 5)) // 8), float(y), S['seed']) < 0.018 * d + 0.4 * hit:
                    continue
                T.dot(x, y, 'sd_sylvan_glass', whole(0.86 * B.step[up, c] - 0.03 * d + 0.9 * hit, 1))


# ---- trees, sky and water

def ponderosa(T, x, foot, tall, seed, light=0.0):
    """A far ponderosa: flat overlapping tufts on alternate sides of a hidden stem, lit on the left, a short bare trunk below."""
    crown = int(round(tall * 0.8))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'sd_wood', 3.0 + light)
            continue
        u = (j + 0.6) / crown
        for side in (-1, 1):
            k, part = divmod(j + (1 if side > 0 else 0) + seed, 3)
            reach = tall * 0.24 * min(1, 1.5 * u) * (0.4 + 0.3 * part) * (0.7 + 0.6 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                T.dot(x + side * q, y, 'sd_pine', whole(3.6 + (1.4 if side < 0 else -0.8) + (0.8 if part == 0 else -0.6 if part == 2 else 0) + light, 1))


def clouds(T, marks):
    """High thin clouds: long level wisps laid by hand, (row, first column, length, step), over the sky."""
    for y, x, long, step in marks:
        for q in range(x, x + long):
            T.dot(q, y, 'sd_day', step - (1.0 if q in (x, x + long - 1) else 0))


def lake(T, P, p):
    """Clear water: bright in the channel under the far shore, deep blue toward us, with broken level bands and the far pines' short dark reflection."""
    h = P['shore']
    s = np.interp(YY, P['water'][0], P['water'][1])
    s = s + 0.5 * (vn(XX / 7.0, YY, 1.0, 6) > 0.6)
    T.put(YY > h, 'sd_water', whole(s, 2))
    for x, long, deep in P['mirrored']:                     # the pines, dark and short under the far shore
        for d in range(1, deep + 1):
            for q in range(x, x + long):
                if _hash(float(q // 3), float(d), 4) > 0.10 + 0.5 * d / deep:
                    T.dot(q, h + d, 'sd_water', 4.4 + 0.2 * d)
    for y in range(h + 1, N):                                # the wake on open water
        for x in range(N):
            hit, t = ripple(P, p, y, x)
            wave = math.sin(2.1 * (y - P['canoe']) - 0.9 * p)
            if hit > 0.12 and abs(wave) > 0.4 and vn(x / 6.0, y, 1.0, 21) > 0.36:
                T.step[y, x] = min(max(8.2, T.step[y, x]), whole(T.step[y, x] + (1.6 if wave > 0 else -2.6) * hit, 2))


# ---- the canoe, 15 px, heading right

HULL = ['y.............y', 'yYYYYYYYYYYYYYy', '.yyyyyyyyyyyyo.', '...ooooooooo...']
SIT = ['.hh.', '.hs.', 'vvv.', 'wvvs', 'wvv.']
SEATS = (2, 8)
WEAR = (dict(h=('sd_hide', 1.0), s=('sd_skin', 5.0), v=('sd_cool', 4.0), w=('sd_cool', 2.4)), dict(h=('sd_hide', 3.6), s=('sd_skin', 8.0), v=('sd_warm', 4.0), w=('sd_warm', 2.4)))
# the bow paddler's paddle, columns from that person's left and rows from the rail, the last two marks its blade: reaching, pulling, and held up at rest
STROKE = [[(3, -2), (4, -1), (5, 0), (6, 1), (7, 2), (7, 3)], [(3, -2), (3, -1), (4, 0), (4, 1), (5, 2), (5, 3)], [(2, -1), (3, -2), (4, -3), (5, -4), (6, -5), (7, -6)]]
# the canoe's way round the loop: (pose, columns from its place in frame 0); it leaves behind the right-hand boulder and comes back from behind the left-hand one
GO = [(0, 0), (2, 0), (3, 1), (4, 2), (5, 4), (6, 6), (7, 8), (8, 10), (9, 12), (10, 14), (11, 16), (12, 18), (13, 20)]
COME = [(19, -22), (20, -20), (21, -18), (22, -16), (23, -14), (24, -12), (25, -10), (26, -8), (27, -6), (28, -4), (29, -2), (30, -1), (31, 0), (32, 0)]


def where(p):
    """Columns the canoe is from its place in frame 0 at pose p, or None while it is hidden."""
    for way in (GO, COME):
        if way[0][0] <= p <= way[-1][0]:
            return int(round(np.interp(p, *zip(*way))))
    return None


def track(P, p):
    """Where the stern has lately been: (column, poses ago), counted round the loop, only where the canoe was moving."""
    out = []
    for q in range(0, 16):
        a, b = where((p - q) % BEATS), where((p - q - 1) % BEATS)
        if a is not None and b is not None and a != b:
            out.append((P['bow'] + a - 1, q))
    return out


def canoe(T, P, p):
    dx = where(p)
    if dx is None:
        return
    x0, y0 = P['bow'] + dx, P['canoe']
    if x0 > P['hide'] or x0 + 14 < P['show']:            # no scraps of it at a boulder's edge
        return
    for seat, wear in zip(SEATS, WEAR):
        T.sprite(SIT, x0 + seat, y0 - 3, wear)
    T.sprite(HULL, x0, y0, dict(y=('sd_clover', 6.6), Y=('sd_clover', 8.2), o=('sd_clover', 4.9)))
    still = p <= 2 or p >= 30
    for i, (a, b) in enumerate(STROKE[2 if still else p // 2 % 2] if x0 + SEATS[1] > 27 else ()):          # no paddle before the paddler shows
        T.dot(x0 + SEATS[1] + a, y0 - 2 + b, 'sd_wood', 2.6 if i < 4 else 5.0)
    for q in range(2, 13):                                   # the dark waterline and the broken yellow below it
        T.dot(x0 + q, y0 + 1, 'sd_water', 1.4)
    for a, long, d in ((1, 8, 2), (11, 2, 2), (4, 7, 3), (6, 3, 4)):
        for q in range(long):
            T.dot(x0 + a + q, y0 + d, 'sd_clover', 6.2 - 0.3 * d)


# ---- the swimmer on the low rock

SWIMMER = {'rest': ['....hh..', '...hhhh.', '...sshh.', '....s...', '...cttt.', '...cstt.', '...cstt.', '.ssscst.', '.s.Scc..', '.s.S....', '.s......'],
           'swing': ['....hh..', '...hhhh.', '...sshh.', '....s...', '...cttt.', '...cstt.', '...cstt.', '.ssscst.', '.s.Scc..', 's..S....', 's.......']}
SWIM_INKS = dict(h=('sd_hide', 2.4), s=('sd_skin', 8.2), S=('sd_skin', 6.2), c=('sd_warm', 4.0), t=('sd_white', 7.6))


KICK = (14, 15, 18, 19)               # the poses in which the near foot swings forward
RINGS = (14, 18)                      # the poses in which it touches the water


def rings(T, P, p):
    """Rings spreading from the swimmer's toes: the near and far arcs of a flat ellipse, growing and fading."""
    x0, y0 = P['swimmer'][0] - 1, P['swimmer'][1] + 1
    for start in RINGS:
        t = p - start
        if 0 <= t < 8:
            a, b = 2.2 + 1.7 * t, 0.9 + 0.62 * t
            for x in range(int(x0 - a), int(x0 + a) + 1):
                u = (x - x0) / a
                if abs(u) < 0.64 - 0.1 * (t % 2):
                    for way in (-1, 1) if t > 1 else (1,):      # at first one short dash, then two arcs
                        y = int(round(y0 + way * b * math.sqrt(1 - u * u)))
                        if 0 <= x < N and P['canoe'] + 4 < y < N:
                            T.dot(x, y, 'sd_water', whole(8.6 - 0.5 * t if way > 0 else 7.8 - 0.5 * t, 2))


# a white gull, 10 px, heading right, one near wing long and the far one short: w white, g its lilac shade, d the dark wingtip, y the bill
GULL = {'up': ['.d........', '.ww.......', '..ww..w...', '..gwwww...', '.wwwwwwwwy', '....ggg...'], 'down': ['......w...', '.wwwwwwwwy', '...wwwgg..', '..gww.....', '..ww......', '.d........']}
GULL_INKS = dict(w=('sd_white', 8.4), g=('sd_white', 4.4), d=('sd_cool', 1.0), y=('sd_warm', 6.0))
WINGS = ('up', 'up', 'down', 'down')
VISIT = (12, 22)                      # the poses in which it flies by, low over the water


def gull(T, P, p):
    q = p - VISIT[0]
    if 0 <= q <= VISIT[1] - VISIT[0]:
        rows = GULL[WINGS[q % 4]]
        T.sprite(rows, -5 + 6 * q, P['gull'] + 2 * (q // 2 % 2), GULL_INKS)


def picture(art, p=0):
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'sd_day', whole(s, 4))
    clouds(T, P['clouds'])
    for x, foot, tall, seed, light in P['pines']:
        ponderosa(T, x, foot, tall, seed, light)
    lake(T, P, p)
    for q in range(*P['reach']):                             # the far shore: a low bank of pale stone and grass
        T.dot(q, P['shore'], 'sd_granite', 6.4 if q % 7 < 4 else 4.4)
    canoe(T, P, p)
    for S in P['stones']:
        stone(T, S)
    reflect(T, P['stones'], P, p)
    rings(T, P, p)
    stone(T, P['rock'])
    T.sprite(SWIMMER['swing' if p in KICK else 'rest'], *P['swimmer'], SWIM_INKS)
    gull(T, P, p)
    return T


PLAN = {True: dict(
    sky=[(0, 1.0), (12, 2.5), (22, 4.25), (30, 6.0)],
    clouds=[(3, 20, 13, 7), (4, 24, 18, 8), (5, 33, 8, 6.5), (10, 29, 9, 6.5), (11, 31, 11, 7.5), (16, 24, 8, 6.5), (17, 26, 9, 7)],
    shore=30, reach=(20, 50), canoe=38, bow=28, press=1.35,
    water=([30, 33, 39, 46, 54, 63], [8.4, 7.8, 6.8, 5.2, 3.6, 2.4]),
    pines=[(22, 30, 12, 1, 0.5), (27, 30, 9, 2, 0.3), (30, 30, 13, 3, 0.5), (34, 30, 8, 5, 0.3), (37, 30, 11, 4, 0.5), (41, 30, 7, 7, 0.3), (44, 30, 13, 6, 0.5), (20, 20, 13, 9, 0), (61, 18, 13, 3, 0)],
    mirrored=[(21, 4, 2), (28, 5, 2), (35, 4, 2), (41, 5, 2)],
    stones=[
        dict(left=[(3, -2), (4, -5), (50, -5)], right=[(3, 5), (4, 8), (6, 11), (10, 13.5), (18, 16), (40, 18)], split=[(3, 3), (9, 5), (20, 5), (40, 3)], foot=40, seed=1, cracks=[[(7, 11), (13, 7), (21, 5), (30, 1)]], back=0.5),
        dict(left=[(14, 10), (15, 8), (17, 6), (21, 5), (29, 4), (36, 5), (42, 6)], right=[(14, 18), (15, 20), (17, 21), (21, 22), (23, 24), (31, 26), (37, 27), (42, 26)], split=[(14, 14), (20, 15), (30, 15), (42, 13)], foot=42, seed=2,
             cracks=[[(15, 13), (21, 13), (25, 10), (35, 10)], [(21, 22), (30, 21), (36, 23)]]),
        dict(left=[(14, 59), (15, 57), (18, 55), (40, 53)], right=[(14, 63), (15, 66), (40, 70)], split=[(14, 62), (25, 61), (40, 59)], foot=39, seed=3, cracks=[[(16, 63), (24, 60)]], back=0.6),
        dict(left=[(4, 51), (5, 49), (8, 48), (9, 45), (10, 44), (14, 43), (22, 43), (30, 44), (41, 46)], right=[(4, 56), (5, 57), (9, 59), (20, 60), (30, 62), (41, 62)], split=[(4, 55), (12, 54), (26, 53), (41, 54)], foot=41, seed=4,
             cracks=[[(8, 48), (14, 49), (20, 49), (27, 47), (31, 47)], [(20, 49), (24, 54), (25, 59)]]),
        dict(left=[(26, 60), (27, 58), (29, 56), (33, 54), (44, 53)], right=[(26, 63), (27, 66), (29, 70), (44, 70)], split=[(26, 62), (34, 61), (44, 60)], foot=44, seed=6, cracks=[[(31, 63), (36, 58), (40, 57)]]),
    ],
    rock=dict(left=[(55, 49), (56, 48), (58, 47), (63, 46)], right=[(55, 60), (56, 63), (58, 66), (63, 68)], split=[(55, 54), (63, 51)], foot=64, seed=8, cracks=[[(56, 57), (62, 55)]], back=2.2),
    swimmer=(45, 57), gull=44, hide=41, show=29),
}
PLAN[False] = dict(PLAN[True],
    sky=[(0, 1.5), (12, 2.25), (24, 3.5), (34, 6.0)], clouds=[(1, 18, 12, 6), (2, 24, 16, 7), (27, 22, 10, 7), (28, 27, 13, 7.5)],
    shore=35, canoe=43, bow=28, reach=(18, 50), water=([35, 38, 44, 50, 56, 63], [8.4, 7.8, 6.6, 5.0, 3.6, 2.6]),
    pines=[(21, 35, 7, 1, 0.5), (25, 35, 5, 2, 0.3), (28, 35, 7, 3, 0.5), (33, 35, 5, 5, 0.3), (36, 35, 6, 4, 0.5), (40, 35, 5, 7, 0.3), (44, 35, 7, 6, 0.5), (3, 15, 12, 9, 0)],
    stones=[
        dict(left=[(11, -2), (12, -5), (50, -5)], right=[(11, 5), (12, 8), (14, 10.4), (18, 12.6), (26, 14.4), (46, 16)], split=[(11, 3), (24, 4), (44, 1)], foot=44, seed=1, cracks=[[(14, 10), (20, 7), (27, 4), (34, 0)]], back=0.5),
        dict(left=[(24, 8), (25, 6), (27, 4), (32, 2), (46, 3)], right=[(24, 14), (25, 16), (27, 17), (31, 18), (33, 20), (40, 23), (46, 23)], split=[(24, 11), (34, 12), (46, 10)], foot=46, seed=2, cracks=[[(26, 6), (32, 7), (37, 5), (45, 6)], [(30, 17), (35, 16), (43, 18)]]),
        dict(left=[(5, 58), (6, 56), (9, 55), (10, 52), (11, 50.6), (16, 49), (24, 48), (36, 49), (45, 50)], right=[(5, 64), (9, 66), (45, 70)], split=[(5, 62), (20, 60), (45, 58)], foot=45, seed=4, cracks=[[(9, 55), (16, 56), (23, 55), (31, 52), (36, 52)], [(23, 55), (27, 60), (28, 63)]]),
        dict(left=[(31, 61), (32, 59), (34, 57), (40, 55), (48, 54)], right=[(31, 64), (32, 67), (48, 70)], split=[(31, 62), (48, 61)], foot=48, seed=6, cracks=[[(36, 63), (41, 58), (45, 57)]]),
    ],
    rock=dict(left=[(57, 49), (58, 48), (63, 46)], right=[(57, 61), (58, 64), (63, 68)], split=[(57, 54), (63, 52)], foot=64, seed=8, cracks=[], back=2.2), swimmer=(45, 59), gull=46, hide=45, show=26)


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = picture(art, p)
    uncross(T)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    skies = {'lake sky': [(y, pk.shade('sd_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
