"""spoonbills: Roseate Spoonbills, a design of the Louisiana series.

The picture. Sunrise over a wide, flat coastal marsh on the Gulf coast of Louisiana. The sun has just cleared a low
far line of marsh trees in soft rounded clumps; the sky runs from lilac overhead through rose and peach to gold at
the horizon. Below it the marsh lies open and level: long low islands of golden-green grass far off with bright
channels between them, a broad still pool in the middle distance holding the gold of the sky and the sun's broken
path, and near us a bank of cordgrass dark against the light, its blade tips catching the sun. A light mist lies
along the far marsh. A small group of roseate spoonbills wades in the pool, seen whole and at a distance: pink
bodies, a deeper rose on the wings and a carmine patch at the shoulder, white necks, pale greenish bald heads, long
flat bills widening to a spoon at the tip, long pink legs. No sign, name, flag or lettering.

Something alive. The spoonbills feed, heads down, sweeping their bills side to side through the shallows, each at
its own pace, rings spreading from where they feed. The nearest lifts its head and looks round, then feeds again.
The one on the right walks slowly on out of the picture. A newcomer flies in low over the marsh from the left, its
neck stretched out before it (spoonbills fly with the neck straight, unlike herons), beats and glides, raises its
wings, drops its legs and lands with a small splash where the other one stood, then settles and begins to feed. The
mist drifts along the far marsh, and the light on the water warms a little and settles.

The story, once a loop (48 frames at 200 ms), in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the group feeding, the sun just up. Poses 4-19 the right-hand
bird walks out; 6-14 the near bird lifts its head, looks round and feeds again; 11-21 the newcomer flies in; 22-23
it lands with a splash in the walker's place; 24-26 it settles, and from 27 it feeds as the walker did at frame 0.

How it is drawn. The sky, the far trees, the sun and the marsh are painted once; the water mirrors the sky about
the far shore's foot and is mixed toward a fixed gold-to-rose ramp, darker toward us, with the sun's path in fixed
level dashes. The birds are hand-drawn sprites (feeding with the head at three places of the sweep, head raised,
head turned, walking legs, flight with the wings up, level and down, flaring, touching down), mirrored for
direction and never rotated, laid at whole pixels, each with a short soft reflection. The mist is a veil that
thickens and thins once a loop at each pixel, moving along the marsh. Everything changes on the beat.

The face. The clock and the date sit on the still sunrise sky in the series' ink navy and plum. Between x 10 and 54
nothing changes above row 28: the birds, the flight, the mist and the warming light all stay below it. The art
version also lets the sky's glow warm with the light.

Ramps: the series' la_ shared ramps (from french_quarter_rain.py), and this design's la_spoon_pink, la_spoon_rose,
la_spoon_white, la_spoon_head, la_spoon_bill, la_spoon_leg, la_spoon_tail (the birds), la_spoon_water (the sunrise
mirrored in the marsh), la_spoon_grass (the marsh grass) and la_spoon_mist.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, vnoise  # noqa: E402

SLUG = 'spoonbills'
FRAMES, SPEED = 48, 200
META = {"title": "Roseate Spoonbills", "category": "nature",
        "description": "Roseate spoonbills sweep their bills through a coastal Louisiana marsh at sunrise, pink "
                       "against the gold water, as another flies in to join them. #louisiana #spoonbills #pixelart"}
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared, from french_quarter_rain.py)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_wet': pk.make_ramp(['#0E0C24', '#1A1838', '#2A2850', '#3E3C66', '#5E5A84', '#8E88A8']),
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- this design's own

pk.register_ramps({
    # the spoonbill's body: plum-rose shade, bright pink, a pale pink lit back
    'la_spoon_pink': pk.make_ramp(['#5A1A40', '#9A3A64', '#E0709A', '#FF96B8', '#FFC4D6', '#FFECF0']),
    # the deeper rose of the wing and the carmine shoulder
    'la_spoon_rose': pk.make_ramp(['#3A0A26', '#6E1438', '#AA2450', '#D8406A', '#F4708C', '#FFA8B4']),
    # the white neck: lilac in shade, cream in the sun
    'la_spoon_white': pk.make_ramp(['#5E4E72', '#9A8CAA', '#D2C8D2', '#F6EEE6', '#FFFCF4']),
    # the bald head: pale greenish buff
    'la_spoon_head': pk.make_ramp(['#4E5A3C', '#7E8C60', '#B0C088', '#D4E0A8', '#F0F6D8']),
    # the bill: grey-green, a little warm at the spoon
    'la_spoon_bill': pk.make_ramp(['#302E2A', '#4E5040', '#767A5C', '#A0A27E', '#CACAA8']),
    # the legs: deep rose-red
    'la_spoon_leg': pk.make_ramp(['#3E1024', '#6C1E38', '#A63650', '#D85E70', '#FF96A0']),
    # the tawny tail
    'la_spoon_tail': pk.make_ramp(['#6A3020', '#B06030', '#EE9C4C', '#FFC87C', '#FFF0C0']),
    # the sunrise mirrored in the marsh: deep plum-brown, bronze, amber, gold, a pale gold glare
    'la_spoon_water': pk.make_ramp(['#2E1E30', '#5A3840', '#8E5C48', '#C0864A', '#E4AC58', '#FAD07E',
                                    '#FFF0C4']),
    # marsh grass against the sunrise: violet-black, olive, golden green, sunlit straw
    'la_spoon_grass': pk.make_ramp(['#1C1826', '#36302C', '#5C5830', '#8E8A3C', '#C4B45A', '#F2DC8E']),
    # the mist: rose in shade, peach-cream in the light
    'la_spoon_mist': pk.make_ramp(['#B48CA8', '#DCAEB8', '#FCD4C8', '#FFEEDC', '#FFFAF0']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((c if isinstance(c, np.ndarray) else col(c)) - im[y, x]) * min(1.0, a)


# ---- the sky

HORIZON = 33          # the far trees' foot; the marsh begins on the next row
SUN = (46.0, 30.2, 3.6)


def sky_stops(art):
    if art:
        return [(0, '#5E5294'), (7, '#7E66A2'), (13, '#A6769E'), (19, '#D8909A'), (24, '#EEA88E'),
                (28, '#F8BC88'), (31, '#FCCC90'), (33, '#FFDAA0'), (63, '#FFDAA0')]
    return [(0, '#9284BA'), (7, '#A48ABA'), (13, '#C292B0'), (19, '#E09EA0'), (24, '#F0B090'),
            (28, '#F8C088'), (31, '#FCD090'), (33, '#FFDCA0'), (63, '#FFDCA0')]


def sky_colour(art, x, y, warm=0.0):
    c = col(pk.stops_colour(sky_stops(art), y))
    sx, sy, _ = SUN
    d = math.hypot((x - sx) / 24.0, (y - sy) / 10.0)
    if d < 1:
        c = c + (ramp('la_gold', 8.6) - c) * (0.55 + 0.3 * warm) * (1 - d) ** 2.0
    return c


def clouds(im, art, warm):
    """Long thin clouds of the art version: lilac above, lit rose and gold beneath by the low sun."""
    if not art:
        return
    for cx, cy, w, seed in ((24, 9, 14, 3), (52, 15, 9, 5), (10, 20, 7, 7)):
        for y in range(cy - 2, cy + 3):
            for x in range(int(cx - w - 3), int(cx + w) + 4):
                u = ((x - cx) / w) ** 2 + ((y + 0.5 - cy) / (0.8 + 0.9 * vnoise(x, 0.5, 4, seed + 1))) ** 2 \
                    + 1.1 * (vnoise(x, y * 2, 2.5, seed) - 0.5)
                if u < 1 and 0 <= x < N:
                    lo = y >= cy
                    c = ramp('la_dusk', 5.0 + 0.06 * cy) if not lo else ramp('la_dusk', 6.4 + 0.06 * cy)
                    if lo:
                        near_sun = max(0.0, 1 - math.hypot(x - SUN[0], y - SUN[1]) / 40.0)
                        c = c + (ramp('la_gold', 8.0) - c) * (0.25 + 0.4 * near_sun + 0.15 * warm)
                    put(im, x, y, c, 0.6 * min(1.0, (1 - u) * 2.5))


def sun(im):
    sx, sy, r = SUN
    for y in range(int(sy - r - 1), HORIZON + 1):
        for x in range(int(sx - r - 1), int(sx + r + 2)):
            d = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            a = max(0.0, min(1.0, r + 0.5 - d))
            put(im, x, y, ramp('la_gold', 10.0 - 0.9 * max(0.0, (d - r * 0.5) / r)), a)


def far_trees():
    """The far line of marsh trees: low soft rounded clumps of unlike width and height, hazed violet, paler toward
    the sun. Returns {(x, y): (colour, alpha)}."""
    tops = np.full(N, HORIZON + 0.6)
    rnd = random.Random(12)
    x = rnd.uniform(-3, 2)
    while x < N + 4:
        w, h = rnd.uniform(2.0, 4.6), rnd.uniform(1.2, 3.6)
        if 38 <= x <= 54:
            h *= 0.7                                  # lower before the sun, so it shows clear
        for xx in range(int(x - w - 1), int(x + w + 2)):
            if 0 <= xx < N:
                u = (xx + 0.5 - x) / w
                if abs(u) < 1:
                    tops[xx] = min(tops[xx], HORIZON + 0.4 - h * math.sqrt(1 - u * u))
        x += rnd.uniform(3.0, 7.0)
    out = {}
    sx = SUN[0]
    for x in range(N):
        glow = max(0.0, 1 - abs(x - sx) / 22.0)
        for y in range(int(tops[x]), HORIZON + 1):
            a = max(0.0, min(1.0, y + 1 - tops[x]))
            c = ramp('la_dusk', 3.0 + 1.4 * glow + 0.3 * (y - tops[x] < 1))
            c = c + (ramp('la_cypress', 1.4) - c) * 0.25
            out[(x, y)] = (c, a)
    return out


# ---- the marsh

ISLANDS = [
    # (x0, x1, top row, rows): long low strips of grass far off, and a spit nearer on each side
    (-3, 13, 35, 2), (17, 31, 34, 1), (24, 41, 36, 1), (50, 67, 35, 2), (5, 22, 38, 1), (36, 47, 38, 1),
    (-3, 7, 44, 3), (57, 67, 41, 2),
]


def island_cover(x, y):
    """How much of (x, y) is grass of an island, and whether it is the island's lit top row."""
    for i, (x0, x1, top, rows) in enumerate(ISLANDS):
        if not top <= y < top + rows:
            continue
        # ragged, tapering ends: each row a little shorter than the one under it
        lift = top + rows - 1 - y
        e0 = x0 + 1.5 * lift + 2.0 * vnoise(y * 3 + i, 0.5, 1.5, 51 + i)
        e1 = x1 - 1.5 * lift - 2.0 * vnoise(y * 3 + i, 2.5, 1.5, 61 + i)
        a = max(0.0, min(1.0, min(x + 1 - e0, e1 - x)))
        if a > 0:
            return a, y == top
    return 0.0, False


# the near bank's cordgrass: blades in loose clusters of unlike height, (x, height, lean)
def _blades():
    rnd = random.Random(37)
    out = []
    for x in range(N):
        dense = vnoise(x, 0.5, 4.0, 71)
        if rnd.random() < 0.15 + 0.6 * dense:
            h = 1.5 + 4.0 * dense * rnd.uniform(0.5, 1.0) + (3.0 if x < 4 or x > 60 else 0.0)
            out.append((x, h, rnd.choice((-1, -1, 0, 1, 1)) * rnd.uniform(0.5, 1.8)))
    return out


BLADES = _blades()
NEAR = 59             # the near bank's top row


def near_top(x):
    """The near bank's top edge at column x: a soft rolling line."""
    return NEAR + 0.4 - 1.4 * vnoise(x, 0.5, 5.0, 21) - 0.8 * vnoise(x, 2.5, 2.0, 22)


def water_base(art, x, y, warm):
    """The pool's colour: the sky mirrored about the far shore's foot, mixed toward a fixed gold-to-amber ramp,
    deeper toward us."""
    j = y - HORIZON
    t = min(1.0, max(0.0, j / (N - HORIZON - 1)))
    src = sky_colour(art, x, max(0, HORIZON - j))
    fixed = ramp('la_spoon_water', 6.8 - 4.4 * t + 0.4 * warm)
    return src + (fixed - src) * (0.8 + 0.15 * t)


def sun_path():
    """The sun's path on the water: thin, level, broken dashes under the sun, a little wider toward us, fixed."""
    out = {}
    sx = SUN[0]
    rnd = random.Random(4)
    for y in range(HORIZON + 1, NEAR):
        j = y - HORIZON
        st = max(0.0, 1.0 - j / 30.0)
        n = 1 if j < 4 else rnd.choice((1, 1, 2))
        for _ in range(n):
            if j > 2 and rnd.random() < 0.45:
                continue
            h = 0.8 + 0.09 * j + rnd.uniform(-0.3, 0.6)
            off = rnd.uniform(-1.0, 1.0) * (0.6 + 0.12 * j)
            for x in range(int(sx - h - 2 + off), int(sx + h + 3 + off)):
                a = max(0.0, min(1.0, h + 0.5 - abs(x + 0.5 - sx - off)))
                if a > 0.05:
                    out[(x, y)] = max(out.get((x, y), 0.0), a * (0.4 + 0.55 * st))
    return out


SUN_PATH = sun_path()


def marsh(art, warm):
    """The still marsh below the horizon, without the birds: water, islands, the near bank."""
    im = np.zeros((N, N, 3))
    for y in range(HORIZON + 1, N):
        for x in range(N):
            im[y, x] = water_base(art, x, y, warm)
    # the far trees' mirror: a dark soft band under them, and the sun's mirror under the sun
    for y in range(HORIZON + 1, HORIZON + 4):
        for x in range(N):
            a = 0.35 * (1 - (y - HORIZON - 1) / 3.0)
            put(im, x, y, ramp('la_dusk', 3.4 + 1.2 * max(0.0, 1 - abs(x - SUN[0]) / 22.0)), a)
    for (x, y), a in SUN_PATH.items():
        if 0 <= x < N:
            put(im, x, y, ramp('la_spoon_water', 9.4 - 0.08 * (y - HORIZON) + 0.3 * warm), a)
    # the islands: golden-green grass, its top lit, a dark line where it meets the water
    for y in range(HORIZON + 1, NEAR):
        for x in range(N):
            a, lit = island_cover(x, y)
            if a > 0:
                far = y < 40
                st = (4.8 if lit else 3.4) + 0.6 * (vnoise(x, y, 3.0, 55) - 0.5)
                c = ramp('la_spoon_grass', st)
                if far:
                    c = c + (ramp('la_spoon_mist', 2.0) - c) * 0.22
                put(im, x, y, c, a)
                if island_cover(x, y + 1)[0] <= 0:
                    put(im, x, y + 1, ramp('la_spoon_water', 3.0), 0.55 * a)
    # the near bank: dark against the light, its top lit, tufts of cordgrass standing out of it
    for x in range(N):
        t = near_top(x)
        for y in range(int(t), N):
            a = max(0.0, min(1.0, y + 1 - t))
            st = 2.0 + 0.9 * vnoise(x, y, 2.5, 25) - 0.25 * (y - t)
            put(im, x, y, ramp('la_spoon_grass', max(0.5, st)), a)
        put(im, x, int(t), ramp('la_spoon_grass', 4.2), 0.6 * max(0.0, min(1.0, int(t) + 1 - t)))
    for (cx, h, lean) in BLADES:
        base = int(near_top(cx)) + 1
        pts = pk.line(cx, base, cx + lean, base - h)
        for q, (x, y) in enumerate(pts):
            tip = q >= len(pts) - 2 and h > 3
            put(im, x, y, ramp('la_spoon_grass', 4.4 if tip else 2.0 + 0.5 * (q > 2)))
    return im


# ---- the mist: a veil along the far marsh, thickening and thinning once a loop at each pixel, drifting right

def mist_alpha(x, y, b):
    band = max(0.0, 1 - abs(y - 36.5) / 4.0) ** 1.3
    low = 0.5 * max(0.0, 1 - abs(y - 46.0) / 2.5) ** 1.5
    base = (0.42 * band + 0.18 * low) * (0.45 + 0.55 * vnoise(x * 0.6, y * 2.0, 4.0, 41))
    if base <= 0.01:
        return 0.0
    ph = x / 48.0 + 0.25 * vnoise(x, y, 6.0, 42)
    return base * (0.55 + 0.45 * math.cos(2 * math.pi * (b / BEATS - ph)))


# ---- the spoonbills: hand-drawn sprites facing left, mirrored for the other way, never rotated
#
# Legend: p lit back, P body, R wing, r carmine shoulder, T tawny tail, W white neck, w its shade, H bald head,
# S bill, s the spoon (a step deeper), b the bill under water (laid half-mixed into the water), L near leg, l far leg.

BODY = ['.........ppp....',
        '.......ppPPPPp..',
        '......rrRRPPPPT.',
        '.......PRRRPPT..',
        '.........PPP....']
LEGS = {'stand': ['..........L.l...',
                  '..........L.l...',
                  '..........L.l...'],
        'step': ['..........L.l...',
                 '.........L..l...',
                 '.........L...l..'],
        'step2': ['..........Ll....',
                  '..........L.l...',
                  '...........Ll...']}
HEADS = {
    # head raised, the bill held level, the spoon at its tip
    'look': ['.....HH.........',
             'sSSSSHH.........',
             'ss....Ww........',
             '......Ww........',
             '.......Ww.......'],
    # head raised high, the bill tilted up: looking round
    'up': ['..sSS...........',
           '....SHH.........',
           '.....HH.........',
           '......Ww........',
           '.......Ww.......'],
    # half raised: the bill angled down
    'half': ['................',
             '................',
             '...HH...........',
             '.sSHHWw.........',
             'ss...WWw........'],
}
# feeding: the neck reaches down to the water and the head sweeps through it; rows 5-12 (12 is the water row)
FEEDS = {
    'a': ['......Ww........',
          '.....Ww.........',
          '....Ww..........',
          '...W............',
          '..HH............',
          '..HH............',
          '.sS.............',
          '.bb.............'],
    'b': ['......Ww........',
          '......Ww........',
          '.....Ww.........',
          '.....W..........',
          '....HH..........',
          '....HH..........',
          '....sS..........',
          '....bb..........'],
    'c': ['......Ww........',
          '......Ww........',
          '......Ww........',
          '......W.........',
          '......HH........',
          '......HH........',
          '.......Ss.......',
          '.......bb.......'],
}
ANCHOR = (11, 12)     # the water row under the legs' middle


def wader(head, legs='stand'):
    """A wading spoonbill's rows: 0-4 the raised head (or empty), 4-8 the body, 9-11 the legs, 12 the water row
    (only the bill under water is drawn there)."""
    g = [list('.' * 16) for _ in range(13)]

    def lay(rows, y0):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    g[y0 + j][i] = ch
    lay(BODY, 4)
    lay(LEGS[legs], 9)
    if head in HEADS:
        lay(HEADS[head], 0)
    else:
        lay(FEEDS[head], 5)
    return [''.join(r) for r in g]


# flight: facing left, the neck stretched out and the bill straight ahead, the legs trailing; anchor at the body
FLIGHT = {
    'glide': (['.....H....pppp.......',
               'sSSSHHWWWPPPPPPPTLLL.',
               's.......rrRRRRRRqq...',
               '..........rRRRRRRqq..',
               '.............RRRqq...'], (11, 1)),
    'down': (['.....H....pppp......',
              'sSSSHHWWWPPPPPPTLLL.',
              's........rRRRP......',
              '.........rRRRR......',
              '..........rRRRq.....',
              '...........RRRq.....',
              '............RRq.....',
              '.............q......'], (11, 1)),
    'up': (['..............qq....',
            '............RRq.....',
            '..........rRRRq.....',
            '.....H...rRRRp......',
            'sSSSHHWWWPPPPPPTLLL.',
            's.........PPPP......'], (11, 4)),
    # flaring to land: the body tilted up, the wings raised, the legs swung down and forward
    'flare': (['............R...',
               '..........RRR...',
               '.........rRRR...',
               '..HH....rRRRR...',
               'sSHHWW.pPPPPPT..',
               's....WWPPPPPP...',
               '..........PP....',
               '.........LL.....',
               '........LL......',
               '.......LL.......'], (9, 10)),
}
# touching down: standing, the wings still up over the back
TOUCH_WINGS = ['..........RR....',
               '.........RRRR...',
               '........rRRRR...',
               '........rRRR....']


def touch(raise_=True):
    g = [list(r) for r in wader('look')]
    rows = TOUCH_WINGS if raise_ else TOUCH_WINGS[2:]
    y0 = 4 - len(rows) + 1
    extra = max(0, -y0)
    g = [list('.' * 16) for _ in range(extra)] + g
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                g[y0 + extra + j][i] = ch
    return [''.join(r) for r in g], (ANCHOR[0], ANCHOR[1] + extra)


def legend():
    return {'p': ramp('la_spoon_pink', 7.0), 'P': ramp('la_spoon_pink', 5.4), 'R': ramp('la_spoon_rose', 6.2),
            'r': ramp('la_spoon_rose', 3.2), 'q': ramp('la_spoon_pink', 7.6), 'T': ramp('la_spoon_tail', 6.0), 'W': ramp('la_spoon_white', 8.6),
            'w': ramp('la_spoon_white', 6.4), 'H': ramp('la_spoon_head', 7.0), 'S': ramp('la_spoon_bill', 5.6),
            's': ramp('la_spoon_bill', 4.0), 'b': ramp('la_spoon_bill', 3.4), 'L': ramp('la_spoon_leg', 5.4),
            'l': ramp('la_spoon_leg', 3.6)}


def lay_sprite(im, rows, anchor, x, y, facing, reflect=False, water=None):
    """Lay a sprite with its anchor at (x, y). facing -1: left (as drawn), +1: right (mirrored). With reflect, a
    short soft mirror of what stands above row y is laid in the water first."""
    leg = legend()
    ax, ay = anchor
    w = len(rows[0])

    def place(i, j):
        dx = i - ax
        return (x + dx if facing < 0 else x - dx), y - ay + j

    if reflect:
        cells = {}
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in leg and ch != 'b':
                    px, py = place(i, j)
                    cells[(px, py)] = leg[ch]
        for (px, py), c in cells.items():
            depth = y - 1 - py                    # rows above the waterline
            if depth < 0 or depth > 6:
                continue
            ry = y + depth
            if not (0 <= px < N and 0 <= ry < N):
                continue
            under = im[ry, px]
            mixed = c + (under - c) * 0.55
            put(im, px, ry, mixed, 0.65 * (1 - depth / 8.0))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch not in leg:
                continue
            px, py = place(i, j)
            put(im, px, py, leg[ch], 0.55 if ch == 'b' else 1.0)
    return w


# ---- the story

# each wading bird: its place (the water row under its legs), its facing, and its phase in the sweep
BIRDS = {
    'far_left': dict(x=20, y=41, face=-1, phase=0),
    'far_mid': dict(x=33, y=40, face=1, phase=3),
    'near_left': dict(x=8, y=56, face=1, phase=5),
    'near': dict(x=29, y=57, face=1, phase=2),
    'walker': dict(x=52, y=52, face=1, phase=6),
}
SWEEP = 'abcb'


def sweep(b, phase):
    """The head's place in the sweep at pose b: one place every two poses, a full sweep every eight."""
    return SWEEP[((b + phase) // 2) % 4]


def stepping(b, phase):
    return 'step' if ((b + phase) // 2) % 4 == 1 else 'stand'


def wader_at(name, b):
    """(rows, anchor, x, y, facing) of a wading bird at pose b, or None when out of the picture."""
    s = BIRDS[name]
    x, y, face, ph = s['x'], s['y'], s['face'], s['phase']
    if name == 'walker':
        # feeds, then walks on to the right one pixel a pose and out of the picture
        if b <= 3:
            return wader(sweep(b, ph), 'stand'), ANCHOR, x, y, face
        if b <= 19:
            legs = 'step' if b % 2 else 'step2'
            return wader(sweep(b, ph), legs), ANCHOR, x + (b - 3), y, face
        return None
    if name == 'near':
        # lifts its head, looks round, and feeds again
        seq = {6: 'half', 7: 'look', 8: 'look', 9: 'up', 10: 'up', 11: 'look', 12: 'look', 13: 'look',
               14: 'half'}
        if b in seq:
            return wader(seq[b], 'stand'), ANCHOR, x, y, face
        return wader(sweep(b, ph), stepping(b, ph)), ANCHOR, x, y, face
    return wader(sweep(b, ph), stepping(b, ph)), ANCHOR, x, y, face


def newcomer_at(b):
    """The newcomer: flies in from the left (facing right), flares, lands where the walker stood and feeds."""
    w = BIRDS['walker']
    path = {
        11: ('up', -14, 43), 12: ('down', -8, 43), 13: ('up', -2, 43), 14: ('down', 4, 43),
        15: ('glide', 10, 43), 16: ('glide', 16, 43), 17: ('glide', 22, 43), 18: ('glide', 28, 43),
        19: ('glide', 34, 43), 20: ('glide', 39, 44),
    }
    if b in path:
        pose, x, y = path[b]
        rows, anchor = FLIGHT[pose]
        return rows, anchor, x, y, 1, False
    if b == 21:
        rows, anchor = FLIGHT['flare']
        return rows, anchor, 45, 50, 1, False
    if b == 22:
        rows, anchor = FLIGHT['flare']
        return rows, anchor, 49, 52, 1, False
    if b == 23:
        rows, anchor = touch(True)
        return rows, anchor, w['x'], w['y'], 1, True
    if b == 24:
        rows, anchor = touch(False)
        return rows, anchor, w['x'], w['y'], 1, True
    if b in (25, 26):
        return wader('look'), ANCHOR, w['x'], w['y'], 1, True
    if b >= 27:
        return wader(sweep(b - BEATS, w['phase']), 'stand'), ANCHOR, w['x'], w['y'], 1, True
    return None


def ring(im, cx, cy, age, strength=1.0, span=6):
    """A ripple: a flat ellipse widening over `span` poses, strongest at its near and far arcs."""
    if age < 0 or age >= span:
        return
    r = 1.2 + 0.9 * age
    st = strength * (1 - age / span)
    for y in range(int(cy - r) - 1, int(cy + r) + 2):
        for x in range(int(cx - 3 * r) - 1, int(cx + 3 * r) + 2):
            ex, ey = (x + 0.5 - cx) / 2.6, (y + 0.5 - cy) / 0.8
            d = math.hypot(ex, ey)
            a = max(0.0, 1 - abs(d - r) * 1.4)
            if a > 0.05:
                across = abs(ey) / max(0.5, d)
                put(im, x, y, ramp('la_spoon_water', 8.6), 0.55 * a * st * (0.3 + 0.7 * across))


def bill_spot(name, b):
    """Where a feeding bird's bill meets the water at pose b (for its ripples), or None."""
    st = wader_at(name, b)
    if not st and name == 'walker' and b >= 27:
        st = newcomer_at(b)[:5]            # the newcomer feeding in the walker's place
    if not st:
        return None
    rows, anchor, x, y, face = st
    for i, ch in enumerate(rows[12]):
        if ch == 'b':
            dx = i - anchor[0]
            return (x + dx if face < 0 else x - dx) + 0.5 * -face, y
    return None


def splash(im, b):
    """The landing: drops thrown up and out low over three poses, falling back; a ring spreading after."""
    w = BIRDS['walker']
    x, y = w['x'], w['y']
    age = b - 23
    drops = [(-4, 0.8), (-2, 3.0), (3, 1.9), (5, 0.4), (1, 4.2)]
    if 0 <= age <= 2:
        for dx, h in drops:
            lift = h * (1.0, 0.8, 0.3)[age]
            spread = 1.0 + 0.35 * age
            px, py = int(round(x + dx * spread)), int(round(y - lift))
            put(im, px, py, ramp('la_spoon_mist', 9.0), (0.9, 0.7, 0.45)[age])
    ring(im, x, y + 0.5, b - 23, 1.0, 8)


def light(b):
    """How far the light has warmed at pose b: a little, and back by the loop's end."""
    return pk.hold(b, BEATS, (4, 14), (22, 31))


# ---- a frame

_STATIC = {}


def statics(art):
    if art not in _STATIC:
        _STATIC[art] = dict(trees=far_trees())
    return _STATIC[art]


def frame(b, art):
    S = statics(art)
    warm = light(b)
    im = marsh(art, warm)
    for y in range(HORIZON + 1):
        for x in range(N):
            im[y, x] = sky_colour(art, x, y, warm if art else 0.0)
    clouds(im, art, warm)
    sun(im)
    for (x, y), (c, a) in S['trees'].items():
        put(im, x, y, c, a)
    # mist over the far marsh, before the birds
    for y in range(HORIZON - 1, 50):
        for x in range(N):
            a = mist_alpha(x, y, b)
            if a > 0.01:
                put(im, x, y, ramp('la_spoon_mist', 7.0 + 0.8 * warm), a)
    # ripples where the birds feed, each bird at its own phase
    for name in BIRDS:
        for back in range(0, 6):
            bb = b - back
            if (bb + BIRDS[name]['phase']) % 6 == 0:
                spot = bill_spot(name, bb % BEATS)
                if spot:
                    ring(im, spot[0], spot[1] + 0.5, back, 0.8)
    splash(im, b)
    # the birds, far to near
    order = sorted(BIRDS, key=lambda n: BIRDS[n]['y'])
    newcomer = newcomer_at(b)
    for name in order:
        st = wader_at(name, b)
        if st:
            rows, anchor, x, y, face = st
            lay_sprite(im, rows, anchor, x, y, face, reflect=True)
        if name == 'walker' and newcomer:
            rows, anchor, x, y, face, refl = newcomer
            lay_sprite(im, rows, anchor, x, y, face, reflect=refl)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {b: np.clip(frame(b, art), 0, 255).round() for b in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'marsh')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sunrise': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
