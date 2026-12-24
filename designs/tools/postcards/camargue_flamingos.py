"""camargue-flamingos: flamingos march in step across a shallow lagoon at rose dusk, and the one in front misses the turn; France, the opener, on a 64x64 LED panel.

The picture. The view is from the edge of a wide shallow lagoon in the Camargue, a little above the water. The sun has set behind the far shore: rose and peach lie low in the sky, steel violet above. A low dark line of scrub and short reeds closes the water, and two white horses stand on it against the sky. Six flamingos stand in front, four in one row and two a little nearer, tall
against the darker water; a paler crowd stands far behind them. Their images lie broken in the rose and steel water.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The troop marches to the right with straight necks, in quick small steps, heads flicking left and right in time. At one beat all turn on the spot and march back, except the one in front: it has not noticed and walks on alone, flicking its head with great conviction. It stops with one foot in the air,
looks back, turns round, and hurries after the others with half-open wings that show coral and black. The others wait, every head turned to it. A horse that had let its head sink looks up. As it comes close the last of them looks away, the troop turns round again, and the late one, slipping into its place, is once more in front.

How the loop closes. The march goes there and back over the same water, so every bird ends in the column, the drawing and the step it began in, all of them in view the whole time. The late one is in front at the end because all the others turned. The ripples slide by whole repeats of their pattern. The horse lifts its head at the splashing and is still looking when the loop
begins again; its head sinks again while the troop turns.

Time. Three of the far row step on the first frame of the beat, the two nearer ones and the leader on the second; heads turn on the other frame than feet. So the birds keep one rhythm, and no more than a twentieth of the panel jumps in brightness in one step.

The face. The far shore lies nine rows lower than in the art, on row 29, and nothing changes at x 10-54 above row 28: the clock and date have plain dusk sky and the light text pair. Both versions share the same birds and the same tale.

Facts, from written sources (Birds of the World, Birdfact and the Slimbridge wetland centre's pages on greater flamingos, a study of the displays of wild birds in the Camargue by Tour du Valat's researchers, breed pages on the Camargue horse). Group displays run there from November to May, in groups of some tens. In the march the birds move closely together one way and then
another; in head-flagging they stretch the neck up and turn the head from side to side; in the wing salute they show the coral and black of the wings. The bird stands 1.1 to 1.5 m tall, its bill is bent, pink with a black tip. The horse is 1.35 to 1.5 m at the shoulder, born dark and white when grown.

Sizes. The birds are 25 to 29 px from the water to the crown with the neck stretched, about 1.5 m with the shins under water, so 19 px to the metre. The horses are 8 px at the back and 12 to the ear, so 5 to 6 px to the metre, about three and a half times as far away. The crowd is 8 px high.

Where it departs from them. A real troop is larger and closer than six birds. The late bird and the ones that wait for it are a tale: in life the wing flash is a display, not haste. The horses stand nearer and larger against the sky than a far shore would show them, so that they read. Head-flagging is slower here than in life, which keeps the picture calm.

Set here for the series: the fr_* ramps and the text pairs; `bird`, `troop`, `leader`, `crowd`, `mirrored`, `lagoon`, `shore`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'camargue-flamingos'
FRAMES, SPEED = 48, 200
META = {"title": "Flamingo Dance", "category": "nature",
        "description": "Rose dusk on a shallow Camargue lagoon: flamingos march in step with their necks held high, and the one in front has not noticed that everybody has turned round. "
                       "#flamingo #camargue #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'fr_rosedusk': pk.make_ramp(['#272F58', '#4B4574', '#87507C', '#CB7488', '#F2AA94', '#FFE0B8']),
    'fr_lagoon': pk.make_ramp(['#1E274A', '#33446C', '#536288', '#8A7698', '#CE8E9C', '#F8C6B2']),
    'fr_flamingo': pk.make_ramp(['#1C1426', '#8A2C4C', '#DA5868', '#F08E90', '#F9C2B6', '#FFEEE0']),
    'fr_whitehorse': pk.make_ramp(['#3A3654', '#6C6484', '#A094AA', '#CCBCC4', '#EADAD4', '#FFF4E8']),
    'fr_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'fr_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
})
FINE = ('fr_rosedusk', 'fr_lagoon')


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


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
# hor: the row of the far shore's waterline; foot: the row at which the birds' legs enter the water
PLAN = {
    True: dict(hor=20, foot=49, sky=[(0, 0.4), (6, 2.0), (11, 3.8), (15, 5.8), (19, 8.2)], cloud=[(36, 3, 27, .7), (30, 4, 25, 1.5), (0, 7, 17, .8), (0, 8, 12, 1.4), (40, 9, 14, .9), (18, 12, 13, 1.2)],
               horses=[(3, 0, 'up'), (44, 0, 'looks')]),
    False: dict(hor=29, foot=58, sky=[(0, 0.6), (10, 1.8), (22, 3.4), (24, 3.9), (28, 8.0)], cloud=[(0, 9, 7, .8), (0, 10, 5, 1.4), (57, 14, 6, .8), (59, 15, 4, 1.4), (22, 26, 17, 1.0)],
                horses=[(0, 1, 'up'), (47, 0, 'looks')]),
}


# ---- the birds, drawn looking right; column 7 stands over the middle of the feet

BODY = ['.........nno....',
        '....ppppnnno....',
        '..ppbbbbbnno....',
        '.pbbcccbbbbb....',
        'kbcccccccbbb....',
        '.kkccccdbbb.....',
        '...ddddddd......',
        '.....ddd........']
FRONT = ['.......no.......',
         '......nnno......',
         '.....pnnnnb.....',
         '....pbnnnnbc....',
         '....cbbbbbbd....',
         '....ccbbbbdd....',
         '.....cbbbdd.....',
         '......dddd......']
HEAD = ['..........pph...',
        '.........phehb..',
        '.........nnhbbb.',
        '.........no..bK.',
        '.........no..K..']
NECK = '.........no.....'
FHEAD = ['.......pph......',
         '......phehb.....',
         '.......nhbbb....',
         '.......no.bK....',
         '.......no.K.....']
FNECK = '.......no.......'
# legs, from the body down to the water: apart, passing (one lifted, its foot trailing), apart again, passing; g the near leg, f the far one
LEGS = [['......f.g.......', '......f.g.......', '......f..g......', '......f..g......', '.....F...G......', '.....f...g......', '.....f...g......', '.....f...g......', '.....f...g......'],
        ['.......gf.......', '.......g.f......', '.......g.f......', '.......g..F.....', '.......G.f......', '.......gf.......', '.......g........', '.......g........', '.......g........'],
        ['......g.f.......', '......g.f.......', '......g..f......', '......g..f......', '.....G...F......', '.....g...f......', '.....g...f......', '.....g...f......', '.....g...f......'],
        ['.......fg.......', '.......f.g......', '.......f.g......', '.......f..G.....', '.......F.g......', '.......fg.......', '.......f........', '.......f........', '.......f........']]
STAND = ['......f.g.......'] * 4 + ['......F.G.......'] + ['......f.g.......'] * 4
# running, the wings half open: coral inside, black along the feathers' ends; the first with the wings up, the second with them spread behind
RUN = [['kk.k................',
        'kkkkk.......pph.....',
        '.kkkkk.....phehb....',
        '.kkkkrr....nohbbb...',
        '..kkkrrr...no..bK...',
        '..kkrrrrr..no..K....',
        '...krrrrr.nno.......',
        '....rrrrrrnno.......',
        '...prrrrrbnno.......',
        '..pbbrrrrbnno.......',
        '.pbbbbrrbbbb........',
        'kbcccccccbbb........',
        '.kkccccdbbb.........',
        '...ddddddd..........',
        '.....ddd............'],
       ['............pph.....',
        '...........phehb....',
        '...........nohbbb...',
        '...........no..bK...',
        '...........no..K....',
        '..........nno.......',
        'kk.k......no........',
        'kkkkkkrr.bno........',
        '.kkkkrrrrbno........',
        '...kkrrrrbno........',
        '.pbbrrrrbbbb........',
        'kbcccccccbbb........',
        '.kkccccdbbb.........',
        '...ddddddd..........',
        '.....ddd............']]
RUNLEGS = [['......f..g..........', '.....f....g.........', '.....f....g.........', '....f......g........', '...F.......G........', '...f......g.........', '..f.......g.........', '..f.......g.........', '.f........g.........'],
           ['.......fg...........', '.......f.g..........', '.......f..g.........', '.......f...G........', '......F...g.........', '......f..g..........', '......f.............', '......f.............', '......f.............']]
INK = dict(n=('fr_flamingo', 6.4), p=('fr_flamingo', 7.5), h=('fr_flamingo', 7.0), b=('fr_flamingo', 5.6), c=('fr_flamingo', 4.8), d=('fr_flamingo', 3.8), k=('fr_flamingo', 0.4), K=('fr_flamingo', 0.0), e=('fr_flamingo', 0.6),
           g=('fr_flamingo', 4.4), G=('fr_flamingo', 3.4), f=('fr_flamingo', 3.4), F=('fr_flamingo', 2.6))
INK['o'] = ('fr_flamingo', 5.0)
INK['r'] = ('fr_flamingo', 4.0)
MID = 7


def figure(face, look, neck, legs):
    """The rows of one bird. face: 1 looking right, -1 left, 0 toward us; look: where the bill points; neck: rows of neck; legs: 0-3 a stride, 4 standing."""
    head, tube, body = (HEAD, NECK, BODY) if face else (FHEAD, FNECK, FRONT)
    turn = look != (face or 1)
    top = [r + '' for r in head]
    if turn:                                                                # the head alone goes round, on its own neck
        mid = 2 * (9 if face else 7) + 1
        top = [''.join(r[mid - i] if 0 <= mid - i < 16 else '.' for i in range(16)) for r in top]
    rows = top + [tube] * neck + body
    under = STAND if legs == 4 else LEGS[legs]
    return rows + under


def bird(T, x, foot, face=1, look=1, neck=4, legs=4, dim=0.0):
    rows = figure(face, look, neck, legs)
    flip = face < 0
    ink = {k: (r, max(0.0, s - dim) if s > 1 else s) for k, (r, s) in INK.items()}
    return T.sprite(rows, x - (15 - MID if flip else MID), foot, ink, flip=flip), rows


# ---- the march: 16 steps of three frames; half the troop steps on the first frame of the beat, half on the second

# offset from the troop's place at frame 0, and the way it faces, step by step
MARCH = [(0, 1), (2, 1), (4, 1), (3, 0), (1, -1), (-1, -1), (-3, -1), (-4, -1), (-4, -1), (-4, -1), (-4, -1), (-4, 0), (-4, 1), (-3, 1), (-2, 1), (-1, 1)]
STRIDE = [0, 1, 2, 4, 3, 2, 1, 0, 0, 0, 0, 4, 0, 1, 2, 3]                     # the drawing of the legs at each step, for the first bird; the others start elsewhere in the stride
# where the bill points, step by step: all flick left and right in time, the far ones and the leader one way, the near ones the other; while the late one runs, every head turns to it and stays there
FLICK = [1, -1, 1, -1, 1, -1, 1, -1, 1, 1, 1, 1, 1, 1, -1, -1]
NEAR = [-1, 1, -1, 1, -1, 1, -1, 1, 1, 1, 1, 1, -1, -1, 1, 1]
TROOP = [(11, 0, 5, 0), (19, 3, 3, 1), (26, 0, 6, 0), (33, 3, 4, 1), (40, 0, 5, 0)]      # place, rows nearer, neck, which half
# the one in front, pose by pose: (column, faces, looks, neck, legs) or (column, 'run', drawing)
LEAD = [(48, 1, 6, 0), (50, 1, 6, 1), (52, 1, 6, 2), (54, 1, 6, 3), (56, 1, 6, 0), (56, 1, 7, 1), (56, 1, 7, 1), (56, 0, 7, 4), None, None, None, None, (47, 0, 5, 4), (45, 1, 6, 1), (46, 1, 6, 2), (47, 1, 6, 3)]
LEADLOOK = [1, -1, 1, -1, 1, 1, -1, -1, -1, -1, -1, 1, 1, 1, -1, -1]
DASH = {16: (55, 0), 17: (53, 1), 18: (51, 0), 19: (49, 1), 20: (49, 0), 21: (48, 1), 22: (48, 1)}     # pose by pose: column, drawing


def leader(T, art, p):
    foot = PLAN[art]['foot'] - 2
    if p in DASH:
        x, k = DASH[p]
        rows = RUN[k] + RUNLEGS[k]
        for dx, up in ((3, 0), (4, 0), (6, 1), (8, 0), (9, 2)) if k else ((-4, 1), (-3, 0), (4, 0), (5, 0), (7, 1)):
            T.dot(x + dx, foot - up, 'fr_lagoon', 8.5 - up)                 # drops off its feet
        return T.sprite(rows, x - (19 - 8), foot, INK, flip=True), rows
    x, face, neck, legs = LEAD[p // 2 if p in (14, 15) else ((p + 1) // 2) % 16]
    return bird(T, x, foot, face, LEADLOOK[(p + 1) // 2 % 16], neck, legs)


def troop(T, art, p):
    foot = PLAN[art]['foot'] - 2
    for i, (x, near, neck, h) in sorted(enumerate(TROOP), key=lambda a: a[1][1]):
        t = ((p + h) // 2) % 16                                             # one half of the troop steps on the first frame of the beat, the other on the second
        off, face = MARCH[t]
        legs = STRIDE[t] if STRIDE[t] == 4 else (STRIDE[t] + i) % 4
        look = NEAR[p // 2] if near else -1 if x == 40 and 19 <= p <= 22 else FLICK[(p + (i > 0)) // 2 % 16]      # the last one looks away as the runner comes close
        bird(T, x + off, foot + near, face, look, neck, legs)


# ---- far off

# two white horses, drawn looking right: a level back, the tail clear of the legs, the head a piece of its own
HORSE = ['...........e.....',
         '..........mwhh...',
         '.........mwwhhh..',
         '........mwww.hhg.',
         '.wwwwwwwwwww..g..',
         'twwwwwwwwwww.....',
         'twwwwwwwwww......',
         't.wwvvvvwww......',
         't.w.v...w.v......',
         't.w.v...w.v......',
         '..w.v...w.v......',
         '..w.v...w.v......']
LOW = ['.............e...',
       '.wwwwwwwwwnnwwh..',
       'twwwwwwwwwwwwhhh.',
       'twwwwwwwwwwww.hhh',
       't.wwvvvvwww...hhg',
       't.w.v...w.v....g.',
       't.w.v...w.v......',
       '..w.v...w.v......',
       '..w.v...w.v......']
HINK = dict(w=('fr_whitehorse', 6.6), h=('fr_whitehorse', 7.4), e=('fr_whitehorse', 6.6), v=('fr_whitehorse', 4.0), m=('fr_whitehorse', 3.2), n=('fr_whitehorse', 5.0), t=('fr_whitehorse', 2.6), g=('fr_whitehorse', 1.6))


def shore(T, art, p):
    """The far shore: a low dark line of reeds, taller tamarisk behind the horses, their straw-coloured tips in the last light."""
    P = PLAN[art]
    H = P['hor']
    d = H - YY
    high = 3.4 + 3.4 * (vn(XX / 2.6, 0 * XX, 1.0, 5) - 0.5) + 1.2 * (_hash(XX, 2, 8) - 0.5)
    for x, left, kind in P['horses']:                                       # low broken scrub behind the pale legs; the backs and heads stand against the sky
        high = np.where((XX > x) & (XX < x + 16), np.clip(high, 3.6 + 1.6 * _hash(XX, 3, 8), 5.4), high)
    T.put((d > 0) & (d <= high), 'fr_hillside', whole(1.6 + 1.0 * (vn(XX / 2.4, YY / 1.6, 1.0, 7) - 0.5), 2))
    straw = whole(np.clip(0.8 + 0.6 * d + 1.6 * (vn(XX / 2.2, YY / 3.0, 1.0, 4) - 0.5), 0, 3.0), 2)
    T.put((d > 0) & (d <= 0.9 + 1.5 * vn(XX / 3.1, 0 * XX, 1.0, 9)), 'fr_drygrass', straw)      # short reeds at the waterline
    for x, left, kind in P['horses']:
        low = kind == 'looks' and 5 <= p <= 16                              # one lets its head sink for a while and lifts it when somebody comes splashing by
        T.sprite(LOW if low else HORSE, x, H - 1, HINK, flip=bool(left))


def lagoon(T, art, p):
    H = PLAN[art]['hor']
    d = YY - H
    q = p / BEATS
    n = pvn(XX / 8.0 + 8 * q * (1 - 2 * (YY % 2)), YY * 1.0, 8, 3) - 0.5
    base = np.interp(d, [0, 2, 5, 14, 24, 34, 44], [2.0, 3.2, 4.4, 4.6, 4.8, 5.4, 5.8])
    T.put(d >= 0, 'fr_lagoon', whole(base + np.interp(d, [0, 6, 30], [1.0, 1.4, 2.4]) * n, 2))


# the paler crowd: column, rows below the far waterline, looks left
CROWD = [(3, 9, 0), (7, 8, 1), (10, 10, 0), (57, 9, 0), (61, 10, 1), (52, 8, 1), (47, 9, 0), (15, 8, 0), (22, 9, 1), (30, 8, 0), (36, 9, 0), (42, 8, 1)]
SMALL = ['...nn.', '...n.k', '...n..', '.bbn..', 'bbbb..', '.cc...', '..l...', '..l...']


def crowd(T, art, p):
    H = PLAN[art]['hor']
    for x, y, left in CROWD:
        T.sprite(SMALL, x - 2, H + y, dict(n=('fr_flamingo', 6.0), k=('fr_lagoon', 1.0), b=('fr_flamingo', 5.4), c=('fr_flamingo', 4.2), l=('fr_flamingo', 3.4)), flip=bool(left))


def mirrored(im, on, foot, seed):
    """A bird's broken image in the water: short level dashes, dull, wavering, fading with depth."""
    for d in range(1, N - foot):
        y, src = foot + d, foot + 1 - d
        if src < 0:
            break
        sway = [0, 0, 1, 1, 0, -1, -1][(d + seed) % 7] * (d > 2)
        row = np.zeros(N, bool)
        cols = np.nonzero(on[src])[0] + sway
        row[np.clip(cols, 0, N - 1)] = True
        if d > 2:
            row |= np.roll(row, 1)
        keep = (d + seed) % 4 != 3
        if d <= 1 or not keep:
            continue
        a = 0.62 * max(0.0, 1 - d / 30.0)
        im[y, row] = im[y, row] * (1 - a) + colours('fr_flamingo', np.full(N, 4.2))[row] * a


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = Tones()
    T.put(YY >= 0, 'fr_rosedusk', whole(sky_steps(P['sky'], YY), 4))
    for x, y, long, by in P['cloud']:                                       # thin level drifts, lit from below
        T.lift(box(x, y, x + long, y), by)
    lagoon(T, art, p)
    shore(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    C = T.copy()
    crowd(C, art, p)
    far = im.copy()
    C.lay(far)
    im = im * 0.45 + far * 0.55
    B = Tones()
    R = Tones()
    foot = P['foot'] - 2
    leader(R, art, p)
    troop(R, art, p)
    mirrored(im, R.step >= 0, foot + 1, 0)
    leader(B, art, p)
    troop(B, art, p)
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flamingo dance')


if __name__ == '__main__':
    skies = {'rose dusk': [(y, pk.shade('fr_rosedusk', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
