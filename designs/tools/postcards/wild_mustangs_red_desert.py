"""wild-mustangs-red-desert: wild horses gallop through golden dust below painted buttes, from the Wyoming series on a 64x64 LED panel.

The picture. Golden hour in the Red Desert. Five mustangs run to the left, toward the low sun, strung out in a rising and falling line: a buckskin, a black, a pinto, a grey and a bay, manes and tails streaming. A long low
cloud of dust rolls out behind their legs, gold on its sunlit crowns and rose in its body. Behind stand buttes banded in maroon, coral, cream and lilac, cut by gullies. Silver sagebrush stands in small tufts.

The story, once a loop (48 frames at 200 ms). We keep pace with the band: the horses gallop in place in our view, while ground, sagebrush and dust slide away to the right, 2 px a step far off, 6 where the horses run
and 8 at our feet. The black draws ahead and the grey falls back; the dust thins a little and swells again; then each horse is back in its place and stride as the loop joins.

The gallop. Four poses drawn by hand in three sizes: gathered with all feet off the ground, hind feet landing, stretched out, front feet landing. Each pose holds for two frames. The bay, the ground and the dust step on the
odd frames and the other horses on the even ones, so that no more than 5% of the panel jumps at once.

The face. The buttes stand low under plain evening sky and climb only in the side columns; nothing at x 10-54 above row 28 changes.

The ramps `wy_*` and the small painting helpers are those of the series' opener, teton_meadow.py. New here, for others to copy: buttes (height, BEDS), the galloping horses (BIG, MID, SML, COAT), ground and SAGE
(a desert floor sliding in depths) and puffs, cloud and dusty (backlit dust)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wild-mustangs-red-desert'
FRAMES, SPEED = 48, 200
META = {"title": "Red Desert Mustangs", "category": "nature",
        "description": "A band of wild mustangs gallops across Wyoming's Red Desert at golden hour, in a long low cloud of sunlit dust, with painted buttes behind. "
                       "#wyoming #wildhorses #pixelart"}
TEXT = ('#0E1C52', '#520C3A')          # the series' day pair: a clock in night blue and a date in deep plum

# The series' ramps that this picture uses: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), rose (6-7), apricot (8), gold (9-10)
    'wy_evening': pk.make_ramp(['#5470CC', '#8488DE', '#B898DA', '#F0A2BC', '#FFBE96', '#FFE0A0']),
    # painted hills and red rock: wine shade (0-1), maroon (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'wy_red': pk.make_ramp(['#3A1A52', '#7A2A58', '#BC4450', '#EA7450', '#FFAA78', '#FFE2BC']),
    # yellow canyon rock and ochre earth: plum shade (0-1), rust rose (2-3), ochre (4-5), canyon yellow (6-7), pale (8-10)
    'wy_canyon': pk.make_ramp(['#5A2C64', '#9C4C62', '#DA8448', '#F8BC50', '#FFDE88', '#FFF6D2']),
    # travertine, pale stone, bare sand: blue shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'wy_travertine': pk.make_ramp(['#5A64A6', '#8C8CC6', '#C6AECE', '#F0CEBC', '#FFE8C0', '#FFFBEA']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # the desert floor in low sun: violet shade (0-1), plum (2-3), dusty rose (4-5), terracotta rose (6-7), apricot (8), gold (9-10)
    'wy_desert_floor': pk.make_ramp(['#3A2A68', '#6A3E74', '#A25C78', '#D0807A', '#F2AE7C', '#FFDC9C']),
    # dust with the sun behind it: mauve (0-2), rose (3-4), salmon (5-6), apricot (7), gold (8), pale gold (9-10)
    'wy_desert_dust': pk.make_ramp(['#80588C', '#B87492', '#E6948C', '#FCB67C', '#FFD47C', '#FFF2B8']),
})
FINE = ('wy_evening',)                   # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the buttes

# the beds, one set for all the buttes, from the ground up: (how thick, ramp, step in the sun, step in shade)
BEDS = [(3, 'wy_red', 4.4, 2.4), (1.5, 'wy_travertine', 3.8, 2.6), (3.5, 'wy_red', 6.4, 3.8), (2, 'wy_red', 3.2, 1.6), (1.3, 'wy_canyon', 9.0, 3.4), (3.5, 'wy_red', 5.8, 3.4), (1.5, 'wy_travertine', 3.8, 2.6),
        (2.5, 'wy_red', 3.4, 1.6), (3, 'wy_red', 6.8, 3.8), (1.3, 'wy_canyon', 9.2, 3.6), (40, 'wy_red', 5.6, 3.2)]
SUB = 4
LIGHT = (-0.78, 0.38, 0.50)            # toward the sun (right, toward us, up): low on the left


def height(cores, x, z):
    """The land's height at places (x across, z away from us). cores: (line of (x, z) corners, radius, top, cliff, slope): a flat top round a line, a sheer cliff at its rim, and below it a skirt that falls more gently
    the further it goes. The skirts follow the rim's bays and noses, which makes rounded ribs with sharp gullies between them."""
    h = np.zeros_like(x)
    wx, wz = x + 2.2 * (vn(x + 40, z + 40, 3.6, 3) - 0.5), z + 2.2 * (vn(x + 40, z + 40, 3.6, 9) - 0.5)
    for line, radius, top, cliff, slope in cores:
        d = np.full_like(x, 99.0)
        for (x0, z0), (x1, z1) in zip(line, line[1:]):
            t = np.clip(((wx - x0) * (x1 - x0) + (wz - z0) * (z1 - z0)) / ((x1 - x0) ** 2 + (z1 - z0) ** 2 + 1e-9), 0, 1)
            d = np.minimum(d, np.hypot(wx - x0 - t * (x1 - x0), wz - z0 - t * (z1 - z0)))
        d = d - radius
        h = np.maximum(h, top - np.where(d < 0, 0.0, cliff * np.clip(d / 0.8, 0, 1) + slope * np.clip(d - 0.5, 0, None) ** 0.85))
    return h


def buttes(T, cores, base, tilt=0.30, haze=0.0):
    """Painted buttes standing on row `base`, seen from a little above: one ray per sample, each pixel given whole to the bed it shows most of and to sun or shade."""
    q = (np.arange(N * SUB) + 0.5) / SUB - 0.5
    X, Z = np.meshgrid(q, np.arange(0, 46, 0.4))
    H = height(cores, X, Z)
    gz, gx = np.gradient(H, 0.4, 1 / SUB)
    face = (-gx * LIGHT[0] + gz * LIGHT[1] + LIGHT[2]) / np.sqrt(gx ** 2 + gz ** 2 + 1)
    row = base - H - tilt * Z
    see, low = np.full((N * SUB, N * SUB), -1), np.full(N * SUB, N * SUB * 1.0)
    for j in range(row.shape[0]):                            # nearest first: each column keeps what rises above all before it
        r = np.ceil((row[j] + 0.5) * SUB)
        for x in np.nonzero((r < low) & (H[j] > 0.2))[0]:
            see[max(0, int(r[x])):int(min(low[x], (base + 1) * SUB)), x] = j
        low = np.where(H[j] > 0.2, np.minimum(low, r), low)
    jj, ii = np.maximum(see, 0), np.broadcast_to(np.arange(N * SUB), see.shape)

    def cells(a):
        return a.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, -1)
    on = cells(see >= 0).mean(2) >= 0.5
    level = H[jj, ii] + 1.0 * (vn(ii / SUB, 0 * ii, 6.0, 21) - 0.5)
    bed = np.clip(np.searchsorted(np.cumsum([b[0] for b in BEDS]), level), 0, len(BEDS) - 1)
    bed = np.stack([(cells(bed) == k).sum(2) for k in range(len(BEDS))]).argmax(0)
    light = np.clip(cells(face[jj, ii]).mean(2), 0, 1)
    up = np.select([light > 0.66, light > 0.46, light > 0.30], [1.0, 0.8, 0.45], 0.0)
    for k, (_, ramp, sun, shade) in enumerate(BEDS):
        T.put(on & (bed == k), ramp, whole(shade + (sun - shade) * up + haze, 2))
    return on


# ---- the horses, by hand, facing right (they are turned over to run left). B coat, L back and neck in the light, D belly in shade, H head, l brow in the light, h muzzle, e ear, m mane, t tail, K near leg, F far leg

BIG = {
    'gather': ['................m.e....',
               '.............mmmHHl....',
               '...........mmmBHHHHl...',
               '..........mmBBBBHHHHh..',
               '.ttt......mmBBBB..HHh..',
               'ttttttLLLLBBBBBB.......',
               't...BBBBBBBBBBBl.......',
               '....BBBBBBBBBBBBl......',
               '....BBBBBBBBBBBB.......',
               '....BBBBDDDDBBB........',
               '.....BKFF...FBKK.......',
               '......KKFF..FF.KK......',
               '.......KKFF.F.KK.......',
               '........KK...KK........'],
    'push': ['.................m.e...',
             '..............mmHHl....',
             '...........mmmmHHHHl...',
             '..........m.mmBBHHHHh..',
             '...........mBBBBB.HHh..',
             '.ttt.LLLLLBBBBBB.......',
             'ttttBBBBBBBBBBBBl......',
             'tt..BBBBBBBBBBBBl......',
             't...BBBBBBBBBBBBB......',
             '....BBB.DDDDBBBKKK.....',
             '....KKFF....FF...KK....',
             '...KK..FF....FF.KK.....',
             '...K....FF..FF.........',
             '...KK...F..............',
             '....K...FF.............'],
    'stretch': ['.................m.e...',
                '.............mmmHHl....',
                'tt........mmmmBHHHHl...',
                'tttt.......mmBBBHHHHh..',
                '..tttLLLLLmBBBBB..HHh..',
                '....BBBBBBBBBBBBl......',
                '....BBBBBBBBBBBBl......',
                '....BBBBBBBBBBBB.......',
                '...BBBB.DDDDBBBKKK.....',
                '...KKFF.....FFF.KKKK...',
                '..KK..FF......FF...KKK.',
                '.KK....FF.......FF.....',
                'KK......FF........FF...'],
    'land': ['..................m.e..',
             '.tt...........mmmHHl...',
             'ttttt......mmmmBHHHHl..',
             '..tttLLLLLmmmBBBHHHHHh.',
             '....BBBBBBBmBBBBB..HHh.',
             '....BBBBBBBBBBBBl......',
             '....BBBBBBBBBBBBl......',
             '...BBBBBDDDBBBB........',
             '..KKKBFF....BBKK.......',
             '.KK...FF....FF.KK......',
             'KK...FF......FF.K......',
             '.KK.FF........F.K......',
             '.....FF......FF.KK.....'],
}
MID = {
    'gather': ['............m.e...',
               '..........mmHl....',
               '.......mmmBHHHl...',
               '.tt.....mBBBHHHh..',
               'ttttLLLLBBBB..Hh..',
               't..BBBBBBBBBl.....',
               '...BBBBBBBBBl.....',
               '...BBBDDDBBB......',
               '....BKF..FBKK.....',
               '.....KKF.FF.K.....',
               '......KK...KK.....'],
    'push': ['.............m.e..',
             '...........mmHl...',
             '........mmmBHHHl..',
             '.......m.mBBBHHHh.',
             '.tttLLLLBBBBB..Hh.',
             'ttt.BBBBBBBBl.....',
             't..BBBBBBBBBB.....',
             '...BBB.DDDBBKK....',
             '...KKFF..FF..K....',
             '..KK..F...F.KK....',
             '..K...F...........',
             '..KK..FF..........'],
    'stretch': ['.............m.e..',
                '..........mmmHl...',
                'tt.....mmmBHHHHl..',
                'tttt....mBBBHHHHh.',
                '..ttLLLLBBBB...Hh.',
                '...BBBBBBBBBl.....',
                '...BBBBBBBBB......',
                '..BBB.DDDBBKKK....',
                '..KKFF....FF.KK...',
                '.KK..FF.....FF.KK.',
                'KK....FF......F...'],
    'land': ['..............m.e.',
             'tt..........mmHl..',
             'tttt....mmmmHHHHl.',
             '..ttLLLLmmBBBHHHHh',
             '...BBBBBBBBBB...Hh',
             '...BBBBBBBBBl.....',
             '..BBBBDDDBBBB.....',
             '.KKKFF...FBKK.....',
             'KK..FF...FF.K.....',
             '.KK.F.....F.K.....',
             '..........F.KK....'],
}
SML = {
    'gather': ['..........m.e..',
               '........mmHl...',
               '.t....mmBHHHl..',
               'tttLLLLBBB.Hh..',
               't.BBBBBBBl.....',
               '..BBBBBBB......',
               '..BBDDDBB......',
               '...KKF.FKK.....',
               '....KK..KK.....'],
    'push': ['...........m.e.',
             '.........mmHl..',
             '.......mmBHHHl.',
             '.ttLLLLBBBB.Hh.',
             'tt.BBBBBBBl....',
             't.BBBBBBBB.....',
             '..BB.DDBBKK....',
             '..KK.F..F.K....',
             '.KK..F...KK....',
             '..K..FF........'],
    'stretch': ['..........m.e..',
                '........mmHl...',
                'tt....mmBHHHl..',
                '.ttLLLLBBBB.Hh.',
                '..BBBBBBBl.....',
                '..BBBBBBB......',
                '.BB.DDDBBKK....',
                '.KKFF...F.KKK..',
                'KK..FF...FF....'],
    'land': ['...........m.e.',
             't........mmHl..',
             'ttt....mmBHHHl.',
             '..tLLLLBBBBBHHh',
             '..BBBBBBBBl..h.',
             '..BBBBBBBB.....',
             '.BBBDDDBBB.....',
             'KK.FF..FBK.....',
             '.K..F..F.K.....',
             '.......F.KK....'],
}
SIZES = {'BIG': BIG, 'MID': MID, 'SML': SML}
STRIDE = ('gather', 'push', 'stretch', 'land')
COAT = {
    'bay': dict(B='#8C3C30', L='#F09A50', H='#8C3C30', l='#FFB468', h='#3C2040', m='#2E1C40', t='#2E1C40', e='#4A2438', D='#642C40', K='#3E2444', F='#5A3452'),
    'black': dict(B='#33264E', L='#C08A78', H='#33264E', l='#D09C80', h='#1E1638', m='#1E1638', t='#1E1638', e='#1E1638', D='#241A40', K='#241A40', F='#443260'),
    'buckskin': dict(B='#E8AC58', L='#FFEAA8', H='#E8AC58', l='#FFEAA8', h='#4A2E48', m='#3C2442', t='#3C2442', e='#5A3440', D='#B4784C', K='#3E2644', F='#5C3A54'),
    'grey': dict(B='#A8A6C8', L='#FFEAC8', H='#BCB8D4', l='#FFF0D0', h='#5A5684', m='#EDE2EA', t='#EDE2EA', e='#8886B0', D='#7C78A8', K='#6C6898', F='#8A7EA4'),
    'pinto': dict(B='#F4E4DC', L='#FFF8E0', H='#A4482C', l='#FFB468', h='#F8E8DC', m='#4A2232', t='#4A2232', e='#6A3030', D='#B8A0C0', K='#E0CCD0', F='#A08AAC', P='#A4482C', p='#F09A50', q='#783A44'),
}


def horse(size, pose, coat, left=True):
    """One horse as {(column, row above the ground): colour}."""
    rows, ink = SIZES[size][pose], COAT[coat]
    up = {'gather': 1, 'push': 0, 'stretch': 1, 'land': 0}[pose]
    out, wide = {}, len(rows[0])
    back = next(j for j, r in enumerate(rows) if 'LLLL' in r)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                if coat == 'pinto' and (i, j - back) in PATCH:
                    ch = {'B': 'P', 'L': 'p', 'D': 'q'}.get(ch, ch)
                c = ink[ch]
                if ch in 'BP' and j - back >= len(rows) // 4 and i < wide * 0.7:
                    c = pk.mix(c, ink['D' if ch == 'B' else 'q'], 0.4)      # the barrel turns away from the light
                out[(wide - 1 - i if left else i), j - len(rows) + 1 - up] = c
    return out


# the pinto's chestnut patches, (column, row below the back) from the rump: a big one over the rump and flank and one on the shoulder
PATCH = [(5, 0), (6, 0), (4, 1), (5, 1), (6, 1), (7, 1), (4, 2), (5, 2), (6, 2), (7, 2), (5, 3), (6, 3), (7, 3), (11, 2), (12, 1), (13, 1), (12, 2), (13, 2), (14, 2), (12, 3), (13, 3), (14, 3), (13, 4)]

# ---- the plan

STEP, STEPS = 6, FRAMES // 2           # pixels of ground a step; a step every second frame

# the land as cores: (line of corners, radius, top, cliff, slope)
ART_LAND = [([(5, 22), (12, 20), (15, 22)], 2.2, 20, 3.5, 2.7), ([(18, 22), (22, 23)], 1.8, 16.5, 3, 2.3), ([(-4, 24), (6, 23)], 2.4, 12, 3.5, 2.0), ([(24, 23), (28, 24)], 1.4, 11, 4, 2.2), ([(14, 18), (12, 12)], 0.8, 10, 1, 1.9),
            ([(27, 22), (33, 15)], 0.6, 7, 1, 1.5), ([(3, 20), (1, 12)], 0.6, 8, 1, 1.8), ([(56, 30), (61, 28), (70, 30)], 1.8, 11, 4, 2.0), ([(48, 30), (50, 30)], 0.8, 6, 2, 1.8), ([(60, 26), (56, 20)], 0.6, 6, 1, 1.4)]
FACE_LAND = [([(-6, 14), (-1, 13), (2, 14)], 1.8, 17.5, 3, 2.2), ([(7, 14), (10, 15)], 1.2, 9.5, 3, 2.0), ([(12, 14), (18, 13)], 1.2, 5.5, 1.5, 1.4), ([(3, 11), (6, 6)], 0.6, 8, 1, 1.8), ([(26, 16), (34, 15)], 0.8, 4.5, 1, 1.2),
             ([(60, 15), (63, 14), (72, 15)], 1.6, 13.5, 4.5, 2.4), ([(52, 15), (55, 15)], 1.0, 6.5, 2.5, 1.8), ([(42, 16), (46, 16)], 0.6, 4, 1, 1.4), ([(62, 11), (59, 6)], 0.6, 7, 1, 1.7)]

PLAN = {
    True: dict(
        sky=[(0, 2.75), (6, 4.75), (12, 6.75), (18, 8.5), (30, 9.75)], glow=(0, 26, 30, 1.2, 0.6), hor=33, land=ART_LAND, base=34,
        band=[dict(x=0, foot=56, size='BIG', first=2, coat='buckskin', odd=1), dict(x=17, foot=45, size='MID', first=3, coat='black', odd=1), dict(x=22, foot=60, size='BIG', first=0, coat='pinto', odd=1),
              dict(x=36, foot=42, size='SML', first=2, coat='grey', odd=1), dict(x=44, foot=54, size='MID', first=1, coat='bay', odd=0)]),
    False: dict(
        sky=[(0, 2.75), (9, 4.5), (18, 6.5), (26, 8.5), (36, 9.75)], glow=(0, 34, 26, 1.0, 0.6), hor=38, land=FACE_LAND, base=39,
        band=[dict(x=0, foot=58, size='BIG', first=2, coat='buckskin', odd=1), dict(x=17, foot=48, size='MID', first=3, coat='black', odd=1), dict(x=22, foot=61, size='BIG', first=0, coat='pinto', odd=1),
              dict(x=36, foot=45, size='SML', first=2, coat='grey', odd=1), dict(x=44, foot=56, size='MID', first=1, coat='bay', odd=0)]),
}
# sagebrush by hand, in three sizes: thin upright sprigs with gaps between, pale at their tips toward the sun; letters are steps of the sage's ramp (j: 0 to s: 9)
BRUSH = [['.pq', 'mok'], ['..q..', 'p.oq.', 'noponm', 'lmnml.'], ['...q..p...', '.q.pq.oq..', '.popqoponp', 'nopnoonpom', 'mnmlnmlnml', '.lkmlklk..']]
# where the sagebrush stands: (row below the horizon, share of its lap, kind), the near ones counted from the panel's foot
SAGE = [(1, 0.1, 0), (1, 0.42, 0), (2, 0.7, 0), (8, 0.62, 1), (9, 0.9, 1), (2, 0.08, 2), (3, 0.45, 2), (2, 0.74, 2)]


def speed(deep):
    """How far the ground slides in a step, by its rows below the horizon: 2 px far off, STEP where the horses run, 8 px at our feet."""
    return int(np.interp(deep, [0, 4, 8, 12, 27, 29], [2, 2, 4, 6, 6, 8]))


def ground(T, hor, n, brush=True):
    """The desert floor at step n: lit far off and shaded near us, with long low streaks and sagebrush that slide past under the running band."""
    d = np.clip((YY - hor) / (N - hor), 0, 1)
    s = np.zeros((N, N))
    for y in range(hor, N):
        lap = max(speed(y - hor) * STEPS, 48)
        x = (np.arange(N) - speed(y - hor) * n) % lap
        row = np.full(N, y * 1.4)
        s[y] = vn(x, row, 8.0, 4) * (1 - x / lap) + vn(x - lap, row, 8.0, 4) * x / lap - 0.5
    T.put(YY >= hor, 'wy_desert_floor', whole(np.clip(6.6 - 4.2 * d ** 0.7 + 1.8 * s, 2, 8), 1))
    for r, at, kind in SAGE if brush else ():
        r = N - 1 - hor + r if kind == 2 else r
        lap = max(speed(r) * STEPS, 48)
        x = (at * lap + speed(r) * n) % lap
        for q in range(-1, 2):
            T.sprite(BRUSH[kind], int(x + q * lap) - 10, hor + r, inks('wy_sage', 0.0 if kind == 2 else 0.6))


# how far each horse runs ahead (minus: to the left) or falls back, by step, easing between these places
DRIFT = {'buckskin': [(0, 0), (6, 1), (12, 2), (18, 1), (24, 0)], 'black': [(0, 0), (5, -1), (10, -3), (16, -2), (24, 0)], 'pinto': [(0, 0), (8, 1), (15, -1), (24, 0)], 'grey': [(0, 0), (6, 2), (12, 3), (19, 1), (24, 0)], 'bay': [(0, 0), (8, 1), (16, 1), (24, 0)]}


def place(H, n):
    """A horse's left column at step n."""
    return H['x'] + int(np.floor(np.interp(n % STEPS, *zip(*DRIFT[H['coat']])) + 0.5))


# the dust's size by step: thickest as the loop joins, thinning to its least half-way, then swelling again
SWELL = [1.14 - 0.24 * (0.5 - 0.5 * np.cos(2 * np.pi * (i - 1) / STEPS)) for i in range(STEPS)]


def puffs(P, n):
    """The puffs of dust at step n: (column, row of the middle, half width, half height, strength, seed). Each step of each horse leaves one behind its hooves; it falls back with the ground, swells, rises a little and thins."""
    out = []
    for i, H in enumerate(P['band']):
        wide = {'BIG': 23, 'MID': 18, 'SML': 15}[H['size']]
        for age in range(10):
            t, j = age / 9, (n - age) % STEPS
            x = place(H, n - age) + STEP * age
            big = wide / 22 * (0.85 + 0.5 * _hash(j, i, 5)) * SWELL[(n - age // 2) % STEPS]
            rx, ry = (3.4 + 7.0 * t ** 0.7) * big, (1.8 + 3.4 * t ** 0.7) * big
            cy = H['foot'] - 0.6 * ry - 8.5 * t * (0.4 + _hash(j, i, 8)) * big
            out.append((x + wide * 0.75 + 3 * (_hash(j, i, 11) - 0.5), cy, rx, ry, (0.35, 0.6, 0.85, 1, 1, 0.9, 0.75, 0.55, 0.35, 0.18)[age], 7 * j + i))
    return out


def cloud(P, n):
    """Thickness and tone of the dust at step n."""
    thick, crown = np.zeros((N, N)), np.zeros((N, N))
    for x, y, rx, ry, much, seed in puffs(P, n):
        rag = 1 + 0.7 * (vn(XX - x + 40, YY - y + 40, 2.4, seed) - 0.5)
        u, v = (XX - x) / (rx * rag), (YY - y) / (ry * rag)
        a = np.clip(1.6 * (1 - np.sqrt(u * u + v * v)), 0, 1) * much
        crown = np.where(a > 0.5 * thick, crown + (np.clip(-0.35 * u - 1.0 * v, -1, 1) - crown) * np.clip(1.5 * a, 0, 1), crown)
        thick = np.maximum(thick, a) + 0.25 * np.minimum(thick, a)
    return thick, crown


def dusty(im, thick, crown, most=0.92, much=1.0, under=None):
    """The picture with dust over it, in four thicknesses so that billows keep an edge. under: the same picture without sagebrush."""
    thick = thick * much
    w = np.select([thick > 0.75, thick > 0.5, thick > 0.3, thick > 0.14], [most, 0.72 * most, 0.46 * most, 0.22 * most], 0.0)[..., None]
    tone = np.where(thick > 0.5, 7.2 + 2.6 * crown - 2.8 * np.clip(thick - 0.4, 0, 1), 6.4 + 0.8 * crown)      # gold on the sunlit crowns, rose in the body; thin dust is salmon, as gold over plum goes khaki
    if under is not None:                                      # green and gold make khaki: the sagebrush fades first
        im = im + (under - im) * np.minimum(1, 2 * w)
    return im * (1 - w) + colours('wy_desert_dust', whole(np.clip(tone, 3.6, 9.4), 1)) * w


_STILL = {}


def backdrop(art):
    """What never changes: the sky and the buttes, too far off to move."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], P['glow'], 'wy_evening')
        buttes(T, P['land'], P['base'])
        T.put((YY > P['base'] - 2.6 * vn(XX, 0 * YY, 2.6, 17)) & (YY <= P['base']), 'wy_desert_floor', 7.0)
        _STILL[art] = T
    return _STILL[art]


def frame_at(k, art):
    """Frame k: backdrop, sliding ground, dust, then the horses from the farthest to the nearest, each with a thin veil of dust over its hind legs."""
    P = PLAN[art]
    T = Tones()
    over(T, backdrop(art))
    n = (k + 1) // 2                                          # ground and dust step on the odd frames, most of the horses on the even ones
    ground(T, P['hor'], n, False)
    bare, im = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    T.lay(bare)
    ground(T, P['hor'], n)
    T.lay(im)
    thick, crown = cloud(P, n)
    im = dusty(im, thick, crown, under=bare)
    for H in sorted(P['band'], key=lambda q: q['foot']):
        m = (k + 1 - H['odd']) // 2
        x = place(H, m)
        shade = (np.abs(XX - x - 12) / 10) ** 2 + (np.abs(YY - H['foot'] - 0.6) / 1.2) ** 2 <= 1
        im[shade] = im[shade] * 0.6 + colours('wy_desert_floor', np.array(1.0)) * 0.4
        for (a, b), c in horse(H['size'], STRIDE[(m + H['first']) % 4], H['coat']).items():
            if 0 <= x + a < N and 0 <= H['foot'] + b < N:
                im[H['foot'] + b, x + a] = rgb(c)
        low = thick * np.clip((YY - H['foot'] + 5) / 4, 0, 1) * (YY <= H['foot'] + 1) * (XX > x + 5)
        im = dusty(im, low, crown, 0.45, 0.8)
    return im


def held(fr):
    """Where a hoof leaves a pixel a frame before dust or brush reaches it, the ground would blink there: the pixel keeps the colour of the frame before instead."""
    L, count = pk.lightness(fr), 0
    for y, x in zip(*np.nonzero(np.ptp(L, axis=0) > 8)):
        for k in range(FRAMES):
            a, b, c = L[k - 1, y, x], L[k, y, x], L[(k + 1) % FRAMES, y, x]
            peaks = pk._peaks(L[:, y, x], 8.0)
            if not any((q - p) % FRAMES < 3 for p, q in zip(peaks, peaks[1:] + peaks[:1]) if len(peaks) > 1):
                break
            if min(abs(b - a), abs(c - b)) > 4 and (b - a) * (c - b) < 0:
                fr[k, y, x], L[k, y, x], count = fr[k - 1, y, x], a, count + 1
    print('held:', count, 'pixel-frames')
    return fr


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = held(np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'band')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('wy_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for coat in COAT.values() for c in coat.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
