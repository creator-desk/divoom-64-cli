"""one-cloud-herd: one of the Kansas series, held for 11 June 2029.

The picture. High noon in June over the Flint Hills of Kansas: a wide blue sky, two long flat ridges far off, and in front one bright green hill after another. In the whole sky there is one small white cloud with a flat foot. Straight below it lies its shadow, a cool green patch with the cloud's own humps along the far edge and its flat foot along the near one, bent by the slopes. The grass and its flecks run on through it. Eleven cattle walk inside it: black ones and red ones with clean white faces and dark muzzles, brown ones with a white blaze, cream ones with a brown ear and muzzle, all with a tail, each apart from the next. A calf, red with a white face like its mother and with white feet, has stayed behind in the sun beside a purple prairie clover.

The story (48 frames of 200 ms, sixteen beats of three frames). Frames 0-1: the calf sniffs at the clover. Frames 2-4: it throws up its head and sneezes, and a petal comes off and drops beside the flower. Frames 5-8: it looks up; the others are ahead, and a red cow looks round. Frames 9-17: it gallops after them, round behind its flower, in four long leaps, now stretched out, now upright in the air over a small shadow, its tail up. Frame 18: it is back in the shade. Frames 17-28: the cloud stands still, and the whole herd stands still with it; two lift their heads and wait, and the calf, beside the red cow, hangs its own and gets its breath back. Frame 29: the cloud goes on and so does everybody, all but a slow black one at the back, who falls two columns behind, a little in the sun, and makes it good with longer steps. Frame 38: at the next hill there is the next clover, and the calf stops again.

The loop. Cloud, shade, ground and herd step three columns on every third frame and stand in between; the two nearer rows step one frame after the far one, so the herd does not hop as one. Up to frame 28 the view stands still and the cloud crosses it; then the view follows, and the cloud slips back. The near ground repeats after 39 columns, which is how far the herd walks in a loop, so the seam is a step like any other. Flowers are drawn only when a column of grass stands beside them, so none is ever cut.

The face has the clock and the date on the deep blue, with the cloud low above the hills, below the digits; in the art the cloud sails high over a taller far ridge.

What the pages say. The National Park Service calls the Flint Hills a stairstep landscape: the tougher limestones and flint form benches on the hillsides and cap the hilltops. The Kansas Geological Survey: Tallgrass Prairie National Preserve goes from about 1,500 feet at its highest down to 1,200 in the valley of Fox Creek, so some 90 m. The National Park Service: early summer brings rolling green hills and splashes of flowers, and cattle can graze there from May on. Kansas State University extension tells of cattle that crowd into the shade in the heat. The site Kansas Wildflowers and Grasses, on purple prairie clover: 8 to 36 inches tall, in flower from June to August, on dry prairies and hillsides all over Kansas, and eaten readily by livestock. Montana State University extension gives a middling frame 53 inches at the hip at 21 months, 1.35 m. A study in a journal of the National Library of Medicine's archive timed cows at 1.40 to 1.46 m a second with a stride of 1.55 to 1.58 m.

Sizes on the panel. A cow is 7 px long with her head and 4 px high, the calf 6 and 4 with its head down, about 3 px to the metre. The herd goes 3 px in 0.6 seconds, so about 1.7 m a second, a brisk walk. Not as in life: the shade is 34 px wide, some 11 m, where a real cloud covers whole hills; it keeps a cow's pace, which only the slowest cloud would; the near hills are 4 px high; the clover is 3 px, about a metre, so that it shows. No page says that a herd walks along with a cloud: that is the joke.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'one-cloud-herd'
FRAMES, SPEED = 48, 200
META = {"title": "The Only Cloud", "category": "nature",
        "description": "A hot June day over the Flint Hills of Kansas, and in the whole wide sky there is one small cloud. Its shadow slides over the grass, and a herd of cattle walks along inside it, up one hill and down the next. When the cloud stops, everybody stops. One calf has stopped for a flower. It sneezes, looks up, finds itself out in the sun, and gallops after the shade. "
                       "#kansas #flinthills #cows #cloud #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_mulberry': pk.make_ramp(['#180A28', '#3A1450', '#6A2A88', '#9A5CB8', '#CCA4DC', '#F6ECFA']),
    'ks_cloudhill': pk.make_ramp(['#16404A', '#2A6458', '#4E8C56', '#8CB85C', '#C6DC80', '#F4F8C8']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'ks_bigcloud': pk.make_ramp(['#44587E', '#7286A6', '#A4B2C4', '#D2D8DA', '#F2F0E6', '#FFFEF6']),
    'ks_whiteice': pk.make_ramp(['#3C4E86', '#6088B4', '#94BAD6', '#C6DCEA', '#E8EEF0', '#FFFBF0']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ks_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_junecrown', 'ks_cloudhill',)


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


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


def at_pose(table, p):
    """The entry of a table {pose: state} that holds at pose p."""
    return table[max(k for k in table if k <= p)]


# ---- the clock of the picture: sixteen beats of three frames; cloud, shade, ground and herd step together on the beat and stand for two frames
BEAT, STEP = 3, 3                     # frames to a beat, columns to a step
ROUND = 39                            # the near ground repeats after this many columns, and the herd walks exactly that far in a loop
HALT = (7, 8, 9)                      # beats: the cloud stops, and everybody with it
PAN = 9                               # after this beat the view follows, a step at first and then two a beat, so the cloud slips back one
FIRST = 26                            # the middle of the cloud on frame 0
GRASS, FAR = 'ks_shortgrass', 'ks_cloudhill'


def walked(p):
    """How far cloud, shadow and herd have gone over the ground."""
    k = p // BEAT
    return STEP * (k - sum(h <= k for h in HALT))


def view(p):
    """The first column of the ground that is in the picture."""
    k = p // BEAT
    return 0 if k <= PAN else STEP * (2 * (k - PAN) - 1)


def middle(p):
    """The column under the middle of the cloud."""
    return FIRST + walked(p) - view(p)


# ---- the ground: heights over one round, long benches with soft steps between them
HILL = ((0, .4), (5, .8), (10, 2.4), (14, 2.7), (19, 4.4), (26, 4.3), (31, 2.2), (35, .8), (39, .4))


def rise(x):
    """The height of the near hills over column x of the ground."""
    x = np.mod(np.asarray(x, float), ROUND)
    return np.interp(x, [a for a, _ in HILL], [b for _, b in HILL])


def plan(art):
    """Rows of each version: the foot of the far hills, the near crest at height 0, the cloud's foot."""
    return (34, 38, 15) if art else (39, 41, 33)


DEEP, EVEN = 24.0, .6


def depth(art, p):
    """For every pixel the line of the ground it lies on (0 at the crest, counted in rows toward us), negative above the crest."""
    d0 = plan(art)[1]
    h = rise(XX + view(p))
    return (YY - d0 + h) / (1 + EVEN * h / DEEP)


def row_at(art, x, d):
    """The row where line d of the ground lies at column x of the ground."""
    h = rise(x)
    return plan(art)[1] + d - h * (1 - EVEN * d / DEEP)


def far_hills(T, art):
    """Two long ridges far off, unlike in height and width; they are too far away to move."""
    f = plan(art)[0]
    a = f - np.interp(XX, (0, 8, 12, 34, 38, 47, 51, 63), (3.4, 3.8, 6, 6.2, 4.4, 4, 2.4, 2.2) if art else (1.4, 1.6, 2.6, 2.8, 1.8, 1.6, .8, .8))
    b = f - np.interp(XX, (0, 14, 20, 40, 44, 63), (-3, -2.6, -1, 1, 2.6, 3.2) if art else (-2, -2, -1, 0, 1, 1.4))
    T.put(YY >= np.round(a), FAR, 4.4)
    T.put(YY >= np.round(b), FAR, 5.0)


#      the shade has the shape of the cloud: its humps along its far edge (the line where it begins, for each of its 34 columns) and a flat near edge
HUMPS = (8, 5, 3.4, 2.8, 2.8, 3.8, 3, 1.8, 1, .5, .5, .5, 1, 2, 3.4, 3.4, 2.2, 1.4, 1, 1, 1.4, 2.2, 3.8, 4, 3, 2.4, 2, 2, 2.2, 3, 4, 5.5, 7.5, 10)
BASE = (17, 19, 20.4) + (21.4,) * 28 + (20.4, 19, 17)


def shade(art, p):
    """How much of the sun the cloud takes away: 1 inside, half on the one pixel round it. It lies on the ground, so it goes up and down with it."""
    d, u = depth(art, p), XX - middle(p) + 17
    c = np.clip(u, 0, 33)
    out = np.maximum(np.maximum(np.interp(c, range(34), HUMPS) - d, d - np.interp(c, range(34), BASE)), np.abs(u - c))
    return np.where(out <= 0, 1, np.where(out <= 1, .5, 0)) * (d >= 0)


def near_hills(T, art, p):
    d = depth(art, p)
    x = XX + view(p)
    lean = rise(x + 5) - rise(x - 5)
    s = np.round((6.1 - .045 * d + .16 * np.clip(lean, -5, 5)) * 2) / 2
    dark = shade(art, p)
    tuft = (_hash(np.mod(x, ROUND), np.round(d), 5) > .955) & (d > 1.5)
    T.put(d >= 0, GRASS, s + (SHADED - s) * dark - .5 * tuft)


SHADED = 3.4


#      its height at each of its 32 columns
CLOUD = {True: (2, 3, 4, 4, 4, 3, 5, 6, 7, 8, 8, 8, 8, 7, 6, 6, 7, 7, 7, 6, 5, 4, 4, 5, 5, 5, 4, 3, 3, 3, 2, 1),
         False: (2, 3, 3, 3, 2, 4, 5, 5, 6, 6, 6, 6, 5, 5, 4, 5, 5, 5, 5, 4, 3, 3, 4, 4, 4, 3, 3, 2, 3, 3, 2, 1)}


def cloud(T, art, p):
    """One small cloud with a flat foot, lit from the upper left; the sides of its heaps that look right are a step greyer."""
    f, x0, top = plan(art)[2], middle(p) - 16, CLOUD[art]
    for i, h in enumerate(top):
        falls = h < max(top[max(0, i - 2):i + 1])
        for j in range(h):
            s = 6.6 if j == 0 else 7.8 if j == 1 else 8.6 if falls or j < h * .4 else 9.6
            if j or 1 < i < 30:
                T.dot(x0 + i, f - j, 'ks_bigcloud', s)


# ---- the herd
#      B back in the light, b flank, n neck, e ear, f and g the face from the brow to the front, m muzzle; `legs` and `tail` lay on the rest
WALK = ['BBBB.e.', 'bbbbnfg', '......m', '.......']
LOOK = ['...nnfg', 'BBBnnfm', 'bbbbn..', '.......']
BACK = ['...gfe.', 'BBBmnn.', 'bbbbn..', '.......']
WHITE, COOL = ('ks_cloth_white', 7), ('ks_whiteice', 8)
COATS = {'black': {'B': ('ks_steel', 3.6), 'b': ('ks_hair', .8), 'n': ('ks_hair', .8), 'e': ('ks_hair', .8), 'f': COOL, 'g': COOL, 'm': ('ks_steel', 2), 'l': ('ks_hair', .6), 'L': ('ks_steel', 2), 't': ('ks_steel', 2.8)},
         'brown': {'B': ('ks_dog', 5), 'b': ('ks_dog', 3.4), 'n': ('ks_dog', 3.4), 'f': ('ks_dog', 3), 'g': WHITE, 'm': ('ks_dog', 8), 'l': ('ks_dog', 2.2), 'L': ('ks_dog', 3.8), 't': ('ks_dog', 4.8)},
         'red': {'B': ('ks_ginger', 3.6), 'b': ('ks_ginger', 2.4), 'n': ('ks_ginger', 2.4), 'e': ('ks_ginger', 2.4), 'f': COOL, 'g': COOL, 'm': ('ks_ginger', .8), 'l': ('ks_ginger', 1.4), 'L': ('ks_ginger', 2.8), 't': ('ks_ginger', 3)},
         'cream': {'B': ('ks_straw', 9), 'b': ('ks_straw', 7.8), 'n': ('ks_straw', 7), 'e': ('ks_dog', 4.4), 'f': ('ks_straw', 7.8), 'g': ('ks_straw', 7.8), 'm': ('ks_dog', 3.4), 'l': ('ks_dog', 4.4), 'L': ('ks_dog', 5.8), 't': ('ks_dog', 3.4)}}
#      line of the ground, column from the middle of the cloud to the cow's first column, coat, and which foot she starts with
HERD = ((6.5, -17, 'brown', 1), (5, -8, 'black', 0), (6.5, 1, 'red', 1), (6, 10, 'cream', 0),
        (12.5, -17, 'black', 0), (11, -8, 'cream', 1), (12.5, 2, 'brown', 0), (12.5, 11, 'black', 1),
        (16.5, -7, 'red', 0), (17.5, 2, 'black', 1), (17.5, 11, 'cream', 0))
SLOW = 4                              # the slow one, at the back of the middle line
DAWDLE = {0: 0, 10: 2, 12: 1, 13: 0}
HEADS = {8: {0: WALK, 2: BACK, 5: WALK}, 7: {0: WALK, 8: LOOK, 10: WALK}, 1: {0: WALK, 8: LOOK, 10: WALK}}


def legs(T, k, x, y, apart):
    """A pair under the rump and a pair under the shoulder, each leg one pixel wide and two high. In every other step one leg of each pair is a column out."""
    for c, out in ((x, -1), (x + 3, 1)):
        for j in (0, 1):
            T.dot(c, y - j, *k['l'])
            if apart:
                T.dot(c + out, y - j, *k['L'])


def cow(T, art, p, i):
    d, dx, coat, foot = HERD[i]
    p = (p - (i > 3)) % FRAMES            # the two nearer rows step one frame after the far one, so the herd does not hop as one
    k, beat = COATS[coat], p // BEAT
    x = middle(p) + dx - (at_pose(DAWDLE, beat) if i == SLOW else 0)
    y = int(np.round(row_at(art, x + view(p) + 2, d)))
    pose = at_pose(HEADS.get(i, {0: WALK}), beat)
    T.sprite(pose, x, y if pose is WALK else y - 1, k)
    apart = (walked(p) // STEP + foot) % 2
    for j in (1,) if apart else (0, 1):   # the tail hangs in the column behind her, as far as the hind leg leaves it free
        T.dot(x - 1, y - 2 + j, *k['t'])
    legs(T, k, x, y, apart)


# ---- the calf and its flower
#      the child of the red cow: her coat, a white face (w) and white feet (s); as deep as she is and a third shorter
LINE, PLACE = 20, -15                 # its line of the ground and its place under the cloud
CALF = {**COATS['red'], 'w': COOL, 's': ('ks_whiteice', 7)}
SNIFF = ['BBBBe.', 'bbbbw.', '....wm', '......']
UP = ['...e..', 'BBBBww', 'bbbb.m', '......', '......']
ATISH = ['...ewm', 'BBBBw.', 'bbbb..', '......', '......']
TIRED = ['BBBBe.', 'bbbbww', '.....m', '......']
#      the gallop: stretched with the legs a column out to each side, and upright in the air over a small shadow; a short tail up (t)
STRETCH = ['t...e..', '.BBBBww', '.bbbb.m', 'l....l.', 's....s.']
HOP = ['t...e..', '.BBBBww', '.bbbb.m', '.l..l..', '.s..s..']
STANDS, RUNS, HOME = 13, 10, 19       # the beat it stops at the flower, the frames it gallops off and is back; a leap takes two frames
FLOWER = ['.oO', 'OoO', '.g.']
PETALS = {'o': ('ks_mulberry', 6.2), 'O': ('ks_mulberry', 4.6), 'g': ('ks_junecrown', 3)}
DIM = {'o': ('ks_mulberry', 5), 'O': ('ks_mulberry', 3.6), 'g': ('ks_junecrown', 2)}
AWAY = (3, 2, 1, 0)                   # lines it swings out behind its flower, leap by leap


def spot(p):
    """The calf's first column on the ground: where it stands, where it is while it runs, and its place under the cloud."""
    flower = FIRST + PLACE - STEP * (FRAMES // BEAT - STANDS)
    if p // BEAT >= STANDS:
        return flower + ROUND
    if p < RUNS:
        return flower
    home = FIRST + walked(max(p, HOME)) + PLACE
    return home if p >= HOME else flower + (home - flower) * (min(3, (p - RUNS) // 2) + 1) // 5


def calf(T, art, p):
    if HOME < p < STANDS * BEAT:
        p -= 1                            # back in the herd it steps with the nearer rows
    x, beat, leap = spot(p) - view(p), p // BEAT, min(3, (p - RUNS) // 2)
    runs = RUNS <= p < HOME
    y = int(np.round(row_at(art, x + 2 + view(p), LINE - (AWAY[leap] if runs else 0))))
    if runs:
        if leap % 2:
            for i in (0, 1, 2):
                if 0 <= x + i < N:
                    T.step[y, x + i] -= 2   # the ramp of the grass goes on, darker
        T.sprite(HOP if leap % 2 else STRETCH, x - 1, y - leap % 2, CALF)
        return
    pose = SNIFF if beat >= STANDS or beat == 0 else ATISH if beat == 1 else TIRED if beat in HALT[:2] else UP
    T.sprite(pose, x, y, CALF)
    legs(T, CALF, x, y, HOME <= p and beat < STANDS and walked(p) // STEP % 2)
    for i in (0, 3):
        T.dot(x + i, y, *CALF['s'])


def flower(T, art, p):
    """One flower to a hill, a line nearer to us than the calf. It comes in and goes out whole."""
    for n in (0, 1, 2):
        x = spot(0) + 7 + n * ROUND - view(p)
        if 1 <= x <= N - 4:                   # with a column of grass beside it, or not at all
            y = int(np.round(row_at(art, x + 1 + view(p), LINE + 1)))
            k = DIM if shade(art, p)[y, x + 1] == 1 else PETALS
            T.sprite(FLOWER, x, y, k)
            if n == 0 and p // BEAT in (1, 2):            # the petal it sneezes off drops beside the flower
                T.dot(x + p // BEAT + 2, y - 3 if p // BEAT == 1 else y - 1, *k['o'])


def ground(T, art, p):
    T.put(YY < 50, 'ks_bigsky', whole(np.interp(YY, (0, 12, 25, 31, 37) if not art else (0, 10, 20, 28, 34), (0, .1, .3, 2, 3.6) if not art else (.6, 1.0, 1.9, 3.2, 5)), 4))
    far_hills(T, art)
    near_hills(T, art, p)


def scene(p, art):
    T = Tones()
    ground(T, art, p)
    cloud(T, art, p)
    for i in range(len(HERD)):
        cow(T, art, p, i)
    calf(T, art, p)
    flower(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    """The loop begins one frame into a beat, when the nearer rows have stepped as well."""
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene((p + 1) % FRAMES, art), 0, 255).round() for p in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'one cloud')


if __name__ == '__main__':
    skies = {'the wide blue': [(y, pk.shade('ks_bigsky', s)) for y, s in ((0, 0), (24, .3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
