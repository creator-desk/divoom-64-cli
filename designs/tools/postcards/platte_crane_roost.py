"""platte-crane-roost: seen from inside a dark wooden hide, four people in woolly hats watch thousands of sandhill cranes stand on the sandbars of the Platte at first light and go up row after row, while a child and one crane sleep through it and wake at the same moment; the opener of Nebraska, for 20 March 2028, on a 64x64 LED panel.

The picture. We sit behind the others in a room of rough boards. A wide opening and a narrow one, parted by a post, look out on a broad shallow river, rose and slate, with low pale sandbars and bare trees on the far bank. Rows of grey cranes stand there. Two are near: one with its neck up, one asleep on one leg with its head laid back into its feathers. At the sill sit a man in a teal hat, a child in a pink one with his arm round its back, a woman with a grey plait in a plum one, a mitten on the sill, and a guest in a mustard one, seen from behind. Nobody holds anything.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). All sit still. The child has dropped off, chin on the sill. The crane with the long neck calls, its breath white in the cold, jumps up with its wings spread and flies off over the river, and the flock goes after it from left to right, until the sky is full from edge to edge and the sandbars lie empty. The woman turns her head after them and the guest sits up. Two have slept through it: the near crane pulls its head out of its feathers and looks where all the others went, and the child sits up. Then the crane turns, and the two late risers look at each other.

How the loop closes. The birds circle over the river and come down again in small groups, each on the place it left; the caller glides in from the left, throws its wings up, reaches out its long legs and lands where it stood. The near crane lays its head back, and the child sinks down again on the sill.

The face. The clock and the date stand on the plain dark boards above the openings with the light text pair; the lintel is at row 27, nothing above it moves, and people, river and cranes have the same size as on the art version. There the openings are higher, with the sky for the flock, and the two shutters hang hooked up under the roof.

Facts, each from a page that was read. The Audubon center at Rowe Sanctuary: visitors watch cranes leave the river at sunrise from unheated stations with windows that can be closed, in dark clothes, warm hats and mittens, silent for much of the time; no lens may reach out over the sill; its small overnight hides are 6 feet high, 8 wide and 6 deep, with windows at sitting height. The Audubon field guide: the sandhill crane is about 1 to 1.2 m long and 2 m across the wings, mostly grey, with a red crown, broad fingered wings and a bushy tuft of feathers over the rump. The International Crane Foundation: 80 to 120 cm tall, black legs. Visit Kearney: a morning liftoff goes slowly in small groups or with tens of thousands at once; the river is very shallow and dotted with sandbars.
Audubon's page on the migration at Rowe Sanctuary: the cranes stand in 3 to 6 inches of water all night. The Crane Trust: at least 400,000 cranes, give or take 49,000, counted in the Central Platte valley on 19 March 2026.

Sizes. Near things have two scales. People: 36 px to the metre, a head with its hat 11 px. The near crane: 19 px for 1.1 m, 17 px to the metre; the caller 12 px, 11 to the metre. The water, 8 to 15 cm, would be 1 to 3 px on the near crane's legs; one light stroke stands for it. The far rows are 3 and 2 px high.

Where it departs from them. The two near cranes stand a few metres from the sill; wild ones would be much farther off, and a crane as far as the caller would be a dot. The arms reach forward and are drawn shorter than a true side view, always at one length. Real watchers sit in the dark and would show hardly any colour. That one crane sleeps through a liftoff is our joke; its pose, on one leg with the head laid back, is not in the sources above. The birds would not come back to the river until evening.

Set here for the series: the ramps `ne_*` listed below as new, the light text pair on dark boards; `flock` with `flyer` and `paint`, the near cranes `SLEEPER`, `CALLER`, `WING`, `GLIDE` and `PARACHUTE`, `clear`, the room `hide`, the heads in woolly hats, and `arm` with `elbow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'platte-crane-roost'
FRAMES, SPEED = 48, 200
META = {"title": "The River Wakes", "category": "nature",
        "description": "First light on the Platte River, Nebraska, seen from inside a dark wooden hide. A row of people in woolly hats sit still at the openings while thousands of sandhill cranes stand grey on the sandbars. One crane calls, and row after row lifts into the rose sky. Two sleep through it all: a child with its chin on the sill and one crane on one leg. Then both look up, and at each other. "
                       "#sandhillcranes #nebraska #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_hidewood': pk.make_ramp(['#140E1C', '#30202A', '#523632', '#84583E', '#C08E62', '#F4D4A4']),
    'ne_firstrose': pk.make_ramp(['#38466C', '#64668E', '#9A7E9E', '#D09CA4', '#F2C4AE', '#FFECD0']),
    'ne_platte': pk.make_ramp(['#1E2A46', '#3C4C6E', '#66728E', '#9C8EA2', '#DAB0AE', '#FFE4D0']),
    'ne_sandbar': pk.make_ramp(['#3A324A', '#645A6C', '#92828C', '#BEA6A0', '#E2CCB8', '#FFF2DE']),
    'ne_cranegrey': pk.make_ramp(['#1C2034', '#3E465C', '#686E80', '#9896A0', '#C8C0BE', '#F6EADE']),
    'ne_farbank': pk.make_ramp(['#26284A', '#444668', '#686684', '#9486A0', '#C6A8B2', '#F2D8CC']),
    'ne_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'ne_boxcar': pk.make_ramp(['#1E1228', '#4A2230', '#803C38', '#B46A50', '#DEA484', '#FAE2C6']),
    'ne_sourcherry': pk.make_ramp(['#2C0A1E', '#641430', '#A02440', '#CC5264', '#F09CA0', '#FFE4DE']),
    'ne_shakepink': pk.make_ramp(['#7A3450', '#B85C7C', '#E88CA4', '#FAB6C0', '#FFDADA', '#FFF8F2']),
    'ne_awningiron': pk.make_ramp(['#0E1624', '#20323A', '#3E5656', '#708680', '#AEB8A6', '#ECEAD0']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ne_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ne_firstrose',)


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan. Both versions share the river, the people and the sill; the art version lifts the lintel and gives the flock its sky
SKY, SILL = 36, 50                                                            # the row where the far bank stands, and the first row of the sill
TOP = {True: 14, False: 28}                                                   # the first open row under the lintel
POST = (45, 46)                                                               # the columns of the post between the wide opening and the narrow one


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- outside
BARS = ((39, 40, 3, .30), (42, 43, 6, .34), (47, 48.6, 9, .22))                 # sandbars: first row, last row, seed, how much of the row is water
VEILS = ((2, 33, 19), (25, 61, 25))                                           # two long soft bands of cloud: first and last column, first row
GLOW = ((0, 4, 14, 24, 31, 36), (2.4, 2.8, 4.2, 5.8, 7.2, 8.2))


def river(T, art):
    """Sky before sunrise, the bare trees of the far bank, and a broad shallow river that lies level, with low sandbars."""
    s = np.interp(YY, *GLOW)
    T.put(YY >= 0, 'ne_firstrose', whole(s, 4))
    if art:
        for x0, x1, y in VEILS:
            T.put(box(x0, y, x1, y + 1), 'ne_firstrose', whole(s + .4, 4))
    far = SKY - np.round(1.9 * vn(XX / 3.1, 0 * XX, 1.0, 3) + 1.0 * vn(XX / 1.3, 0 * XX, 1.0, 8))
    T.put((YY >= far) & (YY <= SKY), 'ne_farbank', whole(5.4 + .8 * (vn(XX / 2.0, YY, 1.0, 5) - .5), 2))
    shine = vn(XX / 7.0, YY * 1.9, 1.0, 19)
    T.put(YY > SKY, 'ne_platte', whole(np.interp(YY, (37, 42, 50), (8.0, 7.2, 6.0)) + .8 * (shine > .64) - .9 * (shine < .24), 2))
    for a, b, seed, wet in BARS:
        top = a + 1.3 * (vn(XX / 6.0, 0 * XX, 1.0, seed + 1) - .5)
        T.put((YY >= top) & (YY <= b) & (vn(XX / 9.0, 0 * XX, 1.0, seed) > wet), 'ne_sandbar', whole(7.0 - .7 * (YY - a) + .8 * (vn(XX / 4.0, YY, 1.0, seed + 2) - .5), 2))


# ---- the flock. Every bird that stands is one that flies: it goes up from its place, circles over the river and comes down on it again
STAND = ((['.g', 'gg'], ['g.', 'gg'], ['gg', '.g']),
         (['..gk', '..g.', 'bgg.', '.d..'], ['.ggk', 'bgg.', '.d..'], ['..g.', '..gk', 'bgg.', '.d..']),
         (['...rk', '...g.', '...g.', '.gGg.', 'bggd.', '..d..', '..d..'], ['..grk', '..gg.', '.gGg.', 'bggd.', '..d..', '..d..']))
# far birds are strokes: wings up, half turned, wings down, half turned; every third shows neck and legs as a line under or over the wing
FAR = ((['g..g', '.gg.'], ['gg..', '..gg'], ['.gg.', 'g..g'], ['..gg', 'gg..']),
       (['g...g', '.g.g.', '..g..'], ['.gg..', 'g..gg'], ['.ggg.', 'g...g'], ['gg..g', '..gg.']),
       (['.g....', '..g..g', '.gggg.', 'g.....'], ['g.....', '.gg..g', 'g.ggg.'], ['.....g', '.gggg.', 'g.gg..', '..g...'], ['g.....', '.gg..g', 'g.ggg.']),
       (['g.g', '.g.'], ['gg.', '..g'], ['.g.', 'g.g'], ['.gg', 'g..']))
FLY = ((['.dd...', '..dgg.', 'ddgggk'], ['dd....', '.ddgg.', 'd.gggk'], ['ddgggk', '..dgg.', '.dd...'], ['dd....', '.ddgg.', 'd.gggk']),
       (['.dd......', '..dgg....', '...gGg...', 'dddgGggrk'], ['dd.......', '.ddgg....', '...gGGg..', 'dddgGggrk'], ['dddgGggrk', '...gGg...', '..dgg....', '.dd......'], ['dd.......', '.ddgg....', '...gGGg..', 'dddgGggrk']))


def posture(k, seed):
    return STAND[k][int(len(STAND[k]) * _hash(seed, 10, 2))]


def _flock():
    """(size, column, row of its feet, pose it leaves, pose it is back, height of its flight, swing, seed). Far birds go in skeins of five, each a step higher than the one before it."""
    out = []
    for g in range(21):
        x0, high = -8 + 3.4 * g + 2 * _hash(g, 1, 2), 4 + 18 * ((g * 8 % 21 + .5) / 21) ** 2
        up, wing = 8.4 + 5.6 * g / 20 + 1.2 * _hash(g, 3, 2), 5 + 7 * _hash(g, 4, 2)
        for j in range(5):
            out.append((0, x0 + 4.7 * j, 38 + 2 * ((g + j) % 3), up + .35 * j, 22.4 + 3.2 * g / 20 + .3 * j, high + 1.7 * j * (1 if g % 3 else -.6), wing, 5 * g + j))
    for i, x in enumerate((17, 38, 48, 55)):
        out.append((1, x, 43 + i % 2, 9 + .9 * i, 22 + .8 * i, 9 + 6 * _hash(i, 6, 2), 9 + 5 * _hash(i, 7, 2), 90 + i))
    out.append((2, 9, 45, 11, 25, 17, 14, 99))
    seen, T = [], Tones()                                                     # in the crowd a bird that would touch another stands hidden behind it: seen only when it flies
    for k, x, y, a, b, h, w, s in out[::-1]:
        S = Tones()
        on = S.sprite(posture(k, s), int(x), y, {c: ('ne_cranegrey', 1) for c in 'gGdbkr'}, _hash(s, 11, 2) > .5)
        free = not ((on | shifted(on, 1, 0) | shifted(on, -1, 0)) & (T.step >= 0)).any()
        if free:
            T.put(on, 'ne_cranegrey', 1)
        seen.append((k, x, y, int(round(a)), int(round(b)), h, w, s, free))
    return seen


FLOCK = _flock()


def flyer(p, leave, back, high, wing):
    """Where a bird is at pose p, in columns and rows from its place, and whether it heads left; None while it stands. It climbs to the right, circles, and glides in from the left."""
    if not leave <= p < back:
        return None
    u = (p - leave + 1) / (back - leave + 1)
    return wing * np.sin(2 * np.pi * u), -max(1.5, high) * min(1, 1.35 * np.sin(np.pi * u)), .25 < u < .75


def light(im):
    """L* of an image of colours."""
    c = im / 255
    y = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ [.2126, .7152, .0722]
    return np.where(y > .008856, 116 * np.cbrt(y) - 16, 903.3 * y)


GREYS = [(s / 2, float(light(colours('ne_cranegrey', np.array(s / 2))))) for s in range(17)]


def paint(T, rows, x, foot, tone, flip):
    """A sprite, unless it would touch a bird that is there already: then it moves aside by a row or two, or is left out."""
    for v in (0, -1, 1, -2):
        S = Tones()
        on = S.sprite(rows, x, foot + v, tone, flip)
        near = on | shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)
        if not (near & T.isa('ne_cranegrey', 'ne_sourcherry')).any():
            return T.sprite(rows, x, foot + v, tone, flip)
    return on & False


def flock(T, B, L, p, sizes):
    for k, x, y, leave, back, high, wing, seed, free in FLOCK:
        if k not in sizes:
            continue
        f, turn = flyer(p, leave, back, high, wing), _hash(seed, 11, 2) > .5
        if f is None:
            tone = dict(g=('ne_cranegrey', (4.4, 4.6, 4.8)[k]), G=('ne_cranegrey', 6.0), d=('ne_cranegrey', 3.6), b=('ne_cranegrey', 3.4), k=('ne_cranegrey', 3.0), r=('ne_sourcherry', 4.4))
            if free:
                T.sprite(posture(k, seed), int(x), y, tone, flip=turn)
            continue
        c, v, view = int(round(x + f[0])), int(round(y - 1 + f[1])), (p + int(4 * _hash(seed, 9, 2))) % 4
        if k:
            paint(T, FLY[k - 1][view], c, v, dict(g=('ne_cranegrey', 4.4), G=('ne_cranegrey', 5.4), d=('ne_cranegrey', 3.0), k=('ne_cranegrey', 2.4), r=('ne_sourcherry', 4.4)), f[2])
        elif 0 <= v < N and -3 < c < N:
            back_l = L[v, min(N - 1, max(0, c + 1))]                          # a far bird is one tone, a fixed distance darker than the sky it crosses
            paint(T, FAR[(0, 1, 2, 3, 0)[seed % 5]][view], c, v, dict(g=('ne_cranegrey', min(GREYS, key=lambda q: abs(q[1] - back_l + HAZE))[0])), f[2])


HAZE = 17                                                                     # how much darker in L*


# ---- the two cranes of the story. g grey, G lit, d dark, b bustle, r crown, w cheek, k bill, e eye, l leg
CRANE = dict(g=('ne_cranegrey', 4.2), G=('ne_cranegrey', 5.8), d=('ne_cranegrey', 3.0), b=('ne_cranegrey', 2.4), r=('ne_sourcherry', 4.4), w=('ne_cranegrey', 8.4), k=('ne_cranegrey', 1.4), e=('ne_cranegrey', .4), l=('ne_cranegrey', 1.4),
             P=('ne_cranegrey', 6.8), p=('ne_cranegrey', 5.0))       # P, p: the far wing
SLEEPER = {
    'sleep': ['......rrG.....',
              '.....kwGGGg...',
              '....gkkwGGGg..',
              '..gGGGGgGGGg..',
              '.bgGGGGGgGGg..',
              'bbggGGGggGg...',
              'bbbgggggddd...',
              'bb.bdddd......',
              'b....dl.......',
              '......l.......',
              '......l.......',
              '......l.......',
              '......l.......',
              '......l.......'],
    'peek': ['..........rr..',
             '.........Gerkk',
             '.........Gww..',
             '.........Gg...',
             '...gGGGg.gGg..',
             '..gGGGGGGgGGg.',
             '.gGGGGGGGgGg..',
             'bbgGGGGgggg...',
             'bbbggGggggd...',
             'bb.bggggdd....',
             'b...l.l.......',
             '....l.l.......',
             '....l.l.......',
             '....l..l......',
             '....l..l......',
             '....l..l......'],
    'ahead': ['..........rr....',
              '.........Gerkkk.',
              '.........Gww....',
              '.........Gg.....',
              '.........gGg....',
              '..........gGg...',
              '...........Gg...',
              '..........GGg...',
              '.....gGGGGGGg...',
              '..gGGGGGGGGgg...',
              '.bgGGGGGGggg....',
              'bbggGGGggggd....',
              'bbbgggggddd.....',
              'bb.bdddd........',
              'b....l.l........',
              '.....l.l........',
              '.....l..l.......',
              '.....l..l.......',
              '.....l..l.......'],
    'behind': ['........rr......',
               '....kkkreG......',
               '.......wwG......',
               '.........Gg.....',
               '.........gGg....',
               '..........gGg...',
               '...........Gg...',
               '..........GGg...',
               '.....gGGGGGGg...',
               '..gGGGGGGGGgg...',
               '.bgGGGGGGggg....',
               'bbggGGGggggd....',
               'bbbgggggddd.....',
               'bb.bdddd........',
               'b....l.l........',
               '.....l.l........',
               '.....l..l.......',
               '.....l..l.......',
               '.....l..l.......']}
CALLER = {
    'stand': ['......rr..',
              '......werk',
              '......Gg..',
              '.......Gg.',
              '.......Gg.',
              '...gGGGGg.',
              '.bgGGGGg..',
              'bbggGggd..',
              'bb.gdd....',
              'b..l.l....',
              '...l.l....',
              '...l.l....'],
    'call': ['........kk.',
             '......rk...',
             '......rekk.',
             '......wG...',
             '......Gg...',
             '......Gg...',
             '......Gg...',
             '...gGGGGg..',
             '.bgGGGGg...',
             'bbggGggd...',
             'bb.gdd.....',
             'b..l.l.....',
             '...l.l.....',
             '...l.l.....'],
    'crouch': ['...gg.......rr.',
               '..gGGg......Gerk',
               '..dGGGg.....ww..',
               '..ddgGGg...gg...',
               '..d.dgGGg..gg...',
               '.....dgGGgGgg...',
               '....bgGGGGGg....',
               '...bbgGGGg......',
               '...b.gddd.......',
               '......l.l.......',
               '......l.l.......',
               '......l.l.......'],
    'leap': ['.............rr.....',
             '.............Gerkk..',
             '.............ww.....',
             '......gg....Gg......',
             '....gGGGg...Gg..gg..',
             '..ggGGGGGg..GggGGGg.',
             '.dggg.gGGGgGGgGGGgd.',
             'dddg...gGGGGGGGggd.d',
             'd.dd....gGGGGGg.d...',
             '........gGGGGg......',
             '.......bbgggd.......',
             '......bbb.l.l.......',
             '......b...l.l.......',
             '..........l..l......',
             '..........l..l......']}
WING = (['...ddd..........',                                                    # up: one broad wing, bent at the joint
         '....dggg........',
         '.....gGGg.......',
         '......gGGg......',
         '......gGGGg.....',
         'lllldGGGGGGGGerk'],
        ['....ddd.........',                                                    # level, seen a little from below
         '.....dgggg......',
         'lllldGGGGGGGGerk',
         '.....dgGGGg.....',
         '....dggg........',
         '....d.d.........'],
        ['lllldGGGGGGGGerk',                                                    # down
         '.....dgGGGg.....',
         '.....dggGg......',
         '....dg.gg.......',
         '....d.dg........'])
GLIDE = ['.......ddgg...............',                                              # coming down: wings bowed from the shoulder, neck out, legs trailing
         '.....ddgGGGg..PPp.........',
         '....dd...gGGg..PPp........',
         '....d.d...gGGg..Pp........',
         '...........gGGgPPp........',
         '........gGGGGGGGGg........',
         'lllllbbgGGGGGGGGGggggg....',
         '.lllbbb.dgggggdd...gggrr..',
         '.....b...............werkk']
PARACHUTE = ['...ddgg.....PPp.......',                                              # the touch-down: body upright, both wings high, long legs reaching forward
             '.dddgGGg...PPPPp......',
             'dd..gGGGg..PPp.p......',
             'd.d...gGGg.PP.........',
             'd......gGGgPP.........',
             '.......gGGGGGg........',
             '.....gGGGGGGGggg......',
             '....gGGGGGGGg.gggg....',
             '...bgGGGGGgg.....grr..',
             '..bbggggggd.......werk',
             '..bb....l..l..........',
             '..b......l..l.........',
             '.........l..l.........',
             '..........l..l........',
             '..........ll.ll.......']
# what each does, by pose
WAKE = {0: 'sleep', 12: 'peek', 13: 'behind', 16: 'ahead', 23: 'behind', 27: 'sleep'}
SAY = {0: 'stand', 4: 'call', 8: 'crouch', 9: 'leap', 10: 'away', 26: 'crouch', 27: 'stand'}
UP = {10: (4, -8, 1), 11: (7, -11, 2), 12: (11, -14, 1), 13: (15, -18, 0), 14: (20, -22, 1), 15: (25, -26, 2), 16: (30, -31, 1)}
DOWN = {True: {21: (GLIDE, -14, 23), 22: (GLIDE, -6, 27), 23: (GLIDE, 1, 31), 24: (PARACHUTE, 5, 36), 25: (PARACHUTE, 9, 40)},
        False: {23: (PARACHUTE, -7, 42), 24: (PARACHUTE, 2, 42), 25: (PARACHUTE, 9, 42)}}       # the face has little sky: only the touch-down there, and whole


def clear(T, B, on):
    """One clear pixel of the still picture round a near crane, so that birds behind it never join its outline."""
    ring = shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1) | shifted(on, 1, -1) | shifted(on, -1, -1)
    ring &= ~on
    T.step[ring], T.name[ring] = B.step[ring], B.name[ring]


def wade(T, x0, x1, y):
    """The water round a standing crane's legs: one light level stroke, the legs in it."""
    T.put(box(x0, y, x1, y) & ~T.isa('ne_cranegrey'), 'ne_platte', 8.6)


def sleeper(T, B, p):
    """The near crane, in the shallows before the hide: asleep on one leg, its head laid back into its feathers."""
    on = T.sprite(SLEEPER[at_pose(WAKE, p)], 31 if at_pose(WAKE, p) in ('sleep', 'peek') else 29, 49, CRANE, flip=True)
    clear(T, B, on)
    wade(T, 34, 41, 49)


def caller(T, B, p, art):
    """The crane that starts it: it stretches its neck, calls, and goes up over the river; it glides back, legs trailing, and lands with them reaching forward."""
    how = at_pose(SAY, p)
    if how != 'away':
        clear(T, B, T.sprite(CALLER[how], 22 - {8: 4, 9: 7, 26: 4}.get(p, 0), 45 - 2 * (how == 'leap'), CRANE))
        if how != 'leap':
            wade(T, 23, 29, 45)
        for i in range(max(0, min(3, p - 4)) if how == 'call' else 0):        # its breath in the cold air, in three small puffs
            T.dot(33 + i, 31 - i // 2, 'ne_firstrose', 9.6 - .4 * i)
    elif p in UP:
        x, y, view = UP[p]
        clear(T, B, T.sprite(WING[view], 19 + x, 41 + y, dict(CRANE, l=('ne_cranegrey', 2.4))))
    elif p in DOWN[art]:
        rows, x, foot = DOWN[art][p]
        clear(T, B, T.sprite(rows, x, foot, CRANE))


# ---- the hide
def hide(T, art):
    """The dark room: rough boards round a wide opening and a narrow one, a lintel, a post, and a deep sill that catches the first light."""
    t = TOP[art]
    seams = (5, 26, 57, 61) if not art else (3, 8, 57, 61)
    row = np.searchsorted(np.array(seams), YY, side='right')
    grain = .7 * (vn(XX / 9.0, YY * 1.3, 1.0, 31) - .5) + .4 * (_hash(row, 0 * row, 6) - .5)
    wall = (YY < t) | (YY > SILL + 2) | (XX < 2) | (XX > 61)
    T.put(wall, 'ne_hidewood', whole(np.where(YY < t, 2.8, 1.6) + grain, 2))
    T.put(wall & np.isin(YY, seams), 'ne_hidewood', whole(np.where(YY < t, 1.8, .8), 2))
    for x0, x1 in ((4, 41), (49, 59)) if art else ():                         # the shutters of both openings, hooked up under the roof
        T.put(box(x0, 2, x1, 10), 'ne_hidewood', whole(3.6 + grain, 2))
        T.put(box(x0, 5, x1, 5), 'ne_hidewood', 2.8)
        T.put(box(x0, 10, x1, 10), 'ne_hidewood', 5.0)
        T.put(box(x0, 11, x1, 11) | box(x1 + 1, 3, x1 + 1, 11), 'ne_hidewood', 1.4)
        for x in (x0 + 4, x1 - 4) if x1 - x0 > 20 else (x0 + 5,):
            T.put(box(x, 0, x, 3), 'ne_awningiron', 4.6)
    T.put(box(0, t - 2, 63, t - 2), 'ne_hidewood', 1.4)
    T.put(box(2, t - 1, 61, t - 1), 'ne_hidewood', 4.6)
    T.put(box(POST[0], t, POST[1], SILL), 'ne_hidewood', 2.4)
    T.put(box(POST[0], t, POST[0], SILL), 'ne_hidewood', 4.0)
    T.put(box(0, SILL, 63, SILL), 'ne_hidewood', 7.4)
    T.put(box(0, SILL + 1, 63, SILL + 1), 'ne_hidewood', 5.6)
    T.put(box(0, SILL + 2, 63, SILL + 2), 'ne_hidewood', 2.4)


# ---- the people. s skin, S skin in the light of the opening, n nose, m mouth, e eye, r hair, h hat, H lit hat, D hat's shaded side, B and b its turned-up edge, q bobble
def ink(ramp, skin, hair, hat, h, edge, coat, mitt, lock='ne_hair'):
    return dict(s=(ramp, skin), S=(ramp, skin + .7), n=(ramp, skin + .9), m=(ramp, skin - 1.0), e=('ne_hair', 0), r=(lock, hair), R=(lock, hair + .7), z=(ramp, skin - 2.4), h=(hat, h), H=(hat, h + 1.2), D=(hat, h - 1.2), B=edge, b=(edge[0], edge[1] - 1.2),
                q=(edge[0], edge[1] + .6), c=coat, C=(coat[0], coat[1] + 2.0), a=(coat[0], coat[1] + 1.2), M=mitt, k=(mitt[0], mitt[1] - 1.6))


WHO = {'man': ink('ne_skindeep', 4.8, .5, 'ne_cloth_teal', 4.2, ('ne_paint_cream', 7.0), ('ne_denim', 2.4), ('ne_paint_cream', 6.0)),
       'child': ink('ne_skin', 5.0, 1.0, 'ne_shakepink', 3.6, ('ne_shakepink', 6.4), ('ne_cloth_green', 2.8), ('ne_shakepink', 5.4)),
       'woman': ink('ne_skinrose', 6.4, 6.2, 'ne_cloth_plum', 4.6, ('ne_cloth_plum', 7.0), ('ne_elmbark', 3.2), ('ne_cloth_plum', 6.2), 'ne_cranegrey'),
       'guest': ink('ne_skin', 4.4, .4, 'ne_strawgrass', 4.4, ('ne_strawgrass', 6.8), ('ne_boxcar', 3.6), ('ne_strawgrass', 6.0))}
WHO['child'].update(m=('ne_skin', 4.5), z=('ne_skin', 4.0))                     # a sleeping face is soft: mouth and eyelid close to the skin
HEAD = {'side': ['...qqq...',
                 '...qqq...',
                 '..hhhH...',
                 '.DhhhhH..',
                 '.DhhhhhH.',
                 '.BbBbBbB.',
                 '.rrrsSS..',
                 '.rrssSeS.',
                 '.rrssssSn',
                 '..rssmmS.',
                 '...ssSS..'],
        'back': ['...qqq...',
                 '...qqq...',
                 '..hhhH...',
                 '.DhhhhH..',
                 '.DhhhhhH.',
                 '.BbBbBbB.',
                 '.rRrrRrr.',
                 '.rRrrRrr.',
                 '.rrRrrRr.',
                 '..rRrrR..',
                 '...sss...'],
        'awake': ['..qq....',
                  '..qqq...',
                  '.hhhhH..',
                  'DhhhhHH.',
                  'BbBbBbB.',
                  'rrrsSS..',
                  'rrssSeS.',
                  'rrssssSn',
                  '.rssmmS.',
                  '..ssSS..'],
        'asleep': ['..qq....',
                   '..qqq...',
                   '.hhhhH..',
                   'DhhhhHH.',
                   'BbBbBbB.',
                   'rrrsSS..',
                   'rrssszS.',
                   'rrssssSn',
                   '.rssmmS.',
                   '..ssSS..']}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, r=1.45):
    C = WHO[who]
    b = elbow(a, c, bone, side)
    ARMS.setdefault(who, set()).add((round(2 * bone, 2), round(float(np.hypot(c[0] - a[0], c[1] - a[1])), 2)))
    on = along(a, b, r) | along(b, c, r)
    T.put(shifted(on, 0, 1) | shifted(on, -1, 0) | shifted(on, 1, 0), C['c'][0], max(.4, C['c'][1] - 1.4))
    T.put(on, *C['a'])
    T.put(on & ~shifted(on, 0, 1), *C['C'])


KID = 15                                                                      # the first column of the child's head
HOLD = ['MM.', 'MMM', 'MM.']                                                  # the man's mitten on the child's far shoulder: two fingers wide, the thumb apart
MITT = ['.M..', 'MMMM', 'MMMk']


def bust(T, who, x, y, wide):
    """Shoulders and back from row y down, a lit line along the shoulders."""
    d = ((XX + .5 - x) / (wide / 2)) ** 2 + ((YY + .5 - (y + 6)) / 6.5) ** 2
    on = ((d < 1) | ((np.abs(XX + .5 - x) < wide / 2) & (YY > y + 5))) & (YY >= y)
    if who == 'guest':                                                        # nearer to us: sloping shoulders, a broad back and the seam of a sleeve
        on = (np.abs(XX + .5 - x) < np.minimum(wide / 2, 2.2 + 1.45 * (YY - y))) & (YY >= y)
    T.put(on, *WHO[who]['c'])
    T.put(on & ~shifted(on, 0, 1), *WHO[who]['C'])
    if who == 'guest':
        T.put(box(56, 55, 56, 63), WHO[who]['c'][0], WHO[who]['c'][1] - 1.4)


LOOK = {'man': {0: 'side', 21: 'back', 23: 'left', 27: 'back', 28: 'side'},
        'woman': {0: 'left', 11: 'back', 20: 'left'}, 'guest': {0: 'back'}}
RISE = {0: 0, 10: 1, 26: 0}                                                   # the guest at the end sits up by a row to see over the sill
NOD = {0: 0, 14: 1, 15: 2, 16: 3, 28: 2, 29: 1, 30: 0}                               # how many rows the child's head stands above the sill it slept on


def person(T, who, p):
    C = WHO[who]
    if who == 'child':
        up = at_pose(NOD, p)
        bust(T, who, KID + 5.0, 51 - up, 10)
        arm(T, who, (KID + 8.0, 55.0 - up), (KID + 13.5, 52.0), 4.5, 1, 1.3)
        T.sprite(MITT, int(KID + 13), SILL + 2, C, flip=True)
        T.sprite(HOLD, KID + 7, 54 - up, WHO['man'])
        T.put(box(KID + 1, 50 - up, KID + 6, 51 - up), *C['b'])
        T.put(box(KID + 1, 51 - up, KID + 6, 51 - up), *C['H'])
        T.put(box(KID + 2, 52 - up, KID + 3, 54 - up), *C['b'])
        T.sprite(HEAD['awake' if up > 1 else 'asleep'], KID, SILL - 1 - up, C)
        return
    x, wide = {'man': (0, 13), 'woman': (47, 13), 'guest': (56, 17)}[who]
    bust(T, who, x + 4.5 + (who == 'guest'), 48, wide)
    T.put(box(x + 2, 46, x + 6, 48), *C['c'])
    look = at_pose(LOOK[who], p)
    if who == 'woman':
        arm(T, who, (50.0, 51.5), (43.5, 52.0), 5.5, -1)
        T.sprite(MITT, 40, SILL + 2, C)
        for y in range(46, 53):                                               # her plait, down the back
            u = 51 if look == 'back' else 53
            T.dot(u + y % 2, y, *C['R'])
            T.dot(u + 1 - y % 2, y, *C['r'])
    T.sprite(HEAD['side' if look == 'left' else look], x, 46 - (at_pose(RISE, p) if who == 'guest' else 0), C, flip=look == 'left')


def embrace(T, p):
    """The man's arm goes down from his shoulder and behind the child's back; the mitten on the far shoulder is drawn with the child and rises with it."""
    arm(T, 'man', (8.5, 52.0), (KID + 6.0, 55.0 - at_pose(NOD, p)), 9.0, 1)


def still(art):
    if art not in _STILL:
        T, R = Tones(), Tones()
        river(T, art)
        hide(R, art)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _STILL[art] = T, R, light(im)
    return _STILL[art]


_STILL = {}


def scene(p, art):
    p %= BEATS
    B, R, L = still(art)
    T = B.copy()
    flock(T, B, L, p, (2,))
    flock(T, B, L, p, (1,))
    flock(T, B, L, p, (0,))
    caller(T, B, p, art)
    sleeper(T, B, p)
    for i, n in enumerate(R.names):
        T.put((R.step >= 0) & (R.name == i), n, R.step)
    for who in ('woman', 'guest', 'man'):
        person(T, who, p)
    embrace(T, p)
    person(T, 'child', p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the river wakes')


if __name__ == '__main__':
    boards = {'hide boards': [(y, pk.shade('ne_hidewood', 3.0)) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=boards)
    pk.finish(problems, code)
