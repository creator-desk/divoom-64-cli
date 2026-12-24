"""torch-lake-sandbar: small boats and paddleboards over a pale sandbar in glass-green water, of the Michigan series on a 64x64 LED panel.

The picture. Early afternoon on Torch Lake, seen from slightly above. A broad bar of honey sand lies under ankle- to knee-deep water: pale mint on its back, then turquoise, then strong blue where the bottom drops away, under a low dark wooded
shore. A red open motorboat is anchored near us, a small white one lies farther off. A dog in a yellow vest sits at the bow of a paddleboard while its person kneels behind it with the paddle; a second paddler stands far out. One person sits in
a pink swim ring, two stand in the water, and two beach umbrellas lean on the last dry strip of sand. Everything that floats lays its shadow on the sand below, down and to the right: that is what makes the water clear. The sun stands high on the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The kneeling paddler gives three slow strokes and the board glides a short way; the dog looks back, wags its tail, and the board drifts back to its place. The one in
the ring flicks up one splash. A man in the shallows puts up a hand. The boats and the ring rise and dip a pixel, a net of sunlight wanders slowly over the sand.

The face. The horizon lies sixteen rows lower under plain sky; nothing at x 10-54 above row 28 changes.

Helpers to reuse: bar (clean bands of depth from two hand-laid edges), net (a wandering net of light that closes exactly), umbrella (a tilted dome of gores), cast (a shadow on the bottom), BOAT, BOARDER with DOG, RING, WADERS."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'torch-lake-sandbar'
FRAMES, SPEED = 48, 200
META = {"title": "Sandbar Sunday", "category": "nature",
        "description": "A pale sandbar in the glass-green water of Torch Lake: boats at anchor, umbrellas, a swim ring, and a dog riding the bow of a paddleboard. "
                       "#michigan #lake #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')
SAFE = {'mi_day': 0.8}                # the lowest step of the sky that may lie behind the text

# The series' ramps, from the opener: shadow .. full light, 11 steps (0-10); mi_torch_water is this design's own.
pk.register_ramps({
    # clear lake over sand, by depth: strong blue (0-2), lake blue (3), turquoise (4-5), glass green (6), pale mint (7-8), sunlit sand under a hand of water (9-10)
    'mi_torch_water': pk.make_ramp(['#0C4494', '#0E72B4', '#16A2B6', '#52CCAE', '#A4E6BC', '#F0F4C4']),
    # clear day sky, late afternoon: azure (0-2), soft azure (3-4), pale blue (5-6), pearl (7-8), honey cream (9-10)
    'mi_day': pk.make_ramp(['#3A94E2', '#64B2EE', '#94CEF4', '#C4E4F6', '#F2ECE2', '#FFF0C8']),
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # honey dune sand: violet shade (0-1), mauve (2-3), rose honey (4), honey (5-6), pale honey (7-8), sunlit cream (9-10)
    'mi_sand': pk.make_ramp(['#5C5098', '#9474A6', '#E0A46E', '#F6C070', '#FFDC94', '#FFF4CE']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # weathered wood, docks and planks: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mi_wood': pk.make_ramp(['#2A2256', '#564A80', '#9270A0', '#CC9EA4', '#ECCCAE', '#FFF0D2']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, coral: wine (0-1), rose red (2-3), coral (4-6), salmon (7-8), shine (9-10)
    'mi_coral': pk.make_ramp(['#4C1448', '#98284E', '#E0524C', '#FF8668', '#FFBA9A', '#FFECDA']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # flowers in lilac and pink, water lilies and cloth: violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
})
FINE = ('mi_day',)                    # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the water

def line_at(pts):
    """For every column the row of a smooth-cornered line through (column, row) points."""
    return np.interp(XX, [q[0] for q in pts], [q[1] for q in pts])


def bar(P):
    """How pale the water is at every pixel, as steps of mi_torch_water: on the bar's back, between its far and its near edge, mint over sand; beyond each edge it deepens in clean bands, in few rows far off and in more near us."""
    far, near = line_at(P['far']), line_at(P['near'])
    wander = 1.6 * (vn(XX / 2.6, YY * 1.1, 3.4, 5) - 0.5)
    out = (far - YY + 0.6 * wander) / P['drop'][0]                       # rows past the far edge
    down = (YY - near + 2.6 * wander) / P['drop'][1]
    deep = np.maximum(out, down)
    s = np.interp(deep, [-1.6, -0.5, 0.0, 0.5, 1.0, 1.5, 2.1], [7.4, 7.0, 6.2, 5.2, 4.0, 2.6, 1.2])
    crest = np.hypot((XX - P['dry'][0]) / P['dry'][2], (YY - P['dry'][1]) / P['dry'][3]) + 0.3 * (vn(XX / 2, YY, 3.0, 8) - 0.5)
    s = np.where(deep < 0, np.maximum(s, np.interp(crest, [1.0, 1.4, 2.2, 3.4, 3.9], [9.4, 8.6, 8.2, 7.6, 7.0])), s)
    return whole(s, 1), crest


CELLS = [(i, j) for i in range(-1, 11) for j in range(-1, 17)]


def net(P, p):
    """The net of sunlight on the sand: the seams between cells whose middles each go round a small circle once a loop, flatter and smaller with distance. 1 on a seam, 0 elsewhere."""
    v = (YY - P['H']) / (N - P['H'])
    scale = 0.55 + 0.75 * np.clip(v, 0, 1)
    gx, gy = (XX - 32) / scale / 8.0 + 4.6, 14.0 * np.log1p(1.6 * np.clip(v, 0, 1)) / math.log(2.6)
    first, second = np.full((N, N), 99.0), np.full((N, N), 99.0)
    for i, j in CELLS:
        a, b, c = (float(_hash(float(i), float(j), q)) for q in (3, 4, 5))
        turn = 2 * math.pi * (p / BEATS + c)
        d = np.hypot(gx - i - 0.5 * (j % 2) - 0.55 * a - 0.26 * math.cos(turn), gy - j - 0.55 * b - 0.26 * math.sin(turn))
        second = np.where(d < first, first, np.minimum(second, d))
        first = np.minimum(first, d)
    return second - first < 0.11


def water(T, P, p):
    s, crest = bar(P)
    shallow = (s >= 6) & (s < 9)
    s = s + 0.9 * (net(P, p) & shallow & (YY > P['H'] + 9))
    for x, y, long in P['swell']:                                        # a few long level swells on the deep water
        s[y, x:x + long] += 0.8
    T.put(YY >= P['H'], 'mi_torch_water', whole(s, 2))
    T.bed = whole(bar(P)[0], 1)                                          # the bottom without its net of light, for the shadows
    dry = (crest < 1) & (YY > P['H'])
    T.put(dry, 'mi_sand', whole(np.where(crest < 0.62, 7.4, 6.4), 1))


def shore(T, P):
    """The low wooded shore: one uneven belt of round crowns, its top lit, its foot in deep shade over a thin line of beach."""
    H = P['H']
    top = np.floor(H - P['wood'] - 1.9 * (vn(XX, 0 * XX, 5.0, 11) - 0.35) - 1.1 * (vn(XX, 0 * XX, 2.2, 12) > 0.62) + 0.5)
    on = (YY >= top) & (YY < H)
    T.put(on, 'mi_forest', whole(1.2 + 1.8 * (vn(XX, YY * 1.6, 2.4, 13) > 0.55) * (YY < H - 1), 1))
    T.put(on & (YY == top), 'mi_forest', whole(3.4 + 1.2 * (vn(XX, 0 * XX, 2.4, 14) > 0.5), 1))
    for a, long, s in ((9, 7, 5.0), (46, 4, 3.6)):                       # two scraps of beach at its foot
        for x in range(a, a + long):
            T.dot(x, H - 1, 'mi_sand', s)
    T.put((YY == H), 'mi_torch_water', 0.4)


def cast(T, rows, x0, foot, dx, dy, deep=2.0, flat=1.0):
    """The shadow of a sprite on the sand under the water: its outline moved by dx columns and dy rows and pressed to `flat` of its height, every pixel `deep` steps down its own ramp."""
    seen = set()
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                seen.add((x0 + i + dx, foot + dy - int((len(rows) - 1 - j) * flat + 0.5)))
    for x, y in sorted(seen):
        if 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] in ('mi_torch_water', 'mi_sand'):
            wet = T.names[T.name[y, x]] == 'mi_torch_water'
            T.step[y, x] = max(1.0, whole(max(T.bed[y, x] - deep - 0.5, min(T.bed[y, x], 5.0)) if wet else T.step[y, x] - deep, 2))


def glint(T, x, y, long, step=9.6):
    for i in range(long):
        if 0 <= x + i < N and 0 <= y < N and T.names[T.name[y, x + i]] == 'mi_torch_water':
            T.dot(x + i, y, 'mi_torch_water', step)


# ---- boats. W lit white, w white in shade, i dark inside, s seat, S its back, g glass, G its frame, h lit hull, H hull, K its foot, k engine, e its pale cover

BOAT = ['............Gg.......',
        '.WWW.......Ggg.......',
        'WWWWWWWW...Gggg.SS.ee',
        'hWWiiiiWWWWGgggiSSWee',
        'hhWiissiiiiGgiiissWkk',
        '.hhWWWWWWWiiiiiissWkk',
        '.HhhhhhhhhWWWWWWWWWkk',
        '..Hhhhhhhhhhhhhhhhhk.',
        '...HHHHHHHHHHHHHHHHk.',
        '....KKKKKKKKKKKKKKK..']
HULL = [r for r in BOAT[5:]]
FAR_BOAT = ['......g...',
            'WW...gg.e.',
            'wWWWWWWWWk',
            '.wwwwwwwwk',
            '..KKKKKKK.']
BOAT_INK = dict(W=('mi_white', 8.6), w=('mi_white', 5.4), i=('mi_ink', 2.6), s=('mi_butter', 7.6), S=('mi_butter', 5.4), g=('mi_denim', 7.6), G=('mi_ink', 4.0), h=('mi_cherry', 5.2), H=('mi_cherry', 3.6), K=('mi_cherry', 1.4),
                k=('mi_ink', 1.8), e=('mi_ink', 5.4))


def boat(T, P, p):
    x, y = P['boat']
    y += dip(p, 2, 0)
    cast(T, HULL, x, y, 3, 5, 1.8, 0.9)
    T.sprite(BOAT, x, y, BOAT_INK)
    ax, ay = P['anchor']                                                 # the line runs down at a slope to a small anchor in the sand
    pts = pk.line(x - 1, y - 6, ax, ay)
    for n, (a, b) in enumerate(pts):
        T.dot(a, b, 'mi_wood', 8.6 if n < 4 else 4.4 if n < len(pts) - 1 else 2.0)
    for a, long in ((2, 4), (9, 3), (15, 5)):
        glint(T, x + a, y + 1, long, 8.6)


def far_boat(T, P, p):
    x, y = P['small']
    y += dip(p, 1, 9)
    cast(T, FAR_BOAT[2:], x, y, 1, 2, 1.4)
    T.sprite(FAR_BOAT, x, y, dict(BOAT_INK, K=('mi_denim', 1.4)))


def dip(p, times, late):
    """0 or 1: a hull rises and dips a pixel, `times` a loop."""
    return int(math.sin(2 * math.pi * (times * (p - late) / BEATS)) > 0.35)


# ---- the paddleboards. B board, b its side, h hair, s skin, z skin in shade, e eye, v life jacket, V its shade, t shorts

BOARD = ['..BBBBBBBBBBBBBBBBBB..',
         'BBBBBBBBBBBBBBBBBBBBBB',
         '.bbbbbbbbbbbbbbbbbbbb.']
KNEEL = ['..hhhh.',
         '.shhhhh',
         '.seshhh',
         '.ssshh.',
         '..ssz..',
         '.vvvVV.',
         '.vvvvVV',
         '.vvvvVV',
         '.VVVVV.',
         '.ttttT.',
         '.ttttT.',
         '.ssszzz']
# paddle and arms for each part of a stroke, laid over the kneeling body: top of the shaft, its blade end, then the pixels of the far and of the near arm, from the body's left column and top row; each arm is about five pixels long from the shoulder over the elbow to the hand
STROKE = {
    'rest': ((-1, 4), (13, 13),
             [(0, 6), (0, 7), (-1, 5), (-1, 4)],
             [(5, 6), (6, 6), (5, 7), (4, 8), (4, 7)]),
    'reach': ((-1, 2), (-2, 15),
              [(0, 5), (-1, 5), (-2, 5), (-2, 4), (-1, 3), (-2, 3)],
              [(3, 6), (2, 6), (1, 7), (0, 7), (-1, 7), (-1, 8)]),
    'pull': ((-3, 4), (4, 15),
             [(0, 6), (-1, 6), (-2, 5), (-3, 4), (-3, 5)],
             [(4, 6), (3, 7), (2, 7), (1, 8), (0, 8), (0, 9)]),
    'out': ((-2, 5), (12, 14),
            [(0, 6), (0, 7), (-1, 6), (-2, 5), (-2, 6)],
            [(5, 6), (6, 7), (5, 8), (4, 9), (3, 9)]),
}
DOG = {'ahead': ['..dDD....',
                 'nddDD....',
                 'wwdDD....',
                 '..dvv....',
                 '..wvvv...',
                 '..wvvvd..',
                 '..d.ddd..',
                 '..d.ddd..'],
       'back': ['.DDd.....',
                '.DDddn...',
                '.DDdww...',
                '..dvv....',
                '..wvvv...',
                '..wvvvd..',
                '..d.ddd..',
                '..d.ddd..']}
BOARD_INK = dict(B=('mi_white', 8.8), b=('mi_coral', 5.0), h=('mi_fur', 1.2), s=('mi_skin', 6.6), z=('mi_skin', 5.2), e=('mi_fur', 0.2), v=('mi_coral', 5.6), V=('mi_coral', 3.8), t=('mi_denim', 4.4), T=('mi_denim', 3.0))
DOG_INK = dict(d=('mi_fur', 4.0), D=('mi_fur', 1.8), w=('mi_fur', 8.6), e=('mi_fur', 0.2), n=('mi_fur', 0.6), v=('mi_butter', 6.4))


def glide_at(p):
    """How far the board has gone at pose p, the part of the stroke and the dog's pose."""
    go = [0, 0, 0, 1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 7, 8, 8, 8, 8, 8, 7, 7, 6, 5, 5, 4, 3, 3, 2, 1, 1, 0, 0]
    part = {2: 'reach', 3: 'pull', 4: 'out', 5: 'reach', 6: 'pull', 7: 'out', 8: 'reach', 9: 'pull', 10: 'out'}
    return go[p], part.get(p, 'rest'), 'back' if 13 <= p <= 18 else 'ahead'


def boarder(T, P, p):
    x, y = P['board']
    on, part, look = glide_at(p)
    x -= int(on * P['glide'] + 0.5)
    cast(T, BOARD, x, y, 3, P['under'], 2.0)
    cast(T, ['.XXXX.', 'XXXXXX'], x + 14, y, 4, P['under'] + 1, 2.0)
    T.sprite(BOARD, x, y, BOARD_INK)
    for a, long in ((3, 3), (12, 4)):
        glint(T, x + a, y + 1, long)
    if on and p < 13:                                                    # a short wake while it glides
        glint(T, x + 23, y - 1, 2)
        glint(T, x + 22, y + 1, 3)
    T.sprite(DOG[look], x + 1, y - 1, DOG_INK)
    for a, b in [(8, 2), (9, 3), (10, 4)] if p in (2, 4, 14, 16, 18) else [(8, 2), (9, 2), (10, 3)]:
        T.dot(x + a, y - b, 'mi_fur', 4.0)
    bx, top = x + 14, y - 1 - len(KNEEL) + 1
    a, b, far, near = STROKE[part]
    T.sprite(KNEEL, bx, y - 1, BOARD_INK)
    shaft = pk.line(bx + a[0], top + a[1], bx + b[0], top + b[1])
    for n, (c, d) in enumerate(shaft):
        blade = n >= len(shaft) - 3
        T.dot(c, d, *(('mi_cherry', 4.6) if blade else ('mi_ink', 2.0)))
        if blade:
            T.dot(c, d + 1, 'mi_cherry', 3.6)
    T.dot(shaft[-2][0], shaft[-2][1] - 1, 'mi_cherry', 5.4)
    for c, d in near:                                                    # the near arm's own shade on the vest
        if d < 8 and 0 < c < 7:
            T.dot(bx + c, top + d + 1, 'mi_coral', 3.0)
    for arm, step in ((far, 5.6), (near, 7.2)):
        for c, d in arm:
            T.dot(bx + c, top + d, 'mi_skin', step)


FAR_PADDLER = ['.hh....', '.sh....', 'scc....', '.scc...', '.cc....', '.tt....', '.t.t...', 'BBBBBBB', '.bbbbb.']
FAR_SHAFT = [(-1, 1), (-1, 2), (-2, 3), (-2, 4), (-3, 5), (-3, 6), (-4, 7)]


def far_paddler(T, P, p):
    x, y = P['paddler']
    x += int(round(1.4 * math.sin(2 * math.pi * p / BEATS)))
    T.sprite(FAR_PADDLER, x, y, dict(h=('mi_ink', 0.8), s=('mi_skin', 5.8), c=('mi_butter', 6.6), t=('mi_ink', 1.2), B=('mi_white', 8.6), b=('mi_lake', 1.0)))
    for a, b in FAR_SHAFT:
        T.dot(x + a + 1, y - 8 + b, 'mi_wood', 8.0)


# ---- people in the water

RING = ['...hhh....',
        '..hhhhs...',
        '..hhses...',
        '.hhhsss...',
        '.h..ss....',
        '.rrccccrr.',
        'rrrccccrrr',
        'RrrrrrrrrR',
        '.RRrrrrRR.',
        '...RRRR...']
RING_INK = dict(e=('mi_fur', 0.4), h=('mi_fur', 1.0), s=('mi_skin', 4.8), z=('mi_skin', 3.8), c=('mi_butter', 6.4), r=('mi_bloom', 6.4), R=('mi_bloom', 4.2))


# her arms, from the ring's left column and the rows above its foot: lying over the ring, reaching down to the water, flicking up
RING_ARMS = dict(left=[(2, 4), (1, 3), (1, 2), (1, 1), (2, 1)], rest=[(7, 4), (8, 3), (8, 2), (8, 1), (7, 1)], down=[(7, 4), (8, 3), (9, 3), (10, 2), (10, 3)], up=[(7, 4), (8, 4), (9, 4), (9, 5), (9, 6), (10, 6)])
# the splash her hand throws, by age: (columns right of the ring, rows above its foot, step of mi_white)
SPRAY = [[(1, 2, 9), (2, 3, 9), (2, 2, 8), (3, 2, 8)],
         [(1, 1, 8), (2, 2, 8), (2, 3, 9), (3, 3, 9), (3, 4, 9), (4, 5, 9), (4, 2, 9), (5, 3, 9)],
         [(1, 1, 8), (2, 1, 8), (3, 2, 9), (4, 3, 9), (5, 4, 9), (6, 5, 9), (4, 1, 8), (5, 2, 9), (6, 2, 9), (8, 4, 9), (4, 7, 9)],
         [(2, 1, 8), (3, 1, 8), (4, 1, 8), (6, 2, 9), (7, 2, 9), (8, 3, 9), (10, 2, 9), (6, 1, 8)],
         [(3, 1, 7), (4, 1, 7), (7, 1, 8), (8, 1, 8), (9, 1, 8)],
         [(4, 1, 7), (5, 1, 7), (9, 1, 7)]]
SPLASH_AT = 21


def ring(T, P, p):
    x, y = P['ring']
    y += dip(p, 2, 5)
    cast(T, RING[5:], x, y, 3, 5, 2.0)
    T.sprite(RING, x, y, RING_INK)
    glint(T, x + 2, y + 1, 3, 7.6)
    age = p - SPLASH_AT
    for pose in ('left', 'rest' if not -2 <= age <= 2 else 'down' if age < 0 else 'up'):          # the arm goes down to the water, then flicks up
        for a, b in RING_ARMS[pose]:
            T.dot(x + a, y - b, 'mi_skin', 4.8)
    if 0 <= age < len(SPRAY):
        for a, b, s in SPRAY[age]:
            T.dot(x + 9 + a, P['ring'][1] - b, 'mi_white', s)


# each two columns wider than the body on both sides, for the arms
WADERS = {
    'woman': ['...hhh...', '...hhss..', '...hhes..', '...hhs...', '...ccc...', '..sccCs..', '.s.ccCs..', '.ssccCss.', '...s.z...'],
    'man': ['...hhh...', '...shh...', '...seh...', '....s....', '...sssz..', '...szzz..', '...sss.z.', '...tttTz.', '...ttTzz.', '...s.z...'],
    'man_up': ['..shhh...', '.s.shh...', '.s.seh...', '.s..s....', '..ssssz..', '...sssz..', '...sss.z.', '...tttTz.', '...ttTzz.', '...s.z...'],
    'woman_up': ['...hhh...', '...hhss..', '...hhes..', '...hhs.ss', '...ccc..s', '..sccCss.', '.s.ccC...', '.ssccC...', '...s.z...'],
}
WOMAN = dict(e=('mi_fur', 2.0), h=('mi_fur', 4.4), s=('mi_skin', 7.4), z=('mi_skin', 6.0), c=('mi_denim', 2.8), C=('mi_denim', 1.6))
MAN = dict(e=('mi_fur', 0.2), h=('mi_ink', 0.8), s=('mi_skin', 4.8), z=('mi_skin', 3.6), t=('mi_cherry', 4.8), T=('mi_cherry', 3.4))
def wading(T, x, y, rows, ink):
    """Someone knee-deep, the waterline on row y: the shadow lies on the sand, two pale rows of leg show through the water and a broken ripple rings the knees."""
    cast(T, ['XXXX..', '.XXXXX', '...XXX'], x + 2, y, 0, 4, 1.8)
    T.sprite(rows, x - 2, y, ink)
    for a in (1, 3):
        T.dot(x + a, y + 1, 'mi_torch_water', 4.0)
        T.dot(x + a, y + 2, 'mi_torch_water', 4.6)
        T.dot(x + a + 1, y + 1, 'mi_torch_water', 8.6)


def waders(T, P, p):
    (x0, y0), (x1, y1) = P['waders']
    wading(T, x0, y0, WADERS['woman_up' if 23 <= p <= 27 else 'woman'], WOMAN)
    wading(T, x1, y1, WADERS['man_up' if 6 <= p <= 11 else 'man'], MAN)


# ---- the dry crest

def umbrella(T, x, y, wide, one, two, lean=0.5, turn=0.2, pole=8):
    """A beach umbrella leaning to the left and a little toward us: a shallow dome of eight gores in two colours, 6 x 6 samples a pixel, each pixel one tone. x, y: the middle of its rim; lean: how far its top tips to the left, in radians."""
    R, tall = wide / 2.0, 0.36 * wide
    n = 6
    votes = {}
    ax = np.array([-math.sin(lean), -math.cos(lean) * 0.86, 0.50])          # the pole's direction: right, down, toward us
    ax /= np.linalg.norm(ax)
    u = np.cross(ax, [0, 1, 0.3])
    u /= np.linalg.norm(u)
    v = np.cross(ax, u)
    best = {}
    for a in np.linspace(0, 2 * math.pi, 420, endpoint=False):
        g = (a / (2 * math.pi) * 8 + turn) % 8
        edge = math.cos(math.pi / 8) / math.cos((g % 1 - 0.5) * math.pi / 4)        # straight rims between the ribs
        for r in np.linspace(0, 1, 70):
            q = u * R * r * edge * math.cos(a) + v * R * r * edge * math.sin(a) + ax * tall * (1 - r ** 2.2)
            key = (int(math.floor((x + q[0] + 0.5) * n)), int(math.floor((y + q[1] + 0.5) * n)))
            if key not in best or q[2] > best[key][0]:
                side = u * math.cos(a) + v * math.sin(a)
                nrm = side * r * 1.2 + ax
                best[key] = (q[2], int(g), float(nrm @ np.array([-0.55, -0.75, 0.35])) / float(np.linalg.norm(nrm)))
    foot = (x - ax[0] * pole, y - ax[1] * pole)
    for a, b in pk.line(x, y, *foot):
        T.dot(a, b, 'mi_wood', 2.6)
    for (a, b), (_, g, light) in sorted(best.items()):
        votes.setdefault((a // n, b // n), []).append((g, light))
    for (a, b), got in sorted(votes.items()):
        if len(got) >= 0.42 * n * n and 0 <= a < N and 0 <= b < N:
            even = sum(g % 2 == 0 for g, _ in got) * 2 >= len(got)
            light = float(np.mean([l_ for _, l_ in got]))
            name, step = one if even else two
            T.dot(a, b, name, whole(step + (0.8 if light > 0.75 else 0 if light > 0.45 else -1.4), 2))
    return foot


def crest(T, P):
    for x, y, long in P['shades']:                                       # the umbrellas' shade on the sand
        for j, (a, b) in enumerate(long):
            for c in range(a, b + 1):
                if x + c < N and T.names[T.name[y + j, x + c]] in ('mi_sand', 'mi_torch_water'):
                    T.step[y + j, x + c] -= 2.4
    for x, y, wide, one, two, lean, turn, pole in P['umbrellas']:
        umbrella(T, x, y, wide, one, two, lean, turn, pole)


RED = (('mi_cherry', 5.4), ('mi_butter', 8.0))
VIOLET = (('mi_bloom', 2.4), ('mi_white', 8.4))
PLAN = {
    True: dict(H=14, wood=3.2, sky=[(0, 0.0), (7, 0.25), (11, 1.25), (14, 2.0)], far=[(0, 29), (20, 27), (40, 24), (64, 23)], near=[(0, 43), (14, 49), (30, 56), (44, 63), (64, 75)], drop=(4.6, 6.5), dry=(55, 31.5, 13, 3.4),
               swell=((4, 17, 7), (24, 16, 5), (50, 17, 8), (37, 18, 4)), boat=(6, 38), anchor=(1, 41), small=(32, 21), paddler=(14, 24), board=(32, 53), under=6, glide=1.0, ring=(4, 59), waders=((30, 36), (37, 38)),
               shades=((47, 33, ((0, 8), (1, 9), (3, 8))), (58, 34, ((0, 5), (1, 5)))), umbrellas=((47, 25, 13, *RED, 0.5, 0.2, 9), (58, 29, 9, *VIOLET, 0.5, 0.75, 7))),
}
PLAN[False] = dict(
    PLAN[True], H=30, wood=2.6, sky=[(0, 0.8), (12, 0.8), (22, 1.25), (30, 2.5)], far=[(0, 41), (20, 39), (40, 37), (64, 36)], near=[(0, 53), (14, 57), (30, 64), (64, 76)], drop=(3.6, 5.0), dry=(56, 43, 11, 2.8),
    swell=((4, 33, 7), (24, 32, 5), (50, 33, 8)), boat=(5, 50), anchor=(0, 53), small=(17, 36), paddler=(5, 39), board=(32, 58), under=4, glide=0.7, ring=(5, 62), waders=((29, 43), (36, 44)), shades=((54, 44, ((0, 6), (1, 7))),),
    umbrellas=((54, 37, 12, *RED, 0.5, 0.2, 8),))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    water(T, P, p)
    shore(T, P)
    uncross(T)
    far_paddler(T, P, p)
    far_boat(T, P, p)
    crest(T, P)
    waders(T, P, p)
    boat(T, P, p)
    ring(T, P, p)
    boarder(T, P, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sandbar')


if __name__ == '__main__':
    assert all(s >= SAFE['mi_day'] for _, s in PLAN[False]['sky'])
    assert min(pk.contrast(rgb(t), rgb(pk.shade('mi_day', i / 10))) for t in TEXT for i in range(8, 101)) >= 4.55
    skies = {'early afternoon': [(y, pk.shade('mi_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
