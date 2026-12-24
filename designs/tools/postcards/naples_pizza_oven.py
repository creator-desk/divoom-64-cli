"""naples-pizza-oven: the higher the dough is thrown, the wider it comes down, and the last throw is gone long enough to bake and serve a pizza; Italy, held, previewed for 21 May 2029, on a 64x64 LED panel.

The picture. A pizza kitchen in Naples. A big domed oven clad in azure glazed tiles fills the right half, its low wide mouth glowing, with a wood fire at the right at the back. Beside it, behind a marble counter, stands a pizza maker of today: short black curls, green T-shirt, navy apron. A child in a pink striped jumper stands at a plate at the near end. Rose plaster in soft shade, bunches of small tomatoes hung up to keep.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The dough spins above one raised fist. Each throw goes higher and each time the disc comes down wider. The third goes out of the top of the picture and does not come back. The maker waits, looks up, looks at the child, whose last piece is just gone, and takes the peel: the next pizza slides into the mouth, puffs up, blisters brown and is on the plate. Only then does the maker look up again and hold up both hands, and the dough floats down, as wide as a tablecloth, and hangs over both arms in folds.

How the loop closes. The wide sheet is gathered in from its edges, twice, until it is small and thick on the fist again: it is the same dough all the time. The child eats the baked pizza quarter by quarter while the throws go on, so the plate is empty just when the next one is needed. The next one, topped, is pushed in on its peel from the left edge of the counter, where others work out of sight.

Facts and sources. The rules of the Associazione Verace Pizza Napoletana (Disciplinare, 2024): an oven mouth 44-50 cm wide and at most 22-25 cm high, a floor 105-140 cm across, a vault of 40-45 cm; pizzas of 22-35 cm with a rim of 1-2 cm; 60-90 seconds in the oven; a wooden or metal peel, sprinkled with flour; wood that does not smoke. UNESCO's text on the art of the Neapolitan pizzaiuolo names the lifting of the dough in the air, the turning movement and the wood-fired oven. The fire at one side, tiled domes and hung tomatoes are from general knowledge.

Departures. The maker is about 45 pixels to the metre. The maker's arms measure 23 pixels from shoulder to fingertips in every pose, 10.5 to the elbow, about the length of the torso; on the face version the counter hides the hands on the hips. The mouth is 20 pixels wide and 11 high, true in shape and as wide as it should be, but the dome round it is 42 pixels where it would be 65 or more, and the peel's pole is cut to about half. The pizza puffs to three times a true rim, so that it can be seen; a baker would also turn it once. Dough hardly stretches to 40 pixels, nearly a metre, in the air: that is the joke.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'naples-pizza-oven'
FRAMES, SPEED = 48, 200
META = {"title": "The Pizza Oven", "category": "creative",
        "description": "In Naples a pizza maker spins dough in the air beside a domed oven with a roaring wood fire, and slides a pizza in. The crust puffs up in seconds. The last throw goes so high that the pizza is served before the dough comes down, as wide as a tablecloth. "
                       "#naples #pizza #pixelart"}
# the series' text pair for dark and shaded walls
TEXT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_majolica': pk.make_ramp(['#142A54', '#1E5286', '#2F80A8', '#62AEBE', '#AADACC', '#F2F6E2']),          # glazed mosaic tiles of a domed oven: ink blue shade (0-1), azure (3-4), pale aqua light (6-7), glint (9-10)
    'it_bakedcrust': pk.make_ramp(['#34181C', '#7C4222', '#C07C34', '#E8B060', '#FAD89A', '#FFF2D2']),          # a puffed, blistered pizza rim: char (0-1), brown (2-3), gold (5-6), pale crumb (8-10)
    'it_tomatored': pk.make_ramp(['#4A1018', '#8C2018', '#C83A1E', '#E8602C', '#F69660', '#FFD0A4']),          # crushed tomato on a pizza: wine shade (0-2), tomato (3-5), wet light (7-9)
    'it_semola': pk.make_ramp(['#6A4A5C', '#AC8870', '#D6B482', '#EDD49E', '#FAEAC4', '#FFF9E6']),          # (from italy-c) fresh wheat dough: rose brown shade (0-1), wheat (3-4), golden cream (6-8), flour white (10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_plasterrose': pk.make_ramp(['#4C2E58', '#8C5070', '#C87E80', '#E8A894', '#F8CEB2', '#FFEEDC']),
    'it_plasterbrick': pk.make_ramp(['#3E1E40', '#74344A', '#AE4E44', '#D67A56', '#F2AE84', '#FEDFC0']),
    'it_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'it_spark': pk.make_ramp(['#1A0818', '#5E1224', '#B82A22', '#F06428', '#FFB648', '#FFF2B8']),
    'it_firedome': pk.make_ramp(['#160C18', '#46201E', '#8C3E24', '#D47834', '#F8BC64', '#FFF0C0']),
    'it_dough': pk.make_ramp(['#645070', '#9E8488', '#CEB294', '#EAD4AE', '#F8EACE', '#FFFAEC']),
    'it_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'it_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'it_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'it_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ()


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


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


# ---- the plan of each version
# dome: middle column, top row, foot row, half its width; mouth: middle column, half its width, row of its floor, its height
# counter: row of its far edge, row of its front edge; me, kid: left column and top row of a head; fist: where the throwing fist is
PLAN = {
    True: dict(dome=(44, 8, 50, 21), mouth=(41, 10, 41, 12), counter=(50, 61), me=(16, 17), kid=(54, 35), fist=(8, 17), plate=(39, 55), raw=(7, 55), oven=(36, 41)),
    False: dict(dome=(44, 28, 57, 21), mouth=(41, 10, 51, 10), counter=(55, 63), me=(16, 36), kid=(54, 42), fist=(7, 39), plate=(39, 59), raw=(7, 59), oven=(36, 51)),
}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the room: a rose plaster wall in soft shade, the oven's dome in azure tiles
def wall(T, art):
    """Old plaster, a little lighter to the left, where a window is outside the picture."""
    v = 1.75 - .011 * XX 
    T.put(YY >= 0, 'it_plasterrose', v + .1 * art - .006 * YY)
    for x, y, n in ((61, 0, 9), (57, 0, 5)):                                  # small tomatoes hung up in bunches to keep
        if not art and x < 60:
            continue
        for j in range(n + 1):
            T.dot(x, j, 'it_plank', 3.0)
        for i, (dx, dy) in enumerate([(-1, 0), (1, 1), (0, 2), (-1, 3), (1, 4), (0, 5), (-1, 6), (0, 7)][:n - 1]):
            on = box(x + dx, n - 2 + dy, x + dx + 1, n - 1 + dy)
            T.put(on, 'it_tomatored', 3.0 + (i % 3) * .7)
            T.dot(x + dx, n - 2 + dy, 'it_tomatored', 5.6 + (i % 2))


def dome(T, art):
    cx, top, foot, hw = PLAN[art]['dome']
    mx, mw, floor, mh = PLAN[art]['mouth']
    high = 34 if art else 25
    if art:                                                                   # the flue, up into the ceiling
        T.put(box(cx - 4, 0, cx + 3, top + 3), 'it_plasterrose', 2.8)
        T.put(box(cx - 4, 0, cx - 3, top + 3), 'it_plasterrose', 3.6)
        T.put(box(cx + 2, 0, cx + 3, top + 3), 'it_plasterrose', 1.0)
    u, w = (XX - cx) / (hw + .4), (YY - top + .4) / high
    r = np.hypot(u, np.minimum(w - 1, 0))
    on = (np.abs(u) ** 2.3 + np.abs(np.minimum(w - 1, 0)) ** 2.3 <= 1) & (YY <= foot)
    lit = 5.0 - 2.1 * np.hypot(u + .45, (w - .3) * .8) - 1.4 * np.maximum(u, 0) ** 2          # the window's light on the upper left
    row = np.floor((YY - top) / 2)
    col = np.floor((XX - cx + 60 + 2 * (row % 2)) / 4)
    tile = .9 * (_hash(col, row, 7) - .5)
    v = lit + tile
    T.put(on, 'it_majolica', whole(np.clip(v, .8, 6.6), 2))
    edge = on & (~shifted(on, 0, 1) | ~shifted(on, 1, 0))
    T.lift(edge & (XX < cx + 2), .9)
    T.lift(on & (r > .93) & (XX > cx + 6), -.8)
    for x, y in ((-11, 8), (-10, 8), (-12, 10), (-12, 11)):                   # the glaze shines
        T.dot(cx + x, top + (y if art else y - 2), 'it_majolica', 8.4)
    d = np.hypot((XX - mx) / (mw + 1.0), np.minimum(YY - floor, 0) / (mh + .6))
    glow = np.clip(1.75 - d, 0, .6) / .6
    m = on & (d > 1) & (YY <= floor) & (glow > 0)
    T.lift(m, whole(1.6 * glow, 2))                                          # firelight on the tiles round the mouth


FIRE = [['.........', '..rr.....', '.rooor...', '..rooorr.', '....ooyor', '.r.royyoo', 'rorooyyyo', 'royoyywyo', 'ryyyywwyy', 'oywywwwwy'],
        ['.........', '.........', '.rroor...', 'rooooorr.', '..royyoor', '...oyyyor', 'r.royywyo', 'oroyywwyo', 'oyoywwwyy', 'oywywwwwy'],
        ['.........', '...rrr...', '..rooorr.', '....ooyor', '....oyyoo', '.r.oyyyor', '.oroyywyo', 'royoyywyo', 'ryyyywwyy', 'oywywwwwy'],
        ['.........', '....rr...', '.....oor.', '...rooyor', '..rooyyor', '...oyyyoo', '.r.oyywyr', 'royoywwyo', 'oyyoywwyy', 'oywywwwwy']]


def mouth(T, art, p):
    """The low wide mouth: the vault in its own glow, the fire at the right, at the back."""
    cx, hw, floor, mh = PLAN[art]['mouth']
    f = lambda e: ((np.abs(XX - cx) / (hw + e + .3)) ** 2.4 + (np.maximum(floor - YY, 0) / (mh - 1 + e + .3)) ** 2.4 <= 1) & (YY <= floor)
    T.put(f(2), 'it_plasterbrick', 3.0)
    T.put(f(2) & ~shifted(f(2), 0, 1), 'it_plasterbrick', 4.0)
    T.put(f(1), 'it_plasterbrick', 2.0)
    hole = f(0)
    d = np.hypot(XX - cx - 5, (YY - floor + 4) * 1.2)
    T.put(hole, 'it_firedome', whole(np.clip(5.9 - .27 * d, 2.4, 5.6), 2))
    T.put(hole & (YY >= floor - 2), 'it_firedome', whole(np.clip(6.6 - .24 * d, 3.4, 6.4), 2))
    T.put(hole & ~shifted(hole, 0, 1), 'it_firedome', 1.6)                    # the vault's near lip, dark against the glow
    k = [0, 1, 2, 3][p // 2 % 4]
    rows = FIRE[k] if art else FIRE[k][2:]
    s = T.copy()
    T.sprite(rows, cx + 1, floor - 1, dict(r=('it_spark', 4.0), o=('it_spark', 5.8), y=('it_spark', 7.8), w=('it_spark', 9.4)))
    T.step[~hole], T.name[~hole] = s.step[~hole], s.name[~hole]
    T.put(box(cx + 1, floor - 1, cx + 8, floor - 1) & hole, 'it_firedome', 1.6)          # two logs
    T.put(box(cx + 3, floor - 1, cx + 5, floor - 1) & hole, 'it_spark', 5.4)
    T.put(box(cx - hw - 3, floor + 1, cx + hw + 1, floor + 1), 'it_limestone', 6.2)      # the marble sill
    T.put(box(cx - hw - 3, floor + 2, cx + hw + 1, floor + 2), 'it_limestone', 2.0)


def counter(T, art):
    """The marble counter, dusted with flour; it ends before the child."""
    a, b = PLAN[art]['counter']
    end = 50 + (YY - a) / 4
    on = (YY >= a) & (YY < b) & (XX <= end)
    T.put(on, 'it_limestone', whole(2.7 + .5 * (vn(XX / 7.0, YY / 1.3, 1.0, 9) - .5), 2))
    T.put(on & (YY == a), 'it_limestone', 4.4)
    T.put((YY >= b) & (XX <= 50 + (b - a) / 4), 'it_limestone', whole(1.0 + .9 * (YY == b), 2))


# ---- pizza. p raw rim, P its shade; c crust, C its shade, l its light, b a brown blister; r tomato, R its shade, w cheese, g basil
def ink():
    return dict(p=('it_dough', 6.4), P=('it_dough', 3.4), c=('it_bakedcrust', 5.8), C=('it_bakedcrust', 4.0), l=('it_bakedcrust', 7.8), b=('it_bakedcrust', 1.6),
                r=('it_tomatored', 4.0), R=('it_tomatored', 5.4), w=('it_dough', 8.6), g=('it_greens', 4.2))


BAKE = [['...ppppppp...', '.pprrwrrrrpp.', 'pprwwrrgrwwrp', '.pprrgrwrrpp.', '...PPPPPPP...'],
        ['...lllllll...', '.llcrwrrrcll.', 'lcrwwrrgrwwcl', 'ccrrrgrwrrrcc', '.cccrrrrrccc.', '...CCCCCCC...'],
        ['...lll.lll...', '.llcbcllccll.', 'lcccrwrrccblc', 'lcrwwrrgrwwcl', 'cbcrrgrwrrccc', '.ccccccccbcc.', '...CCCCCCC...'],
        ['..lll..lll...', '.lcbcllcbcll.', 'llcccccccccbl', 'cbcrwwrrgrccl', 'lccwwrgrwwrcc', 'ccbcrrrwrccbc', '.cccbccccccc.', '...CCCbCCC...']]
RAW = ['....ppppppp....', '..pprrrrwrrpp..', '.prrwwrrrrgrrp.', 'pprrwwrgrrrwwpp', '.prgrrrrwwrwrp.', '..pprrrrwrrpp..', '....PPPPPPP....']
DONE = ['.....lll.llll.....', '..lllcbccllcclll..', '.lcccrrrrrrrccbcl.', 'lcbrrwwrrrgrrrrccl', 'lcrrwwwrrrrrwwrrcc', 'ccrgrrrrrwrrwwwrcc', 'cbcrrrrgrwwrrrrcbc', '.cccrrrrrrrrgrccc.', '..CcccbccccccbcC..', '....CCCCCCCCCC....']


def plate(T, art, eaten):
    """The baked pizza on its plate, as much of it as is left. eaten: quarters gone."""
    x, y = PLAN[art]['plate']
    d = np.hypot((XX - x) / 11.6, (YY - y) / 5.3)
    T.put(d <= 1, 'it_cloth_white', 7.4)
    T.put(d <= .82, 'it_cloth_white', 6.0)
    T.put((d <= 1) & ~shifted(d <= 1, 0, -1) & (YY > y), 'it_cloth_white', 3.4)
    s = Tones()
    s.sprite(DONE, x - 9, y + 4, ink())
    a = np.degrees(np.arctan2((YY - y) * 2.0, XX - x + .5)) % 360
    keep = s.step >= 0
    for lo, hi in ((-10, 80), (80, 165), (165, 260), (260, 350))[:eaten]:
        keep &= ~(((a - lo) % 360) < (hi - lo))
    for i, name in enumerate(s.names):
        T.put(keep & (s.name == i), name, s.step)


def blade(T, tip, tail, w=8.0):
    """A long peel: a flat oval blade and a thin pole."""
    x, y = tip
    T.put(thick(tail, (x - w + 1, y), .55, .55), 'it_honeywood', 5.0)
    T.put(np.hypot((XX - x) / w, (YY - y) / 2.6) <= 1, 'it_honeywood', 5.6)
    T.put((np.hypot((XX - x) / w, (YY - y) / 2.6) <= 1) & (YY >= y + 2), 'it_honeywood', 3.4)


def pizza(T, rows, x, y):
    """A pizza whose middle stands at column x, its near edge on row y."""
    T.sprite(rows, x - len(rows[0]) // 2, y, ink())


# ---- the dough: a flat disc with a thick rim, thin and half clear in the middle, uneven, always turning. We see it from a little below when it flies
def disc(T, x, y, a, b, tilt=0.0, turn=0.0, droop=0.0):
    """Middle x, y; half its width and height; tilt in rows per column; droop: how far its ends hang."""
    u = (XX - x) / a
    line = y + tilt * (XX - x) + droop * np.abs(u) ** 2.2
    ang = np.arctan2((YY - line) / b, u)
    r = np.hypot(u, (YY - line) / b) * (1 + .06 * np.sin(3 * ang + turn) + .04 * np.sin(5 * ang - 2 * turn))
    swirl = np.sin(2 * ang + turn * 2 + 3.4 * r) > .62
    return rimmed(T, r <= 1, np.where(swirl, 6.5, 5.0))


def rimmed(T, on, tone):
    """A sheet of dough: a thick light rim round a thinner middle."""
    side = lambda d: np.pad(on, 2, mode='edge')[2:-2, 2 + d:66 + d]           # its shape goes on beyond the panel
    inner = on & side(1) & side(-1) & shifted(on, 0, 1) & shifted(on, 0, -1) & side(2) & side(-2)
    T.put(on, 'it_semola', 8.2)
    T.put(on & ~shifted(on, 0, -1), 'it_semola', 5.4)
    T.put(inner, 'it_semola', tone)
    return on


def drape(T, h0, h1, y, out, hang, deep=6.0):
    """The wide sheet over two raised hands: it sags between them, and its ends hang down outside. h0, h1: the hands' columns; out: columns beyond them; hang: rows its ends reach down."""
    d = np.maximum(np.maximum(h0 - 1.5 - XX, XX - h1 - 1.5), 0)
    t = np.clip((XX - h0 - 1.5) / (h1 - h0 - 3), 0, 1)
    top = y - 1.4 + 2.6 * np.sin(np.pi * t) + np.where(d > 0, .16 * d ** 1.6, 0)
    low = np.where(d > 0, y + hang - 1.2 * (d > out - 2) + .9 * np.sin(XX * 1.1), y + 1.5 + deep * np.sin(np.pi * t) ** .7)
    on = (YY >= top) & (YY <= low) & (d <= out)
    fold = np.where(d > 0, (np.floor(d) % 4 == 2), np.sin(XX * .9 + YY * .5) > .75)
    return rimmed(T, on, np.where(fold, 3.6, 5.2))
# ---- people. s skin, S its shade, l lit; h hair, H its light; e eye; n nose; m mouth; b brow; c a corner; r a hair tie
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .6), S=('it_skin', v - .8), n=('it_skin', v + .9), m=('it_skin', v - 2.0), c=('it_skin', v - .8), d=('it_skin', v - 1.8), b=('it_skin', v - 1.6), e=('it_hair', 0))


# the pizza maker, about forty: short black curls, bare head
MHEAD = ['...h.hh....',
         '..hhhHhhh..',
         '.hhHhhhHhh.',
         '.hhhhHhhss.',
         'hHhhhhssss.',
         'hhhHhsssss.',
         '.hhhSsssel.',
         '.hhsSsssssn',
         '..hsSsssss.',
         '....sssssm.',
         '.....sssss.',
         '.....SSs...']
MINK = dict(skin(6.0), h=('it_hair', .8), H=('it_hair', 2.6))
# the child, about seven: hair in a puff with a yellow tie
KHEAD = ['.hh........',
         'hHhh.hhh...',
         'hhhhrhhHhh.',
         '.hhrhhhhhh.',
         '..hhhhssss.',
         '..hhhSsssl.',
         '..hhSssesl.',
         '...hSsssssn',
         '....ssssss.',
         '....sssssm.',
         '.....ssss..',
         '.....Sss...']
KINK = dict(skin(3.4), h=('it_hair', .6), H=('it_hair', 2.2), r=('it_cloth_yellow', 6.4), l=('it_skin', 4.4), n=('it_skin', 5.0))


def edge(T, on, up, down):
    """Light along the upper edge of a limb and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def limb(T, a, b, c, sleeve, arm, wide=1.7, long=False):
    """An arm: shoulder a, elbow b, wrist c. The sleeve ends halfway to the elbow, or at the wrist when it is long. Returns where the hand is."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    low = thick(a, b, wide * .85, wide * .75) | thick(b, c, wide * .75, wide * .6)
    T.put(low, *arm)
    edge(T, low, .6, -.9)
    half = b if long else a + (b - a) * .6
    up = thick(a, half, wide * 1.05, wide * 1.05)
    if long:
        up |= thick(b, c, wide, wide * .8)
        T.put((shifted(up, 1, 0) | shifted(up, 0, 1)) & ~up & (T.isa(sleeve[0]) | T.isa('it_dough') & (XX > a[0] - 4)), sleeve[0], sleeve[1] - 1.6)
    T.put(up, *sleeve)
    edge(T, up, .7, -1.2)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    q = c + d * 1.4
    on = thick(q - d * .4, q + d * .4, 1.35, 1.3)
    T.put(on, *arm)
    T.lift(on & ~shifted(on, 0, 1), .7)
    return q


# ---- the maker's arms: one length in every pose. ARM pixels from shoulder to elbow, as many from elbow to the middle of the hand, and the hand's own two beyond it
ARM = 10.5
# hands, wider than the wrist; o marks the place the forearm runs to
HANDS = {'fist': ['.lll.', 'llssS', 'lsSsS', '.sssS'],                       # turned up, the thumb across
         'open': ['l.l.l', 'lslsl', 'lsssS', '.ssS.'],                       # fingers spread under the dough
         'hip': ['.lls.', 'lsssS', 'SsSsS'],                                 # flat on the hip or on the counter
         'grip': ['.lll.', 'lsSsS', 'lsSsS', '.SSS.']}                       # closed round a pole


def elbow(a, c, side):
    """The elbow between shoulder a and hand c, bent to one side: 1 to the right of the way there, -1 to the left."""
    a, c = np.array(a, float), np.array(c, float)
    d = c - a
    n = np.hypot(*d)
    return (a + c) / 2 + np.sqrt(max(0, ARM ** 2 - n ** 2 / 4)) * side * np.array((-d[1], d[0])) / n


def rod(T, a, b, ra, rb, name, v, clip):
    """One length of an arm, round: lit on the side to the upper left, shaded on the other."""
    on = thick(a, b, ra, rb) & clip
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = np.hypot(dx, dy)
    s = ((XX - a[0]) * dy - (YY - a[1]) * dx) / n
    s = s if -.6 * dy + .8 * dx <= 0 else -s                                  # positive: away from the light
    T.put(on, name, whole(v + .6 * (s < -.45 * ra) - 1.0 * (s > .45 * ra), 2))
    return on


def arm(T, a, c, side, hand, sleeve, bare, clip, part='both'):
    """Shoulder a, middle of the hand c, elbow to one side. Part: limb, hand or both."""
    e = elbow(a, c, side)
    if part != 'hand':
        d = (c - e) / max(1e-6, np.hypot(*(c - e)))
        rod(T, e, c - d * 1.6, 1.75, 1.5, *bare, clip)
        rod(T, a, e, 1.8, 1.75, *bare, clip)
        rod(T, a, np.array(a) + (e - np.array(a)) * .55, 2.3, 2.3, *sleeve, clip)
    if part != 'limb' and clip[min(N - 1, int(c[1]) + 1), 0]:                 # a hand behind the counter is not seen
        rows = HANDS[hand]
        T.sprite(rows, int(round(c[0])) - 2, int(round(c[1])) + 1, skin(bare[1] + .3))


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - .8 * (on & ~shifted(on, 1, 0)) + .8 * (on & ~shifted(on, -1, 0)) + .6 * (on & ~shifted(on, 0, 1)), 2))
    return on


def head(T, rows, ink, x, y, eye='on', mood='flat', left=False):
    """A head in profile. Eye: on, down, shut, up; mood: flat, glad, open."""
    r = [list(q) for q in rows]
    i = next(k for k, c in enumerate(r[6]) if c == 'e')
    if eye == 'down':
        r[6][i], r[7][i] = 'c', 'e'
    elif eye == 'up':
        r[6][i], r[5][i] = 's', 'e'
    elif eye == 'shut':
        r[6][i] = 'd'
    j = max(k for k, c in enumerate(r[9]) if c != '.')
    if mood == 'glad':
        r[9][j - 1], r[8][j - 2] = 'm', 'c'
    elif mood == 'open':
        r[10][j - 1 if len(r[10]) > j - 1 else -1] = 'm'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, ink, flip=left)
# ---- the tale by pose. Frame 0: the dough turns in the air above the fist.
# the dough: middle column and row from the fist, half width, half height, tilt, droop
D_AT = {0: (0, -8.6, 7.2, 4.0, -.16, 0), 1: (0, -7.6, 7.4, 3.8, .12, 0), 2: (0, -4.0, 7.6, 3.0, 0, 2.8), 3: (0, -8.4, 8.2, 4.0, .18, 0), 4: (0, -9.4, 8.8, 4.2, -.16, 0), 5: (0, -4.4, 9.0, 3.2, 0, 3.6),
        6: (0, -8.6, 9.6, 4.4, .16, 0), 7: (0, -16, 10, 4.4, -.10, 0)}
# the maker: looking left?, what the arms do, eye, mood
M_AT = {0: (1, 'up', 'up', 'glad'), 2: (1, 'catch', 'up', 'glad'), 3: (1, 'up', 'up', 'glad'), 5: (1, 'catch', 'up', 'glad'), 6: (1, 'up', 'up', 'glad'), 8: (1, 'up', 'up', 'flat'), 9: (1, 'low', 'up', 'flat'), 10: (0, 'low', 'on', 'flat'),
        11: (0, 'peel', 'on', 'flat'), 15: (0, 'fold', 'on', 'glad'), 18: (0, 'peel', 'on', 'glad'), 21: (1, 'look', 'up', 'flat'), 22: (1, 'both', 'up', 'glad'), 31: (1, 'let go', 'up', 'glad')}
# the child: eye, mood, a slice in the hand?, quarters of the pizza gone (4: an empty plate; 9: no plate)
K_AT = {0: ('on', 'glad', 1, 1), 1: ('down', 'flat', 1, 1), 2: ('shut', 'glad', 1, 1), 3: ('on', 'glad', 1, 2), 4: ('shut', 'glad', 1, 2), 6: ('up', 'glad', 1, 2), 8: ('up', 'open', 1, 3), 10: ('on', 'flat', 0, 4), 12: ('down', 'flat', 0, 4), 15: ('on', 'glad', 0, 4),
        20: ('on', 'glad', 0, 0), 22: ('up', 'open', 0, 0), 26: ('on', 'glad', 0, 0), 30: ('down', 'glad', 1, 1)}
# the peel: tip of the blade from the mouth's place, None: put away; the pizza in the oven: None or its stage
P_AT = {0: None, 11: (-12, 2), 12: (-6, 1), 13: (0, 0), 14: (-9, 1), 15: None, 18: (0, 0), 19: (-6, 3), 20: 'serve', 21: 'back', 22: None}
O_AT = {0: None, 13: 0, 15: 1, 16: 2, 17: 3, 19: None}


# the wide dough comes down: rows above the hands, half height, tilt, droop; and how it first lies on them: how far the ends hang, how deep it sags
FALL = [(-7.07, 2.8, .07, 2.8), (-4.07, 3.54, .02, .86), (-2.1, 2.8, -.06, 2.95)]
LAND = {True: (3.1, 2.4), False: (5, 3.4)}


LETGO = {True: (14, 12), False: (14, -2)}
BACK, TAIL = 7, 5
# the hands on the peel's pole, by pose: columns of the right and of the left one
GRIP = {11: (13, 4), 12: (16, 7), 14: (16, 7), 18: (19, 7), 19: (19, 9), 20: (19, 10), 21: (19, 10), (18, False): (18, 9), (19, False): (18, 9), (20, False): (18, 7)}


def ARMS(art, p, at):
    """The two arms in a pose: shoulder, middle of the hand, side of the elbow, kind of hand, row where the counter hides them."""
    x, y = PLAN[art]['me']
    fx, fy = PLAN[art]['fist']
    foot = PLAN[art]['counter'][0]
    l, r = np.array((x + 1.6, y + 14.4)), np.array((x + 9.6, y + 14.4))
    low = 26 if art else 20                                                   # the counter hides the hands on the face, never the elbows
    hips = ((l, np.array((x + 1.6, y + low)), 1, 'hip', foot), (r, np.array((x + 9.0, y + low)), -1, 'hip', foot))
    if at == 'let go':                                                        # the right hand is still on its way down
        return ((l, np.array((fx + .6, fy + (1.6 if art else 3))), -1, 'fist', foot), (r, np.array((x + LETGO[art][0], y + LETGO[art][1])), 1, 'open', foot))
    if at in ('up', 'catch'):                                                 # the fist under the dough, the other hand on the hip
        return ((l, np.array((fx + .6, fy + (1.6 if at == 'up' else 1 if art else 4))), -1, 'fist', foot), hips[1])
    if at == 'both':
        h0, h1, hy = hold(art, p)
        return ((l, np.array((h0, hy + 2.6)), -1, 'open', foot), (r, np.array((h1, hy + 2.6)), 1, 'open', foot))
    if at == 'fold' and art:                                                  # arms folded while it bakes
        return ((l, np.array((x + 8.4, y + 21.4)), 1, 'hip', foot), (r, np.array((x + 2.6, y + 23.4)), -1, 'hip', foot))
    if at in ('low', 'look') and not art:                                               # a hand to the brow, or to the back of the head
        return ((l, np.array((x - 2.0, y + 5)), -1, 'fist', foot), hips[1])
    if art:                                                                   # one hand on the hip, one on the counter
        return (hips[0], (r, np.array((x + 11.4, foot - .6)), -1, 'hip', None))
    return hips


def maker(T, art, p, part):
    P = PLAN[art]
    x, y = P['me']
    left, at, eye, mood = at_pose(M_AT, p)
    cloth, bare = ('it_paint_green', 5.6), ('it_skin', 5.8)
    foot = P['counter'][0]
    if part == 'body':
        body(T, [(x - .4, foot), (x + .2, y + 14.6), (x + 3, y + 11.6), (x + 8, y + 11.6), (x + 11, y + 14.6), (x + 11.4, foot)], *cloth)
        c = x + (1 if left else 3)
        T.put(box(c, y + 17, c + 7, foot), 'it_denim', 2.4)                   # a navy apron with its bib
        T.put(box(c, y + 17, c + 7, y + 17), 'it_denim', 4.0)
        head(T, MHEAD, MINK, x, y, eye, mood, left=bool(left))
        return
    if at == 'peel' or at == 'look' and art:
        return
    for s, c, side, hand, clip in ARMS(art, p, at):
        arm(T, s, c, side, hand, cloth, bare, YY < (64 if clip is None else clip))
    straps(T, art, p)


def straps(T, art, p):
    """The apron's two straps, over the shirt, once the sleeves are drawn."""
    x, y = PLAN[art]['me']
    c = x + (1 if at_pose(M_AT, p)[0] else 3)
    T.put((box(c + 1, y + 12, c + 1, y + 16) | box(c + 6, y + 12, c + 6, y + 16)) & T.isa('it_paint_green'), 'it_denim', 3.0)


def hold(art, p):
    """Where two raised hands hold the wide dough: their columns and its row."""
    x, y = PLAN[art]['me']
    if p in (29, 30):                                                         # they come together
        return (x - 6 - (p == 30), x + 13 - (p == 30), y - (6 if art else 5) + (p == 30))
    return (x - 6, x + 15, y - 7) if art else (x - 6, x + 15, y - 5)


def dough(T, art, p):
    x, y = PLAN[art]['me']
    fx, fy = PLAN[art]['fist']
    if p in D_AT:
        dx, dy, a, b, tilt, droop = D_AT[p]
        if art:
            disc(T, fx + 1 + dx, fy + dy, a, b, tilt, p * 1.7, droop)
        else:                                                                 # on the face the throws stay low, and the last one leaves past the clock, at the edge
            q = {0: -5, 1: -4.6, 2: -1, 3: -5, 4: -6, 5: -1, 6: -5, 7: -20}[p]
            disc(T, fx + (.4 if p == 5 else 1.6) if p < 7 else 1.5, fy + q, a * .96 if p < 7 else 7, b * .8, tilt * .7, p * 1.7, droop * .7)
        return
    h0, h1, hy = hold(art, p)
    c = (h0 + h1) / 2
    if 23 <= p < 26:
        k = p - 23
        if art:
            dy, b, tilt, droop = FALL[k]
            disc(T, c, hy + dy, 20, b, tilt, p, droop)
        else:
            disc(T, (-5, 4, c - 2)[k], hy + (-19, .4, .2)[k], (13, 16, 19)[k], 3.4, (.05, -.02, 0)[k], p, (0, 1, 3)[k])
    elif 26 <= p < 29:
        drape(T, h0, h1, hy, 8, *(LAND[art] if p == 26 else (10, 3.6) if art else (9, 3.4)))
    elif p == 29:                                                             # the edges are gathered in, twice, until it is small and thick again
        drape(T, h0, h1, hy, 3, 4, 3.0 if art else 2.6)
    elif p == 30:
        disc(T, c, hy + .6, 9.6, 3.3, 0, 2, 2.2)
    elif p == 31:
        disc(T, fx + 1, fy - 1.8, 6.4, 2.8, 0, 1, 2.0)


def child(T, art, p, part):
    P = PLAN[art]
    x, y = P['kid']
    eye, mood, slice_, _ = at_pose(K_AT, p)
    cloth, bare = ('it_neonrose', 6.4), ('it_skin', 3.6)
    if part == 'body':
        body(T, [(x + 1.4, 64), (x + 1, y + 15), (x + 3.4, y + 11.6), (x + 8, y + 11.6), (x + 11.4, y + 15), (x + 11.6, 64)], *cloth)
        T.put((T.name == T.index('it_neonrose')) & (YY > y + 13) & ((YY - y) % 4 == 0), 'it_dough', 7.0)          # pale stripes
        head(T, KHEAD, KINK, x, y, eye, mood, left=True)
        return
    f = P['counter'][0] + 3
    if slice_:
        near = eye != 'on'
        hx, hy = x - 6 - (not near), y + (12 if near else 14)
        limb(T, (x + 5, y + 15.6), (x + 1, y + 19), (hx + 3, hy + 2), cloth, bare, 1.5, True)
        T.sprite(['...rrr', '.crwrr', 'lcrrw.', 'lccr..', '.bc...'], hx, hy + 1, ink())
    else:
        limb(T, (x + 5, y + 15.6), (x + 1.2, y + 19), (x - 1.6, f), cloth, bare, 1.5, True)


def peel(T, art, p):
    P = PLAN[art]
    at = at_pose(P_AT, p)
    ox, oy = P['oven']
    x, y = P['me']
    if at is None:
        return
    if at == 'back' and not art:
        return
    if at in ('serve', 'back'):
        px, py = P['plate']
        tip = (px - 6 - BACK * (at == 'back'), py - 3)                        # laid down, then drawn back off the pizza
    else:
        tip = (ox + at[0], oy - 1 + at[1] - (p == 19 and not art))
    tail = (tip[0] - 34, tip[1] + (6 if art else 4)) if at not in ('serve', 'back') else (x - 12, P['counter'][0] - (TAIL if art else 4))
    m = lambda u: tail[1] + (tip[1] - tail[1]) * (u - tail[0]) / (tip[0] - tail[0])
    cloth, bare = ('it_paint_green', 5.6), ('it_skin', 5.8)
    u, w = GRIP.get((p, art), GRIP.get(p, (18, 9)))
    grips = [((x + 1.6, y + 14.4), np.array((w, m(w))), 1), ((x + 9.6, y + 14.4), np.array((u, m(u))), -1)]
    clip = YY < P['counter'][0]
    for s, c, side in grips:
        arm(T, s, c, side, 'grip', cloth, bare, clip, 'limb')
    straps(T, art, p)
    blade(T, tip, tail, 6.6 if at in ('serve', 'back') else 8.0)
    for s, c, side in grips:
        arm(T, s, c, side, 'grip', cloth, bare, clip, 'hand')
    if at_pose(O_AT, p) is None and p < 20 and p != 14:
        pizza(T, BAKE[0 if p < 15 else 3], tip[0], tip[1] + 2)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    wall(T, art)
    dome(T, art)
    mouth(T, art, p)
    k = at_pose(O_AT, p)
    if k is not None and p not in (13, 18):
        pizza(T, BAKE[k], P['oven'][0], P['oven'][1])
    maker(T, art, p, 'body')
    if 11 <= p < 20:
        peel(T, art, p)
        if k is not None and p in (13, 18):
            pizza(T, BAKE[k], P['oven'][0], P['oven'][1])
    counter(T, art)
    if not 11 <= p < 26:                                                      # the next pizza, topped, waits on its peel
        x, y = P['raw']
        x -= {26: 12, 27: 5}.get(p, 0)
        blade(T, (x, y + 1), (-9, y + 2), 9.0)
        pizza(T, RAW, x, y + 3)
    dough(T, art, p)
    maker(T, art, p, 'arms')
    child(T, art, p, 'body')
    _, _, _, gone = at_pose(K_AT, p)
    plate(T, art, gone)
    if p in (20, 21):
        peel(T, art, p)
    child(T, art, p, 'arm')
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the pizza kitchen')


if __name__ == '__main__':
    skies = {'plaster': [(y, pk.shade('it_plasterrose', 1.9)) for y in range(4, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
