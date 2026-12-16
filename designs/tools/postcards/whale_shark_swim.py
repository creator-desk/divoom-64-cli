"""Gentle Giant: a whale shark glides under a small boat, its spots lit by rippling sun, two snorkellers keeping their distance, remoras alongside. Below the Surface.

The picture: sunlit turquoise over pale sand. The whale shark (Rhincodon typus) swims to the left, seen from the side and a little above: a broad flat head with the wide mouth at its very front, a small eye, five gill slits, a tall first back fin past the middle of the body, a long breast fin, an upright tail fin, and rows of pale spots between faint pale bars on slate blue. At the bright surface lie a small open wooden boat seen from below with an oar trailing, a snorkeller looking down, and another upright in the water who points at the animal.

One scale: 5.6 px to the metre. The whale shark is 58 px, about 10.4 m; a snorkeller with fins 15 px, about 2.7 m; the boat 26 px, 4.6 m; a remora 6 px, 1.1 m. The snorkellers keep at least 4 m, 22.4 px, from every part of the animal in every frame. The boat is 4 to 5 m above it, nearer than the 30 m that a working tour boat must keep. The pale spots are drawn larger than life: at this scale a true one would be under a pixel.

The story, one a loop: the animal holds its place, so that all of it stays in view, while the water passes to the right: sand, coral heads and plankton. Its tail beats twice. One remora slips behind the body from below to above, rides along the back and slips down again. The snorkeller drops the pointing arm, then points again. The boat sinks a row on the swell and rises.

The motion: the body keeps one drawing, whose columns move up and down by whole rows as a wave runs back along it, so the spots stay on the skin; the tail fin has three drawings, full, turning and edge on. The animal is redrawn on the second frame of every three, the remora on the first and the boat on the third.

The face: the same animal below the clock and the date; the hull lies above them in rows 0 to 3, a snorkeller on each side, and nothing moves at columns 10 to 54 above row 28 (only their legs do, outside it).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whale-shark-swim'
FRAMES, SPEED = 48, 200
META = {"title": "Gentle Giant", "category": "nature",
        "description": "A huge spotted whale shark glides under a small wooden boat in sunlit turquoise water while tiny snorkellers watch from a distance. #whaleshark #ocean #pixelart"}
TEXT = ('#06164A', '#4A0840')         # the series' dark pair, for sunlit water

# the series' ramps this picture uses, unchanged: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    'uw_surface': pk.make_ramp(['#2488CC', '#4CB6EC', '#8CDCFA', '#CCF4FC', '#FFFFF0']),
    'uw_shallow': pk.make_ramp(['#0A5A96', '#1490B8', '#34C2CC', '#86E6DC', '#E8FFF0']),
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    'uw_rock': pk.make_ramp(['#10184A', '#2E3E72', '#5C6A90', '#94989E', '#CCC4AE', '#F8EED0']),
    'uw_root': pk.make_ramp(['#1C1C40', '#44344A', '#785450', '#AE8260', '#DCB884', '#FAE8BE']),
    'uw_skin_grey': pk.make_ramp(['#122048', '#304672', '#5C7698', '#92A8BA', '#CCD8DA', '#FBFAF0']),
    'uw_whale_shark': pk.make_ramp(['#0E1E50', '#20407A', '#3C689E', '#7098BC', '#BCD6E0', '#FFFFF0']),
    'uw_skin': pk.make_ramp(['#241C3C', '#60383C', '#A0664C', '#D4986C', '#F2C49C', '#FFECD8']),
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
    'uw_fin_orange': pk.make_ramp(['#5C1C3C', '#B43C2C', '#FC7C24', '#FFB044', '#FFDE88', '#FFF8D8']),
    'uw_fin_yellow': pk.make_ramp(['#4C3C48', '#A47C34', '#F4C42C', '#FFE254', '#FFF2A0', '#FFFDE4']),
    'uw_fin_coral': pk.make_ramp(['#4C1444', '#A42850', '#F04C5C', '#FF8478', '#FFBCA4', '#FFECDC']),
})
FINE = ('uw_column', 'uw_surface', 'uw_shallow', 'uw_open', 'uw_teal', 'uw_indigo', 'uw_abyss', 'uw_shaft', 'uw_ice')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def shafts(beams, p, lean, seed=6):
    """The steps that shafts of sun add to the water at each pixel. beams: hand-laid (column at row 0, half width there, columns wider for each row, strength in steps, last row it reaches, share of a loop it lags). Each is a broad soft band
    that leans with `lean`, strongest near the surface. Once a loop it drifts 1.2 px to the side and back and breathes by a tenth, so no pixel changes by more than a small step at a time."""
    out = np.zeros((N, N))
    for k, (x, half, grow, strong, reach, lag) in enumerate(beams):
        turn = TURN * p - 2 * math.pi * lag
        mid = x + lean * YY + 1.2 * math.sin(turn)
        wide = half + grow * YY
        core = ease((wide + 1.4 - np.abs(XX - mid)) / 2.8)
        grain = 0.82 + 0.36 * (vn((XX - mid) / np.maximum(wide, 1) * 3.0, 0 * XX, 1.0, seed + k) - 0.5)
        out = np.maximum(out, core * grain * strong * (1 + 0.10 * math.sin(turn + 0.9)) * ease(1.25 * (1 - YY / reach)))
    return out


def surface(T, depth=3, p=0, seed=9, ramp='uw_surface', strong=1.0):
    """The surface seen from below along the panel's top: `depth` rows of bright water broken by long level lenses of blue, smaller toward its lower edge, which is ragged. Each lens swells and fades once a loop in its own time."""
    edge = depth - 1 + 1.9 * vn(XX, 0 * XX, 5.0, seed)
    lens = vn(XX / (2.6 - 0.35 * YY).clip(1.2), YY * 1.35, 2.0, seed + 1)
    own = 2 * math.pi * vn(XX, YY * 3, 9.0, seed + 2)
    s = 7.6 - 1.1 * YY + 3.4 * (lens - 0.42) + 0.55 * np.sin(TURN * p + own)
    T.put(YY <= edge, ramp, whole(s * strong, 2))


SWIMMER = {
    # the far leg level and the near one kicking down; passing; the near one level and the far one down; upright in the water, turning
    'down': ['...y...........',
             '.hhy...........',
             '.hhtttt........',
             '.gsttttTlllldd.',
             '..ssTTTTLL..ddd',
             '.s.......LLF...',
             's..........FFF.'],
    'pass': ['...y...........',
             '.hhy...........',
             '.hhtttt........',
             '.gsttttTlll....',
             '..ssTTTTLLLddd.',
             '.s.......LLFFF.',
             's............FF'],
    'up': ['...y...........',
           '.hhy...........',
           '.hhtttt......FF',
           '.gsttttTLLLLFFF',
           '..ssTTTTll.....',
           '.s.......lld...',
           's..........ddd.'],
    'turn': ['...y..',
             '.hhy..',
             '.hgs..',
             '.tttt.',
             's.tT.s',
             '..tT..',
             '..lL..',
             '..l.L.',
             '.dd.FF']}
SUIT = dict(h=('uw_suit', 0.6), s=('uw_skin', 5.0), g=('uw_fin_yellow', 5.4), y=('uw_fin_yellow', 6.4), t=('uw_suit', 3.6), T=('uw_suit', 1.8), l=('uw_skin', 3.6), L=('uw_skin', 4.8), F=('uw_fin_orange', 4.4), d=('uw_fin_orange', 2.8))


def snorkeller(T, x, y, kick, look=False, flip=False, legend=SUIT):
    """A small snorkeller lying level at the surface. (x, y): the corner of the 15 x 7 px drawing, the snorkel's tip on its first row; kick: 'down', 'pass' or 'up', or 'turn', upright and 6 px wide; look: the face turned down to the water below, the arm drawn in."""
    rows = list(SWIMMER[kick])
    if look:
        rows[2], rows[3], rows[4], rows[5], rows[6] = '.hh' + rows[2][3:], '.hs' + rows[3][3:], '.gss' + rows[4][4:], '...s' + rows[5][4:], '.' + rows[6][1:]
    T.sprite(rows, x, y, legend, flip=flip)


# ---- the whale shark, 56 px from snout to tail (10 m), heading left, seen from the side and a little above

# its outline by hand: (column, top row, bottom row), the body's middle line on row 0
OUTLINE = ((0, -1.4, 2.6), (1, -2.6, 3.6), (3, -3.2, 4.3), (6, -3.6, 4.9), (10, -4.1, 5.3), (15, -4.6, 5.4), (20, -5.0, 5.4), (26, -5.0, 4.9), (31, -4.5, 4.1), (36, -3.7, 3.2), (41, -2.7, 2.3), (45, -1.9, 1.5), (49, -1.4, 1.0))
LONG = 50                             # columns of body before the tail fin
# the pale spots by hand, in rows along the body: (column, share of the way down the side, step)
SPOTS = (
    # along the top of the back, the sunniest
    (4, .10, 7.5), (7, .08, 8.5), (10, .10, 7.5), (13, .08, 9.0), (16, .10, 8.0), (19, .10, 9.5), (22, .12, 8.0), (25, .10, 9.0), (33, .12, 8.5), (36, .14, 8.0), (39, .14, 9.0), (43, .2, 7.5),
    # the second row
    (2, .28, 7.0), (5, .26, 8.5), (8, .28, 7.5), (11, .28, 8.5), (14, .27, 7.5), (17, .30, 9.0), (20, .30, 7.5), (23, .30, 8.5), (26, .30, 9.5), (29, .30, 8.0), (32, .33, 9.0), (35, .34, 7.5), (38, .38, 8.5), (41, .40, 7.5), (45, .4, 8.0),
    # the third, lower on the flank
    (7, .46, 7.0), (10, .47, 8.0), (19, .48, 7.5), (22, .50, 8.5), (25, .50, 7.5), (28, .50, 8.5), (31, .52, 7.0), (34, .55, 8.0), (37, .58, 7.5),
    (21, .66, 7.0), (24, .68, 7.5), (27, .68, 7.0), (30, .70, 7.5))
BARS = (24, 27, 30, 34, 38, 42)   # columns of the faint pale bars between the spots

FIN = [  # the first back fin: broad, with a blunt tip and a hollow rear edge
    '.....hmm.',
    '....hmmm.',
    '...hmmmm.',
    '..hmmmm..',
    '.hmmmmm..',
    'hmmmmmmd.',
    'hmmmmmmmd']
FIN_AT = 26
SMALL_FINS = ((40, -4, 3.5), (41, -4, 3.5), (42, -4, 3.5), (41, -5, 3.5), (42, -5, 3.5), (43, -5, 3.0),       # the second back fin, small
              (30, 5, 3.0), (31, 5, 3.0), (32, 5, 3.0), (32, 6, 2.5), (33, 6, 2.5),                            # under the belly
              (41, 3, 3.0), (42, 3, 3.0), (43, 3, 2.5), (43, 4, 2.5), (44, 4, 2.5))                            # under the tail stem
PEC = [  # the near breast fin, long and swept back
    'hmmmm.....',
    '.hmmmm....',
    '..hmmmm...',
    '...hmmmm..',
    '.....hmmd.',
    '.......hdd']
PEC_AT = (17, 3)
TAIL = {  # the upright tail fin: near us, swinging, crossing the middle, swinging, away from us. (rows above the middle line, rows)
    'near': (9, ['........hm.',
                 '.......hmm.',
                 '......hmm..',
                 '.....hmmm..',
                 '.....hmm...',
                 '....hmmm...',
                 '...hmmm....',
                 '..hmmmm....',
                 'hmmmmm.....',
                 'mmmmmm.....',
                 'dmmmmmm....',
                 '...dmmm....',
                 '....dmmm...',
                 '.....dmm...',
                 '......dm...',
                 '.......d...']),
    'turn': (9, ['......hm...',
                 '.....hmm...',
                 '.....hmm...',
                 '....hmm....',
                 '....hmm....',
                 '...hmmm....',
                 '...hmm.....',
                 '..hmmm.....',
                 'hmmmm......',
                 'mmmmm......',
                 'dmmmmm.....',
                 '...dmm.....',
                 '...dmmm....',
                 '....dmm....',
                 '.....dm....',
                 '.....d.....']),
    'edge': (9, ['.....hm....',
                 '....hm.....',
                 '....hm.....',
                 '....hm.....',
                 '...hm......',
                 '...hmm.....',
                 '...hm......',
                 '..hmm......',
                 'hmmmm......',
                 'mmmmm......',
                 'dmmmm......',
                 '...dm......',
                 '...dmm.....',
                 '....dm.....',
                 '....dm.....',
                 '.....d.....'])}


def shape():
    """The still body as {(column, row): step of uw_whale_shark}, the middle line on row 0: a lit back, a slate flank, a pale belly, the mouth at the very front, the eye, five gill slits, two ridges, the bars and the rows of spots."""
    out = {}
    cols = [q[0] for q in OUTLINE]
    for x in range(LONG):
        a, b = np.interp(x, cols, [q[1] for q in OUTLINE]), np.interp(x, cols, [q[2] for q in OUTLINE])
        top, low = math.floor(a + 0.5), math.floor(b + 0.5)
        for y in range(top, low + 1):
            v = (y - a) / (b - a)
            out[x, y] = 4.5 if y == top else 3.5 if v < 0.45 else 3.0 if v < 0.74 else 5.5 if v < 0.9 else 7.0
            if x in BARS and 0.12 < v < 0.7:
                out[x, y] += 1.0
        for c, v, s in SPOTS:
            if c == x:
                out[x, math.floor(a + v * (b - a) + 0.5)] = s
    for x, y, s in HEAD:
        out[x, y] = s
    return out


HEAD = ((0, 0, 4.5), (0, 1, 0.5), (1, 1, 0.5), (2, 1, 1.0), (3, 1, 1.5), (4, 2, 1.5), (0, 2, 6.5), (1, 2, 6.5), (2, 2, 6.0), (3, 2, 6.0),      # the wide mouth, a dark line from the very front over a pale lower lip
        (7, 0, 0.0), (6, 0, 5.5), (8, 0, 5.0),                                    # the small eye in a paler ring
        (12, 0, 2.0), (11, 1, 2.0), (11, 2, 2.0), (14, -1, 2.0), (13, 0, 2.0), (13, 1, 2.0), (13, 2, 2.0), (16, -1, 2.0), (15, 0, 2.0), (15, 1, 2.0), (15, 2, 2.0),
        (18, -1, 2.0), (17, 0, 2.0), (17, 1, 2.0), (17, 2, 2.0), (20, -1, 2.0), (19, 0, 2.0), (19, 1, 2.0))      # five gill slits, leaning
SHAPE = shape()


def sway(x, q):
    """Rows that the body at the column x moves down on the panel as it swings toward us, at the pose q of 8: nothing at the shoulders, most at the tail, and the wave runs backward."""
    return 1.9 * max(0.0, (x - 20) / 32) ** 1.4 * math.cos(2 * math.pi * (q / 8 - 0.5 * (x - 50) / 50))


TAILS = ('near', 'near', 'turn', 'edge', 'near', 'near', 'turn', 'edge')


def whale_shark(T, x0, y0, q, sun, name='uw_whale_shark'):
    """The animal with its snout at the column x0 and its middle line on the row y0, at the pose q of 8; sun: the steps of rippling light at each pixel."""
    def dot(x, y, s, lit=1.0):
        X, Y = x0 + x, y0 + y
        if 0 <= X < N and 0 <= Y < N:
            T.dot(X, Y, name, s + lit * sun[Y, X])
    off = [math.floor(sway(x, q) + 0.5) for x in range(LONG + 12)]
    tone = dict(h=4.5, m=3.0, d=2.0)
    up, rows = TAIL[TAILS[q]]
    far = -0.6 if sway(LONG, q) < 0 else 0.0
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in tone:
                dot(LONG - 2 + i, j - up + off[LONG], tone[ch] + far, 0.4)
    for j, row in enumerate(FIN):
        for i, ch in enumerate(row):
            if ch in tone:
                dot(FIN_AT + i, j - 10 + off[FIN_AT + 3], tone[ch] + 0.5, 0.5)
    for x, y, s in SMALL_FINS:
        dot(x, y + off[x], s, 0.0)
    for (x, y), s in SHAPE.items():
        dot(x, y + off[x], s, 1.0 if y < 1 else 0.4)
    for j, row in enumerate(PEC):
        for i, ch in enumerate(row):
            if ch in tone:
                dot(PEC_AT[0] + i, PEC_AT[1] + j, tone[ch], 0.3)


def ripple(p):
    """Rippling sun on the animal's back: soft broken bands, at most 1.5 steps, that slide backward by one spacing a loop."""
    u = XX - 12 * 2 * p / BEATS + 1.6 * np.sin(YY * 0.9 + XX * 0.11)
    band = 0.5 + 0.5 * np.cos(2 * math.pi * u / 12)
    return 1.5 * band ** 2


REMORA = [  # a slim sucker fish, 6 px (1 m): dark back, pale side, a forked tail
    '.mmm.m',
    'mmwwm.',
    '.....m']
FISH = dict(m=('uw_skin_grey', 2.5), w=('uw_skin_grey', 6.5))

BOAT = [  # its hull from below and to one side: wood, a sharp bow on the left, a flat stern and the keel along the middle
    '.......ooooooooooooooooo..',
    '....ooolLLLLLLLLLLLLLLLLo.',
    '..oollLLLLLLLLLLLLLLLLLLLo',
    'oommkkkkkkkkkkkkkkkkkkkkko',
    '..oolllllllllllllllllllllo',
    '....ooommmmmmmmmmmmmmmmmo.',
    '.......ooooooooooooooooo..']
OAR = ((13, 7, 'm'), (12, 8, 'L'), (11, 9, 'L'), (10, 10, 'L'), (9, 10, 'l'), (10, 11, 'L'), (9, 11, 'L'), (8, 11, 'l'), (9, 12, 'l'), (8, 12, 'l'))      # an oar trailing in the water, only in the art
WOOD = dict(o=('uw_root', 1.5), L=('uw_root', 8.0), l=('uw_root', 7.0), k=('uw_root', 3.5), m=('uw_root', 5.5))

POINTER = [  # upright in the water, turned to the left, one arm out to point
    '....y...',
    '..hhy...',
    '..shh...',
    '..gh....',
    '..stt...',
    '.ssttt..',
    'ss.ttts.',
    '...TT.s.',
    '...l.L..',
    '..dd.FF.',
    '.dd...FF']
RESTING = POINTER[:4] + ['..stt...', '..stts..', '..ttts..'] + ['...TT...'] + POINTER[8:]      # the arm drawn in
CORAL = dict(h=('uw_suit', 0.6), s=('uw_skin', 6.5), g=('uw_fin_yellow', 5.4), y=('uw_fin_coral', 6.0), t=('uw_fin_coral', 4.5), T=('uw_suit', 2.0), l=('uw_skin', 4.6), L=('uw_skin', 5.8), F=('uw_fin_yellow', 5.4), d=('uw_fin_yellow', 4.0))

PLAN = {
    True: dict(water=[(0, 7.0), (5, 5.75), (16, 4.25), (30, 3.5), (46, 3.0), (63, 3.5)], shark=(4, 43), boat=(36, 0)),
    False: dict(water=[(0, 7.0), (5, 5.75), (16, 4.5), (27, 3.75), (36, 3.25), (46, 3.0), (63, 3.5)], shark=(4, 43), boat=(19, -3)),
}


# coral heads on the sand, hazy with distance: (column, row, half width, rows high)
HEADS = ((9, 61, 5, 4), (17, 62, 3, 2), (44, 60, 4, 3), (58, 62, 2, 2))


def sand(T, p, shark):
    """Pale sand far below that runs past to the right, one panel's width a loop, as the animal swims left: low dunes, soft bent light, a few hazy coral heads and the animal's own soft shadow, which stays under it."""
    run = XX - 64 * p / BEATS
    w = TURN / 2
    edge = 56.6 + 1.0 * np.sin(w * run + 0.6) + 0.7 * np.sin(2 * w * run + 2.0)
    tone = 3.8 + 0.32 * (YY - edge) + 0.8 * np.sin(3 * w * run + 1.1 * YY) * np.sin(w * run - 0.5 * YY)
    tone -= 1.3 * np.exp(-((XX - shark[0] - 25) / 19) ** 4 - ((YY - 61) / 1.8) ** 2)
    T.put(YY >= edge, 'uw_sand', np.clip(tone, 2.5, 7.0))
    for x, y, half, high in HEADS:
        at = (x + 2 * p) % 64
        for c in range(-half, half + 1):
            top = int(high * math.sqrt(1 - (c / (half + 0.6)) ** 2) + 0.9 * _hash(float(c), float(x), 3))
            for r in range(top + 1):
                T.dot((at + c) % 64, y - r, 'uw_rock', 4.0 + (1.2 if r == top else 0) + (0.5 if c < 0 else 0) if y - r < 63 else 2.5)


# soft broad shafts of sun, falling from the upper left to the lower right: (column at row 0, half width there, columns wider for each row, strength in steps, last row, share of a loop it lags)
LEAN = 0.42
BEAMS = ((2, 3.2, 0.07, 1.5, 44, 0.0), (19, 2.0, 0.05, 1.0, 34, 0.4), (36, 3.6, 0.08, 1.5, 46, 0.7), (57, 2.2, 0.05, 1.1, 36, 0.2))
# specks of plankton in the open water: (column at the first pose, row, step added)
SPECKS = ((3, 17, 1.5), (12, 26, 1.25), (21, 20, 1.5), (33, 15, 1.25), (39, 25, 1.5), (48, 19, 1.25), (55, 28, 1.5), (61, 13, 1.5), (27, 29, 1.25), (8, 54, 1.5), (36, 55, 1.5), (58, 53, 1.25))


def plankton(T, k, art):
    """Pale specks that run past with the water to the right, 2 px every second frame of three, each on its own row; on the face none is drawn beside the digits."""
    for i, (x, y, s) in enumerate(SPECKS):
        at = (x + 4 * tick(k, i % 3)) % 64
        if art or y > 28 or at < 8 or at > 56:
            T.dot(at, y, 'uw_shallow', T.step[y, at] + s)


# where the third remora is at each of the 16 moves: rows from the animal's middle line, and whether it is behind the body. It slips behind the animal from below to above, rides along the back, and slips down again
SIDE = ((8, 0), (8, 0), (8, 0), (7, 1), (4, 1), (0, 1), (-4, 1), (-9, 0), (-9, 0), (-9, 0), (-8, 0), (-6, 1), (-3, 1), (1, 1), (5, 1), (8, 0))


def boat(T, x, y, low):
    """The whole hull, one row lower when `low`: it rides the swell in one piece, since a hull that dips in parts looks snapped."""
    T.sprite(BOAT, x, y + low, WOOD)
    if y == 0:
        for i, j, ch in OAR:
            T.dot(x + i, y + low + j, *WOOD[ch])


KICKS = ('down', 'down', 'pass', 'pass', 'up', 'up', 'pass', 'pass')


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    T = Tones()
    T.put(YY < N, 'uw_shallow', whole(water(P['water'], 0.6) + shafts(BEAMS, p if art else 0, LEAN), 4))
    x, y = P['shark']
    sand(T, p, P['shark'])
    plankton(T, k, art)
    surface(T, 3, p if art else 0)
    if art:
        t = tick(k, 2) % TICKS
        boat(T, *P['boat'], 5 <= t < 12)
        snorkeller(T, 1, 2, KICKS[p % 8], look=True, flip=True)
        T.sprite(POINTER if not 12 <= p < 22 else RESTING, 19, 1, CORAL)
    else:
        boat(T, *P['boat'], False)
        snorkeller(T, 0, 2, KICKS[p % 8], flip=True)
        snorkeller(T, 49, 2, KICKS[(p + 3) % 8], legend=CORAL)
    t = tick(k, 0) % TICKS
    down, behind = SIDE[t]
    if behind:
        T.sprite(REMORA, x + 36, y + down, FISH)
    whale_shark(T, x, y, (tick(k, 1) + 1) % 8, ripple(p))
    if not behind:
        T.sprite(REMORA, x + 36, y + down, FISH)
    T.sprite(REMORA, x + 5, y + 8 + (4 <= t < 11), FISH)
    T.sprite(REMORA, x + 13, y + 10, FISH)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sea')


if __name__ == '__main__':
    skies = {'sunlit water': [(y, pk.shade('uw_shallow', s)) for y, s in PLAN[False]['water'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
