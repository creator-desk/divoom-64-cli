"""gamelan: Gamelan, the last of Music III: Summer Festival. A village music pavilion in a garden at golden dusk,
after warm rain: an open timber pavilion with a steep thatched roof, slim posts and a low stone base, and through
it a deep blue-green garden with palms and a frangipani tree in flower. The instruments are the subject. Two
bronze gongs with raised bosses, a great one and a smaller one, hang by cords from a carved wooden frame. Before
them stands a row of small kettle gongs on a low gilded rack, and in front of that a metallophone: a row of bronze
keys over a red case carved with a plain gilded leaf vine, its two ends curling up. A plain glass lamp under the
eave lights the bronze from the right. Two small players in plain shirts sit at their instruments, one from behind
at the metallophone and one from the side at the great gong, a padded mallet in hand.

The story, once a loop (48 frames on the shared beat of three, 32 moments): frame 0 shows everything at rest and
gleaming, the gong's mallet poised. A ripple of struck notes runs along the metallophone, key by key, and back
along the kettle gongs. Then the mallet draws back and swings to the great gong's boss: the gong sways a pixel and
back, and a slow shimmer of light travels once round its rim and fades. A frangipani flower spins down at one side
during the ripple and another at the other side while the gong rings. Then the garden is quiet again.

How it keeps calm: everything steps on the shared beat (two frames that may change, one that holds), and struck
light swells over one moment and fades over four. On the face the thatched roof stands behind the clock, dark and
still, and nothing at x 10-54 above row 28 changes.
"""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_kit as sk  # noqa: E402
from stage_kit import N, rgb, hexc, stops_colour, make_ramp  # noqa: E402

SLUG = 'gamelan'
FRAMES = 48
SPEED = 200
STEPS = 32                          # the beat's distinct moments in a loop
META = {"title": "Gamelan", "category": "creative",
        "description": "Bronze gongs, kettle gongs and a carved metallophone shimmer in an open thatched pavilion at "
                       "dusk while frangipani flowers fall. #gamelan #music #pixelart"}

# The dusk over the garden, top to bottom as (row, colour): deep blue-green to jade to a low gold.
SKY = [(0, '#0E3346'), (10, '#15505A'), (20, '#2E7468'), (28, '#6E9A70'), (38, '#C8B068')]

RAMPS = {name: make_ramp(keys, 21) for name, keys in {
    'bronze': ['#24100E', '#6A3014', '#B86E24', '#EEB24A', '#FFF4C4'],
    'wood': ['#180E10', '#3C2018', '#6E3E22', '#A86C36', '#E4AE66'],
    'thatch': ['#120E14', '#2A1C1E', '#4C3428', '#8E6838', '#E2B466'],
    'red': ['#26080E', '#5E1018', '#A42420', '#D84A2C', '#FF9A5C'],
    'gold': ['#4A2410', '#8A5418', '#CC9028', '#F6CC54', '#FFF6C0'],
    'leaf': ['#04141C', '#0A2A30', '#14483F', '#2E6E4C', '#86A860'],
    'stone': ['#141E28', '#2C3C42', '#566460', '#94947A', '#E0CC9A'],
    'skin': ['#2A1216', '#5E2E22', '#9A5E3A', '#CE9058', '#FAD098'],
    'cream': ['#3A2E3C', '#7E6C68', '#BEA888', '#F2DEB4', '#FFFBE8'],
    'blue': ['#0A1230', '#162858', '#2A4C8A', '#5482BE', '#A8D0E8'],
    'hair': ['#0C0A12', '#1A141A', '#30222A', '#5E4034', '#A87848'],
}.items()}


def tau(k):
    """The shared beat: two frames that may change, then one that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def col(h):
    return np.array(rgb(h), float) / 255.0


def hx(c):
    return hexc(np.clip(c, 0, 1) * 255)


def tone(ramp, step):
    """A ramp's colour at a step from 0 to 10, in half steps."""
    return col(RAMPS[ramp][int(max(0, min(20, math.floor(2 * step + .5))))])


def put(im, x, y, c, a=1.0):
    x, y = int(math.floor(x)), int(math.floor(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + np.asarray(c) * a


def spr(im, rows, x, y, legend):
    """A character grid with its top left at (x, y); legend: {char: (ramp, step)}."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x + i, y + j, tone(*legend[ch]))


def hash01(*a):
    v = math.sin(sum(q * w for q, w in zip(a, (12.9898, 78.233, 37.719)))) * 43758.5453
    return v - math.floor(v)


# ---- where things stand, for each version

LAYOUT = {
    False: dict(
        ridge=(1, 13, 50), eave=24, posts=(3, 60), lamp=(61, 28),
        beam=(28, 7, 51), great=(37, 38, 7.5, 2.4), small=(25, 36, 5.5, 1.8), tree=(13, 46, 30),
        kettles=dict(x=13, y=47, n=6, w=6, size='s'), rack=(51, 11, 49),
        keys=dict(x=14, y=54, n=11, w=4, h=2), case=(56, 60, 10, 60), floor=61,
        gonger=(51, 34), player=(0, 46), boards=45),
    True: dict(
        ridge=(-4, 12, 50), eave=9, posts=(1, 61), lamp=(57, 14),
        beam=(13, 4, 53), great=(38, 27, 10.5, 3.3), small=(22, 24, 7.5, 2.4), tree=(10, 41, 18),
        kettles=dict(x=11, y=39, n=6, w=7, size='l'), rack=(45, 11, 56),
        keys=dict(x=16, y=49, n=11, w=4, h=3), case=(52, 59, 11, 62), floor=60,
        gonger=(52, 24), player=(0, 41), boards=39),
}


# ---- the story, on the 32 moments of a loop

KEY_START, KEY_PACE = 2, .6          # the ripple along the keys, left to right
POT_START, POT_PACE = 9, 1.0         # then back along the kettle gongs, right to left
STRIKE = 17                          # the mallet meets the great gong


def struck(s):
    """The light on a struck thing s moments after the stroke: up in one, down over four."""
    if s < 0 or s >= 5:
        return 0.0
    return (.6, 1.0, .66, .34, .12)[int(s)]


def key_light(t, i):
    return struck(t - (KEY_START + math.floor(i * KEY_PACE)))


def pot_light(t, i, n):
    return struck(t - (POT_START + math.floor((n - 1 - i) * POT_PACE)))


def sway(t):
    """The great gong's sway in pixels: pushed away from the mallet, back, and once more."""
    s = t - STRIKE
    return -1 if 1 <= s <= 2 or 5 <= s <= 6 else 0


def shimmer(t):
    """The light running round the rim: (angle, strength), or None."""
    s = t - STRIKE
    if not 0 <= s <= 12:
        return None
    return -.5 - s * .5, min(1.0, .5 + s * .5) * min(1.0, (13 - s) / 5)


# ---- the garden and the pavilion

def garden(art):
    """The dusk sky with its low gold, dark rounded trees, and the palms beyond the pavilion."""
    lay = LAYOUT[art]
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(stops_colour(SKY, y))
    # far trees: rounded clumps in two depths, seen under the roof and beside it
    hy = lay['eave'] + (9 if art else 8)
    for d, (dy, st) in enumerate(((0, 4.2), (5, 2.8), (12, 1.8))):
        for x in range(N):
            top = hy + dy + 2.2 * math.sin(x * .23 + d * 2.1) + 1.5 * math.sin(x * .61 + d * 1.3)
            for y in range(max(0, int(top)), N):
                depth = y - top
                im[y, x] = tone('leaf', st + (.9 if depth < 1.2 else 0) - min(1.2, depth * .06))
    return im


PALM = ['...gg...gg..',
        '..gddg.gddg.',
        '.gd..gGg..dg',
        '.d.gggGgg..d',
        '..gd..Tdgg..',
        '.gd...T..dg.',
        '.d....T...d.',
        '......T.....',
        '.....T......',
        '.....T......',
        '.....T......',
        '....TT......',
        '....T.......',
        '....T.......',
        '....T.......',
        '....T.......']


def palm(im, x, y):
    """A palm in the garden: a thin leaning trunk under arching fronds, its top left at (x, y)."""
    spr(im, PALM, x, y, {'g': ('leaf', 6), 'G': ('leaf', 7), 'd': ('leaf', 3.6), 'T': ('wood', 3)})


OPEN_FLOWER = ['.cc..', 'ccycc', 'cyygs', '.ccs.', '.cg..']


def blossoms(im, spots):
    """Frangipani at the ends of a bough: broad cream petals round an off-centre yellow heart, dark leaves behind."""
    lg = {'c': ('cream', 8.6), 'y': ('gold', 7), 'g': ('gold', 8.4), 's': ('cream', 6)}
    for x, y, kind in spots:
        rows = OPEN_FLOWER if kind == 0 else ['.cc.', 'cygc', '.ccs'] if kind == 1 else ['cc', 'yc']
        spr(im, rows, x, y, lg)


def tree(im, art):
    """A frangipani tree in the garden, seen through the pavilion: a blunt forking trunk, leaves, cream flowers."""
    x, foot, top = LAYOUT[art]['tree']
    for (xa, ya), (xb, yb) in (((x - 1, foot), (x - 1, top + 9)), ((x - 1, top + 10), (x - 3, top + 4)),
                               ((x - 1, top + 9), (x + 3, top + 5))):
        for p in sk.line(xa, ya, xb, yb):
            put(im, *p, tone('wood', 5.4))
            put(im, p[0] + 1, p[1], tone('wood', 3.4))
    for cx, cy, rx, ry in ((x - 2, top + 3, 3.6, 2.4), (x + 3, top + 4, 3.2, 2.2), (x, top + 1, 3, 1.8)):
        for j in range(int(cy - ry), int(cy + ry) + 2):
            for i in range(int(cx - rx), int(cx + rx) + 2):
                e = ((i - cx) / rx) ** 2 + ((j - cy) / ry) ** 2
                if e <= 1:
                    put(im, i, j, tone('leaf', 6.8 if j < cy - .4 * ry else 5.4 if j < cy + .5 * ry else 4))
    for i, j in ((-4, 2), (1, 0), (3, 4)):
        spr(im, ['.c.', 'cyc', 'cc.'], x + i, top + j, {'c': ('cream', 7.4), 'y': ('gold', 6.4)})


def frangipani(im, art):
    """The frangipani's bough, reaching in at the left from outside the picture."""
    boughs = [((-1, 25), (3, 18), (7, 13)), ((1, 21), (1, 12), (3, 5))] if not art else \
             [((-1, 8), (3, 5), (7, 1)), ((-1, 3), (1, 1), (3, -2))]
    for pts in boughs:
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            for p in sk.line(xa, ya, xb, yb):
                put(im, *p, tone('wood', 3.4))
    leaves = [(5, 11, 1), (1, 3, -1), (5, 5, 1), (0, 13, -1), (2, 21, 1)] if not art else \
             [(6, 1, 1), (4, 7, 1), (0, 5, 1)]
    for x, y, d in leaves:
        for q in range(4):
            put(im, x + d * q, y + q * .6, tone('leaf', 5.2 - q * .4))
            put(im, x + d * q, y + q * .6 + 1, tone('leaf', 3))
    blossoms(im, [(5, 8, 0), (0, 14, 1), (1, 1, 0), (0, 22, 2)] if not art else [(0, 0, 0), (6, 0, 2), (2, 5, 1)])


def roof(im, art):
    """The steep thatched roof: strands fanning down from a plain ridge, and a thick trimmed eave lit from under."""
    top, xl, xr = LAYOUT[art]['ridge']
    eave = LAYOUT[art]['eave']
    for y in range(0, eave):
        u = (y - top) / (eave - top)
        if u < 0:
            continue
        flare = u + .10 * math.sin(math.pi * u) * -1
        a, b = xl - flare * (xl + 3), xr + flare * (N + 2 - xr)
        for x in range(N):
            if not a <= x + .5 <= b:
                continue
            s = (x + .5 - a) / (b - a)
            strand = int(s * 30)
            st = 3.0 + 1.0 * (hash01(strand, 3) - .5) + .5 * (hash01(strand, y // 5 + (strand % 3), 7) - .5)
            st -= .5 * abs(s - .62)
            if x + .5 - a < 1.2:
                st = 4.6
            elif b - x - .5 < 1.2:
                st = 5.4
            if y <= top + 1:
                st = 4.6 if y == top else 3.6
            put(im, x, y, tone('thatch', st))
    for x in range(N):                                            # the eave's cut edge, ragged by a row
        n = 2 + (hash01(x // 2, 5) > .55)
        warm = 1.6 * max(0, 1 - abs(x - LAYOUT[art]['lamp'][0]) / 34)
        for j in range(n):
            st = (5.2, 4.2, 2.8)[j] + warm + .8 * (hash01(x, 9) - .5)
            put(im, x, eave + j, tone('thatch', st))


def posts(im, art):
    lay = LAYOUT[art]
    for x in lay['posts']:
        for y in range(lay['eave'] + 2, lay['floor']):
            put(im, x, y, tone('wood', 3.6))
            put(im, x + 1, y, tone('wood', 6.2))


def boards(im, art):
    """The pavilion's plank floor, seen low from the front: the players and the frame stand on it."""
    y0 = LAYOUT[art]['boards']
    for y in range(y0, LAYOUT[art]['floor']):
        for x in range(LAYOUT[art]['posts'][0], LAYOUT[art]['posts'][1] + 2):
            put(im, x, y, tone('wood', (4.8 if y == y0 else 2.3) + 1.5 * max(0, 1 - abs(x - 50) / 36)
                               - (.5 if (y - y0) % 3 == 2 else 0)))


def lamp(im, art):
    """A plain glass lamp on a short cord, and the warm pool it makes in the dusk behind."""
    x, y = LAYOUT[art]['lamp']
    for j in range(N):
        for i in range(N):
            d = math.hypot(i - x, (j - y - 3) * 1.1)
            if d < 22 and j > LAYOUT[art]['eave'] + 1:
                im[j, i] = im[j, i] + col('#FFA850') * .34 * (1 - d / 22) ** 2
    spr(im, ['.k.', 'kkk', 'ywy', 'wWw', 'ywy', '.k.'], x - 1, y - 1,
        {'k': ('wood', 2), 'y': ('gold', 7.6), 'w': ('gold', 9), 'W': ('cream', 10)})


LYING = {False: [(17, 61), (44, 62)], True: [(24, 61), (49, 60)]}


def base(im, art):
    """The low stone base, wet from the rain, with a lit lip, and flowers lying on it."""
    y0 = LAYOUT[art]['floor']
    for y in range(y0, N):
        for x in range(N):
            joint = y > y0 and (x + (5 if y % 2 else 0)) % 13 == 0
            st = (6.6 if y == y0 else 4.2 - .3 * (y - y0)) + 1.2 * max(0, 1 - abs(x - 46) / 40) - (1.0 if joint else 0)
            put(im, x, y, tone('stone', st + .6 * (hash01(x // 3, y) - .5)))
    for x, y in LYING[art]:
        spr(im, ['.cc', 'cyc'], x, y, {'c': ('cream', 8), 'y': ('gold', 7)})


# ---- the instruments

def gong(im, cx, cy, r, boss, t=None, beam_y=0, dx=0, dim=0.0):
    """A hanging bronze gong: a dark edge, a turned rim, a plate that shades from the lamp's side and carries two
    soft opposed sheens as worked metal does, and a raised boss lit on its own right shoulder."""
    lx, ly = .72, -.69                                            # towards the lamp
    hang = r * .62
    for s in (-1, 1):                                             # the cords, from the beam to the rim
        for p in sk.line(round(cx + s * hang), beam_y, round(cx + dx + s * hang * .92), int(cy - r * .72)):
            put(im, *p, tone('red', 6))
    run = shimmer(t) if t is not None else None
    ring = .8 * run[1] if run else 0.0                            # the whole gong a little brighter as it rings
    cx += dx
    for y in range(int(cy - r) - 2, int(cy + r) + 3):
        for x in range(int(cx - r) - 2, int(cx + r) + 3):
            ux, uy = x + .5 - cx - .5, y + .5 - cy - .5
            d = math.hypot(ux, uy)
            if d > r + .35:
                continue
            nx, ny = ux / r, uy / r
            side = nx * lx + ny * ly
            ang = math.atan2(uy, ux)
            if d > r - .75:                                       # the outer edge
                st = 2.0 + 2.6 * max(0, side)
            elif d > r - 1.9:                                     # the turned rim
                st = 5.0 + 2.8 * side
            else:                                                 # the plate
                sheen = math.cos(2 * (ang + .95)) * min(1, d / (r * .7))
                st = 4.3 + 1.1 * side + 1.1 * max(0, sheen) ** 2 - .5 * max(0, -sheen)
            # the boss: a dome with a shaded foot on the far side from the lamp
            if d <= boss + 1.0:
                st = 3.0 if side < .05 else 4.4
            if d <= boss:
                bx, by = ux / boss, uy / boss
                st = 5.6 + 2.8 * (bx * lx + by * ly)
                if math.hypot(bx - .42, by + .42) < .42:
                    st = 9.2
            if run and d > r * .66:
                a, strength = run
                gap = abs((ang - a + math.pi) % (2 * math.pi) - math.pi)
                st += 4.6 * strength * max(0, 1 - gap / .95) * (1 if d > r - 1.9 else .45)
            put(im, x, y, tone('bronze', st - dim + ring))


def frame_of_gongs(im, art, t):
    """The carved frame: a beam with a gilded leaf vine, two posts with plain turned feet, the two gongs."""
    y, x0, x1 = LAYOUT[art]['beam']
    foot = LAYOUT[art]['boards'] + 1
    h = 3 if art else 2
    for x in (x0 + 1, x1 - 2):
        for j in range(y, foot):
            put(im, x, j, tone('red', 3.2))
            put(im, x + 1, j, tone('red', 5.4))
        for j in (y + h, foot - 12, foot - 4):
            put(im, x, j, tone('gold', 4.4))
            put(im, x + 1, j, tone('gold', 6.4))
    for x in (x0 - 1, x1 + 1):                                    # the beam's ends curl up
        put(im, x, y - 1, tone('gold', 6.4))
    for x in range(x0 - 1, x1 + 2):
        for j in range(h):
            put(im, x, y + j, tone('red', (5.6, 4.2, 3.0)[j]))
        if art:
            put(im, x, y + (0 if (x // 3) % 2 else 1), tone('gold', 6.2 if x % 3 else 4.6))
        else:
            put(im, x, y, tone('gold', 5.6 if x % 4 else 3.6))
    gx, gy, gr, gb = LAYOUT[art]['small']
    gong(im, gx, gy, gr, gb, None, y + h, dim=1.0)
    gx, gy, gr, gb = LAYOUT[art]['great']
    gong(im, gx, gy, gr, gb, t, y + h, dx=sway(t))


POT = {'l': ['..ea..', '.bccb.', 'caaaab', 'dccccd', '.dddd.'],
       's': ['.ea..', 'caaab', 'dcccd', '.ddd.']}


def kettle_gongs(im, art, t):
    """The row of small kettle gongs, each a pot with a raised boss, on cords over a low gilded rack."""
    k = LAYOUT[art]['kettles']
    ry, rx0, rx1 = LAYOUT[art]['rack']
    rows = POT[k['size']]
    for x in range(rx0, rx1 + 1):
        put(im, x, ry - 1, tone('wood', 1.2))
        put(im, x, ry, tone('gold', 5.8 + 1.0 * ((x // 2) % 2)))
        put(im, x, ry + 1, tone('red', 4.4))
        if art:
            put(im, x, ry + 2, tone('red', 2.6))
    for i in range(k['n']):
        g = pot_light(t, i, k['n'])
        lift = 3.0 * g
        spr(im, rows, k['x'] + i * k['w'], k['y'],
            {'e': ('bronze', 9 + lift), 'a': ('bronze', 7 + lift), 'b': ('bronze', 6 + lift),
             'c': ('bronze', 4.4 + lift), 'd': ('bronze', 2.8 + lift)})


# The gilding along the case: in the art a vine, one wave of it with a leaf in each bend; on the face single leaves.
VINE = {True: ['..ggg.....',
               '.g...g.ll.',
               'g.ll..g...',
               '.......ggg'],
        False: ['....',
                '.gl.',
                '....']}


def metallophone(im, art, t):
    """The metallophone: bronze keys, longest at the left, over a red case with a gilded leaf vine, and ends that
    curl up above the keys."""
    q = LAYOUT[art]['keys']
    y0, y1, x0, x1 = LAYOUT[art]['case']
    for y in range(q['y'] - 1, y1 + 1):                           # the case
        for x in range(x0, x1 + 1):
            st = 4.8 - .35 * (y - y0) if y >= y0 else 1.0
            put(im, x, y, tone('red', st))
    for x in range(x0, x1 + 1):                                   # gilded mouldings, and the vine between them
        put(im, x, y0, tone('gold', 6.0))
        put(im, x, y1, tone('gold', 4.4))
    vine = VINE[art]
    for j, row in enumerate(vine):
        for x in range(x0 + 2, x1 - 1):
            ch = row[(x - x0 - 2) % len(row)]
            if ch != '.':
                put(im, x, y0 + (2 if art else 1) + j, tone('gold', 6.6 if ch == 'g' else 4.6))
    for i in range(q['n']):                                       # the keys
        g = key_light(t, i)
        x = q['x'] + i * q['w']
        for j in range(q['h']):
            for w in range(q['w'] - 1):
                st = (7.6, 6.0, 4.0)[j + (3 - q['h'] if j else 0)] - .7 * (w == 0) + .5 * (w == q['w'] - 2)
                put(im, x + w, q['y'] + j, tone('bronze', st + 2.2 * g))
    # the ends
    lg = {'g': ('gold', 6.4), 'G': ('gold', 8), 'r': ('red', 5), 'd': ('red', 3), 'k': ('gold', 3.4)}
    end = ['.gG.', 'grrG', 'grrg', 'drrg', 'drrg', 'drrg', 'drrg', 'drrg', 'drrg', 'drrg', 'kggk'] if art else \
          ['.gG', 'grG', 'grg', 'drg', 'drg', 'drg', 'kgk']
    top = y1 - len(end) + 1
    for x, m in ((x0 - 1, False), (x1 - 1 - (1 if art else 0), True)):
        spr(im, [r[::-1] for r in end] if m else end, x, top, lg)


# ---- the two players

def elbow_of(shoulder, hand, bone):
    """Where an elbow is: upper arm and forearm never change length, and it is on the lower side."""
    dx, dy = hand[0] - shoulder[0], hand[1] - shoulder[1]
    far = math.hypot(dx, dy)
    if far > 2 * bone:
        raise ValueError(f'the hand at {hand} is {far:.1f} from the shoulder, the arm is {2 * bone}')
    bend = math.sqrt(bone ** 2 - far ** 2 / 4) / far * (1 if dx > 0 else -1)
    return shoulder[0] + dx / 2 - dy * bend, shoulder[1] + dy / 2 + dx * bend


def limb(im, shoulder, hand, bone, cloth):
    """An arm two pixels thick, sleeved to the elbow, shaded below or behind, and a hand of three pixels."""
    el = tuple(int(math.floor(v + .5)) for v in elbow_of(shoulder, hand, bone))
    upper, fore = sk.line(*shoulder, *el), sk.line(*el, *hand)[1:]
    parts = [(upper, el, shoulder, cloth, 8.5 if cloth == 'cream' else 7, 4.6 if cloth == 'cream' else 4),
             (fore, hand, el, 'skin', 7.2, 4.8)]
    for points, a, b, ramp, _, dark in parts:
        steep = abs(a[1] - b[1]) > abs(a[0] - b[0])
        for p in points:
            put(im, p[0] + steep, p[1] + (not steep), tone(ramp, dark))
    for points, _, _, ramp, light, _ in parts:
        for p in points:
            put(im, *p, tone(ramp, light))
    for j, st in ((-1, 7.6), (0, 8.2), (1, 6)):
        put(im, hand[0], hand[1] + j, tone('skin', st))


def gong_player(im, art, t):
    """The gong's player, from the side, facing left: dark hair, a cream shirt, the padded mallet in his hand."""
    x, y = LAYOUT[art]['gonger']
    gx, gy, gr, gb = LAYOUT[art]['great']
    lg = {'h': ('hair', 2), 'H': ('hair', 6), 's': ('skin', 5), 'S': ('skin', 7), 'c': ('cream', 6), 'C': ('cream', 8),
          'd': ('cream', 4), 'p': ('blue', 3), 'P': ('blue', 4.4)}
    if art:
        rows = ['...hhHH.', '..hhhhhH', '..shhhhH', '..ssshhH', '..sssh..', '....ss..', '...cccC.', '..dccccC',
                '..dccccC', '..dccccC', '..dccccC', '..dccccC', '..dccccC', '.ppppppP', 'pppppppP', 'ppppppPP',
                'pppppppp', '.ppppppp', '.ppppppp', '.ppppppp', '.ppppppp']
        shoulder = (x + 4, y + 8)
    else:
        rows = ['..hHH.', '.hhhhH', '.sshhH', '.sssh.', '..ccC.', '.dcccC', '.dcccC', '.dcccC', '.dcccC', 'ppppPP',
                'pppppP', 'pppppp', 'pppppp', 'pppppp']
        shoulder = (x + 3, y + 5)
    s = t - STRIKE
    lean = 0
    if s == 0:                                                    # he leans in to the stroke
        lean = 1 if art else 2
        hand, head = ((47, 30), (42.1, 27.6)) if art else ((46, 41), (40.2, 38.6))
    elif s in (-1, 1):
        lean = 1 if art else 2
        hand, head = ((48, 30), (44, 26.5)) if art else ((47, 41), (42.4, 38))
    elif s in (-3, -2):
        hand, head = (x + 1, y + (11 if art else 8)), (x - 1, y + (6 if art else 3))
    else:
        hand, head = (x - (0 if art else 1), y + (12 if art else 9)), (x - (2 if art else 3), y + (7 if art else 4))
    hips = 13 if art else 9
    spr(im, rows[hips:], x, y + hips, lg)
    for j, row in enumerate(rows[:hips]):
        spr(im, [row], x - (lean if j < hips - 3 else (lean + 1) // 2), y + j, lg)
    limb(im, (shoulder[0] - lean, shoulder[1]), hand, 4.15 if art else 3.3, 'cream')
    for p in sk.line(round(hand[0]), round(hand[1]), round(head[0]), round(head[1])):
        put(im, *p, tone('wood', 8))
    hx_, hy_ = round(head[0]), round(head[1])
    pad = ['.rR.', 'rrRR', 'rrrr', '.dd.'] if art else ['rR', 'dr']
    spr(im, pad, hx_ - (2 if art else 1), hy_ - (2 if art else 1),
        {'r': ('red', 6.4), 'R': ('red', 8.6), 'd': ('red', 3.6)})


def key_player(im, art, t):
    """The metallophone's player, from behind at the left: a round head of hair, an ear, a blue shirt, one arm out
    over the keys with a small wooden hammer that follows the ripple as far as he reaches."""
    x, y = LAYOUT[art]['player']
    lg = {'h': ('hair', 2), 'H': ('hair', 6.2), 'm': ('hair', 3.6), 's': ('skin', 4.6), 'S': ('skin', 7),
          'b': ('blue', 4.4), 'B': ('blue', 6.6), 'd': ('blue', 3), 'p': ('wood', 2.4), 'P': ('wood', 3.6)}
    if art:
        rows = ['...mmHH...', '..hhmmHH..', '..hhhmmH..', '.shhhhmHS.', '.shhhhhmS.', '..hhhhhh..', '...sssS...',
                '..dbbbbB..', '.dbbbbbbB.', 'ddbbbbbbBB', 'ddbbbbbbBB', 'ddbbbbbbBB', 'ddbbbbbbBB', 'ddbbbbbbbB',
                'ddbbbbbbbB', '.dbbbbbbB.', '.dbbbbbbB.', 'pppppppppP', 'ppppppppPP', 'pppppppppp']
        shoulder, hand_y, tip_y = (x + 8, y + 9), y + 10, y + 7
    else:
        rows = ['..mHH..', '.hhmHH.', '.hhhmH.', '.shhhS.', '..ssS..', '.dbbbB.', 'dbbbbbB', 'dbbbbbB', 'dbbbbbB',
                'dbbbbbB', 'dbbbbbB', '.bbbbB.', 'ppppppP', 'ppppppp', 'ppppppp']
        shoulder, hand_y, tip_y = (x + 6, y + 7), y + 8, y + 7
    q = LAYOUT[art]['keys']
    s = t - KEY_START
    reach = q['x'] + (1 if not 0 <= s < 6 else 1 + q['w'] * min(1, int(s)))
    down = 1 if 0 <= s < 4 else 0
    lean = 0 if reach == q['x'] + 1 else 2                        # he leans after the ripple
    seat = 17 if art else 12
    spr(im, rows[seat:], x, y + seat, lg)
    for j, row in enumerate(rows[:seat]):
        spr(im, [row], x + (lean if j < seat - 5 else lean // 2), y + j, lg)
    hand = (reach - (3 if art else 4), hand_y - 1)
    limb(im, (shoulder[0] + lean, shoulder[1]), hand, 4.1 if art else 3.6, 'blue')
    tip = (reach, q['y'] - 2 + down)
    for p in sk.line(*hand, *tip):
        put(im, *p, tone('wood', 8.4))
    put(im, tip[0], tip[1], tone('cream', 8.4))
    put(im, tip[0] + 1, tip[1], tone('cream', 7))


# ---- falling flowers

SPIN = [['.cc..', 'ccycc', 'cyygs', '.ccs.'], ['..cc', 'ccyc', 'cygs', '.cc.'], ['ccc.', '.ygc', '.ccs'],
        ['.cc.', 'cyyc', 'ccgs', '..cs']]


def fall(im, t, t0, x0, y0, y1, drift, pace):
    """A flower spinning down from (x0, y0), swinging as it goes, gone behind the base's edge or at rest on it."""
    s = t - t0
    if s < 0:
        return
    y = y0 + pace * s
    if y > y1:
        return
    x = x0 + drift * s + 1.4 * math.sin(s * .9)
    spr(im, SPIN[s % 4], round(x), round(y),
        {'c': ('cream', 9), 'y': ('gold', 7), 'g': ('gold', 8.4), 's': ('cream', 6.4)})


def flowers(im, art, t, near):
    """The two falling flowers: the first drops behind the player at the left, the second in front at the right."""
    if near:
        fall(im, t, 19 if art else 18, 60 if art else 59, 10, 64, 0, 4)
    else:
        fall(im, t, 1, 3, 8 if art else 10, 64, 0, 4)


# ---- a frame

@functools.lru_cache(maxsize=None)
def backdrop(art):
    im = garden(art)
    if art:
        palm(im, 54, -2)
    else:
        palm(im, 53, 2)
    tree(im, art)
    roof(im, art)
    frangipani(im, art)
    boards(im, art)
    posts(im, art)
    lamp(im, art)
    base(im, art)
    return im


def frame(k, art):
    t = tau(k)
    im = backdrop(art).copy()
    frame_of_gongs(im, art, t)
    gong_player(im, art, t)
    kettle_gongs(im, art, t)
    metallophone(im, art, t)
    flowers(im, art, t, False)
    key_player(im, art, t)
    flowers(im, art, t, True)
    return {(x, y): hx(im[y, x]) for y in range(N) for x in range(N)}


@functools.lru_cache(maxsize=None)
def prepare():
    return sk.settle({art: [frame(k, art) for k in range(FRAMES)] for art in (False, True)})


def paint(v):
    sk.press(v, prepare()[v.art])


# frame 0 at rest, the ripple starting and half-way, the kettle gongs, the mallet back, the stroke, the shimmer
# going round, and the quiet after
MOMENTS = (0, 4, 7, 16, 22, 25, 30, 39)

if __name__ == '__main__':
    THATCH = [(0, RAMPS['thatch'][6]), (28, RAMPS['thatch'][7])]
    _, problems, code = sk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, skies={'the thatch': THATCH},
                                 background={"gradient": [SKY[0][1], SKY[2][1]]})
    for version in ('face', 'art'):
        sk.key_frames(SLUG, MOMENTS, version)
        sk.every_frame(SLUG, version)
    sk.panel_view(SLUG, MOMENTS)
    sk.finish(problems, code)
