"""riverboat-dusk: Riverboat, a design of the Louisiana series.

The picture. Dusk on the wide brown Mississippi off the New Orleans riverfront, seen from the water at a distance. A
big white sternwheel riverboat of our own glides across the panel from left to right: a white hull with a dark red
boot line, three tiers of white decks (the main deck, the boiler deck and the texas deck) with level railings and a
scalloped trim under each overhang, long rows of warm amber windows in bands of unlike width, a small pilot house on
top, and two tall black smokestacks with flared, feathered crowns standing just forward of it. At the stern the big
red paddlewheel turns in its churn of white water. Behind, across the river, the riverfront: long low wharf sheds on
the levee, dark clumps of trees and a few towers of the city with scattered lit windows, under a sky that runs from
deep violet overhead through plum and rose to a band of gold at the horizon. The river holds the gold of the sky in
long streaks near the far bank, the city's lights in broken columns and the boat's white decks and windows below
its waterline, mixed toward deep brown-violet. No name, number, flag, livery or lettering anywhere.

Something alive. The paddlewheel turns steadily, its boards climbing out of the water and dripping as they rise;
the churn and spray at its foot rise and fall with each board. Steam puffs from the stacks and drifts back. The wake
spreads behind the stern in a V of foam, the river's ripples slide past the hull, three gulls follow the wake,
gliding and banking, and lights along the riverfront come on one by one and later go out again.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the boat gliding, the wheel turning, the riverfront's lights half
on. The boat holds its place on the panel (the camera goes with it) while the water slides past; the wheel's boards
step a quarter of their spacing a pose (four poses a board, eight boards a loop); a puff leaves one stack or the other
every two poses; the gulls circle once; one by one six more lights come on along the shore and, late in the loop, go
out in the same order, so frame 0 finds them half on again.

How it is drawn. The boat is a side view in level bands, so decks and railings stay crisp: each deck is a bright
edge, a shaded scalloped trim under it, a band of windows, a railing (a light top rail over alternating balusters,
never an upright through a rail) and the next deck's edge. The paddlewheel is a drum seen from astern: its boards
are bands spaced by the drum's angle (closer near the top and the foot, as on a cylinder), supersampled so they
climb smoothly, their ends standing a pixel proud on the stern side, with the dark inside of the wheel between them
and the near ring and the shaft on the side toward the hull. The far water mirrors the bank as a darker band, so the
riverfront's lights show in it as short level dashes. The river is the sky's colour mixed
into la_river, with ripple streaks in pairs of rows that slide by whole pixels, one period a loop. The boat's
reflection is its own picture mirrored at the waterline, the cabins squashed, swayed in pairs of rows and mixed 60%
toward the deep water, under a pale line of wash along the hull. Steam is one field of soft puffs, dense at the
stacks and widening as it drifts.

The face. The clock and the date sit on the still violet sky in cream and apricot. Between x 10 and 54 the riverfront
stays below row 28 and every light that changes there is below row 28; the tall towers stand in the left-hand
column. The
stacks stand in the right-hand column (x 55-60), and there their steam rises and fades without drifting toward the
clock. The art version raises the stacks, puts towers across the skyline and a few lit clouds in the sky, and lets
the steam drift back over the decks.

Ramps: the series' la_ shared ramps (from french_quarter_rain.py), and this design's la_riverboat_white (the decks),
la_riverboat_red (the wheel and the boot line), la_riverboat_stack (the smokestacks), la_riverboat_city (the
riverfront's silhouettes) and la_riverboat_foam (spray, wash and steam).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'riverboat-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Riverboat", "category": "creative",
        "description": "A white sternwheel riverboat with lit windows and a turning red paddlewheel glides along the "
                       "Mississippi at dusk, steam from its stacks, the New Orleans riverfront lights behind. "
                       "#neworleans #riverboat #pixelart"}
# Cream clock and apricot date on the violet dusk sky.
TEXT = ('#FFF4DE', '#FFC88C')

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
    # the boat's white paint at dusk: violet in the deep shade, lilac on the walls facing us, cream where the gold
    # sky catches a deck's edge
    'la_riverboat_white': pk.make_ramp(['#281E56', '#54467E', '#9082AE', '#C6B6CC', '#ECD6D2', '#FFF4E6']),
    # the paddlewheel and the boot line: deep wine to a lit vermilion
    'la_riverboat_red': pk.make_ramp(['#2A0A22', '#5A1230', '#962038', '#CC3640', '#EE6650', '#FFA888']),
    # the smokestacks: near black with a violet cast, a rose-gold rim
    'la_riverboat_stack': pk.make_ramp(['#0A0A16', '#141628', '#20223A', '#34344E', '#6A5470', '#C88A7C']),
    # the riverfront's silhouettes, violet in the haze
    'la_riverboat_city': pk.make_ramp(['#120C2C', '#1E1644', '#2E2258', '#44346C', '#62487E', '#8C6A92']),
    # foam, spray and steam: lilac shade to a warm white
    'la_riverboat_foam': pk.make_ramp(['#5C5486', '#8C84AE', '#B8AECA', '#DCD0DA', '#F6EAE4', '#FFFAF2']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def still_fade(x, y, art):
    """1, or on the face 0 within the clock's still space (x 10-54 above row 28), fading in over two pixels."""
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 2, (y - 27) / 2 if y > 27 else 0))


# ---- the sky

HORIZON = 33          # the levee's foot; the river begins on the next row
GLOW_X = 22           # where the gold is strongest along the horizon


def sky_stops(art):
    def d(st):
        return ramp('la_dusk', st)
    if art:
        return [(0, d(1.8)), (6, d(2.6)), (13, d(3.4)), (18, d(4.0)), (22, d(4.8)), (25, d(5.6)), (27, d(6.4)),
                (29, d(7.2)), (31, d(8.6)), (33, d(10)), (63, d(10))]
    return [(0, d(2.0)), (8, d(2.9)), (16, d(3.6)), (25, d(4.3)), (26, d(5.0)), (27, d(5.8)), (28, d(6.6)),
            (29, d(7.4)), (31, d(8.8)), (33, d(10)), (63, d(10))]


def sky_colour(art, x, y):
    c = pk.stops_colour(sky_stops(art), y)
    # the gold is warmer and higher behind the city, off to the left of the boat
    if y > 22:
        d = abs(x - GLOW_X) / 40.0
        c = mix(c, ramp('la_gold', 7.6), 0.35 * max(0.0, 1 - d) * smoothstep((y - 22) / 11))
    return c


def clouds(im, art):
    """A few long thin clouds, their undersides lit rose and gold: the art version only."""
    if not art:
        return
    for cx, cy, w in ((12, 8, 10), (30, 17, 7), (56, 26, 6)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w - 2), int(cx + w) + 3):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.4) ** 2 + 0.7 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    lo = y >= cy
                    put(im, x, y, ramp('la_dusk', (5.0 if cy > 15 else 4.2) if lo else (3.4 if cy > 15 else 2.6)),
                        0.75)
    for x, y in ((31, 3), (48, 4), (20, 6), (59, 2), (8, 4), (3, 9)):
        put(im, x, y, '#A48CD8', 0.55)


# ---- the riverfront across the river

def _sheds(rnd, x0, x1, foot):
    """Long low wharf sheds along the levee: (left, width, height, gable)."""
    out, x = [], x0
    while x < x1:
        w = rnd.choice((7, 9, 11, 13))
        out.append((x, w, rnd.choice((2, 2, 3)), rnd.random() < 0.5))
        x += w + rnd.choice((0, 1, 2))
    return out


def towers(art):
    """The city's towers: (left, width, top row, crown). On the face only in the left-hand column."""
    if not art:
        return [(0, 4, 9, 'flat'), (5, 4, 15, 'step'), (44, 5, 26, 'flat'), (21, 3, 27, 'flat')]
    return [(1, 5, 12, 'step'), (7, 4, 18, 'flat'), (25, 5, 15, 'point'), (31, 4, 19, 'flat'),
            (36, 6, 13, 'step'), (43, 3, 20, 'flat')]


def tower_top(x, t):
    x0, w, top, crown = t
    if crown == 'step' and (x == x0 or x == x0 + w - 1):
        return top + 2
    if crown == 'point':
        u = abs(x + 0.5 - (x0 + w / 2)) / (w / 2)
        return top - int(round(3 * (1 - u)))
    return top


BASE_LIGHTS = []      # steady lights: (x, y, step)
STORY_LIGHTS = []     # lights that come on and go out once a loop: (x, y, on pose)


def lights_of(art):
    """The riverfront's lights, decided once a version: single warm dots, never two in a row within three pixels,
    each on a dark wall. Returns (steady, story)."""
    rnd = random.Random(31 if art else 17)
    cand = []
    for t in towers(art):
        x0, w, top, _ = t
        for y in range(top + 2, HORIZON - 3, 2):
            for x in range(x0 + 1, x0 + w - 1):
                cand.append((x, y))
    for x0, w, h, _ in _sheds(random.Random(5), -2, N + 2, HORIZON - 1):
        for x in range(x0 + 2, x0 + w - 1, 3):
            cand.append((x, HORIZON - 2))
    rnd.shuffle(cand)
    chosen = []
    for (x, y) in cand:
        if not 0 <= x < N:
            continue
        if not art and 10 <= x <= 54 and y < 28:
            continue
        if any(abs(y - v) <= 1 and abs(x - u) <= 3 for u, v in chosen):
            continue
        chosen.append((x, y))
        if len(chosen) >= (22 if art else 16):
            break
    steady = [(x, y, rnd.uniform(6.6, 8.4)) for x, y in chosen[:-6]]
    # the story's lights: those left, most of them low along the shore, coming on one by one
    story = [(x, y, 4 + 2 * i) for i, (x, y) in enumerate(sorted(chosen[-6:], key=lambda q: q[0]))]
    return steady, story


def light_level(on, b):
    """How lit a story light is at pose b: up over two poses from `on`, held, and down over two poses twelve poses
    after the last came on, in the same order."""
    off = on + 14
    up = smoothstep((b - on + 1) / 2.0)
    down = smoothstep((b - off + 1) / 2.0)
    return max(0.0, up - down)


def riverfront(im, art):
    """The far bank: towers behind, trees, the wharf sheds along the levee and the levee's edge, all in violet
    silhouette with a rim of gold along their tops. Lights are laid separately."""
    # towers
    for t in towers(art):
        x0, w, top, crown = t
        for x in range(x0, x0 + w):
            if not 0 <= x < N:
                continue
            tt = tower_top(x, t)
            for y in range(tt, HORIZON + 1):
                st = 2.9 + 0.5 * (x == x0) - 0.4 * (x == x0 + w - 1) + 0.3 * vnoise(x, y, 4, 3)
                st += 0.8 * smoothstep((y - 22) / 10)          # the haze of the glow low down
                put(im, x, y, ramp('la_riverboat_city', st))
            put(im, x, tt, ramp('la_riverboat_city', 5.0), 0.8)
    # trees: rounded clumps along the levee, unlike in size
    rnd = random.Random(12)
    x = -2
    while x < N + 2:
        r = rnd.uniform(2.0, 3.6)
        cx, cy = x + r, HORIZON - 3.2 - rnd.uniform(0, 1.6)
        if not art:
            cy = max(cy, 29.0 + r * 0.7) if 8 <= cx <= 56 else cy
        for y in range(int(cy - r - 1), HORIZON + 1):
            for xx in range(int(cx - r - 1), int(cx + r + 2)):
                u = math.hypot((xx + 0.5 - cx) / r, (y + 0.5 - cy) / (r * 0.8)) + 0.35 * (vnoise(xx, y, 2, 9) - 0.5)
                if u < 1 or y > cy:
                    if u < 1.0 or abs(xx + 0.5 - cx) < r * 0.9:
                        top = y < cy - r * 0.3
                        c = mix(ramp('la_cypress', 2.0 + (0.8 if top else 0)), ramp('la_riverboat_city', 2.6), 0.45)
                        put(im, xx, y, c)
        x += 2 * r + rnd.uniform(2, 8)
    # the wharf sheds along the levee
    for x0, w, h, gable in _sheds(random.Random(5), -2, N + 2, HORIZON - 1):
        for x in range(x0, x0 + w):
            if not 0 <= x < N:
                continue
            u = abs(x + 0.5 - (x0 + w / 2)) / (w / 2)
            top = HORIZON - 1 - h - (1 if gable and u < 0.4 else 0)
            for y in range(top, HORIZON + 1):
                put(im, x, y, ramp('la_riverboat_city', 2.4 + 0.4 * (y == top + 1)))
            put(im, x, top, ramp('la_riverboat_city', 4.4))
    # the levee's edge: a dark line at the river, a lighter wharf apron above it
    for x in range(N):
        put(im, x, HORIZON, ramp('la_riverboat_city', 0.6))
        put(im, x, HORIZON - 1, ramp('la_riverboat_city', 2.2), 0.6)


def lay_lights(im, art, b):
    steady, story = LIGHTS[art]
    for x, y, st in steady:
        put(im, x, y, ramp('la_window', st))
    for x, y, on in story:
        lv = light_level(on, b)
        if lv > 0:
            put(im, x, y, ramp('la_window', 8.0), lv)


# ---- the river

def water_base(art, x, y):
    """The river's still colour: near the bank it holds the gold of the horizon; toward us, the brown silt with the
    violet of the higher sky in it."""
    t = (y - HORIZON - 1) / (N - HORIZON - 2)
    t = min(1.0, max(0.0, t))
    silt = ramp('la_river', 6.3 - 1.7 * t)
    sky = sky_colour(art, x, int(round(HORIZON - 1 - 30 * t ** 0.7)))
    c = mix(silt, sky, 0.55 - 0.25 * t)
    # the gold path under the glow, broad and soft near the bank
    d = abs(x - GLOW_X) / (14 + 26 * t)
    return mix(c, ramp('la_gold', 7.4 - 2.4 * t), 0.6 * max(0.0, 1 - d) ** 1.4 * (1 - t) ** 1.0)


# ripple streaks: thin level dashes, one pattern a row P pixels wide, sliding P pixels a loop toward the stern (left);
# a dash's row has a darker trough under part of it, so each ripple has a lit face and a shaded back

def _ripples():
    out = {}
    for y in range(HORIZON + 1, N):
        depth = (y - HORIZON) / (N - HORIZON)
        P = 16 if depth < 0.3 else 32
        rnd = random.Random(y * 7 + 1)
        row = np.zeros(P)
        x = rnd.uniform(0, P)
        for i in range(1 if P == 16 else 2):
            ln = rnd.randint(2, 3 + int(5 * depth))
            st = rnd.uniform(0.6, 1.0)
            for j in range(ln):
                row[int(x + j) % P] = st * (0.6 if j in (0, ln - 1) else 1.0)
            x += P / (1 if P == 16 else 2) + rnd.uniform(-3, 3)
        out[y] = (P, row)
    return out


RIPPLES = _ripples()


def ripple(x, y, b):
    P, row = RIPPLES[y]
    s = (P * b) // BEATS
    return row[(x + s) % P]


_MIRROR = {}


def bank_mirror(art):
    """The sky and the riverfront as they stand, mixed toward the river's silt, for the far water's reflection."""
    if art not in _MIRROR:
        im = back(art).copy()
        silt = arr(ramp('la_river', 3.0))
        _MIRROR[art] = im + (silt - im) * 0.25
    return _MIRROR[art]


def river(im, art, b):
    for y in range(HORIZON + 1, N):
        depth = (y - HORIZON) / (N - HORIZON)
        lit = arr(mix(ramp('la_gold', 7.6 - 1.8 * depth), ramp('la_dusk', 6.4), 0.25 + 0.3 * depth))
        dark = arr(mix(ramp('la_river', 2.0), ramp('la_dusk', 2.0), 0.3))
        for x in range(N):
            c = arr(water_base(art, x, y))
            j = y - HORIZON
            if j <= 12:
                # the far bank mirrored, squashed, mixed into the water: a darker band with the towers in it
                sy = HORIZON - j * 1.4
                y0 = int(sy)
                m = bank_mirror(art)
                src = (m[y0, x] + m[min(N - 1, y0 + 1), x]) / 2
                c = c + (src - c) * 0.4 * (1 - j / 13)
                # the glow's gold lies over it, broad and soft under the brightest sky
                g = max(0.0, 1 - abs(x - GLOW_X) / (14 + 2 * j)) ** 1.4
                c = c + (arr(ramp('la_gold', 7.6)) - c) * 0.35 * g * (1 - j / 16)
            r = ripple(x, y, b)
            # a dash brighter under the glow; the trough is the dash of the row above, darkened
            g = max(0.0, 1 - abs(x - GLOW_X) / (16 + 30 * depth))
            if r > 0:
                c = c + (lit - c) * r * (0.32 + 0.35 * g - 0.1 * depth)
            elif y > HORIZON + 1 and ripple(x - 1, y - 1, b) > 0:
                c = c + (dark - c) * 0.22
            im[y, x] = c


def light_columns(im, art, b):
    """The riverfront's lights broken into short level dashes on the far water, below each light; the dashes hold
    still and the ripple's brightness moves over them."""
    steady, story = LIGHTS[art]
    for x, y, st in [(x, y, 1.0) for x, y, _ in steady] + [(x, y, light_level(on, b)) for x, y, on in story]:
        if st <= 0:
            continue
        for j in range(1, 9):
            yy = HORIZON + j
            if noise_dash(x, yy) < 0.35:
                continue
            r = max(0.0, ripple(x, yy, b))
            a = st * (0.9 - 0.08 * j) * (0.5 + 0.5 * min(1.0, r))
            put(im, x, yy, ramp('la_window', 8.4), a)
            if j > 3 and noise_dash(x + 1, yy) > 0.6:
                put(im, x + 1, yy, ramp('la_window', 7.4), a * 0.6)


def noise_dash(x, y):
    return pk.noise(x, y, 77)


# ---- the boat, in level bands (both versions the same; only the stacks' height differs)

STERN = 25            # the transom's column
WL = 55               # the first row of water under the hull
STACKS = (55, 59)     # each stack's left column; each is two wide


def stack_top(art):
    return 16 if art else 19


# each band: (row, x0, x1, kind)
BANDS = [
    (34, 44, 52, 'edge'),           # the pilot house's roof
    (35, 45, 51, 'pilot'),          # its glass
    (36, 45, 51, 'wall'),
    (37, 32, 57, 'edge'),           # the texas deck's roof
    (38, 33, 56, 'texas'),          # its small cabin windows
    (39, 33, 56, 'wall'),
    (40, 24, 61, 'edge'),           # the hurricane deck's edge
    (41, 25, 60, 'trim'),           # the scalloped trim in the overhang's shade
    (42, 26, 59, 'win'),            # the boiler deck's windows, two rows tall
    (43, 26, 59, 'win'),
    (44, 25, 60, 'rail'),           # its railing's top
    (45, 25, 60, 'post'),           # and its balusters
    (46, 24, 62, 'edge'),           # the boiler deck's edge
    (47, 25, 61, 'trim'),
    (48, 26, 57, 'win2'),           # the main deck's windows
    (49, 26, 57, 'win2'),
    (50, 25, 62, 'post'),           # the main deck's balusters
    (51, 23, 63, 'edge'),           # the main deck's edge
    (52, 24, 62, 'hull'),
    (53, 24, 61, 'hull'),
    (54, 25, 59, 'boot'),
]
# railings round the hurricane deck, outside the texas cabin: (row, x0, x1, kind)
RAILS = [(38, 25, 31, 'rail'), (39, 25, 31, 'post'), (38, 58, 61, 'rail'), (39, 58, 61, 'post')]


def _windows(seed, x0, x1, widths, gap=(1, 1, 2)):
    """A band of lit windows of unlike widths: [(x, width, step)]."""
    rnd = random.Random(seed)
    out, x = [], x0
    while x < x1:
        w = rnd.choice(widths)
        w = min(w, x1 - x + 1)
        if w >= 2:
            out.append((x, w, rnd.uniform(6.8, 8.6)))
        x += w + rnd.choice(gap)
    return out


WIN_BOILER = _windows(4, 27, 58, (3, 3, 4, 5))
WIN_MAIN = _windows(8, 27, 56, (2, 3, 4, 6))
WIN_TEXAS = [(x, 1, 7.4 + 0.3 * (i % 3)) for i, x in enumerate(range(34, 56, 3)) if x not in (46, 49)]


def boat_band(im, row, x0, x1, kind):
    W = 'la_riverboat_white'
    for x in range(x0, x1 + 1):
        if not 0 <= x < N:
            continue
        end = x in (x0, x1)
        if kind == 'edge':
            put(im, x, row, ramp(W, 9.3 - (0.8 if end else 0)))
        elif kind == 'wall':
            put(im, x, row, ramp(W, 6.6))
        elif kind == 'trim':
            put(im, x, row, ramp(W, 3.2 if (x % 3) else 5.2))
        elif kind == 'rail':
            put(im, x, row, ramp(W, 8.2))
        elif kind == 'post':
            put(im, x, row, ramp(W, 7.8 if x % 2 == 0 else 5.0))
        elif kind == 'hull':
            put(im, x, row, ramp(W, 7.0 - 0.8 * (row - 52)))
        elif kind == 'boot':
            put(im, x, row, ramp('la_riverboat_red', 2.2))
        elif kind in ('win', 'win2'):
            put(im, x, row, ramp(W, 6.0))      # the wall between windows
        elif kind == 'texas':
            put(im, x, row, ramp(W, 6.6))
        elif kind == 'pilot':
            put(im, x, row, ramp(W, 6.4) if end else ramp('la_window', 5.6))


def boat(im, art):
    """The boat's hull, decks, windows and stacks: everything but the wheel, which turns."""
    W = 'la_riverboat_white'
    for row, x0, x1, kind in BANDS + RAILS:
        boat_band(im, row, x0, x1, kind)
    for x, w, st in WIN_BOILER:
        for i in range(w):
            put(im, x + i, 42, ramp('la_window', st + 0.6))
            put(im, x + i, 43, ramp('la_window', st - 0.4))
    for x, w, st in WIN_MAIN:
        for i in range(w):
            put(im, x + i, 48, ramp('la_window', st + 0.3))
            put(im, x + i, 49, ramp('la_window', st - 0.8))
    for x, _, st in WIN_TEXAS:
        put(im, x, 38, ramp('la_window', st))
    # the open foredeck under the boiler deck: dark, with the far rail
    for x in range(58, 62):
        for y in (48, 49):
            put(im, x, y, mix(ramp(W, 3.6 + 0.6 * (y == 49)), ramp('la_lamp', 2.0), 0.25))
    # the bow: the hull's raked stem
    for y, xe in ((52, 62), (53, 61), (54, 59)):
        put(im, xe + 1, y, ramp(W, 5.0), 0.5)
    # the stern: the transom's edge in shade
    for y in range(46, 55):
        put(im, STERN - 1, y, ramp(W, 3.0), 0.7)
    # the stacks
    top = stack_top(art)
    for sx in STACKS:
        foot = 39 if sx < 58 else 39
        for y in range(top + 2, foot + 1):
            put(im, sx, y, ramp('la_riverboat_stack', 4.6))      # the rim toward the gold
            put(im, sx + 1, y, ramp('la_riverboat_stack', 1.4))
        # a gold band below the crown
        put(im, sx, top + 3, ramp('la_carnival_gold', 5.0))
        put(im, sx + 1, top + 3, ramp('la_carnival_gold', 3.0))
        # the flared crown, its feathered tips
        for i, st in ((-1, 3.0), (0, 4.8), (1, 2.0), (2, 1.2)):
            put(im, sx + i, top + 1, ramp('la_riverboat_stack', st))
        for i, st in ((-1, 3.4), (0, 4.4), (1, 2.6), (2, 1.6)):
            put(im, sx + i, top, ramp('la_riverboat_stack', st), 0.85 if i in (-1, 2) else 1.0)
        put(im, sx - 1, top - 1, ramp('la_riverboat_stack', 3.6), 0.5)
        put(im, sx + 2, top - 1, ramp('la_riverboat_stack', 1.8), 0.5)
    # a small lamp at the jackstaff's foot, steady: the bow's white light
    put(im, 62, 50, ramp('la_lamp', 9.0))


# ---- the paddlewheel: a drum seen from astern, its boards climbing out of the water

WHEEL_C = (18.5, 48.5)
WHEEL_R = (6.0, 8.0)
BOARDS = 16               # boards round the drum
TURN = 8                  # boards that pass a point in a loop: four poses a board


def wheel_at(fx, fy, b):
    """The wheel's colour at the continuous point (fx, fy) at pose b, or None."""
    cx, cy = WHEEL_C
    rx, ry = WHEEL_R
    u, v = (fx - cx) / rx, (fy - cy) / ry
    if u * u + v * v > 1:
        # the boards' ends stand a little proud of the drum on its stern side
        if u < 0 and (u * rx + 1.1 * math.sqrt(max(0.0, 1 - v * v))) ** 2 / rx ** 2 + v * v <= 1 and abs(v) < 0.92:
            ang = math.asin(max(-1.0, min(1.0, v)))
            ph = (-ang / (2 * math.pi) * BOARDS + TURN * b / BEATS) % 1.0
            if ph < 0.5:
                return ramp('la_riverboat_red', 4.2 + 1.4 * math.cos(ang))
        return None
    # the near ring and the shaft, on the side toward the hull
    rcx = cx + rx - 2.2
    ru = (fx - rcx) / 1.8
    ring = ru * ru + v * v
    if 0.62 < ring <= 1.0 and fx > cx:
        return ramp('la_riverboat_red', 2.6 + 1.6 * max(0.0, -v))
    if abs(fy - cy) < 0.5 and rcx - 1.4 < fx < rcx + 1.0:
        return ramp('la_riverboat_stack', 2.0)
    if ring <= 0.62:
        return ramp('la_riverboat_red', 1.4)      # the ring's dark inside, between its arms
    # the boards: spaced by the drum's angle, moving up its face; between them the wheel's dark inside shows
    ang = math.asin(max(-1.0, min(1.0, v)))
    ph = (-ang / (2 * math.pi) * BOARDS + TURN * b / BEATS) % 1.0
    edge = 0.55 + 0.45 * math.cos(ang)           # the middle of the face is lit, top and foot turn away
    left = smoothstep((fx - (cx - rx)) / 2.5)
    if ph < 0.5:
        return ramp('la_riverboat_red', 3.6 + 2.4 * edge * (0.6 + 0.4 * left) + (0.9 if ph < 0.16 else 0))
    return ramp('la_riverboat_red', 1.0 + 0.9 * edge)


_SUB = (0.125, 0.375, 0.625, 0.875)


def wheel(im, b):
    cx, cy = WHEEL_C
    rx, ry = WHEEL_R
    for y in range(int(cy - ry) - 1, WL):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            acc, cnt = np.zeros(3), 0
            for sy in _SUB:
                for sx in _SUB:
                    c = wheel_at(x + sx, y + sy, b)
                    if c is not None:
                        acc += arr(c)
                        cnt += 1
            if cnt:
                im[y, x] = im[y, x] + (acc / cnt - im[y, x]) * (cnt / 16)
    # the beams that carry the wheel from the hull
    for x in range(int(cx + rx - 2), STERN):
        put(im, x, 41, ramp('la_riverboat_white', 3.4))
        put(im, x, int(cy), ramp('la_riverboat_stack', 2.4), 0.8)
    for y in range(int(cy - ry), int(cy)):
        put(im, STERN - 1, y, ramp('la_riverboat_white', 3.0), 0.5)


# ---- water at the stern: drips off the rising boards, the churn, and the wake

def drips(im, b):
    """Water running off the boards as they climb the stern face: short streaks falling a row a pose just astern of
    the wheel, four rows apart, so each pixel is lit one pose in four."""
    cx, cy = WHEEL_C
    rx, ry = WHEEL_R
    for col, off, y0 in ((cx - rx - 0.6, 0, cy - 4), (cx - rx - 1.8, 2, cy - 1)):
        x = int(col)
        for y in range(int(y0), WL - 1):
            if (y - b - off) % 4 == 0:
                put(im, x, y, ramp('la_riverboat_foam', 8.4), 0.8)
                put(im, x, y - 1, ramp('la_riverboat_foam', 6.4), 0.4)


def churn(im, b, art):
    """The white water at the wheel's foot: a mound that swells as each board comes out and settles between, a
    froth that streams astern, and spray thrown up behind it."""
    cx, cy = WHEEL_C
    rx, _ = WHEEL_R
    sw = 0.5 + 0.5 * math.cos(2 * math.pi * TURN * b / BEATS)      # one swell a board
    for y in range(WL - 3, WL + 3):
        for x in range(0, int(cx + rx) + 3):
            dx = (x + 0.5 - (cx - 1.0)) / (rx + 3.5)
            dy = (y + 0.5 - (WL - 0.2)) / (1.6 + 0.6 * sw)
            u = dx * dx + dy * dy + 0.5 * (vnoise(x * 1.3 + 2 * b, y * 1.6, 1.8, 5) - 0.5)
            if u < 1:
                a = min(1.0, (1 - u) * 2.2) * (0.9 if y < WL else 0.75)
                st = 8.6 if y < WL else 6.6
                put(im, x, y, ramp('la_riverboat_foam', st), a)
    # spray: a soft fan above the churn, astern of the wheel, rising and falling with each board
    for y in range(WL - 8, WL - 1):
        for x in range(int(cx - rx - 5), int(cx - rx + 2)):
            hgt = 3.5 + 3.0 * sw
            h = (WL - 1 - y) / hgt
            w = (cx - rx + 1.5 - x) / 5.0
            if 0 <= h < 1 and 0 <= w < 1:
                n = vnoise(x * 1.7, y * 1.7 + 0.0, 1.5, 7)
                a = (1 - h) ** 1.2 * (1 - w) ** 0.8 * (0.45 + 0.55 * n) * 0.95
                put(im, x, y, ramp('la_riverboat_foam', 8.0), a)


def wake(im, b):
    """The wake astern: two arms of foam spreading in a V from the churn, their broken dashes carried outward a
    pixel a pose, and a pale wash streaming back along the hull from the bow."""
    cx, cy = WHEEL_C
    rx, _ = WHEEL_R
    sx, sy = cx - rx + 0.5, WL + 0.2
    for arm, slope in ((0, -0.18), (1, 0.42)):
        for i in range(0, 40):
            x = sx - i
            if x < -1:
                break
            y = sy + slope * i + (0.6 * arm)
            # dashes 5 long, 3 apart, moving outward along the arm: period 8 px, 8 px in 8 poses... one per pose
            ph = (i - b) % 8
            if ph >= 5:
                continue
            fade = max(0.0, 1 - i / (26 if arm == 0 else 32))
            st = 8.4 - 0.2 * i
            a = fade * (0.95 if ph in (1, 2, 3) else 0.5)
            put(im, int(math.floor(x)), int(math.floor(y)), ramp('la_riverboat_foam', st), a)
    # the wash along the hull: brightest at the bow, sliding astern a pixel a pose
    for x in range(STERN, 63):
        ph = (x + b) % 6
        a = (0.35 + 0.4 * (x - STERN) / 38) * (0.9 if ph < 4 else 0.35)
        put(im, x, WL, ramp('la_riverboat_foam', 7.2), a)
    put(im, 62, WL - 1, ramp('la_riverboat_foam', 8.0), 0.6)
    put(im, 63, WL, ramp('la_riverboat_foam', 8.0), 0.7)


# ---- the boat's reflection

def reflection(im, src, art, b):
    """Below the waterline: the boat mirrored at WL, the hull near 1:1 and the cabins squashed, one colour per pair of
    rows, each pair swayed by its own ripple, mixed 60% toward the deep water so it never reads as more boat."""
    for y in range(WL + 1, N):
        j = y - WL
        sy = WL - 1 - (j if j <= 3 else 3 + (j - 3) * 2.2)
        sy0 = int(math.floor(sy))
        pair = (y - WL - 1) // 2
        sway = int(round(1.2 * math.sin(2 * math.pi * (b / BEATS * 2 + pair * 0.37))))
        for x in range(N):
            sxx = min(N - 1, max(0, x + sway))
            if not (STERN - 14 <= sxx <= 63):
                continue
            c = (src[sy0, sxx] + src[min(N - 1, sy0 + 1), sxx]) / 2 if 0 <= sy0 < N - 1 else None
            if c is None:
                continue
            here = im[y, x].copy()
            deep = arr(mix(ramp('la_river', 3.8), ramp('la_dusk', 3.6), 0.35))
            # lit windows keep more of their colour; pale paint is mixed down hard
            warm = max(0.0, min(1.0, (c[0] - c[2]) / 90.0))      # lit windows keep more of their colour
            refl = c + (deep - c) * (0.6 - 0.25 * warm)
            a = max(0.0, 0.85 - 0.06 * j)
            if ripple(x, y, b) > 0:
                a *= 0.55                                     # a ripple's lit face breaks the mirror
            im[y, x] = here + (refl - here) * a


# ---- steam from the stacks

def steam(im, b, art):
    """Soft puffs from the stacks, one every two poses from each stack by turns; together they make one column,
    dense at the crowns and widening as it rises. In the art version it drifts back over the decks; on the face it
    rises in the right-hand column and fades before it reaches the clock's side."""
    top = stack_top(art)
    field = {}
    for born in range(0, BEATS, 2):
        a = (b - born) % BEATS
        sx = STACKS[(born // 2) % 2] + 0.9
        life = 22 if art else 16
        if a > life:
            continue
        if art:
            cx = sx - 0.9 * a - 0.02 * a * a
            cy = top - 1.0 - 0.55 * a + 0.012 * a * a
        else:
            cx = sx + 0.12 * a
            cy = top - 1.0 - 0.95 * a
        r = 1.3 + 0.17 * a
        st = 0.95 * (1 - a / (life + 1)) * min(1.0, 0.55 + 0.45 * a)
        for y in range(int(cy - r - 2), int(cy + r + 3)):
            for x in range(int(cx - r - 2), int(cx + r + 3)):
                u = math.hypot((x + 0.5 - cx) / (r * 1.25), (y + 0.5 - cy) / r)
                u += 0.6 * (vnoise((x - cx) * 1.3 + 7 * born, (y - cy) * 1.3, 1.6, 17) - 0.5)
                al = st * max(0.0, min(1.0, (1.0 - u) * 2.0))
                if al > field.get((x, y), (0, 0))[0]:
                    field[(x, y)] = (al, (y + 0.5 - cy) / r)
    for (x, y), (al, low) in field.items():
        c = ramp('la_riverboat_foam', 9.2 - 3.6 * smoothstep(low * 1.1 + 0.3))
        put(im, x, y, c, min(0.85, al) * still_fade(x, y, art))


# ---- gulls in the wake

GULL = {
    'v': ['GG..G', '..GG.'],
    'a': ['.GGG.', 'G...G'],
}
GULL_TONE = '#E8DCEA'


def gulls(im, b, art):
    paths = [  # centre x, centre y, radius x, radius y, phase, pose offset
        (6.0, 37.0, 2.0, 1.4, 0.0, 0),
        (13.0, 31.0, 2.5, 1.0, 0.4, 1),
        (4.0, 46.0, 2.0, 1.2, 0.7, 2),
    ]
    if art:
        paths[1] = (14.0, 28.0, 3.0, 1.5, 0.4, 1)
    for cx, cy, rx, ry, ph, po in paths:
        gb = (b + po) // 2 * 2 - po          # each gull moves every second pose, by turns
        a = 2 * math.pi * (gb / BEATS + ph)
        x, y = int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a)))
        pose = 'v' if ((gb + po) // 4) % 2 == 0 else 'a'
        for j, row in enumerate(GULL[pose]):
            for i, ch in enumerate(row):
                if ch == 'G':
                    put(im, x - 2 + i, y - 1 + j, GULL_TONE)


# ---- a frame

LIGHTS = {False: lights_of(False), True: lights_of(True)}
_BACK = {}


def back(art):
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        for y in range(N):
            for x in range(N):
                im[y, x] = arr(sky_colour(art, x, y))
        clouds(im, art)
        riverfront(im, art)
        _BACK[art] = im
    return _BACK[art].copy()


def frame(k, art):
    b = beat(k)
    im = back(art)
    lay_lights(im, art, b)
    river(im, art, b)
    light_columns(im, art, b)
    boat(im, art)
    wheel(im, b)
    src = im.copy()
    reflection(im, src, art, b)
    wake(im, b)
    drips(im, b)
    churn(im, b, art)
    steam(im, b, art)
    gulls(im, b, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame(k, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'riverboat')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
