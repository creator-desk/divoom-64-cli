"""abruzzo-bear: a brown bear and her two cubs cross a flowering meadow in Abruzzo at first light, and one cub boxes a dandelion clock; Italy, the last of the series, held for 27 May 2029, on a 64x64 LED panel.

The picture. A mountain meadow in dew, blue green in the shade and silver green farther off, with tufts of magenta orchids, violets and buttercups. A big brown bear walks through it to the right, toward the sun, the rim of its light along her back and hump. Two small round cubs are behind her. Above the meadow stand beech woods in new leaf, crown over crown, and above them a bare limestone ridge with slate violet folds, where one last patch of snow has turned rose.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The nearer cub has stopped, got up on its hind legs, and boxes a dandelion clock with open paws: left, right, and the seeds fly up. It sits down to watch them. One seed settles on its nose. It squints at it, tips its head back, and sneezes, and the two clocks beside it are empty too. The mother has looked round and come back; nose to nose she fetches it. Then they walk on, and the seed from its nose stands on her back like a small parachute, without her knowing, until the air takes it off again.

How the loop closes. The picture goes along with the bears while they walk: the meadow goes past exactly as far as their feet push, 48 columns in twelve steps, and repeats after as many. The three bare stalks leave at the left, three other clocks come in at the right, and the cub cannot pass the next one either. Nothing grows back in view.

The face has the same bears under a wide plain sky; ridge and woods stand low, and nothing changes at x 10-54 above row 28.

Facts and sources, for shape and habit only. The Marsican brown bear lives in the central Apennines, 43 to 50 animals by one count, mostly in the Abruzzo, Lazio and Molise National Park; beech wood is its favourite ground, with grassland higher up, and the one to three cubs stay with their mother for a little over a year (Wikipedia: Marsican brown bear). The park's old beech woods are UNESCO world heritage (italia.it). A brown bear stands 90 to 150 cm at the shoulder, and the hump there is muscle for digging (US National Park Service, Bear Identification; San Diego Zoo library fact sheet). From general knowledge: that the walk keeps three feet down, that orchids, violets, buttercups and dandelion clocks stand together at the end of May, and how big the cubs are then. Departures: beside the bears, 19 pixels to the metre, the clocks are three to four times too large and the flowers twice, one pixel stands for a whole seed, and nobody has measured what a cub's sneeze can do.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'abruzzo-bear'
FRAMES, SPEED = 48, 200
META = {"title": "Bears of Abruzzo", "category": "nature",
        "description": "A brown bear and her two cubs cross a flowering mountain meadow in Abruzzo at first light, under fresh green beech woods and a last patch of snow. One cub stops to box a dandelion clock, a seed settles on its nose, and one good sneeze empties the clocks beside it. "
                       "#abruzzo #bears #pixelart"}
# the series' text pair for deep skies
TEXT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_dawnsea': pk.make_ramp(['#12384E', '#1C5468', '#327482', '#74AC9E', '#D2D8AC', '#FBD6AE']),          # a dawn sky away from the sun: deep sea green (0-2), sea green (3-4), pale celadon (6), primrose (8), apricot rose (10)
    'it_dewgrass': pk.make_ramp(['#10323E', '#1A5250', '#2E7858', '#5CA46A', '#9CCE8E', '#EAF6CC']),          # a meadow in dew at first light: blue green shade (0-2), cool green (3-5), silver green (6-8), glint (10)
    'it_beechleaf': pk.make_ramp(['#12343A', '#205640', '#44823C', '#82AE3C', '#C4D45C', '#F8F0A8']),          # beech woods in new leaf with low sun in them: deep green (0-2), leaf (3-5), lime (6-8), lit (10)
    'it_dawnridge': pk.make_ramp(['#3A3A5C', '#665C7A', '#9C7C84', '#CC9E8C', '#F0C8A0', '#FFECCC']),          # a bare limestone ridge at first light: slate violet clefts (0-2), dun rose (4), warm stone (6-8), lit (10)
    'it_firstrose': pk.make_ramp(['#7C6A9C', '#B088AC', '#DCA0AE', '#F4BAB4', '#FFD8CC', '#FFF4E8']),          # old snow in the first sun: mauve hollows (0-3), rose (4-6), pale rose (8), cream edge (10)
    'it_bearcoat': pk.make_ramp(['#1C1020', '#402230', '#6C3C2C', '#9C6038', '#DA9C58', '#FFDCA0']),          # a brown bear at first light: plum black (0-1), dark brown (2-3), chestnut (4-5), tawny (6-7), rim of sun (8-10)
    'it_cubcoat': pk.make_ramp(['#180E1E', '#38202C', '#5C3630', '#8A583C', '#CC9460', '#FFDCA8']),          # her cubs, darker and greyer: plum black (0-1), umber (2-4), hazel (5-6), rim of sun (8-10)
    'it_muzzle': pk.make_ramp(['#4A2C2C', '#86583E', '#B88858', '#DCB47C', '#F4D8A8', '#FFF0D0']),          # muzzles and the pads of paws: brown shade (0-2), fawn (4-6), cream (8-10)
    'it_seedhead': pk.make_ramp(['#3C6458', '#6C9480', '#A0BCA4', '#CCDAC4', '#EEF0DE', '#FFFFF4']),          # dandelion clocks and their seeds: green shade (0-2), grey green (4), silver (6-8), white (10)
    'it_orchid': pk.make_ramp(['#4C1E48', '#8A2C66', '#C24C84', '#E07AA0', '#F4AEC0', '#FFE0E4']),          # meadow orchids: wine (0-2), magenta rose (4-6), pink (8-10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_dandelion': pk.make_ramp(['#44481E', '#8A6C18', '#D09414', '#F6C420', '#FFE250', '#FFF6B0']),
    'it_crocus': pk.make_ramp(['#38286A', '#684E9E', '#9A7CCA', '#C4AAE4', '#E4D6F4', '#FCF6FF']),
})
# drawn in quarter steps
FINE = ('it_dawnsea', 'it_dewgrass', 'it_dawnridge', 'it_firstrose', 'it_seedhead')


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


# ---- the plan of each version

# sky: (row, step) stops; crest, hem: the ridge's skyline and the foot of the bare ground above the woods; wood: the row where the crowns begin; field: the meadow's far edge
PLAN = {
    True: dict(sky=[(0, 2.4), (6, 4.0), (11, 6.2), (16, 8.2), (22, 9.6)],
               crest=[(0, 7.6), (6, 5.4), (12, 4.2), (18, 4.4), (24, 6), (29, 8.6), (36, 9.4), (44, 12), (54, 14), (63, 17)],
               wood=[(0, 19), (8, 17), (17, 17.5), (26, 20), (38, 20), (50, 22), (63, 23)], field=[(0, 33), (20, 32), (44, 33.5), (63, 32)],
               snow=[(7, 18, 24), (8, 14, 27), (9, 12, 29), (10, 11, 31), (11, 12, 33), (12, 12, 20), (12, 23, 33), (13, 13, 18), (13, 26, 29), (13, 31, 32), (14, 15, 17), (14, 27, 28)]),
    False: dict(sky=[(0, 1.9), (12, 2.3), (25, 2.75), (28, 5.2), (31, 8.0), (35, 9.6)],
                crest=[(0, 29.6), (7, 28.4), (15, 28.2), (22, 29), (28, 30.6), (36, 31), (44, 32.6), (54, 34), (63, 35)],
                wood=[(0, 36.5), (10, 35.5), (20, 36), (34, 37), (50, 37.6), (63, 38)], field=[(0, 42.5), (20, 42), (44, 43), (63, 42)],
                snow=[(30, 14, 20), (31, 11, 24), (32, 10, 27), (33, 11, 18), (33, 21, 27), (34, 13, 15), (34, 24, 25)]),
}
TURN = 48                                      # columns the meadow travels in a loop, and its own repeat


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def travel(p):
    """How far the meadow has gone past at pose p: still while the cub boxes, then 4 columns a pose until all of TURN has gone by."""
    return min(TURN, 4 * max(0, p - 18))


# ---- what stands still: the ridge with the last snow, and the beech woods

def ridge(T, art):
    P = PLAN[art]
    c = curve(P['crest'], XX)
    on = YY + .5 >= c
    d = YY + .5 - c
    lean = XX - 1.6 * d                                                         # folds that run down the slope to the left
    fold = vn(lean, YY * .3, 7.0, 5)
    T.put(on, 'it_dawnridge', whole(6.6 - 2.6 * (fold > .56) - 1.2 * (fold > .7) + 1.5 * (d < 1.2) - .12 * d, 2))
    for y, a, b in P['snow']:
        for x in range(a, b + 1):
            low = not any(v == y + 1 and i <= x <= j for v, i, j in P['snow'])
            T.dot(x, y, 'it_firstrose', 7.6 - 2.2 * low + 1.2 * (x > b - 3 and not low) - 1.0 * (x < a + 2))


def woods(T, art):
    """Beech crowns from the highest, farthest row down to the meadow's edge, each lit at its upper right and dark where the next one covers it."""
    P = PLAN[art]
    top, foot = P['wood'], P['field']
    T.put((YY + .5 >= curve(top, XX) + 1) & (YY + .5 < curve(foot, XX) + 1), 'it_beechleaf', 1.4)
    rows = 4 if art else 2
    for k in range(rows):
        f = k / (rows - 1)
        r = (3.0 if art else 2.7) + (1.5 if art else .7) * f
        n = int(66 / (r * 1.55)) + 1
        for i in range(n):
            a, b, c = _hash(i, k, 1), _hash(i, k, 2), _hash(i, k, 3)
            cx = (i + .5 * (k % 2) + .7 * (a - .5)) * r * 1.55 - 1
            t, g = curve(top, cx), curve(foot, cx)
            cy = t + 1.6 + (g - t - r * 1.15 - 1.0) * f + 1.6 * (b - .5) * (k > 0)
            rx, ry = r * (.95 + .3 * c), r * (.92 + .2 * a)
            u, v = (XX - cx) / rx, (YY - cy) / ry
            on = u * u + v * v + .5 * (vn(XX, YY, 1.9, 11 + k) - .5) < 1
            light = 4.4 + 1.2 * (c - .5) - .6 * f + 2.3 * np.clip(.62 * u - .8 * v, -1.1, 1)
            T.put(on & (YY + .5 < curve(foot, XX) + .6), 'it_beechleaf', whole(light, 2))
    for x in P.get('trunks', (5, 12, 21, 47, 58)):                              # pale stems in the dark under the lowest crowns
        y = int(curve(foot, x))
        for j in range(3):
            T.dot(x, y - j, 'it_dawnridge', 5.0 - .8 * j)


# ---- the meadow, which goes past; `row` 0 is the far edge
# column of 48, row of the foot, kind; those with their foot above row 56 stand behind the bears
NEAR = [(4, 63, 'violet'), (11, 64, 'rose'), (23, 64, 'gold'), (32, 63, 'violet'), (39, 64, 'gold')]
CLUMPS = {True: [(5, 41, 'violet'), (18, 40, 'gold'), (38, 44, 'rose'), (46, 43, 'rose')] + NEAR, False: [(25, 47, 'violet'), (40, 48, 'gold'), (47, 47, 'rose')] + NEAR}
BLOOMS = {                                      # O o petals, g G leaves: spikes and heads of unlike height out of one tuft
    'rose': (['...O...', 'O..oo..', 'oo.oo.O', 'oo.go.o', '.g.Gg.o', '..gGgg.'], ('it_orchid', 4.6)),
    'violet': (['....Oo.', '.Oo.oo.', '.oo.g..', '..g.gOo', '..gGgoo', '...gGg.'], ('it_crocus', 3.2)),
    'gold': (['..Oo...', '..oo.oO', 'Oo.g.oo', 'oo.gg..', '.ggGg..'], ('it_dandelion', 3.6))}
TUFTS = [(10, 24), (27, 23), (39, 24), (14, 17), (25, 13), (45, 16), (9, 30), (37, 31), (47, 27)]


def across(x, gone):
    """The columns in which something at column x of the meadow shows, after it has gone `gone` columns."""
    a = (x - gone) % TURN
    return [q for q in (a - TURN, a, a + TURN) if -6 < q < N + 6]


def meadow(T, art, p):
    f = curve(PLAN[art]['field'], XX)
    gone = travel(p)
    d = np.clip((YY - f) / (N - 34.0), 0, 1)
    on = YY + .5 >= f
    soft = pvn((XX + gone) / 12.0, YY / 3.0, TURN // 12, 4)
    T.put(on, 'it_dewgrass', whole(6.4 - 3.1 * d ** .7 + .9 * (soft - .5) + 1.2 * (YY - f < 1.4), 2))


def plants(T, art, p, front):
    """Tufts and flowers behind the bears (front False) or before them."""
    gone = travel(p)
    for x, y in TUFTS:
        y = (33 if art else 42) + y - (0 if art else 9) if y < 20 else 33 + y
        if (y > 58) != front:
            continue
        for q in across(x, gone):
            for i, j, t in ((-3, -2, 1.4), (-2, -1, .8), (-1, -3, 1.8), (-1, -2, 1.0), (0, -1, .2), (1, -2, 1.0), (2, -3, 2.8), (2, -1, .4), (-1, 0, -.8), (0, 0, -1.0), (1, 0, -.8)):
                T.dot(q + i, y + j, 'it_dewgrass', 4.6 + t - .04 * (y - 40))
    for x, y, kind in CLUMPS[art]:
        if (y > 56) != front:
            continue
        rows, (name, tone) = BLOOMS[kind]
        for q in across(x, gone):
            T.sprite(rows, q - 3, y, {'o': (name, tone), 'O': (name, tone + (.8 if kind == 'gold' else 1.1)), 'g': ('it_dewgrass', 2.6 if front else 3.8), 'G': ('it_dewgrass', 4.8)})


# ---- dandelion clocks: full, shaken, and bare on a bent stalk
CLOCK = {
    'full': ['..wsw..', '.sSsSw.', 'wSpppSs', 'sspkpSw', 'wSpgpSs', '.sSgSw.', '..wgs..'],
    'half': ['.......', '...s...', '..ps.w.', '..skps.', '.wpgp..', '..Sg...', '...g...'],
}
SMALL = {'full': ['.wsw.', 'wppps', 'spkpw', 'wpgps', '.sgw.'], 'half': ['.....', '...s.', '.pkw.', '.Sg..', '..g..']}


def clock(T, x, foot, high, state, big=False, lean=0):
    seed = {'w': ('it_seedhead', 8.4), 's': ('it_seedhead', 7.2), 'S': ('it_seedhead', 5.6), 'p': ('it_seedhead', 4.4), 'k': ('it_seedhead', .4), 'g': ('it_dewgrass', 5.6)}
    if state == 'bare':                                                         # the bent stalk with its empty button
        n = high - 2
        for j in range(n):
            T.dot(x + (j > n - 3) + lean, foot - j, 'it_dewgrass', 5.6)
        for i in (1, 2):
            T.dot(x + i + lean, foot - n, 'it_muzzle', 5.6)
            T.dot(x + i + lean, foot - n + 1, 'it_muzzle', 3.6)
        return
    rows = (CLOCK if big else SMALL)[state]
    for j in range(high):
        T.dot(x + (lean if j > high // 2 else 0), foot - j, 'it_dewgrass', 5.6)
    T.sprite(rows, x - len(rows[0]) // 2 + lean, foot - high + len(rows) // 2, seed)
# ---- the bears, drawn facing right; r the rim of sun, c lit fur, b fur, k shade, K deep shade, m M muzzle, N nose, e eye
COAT = {'r': 8.2, 'c': 5.6, 'b': 4.4, 'k': 3.0, 'K': 2.2, 'N': 0.0, 'e': 0.0, 's': 1.6}
PALE = {'m': 6.6, 'M': 4.4}


def fur(ramp, dim=0.0):
    ink = {k: (ramp, max(0.0, v - dim)) for k, v in COAT.items()}
    ink.update({k: ('it_muzzle', v - dim) for k, v in PALE.items()})
    return ink


# her body without head and legs, 25 wide; the hump over the shoulder is its highest point
BODY = [
    '...............rrrr......',
    '.....rrrr....rrccccrr....',
    '...rrccccrrrrccccccccrr..',
    '..rccccccccccccbbbcccccr.',
    '.rccbbbbbbbbbbbbbbbccccc.',
    '.rcbbbbbbbbbbbbbbbbbccccc',
    'rcbbbbbbbbbbbbbbbbbbbbccc',
    'rbbbbbbbbbbbbbbbbbbbbbbcc',
    'kbbbbbbbbbbbbbkbbbbbbbbb.',
    'kbbbbbbbkbbbbbkkbbbbbbbb.',
    '.kbbbbbkkkkkkkkkbbbbbbb..',
    '.kbbbbbkkkkkkkkkbbbbbbk..',
    '..kbbbk..KKKKK..kbbbbk...',
]
# her head: ahead, low over the grass, turned back over the shoulder
HEAD = {
    'ahead': (18, 2, [
        '..rr..rr....',
        '.rcck.rck...',
        '.rccccccr...',
        'cccccccccr..',
        'ccccbecbmmm.',
        'cccbbbbmmmNN',
        'ccbbbbbmmmmN',
        '.bbbbbbbMMM.',
        '..kbbbbkk...']),
    'low': (19, 7, [
        'bccccr......',
        'bcccccr.....',
        'bbccccr.....',
        'bbcccccr....',
        'bbrrccrr....',
        '.rcck.rck...',
        'cccccccccr..',
        'ccccbecbmmm.',
        'ccbbbbbmmmNN',
        '.bbbbbbmmmmN',
        '..kbbbkkMMM.']),
    'back': (14, 0, [
        '....rr..rr..',
        '...rck.rcck.',
        '...rccccccc.',
        '..rccccccccc',
        '.mmmbcebcccc',
        'NNmmmbbbbccc',
        'Nmmmmbbbbbbb',
        '.MMMbbbbbbk.',
        '...kkbbbkk..']),
}


def limb(T, hip, top, foot, ground, lift, wide, name, tone, rim):
    """A leg from the hip's column to the foot's, `wide` pixels at the top and one less below; a lifted foot bends at the wrist."""
    end = ground - lift
    n = end - top
    for j in range(n + 1):
        t = j / max(1, n)
        x = hip + (foot - hip) * t ** .85 - (lift > 0) * 1.4 * np.sin(np.pi * t) * -1
        w = wide - (j > n * .4)
        a = int(round(x - w / 2))
        for i in range(w + (j == n)):
            T.dot(a + i, top + j, name, tone + (rim if i >= w - 1 and j < n else 0) - (1.2 if j == n else 0))


STRIDE = 16.0


def foot_at(s, phase, reach):
    """Where a foot is, from the hip, after s pixels of walking, and how high: on the grass for three quarters of a stride, going back exactly as the ground does."""
    q = (s / STRIDE + phase) % 1.0
    if q < .75:
        return reach - STRIDE * q, 0
    return reach - STRIDE * .5, 2


def lay_over(T, S, turn=None):
    """Lay the painting S over T; turn: the column round which it is turned to face left."""
    step, name = S.step, S.name
    if turn is not None:
        i = np.clip(int(2 * turn) - np.arange(N), 0, N - 1)
        ok = (2 * turn - np.arange(N) >= 0) & (2 * turn - np.arange(N) < N)
        step, name = np.where(ok, step[:, i], -1), np.where(ok, name[:, i], -1)
    for k, n in enumerate(S.names):
        on = name == k
        if on.any():
            T.put(on, n, step)
    return step >= 0


def mother(T, x, foot, s=0.0, head='ahead', halt=False, left=False):
    """The mother bear, her rump at column x (her nose when she looks left), her feet on row `foot`, after s pixels of walking; halted, she has all four feet down."""
    S = Tones()
    top = foot - 17
    ink = fur('it_bearcoat')
    for near in (False, True):
        for hip, ph in ((21, .25), (7, .0)) if not near else ((19, .75), (4, .5)):
            dx, up = foot_at(s, ph, 6)
            up *= not halt
            limb(S, 1 + hip, top + (11 if near else 9), 1 + hip + dx, foot, up, 6, 'it_bearcoat', 4.2 if near else 2.5, 1.4 if near else .4)
        if not near:
            S.sprite(BODY, 1, top + len(BODY) - 1, ink)
    dx, dy, rows = HEAD[head]
    S.sprite(rows, 1 + dx, top + dy + len(rows) - 1, ink)
    if left:
        return lay_over(T, S, (x + 32) / 2)
    R = Tones()
    R.names, R.step, R.name = S.names, shifted(S.step + 1, x - 1, 0) - 1, shifted(S.name + 1, x - 1, 0) - 1
    return lay_over(T, R)


# ---- the cubs: on all fours (their legs apart), and the boxer's poses, drawn whole
CUB = [
    '......rr.rr.',
    '.rrrr.rckrk.',
    'rccccrccccc.',
    'rbbbbcccebm.',
    'kbbbbbcbbmmN',
    'kbbbbbbbkMM.',
    '.kkkkbbbk...']
CUBUP = [                                       # looks up at the seeds
    '.....rr.r...',
    '.rrr.rckckm.',
    'rcccrccebmmN',
    'rbbbbccbbmM.',
    'kbbbbbbbbk..',
    'kbbbbbbbk...',
    '.kkkkbbk....']
SIT = {
    'ahead': [
        '...rr.rr...',
        '...rckrk...',
        '...ccccc...',
        '...ccbebm..',
        '..rcbbbmmN.',
        '..rbbbkMM..',
        '.rcbbbbk...',
        '.rbbbbbk...',
        'rcbbbbbk...',
        'rbbbkbbk...',
        'kkkkkkkkb..'],
    'up': [
        '...r..rr...',
        '..rckrckm..',
        '..ccccebmN.',
        '..rccbbmM..',
        '..rcbbbM...',
        '..rbbbkk...',
        '.rcbbbbk...',
        '.rbbbbbk...',
        'rcbbbbbk...',
        'rbbbkbbk...',
        'kkkkkkkkb..'],
    'squint': [
        '...rr.rr...',
        '...rckrk...',
        '...ccccc...',
        '...ccssbm..',
        '..rcbbbmmN.',
        '..rbbbkMM..',
        '.rcbbbbk...',
        '.rbbbbbk...',
        'rcbbbbbk...',
        'rbbbkbbk...',
        'kkkkkkkkb..'],
    'ah': [
        '..r..rr....',
        '.rckrckmN..',
        '.ccccsmm...',
        '.rccbbbK...',
        '..rcbbMM...',
        '..rbbbkk...',
        '.rcbbbbk...',
        '.rbbbbbk...',
        'rcbbbbbk...',
        'rbbbkbbk...',
        'kkkkkkkkb..'],
    'choo': [
        '...........',
        '...........',
        '...........',
        '..rrr.r.rr.',
        '.rcccrckcrk',
        '.rcbbcccccc',
        'rcbbbccssbm',
        'rbbbbcbbmmN',
        'rbbbbbbbKMM',
        'rbbbkbbk...',
        'kkkkkkkkb..'],
}
BOX = [
    '..rr.rr..',
    '..rckrk..',
    '..ccccc..',
    '..ccbebm.',
    '..cbbbmmN',
    '..rbbbMM.',
    '.rcbbbbk.',
    '.rcbbbbk.',
    'rcbbbbbb.',
    'rbbbbbbk.',
    'rbbbbbbk.',
    '.bbbkbbb.',
    '.kkb..kkb']
# the boxer's arms: (near paw, far paw) as (column, row) from the drawing's upper left corner; the shoulder is at (5, 7)
ARMS = {'guard': ((8, 6), (10, 4)), 'back': ((7, 8), (10, 4)), 'jab': ((11, 4), (8, 5)), 'other': ((7, 8), (11, 4)), 'down': ((7, 9), (9, 9))}


def arm(T, x, y, paw, name, tone):
    """An arm two pixels thick and an open paw: 2 wide, 3 high, its pad pale."""
    px, py = paw
    n = max(abs(px - 5), abs(py - 7), 1)
    for i in range(1, n + 1):
        a, b = 5 + (px - 5) * i / n, 7 + (py + 1 - 7) * i / n
        T.dot(x + a, y + b, name, tone + 1.0)
        T.dot(x + a, y + b + 1, name, tone - .4)
    for i, j, up in ((0, 0, 2.4), (0, 1, 1.0), (0, 2, 0.0)):
        T.dot(x + px + i, y + py + j, name, tone + up)
        T.dot(x + px + 1, y + py + j, 'it_muzzle', tone + (.6 if j < 2 else -.6))


def boxer(T, x, foot, hands):
    """The boxing cub on its hind legs, 9 wide without its arms."""
    y = foot - len(BOX) + 1
    near, far = ARMS[hands]
    arm(T, x, y, far, 'it_cubcoat', 3.2)
    T.sprite(BOX, x, foot, fur('it_cubcoat'))
    arm(T, x, y, near, 'it_cubcoat', 5.0)


def cub(T, x, foot, s=0.0, stand=False, up=False):
    """A cub on all fours, 12 wide."""
    top = foot - 8
    ink = fur('it_cubcoat')
    for near in (False, True):
        for hip, ph in ((7, .5), (2, .0)) if near else ((8, .0), (3, .5)):
            q = (s / STRIDE + ph) % 1.0
            dx, lift = (0, 0) if stand else (2 - 16 * q, 0) if q < .3 else (0, 1)
            for j in range(3 - lift):
                for i in range(2):
                    T.dot(x + hip + dx * (j + 1) / 3 + i, top + 6 + j, 'it_cubcoat', (4.6 if near else 2.4) - (j == 2) * .8 + i * .6)
        if not near:
            T.sprite(CUBUP if up else CUB, x, top + 6, ink)


def sitter(T, x, foot, look, left=False):
    ink = fur('it_cubcoat')
    T.sprite(SIT[look], x, foot, ink, flip=left)


def shadow(T, x0, x1, foot, dim=1.5):
    """The long soft shadow of a bear, falling to the left on the grass under its feet."""
    m = (x0 + x1) / 2 - 2.0
    on = ((XX - m) / ((x1 - x0) / 2 + 3.0)) ** 2 + ((YY - foot - .4) / 2.1) ** 2 < 1
    T.lift(on & T.isa('it_dewgrass'), -dim)
# ---- the tale, by pose: frame 0 is the cub on its hind legs before the full clock
SKY = {v: PLAN[v]['sky'] for v in PLAN}
HERS, ITS, LINE = 52, 58, 53                    # the rows the mother, the boxer and the other cub walk on
BOXER, OTHER = 14, 1                            # their columns
CLOCKS = [(27, 58, 8, True), (38, 62, 6, False), (46, 61, 7, False)]           # column, foot, height, the fine one
STATE = [{0: 'full', 3: 'half', 4: 'bare'}, {0: 'full', 12: 'half', 13: 'bare'}, {0: 'full', 12: 'half', 13: 'bare'}]
HANDS = {0: 'guard', 1: 'jab', 2: 'back', 3: 'other', 4: 'guard'}
LOOK = {5: 'up', 8: 'ahead', 9: 'squint', 10: 'ah', 12: 'choo', 14: 'ahead'}
HER = {0: (33, 'ahead', False), 5: (33, 'back', False), 7: (30, 'ahead', True), 13: (27, 'ahead', True), 14: (23, 'low', True), 17: (29, 'ahead', False), 18: (33, 'ahead', False)}
# single seeds: the pose at which each one leaves, where from, its way as (columns, rows) a pose, and for how many poses
SEEDS = [(1, 29, 47, 1, -1, 7), (1, 26, 46, 0, -1, 8), (3, 30, 48, 1, -1, 9), (3, 28, 46, 1, -2, 6), (3, 25, 47, -1, -1, 8), (4, 31, 50, 2, -1, 7), (4, 27, 47, 0, -1, 9),
         (12, 41, 55, 2, -1, 6), (13, 39, 54, 1, -2, 6), (13, 48, 53, 2, -1, 5), (13, 47, 51, 1, -2, 6), (13, 41, 57, 2, 0, 5)]
# the one seed that settles twice: where its foot is at each pose
SETTLER = {4: (27, 45), 5: (26, 43), 6: (25, 45), 7: (24, 48), 8: (23, 51), 9: (23, 51), 10: (22, 48), 11: (22, 48), 12: (27, 49), 13: (30, 47), 14: (33, 44), 15: (35, 41), 16: (36, 38), 17: (37, 35), 18: (38, 33),
           19: (39, 32), 20: (41, 33), 21: (42, 34), 22: (43, 36), 28: (44, 34), 29: (46, 33), 30: (48, 32), 31: (50, 31), 0: (52, 30), 1: None}


def seeds(T, p):
    for at, x, y, dx, dy, n in SEEDS:
        q = p - at
        if 0 <= q < n:
            T.dot(x + dx * q, y + dy * q - (q > 2), 'it_seedhead', 9.0 - (2.4 if q >= n - 2 else 0))


def clocks(T, p, fine):
    """The fine clock, which the boxer stands before, or the two in front; the bare ones go out at the left, the next ones come in at the right."""
    for k, (cx, foot, high, big) in enumerate(CLOCKS):
        for lap in (0, 1) if big == fine else ():
            q = cx - travel(p) + TURN * lap
            if -5 < q < N + 5:
                clock(T, q, foot, high, 'full' if lap else at_pose(STATE[k], p), big, lean=int(big and not lap and p in (1, 2)))


def breath(T, p):
    """The sneeze itself: a few drops of breath that run along the grass to the two clocks."""
    for x, y in {12: ((27, 54), (29, 55), (31, 54), (32, 56), (34, 55)), 13: ((33, 56), (35, 55))}.get(p, ()):
        T.dot(x, y, 'it_seedhead', 6.2)


def settler(T, p):
    if at_pose(SETTLER, p) and p not in (1, 2, 3):
        x, y = at_pose(SETTLER, p)
        sits = 8 <= p < 12 or 22 <= p < 28
        for j in range(1 + sits):
            T.dot(x, y - j, 'it_seedhead', 6.6)
        for i in (-1, 1) if sits else (0,):
            T.dot(x + i, y - 1 - sits, 'it_seedhead', 9.4)


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    gone = travel(p)
    T.put(YY >= 0, 'it_dawnsea', sky_steps(SKY[art], YY))
    ridge(T, art)
    woods(T, art)
    meadow(T, art, p)
    plants(T, art, p, False)
    walk = 18 < p < 30
    x, head, left = at_pose(HER, p)
    shadow(T, x, x + 29, HERS)
    shadow(T, OTHER, OTHER + 10, LINE)
    shadow(T, BOXER, BOXER + 9, ITS)
    cub(T, OTHER, LINE, gone, stand=not walk, up=4 <= p < 12)
    seeds(T, p)
    mother(T, x, HERS, 30 - x if left else gone + x - 33, head, halt=not walk and p not in (13, 14, 18), left=left)
    clocks(T, p, True)
    if p < 5:
        boxer(T, BOXER, ITS, at_pose(HANDS, p))
    elif p < 17 or p == 31:
        sitter(T, BOXER, ITS, 'ahead' if p == 31 else at_pose(LOOK, p))
    else:
        cub(T, BOXER, ITS, gone + 8, stand=not walk)
    plants(T, art, p, True)
    clocks(T, p, False)
    breath(T, p)
    settler(T, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bears in the meadow')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade('it_dawnsea', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
