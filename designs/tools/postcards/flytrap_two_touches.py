"""flytrap-two-touches: in a wet pine savanna near Wilmington a small spider brushes one hair in an open Venus flytrap and tiptoes out, and the trap next door shuts on a pine needle; Two Touches, for the North Carolina series, 5 April 2028, on a 64x64 LED panel.

The picture. Wet moss under pines, seen from above at three quarters, as one looks down at a plant. One big flytrap lies open like a book: two round lobes on a slanting hinge, both insides showing, the near one foreshortened to about half the far one. Inside they are light yellow green, with fine brick-red veins that fan out from the hinge, no two neighbours of one length, and a thin wash of russet between them close to the hinge; a comb of lashes with light tips bends outward round both rims, and three small hairs, a step darker than the lobe, stand in a triangle on each. A flat winged leaf carries it, from a rosette with a young trap still shut. A smaller trap at the right is turned the other way. A small round spider with dark legs, a brown back and one dark eye walks through.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The spider walks in over the near lobe, crosses the hinge, and one front leg brushes one hair of the far lobe, which turns dark, bends and springs back. Nothing happens. It stops with the leg in the air for a second, tips back and puts the leg to its face, then stands up on long legs, a pair reaching forward and a pair back, and tiptoes, one pair in the air at a time, back over the hinge and out at the right. A breath of wind brings a small bundle of pine needles down into the trap next door. It touches one hair, rolls, touches a second, and the trap folds shut in two steps, its two combs crossing, the needles sticking out between the lashes. The spider drops flat.

How the loop closes. The trap has caught nothing it can eat and opens again, a longer breath of wind bends the grass and carries the needles off to the right, and the spider goes home the long way round, on the moss in front of the big trap, to the leaf where it began. There it has forgotten, as the trap has. Shortened: opening again takes a real trap the better part of a day or two, here a little over a second.

The face. The pines in shade carry the light text pair, and the low light is a band between the trunks from row 32 to the moss at row 42. Lashes, grass and needles stay below the date or beside column 54, and nothing moves at columns 10 to 54 above row 28. The art version has the same traps and spider five rows higher, a warmer band of light, the trunks to the top, and more wet moss in front.

Facts, each from a page that was read. The Society of Plant Signaling and Behavior: the trap closes on two signals within about 20 seconds and then forgets the first. Frontiers in Plant Science (2022, on the traps' shapes and the cost of a failed hunt): full-grown traps of ordinary size are under 3 cm long, large ones up to about 4.3 cm; they snap shut in 100 to 300 milliseconds; three to five hairs a lobe; an empty trap opens again within 16 to 44 hours. NC State Extension: the leaves are 2 to 5 inches long in a rosette of up to 8; longleaf needles are 8 to 18 inches long, most fall in September and October and some all year. U.S. Fish and Wildlife Service: wet longleaf pine savannas of the Coastal Plain; the white flowers come in May and June. Coastal Carolina University: spiders and ants are most of what the traps catch.

Sizes. A lobe of the big trap is 27 px wide for some 25 mm, so 1.1 px to the millimetre; the small one 15 px, 14 mm. The spider's body is 6 px long, 5 to 6 mm, and it is 10 to 15 px over the legs, 9 to 14 mm, and 19 px on tiptoe. The hairs are 2 px high, larger than life, or nobody would see them. The needles are 13 px, 12 mm: only the broken end of a longleaf bundle, which whole would cross the panel many times.

Where it departs from them. The snap is drawn in two steps, a quarter shut for a fifth of a second and then shut, so it is about as quick as life. The trap stands up on its leaf as it shuts, to show the clam from the side. The insides are a green plant's, with the red only in the veins, not the full deep red of many plants, so that the dark spider stands out. Against the band of light the lashes of the small trap are dark, or they would vanish. No flower stalks: early April is too early for them. The spider is no particular species.

Drawn with `Trap`, two lobes on a hinge turned in space, so that one shape opens, shuts and carries its hairs; `lobes` tells for each pixel which lobe it shows and whether its inside.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flytrap-two-touches'
FRAMES, SPEED = 48, 200
META = {"title": "Two Touches", "category": "nature",
        "description": "Low in the wet pine savanna near Wilmington, North Carolina, a small round spider walks across an open Venus flytrap and brushes one hair. Nothing happens. It stops, thinks, and tiptoes out. Next door a pine needle drifts down, touches one hair, rolls, touches a second, and the trap shuts. The spider goes home the long way round. "
                       "#northcarolina #venusflytrap #spider #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_savannalow': pk.make_ramp(['#48645E', '#84966C', '#C2BC74', '#EAD88C', '#FBEEB8', '#FFFCE6']),
    'nc_pineshade': pk.make_ramp(['#0E2024', '#1C3C36', '#345E48', '#668656', '#AEB472', '#EEE8B8']),
    'nc_wetgrass': pk.make_ramp(['#1E3A28', '#3E6A2C', '#74983A', '#AEC258', '#E0E496', '#FCFCDE']),
    'nc_traplobe': pk.make_ramp(['#1A4226', '#3A7A2E', '#76AE3A', '#B2D45C', '#E2F09E', '#FBFEE4']),
    'nc_trapvein': pk.make_ramp(['#5A1E1C', '#96321F', '#BE5A2A', '#D8923C', '#DDBC52', '#DDE07E']),
    'nc_horsebay': pk.make_ramp(['#1C1218', '#44241E', '#7A4028', '#B06A3C', '#DEA06A', '#FBE2BA']),
    'nc_brownsugar': pk.make_ramp(['#42201A', '#80421C', '#C07A24', '#EEB040', '#FFDC84', '#FFF8D4']),
    'nc_turtleskin': pk.make_ramp(['#4A3430', '#846246', '#B8925C', '#DEC088', '#F4E4BE', '#FFFCEE']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('nc_savannalow', 'nc_pineshade',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out



# ---- the plan. Everything stands in the rows of the face; on the art version it stands UP rows higher, over more wet ground
UP = {False: 0, True: 5}
# the two traps: column and row of the hinge's middle, half a lobe's width, how far it reaches, how the hinge turns on the ground, how high we look from (degrees)
BIG, SMALL = (20, 46, 13.5, 15, 30, 60), (54, 47, 7.4, 10, -32, 60)
OPEN, CLOSED = 60, 5                                                          # half the angle between the lobes, in degrees
NECK = np.arcsin(.8)                                                          # a lobe is a round that the hinge cuts off below its middle
SS = 4                                                                        # parts of a pixel in each direction when a trap is measured


class Trap:
    """Two round lobes on one hinge that lies slanting on the ground, seen from above at three quarters: places on it, whatever its opening."""

    def __init__(self, x, y, half, reach, turn, high):
        self.x, self.y, self.half, self.reach = x, y, half, reach
        self.c, self.s, self.e = np.cos(np.radians(turn)), np.sin(np.radians(turn)), np.radians(high)

    def at(self, s, t, lobe, opened):
        """Column, row and nearness of a place: s along the lobe (-1..1), t from the hinge (0) to the rim (1), lobe -1 the far one, 1 the near one, opened: half the angle between them in degrees."""
        s, t = np.asarray(s, float), np.asarray(t, float)
        a, f = s * (np.pi / 2 + NECK), np.radians(opened)
        along = self.half * (s * .6 * (1 - t) + np.sin(a) * t)
        out = self.reach * t * (np.cos(a) + .8) / 1.8
        belly = .16 * self.reach * np.sin(np.pi * np.minimum(t, 1)) * np.cos(s * 1.5) * np.interp(opened, (10, 50), (1, 0))
        up, away = out * np.cos(f), -lobe * (out * np.sin(f) + belly)
        back = along * self.s + away * self.c
        return self.x + along * self.c - away * self.s, self.y - back * np.sin(self.e) - up * np.cos(self.e), up * np.sin(self.e) - back * np.cos(self.e)


def lobes(trap, opened):
    """Which lobe each pixel shows (0 none, -1 far, 1 near), whether its inside, and where on it (s, t)."""
    n = N * SS
    near = np.full((n, n), -1e9)
    who, ins, S, W = np.zeros((n, n), int), np.zeros((n, n), bool), np.zeros((n, n)), np.zeros((n, n))
    s, t = np.meshgrid(np.linspace(-1, 1, 500), np.linspace(0, 1, 240))
    for lobe in (-1, 1):
        x, y, z = trap.at(s, t, lobe, opened)
        (xt, xs), (yt, ys) = np.gradient(x), np.gradient(y)
        inner = (xs * yt - ys * xt) * lobe > 0                                # which side of the lobe we see
        i, j = np.floor((x + .5) * SS).astype(int), np.floor((y + .5) * SS).astype(int)
        ok = (i >= 0) & (i < n) & (j >= 0) & (j < n)
        o = np.argsort(z[ok], kind='stable')
        i, j, z, q, a, b = (v[ok][o] for v in (i, j, z, inner, s, t))
        layer = np.full((n, n), -1e9)
        layer[j, i] = z
        L, A, B = np.zeros((n, n), bool), np.zeros((n, n)), np.zeros((n, n))
        L[j, i], A[j, i], B[j, i] = q, a, b
        on = layer > near
        near[on], who[on], ins[on], S[on], W[on] = layer[on], lobe, L[on], A[on], B[on]
    part = lambda v: v.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N, N, -1)
    who, ins, S, W = part(who), part(ins), part(S), part(W)
    far, close = (who == -1).sum(2), (who == 1).sum(2)
    out = np.where(far + close < SS * SS * .45, 0, np.where(close >= far, 1, -1))
    mine = who == out[..., None]
    k = np.maximum(mine.sum(2), 1)
    return out, (ins & mine).sum(2) * 2 > k, (S * mine).sum(2) / k, (W * mine).sum(2) / k


# trigger hairs: lobe and place, three in a triangle
HAIRS = {BIG: ((-1, -.40, .46), (-1, .36, .46), (-1, -.04, .68), (1, -.40, .46), (1, .36, .46), (1, 0, .70)), SMALL: ((-1, -.45, .44), (-1, .45, .44), (-1, 0, .72))}
# veins: where along the hinge they start, how far toward the rim they run; no two neighbours alike
VEINS = {BIG: ((-.92, .50), (-.70, .66), (-.50, .54), (-.32, .74), (-.14, .60), (.04, .78), (.22, .56), (.40, .70), (.60, .52), (.82, .62)), SMALL: ((-.84, .56), (-.46, .70), (-.08, .56), (.30, .74), (.72, .60))}
LONG = {(BIG, -1): (5.2, 6, 4.8, 5.6, 4.4), (BIG, 1): (3.6, 4.2, 3.2, 4), (SMALL, -1): (3.6, 4.4, 3.2), (SMALL, 1): (2.6, 3.2, 2.4)}     # lashes: how many pixels, one after the other


def line(a, b):
    """The pixels of a line one pixel wide."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def lashes(T, trap, plan, lobe, opened):
    """The comb of one rim: a lash every second or third pixel, bent outward, up behind and down before, none touching the next; shut, the two combs stand up and cross."""
    shut = opened < 30
    U = np.linspace(*{(BIG, 1): (-.80, .58), (SMALL, 1): (-.56, .70), (SMALL, -1): (-.62, .80)}.get((plan, lobe), (-.80, .80)), 200)
    X, Y, _ = trap.at(U, .98, lobe, opened)
    way = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(Y)))])
    space, taken, n = 2.6 if shut else 2.4, set(), 0
    for u in np.interp(np.arange(space * (.4 if lobe < 0 else .9), way[-1], space), way, U):
        long = LONG[plan, lobe][n % len(LONG[plan, lobe])] * np.interp(abs(u), (.5, .8), (1, .55))
        a, b = (np.array(trap.at(u, v, lobe, opened)[:2]) for v in (.98, 1.12))
        d = (b - a) / np.hypot(*(b - a))
        curl = np.array([.55 * np.sign(u) * abs(u) ** .5, .25 * (lobe > 0)])
        if shut:
            d, curl, long = np.array([.42 * lobe, -.9]), np.array([.12 * lobe, 0]), max(long, 3.4) + .6
        P = [a + d * k + curl * long * (k / long) ** 2 * .6 for k in np.linspace(.8, long, 5)]
        L = [q for i in range(4) for q in line(P[i], P[i + 1])]
        L = [q for q in dict.fromkeys(L) if 0 <= min(q) and max(q) < N]
        if not L or any((x + i, y + j) in taken for x, y in L for i in (-1, 0, 1) for j in (-1, 0, 1)):
            continue
        taken.update(L)
        n += 1
        lit = sum(T.name[y, x] == T.index('nc_savannalow') for x, y in L) * 2 > len(L)          # light before the dark pines, dark before the low light
        for k, q in enumerate(L):
            T.dot(*q, 'nc_traplobe', (1.8 if lobe > 0 or not shut else 3.2) if lit else (4.2 if shut and lobe < 0 else 5.4) + 2.8 * k / len(L))


def draw_trap(T, plan, art, shut=0.0, bent=None, held=None):
    """One trap, shut 0 (open) to 1; bent: {number of the hair: how many columns its tip leans}; held: draws what lies between the lobes. It stands up as it shuts."""
    x, y, half, reach, turn, high = plan
    opened = OPEN + (CLOSED - OPEN) * shut
    trap = Trap(x, y - UP[art], half, reach, turn, high - 38 * shut)
    who, ins, s, t = lobes(trap, opened)
    if shut < .5:                                                             # its shade on the moss
        T.put((who == 0) & np.roll(np.roll(who != 0, 2, 0), 1, 1) & (YY > trap.y), 'nc_wetgrass', 1.6)
    lashes(T, trap, plan, -1, opened)

    def paint(on):
        T.put(on & ins, 'nc_traplobe', whole(np.interp(t, (0, .4, .7, .9, 1), (5.6, 6.0, 6.6, 7.0, 6.2)), 2))
        wash = np.interp(t, (0, .2, .45), (5.0, 6.0, 8.0))
        T.put(on & ins & (t < .42 - .10 * np.abs(s)), 'nc_trapvein', whole(wash, 2))
        T.put(on & ~ins, 'nc_traplobe', whole(np.interp(t, (0, .3, .8, 1), (1.2, 2.6, 3.4, 6.0)), 2))
        for lobe in (-1, 1):
            for u, end in VEINS[plan][lobe > 0::1 + (lobe > 0)]:
                L = line(trap.at(u, .04, lobe, opened)[:2], trap.at(u, end - .06 * (lobe > 0), lobe, opened)[:2])
                for k, q in enumerate(L):
                    if 0 <= min(q) and max(q) < N and on[q[1], q[0]] and ins[q[1], q[0]] and who[q[1], q[0]] == lobe:
                        T.dot(*q, 'nc_trapvein', 2.6 + 1.4 * k / len(L))
    paint(who != 0)
    for q in line(trap.at(-1, 0, 1, opened)[:2], trap.at(1, 0, 1, opened)[:2]):
        if ins[q[1], min(q[0], N - 1)]:
            T.dot(*q, 'nc_traplobe', 4.4)
    for i, (lobe, u, v) in enumerate(HAIRS[plan]):
        a, b, _ = trap.at(u, v, lobe, opened)
        a, b = int(np.floor(a + .5)), int(np.floor(b + .5))
        if 0 <= a < N and 0 <= b < N and ins[b, a] and who[b, a] == lobe:
            d = (bent or {}).get(i, 0)
            if abs(d) > 1:                                                    # touched: dark and bent
                for q in ((a, b), (a + d // 2, b - 1), (a + d, b - 1)):
                    T.dot(*q, 'nc_horsebay', .4)
            else:                                                             # upright, hardly seen: a step darker than the lobe
                for q in ((a, b), (a + d, b - 1)):
                    T.step[q[1], q[0]] -= 1.0
    if held:
        held()
        if shut:
            paint(who > 0)
    lashes(T, trap, plan, 1, opened)
    return trap


# ---- the ground
def wind(p):
    """How far the breeze leans the grass, in pixels at a blade's tip: a breath that brings the needle, a longer one that takes it."""
    return float(np.interp(p, (0, 12, 14, 17, 20, 25, 27, 29, 31), (0, 0, 1.4, 1.2, 0, 0, 2.2, 2.4, .6)))


SUN = 43                                                                      # the column behind which the low sun stands
# grass behind the traps: column of the foot, height, how far the tip hangs over
BLADES = ((41, 15, -2), (41, 10, 3))


def backdrop(T, art):
    r = YY + UP[art]
    T.put(YY >= 0, 'nc_pineshade', whole(np.interp(YY, (0, 12, 25, 31, 37), (.6, 1.2, 2.0, 2.8, 3.8)), 4))
    low = (30.5 if art else 32.5) + 3 * vn(XX, 0 * XX, 3.2, 4)                # where the needles of the far pines end and the low light begins
    T.put(r >= low - 5, 'nc_pineshade', whole(np.interp(low - r, (0, 5), (6.4, 3.2)), 4))
    T.put(r >= low, 'nc_savannalow', whole(np.interp(r - low, (0, 3, 8), (2.4, 3.8, 6.4 if art else 4.8)) - np.abs(XX - SUN) / 30, 2))
    for x, w, tone in ((3, 2, 3.0), (10, 1, 4.0), (19, 3, 3.6), (28, 1, 4.4), (36, 2, 4.2), (43, 1, 4.8), (49, 2, 4.2), (59, 3, 3.2)):       # trunks
        T.put((XX >= x) & (XX < x + w) & (r >= 28 - 28 * art) & (r < 44), 'nc_pineshade', np.where(r < low, np.interp(YY, (0, 12, 25), (1.4, 2.0, 2.6)), tone))
    turf = r >= 42.5 - 2.4 * vn(XX, 0 * XX, 2.2, 9)
    T.put(turf, 'nc_wetgrass', whole(np.interp(np.abs(XX - SUN), (0, 14, 40), (4.6, 3.8, 2.8)), 2))
    n = vn(XX, r * 1.8, 3.4, 12)
    T.put(r >= 45, 'nc_wetgrass', whole(np.interp(r, (45, 54, 60, 70), (3.8, 3.2, 3.4, 2.0)) + 1.2 * (n - .5), 2))
    for q in line((44, 62 - UP[art]), (52, 61 - UP[art])):                    # a needle that fell before
        T.dot(*q, 'nc_brownsugar', 2.0)


def grass(T, p, art):
    for i, (x, tall, hang) in enumerate(BLADES):
        a = (x, 50 - UP[art])
        push = wind(p) * tall / 16
        L = [(x + (hang + push) * k * k, a[1] - tall * k * (1 - .12 * k * k)) for k in np.linspace(0, 1, 7)]
        for (u, v) in zip(L, L[1:]):
            for q in line(u, v):
                T.dot(*q, 'nc_wetgrass', 2.0 + 3.6 * (a[1] - q[1]) / tall + (i % 3 == 0) * .8)
        if i == 0 and (p + 7 * i) % 32 < 12:                              # a drop at the tip takes the light
            T.dot(*L[-1], 'nc_savannalow', 9)


def leaf(T, pts, wide, art):
    """A leaf's winged stalk: broad, flat, with a midrib, along a bent line."""
    for i in range(len(pts) - 1):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        L = max(np.hypot(bx - ax, by - ay), 1e-9)
        t = np.clip(((XX - ax) * (bx - ax) + (YY + UP[art] - ay) * (by - ay)) / L ** 2, 0, 1)
        ox, oy = XX - ax - t * (bx - ax), YY + UP[art] - ay - t * (by - ay)
        d, w = np.hypot(ox * .9, oy * 1.1), wide[i] + (wide[i + 1] - wide[i]) * t
        T.put(d <= w, 'nc_traplobe', np.where(ox + oy < -.4, 3.4, 2.4))
        T.put(d <= .5, 'nc_traplobe', 1.4)


def bud(T, x, y, way, art):
    """A young trap, still shut: a small green clam with a few short lashes, quieter than the two that act."""
    y -= UP[art]
    d = np.hypot((XX - x) / 3.4, (YY - y - way * (XX - x) * .3) / 2.1)
    for k, dx in enumerate((-3, -1, 1, 3)):                                   # its lashes cross, two and two
        for q in line((x + dx, y - 1.6 + way * dx * .3), (x + dx + 1.4 * (-1) ** k, y - 4 + way * dx * .3)):
            T.dot(*q, 'nc_traplobe', 4.0)
    T.put(d <= 1, 'nc_traplobe', np.where(YY < y, 3.8, 2.6))


def plants(T, art):
    """The two rosettes the traps grow from: flat winged leaves from one middle each, some with a young trap."""
    leaf(T, ((6, 64), (13, 61), (21, 61)), (1.6, 2.2, .8), art)
    bud(T, 24, 60, -1, art)
    leaf(T, ((6, 64), (3, 60), (-1, 57)), (1.6, 2.2, 1.6), art)
    leaf(T, ((6, 64), (8, 57), (13, 50)), (1.4, 2.8, .9), art)
    leaf(T, ((62, 64), (56, 61), (50, 62)), (1.6, 2.0, .7), art)
    leaf(T, ((62, 64), (62, 56), (56, 47)), (1.4, 2.4, 1.2), art)


# ---- the spider: b its round back, p the light on it, h head, legs dark, one eye
BODY = ['.bpb..', 'bppbhh', 'bbbbhe', '.dd.hh']
TIPPED = ['....hh', '.bpbhe', 'bppbhh', 'bbbb..', '.dd...']                         # rearing up: the head a row higher, the back a row lower
INK = dict(p=('nc_turtleskin', 6.4), b=('nc_turtleskin', 2.4), d=('nc_horsebay', 1.6), h=('nc_horsebay', 3.4), e=('nc_hair', 0))
HIPS = (-2, 0, 2, 3)


def spider(T, x, y, way, how, step):
    """The spider with its feet round (x, y), looking to way (1 right, -1 left); how: walk, stand, touch (one leg out), hold (it stays in the air), think (rearing, one front leg to the face, the other lifted), tiptoe, flat; step 0 or 1: which legs are in the air."""
    x, y = int(round(x)), int(round(y))
    base = y - {'tiptoe': 5, 'flat': 1}.get(how, 2)                           # last row of the body
    P = lambda i, j, ramp, s: T.dot(x + (i if way > 0 else -i), j, ramp, s)
    for far in (True, False):
        for i, hip in enumerate(HIPS):
            lifted = how in ('walk', 'tiptoe') and (i + far + step) % 2
            root, front = (hip, base - 3 if far else base), i == 3 and not far
            if how == 'tiptoe':                                               # long legs, a pair before and a pair behind, one pair in the air; the far ones shorter, in the gaps
                air = 3 * (not far and (i > 1) == (step == 0))
                if far:
                    f = (-6, -2, 3, 7)[i]
                    L = [((-3, -1, 2, 4)[i], base - (i in (0, 3))), (f, base + (i in (1, 2))), (f, base + 3)]
                else:
                    f = (-8, -4, 5, 9)[i]
                    L = [((-3, -2, 3, 4)[i], base - (i in (0, 3))), ((-6, -4, 5, 7)[i], base + (-2, 1, 1, -2)[i]), (f + (0 if i in (1, 2) else 0), base + (0, 1, 1, 0)[i]), (f + (air > 0) * (-1, 0, 0, 1)[i], y - air)]
            elif how == 'flat':
                f = (-6, -3, 4, 7)[i]
                L = [root, (f, y - 3 - (i in (1, 2)) if far else y + (i in (1, 2)))]
            elif how == 'touch' and front:
                L = [root, (4, y - 3), (6, y - 5)]
            elif how == 'touch' and i == 3:
                L = [root, (4, base - 4), (5, base - 6)]
            elif how == 'hold' and front:
                L = [root, (5, y - 3), (7, y - 3)]
            elif how == 'think' and i == 3:
                L = [(4, base - 4), (6, base - 6), (8, base - 6)] if far else [(2, base + 1), (6, base + 1), (7, base), (6, base - 1), (4, base - 1)]
            else:
                f = (-4, -1, 2, 5)[i] + lifted
                foot = (f, y - 6 - lifted if far else y + 1 - lifted)
                L = [root, (f - np.sign(f - 1) * .5, foot[1] + (1 if far else -2)), foot]
            for a, b in zip(L, L[1:]):
                for q in line(a, b):
                    P(*q, 'nc_horsebay', (2.4 if how == 'tiptoe' else 1.8) if far else .6)
    rows = TIPPED if how == 'think' else BODY
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in INK:
                P(i - 2, base - 3 + j, *INK[ch])


# ---- the pine needles: a bundle of three, straight, out of one short dark sheath
def needle(T, x, y, angle, art):
    """The bundle with its sheath's foot at (x, y), leaning `angle` degrees from the level."""
    a, y = np.radians(angle), y - UP[art]
    u, v = np.cos(a), -np.sin(a)
    for side, long, tone in ((1, 12, 3.2), (-1, 13, 5.0)):                    # they spread by two pixels at the end
        for q in line((x + 2 * u, y + 2 * v), (x + long * u - side * v, y + long * v + side * u)):
            T.dot(*q, 'nc_brownsugar', tone)
    for q in line((x, y), (x + 2 * u, y + 2 * v)):
        T.dot(*q, 'nc_brownsugar', .6)


# ---- what happens, pose by pose. Where the spider is, how it stands, which way it looks
SPIDER = {0: (5, 59, 'walk', 1), 1: (8, 56, 'walk', 1), 2: (11, 54, 'walk', 1), 3: (13, 51, 'walk', 1), 4: (14, 48, 'walk', 1), 5: (15, 45, 'walk', 1), 6: (16, 43, 'touch', 1), 7: (16, 43, 'hold', 1),
          8: (16, 43, 'hold', 1), 9: (16, 43, 'hold', 1), 10: (16, 43, 'think', 1), 11: (16, 43, 'think', 1), 12: (17, 44, 'tiptoe', 1), 13: (20, 45, 'tiptoe', 1), 14: (24, 47, 'tiptoe', 1), 15: (28, 49, 'tiptoe', 1),
          16: (32, 51, 'tiptoe', 1), 17: (37, 55, 'tiptoe', 1), 18: (40, 58, 'walk', 1), 19: (40, 58, 'stand', 1), 20: (40, 58, 'stand', 1), 21: (40, 58, 'stand', 1), 22: (39, 59, 'flat', 1), 23: (39, 59, 'flat', 1),
          24: (39, 59, 'flat', 1), 25: (38, 59, 'stand', -1), 26: (33, 60, 'walk', -1), 27: (28, 61, 'walk', -1), 28: (22, 61, 'walk', -1), 29: (17, 61, 'walk', -1), 30: (11, 61, 'walk', -1), 31: (6, 60, 'walk', -1)}
BEND = {6: 2, 7: -1}                                                          # the hair the spider brushes, pose by pose
NEEDLE = {14: (56, 8, 78), 15: (58, 17, 70), 16: (56, 25, 80), 17: (57, 33, 70), 18: (56, 38, 62), 19: (57, 42, 68), 20: (54, 43, 46), 21: (52, 43, 34), 22: (51, 43, 42), 23: (52, 42, 50), 24: (52, 42, 50),
          25: (52, 42, 50), 26: (52, 42, 48), 27: (52, 41, 42), 28: (52, 38, 30), 29: (60, 34, 16)}
SHUT = {22: .25, 23: 1, 24: 1, 25: 1, 26: .8, 27: .55, 28: .3, 29: .1}         # how far the trap next door is closed


_STILL = {}


def scene(p, art):
    p %= BEATS
    if art not in _STILL:
        _STILL[art] = Tones()
        backdrop(_STILL[art], art)
    T = _STILL[art].copy()
    grass(T, p, art)
    plants(T, art)
    held = (lambda: needle(T, *NEEDLE[p], art)) if p in NEEDLE else None
    draw_trap(T, SMALL, art, SHUT.get(p, 0), {19: {2: -2}, 20: {2: -1}, 21: {0: -2}}.get(p), held)
    draw_trap(T, BIG, art, bent={1: BEND.get(p, 0)})
    x, y, how, way = SPIDER[p]
    spider(T, x, y - UP[art], way, how, p % 2)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flytrap')


if __name__ == '__main__':
    skies = {'pines before the sun': [(y, pk.shade('nc_pineshade', s)) for y, s in ((0, .6), (12, 1.2), (25, 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
