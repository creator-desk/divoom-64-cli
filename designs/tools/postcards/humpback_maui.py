"""humpback-maui: Humpbacks off Maui, the first design of the Hawaii series.

The picture. Late afternoon in the channel between Maui and Lānaʻi, in winter, when the humpbacks come to calve. The
sun hangs low in the west over Lānaʻi, upper right, and lays a broad path of gold glitter down the deep blue Pacific
towards us: thin broken dashes on every other row, dense on the sun's line, sparser nearer. Lānaʻi's long, low ridge
lies across the water in blue-violet haze, with a few cream trade-wind clouds gilded beneath. In the middle distance
a humpback mother shows a low, smooth arc of dark back, the knobbed head a lump at its front and a small hooked fin
two-thirds of the way back; the water laps over both ends. Her calf's smaller, paler arc lies partly behind her
flank. Her blow stands over her head as a bushy V of mist, gold on the sun's side and lilac in its shade.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the blow at its height, the mother's back up, the calf beside
her. The mist drifts downwind and thins; the mother's back arches higher, the fin rolls over, the tail stock arches,
and her flukes lift, dark above with the pale underside showing, and slip down, leaving a smooth slick that fades.
The calf rolls, lifts one long white flipper and slaps it down in a soft splash that sinks. Two shearwaters skim
low across the near water. The mother's head breaks the surface, her back rises and she blows, the mist rising to
where the loop began. Each glitter dash stands still while its light swells and fades once a loop.

How it is drawn. A back is an arc of height over a span of the body (`arc`, `surfaced`), filled column by column
down to just above the waterline, lit along its top, with a soft, broken pale line where the water laps over it
(`lay_back`). The dive is a table of arcs pose by pose (`DIVE`), ending in fluke sprites; the surfacing lowers the
whole arc, the back more than the head. The blow is a veil that widens from the blowholes into a bushy crown with a
faint cleft, drifting and thinning.

The face. The clock and the date sit on the still sky; the sun is above the panel and only its glow shows. The ridge,
the whales and the blow stay below row 28, and the clouds only in the side columns.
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
           mother=dict(x=13, wl=43, L=24, H=4.9), calf=dict(at=0.68, wl=42, L=12, H=2.7),
           blow=dict(h=19, w=10.0, top=0), path=(4.0, 18.0), birds=[(55, 0), (59, 5)], scale=1.0)
FACE = dict(horizon=33, sun=(42, -4, 3.0), glow=26,
            ridge=[(-4, 31.5), (6, 30.4), (14, 29.4), (22, 28.8), (30, 28.2), (36, 28.4), (42, 28.6), (48, 30.2),
                   (54, 32), (60, 34)],
            clouds=[(59, 20, 0.85, 2), (3, 22, 0.8, 3)],
            mother=dict(x=13, wl=44, L=19, H=4.0), calf=dict(at=0.68, wl=43, L=10, H=2.3),
            blow=dict(h=14, w=7.0, top=29), path=(3.5, 15.0), birds=[(56, 0), (60, 5)], scale=0.8)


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


_GLITTER = {}


def glitter_map(L):
    """The sun's path as short, thin dashes that stand still: one row in two, of unlike lengths, dense and bright on
    the sun's line and far off, sparser and dimmer towards us, with dark water between. {(x, y): (strength, phase)}."""
    key = id(L)
    if key in _GLITTER:
        return _GLITTER[key]
    hz, sx = L['horizon'], L['sun'][0]
    h0, h1 = L['path']
    out = {}
    for y in range(hz + 1, N):
        if (y - hz) % 2 == 0:
            continue
        z = (y - hz) / (N - 1 - hz)
        half = h0 + (h1 - h0) * z ** 0.9
        off = 2.0 * (vnoise(y * 0.7, 0, 3.0, 61) - 0.5) * (1 + 2 * z)
        x = int(sx - half - 3) + int(noise(y, 1, 62) * 3)
        i = 0
        while x < sx + half + 3:
            i += 1
            ln = 1 + int(noise(i, y, 66) * (2.6 + 1.6 * (1 - z)))
            c = x + ln / 2
            w = smoothstep((half - abs(c - sx - off)) / (1.5 + 3 * z))
            if w > 0 and noise(i, y, 63) < (1.05 - 0.4 * z) * w ** 0.5:
                b = w ** 0.5 * (1.0 - 0.3 * z) * (0.8 + 0.2 * noise(i, y, 67))
                ph = noise(i, y, 65)
                for xx in range(x, x + ln):
                    edge = 0.75 if ln > 2 and xx in (x, x + ln - 1) else 1.0
                    out[(xx, y)] = (b * edge, ph)
            x += ln + 1 + int(noise(i, y, 64) * (1.2 + 3.0 * z))
    _GLITTER[key] = out
    return out


def glitter(L, x, y, t):
    """A dash's light at pose time t: it brightens and dims once a loop at its own time, under a slow swell of the
    whole path."""
    v = glitter_map(L).get((x, y))
    if not v:
        return 0.0
    b, ph = v
    return b * (0.6 + 0.4 * math.cos(2 * math.pi * (t - ph))) * (0.88 + 0.12 * math.cos(2 * math.pi * t))


# ---- the whales

def arc(u, a, b, H):
    """A low, gently curved arc of back over body fraction a..b, highest in the middle, tapering into the water."""
    if not a < u < b:
        return -9.0
    return H * math.sin(math.pi * (u - a) / (b - a)) ** 0.95


def surfaced(u, H):
    """The mother at the surface: one smooth arc, the knobbed head a low lump at the front, a slight hump two-thirds of
    the way back under the fin."""
    h = arc(u, 0.0, 1.0, H)
    if h < -1:
        return h
    return h + 0.6 * bell(u, 0.11, 0.05) + 0.45 * bell(u, 0.66, 0.07)


# the dive, pose by pose: the arc of body (from, to), its height as a share of H, the fin's place on the body (None:
# rolled over and under) and the flukes' pose
DIVE = {3: (0.06, 0.98, 1.1, 0.66, None), 4: (0.13, 0.93, 1.28, 0.67, None), 5: (0.18, 0.84, 1.38, 'roll', None),
        6: (0.2, 0.62, 1.25, None, None), 7: (0.22, 0.46, 0.9, None, 'rise'), 8: (0.25, 0.42, 0.55, None, 'high'),
        9: (0.26, 0.4, 0.45, None, 'high'), 10: (0.27, 0.39, 0.35, None, 'slip'), 11: (0.29, 0.37, 0.2, None, 'tips')}
FLUKE_AT = 0.32


def mother_pose(W, P):
    """(heights over body fraction, whether her head is up, the fin's place or 'roll' or None, the flukes' pose)."""
    H = W['H']
    if P <= 2 or P >= 30:
        return (lambda u: surfaced(u, H)), True, 0.66, None
    if P in DIVE:
        a, b, k, fin, fl = DIVE[P]
        return (lambda u: arc(u, a, b, k * H) + (0.4 * bell(u, 0.66, 0.07) if fin == 0.66 or fin == 0.67 else 0)), \
            False, fin, fl
    if 24 <= P <= 29:                                                  # the head breaks the water first
        r = (P - 23) / 7.0
        return (lambda u: surfaced(u, H) - (1 - r) * H * (0.3 + 2.4 * u)), True, 0.66, None
    return None, False, None, None


WHALE = {'rim': '#B8A48E', 'top': '#5E7090', 'lit': '#3E4E6C', 'body': '#2C3954', 'deep': '#212B42',
         'hole': '#121A2A', 'knob': '#7A8CA6'}
CALF = {'rim': '#C4B09A', 'top': '#6A7C9C', 'lit': '#4E5E7E', 'body': '#3E4C68', 'deep': '#36435E',
        'hole': '#26304A', 'knob': '#A0AEC2'}
LAP = '#C6DAEA'

# the small hooked fin, leaning back, and the same fin rolling over
FINS = {True: {'up': ["..r", "ff."], 'roll': ["..fr", "fff."]},
        False: {'up': [".r", "f."], 'roll': ["fr"]}}
# the flukes lifting, their dark upper side at the edges and the pale underside showing
FLUKES = {True: {'low': ["dd...dd", ".dpppd.", "..ddd.."],
                 'rise': ["dd.......dd", ".dppd.dppd.", "..dpppppd..", "....ddd....", "....ddd...."],
                 'high': ["dd.........dd", "dppd.....dppd", ".dpppd.dpppd.", "..dpppppppd..", ".....dpd.....",
                          ".....ddd.....", ".....ddd....."],
                 'slip': ["dd.........dd", ".dppd...dppd.", "..dpppdpppd..", "....ddddd...."],
                 'tips': ["d.........dd", ".dpd...dppd."]},
          False: {'low': ["dd.dd", ".ddd."],
                  'rise': ["d.......d", ".dpd.dpd.", "..dpppd..", "...ddd..."],
                  'high': ["dd.......dd", ".dpd...dpd.", "..dppdppd..", "...dpppd...", "....ddd....", "....ddd...."],
                  'slip': ["d.......d", ".dpd.dpd.", "..ddddd.."],
                  'tips': ["d.......d", ".dpd..dd."]}}
FLUKE_COL = {'d': '#2A3652', 'p': '#D8DCE2'}


def lay_back(f, worth, x0, length, heights, wl, col, water_at, scale):
    """Fill a whale's back column by column down to just above the waterline, lit along its top (the sun is behind,
    to the right), and let the water lap over it in a soft pale line along the waterline and over both ends.
    Returns {column: top row}."""
    tops = {}
    cols = {}
    for x in range(int(math.floor(x0)) - 2, int(math.ceil(x0 + length)) + 3):
        u = (x + 0.5 - x0) / length
        h = heights(u)
        if h > 0.5:
            cols[x] = (u, h)
    if not cols:
        return tops
    for x, (u, h) in cols.items():
        n = max(1, int(round(h)))
        top = wl - n
        tops[x] = top
        slope = heights(u + 0.5 / length) - heights(u - 0.5 / length)
        for y in range(top, wl):
            j = y - top
            if j == 0:
                c = col['rim'] if slope < -0.45 else col['top']
            elif j == 1:
                c = col['lit']
            elif y == wl - 1 and n > 3:
                c = col['deep']
            else:
                c = col['body']
            f[(x, y)] = c
            worth[(x, y)] = 1
    x1, x2 = min(cols), max(cols)
    for x in range(x1 - 2, x2 + 3):                                    # the water lapping along and over the ends
        end = min(x - x1, x2 - x)
        if end >= 2:                                                   # along the middle: broken, soft
            a = 0.45 * smoothstep((noise(x, wl, 81) - 0.45) / 0.3)
        else:
            a = 0.55 if end >= 0 else 0.4 + 0.12 * end
        if a > 0.08:
            f[(x, wl)] = mix(water_at(x, wl), LAP, a)
        if 0 <= end <= 1 and (x, wl - 1) in f and x in cols:
            f[(x, wl - 1)] = mix(f[(x, wl - 1)], LAP, 0.45)
    return tops


def blowholes(f, x0, length, col, tops):
    """The blowholes: a dark notch on top of the head's lump, and a knob before it."""
    hx = int(math.floor(x0 + 0.12 * length))
    if hx in tops:
        f[(hx, tops[hx])] = col['hole']
    kx = hx - max(1, round(0.06 * length))
    if kx in tops:
        f[(kx, tops[kx])] = col['knob']


def mother(f, worth, L, P, water_at):
    W = L['mother']
    art = L is ART
    heights, head, fin, fl = mother_pose(W, P)
    if heights is None:
        return
    x0, length = W['x'], W['L']
    tops = lay_back(f, worth, x0, length, heights, W['wl'], WHALE, water_at, L['scale'])
    if head:
        blowholes(f, x0, length, WHALE, tops)
    if fin is not None:
        rows = FINS[art]['roll' if fin == 'roll' else 'up']
        fx = int(math.floor(x0 + (0.62 if fin == 'roll' else fin) * length))
        if fx in tops:
            pk.sprite(f, fx - 1, tops[fx] - len(rows), rows, {'f': WHALE['lit'], 'r': WHALE['rim']})
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    if ch != '.':
                        worth[(fx - 1 + i, tops[fx] - len(rows) + j)] = 1
    if fl:
        rows = FLUKES[art][fl]
        cx = int(round(x0 + FLUKE_AT * length))
        y0 = W['wl'] - len(rows)
        pk.sprite(f, cx - len(rows[0]) // 2, y0, rows, FLUKE_COL)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    worth[(cx - len(rows[0]) // 2 + i, y0 + j)] = 1
        for i in range(-2, 3):                                         # white water at the stock
            q = (cx + i, W['wl'])
            if q in f:
                f[q] = mix(f[q], FOAM[1], 0.75 if abs(i) < 2 else 0.4)
        if fl in ('high', 'slip'):                                     # water running off one side
            f[(cx + len(rows[0]) // 2 - 1, y0 + 2)] = FOAM[1]
    if P == 24 or P == 25:                                             # white water off the rising head
        for i in range(-2, 2):
            q = (int(x0) + i, W['wl'])
            if q in f:
                f[q] = mix(f[q], FOAM[1], 0.7 if i in (-1, 0) else 0.4)


# ---- the blow

def blow_alpha(L, P):
    """The blow's mist at pose P: {(x, y): alpha}. It rises over the last poses of the loop, stands at its height at
    pose 0 and drifts right as it thins."""
    W, B = L['mother'], L['blow']
    bx, by = W['x'] + 0.12 * W['L'] + 0.5, W['wl'] - surfaced(0.12, W['H']) - 0.6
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
    bx = W['x'] + 0.12 * W['L']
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


SPLASH = {18: (0.45, 0), 19: (0.85, 0), 20: (1.0, 0), 21: (1.0, 0), 22: (0.75, 1), 23: (0.5, 1), 24: (0.3, 2),
          25: (0.15, 3)}


def calf(f, worth, L, P, water_at):
    """The calf, a smaller arc partly behind its mother's flank: it rolls, lifts one long white flipper, and slaps it
    down."""
    W = L['calf']
    art = L is ART
    H, length = W['H'], W['L']
    x0 = L['mother']['x'] + W['at'] * L['mother']['L']
    roll = {14: 0.5, 15: 1.0, 16: 1.0, 17: 1.0, 18: 0.6, 19: 0.3}.get(P, 0.0)

    def h(u):
        return arc(u, 0.0, 1.0, H - 0.3 * roll) + 0.4 * bell(u, 0.12, 0.06) * (1 - roll) \
            + 0.6 * bell(u, 0.66, 0.05) * (1 - roll)
    tops = lay_back(f, worth, x0, length, h, W['wl'], CALF, water_at, L['scale'])
    if roll >= 0.5:                                                    # its pale flank shows as it rolls
        for x, top in tops.items():
            if top + 1 < W['wl'] - 1 and 0.2 < (x + 0.5 - x0) / length < 0.75:
                f[(x, W['wl'] - 1)] = '#B4C0D0'
    root = (int(x0 + 0.42 * length), W['wl'] - int(round(H - 0.3 * roll)))
    name = {14: 'stub', 15: 'up', 16: 'up', 17: 'tip'}.get(P)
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
    if not 11 <= P <= 24:
        return None
    strong = smoothstep((P - 10) / 2.0) * (1 - smoothstep((P - 15) / 9.0))
    return (W['x'] + FLUKE_AT * W['L'] + 0.5, W['wl'] + 0.5, 0.3 * W['L'], 1.6 * L['scale'], strong)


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
                c = mix(c, shade('hi_humpback_glitter', 4.0 + 6.0 * g), min(1.0, 0.45 + 1.4 * g))
            f[(x, y)] = c
    sea = dict(f)

    def water_at(x, y):
        return sea.get((x, y), f.get((x, y)))
    worth = {}
    birds(f, L, P)
    calf(f, worth, L, P, water_at)
    mother(f, worth, L, P, water_at)
    for q, a in blow_alpha(L, P).items():
        f[q] = mix(f[q], blow_colour(L, q[0], q[1], a), a)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'channel')


KEYS = [0, 7, 10, 13, 16, 24, 30, 43]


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
