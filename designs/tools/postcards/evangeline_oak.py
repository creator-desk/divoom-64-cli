"""evangeline-oak: Evangeline Oak, a design of the Louisiana series.

The picture. Early morning on a narrow, slow bayou in Acadiana. One vast, ancient live oak stands on the near bank at
the left: its massive furrowed trunk flares into the grass at its foot, leans out over the water, and spreads its
dark green crown wide across the upper picture. Its great limbs run out almost level over the bayou, long and
twisting, sagging low and rising again, clothed in clumps of small leaves lit gold-green on top and hung with
grey-green Spanish moss. The sky is a soft pale gold, brightest low at the right where the sun is coming up behind the
mist. Across the bayou the far bank is a line of smaller rounded trees in the haze, with the roofs of a few houses
of a small town among them, and mist lies low along the water. The bayou is glassy, a slow brown-green that holds
the gold sky, the far bank and the oak's dark limbs. On the near bank the grass runs down to the water with a few
purple irises, a low wooden boardwalk edge lies across the foot of the picture, and a white egret stands in the
shallows. No sign, plaque, statue, cross or lettering.

Something alive. A pirogue, a slim flat-bottomed wooden canoe, slides slowly under the oak's limbs from the right
with one small paddler in a cap and a blue shirt, the paddle dipping on one side and then the other, a soft V of
wake spreading and fading behind it; it passes behind the great trunk and is gone. The egret lifts its head as the
pirogue passes, watches it and lowers its head again. A breath of air sways the moss and lets it settle, and the
mist drifts slowly along the water.

The story, once a loop (48 frames at 200 ms), in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the bayou quiet, the pirogue just under the limbs' tips at the
right. It glides 3 px a pose, passes over the egret's shallows (the egret lifts its head at pose 4, watches, and
lowers it at pose 14), goes behind the trunk by pose 18; a quiet stretch follows while the moss settles and the mist
drifts; at pose 27 its bow comes in from the right edge again, arriving where it was at frame 0 at the join.

How it is drawn. Each pose is painted back to front: the sky and its glow, the far bank and its roofs in the haze,
the mist, then the oak (trunk, limbs, leaf clumps, moss) on a layer of its own. The water is the scene above the far
bank's waterline mirrored and mixed toward a brown-green water ramp that deepens toward the viewer, its rows
swayed in pairs by whole pixels while the wake stirs it. The pirogue, its paddler and the egret are hand-drawn
sprites laid at whole pixels, each with a waterline cut and a short dark reflection; the trunk and the moss are
drawn over the pirogue, so it slips behind them.

The face. The clock and the date, in the series' ink navy and deep plum, sit on the still pale gold sky between the
crown's fringe at the top, the crown's mass at the left and the great low limb below. Between x 10 and 54 nothing
changes above row 28: the limb, its leaves and the far bank's crowns there are still, and the mist, the moss's sway,
the pirogue and the egret all lie below. The art version spreads the crown across the upper picture from the left,
with the great limbs showing between its clumps.

Ramps: the series' la_ ramps (from french_quarter_rain.py), the live-oak ramps la_oaks_ (from
st_charles_streetcar.py), and this design's la_evangeline_ ramps.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'evangeline-oak'
FRAMES, SPEED = 48, 200
META = {"title": "Evangeline Oak", "category": "nature",
        "description": "A vast live oak hung with Spanish moss spreads its limbs over a misty bayou at sunrise, a "
                       "small pirogue sliding beneath and an egret in the shallows. #louisiana #bayou #pixelart"}
# the series' ink navy clock and deep plum date, on the pale morning sky
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared, from french_quarter_rain.py)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
})

# ---- the live oak's ramps (shared, from st_charles_streetcar.py)

pk.register_ramps({
    'la_oaks_leaf': pk.make_ramp(['#0A1418', '#12241F', '#1D3626', '#30502C', '#557034', '#94A048', '#DCD07C']),
    'la_oaks_bark': pk.make_ramp(['#110B15', '#221822', '#3A2A2E', '#58443E', '#84684E', '#BC9C70']),
    'la_oaks_moss': pk.make_ramp(['#28322E', '#4A564E', '#76807A', '#A2AA98', '#CACCB4', '#F0ECD4']),
    'la_oaks_grass': pk.make_ramp(['#10201A', '#1A3822', '#2C5229', '#48702F', '#78943A', '#B6BA5A', '#ECE096']),
})

# ---- this design's

pk.register_ramps({
    # the bayou: slow brown-green water, deep under the bank to pale gold where it holds the sky
    'la_evangeline_water': pk.make_ramp(['#121A1A', '#1E2C28', '#34443A', '#56664C', '#8A9064', '#C4BC88',
                                         '#F0E6C0']),
    # morning mist: lilac-grey in its shade, cream where the low sun is in it
    'la_evangeline_mist': pk.make_ramp(['#8C8AA0', '#B8B2BC', '#E0D6CC', '#F8ECD8', '#FFF8EC']),
    # the egret: white, blue-grey in its shade
    'la_evangeline_egret': pk.make_ramp(['#3C4658', '#6E7C92', '#A4B0C0', '#D8DEE2', '#F6F6EE', '#FFFFFA']),
    # cypress wood: the pirogue and the boardwalk
    'la_evangeline_wood': pk.make_ramp(['#1C1210', '#3A2418', '#5E3C22', '#8A5E34', '#B88A50', '#E4C080']),
    # the irises' petals
    'la_evangeline_iris': pk.make_ramp(['#1E0C34', '#3E1C64', '#6838A0', '#9666C8', '#C49CE4', '#EEDCF8']),
    # the paddler: a blue shirt, a khaki cap, skin
    'la_evangeline_shirt': pk.make_ramp(['#1A2A3C', '#2E4C66', '#4C7896', '#7CA6BE', '#B4D2DC']),
    'la_evangeline_cap': pk.make_ramp(['#2A2418', '#4C4028', '#76663E', '#A89460', '#D4C48C']),
    'la_evangeline_skin': pk.make_ramp(['#4A2C24', '#7C4C38', '#A87050', '#CC9670', '#ECC4A0']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def zone(x, y, art):
    """True where nothing may change on the face: x 10-54 above row 28."""
    return (not art) and 10 <= x <= 54 and y <= 27


def clock_box(x, y, art):
    """The sky that must stay clear behind the clock and the date on the face, with a pixel's margin."""
    return (not art) and 11 <= x <= 53 and 4 <= y <= 24


class Layer:
    """Colour and coverage, so a thing can be laid over others and mirrored."""

    def __init__(self):
        self.c = np.zeros((N, N, 3))
        self.a = np.zeros((N, N))

    def put(self, x, y, c, a=1.0):
        if not (0 <= x < N and 0 <= y < N) or a <= 0:
            return
        a = min(1.0, a)
        c = c if isinstance(c, np.ndarray) else col(c)
        if self.a[y, x] <= 0:
            self.c[y, x] = c
        else:
            self.c[y, x] = self.c[y, x] + (c - self.c[y, x]) * a
        self.a[y, x] = a + self.a[y, x] * (1 - a)

    def over(self, im):
        im += (self.c - im) * self.a[..., None]

    def copy(self):
        L = Layer()
        L.c, L.a = self.c.copy(), self.a.copy()
        return L


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((c if isinstance(c, np.ndarray) else col(c)) - im[y, x]) * min(1.0, a)


# ---- rows and places

WL = 39               # the far bank's waterline: the first row of water
PWL = 48              # the first row of water under the pirogue's hull
BOAT = 15             # the pirogue's length
EGRET = (40, 58)      # the egret's feet: column, the row they stand on (in the shallows)
GLOW = (61.0, 27.0, 30.0)     # the sun's glow behind the mist: centre and reach


# ---- the sky

def mix_np(a, b, t):
    return a + (b - a) * t


_SKY = {}


def sky(x, y):
    if (x, y) not in _SKY:
        _SKY[(x, y)] = _sky(x, y)
    return _SKY[(x, y)]


def _sky(x, y):
    """The soft gold morning: pale lilac-cream overhead, pale gold low down, warmest low at the right where the sun
    is coming up behind the mist."""
    stops = [(0, ramp('la_sky', 6.9)), (12, mix_np(ramp('la_sky', 7.6), ramp('la_gold', 8.2), 0.4)),
             (24, mix_np(ramp('la_sky', 8.4), ramp('la_gold', 8.4), 0.6)), (WL, ramp('la_gold', 8.9))]
    c = stops[-1][1]
    for (y0, c0), (y1, c1) in zip(stops, stops[1:]):
        if y <= y1:
            c = c0 + (c1 - c0) * max(0.0, (y - y0) / (y1 - y0))
            break
    gx, gy, gr = GLOW
    d = math.hypot(x + 0.5 - gx, (y + 0.5 - gy) * 1.3)
    if d < gr:
        c = c + (ramp('la_gold', 9.5) - c) * 0.75 * (1 - d / gr) ** 1.8
    return c


# ---- the far bank: rounded trees in the haze, a few roofs, the bank's line

def haze(c, y, k):
    return c + (sky(40, y) - c) * k


def far_bank(art):
    L = Layer()
    for x in range(N):
        top = 33.6 + 2.0 * (vnoise(x, 0, 4.0, 3) - 0.5) - 1.6 * max(0.0, math.cos(x / 3.1)) ** 2
        if not art and 10 <= x <= 54:
            top = max(top, 27.6)
        for y in range(int(top), WL):
            clump = vnoise(x * 0.9, y * 1.3, 3.0, 4)
            emb = clump - vnoise(x * 0.9 + 1.2, y * 1.3 + 1.2, 3.0, 4)
            st = 3.2 + 0.8 * clump + 2.2 * max(0.0, emb) + 0.8 * smoothstep((top + 2 - y) / 2)
            a = min(1.0, y + 1 - top)
            k = 0.30 - 0.10 * smoothstep((y - top) / 4)
            L.put(x, y, haze(ramp('la_oaks_leaf', st), y, k), a)
    # a few houses of a small town among the trees, pale in the mist: a low gable roof over a plain wall each
    for (x0, w, top, roof, wall) in ((37, 6, 34, 'la_river', 7.2), (46, 5, 35, 'la_dusk', 7.8), (52, 4, 35, 'la_river', 6.8)):
        for x in range(x0 + 1, x0 + w - 1):
            L.put(x, top, haze(ramp(roof, 3.4), top, 0.42))
        for x in range(x0 - 1, x0 + w + 1):
            L.put(x, top + 1, haze(ramp(roof, 2.8 + 0.8 * (x - x0 > w / 2)), top + 1, 0.42))
        for y in range(top + 2, WL - 1):
            for x in range(x0, x0 + w):
                L.put(x, y, haze(ramp('la_gold', wall - 0.8 * (x - x0 < 1)), y, 0.35))
    # the far bank's 1 px line, lit by the low sun
    for x in range(N):
        L.put(x, WL - 1, haze(ramp('la_oaks_grass', 4.2 + 0.6 * vnoise(x, 2, 3.0, 9)), WL - 1, 0.35))
    return L


# ---- the oak

def bez(pts, t):
    """A point on a cubic curve through four points."""
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = pts
    u = 1 - t
    return (u ** 3 * ax + 3 * u * u * t * bx + 3 * u * t * t * cx + t ** 3 * dx,
            u ** 3 * ay + 3 * u * u * t * by + 3 * u * t * t * cy + t ** 3 * dy)


def limb_width(w0, w1, t, seed):
    return (w0 + (w1 - w0) * t ** 0.7) * (1 + 0.16 * math.sin(t * 13 + seed))


def gap_top(x):
    """The top of the face's opening at column x: under the crown's edge along the top, dipping toward the crown's
    far reach at the right edge."""
    return 3.6 + 8.0 * smoothstep((x - 52) / 11.0) + 1.5 * math.sin(x / 2.2) * smoothstep((x - 52) / 4.0)


def gap(x, y, art):
    """1 where the face's sky shows through the crown, 0 where the crown may be, soft between: an opening round the
    clock's box under the crown's edge, open to the right toward the sun. The art version has none."""
    if art:
        return 0.0
    if clock_box(x, y, art):
        return 1.0
    n = 1.2 * (vnoise(x * 1.1, y * 1.1, 2.4, 59) - 0.5)
    top = gap_top(x) - 2.4 * vnoise(x * 0.8, 0, 2.2, 60) * (1 - smoothstep((x - 50) / 4.0))
    left = 11.0 - 3.0 * smoothstep((y - 21) / 4.0) + n      # the opening widens a little toward the low limb
    if y > 25.5:
        return 0.0
    d = max(top - (y + 0.5), left - (x + 0.5))
    return smoothstep((0.6 - d) / 1.2)


def limb(L, pts, w0, w1, seed, art):
    """A twisting limb along a cubic curve, w0 wide at the trunk tapering to w1: dark furrowed bark, its upper side
    catching the gold light from the right, its underside in shade."""
    n = int(6 * math.hypot(pts[3][0] - pts[0][0], pts[3][1] - pts[0][1])) + 10
    for i in range(n + 1):
        t = i / n
        x, y = bez(pts, t)
        x2, y2 = bez(pts, min(1.0, t + 0.01))
        x1, y1 = bez(pts, max(0.0, t - 0.01))
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        if ny > 0:
            nx, ny = -nx, -ny                           # the normal pointing up
        w = limb_width(w0, w1, t, seed)
        for s in np.linspace(-w / 2, w / 2, max(2, int(w * 3))):
            px, py = x + nx * s, y + ny * s
            u = s / (w / 2) if w > 0 else 0             # -1 underside .. 1 upper side
            ridge = vnoise(t * 30, u * 2, 1.6, seed)
            st = 0.8 + 1.2 * smoothstep((u + 0.3) / 1.1) + 0.9 * (ridge - 0.5)
            if u > 0.5:
                st += 1.5 + 0.5 * t                      # the upper side the low sun catches
            q = (int(math.floor(px)), int(math.floor(py)))
            g = gap(q[0], q[1], art)
            if g < 0.999:
                L.put(q[0], q[1], ramp('la_oaks_bark', st), 1 - g)


def trunk_centre(y):
    """The trunk's middle at row y: upright at its foot, leaning back to the left as it rises into the crown."""
    return 9.5 - 5.0 * smoothstep((40 - y) / 32.0) + 0.8 * math.sin(y / 7.0)


def trunk_half(y):
    """The trunk's half width at row y: vast, swelling where the great limb leaves it, flaring at its foot."""
    flare = smoothstep((y - 50) / 13.0)
    return 6.6 + 4.6 * flare + 1.3 * math.exp(-((y - 30) / 4.0) ** 2) + 0.4 * math.sin(y / 3.1) - \
        1.2 * smoothstep((20 - y) / 14.0)


def trunk(L, art):
    """The massive trunk on the near bank: furrowed in long ridges that follow its lean, its right side lit by the low
    sun, a hollow scar low on its shaded side, flaring into the grass at its foot with great roots."""
    for y in range(0, N):
        hw, c = trunk_half(y), trunk_centre(y)
        for x in range(int(c - hw - 2), int(c + hw + 3)):
            d = (x + 0.5 - c) / hw
            if abs(d) > 1:
                continue
            ridge = vnoise(x * 1.5 - 0.35 * y, y * 0.18, 1.2, 21) * 0.7 + 0.3 * vnoise(x * 0.8, y * 0.6, 2.5, 22)
            lit = smoothstep(d * 1.2 + 0.1)
            st = 0.9 + 2.0 * lit + 2.4 * (ridge - 0.5)
            if d > 0.6:
                st += 1.2 + 1.6 * ridge                  # the rim the low sun catches
            g = gap(x, y, art)
            if g < 0.999:
                L.put(x, y, ramp('la_oaks_bark', st), min(1.0, (1 - abs(d)) * hw * 1.3 + 0.3) * (1 - g))
    # great roots running out into the grass toward the water
    for (x0, y0, x1, y1, w) in ((15, 55, 26, 60, 2.6), (14, 59, 22, 63, 2.2), (2, 58, -3, 63, 2.4)):
        n = 30
        for i in range(n + 1):
            t = i / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 1.0 * math.sin(t * math.pi)
            ww = w * (1 - 0.75 * t)
            for j in np.linspace(-ww, ww, 6):
                st = 1.2 + 1.8 * (j < -ww * 0.3) + 0.5 * vnoise(x, y + j, 2.0, 24)
                L.put(int(x), int(y + j * 0.6), ramp('la_oaks_bark', st), 0.95)


# the limbs: four points of a cubic curve, the width at the trunk and at the tip, a seed. The great low limb runs out
# almost level over the bayou, sagging and rising again and drooping at its tip; a second runs out above it on the art
# version, and two climb into the crown.
LOW = ((12, 30), (26, 37.0), (38, 26.0), (63, 31.0), 6.0, 1.6, 31)
LIMBS = {
    True: [((8, 23), (20, 15), (34, 24), (54, 17), 4.4, 1.4, 33),
           ((6, 16), (10, 8), (20, 8), (30, 2), 4.2, 1.6, 35)],
    False: [],
}


def on_limb(spec, t):
    """The limb's middle and its width at t along it."""
    a, b, c, d, w0, w1, seed = spec
    x, y = bez((a, b, c, d), t)
    return x, y, limb_width(w0, w1, t, seed)


def crown_bottom(x, art=True):
    """The crown's lower edge at column x: down into the trunk at the left, broad and undulating across the bayou,
    lifting toward its far reach at the right."""
    return 16.5 + 2.0 * math.sin(x / 4.6 + 1.0) + 1.6 * math.sin(x / 2.3) - 4.0 * smoothstep((x - 44) / 16.0) + \
        1.5 * smoothstep((10 - x) / 8.0)


def crown_clumps():
    """The crown's billows: (centre x, centre row, half width, half height, seed), top first so the lower ones lie in
    front. Spread wide from the left across the top, overlapping, of unlike sizes."""
    rnd = random.Random(11)
    out = []
    for i in range(40):
        cx = rnd.uniform(-5, 63)
        cy = rnd.uniform(-5, crown_bottom(cx) - 3.5)
        rx = rnd.uniform(4.0, 7.5)
        out.append((cx, cy, rx, rx * rnd.uniform(0.55, 0.75), 100 + i))
    return sorted(out, key=lambda c: c[1])


CROWN = crown_clumps()
# clumps along the great low limb's upper side, toward its tip, in two uneven masses: t along it, half width, half
# height, the lift above the limb, seed
LIMB_CLUMPS = [(0.36, 3.0, 2.2, 0.2, 41), (0.47, 4.4, 2.8, 0.6, 42), (0.56, 3.4, 2.4, -0.4, 43),
               (0.74, 3.8, 2.6, 0.4, 44), (0.85, 4.6, 3.0, 0.2, 45), (0.97, 3.2, 2.8, -1.6, 46)]
# on the art version the upper limb is clothed too
UPPER_CLUMPS = [(0.70, 4.0, 2.6, 0.0, 47), (0.92, 4.4, 2.8, -1.0, 49)]


def clump(L, cx, cy, rx, ry, seed, art, dark=0.0):
    """A rounded clump of small live-oak leaves with a lacy edge: dark within, lit gold-green toward the low sun at
    the upper right."""
    for yy in range(int(cy - ry - 2), int(cy + ry + 3)):
        for xx in range(int(cx - rx - 2), int(cx + rx + 3)):
            g = gap(xx, yy, art)
            if g >= 0.999:
                continue
            ux, uy = (xx + 0.5 - cx) / rx, (yy + 0.5 - cy) / ry
            d = math.hypot(ux, uy) + 0.34 * (vnoise(xx * 1.4, yy * 1.4, 1.5, seed) - 0.5)
            if d >= 1:
                continue
            toward = max(0.0, (0.75 * ux - 0.66 * uy) / (math.hypot(ux, uy) + 1e-6))     # facing the upper right
            rim = smoothstep((d - 0.3) / 0.55) * toward
            leaf = vnoise(xx * 1.3, yy * 1.5, 1.7, seed + 7)
            st = 2.5 + 1.3 * leaf + 4.2 * rim * (0.45 + 0.8 * leaf) - 0.9 * max(0.0, uy) - dark
            st += 2.0 * smoothstep((12 - yy) / 12.0) * (0.4 + 0.6 * leaf)     # the crown's top in the open light
            a = min(1.0, (1 - d) * 4) * (1 - g)
            L.put(xx, yy, ramp('la_oaks_leaf', st), a)


def crown_mass(L, art):
    """The crown's dark body under its billows, so no sky shows between them."""
    for y in range(N):
        for x in range(N):
            bot = crown_bottom(x) - 2.0 + 1.5 * (vnoise(x, y, 3.0, 57) - 0.5)
            if y > bot:
                continue
            g = gap(x, y, art)
            if g < 0.999:
                st = 1.8 + 1.0 * vnoise(x * 1.2, y * 1.2, 2.0, 58) + 1.4 * smoothstep((12 - y) / 12.0)
                L.put(x, y, ramp('la_oaks_leaf', st), min(1.0, bot - y + 0.5) * (1 - g))


def oak_body(art):
    """The trunk, the limbs and the crown, without the moss."""
    L = Layer()
    trunk(L, art)
    for spec in LIMBS[art]:
        a, b, c, d, w0, w1, seed = spec
        limb(L, (a, b, c, d), w0, w1, seed, art)
    crown_mass(L, art)
    for (cx, cy, rx, ry, seed) in CROWN:
        clump(L, cx, cy, rx, ry, seed, art)
    if art:
        for (t, rx, ry, lift, seed) in UPPER_CLUMPS:
            x, y, w = on_limb(LIMBS[True][0], t)
            clump(L, x + 0.5, y - w / 2 - ry * 0.3 - lift, rx, ry, seed, art)
    a, b, c, d, w0, w1, seed = LOW
    limb(L, (a, b, c, d), w0, w1, seed, art)
    for (t, rx, ry, lift, seed) in LIMB_CLUMPS:
        x, y, w = on_limb(LOW, t)
        clump(L, x + 0.5, y - w / 2 - ry * 0.4 - lift, rx, ry, seed, art)
    return L


# Spanish moss: clusters of wisps, (x, the row it hangs from, length, width at the top, seed). From the underside of
# the low limb, the crown's edge and its far reach at the right; none over the clock.
def moss_specs(art):
    out = []
    for t, ln, w, seed in ((0.06, 12, 4, 1), (0.21, 8, 3, 2), (0.43, 10, 3, 4), (0.60, 6, 2, 5),
                           (0.79, 9, 3, 6), (0.95, 6, 2, 7)):
        x, y, ww = on_limb(LOW, t)
        out.append((int(round(x)), int(math.floor(y + ww / 2)) - 1, ln, w, seed))
    # from the crown's lower edge: in the side columns on the face, all along it on the art version
    xs = (3, 8, 57, 61) if not art else (4, 21, 36, 50, 60)
    for i, x in enumerate(xs):
        ln = (6, 4, 7, 5, 8, 5, 6, 7, 4)[i]
        w = (3, 2, 3, 2, 3, 2, 3, 3, 2)[i]
        y = int(crown_bottom(x) - 2.5) if (art or x < 11) else int(gap_top(x)) - 1
        out.append((x, y, ln, w, 10 + i))
    return out


def moss(L, art, sway):
    """Soft grey-green beards of uneven length: a few pixels wide at the top with a ragged edge, narrowing to a
    single trailing wisp, fading as they hang, darker than the sky behind them. sway(x) shifts a beard's lower part
    by -1, 0 or 1 px."""
    for (x0, y0, ln, w, seed) in moss_specs(art):
        s = sway(x0)
        lean = 1 if seed % 2 else -1
        for j in range(ln):
            t = j / max(1, ln - 1)
            width = w * (1 - t) ** 0.9 + 0.8 * t
            width += 0.9 * (vnoise(x0 * 3.0, j * 0.9, 1.6, seed) - 0.5)
            width = max(1, int(round(width)))
            shift = (s if t >= 0.4 else 0) + (lean if t > 0.7 else 0)
            if any(zone(x0 + i, y0 + j, art) for i in (-2, -1, 0, 1, 2)):
                shift = 0
            left = x0 - width // 2 + shift
            for i in range(width):
                x = left + i
                if gap(x, y0 + j, art) > 0.5:
                    continue
                st = 2.5 + 0.9 * (i == width - 1) - 0.4 * t + 0.8 * (vnoise(x * 2.0, y0 + j, 1.3, seed) - 0.5)
                a = (0.92 - 0.5 * t) * (0.7 if (i == 0 and width > 2) else 1.0)
                L.put(x, y0 + j, ramp('la_oaks_moss', st), a)


# ---- the near bank: grass running down to the water, irises, the boardwalk's edge

def bank_edge(x):
    """The first row of water at the bank's foot, column x (the bank lies below it)."""
    return 53.5 + 8.5 * smoothstep((x - 15) / 26.0) + 0.6 * math.sin(x / 2.6)


BOARD = 61            # the boardwalk's lit edge


def near_bank():
    L = Layer()
    for x in range(N):
        e = bank_edge(x)
        for y in range(int(e), N):
            if x >= 40 and y >= BOARD:
                continue
            t = (y - e)
            st = 2.9 + 1.0 * smoothstep(1 - t / 3) + 0.7 * (vnoise(x * 0.8, y * 2.0, 3.0, 51) - 0.5)
            st += 0.6 * smoothstep((x - 22) / 14) - 0.8 * smoothstep((24 - x) / 8)    # the oak's shade, the sun beyond it
            L.put(x, y, ramp('la_oaks_grass', st), min(1.0, y + 1 - e))
        # tufts along the water's edge
        if vnoise(x, 3, 2.0, 52) > 0.55 and x > 13:
            L.put(x, int(e) - 1, ramp('la_oaks_grass', 4.6), 0.8)
    # the boardwalk's edge across the foot of the picture: its lit edge, the planks' worn top, its shaded face
    for x in range(38, N):
        a = smoothstep((x - 37.5) / 2.0)
        L.put(x, BOARD, ramp('la_evangeline_wood', 7.4 + 0.5 * vnoise(x, 0, 3.0, 53)), a)
        L.put(x, BOARD + 1, ramp('la_evangeline_wood', 4.6 + 0.8 * vnoise(x * 0.6, 1, 2.0, 54)), a)
        L.put(x, BOARD + 2, ramp('la_evangeline_wood', 2.4), a)
    return L


IRISES = [(21, 0), (26, 1), (31, 0)]


def irises(L):
    """Small purple irises on the bank: a fan of two or three leaf blades leaning out, a bloom of two pixels on top
    with a pale fall below, never a cross."""
    for (x, kind) in IRISES:
        e = int(bank_edge(x))
        foot = e + 2
        # the leaves, leaning out from the foot
        for j in range(4):
            L.put(x - (1 if j < 2 else 0), foot - j, ramp('la_oaks_grass', 3.6 + 0.4 * j))
        L.put(x + 1, foot - 1, ramp('la_oaks_grass', 4.4))
        L.put(x + 1, foot - 2, ramp('la_oaks_grass', 4.8))
        top = foot - 5
        L.put(x, top, ramp('la_evangeline_iris', 4.6 if kind else 5.2))
        L.put(x + 1, top, ramp('la_evangeline_iris', 3.6))
        L.put(x, top + 1, ramp('la_evangeline_iris', 3.0))
        L.put(x + 1, top + 1, ramp('la_evangeline_iris', 6.2))


# ---- the water

def water_base(x, y):
    """The bayou's own colour under its reflections: pale gold far off, a slow dark brown-green toward the viewer."""
    t = (y - WL) / (N - WL)
    return ramp('la_evangeline_water', 6.8 - 4.2 * smoothstep(t * 1.5))


def soften(src):
    """A 3x3 average of the scene above the water, so its mirror is glassy and soft rather than a crisp copy."""
    p = np.pad(src, ((1, 1), (1, 1), (0, 0)), mode='edge')
    out = np.zeros_like(src)
    for dy, wy in ((0, 1), (1, 2), (2, 1)):
        for dx, wx in ((0, 1), (1, 2), (2, 1)):
            out += p[dy:dy + N, dx:dx + N] * wy * wx
    return out / 16.0


def mirror_rows(src, b, amp):
    """The water: src (the scene above the waterline) softened, mirrored at WL, swayed in pairs of rows by whole
    pixels, mixed toward the water's own colour, more so toward the viewer."""
    src = soften(src)
    out = np.zeros((N, N, 3))
    for y in range(WL, N):
        j = y - WL
        sy = WL - 1 - j
        pair = j // 2
        sw = int(round(amp * math.sin(2 * math.pi * (2 * b / BEATS + pair * 0.37)))) if amp else 0
        t = j / (N - WL)
        s = 0.7 - 0.45 * smoothstep(t * 1.4)
        for x in range(N):
            base = water_base(x, y)
            if sy < 0:
                out[y, x] = base
                continue
            sx = min(N - 1, max(0, x + sw))
            out[y, x] = base + (src[sy, sx] - base) * s
    return out


def quiver(b):
    """How strongly the reflections waver: still at frame 0, stirred as the wake spreads, settled again."""
    return 1.2 * pk.hold(b, BEATS, (4, 8), (18, 24))


# ---- the pirogue and its paddler: hand-drawn, bow to the left, laid at whole pixels

HULL = ['G..............G',
        'gGGGGGGGGGGGGGGg',
        '.hhhhhhhhhhhhhh.',
        '...dddddddddd...']
# the paddler sits a little aft of the middle, facing the bow: a khaki cap with its peak forward, a blue shirt.
# x is from the hull's first column; the rows end on the gunwale's row
PADDLER = {'c': (8, -4), 'C': (9, -4), 'D': (10, -4), 'F': (9, -3), 'H': (10, -3), 'S': (9, -2), 's': (10, -2),
           'T': (9, -1), 't': (10, -1)}
# the paddle in four poses round its stroke: a dip on the near side (the blade in the water in front of the hull),
# lifted across, a dip on the far side (the blade hidden behind the hull), lifted back. Each is a list of (x, row,
# part): 'h' the shaft, 'b' the blade
PADDLE = {
    'near': [(12, -3, 'h'), (11, -2, 'h'), (9, -1, 'h'), (8, 0, 'h'), (7, 0, 'h'), (6, 1, 'b'), (5, 1, 'b'),
             (5, 2, 'b')],
    'pull': [(13, -3, 'h'), (12, -2, 'h'), (11, -1, 'h'), (10, 0, 'h'), (9, 0, 'h'), (8, 1, 'b'), (7, 1, 'b'),
             (7, 2, 'b')],
    'far': [(12, -3, 'f'), (11, -2, 'f'), (8, -1, 'f'), (7, 0, 'f')],
    'farpull': [(13, -3, 'f'), (12, -2, 'f'), (11, -1, 'f')],
}
STROKE = ['near', 'pull', 'far', 'farpull']
BOW0 = 50             # the bow's column at frame 0
STEP = 3              # columns a pose


def bow_at(b):
    """The bow's column at pose b: it glides left 3 px a pose, has gone behind the trunk by pose 18, and comes in
    from the right edge again from pose 27, so the join is one more step."""
    return BOW0 - STEP * b if b < 22 else BOW0 - STEP * (b - BEATS)


def pirogue(b):
    """The pirogue, its paddler and the paddle at pose b, as a layer, and its waterline columns."""
    L = Layer()
    x0 = bow_at(b)
    W = 'la_evangeline_wood'
    leg = {'G': ramp(W, 6.0), 'g': ramp(W, 7.6), 'h': ramp(W, 2.6), 'd': ramp(W, 1.6)}
    top = PWL - len(HULL)
    pose = STROKE[b % 4]
    behind = [(x, r) for (x, r, p) in PADDLE[pose] if p == 'f']
    # the shaft on the far side passes behind the paddler and the hull
    for (x, r) in behind:
        L.put(x0 + x, top + 1 + r, ramp(W, 5.4), 0.8)
    sk = {'c': ramp('la_evangeline_cap', 2.0), 'C': ramp('la_evangeline_cap', 4.6),
          'D': ramp('la_evangeline_cap', 3.2), 'F': ramp('la_evangeline_skin', 7.6),
          'H': col('#3A2620'), 'S': ramp('la_evangeline_shirt', 7.2),
          's': ramp('la_evangeline_shirt', 5.0), 'T': ramp('la_evangeline_shirt', 5.8),
          't': ramp('la_evangeline_shirt', 3.8)}
    for ch, (x, r) in PADDLER.items():
        L.put(x0 + x, top + 1 + r, sk[ch])
    for j, row in enumerate(HULL):
        for i, ch in enumerate(row):
            if ch in leg:
                L.put(x0 + i, top + j, leg[ch])
    if not pose.startswith('far'):
        for (x, r, p) in PADDLE[pose]:
            L.put(x0 + x, top + 1 + r, ramp(W, 7.0 if p == 'h' else 3.4))
    return L, x0


# ---- the egret: hand-drawn, facing left, white with blue-grey shade

EGRET_POSE = {
    'feed': ['..........',
             '..........',
             '..........',
             '..........',
             '....wWWWw.',
             '..WWwWWWWg',
             '.Ww...wgg.',
             '.Y....L...',
             'Y.....L...',
             '.....L.L..'],
    'half': ['..........',
             '..........',
             '...WW.....',
             '.YYwW.....',
             '....WWWWw.',
             '...wWWWWWg',
             '......wgg.',
             '......L...',
             '......L...',
             '.....L.L..'],
    'up': ['.YYWW.....',
           '....wW....',
           '....W.....',
           '....wW....',
           '....WWWWw.',
           '....wWWWWg',
           '......wgg.',
           '......L...',
           '......L...',
           '.....L.L..'],
}


def egret_pose(b):
    if 3 <= b <= 12:
        return 'up'
    if b in (2, 13, 14):
        return 'half'
    return 'feed'


def egret(b):
    L = Layer()
    E = 'la_evangeline_egret'
    leg = {'W': ramp(E, 9.4), 'w': ramp(E, 6.4), 'g': ramp(E, 4.4), 'Y': col('#E8B040'), 'L': col('#2A2A24')}
    rows = EGRET_POSE[egret_pose(b)]
    ex, ey = EGRET
    top = ey - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in leg:
                L.put(ex - 6 + i, top + j, leg[ch])
    return L


# ---- the wake: where the stern passed, a soft V spreading outward and fading

def wake(im, b):
    if bow_at(b) > N:
        return
    for age in range(1, 7):
        p = b - age
        if p < 0 and bow_at(p % BEATS) > bow_at(b):
            p = p % BEATS
        if p < 0:
            continue
        stern = bow_at(p) + BOAT - 1
        a0 = 0.42 * (1 - age / 7.0)
        for x in range(stern - STEP + 1, stern + 1):
            if not 0 <= x < N:
                continue
            for y, s in ((PWL - 1 - int(age * 0.5), 0.6), (PWL + int(age * 0.8), 1.0)):
                if WL < y < N and y < bank_edge(x) - 0.5:
                    put(im, x, y, ramp('la_evangeline_water', 6.0), a0 * s)


# ---- the mist

def mist_cells(art):
    cells = []
    for y in range(30, 52):
        for x in range(N):
            if zone(x, y, art):
                continue
            cells.append((x, y))
    return cells


def mist_alpha(x, y):
    d = abs(y + 0.5 - (WL - 0.5))
    return 0.5 * max(0.0, 1 - d / (7.5 if y < WL else 10.0)) * (0.6 + 0.4 * vnoise(x * 0.5, y, 4.0, 61))


_MIST = {}


def mist(art):
    if art not in _MIST:
        _MIST[art] = pk.fog(BEATS, mist_cells(art), mist_alpha, wavelength=40.0, drift=-1, seed=6, width=0.9)
    return _MIST[art]


def mist_static(x, y):
    """A thin still mist along the far bank, under the drifting wisps."""
    d = abs(y + 0.5 - (WL - 1.5))
    return 0.22 * max(0.0, 1 - d / 4.0)


# ---- the breath of air in the moss

def sway_at(b):
    """The moss's sway at pose b: a breath passing from right to left, out a pixel and back, then still."""
    def s(x):
        u = b - 9 - (60 - x) / 14.0
        return -1 if 0 <= u < 5 else 0
    return s


# ---- a frame

_STATIC = {}


def statics(art):
    if art not in _STATIC:
        back = np.zeros((N, N, 3))
        for y in range(N):
            for x in range(N):
                back[y, x] = sky(x, y)
        far_bank(art).over(back)
        _STATIC[art] = dict(back=back, oak=oak_body(art), bank=near_bank())
        irises(_STATIC[art]['bank'])
    return _STATIC[art]


def frame_at(b, art):
    S = statics(art)
    im = S['back'].copy()
    mc = ramp('la_evangeline_mist', 3.2)
    for y in range(29, 47):
        for x in range(N):
            if zone(x, y, art):
                continue
            put(im, x, y, mc, mist_static(x, y))
    for (x, y), a in mist(art)[b].items():
        if y < WL:
            put(im, x, y, mix_np(ramp('la_evangeline_mist', 3.0), ramp('la_evangeline_mist', 3.8),
                                 smoothstep(1 - math.hypot(x - GLOW[0], y - GLOW[1]) / 30)), a)
    oak = S['oak'].copy()
    moss(oak, art, sway_at(b))
    above = im.copy()
    oak.over(above)
    water = mirror_rows(above, b, quiver(b))
    im[WL:] = water[WL:]
    for (x, y), a in mist(art)[b].items():
        if y >= WL:
            put(im, x, y, ramp('la_evangeline_mist', 3.2), a * 0.7)
    wake(im, b)
    # the pirogue: its reflection, its waterline cut, then the boat
    boat, x0 = pirogue(b)
    for y in range(PWL, PWL + 4):
        j = y - PWL
        sy = PWL - 1 - j
        for x in range(N):
            if boat.a[sy, x] > 0:
                put(im, x, y, mix_np(boat.c[sy, x], ramp('la_evangeline_water', 1.2), 0.5), boat.a[sy, x] * (0.7 - 0.15 * j))
    for x in range(x0 + 1, x0 + BOAT - 1):
        put(im, x, PWL, ramp('la_evangeline_water', 6.4), 0.4)
    boat.over(im)
    # the egret, its reflection and the ring at its feet
    eg = egret(b)
    ex, ey = EGRET
    for y in range(ey + 1, min(N, ey + 5)):
        sy = 2 * ey + 1 - y
        for x in range(N):
            if eg.a[sy, x] > 0:
                put(im, x, y, mix_np(eg.c[sy, x], ramp('la_evangeline_water', 2.0), 0.55), 0.6)
    for x in range(ex - 3, ex + 3):
        put(im, x, ey + 1, ramp('la_evangeline_water', 6.6), 0.35)
    eg.over(im)
    S['bank'].over(im)
    oak.over(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame_at(b, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
        if not art:
            moved = np.any(_CACHE[art] != _CACHE[art][0], axis=(0, 3))[:28, 10:55]
            if moved.any():
                ys, xs = np.nonzero(moved)
                print('WARNING: the face changes beside the clock at', list(zip(xs[:8] + 10, ys[:8])))
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bayou')


def look(keys=(0, 6, 12, 18, 24, 30, 36, 42)):
    """A quick review without building: the listed frames of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        fr = film(art)
        name = 'art' if art else 'face'
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, k in enumerate(keys):
            im.paste(Image.fromarray(fr[k].astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(keys):
            f = Image.fromarray(fr[k].astype('uint8'))
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}.png'))


def face_stops():
    im = film(False)[0]
    return [(y, hexc(im[y, 31])) for y in range(0, 28, 3)]


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sky': face_stops()})
    pk.finish(problems, code)
