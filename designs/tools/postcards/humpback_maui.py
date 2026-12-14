"""humpback-maui: Humpbacks off Maui, the first design of the Hawaii series.

The picture. Late afternoon in the channel between Maui and Lānaʻi, in winter, when the humpbacks come to calve. The
sun hangs low in the west over Lānaʻi, at the upper left, and lays a broad path of gold glitter down the deep blue
Pacific towards us. Lānaʻi's long, low, whale-backed ridge lies across the water in soft blue-violet haze, with a few
trade-wind clouds above it, their sun sides gilded. In the middle distance a humpback mother's broad dark back rises
from the water, her knobbed head towards the sun, her blowholes open and her small dorsal fin on its hump far back;
beside her, nearer to us and close to her flank, swims her calf, a third of her size and paler. The mother's blow
stands over her as a bushy V of mist, lit gold by the sun on its western side and lilac in its shade.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the blow at its height over the mother's back, the calf beside
her. The mist drifts downwind and thins; the mother's back rolls forward and sinks, the head first, then the back
arching, the fin last, and leaves a smooth slick that fades. The calf rolls, lifts one long white pectoral fin, and
slaps it down in a soft splash that sinks. Two shearwaters skim low across the near water. The mother's head
breaks the surface again, her back rises and she blows, the mist rising and catching the sun to where the loop
began. The glitter's bars stand still while their light swells and fades slowly, each once a loop.

How it is drawn. A whale is a height profile along its body (`profile`): a low knobbed rostrum, the splashguard
before the blowholes, the broad back, the hump and its small fin leaning back, then the tail stock. A dive and a
surfacing are that profile tilted and arched over time (`mother_heights`), filled column by column from the
waterline up, lit along its upper edge and mixed half into the water at its lowest row. The blow is a veil of soft
discs along two diverging plumes that drift and thin.

The face. The clock and the date sit on the still sky. The sun stays in the left column, the ridge and the whales
lie below row 28, and the blow is shorter and stays below row 28.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'humpback-maui'
POSES = 32
META = {"title": "Humpbacks off Maui", "category": "nature",
        "description": "A humpback mother blows a gold-lit cloud of mist beside her calf in the channel off Maui, "
                       "Lānaʻi's ridge behind them in the late sun. #hawaii #whale #pixelart"}

pk.register_ramps({
    # the deep Pacific, the same blues as Nā Pali Coast's sea
    'hi_humpback_sea': pk.make_ramp(['#04143E', '#0A2C72', '#1448A0', '#2A6CC4', '#5C9ADC', '#A8D2F2', '#F4FCFF'], 13),
    # the sun's path on the water: blue through pale sea-green to gold, never khaki
    'hi_humpback_glitter': pk.make_ramp(['#1448A0', '#3C7CC0', '#7FB0BC', '#E6D49E', '#FFE2A0', '#FFF6D8']),
    # Lānaʻi in the haze: blue-violet
    'hi_humpback_ridge': pk.make_ramp(['#4A4C8C', '#6464A2', '#8480B8', '#A49CCA', '#C4B8D8']),
    # the blow's mist: lilac in its shade, gold in the sun, cream at its brightest
    'hi_humpback_mist': pk.make_ramp(['#8A86B4', '#B49CB8', '#E8B47C', '#FFD48C', '#FFF4D6']),
})

SKY = [(0, '#5C9AE0'), (8, '#78ACE2'), (15, '#A2C0DC'), (21, '#D2CCC8'), (26, '#F6D4AE'), (31, '#FFD298'),
       (35, '#FFCC8C'), (63, '#FFCC8C')]
SUN_CORE, SUN_RIM, SUN_GLOW = '#FFFCE6', '#FFEFB4', '#FFEFC4'

# ---- the layout of each version
ART = dict(horizon=34, sun=(42, 7, 3.2), glow=30,
           ridge=[(-4, 32.5), (4, 31), (10, 29.6), (16, 28.6), (21, 28.2), (25, 27.4), (29, 27.0), (33, 26.6),
                  (36, 27.2), (40, 27.0), (44, 28.0), (48, 29.6), (52, 31.2), (56, 33), (60, 35)],
           clouds=[(57, 20, 1.15, 1), (4, 22, 1.0, 2), (31, 21, 0.6, 3)],
           mother=dict(x=7, wl=43, L=34, H=5.8, fin=3.0), calf=dict(x=20, wl=48, L=18, H=4.2, fin=1.6),
           blow=dict(h=19, w=10.0, top=0), path=(3.0, 17.0), birds=[(55, 0), (59, 5)], scale=1.0)
FACE = dict(horizon=33, sun=(42, -4, 3.0), glow=26,
            ridge=[(-4, 31.5), (6, 30.4), (14, 29.4), (22, 28.8), (30, 28.2), (36, 28.4), (42, 28.6), (48, 30.2),
                   (54, 32), (60, 34)],
            clouds=[(59, 20, 0.85, 2), (3, 22, 0.8, 3)],
            mother=dict(x=9, wl=44, L=28, H=4.8, fin=2.5), calf=dict(x=21, wl=48, L=13, H=3.2, fin=1.2),
            blow=dict(h=14, w=7.0, top=29), path=(2.5, 15.0), birds=[(56, 0), (60, 5)], scale=0.8)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return None


def bell(u, c, w):
    return math.exp(-((u - c) / w) ** 2)


# ---- sky, sun, clouds, ridge: what stands still

def sky_colour(L, x, y):
    c = pk.stops_colour(SKY, y)
    sx, sy, _ = L['sun']
    d = math.hypot(x + 0.5 - sx, (y + 0.5 - sy) * 1.25)
    if d < L['glow']:
        c = mix(c, SUN_GLOW, 0.8 * (1 - d / L['glow']) ** 1.5)
    return c


def sun(f, L):
    sx, sy, r = L['sun']
    for y in range(int(sy - r - 2), int(sy + r + 3)):
        for x in range(int(sx - r - 2), int(sx + r + 3)):
            if (x, y) not in f:
                continue
            d = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            if d < r - 0.6:
                f[(x, y)] = SUN_CORE
            elif d < r + 0.4:
                f[(x, y)] = mix(SUN_RIM, f[(x, y)], smoothstep(d - r + 0.6) * 0.6)


BILLOWS = [(-6, 2.2), (-3, 3.4), (0.5, 4.2), (4, 3.0), (7, 1.8)]


def clouds(f, L, art):
    """Small trade-wind clouds: billows on a flat foot, gilded on the sun's side, lilac beneath."""
    sx, sy, _ = L['sun']
    for cx, cy, size, seed in L['clouds']:
        for y in range(int(cy - 6 * size) - 1, int(cy) + 2):
            for x in range(int(cx - 10 * size), int(cx + 10 * size) + 1):
                if not (0 <= x < N and 0 <= y < N):
                    continue
                if not art and 10 <= x <= 54 and y <= 24:
                    continue
                top = 0.0
                for bx, r in BILLOWS:
                    bx, r = bx * size, r * size * (0.85 + 0.3 * noise(bx, seed, 7))
                    d = (x + 0.5 - cx - bx) / r
                    if abs(d) < 1:
                        top = max(top, r * math.sqrt(1 - d * d))
                up = cy + 0.5 - (y + 0.5)
                if up < -0.5 or up > top:
                    continue
                if up > top - 1.0 and noise(x, y, seed) < 0.25:
                    continue
                lit = smoothstep((up - 0.4) / max(1.0, top * 0.8))
                side = smoothstep((x - cx) / (8 * size) * (1 if x < sx else -1) + 0.5)
                c = mix('#F0BE84', '#FFF6E4', lit)                    # gold beneath, cream on top
                c = mix(c, '#FFE6B0', 0.5 * side * (1 - lit))
                f[(x, y)] = mix(f[(x, y)], c, 0.92)


def ridge(f, L, art):
    """Lānaʻi: a long, low, whale-backed ridge in blue-violet haze, gulches running down its face, lit along the
    crest by the sun behind it."""
    hz = L['horizon']
    for x in range(N):
        top = interp(L['ridge'], x + 0.5)
        if top is None:
            continue
        top += 0.5 * (vnoise(x, 0, 3.0, 41) - 0.5)
        for y in range(int(math.ceil(top - 0.5)), hz + 1):
            if not art and 10 <= x <= 54 and y < 28:
                continue
            depth = (y - top) / max(1.0, hz - top)
            gully = vnoise(x * 0.9 + 2.5 * depth * (1 if x < 26 else -1), y * 0.25, 1.8, 43)
            s = 5.4 - 1.6 * depth + 1.8 * (gully - 0.5) + 1.2 * smoothstep((0.7 - (y - top)) / 0.7)
            s += 1.3 * smoothstep((depth - 0.65) / 0.35)                # the haze thickens over the water
            f[(x, y)] = shade('hi_humpback_ridge', round(s * 2) / 2)
        f[(x, hz)] = mix(f[(x, hz)], '#C8D2E4', 0.5)                  # a pale line where the far shore meets the sea


_STILL = {}


def backdrop(art):
    if art not in _STILL:
        L = ART if art else FACE
        f = {(x, y): sky_colour(L, x, y) for y in range(N) for x in range(N)}
        sun(f, L)
        clouds(f, L, art)
        ridge(f, L, art)
        _STILL[art] = f
    return _STILL[art]


# ---- the sea

def sea_step(L, x, y, t):
    hz = L['horizon']
    z = (y - hz) / (N - 1 - hz)
    s = 7.6 - 5.0 * z ** 0.65
    line = 14 * math.log(1 + 3.0 * z)                                 # rows as they lie on the water
    wide = 4 + 12 * z
    bend = 2.2 * vnoise(x / wide, line / 2.5, 1.0, 3)
    wave = math.sin(2 * math.pi * (0.55 * line) + 2.0 * bend - 2 * math.pi * t)
    s += (0.35 + 0.35 * z) * wave
    return s


def glitter(L, x, y, t):
    """The sun's path: bars that stand still, each brightening and dimming once a loop at its own time, under a
    slow swell of the whole path."""
    hz = L['horizon']
    if y <= hz:
        return 0.0
    z = (y - hz) / (N - 1 - hz)
    sx = L['sun'][0]
    h0, h1 = L['path']
    half = h0 + (h1 - h0) * z ** 0.9
    off = 2.0 * (vnoise(y * 0.7, 0, 3.0, 61) - 0.5) * (1 + 2 * z)
    w = smoothstep((half - abs(x + 0.5 - sx - off)) / (2 + 3 * z))
    if w <= 0:
        return 0.0
    ln = 2 + round(4 * z)                                              # longer bars nearer
    shift = int(noise(y, 1, 62) * 7)
    bar = (x + shift) // (ln + 1)
    if (x + shift) % (ln + 1) == ln or noise(bar, y, 63) < 0.35 + 0.25 * (1 - w):
        return 0.0
    if z > 0.15 and y % 2 == 1 and noise(bar, y, 64) < 0.5:
        return 0.0
    if z <= 0.2 and (y - hz) % 2 == 0:                               # far off, bars on every other row only
        return 0.0
    ph = noise(bar, y, 65)
    each = 0.62 + 0.38 * math.cos(2 * math.pi * (t - ph))
    whole = 0.85 + 0.15 * math.cos(2 * math.pi * t)
    return w * each * whole * (1.0 - 0.25 * z)


# ---- the whales

def profile(u, H, fin):
    """A humpback's back above the water at body fraction u (0 the snout, 1 the tail stock), in rows: a low knobbed
    rostrum, the splashguard, the broad back, the hump with its small fin leaning back, the tail stock."""
    if u < 0 or u > 1.08:
        return -9.0
    if u < 0.24:
        h = 0.9 + (0.46 * H - 0.9) * (u / 0.24) ** 0.85
    elif u < 0.6:
        h = 0.46 * H + 0.54 * H * math.sin(0.5 * math.pi * (u - 0.24) / 0.36)
    else:
        h = H * max(0.0, 1 - ((u - 0.6) / 0.42) ** 1.7)
    h += 0.5 * bell(u, 0.27, 0.025)                                    # the splashguard before the blowholes
    h += 0.5 * bell(u, 0.71, 0.05)                                     # the hump
    if 0.63 <= u <= 0.745:                                             # the fin: a long leading edge, a steep back
        h += fin * (u - 0.63) / 0.115
    elif 0.745 < u <= 0.775:
        h += fin * (0.775 - u) / 0.03 * 0.9
    return h


def mother_heights(W, P):
    """The mother's back at pose P: up and blowing, rolling forward and down, gone, rising again."""
    H, fin = W['H'], W['fin']
    if P <= 3 or P >= 30:                                              # at the surface, blowing
        return W['x'], lambda u: profile(u, H, fin), 'up'
    if P <= 12:                                                        # the dive: head first, fin last
        s = (P - 3) / 9.0
        x = W['x'] - 3.0 * s

        def h(u):
            return (profile(u, H, fin) + 0.7 * H * math.sin(math.pi * min(1, s * 1.15)) * bell(u, 0.86, 0.12)
                    - 15 * s * (1 - u) - 6.5 * s * s)
        return x, h, 'dive'
    if P <= 24:
        return None, None, 'gone'
    r = (P - 24) / 6.0                                                 # the head breaks the water first

    def h(u):
        return profile(u, H, fin) + (1 - r) * (1.4 - 17 * u)
    return W['x'] - 1.0 * (1 - r), h, 'rise'


WHALE = {'rim': '#F0CC90', 'top': '#5E7090', 'lit': '#3E4E6C', 'body': '#2C3954', 'deep': '#212B42',
         'hole': '#121A2A', 'knob': '#7A8CA6'}
CALF = {'rim': '#F4D29C', 'top': '#6A7C9A', 'lit': '#4C5C7A', 'body': '#3C4A66', 'deep': '#323E58',
        'hole': '#26304A', 'knob': '#96A6BC'}


def lay_whale(f, worth, x0, heights, W, col, water_at, scale):
    """Fill a whale's back column by column from the waterline up. Returns {column: top row}."""
    wl, L = W['wl'], W['L']
    tops = {}
    for x in range(int(math.floor(x0)) - 1, int(math.ceil(x0 + 1.1 * L)) + 2):
        u = (x + 0.5 - x0) / L
        h = heights(u)
        if h < 0.35:
            continue
        n = int(round(h))
        top = wl - max(0, n - 1) if n >= 1 else wl
        tops[x] = top
        slope = heights(u + 0.5 / L) - heights(u - 0.5 / L)
        for y in range(top, wl + 1):
            j = y - top
            if j == 0:
                c = col['rim'] if slope < -0.15 or (0.62 < u < 0.75 and slope > 0.4) else col['top']
            elif j == 1:
                c = col['lit']
            elif y >= wl - 1 and n > 3:
                c = col['deep']
            else:
                c = col['body']
            if y == wl:
                c = mix(c, water_at(x, y), 0.5)
            f[(x, y)] = c
            worth[(x, y)] = 1
    return tops


def blowholes(f, x0, W, col, tops):
    """The blowholes: a dark notch just behind the splashguard, and three small knobs on the rostrum."""
    L = W['L']
    hx = int(math.floor(x0 + 0.29 * L))
    if hx in tops:
        f[(hx, tops[hx])] = col['hole']
    for u in (0.06, 0.15):
        kx = int(math.floor(x0 + u * L))
        if kx in tops and tops[kx] + 1 < W['wl']:
            f[(kx, tops[kx] + 1)] = col['knob']


# ---- the blow

def blow_alpha(L, P):
    """The blow's mist at pose P: {(x, y): alpha}. It rises over the last poses of the loop, stands at its height at
    pose 0 and drifts right as it thins."""
    W, B = L['mother'], L['blow']
    bx, by = W['x'] + 0.29 * W['L'] + 0.5, W['wl'] - 0.46 * W['H'] - 1.0
    if P >= 27:
        grow, age = (P - 26) / 6.0, 0.0                                # 1/6 .. 5/6, full at pose 0
    elif P <= 11:
        grow, age = 1.0, P / 11.0
    else:
        return {}
    grow = smoothstep(grow) if grow < 1 else 1.0
    out = {}
    hb, wb = B['h'] * grow, B['w']
    drift = 6.0 * L['scale'] * age ** 1.1
    rise = 2.0 * L['scale'] * age
    strong = 0.95 * (1 - smoothstep(age)) if age > 0 else 0.95 * min(1.0, 0.35 + grow)
    for y in range(int(by - B['h'] - rise - 6), int(by + 2)):
        for x in range(int(bx - wb - 6), int(bx + wb + drift + 8)):
            if not (0 <= x < N and 0 <= y < N):
                continue
            v = (by + 0.5 - (y + 0.5) - rise * 0.5) / B['h']        # 0 at the blowholes, 1 at the crown
            if v < -0.05:
                continue
            cx = bx + drift * (0.25 + max(0.0, v)) + 0.6 * wb * 0.1 * v
            half = (0.9 + 0.55 * wb * max(0.0, v) ** 0.75) * (1 + 0.3 * age)
            edge = half * (0.8 + 0.5 * vnoise(x - drift, y + rise, 2.2, 73))
            dx = abs(x + 0.5 - cx)
            a = smoothstep((edge - dx) / (0.9 + 0.8 * v))
            crown = hb / B['h'] * (0.92 + 0.16 * vnoise(x - drift, 0, 2.0, 74)) - 0.05 * (x + 0.5 - cx) / max(1, wb)
            a *= smoothstep((crown - v) / 0.16)
            a *= 1 - 0.55 * smoothstep((v - 0.62) / 0.3) * smoothstep((1.0 - dx / max(1.0, half * 0.3)))   # the V's cleft
            a *= 0.7 + 0.3 * min(1.0, v * 3)
            if a <= 0:
                continue
            a *= 0.8 + 0.4 * vnoise(x - drift, y + rise, 1.6, 71)        # a bushy, broken body
            if B['top']:
                a *= smoothstep((y - B['top'] + 0.5) / 2.5)
            a = min(1.0, a) * strong
            if a > 0.06:
                out[(x, y)] = a
    return out


def blow_colour(L, x, y, a):
    """Gold on the sun's side and in the thick of it, lilac in its shade."""
    W = L['mother']
    bx = W['x'] + 0.29 * W['L']
    side = smoothstep((x - bx) / (1.6 * L['blow']['w']) + 0.5)       # the sun is to the right
    return shade('hi_humpback_mist', 2.6 + 4.8 * side + 3.0 * a)


# ---- the calf's flipper and its splash

FLIPPER = {
    'stub': {True: [".W", "Wg"], False: [".W", "Wg"]},
    'up': {True: [".....W",
                  "....Wg",
                  "....Wg",
                  "...Wg.",
                  "..WWg.",
                  "..Wg..",
                  ".Wg...",
                  "Wg...."],
           False: ["....W",
                   "...Wg",
                   "...Wg",
                   "..Wg.",
                   ".Wg..",
                   "Wg..."]},
    'tip': {True: [".......WW",
                   ".....WWg.",
                   "...WWgg..",
                   ".WWgg....",
                   "Wg......."],
            False: [".....WW",
                    "...WWg.",
                    ".WWg...",
                    "Wg....."]},
}
FCOL = {'W': '#EEEDE2', 'g': '#8C9EB8'}
FOAM = ['#FFFFF4', '#DCEAF0', '#AACCE0', '#78A8CC']

# the splash: tongues from its middle, (column, height, lean) of unlike height, and loose drops on one side
TONGUES = [(-3, 1.4, -0.7), (-1, 3.4, -0.3), (0, 4.6, 0.05), (2, 2.4, 0.35), (3, 3.2, 0.6)]
DROPS = [(5, -5), (7, -2)]


def splash(f, worth, cx, wl, stage, scale):
    """The flipper's splash: a broad mound of foam with tongues of unlike height that taper to a point, grown over two
    poses, held, sunk over four. stage = (height share, paleness)."""
    tall, pale = stage
    half = 3.6 * scale * (0.7 + 0.3 * tall)
    for i in range(-math.ceil(half), math.ceil(half) + 1):            # the mound
        u = abs(i) / (half + 0.5)
        if u >= 1:
            continue
        h = 1.6 * scale * tall * math.sqrt(1 - u * u)
        for j in range(int(round(h)) + 1):
            k = min(3, (0 if j > 0 else 1) + pale + (u > 0.75))
            f[(cx + i, wl - j)] = FOAM[k]
            worth[(cx + i, wl - j)] = 1
    for tx, th, lean in TONGUES:                                       # the tongues, thick at the root
        h = th * tall * scale * 1.2
        for j in range(int(round(h)) + 1):
            x = cx + round((tx + lean * j) * scale)
            y = wl - 1 - j
            k = min(3, (0 if j < h - 1.2 else 1) + pale)
            f[(x, y)] = FOAM[k]
            worth[(x, y)] = 1
            if j < h * 0.4:
                f[(x + 1, y)] = FOAM[min(3, k + 1)]
                worth[(x + 1, y)] = 1
    if tall >= 1 and pale == 0:
        for dx, dy in DROPS:
            q = (cx + round(dx * scale), wl + round(dy * scale))
            f[q] = FOAM[1]


SPLASH = {14: (0.45, 0), 15: (0.85, 0), 16: (1.0, 0), 17: (1.0, 0), 18: (0.75, 1), 19: (0.5, 1), 20: (0.3, 2),
          21: (0.15, 3)}


def calf(f, worth, L, P, water_at):
    """The calf at its mother's flank: it rolls, lifts one long white flipper, and slaps it down."""
    W = L['calf']
    art = L is ART
    H, fin = W['H'], W['fin']
    roll = {10: 0.5, 11: 1.0, 12: 1.0, 13: 1.0, 14: 0.6, 15: 0.3}.get(P, 0.0)
    x0 = W['x']

    def h(u):
        return profile(u, H - 0.3 * roll, fin * (1 - roll))
    tops = lay_whale(f, worth, x0, h, W, CALF, water_at, L['scale'])
    if roll >= 0.5:                                                    # its pale flank shows as it rolls
        for x, top in tops.items():
            if top + 2 <= W['wl'] - 1 and 0.2 < (x + 0.5 - x0) / W['L'] < 0.75:
                f[(x, W['wl'] - 1)] = '#B4C0D0'
    else:
        blowholes(f, x0, W, CALF, tops)
    root = (int(x0 + 0.42 * W['L']), W['wl'] - int(round(H - 0.3 * roll)) + 1)
    name = {10: 'stub', 11: 'up', 12: 'up', 13: 'tip'}.get(P)
    if name:
        rows = FLIPPER[name][art]
        pk.sprite(f, root[0], root[1] - len(rows) + 1, rows, FCOL)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in FCOL:
                    worth[(root[0] + i, root[1] - len(rows) + 1 + j)] = 1
    if P in SPLASH:
        splash(f, worth, root[0] + round(6 * L['scale']), W['wl'], SPLASH[P], L['scale'])


# ---- the birds

BIRD = {0: ["d.......",
            ".ww.....",
            "..wppdd.",
            "........"],
        1: ["........",
            "..........",
            "ddwppdd.",
            "...ww..."]}
BCOL = {'d': '#2E2C44', 'w': '#C8C2DA', 'p': '#FFF4E2'}


def birds(f, L, P):
    """Two shearwaters skimming low over the near water, right to left, one after the other."""
    for row, delay in L['birds']:
        a = P - 12 - delay
        if not 0 <= a <= 14:
            continue
        x = 68 - 7 * a
        pk.sprite(f, x, row + (a % 2 == 0) * 0, BIRD[a % 2], BCOL)


# ---- the slick the dive leaves

def slick(L, P):
    W = L['mother']
    if not 8 <= P <= 22:
        return None
    strong = smoothstep((P - 7) / 3.0) * (1 - smoothstep((P - 13) / 9.0))
    return (W['x'] - 3 + 0.62 * W['L'], W['wl'] + 0.5, 0.33 * W['L'], 1.6 * L['scale'], strong)


# ---- composing

def frame(k, art):
    L = ART if art else FACE
    P = pose(k)
    t = P / POSES
    f = dict(backdrop(art))
    hz = L['horizon']
    sl = slick(L, P)
    for y in range(hz + 1, N):
        for x in range(N):
            s = sea_step(L, x, y, t)
            g = glitter(L, x, y, t)
            if sl:
                cx, cy, rx, ry, strong = sl
                d = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry)
                if d < 1:
                    calm = strong * smoothstep((1 - d) / 0.4)
                    s = s + (7.6 - 5.0 * ((y - hz) / (N - 1 - hz)) ** 0.65 + 0.6 - s) * calm
                    g *= 1 - calm
            c = shade('hi_humpback_sea', round(s * 4) / 4)
            if g > 0.05:
                c = mix(c, shade('hi_humpback_glitter', 3.5 + 6.5 * g), min(1.0, 2.2 * g))
            f[(x, y)] = c
    sea = dict(f)

    def water_at(x, y):
        return sea.get((x, y), f.get((x, y)))
    worth = {}
    birds(f, L, P)
    calf(f, worth, L, P, water_at)
    x0, heights, state = mother_heights(L['mother'], P)
    if heights:
        W = L['mother']
        tops = lay_whale(f, worth, x0, heights, W, WHALE, water_at, L['scale'])
        if state in ('up', 'rise'):
            blowholes(f, x0, W, WHALE, tops)
        if state == 'rise' and tops:                                   # white water off the rising head
            hx = min(tops)
            for i in range(-1, 3):
                q = (hx - 1 + i, W['wl'])
                if q in f:
                    f[q] = mix(f[q], FOAM[1], 0.7 if i in (0, 1) else 0.4)
            f[(hx - 1, W['wl'] - 1)] = mix(f.get((hx - 1, W['wl'] - 1)), FOAM[0], 0.6)
    for q, a in blow_alpha(L, P).items():
        f[q] = mix(f[q], blow_colour(L, q[0], q[1], a), a)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'channel')


KEYS = [0, 6, 12, 16, 19, 24, 36, 43]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, SLUG)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


KEEP = [pk.stops_colour(SKY, y) for y in range(30)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS
        sheet = Image.new('RGB', (len(ks) * 520, 520 * 2 + 220), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (col * 520 + row * 200, 1050))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (col * 520 + row * 200 + 66, 1050))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'gold afternoon': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
