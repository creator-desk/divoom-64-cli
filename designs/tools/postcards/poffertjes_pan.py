"""poffertjes-pan: a cook turns six of a row of tiny Dutch pancakes with one fork, flicks them onto a plate, and the last one hops far too high; butter, a flurry of powdered sugar, and the plate is pushed across to us; for 26 April 2029, on a 64x64 LED panel.

The picture. A pancake stall under a warm lamp: a red wall, a short lace curtain, a steel stove top beside a wooden counter. In front stands a big round black iron pan, seen a little from above, with small golden cushions in five rows. Behind it the cook, in a blue shirt and a navy apron with a yellow band in the hair, smiles down at the pan. One hand holds the fork, the other brings the plate, the butter and the sugar. Both arms grow out of the shirt at the shoulder and keep the elbow in the picture: the one with the fork out to the side above the pan, the other low beside the body. A batter bottle stands behind the pan.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). In the middle row six lie pale side up; the first at the left is left alone. The fork runs along them from the right to the left and turns one at every pose: pale, on its edge, golden. Meanwhile the full plate is pushed towards us and an empty blue one comes in. The fork runs back, and at every flick one pancake leaps onto the plate. The sixth is flicked as hard as all the others and goes up as high as the cook's eyebrows, turns twice, and the cook's eyes go with it. It lands on top. The hand lays the fork on the rim, takes the bottle, fills the six dimples, puts the bottle back and takes the fork again, one beat for each. A flat pat of butter goes on the heap, softens and slides down one side; the shaker comes over, and sugar falls like snow.

How the loop closes. By what the cook does. Six leave the pan, so six empty dimples are filled again from the batter bottle, one by one; they set and get their bubbles while the sugar falls, and then the fork comes back to them. The plate with the six goes over the counter to the one who looks at the picture, and the next plate is empty. The other rows are left alone in this round.

The face. The cook stands nearer, so the head is above the frame: the clock and the date stand on the plain navy apron with the light text pair, and nothing changes at columns 10-54 above row 28. Pan, plate and all that happens on them are the same as on the art version, at the same size. The sixth pancake flies at columns 55-63, beside the clock.

Facts, each from a page that was read. Wikipedia in Dutch on the poffertje: a batter of half wheat and half buckwheat meal with milk, yeast and a pinch of salt; thicker than a pancake because it rises; turned with a fork while the batter has not quite set; at home a round cast iron plate with grips or a handle, in stalls large copper plates; served by 10 to 12 with a lump of butter and powdered sugar. Weekend Bakery: the batter is squeezed from a plastic bottle into each hole, and the pancakes are flipped with a fork. The shop of the ANWB, on a cast iron pan: about 24 cm across, 30 dimples of about 4 cm. The shop Bak Totaal, on a fork for them: 27 cm, two prongs. Kidsproof, on a stall in Laren: open from March to September, with lace curtains, and children watch the quick turning of the fork for hours.

Sizes, at about 1.25 px to the centimetre by the pancakes: one is 5 px across, 4 cm. The pan is 47 px, 38 cm, between the pan for a kitchen and the plates of a stall, with 28 pancakes and one dimple empty, near the 30 of the real pan. The cook's face is 16 px, 13 cm. The fork shows 9 px, 7 cm, below the hand, and would be 34 px long.

Where it departs from them. The pan is iron, as in the kitchen, and not the copper of a stall. A turn takes a fifth of a second and the baking three seconds. Six to the plate, where a portion has 10 to 12, because a heap of more is a mush at this size, and because the arm that works at the far left would leave the picture. On the art version an arm comes towards us where the hand is near the body, and its bones are then seen up to a quarter shorter; on the face, where the cook stands nearer, the shoulders lie beyond the frame.

New here: `cake` with the drawings `CAKE` (pale, on its edge, golden), `dimple`, `butter` in five stages, `fork` and `bottle` that lean from the hand to where they work, `laid` and `standing` for the one that waits, `snow`, `steam`, `plate`, `face` with four looks.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'poffertjes-pan'
FRAMES, SPEED = 48, 200
META = {"title": "Little Pancakes", "category": "creative",
        "description": "A Dutch pancake stall in spring: a round black iron pan full of tiny pancakes, a warm lamp, one fork. The cook runs along the row like a drummer and six of them turn over. Then six of them jump. The last one has always wanted to fly. Butter, a flurry of powdered sugar, and this plate is for you. "
                       "#poffertjes #pancakes #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'nl_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'nl_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'nl_batter': pk.make_ramp(['#4A2414', '#90541E', '#CC8C32', '#F0BE64', '#FCE2A4', '#FFF8E0']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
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


# ---- the plan, the same for both versions
PAN = (23.5, 47.4, 23.5, 13.7)                                                # the pan: middle and half widths
ROWS = [(37, 5), (42, 6), (47, 7), (52, 6), (57, 5)]                          # top-middle row of the dimples and how many
WORK = 2                                                                      # the row the story is about
MANY = ROWS[WORK][1] - 1                                                      # how many of them: the first at the left stays where it is
PLATE = (54, 57)
MID = 33.5                                                                    # the middle of the cook on the art version


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def spot(r, i):
    """The middle column and row of dimple i of row r."""
    y, n = ROWS[r]
    return 23 + 6 * i - 3 * (n - 1), y


def along(a, b, r0, r1=None):
    """The pixels within r0 (at a) to r1 (at b) of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r0 + ((r0 if r1 is None else r1) - r0) * t


def oval(x, y, a, b):
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


# ---- what stands still
HEAD = ['......hhhhhhhh......',
        '....hhhhhhhhhhhh....',
        '...hhhHHhhhhHHhhh...',
        '..hhhhhhhhhhhhhhhh..',
        '..tttttttttttttttt..',
        '.httTTTTTTTTTTTTtth.',
        '.hhsssSSSSSSSSssshh.',
        '.hhssSSSSSSSSSSsshh.',
        '.hsssSSSSSSSSSSsssh.',
        'hhsssSSSSSSSSSSssshh',
        'hhssssssSSSSsssssshh',
        'hhssssssSSSSsssssshh',
        '.hsssssSSnnSSsssssh.',
        '.dssSSsSnnnnSsSSssd.',
        '..ssSSSsddddsSSSss..',
        '..sssSSSSSSSSSSsss..',
        '...ssmSSSSSSSSmss...',
        '...sssmmmmmmmmsss...',
        '....ssssSSSSssss....',
        '.....ssssssssss.....',
        '......dssssssd......']


def back(T, art):
    """The cook behind the pan: on the face so near that only the apron shows, plain behind the clock."""
    if art:
        glow = np.clip(1 - np.hypot(XX - 8, (YY - 9) * 1.1) / 26, 0, 1)
        T.put(YY >= 0, 'nl_tulipred', whole(1.4 + 1.6 * glow, 2))
        for x in range(-3, 64, 7):                                            # a short plain lace curtain along the stall's front
            T.put(oval(x + 3.5, 1, 3.6, 3.6), 'nl_hullwhite', 4.4)
            T.put(oval(x + 3.5, 0, 3.6, 3.4), 'nl_hullwhite', 5.4)
        T.put((YY == 1) & np.isin(XX % 7, (0, 3)), 'nl_hullwhite', 4.8)
        T.put(box(8, 0, 8, 6), 'nl_blackiron', 1.0)                           # the lamp
        T.sprite(['...ttt...', '..tttTt..', '.tttttTt.', 'ttttttTTt', '.LLLLLL..', '...LLL...'], 4, 11, dict(t=('nl_brass', 3.0), T=('nl_brass', 5.4), L=('nl_brass', 9.4)))
        off = np.abs(XX - MID)
        body = (YY >= 22 + np.maximum(0, off - 8) ** 2 / 34) & (off <= np.where(XX < MID, np.clip(46.5 - YY, 17, 20.5), np.where(YY < 31, 20.5, 17)))
        T.put(body, *SHIRT)
        T.put(body & (off < 12) & (YY >= 26), 'nl_nightblue', 2.8)
        T.put(body & (np.abs(off - 10) < 1.6) & (YY < 26), 'nl_nightblue', 2.8)
        T.put(box(30, 20, 37, 23), SKIN[0], 4.0)
    else:
        T.put(YY >= 0, 'nl_denim', whole(3.4 - .5 * (np.abs(XX - 31.5) < 27), 2))
        T.put(np.abs(XX - 31.5) < 24, 'nl_nightblue', 2.8)
    T.put(YY >= 45, 'nl_varnish', whole(3.0 + .5 * (vn(XX / 9, YY * 1.2, 1.0, 4) - .5) * 2, 2))
    T.put(YY == 45, 'nl_varnish', 4.6)
    T.put((YY >= 45) & (XX < 47), 'nl_gatesteel', 2.4)                        # the stove's steel top
    T.put((YY == 45) & (XX < 47), 'nl_gatesteel', 4.0)
    T.put((YY > 45) & (XX == 47), 'nl_varnish', 1.4)


def face(T, look):
    """The cook's face; look: where the eyes go: 'left', 'mid', 'right' on the pan, 'up' after the one that flies."""
    I = dict(h=('nl_hair', .6), H=('nl_hair', 2.4), t=('nl_amber', 5.0), T=('nl_amber', 6.4), s=SKIN, S=(SKIN[0], 6.0), d=(SKIN[0], 4.2), k=('nl_hair', 1.0), l=(SKIN[0], 4.2), e=('nl_hair', 0),
             w=('nl_hullwhite', 5.0), n=(SKIN[0], 6.8), m=(SKIN[0], 3.6))
    T.sprite(HEAD, 24, 20, I)
    up = look == 'up'
    for x, flip in ((27, False), (37, True)):
        brow = ['.kkk', 'k...'] if not flip else ['kkk.', '...k']
        T.sprite(brow[:1] if up else brow, x, 7 if up else 8, I)
        eye = {'left': ['llll', '.ews', 's..s'], 'mid': ['llll', '.ee.'], 'right': ['llll', 'swe.', 's..s'], 'up': ['.ll.', 'wwee', 'wwee']}[look]
        T.sprite(eye, x, 11, I)
    if up:                                                                    # the smile opens
        T.sprite(['mmmmmm', '.mmmm.'], 31, 18, dict(m=(SKIN[0], 2.8)))


def pan(T):
    """The iron pan, seen a little from above: its dark side, the lit rim, the inside under the lamp."""
    x, y, a, b = PAN
    T.put(oval(x + .5, y + 2.2, a + .4, b + .2), 'nl_blackiron', .4)            # the side of the pan, in shade
    T.put(oval(x, y, a, b), 'nl_blackiron', 5.6)
    T.put(oval(x, y + .8, a - 1.0, b - .9), 'nl_blackiron', 3.4)
    lit = np.clip(1 - np.hypot((XX - x + 7) / 26, (YY - y + 5) / 16), 0, 1)
    T.lift(oval(x, y + .8, a - 1.0, b - .9), whole(.8 * lit, 2))


# ---- one small pancake, five pixels wide. Letters: g the baked side, G where the lamp falls on it, b its brown foot, p the raw side, P its light, o a bubble
CAKE = {'gold': ['.gGg.', 'gGGgg', 'ggggb', '.bbb.'],
        'puddle': ['.ppp.', 'pPPpp', 'ppppq', '.qqq.'],
        'set': ['.ppp.', 'poPpp', 'ppPoq', '.qqq.'],
        'edge': ['..gg.', '.gGGp', '.gGgp', 'ggggp', '.bbp.'],
        'on edge': ['.gG.', '.gGp', '.ggp', '.ggp', '.bb.'],
        'under': ['.ggg.', 'ggggg', 'gGGgb', '.bbb.']}
TONE = [5.0, 5.6, 4.6, 5.2, 4.4, 5.4, 4.8, 5.8]


def ink(tone):
    return dict(g=('nl_batter', tone), G=('nl_batter', tone + 1.6), b=('nl_batter', tone - 2.0), p=('nl_batter', 8.4), P=('nl_batter', 9.2), q=('nl_batter', 7.0), o=('nl_batter', 6.4))


def cake(T, how, x, y, tone=5.0, flip=False):
    return T.sprite(CAKE[how], x - 2, y + 2, ink(tone), flip)


def dimple(T, x, y):
    """An empty dimple: dark, with a soft shine in its foot."""
    T.sprite(['.kkk.', 'kkkkk', 'kkkkk', '.sss.'], x - 2, y + 2, dict(k=('nl_blackiron', 1.4), s=('nl_blackiron', 3.4)))


# ---- the cook's arms: two bones each, always of one length. On the art version the elbow stays in the picture, clear of the row
# that bakes: where the hand is too near for that, a bone comes towards us and is seen shorter, by a quarter at the most
UPPER, FORE = {True: 17.0, False: 32.0}, {True: 16.0, False: 35.0}
SHOULDER = {True: ((20, 26), (49.5, 28)), False: ((-8, 3), (71, -4))}     # on the face the cook stands nearer: the shoulders lie beyond the frame
ARMS = {}
EX, EY = np.meshgrid(np.arange(5, 40, .25), np.arange(28, 42, .25))


def elbow(a, b, side, art):
    """The elbow between shoulder a and wrist b, and the lengths at which the two bones are seen; the build stops when the wrist is out of reach."""
    UP = UPPER[art]
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = float(np.hypot(dx, dy))
    if art and a[0] < 32:                                                     # out to the cook's side, above the pan: of all places where both bones keep their length to a quarter, the one nearest to row 35.5
        u, f = np.hypot(EX - a[0], EY - a[1]) / UP, np.hypot(b[0] - EX, b[1] - EY) / FORE[art]
        fits = (np.minimum(u, f) >= .75) & (np.maximum(u, f) <= 1) & (dx * (EY - a[1]) - dy * (EX - a[0]) > 0)
        i = np.where(fits, np.abs(EY - 35.5) + 1.5 * (2 - u - f), 99).argmin()
        assert fits.flat[i], ('out of reach', a, b)
        return (EX.flat[i], EY.flat[i]), UP * u.flat[i], FORE[art] * f.flat[i]
    for short, least in ([(k, w) for w in (48, 45) for k in np.arange(1, .745, -.01)] if art else ((1, 0),)):
        FO = FORE[art] * short
        if abs(UP - FO) < far < UP + FO - .3:
            u = (far ** 2 + UP ** 2 - FO ** 2) / (2 * far)
            h = side * np.sqrt(max(UP ** 2 - u ** 2, 0))
            e = a[0] + (dx * u - dy * h) / far, a[1] + (dy * u + dx * h) / far
            if not art or (e[1] > a[1] + 9 and e[0] > least):
                return e, UP, FO
    raise AssertionError(('out of reach', a, b, round(far, 1)))


SKIN = ('nl_skindeep', 5.4)
BARE = 4.4                                                                    # the forearm: near enough to iron and apron in lightness that a moving arm never flashes
SHIRT = ('nl_denim', 4.0)


def arm(T, who, a, c, side, art):
    """Sleeve over the elbow, a rolled cuff, a bare forearm down to the wrist at c."""
    e, up, seen = elbow(a, c, side, art)
    ARMS.setdefault(who, set()).add((round(float(up), 1), round(float(seen), 1)))
    at = lambda t: (e[0] + (c[0] - e[0]) * t, e[1] + (c[1] - e[1]) * t)
    fore = along(at(.2), c, 3.2, 2.4)
    T.put(shifted(fore, 0, 1), SKIN[0], 1.6)
    T.put(fore, SKIN[0], BARE)
    T.put(fore & ~shifted(fore, 0, 1), SKIN[0], BARE + 1.0)
    if art:                                                                   # out of the shirt in its own tone: no seam and no cap at the shoulder, a dark edge only on the under side
        upper, lower = along(a, e, 4.4, 4.0), along(e, at(.36 - .16 * (a[0] < 32)), 4.0, 3.5)
        inner = -1 if a[0] > 32 else 1
        under = inner * ((XX + .5 - a[0]) * (e[1] - a[1]) - (YY + .5 - a[1]) * (e[0] - a[0])) > 0
        free = np.hypot(XX + .5 - a[0], YY + .5 - a[1]) > 6.5
        T.put((shifted(upper, 0, 1) | shifted(upper, inner, 0)) & free & under & ~upper, SHIRT[0], 1.6)
        T.put(upper, *SHIRT)
        fold = shifted(lower, 0, -1) & upper & (np.hypot(XX + .5 - e[0], YY + .5 - e[1]) > 4.6) & (c[1] < e[1] + 2)
        T.put((shifted(lower, 0, 1) | fold) & ~lower, SHIRT[0], 1.6)
        T.put(lower, *SHIRT)
    else:
        sleeve = along(a, e, 4.6, 4.2) | along(e, at(.3), 4.2, 3.8)
        T.put(shifted(sleeve, 0, 1) | shifted(sleeve, 1, 0) | shifted(sleeve, -1, 0), SHIRT[0], 1.6)
        T.put(sleeve, *SHIRT)
        T.put(sleeve & ~shifted(sleeve, 0, 1), SHIRT[0], SHIRT[1] + 1.4)
    roll = along(at(.3 - .16 * (art and a[0] < 32)), at(.38 - .16 * (art and a[0] < 32)), 3.6 if art else 4.2)
    T.put(roll, SHIRT[0], SHIRT[1] + .5)
    T.put(roll & ~shifted(roll, 1 if c[0] < e[0] else -1, 0), SHIRT[0], SHIRT[1] + 1.8)
    return e


# ---- hands. Letters: s skin, S its lit part, d a dark parting, t thumb, n nail
FORKHAND = ['...sSSSs...',
            '.sSSSSSSs..',
            'ssSSSSSSSs.',
            'ssSSdSSdStt',
            'sssSdSSdtTT',
            '.ssSdSSdTTn',
            '..sfdSfdTn.',
            '...f.ff.t..']
OTHER = ['....sSSs..',
         '.tTTSSSSs.',
         'fSSSdSSSss',
         'dddsSSSSss',
         'fSSSdSSSss',
         '.dddsSSss.',
         '.fSSdSss..',
         '..ddds....']


def flesh(add=0.0):
    s = 4.4 + add
    return dict(s=(SKIN[0], s), S=(SKIN[0], s + .8), d=(SKIN[0], s - 2.4), t=(SKIN[0], s + .9), T=(SKIN[0], s + 1.7), f=(SKIN[0], s), n=(SKIN[0], s + 2.6))


def fork(T, tip, end):
    """The fork from its two tines at `tip` up to `end`, as far as the hand shows it."""
    (x, y), (u, v) = tip, end
    T.sprite(['www', 'w.w', 'w.w', 'w.w'], x - 1, y, dict(w=('nl_hullwhite', 8.4)))
    n = max(abs(u - x), y - v - 3)                                            # as many dots as the longer way has, so that a leaning handle has no gap
    for k in range(1, n + 1):
        T.dot(np.floor(x + (u - x) * k / n + .5), np.floor(y - 3 - (y - v - 3) * k / n + .5), 'nl_hullwhite', 6.6)


def laid(T):
    """The fork on the rim of the pan, its handle towards the plate."""
    T.sprite(['wwww......', '...wmmmmmm', 'wwww......'], 41, 43, dict(w=('nl_hullwhite', 8.4), m=('nl_hullwhite', 6.6)))


def bottle(T, spout, end, pours):
    """The batter bottle, leaning from its spout to `end` in the hand."""
    (x, y), (u, v) = spout, end
    at = lambda t: (x + .5 + (u - x) * t, y + .5 + (v - y) * t)
    if pours:
        T.put(along((x + .5, y + 2.5), at(0), .6), 'nl_batter', 8.6)
    T.put(along(at(0), at(.4), .6, 1.6), 'nl_cloth_teal', 3.6)
    body = along(at(.42), at(1), 2.5)
    T.put(body, 'nl_cloth_teal', 5.0)
    T.put(body & ~shifted(body, 1, 0), 'nl_cloth_teal', 6.6)
    T.put(body & ~shifted(body, -1, 0), 'nl_cloth_teal', 3.6)


REST = (43, 38)                                                               # where the bottle stands, on the stove behind the pan


def standing(T):
    T.sprite(['..d..', '..d..', '.Lmd.'] + ['Lmmmd'] * 7, REST[0] - 2, REST[1] + 2, dict(L=('nl_cloth_teal', 6.6), m=('nl_cloth_teal', 5.0), d=('nl_cloth_teal', 3.6)))


def hand_over(x, art):
    """The column of the hand's grip when it works at column x: it leans in from the middle, so that the arm never leaves the picture."""
    return 23.4 + (x - 11) / 3 if art else 21.5 + (x - 11) * 17 / 30


def fork_arm(T, art, tip, grip, tool):
    """The arm at the left: a tool from its tip to the grip in the hand."""
    hx, hy = int(round(grip[0])) - 7, grip[1] - 5                              # the hand's top left pixel
    arm(T, 'fork arm', SHOULDER[art][0], (hx + 1.6, hy + 4.0), 1, art)
    if tool == 'fork':
        fork(T, tip, (hx + 7, hy + 5))
    elif tool:
        bottle(T, tip, (hx + 6.5, hy + 5.5), tool == 'pours')
    T.sprite(FORKHAND, hx, hy + 7, flesh())


SHAKER = ['..lmmmm..', '.lLmmmmd.', '.lLmmmmd.', '.lLmmmmd.', '.lLmmmmd.', '.lLmmmmd.', '.lLmmmmd.', 'llllllllm', 'ooooooooo', '.lmlmlmd.', '..o.o.o..']


def other_arm(T, art, c, tool):
    """The arm at the right. c: on the face the hand's top left pixel, or None: beyond the frame; on the art version the wrist."""
    a = SHOULDER[art][1]
    steel = dict(L=('nl_gatesteel', 7.0), l=('nl_gatesteel', 6.4), m=('nl_gatesteel', 5.4), d=('nl_gatesteel', 4.0), o=('nl_gatesteel', 3.0))
    if c is None:
        arm(T, 'other arm', a, (71, 40), -1, art)
        return
    x, y = c
    arm(T, 'other arm', a, c if art else (x + 9.0, y + 4.0), 1 if art else -1, art)
    if tool == 'butter':
        butter(T, 0, 1, -4)
    if art and tool == 'shaker':
        T.sprite(SHAKER, x, y + 4, steel)
        T.sprite(OTHER, x - 5, y + 2, flesh(.5), True)
    elif art:
        T.sprite(FORKHAND, x - 6, y + 6, flesh(.5), True)
    else:
        if tool == 'shaker':
            T.sprite(SHAKER, x - 4, y + 9, steel)
        T.sprite(OTHER, x, y + 7, flesh())


HEAP = [(49, 56), (60, 57), (57, 56), (53, 57), (51, 54), (56, 54)]           # four below, two on them
# the pat of butter, by stage: first column, first row, drawing. It lies flat, softens, sinks and slides down at the right
BUTTER = [(53, 52, ['yYYyy', 'zzzzz']),
          (53, 52, ['yYYy..', 'yyyyyz']),
          (54, 52, ['.yy...', 'yYYyyz', '..zyz.']),
          (55, 53, ['yYyyy.', '.yyyyz', '...yyz']),
          (55, 53, ['yYyy...', '.yyyyz.', '...yyyz', '....yz.', '....z..'])]


def butter(T, stage, dx=0, dy=0):
    x, y, rows = BUTTER[stage]
    T.sprite(rows, x + dx, y + dy + len(rows) - 1, dict(y=('nl_amber', 6.8), Y=('nl_amber', 9.0), z=('nl_amber', 5.2)))


def plate(T, n, melt=None, white=0.0, dx=0, dy=0):
    """The plate with n small pancakes on it, butter in a stage of melting and a share of their tops under sugar."""
    B = Tones()
    x, y = PLATE
    B.put(oval(x + .5, y + 2.0, 9.6, 4.8), 'nl_varnish', 1.0)
    B.put(oval(x + .5, y + 1.0, 9.6, 4.8), 'nl_nightblue', 3.0)
    B.put(oval(x + .5, y + .2, 9.6, 4.6), 'nl_nightblue', 6.0)
    B.put(oval(x + .5, y + .2, 7.0, 3.2), 'nl_nightblue', 4.8)
    if n > 4:
        B.put(box(50, 55, 58, 57), 'nl_batter', 3.2)                          # no plate shines through the heap
    top = np.zeros((N, N), bool)
    for i, (u, v) in enumerate(HEAP[:n]):
        on = B.sprite(CAKE['gold'], u - 2, v + 2, {**ink(TONE[i]), 'b': ('nl_batter', TONE[i] - .9)}, i % 2)
        top = top & ~on | on & (YY <= v)
    B.put(top & (_hash(XX, YY, 11) < white), 'nl_hullwhite', whole(np.where(shifted(top, 0, 1), 7.4, 8.4), 2))
    if melt is not None:
        butter(B, melt)
    C = Tones()                                                               # moved whole, cut off at the frame
    for i, name in enumerate(B.names):
        k = shifted((B.name == i) & (B.step >= 0), dx, dy)
        if k.any():
            C.put(k, name, np.roll(B.step, (dy, dx), (0, 1)))
    on = C.step >= 0
    for i, name in enumerate(C.names):
        k = on & (C.name == i)
        T.put(k, name, np.where(k, C.step, 0))


# ---- the tale, by the pose t of its own count: 0 the first pancake is turned. The six are counted from the left
TURN = {5 - i: i for i in range(MANY)}                                        # t: which one the fork turns, from the right to the left
LEAP = {8 + i: i for i in range(MANY)}                                        # t: which one it flicks, from the left to the right
POUR = {22 - i: i for i in range(MANY)}                                       # t: which dimple is filled, from the right to the left
# the other poses of the fork hand: tool in the hand, its tip, the grip
HAND = {6: ('fork', (13, 46), (23, 35)), 7: ('fork', (13, 47), (23, 36)), 14: ('fork', (38, 44), (34, 35)), 15: ('', None, (45, 38)), 16: ('', None, (45, 36)),
        23: ('bottle', (34, 40), (34, 34)), 24: ('', None, (45, 36)), 25: ('', None, (45, 38)), 26: ('fork', (38, 43), (34, 34)),
        **{t: ('fork', (38, 43 + t % 2), (34, 35 + t % 2)) for t in range(27, 32)}}
HIGH = {True: [(46, 37), (49, 25), (51, 14), (52, 8), (53, 11), (54, 22), (55, 39)], False: [(46, 40), (55, 31), (59, 20), (59, 12), (59, 15), (59, 26), (56, 39)]}
SPIN = ['edge', 'under', 'on edge', 'gold', 'edge', 'under', 'on edge']
OTHERS = {0: 'shake', 3: None, 4: 'rim', 5: 'push', 6: 'push on', 7: None, 8: 'fetch', 9: 'bring', 10: 'set', 11: None, 21: 'butter', 22: 'let go', 23: None, 26: 'shake'}
AT = {True: {None: (57, 55), 'shake': (56, 37), 'rim': (58, 50), 'push': (58, 51), 'push on': (58, 55), 'fetch': (66, 53), 'bring': (64, 50), 'set': (58, 50), 'butter': (58, 41), 'let go': (58, 39)},
      False: {None: None, 'fetch': None, 'shake': (55, 29), 'rim': (58, 47), 'push': (58, 49), 'push on': (58, 51), 'bring': (61, 50), 'set': (58, 48), 'butter': (54, 40), 'let go': (54, 37)}}
START = 4                                                                    # the pose of the tale at which frame 0 stands


def working(t, i):
    """What lies in dimple i of the row at pose t: its state, and how many rows it is lifted."""
    if t < 5 - i:
        return 'set', 0
    if t == 5 - i:
        return 'edge', 1
    if t < 8 + i:
        return 'gold', 0
    if t == 8 + i:
        return 'on edge', 2
    if t < 22 - i:
        return None, 0
    return ('drop' if t == 22 - i else 'puddle' if t < 28 - i // 2 else 'set'), 0


def flying(T, art, t):
    """Those in the air: a low hop to the heap, and the last one far too high, with two turns."""
    for i in range(MANY - 1):
        q = t - 8 - i
        if q in (1, 2):
            x0, y0 = spot(WORK, i + 1)
            x1, y1 = HEAP[i]
            u = .85 if q == 2 else .45 if i else .5
            cake(T, 'under' if q == 1 else 'edge', round(x0 + (x1 - x0) * u), 30 + q + (q - 1) * (i % 2) - 5 * art, TONE[i])
    q = t - 14
    if 0 <= q < len(HIGH[art]):
        cake(T, SPIN[q], *HIGH[art][q], TONE[MANY - 1])


def snow(T, art, t):
    """Powdered sugar: single specks that sink slowly and sway, from the shaker to the heap."""
    top = 41 if art else 40
    for i in range(14):
        born = 26.4 + (i * 5 % 14) * 3.8 / 14
        q = (t if t > 12 else t + 32) - born
        if q < 0:
            continue
        y = top + 2.2 * q * (.8 + .4 * _hash(i, 2, 5))
        x = (58.5 - .25 * (y - top) if art else 55) + (_hash(i, 1, 8) - .5) * (5 + .7 * (y - top)) + .7 * np.sin(q * 1.1 + i)
        if y < 50 + abs(x - 54) * .6 and x > 47:
            T.dot(np.floor(x), np.floor(y), 'nl_hullwhite', 8.4 if i % 3 else 7.0)


def table(T, art, t):
    """The pan and all that lies in it."""
    pan(T)
    for r, (y, n) in enumerate(ROWS):
        for i in range(n):
            x, y = spot(r, i)
            up = 0
            if r == WORK and i:
                how, up = working(t, i - 1)
            else:
                how = None if (r, i) == (4, 0) else 'gold'
            if how in (None, 'drop', 'edge', 'on edge'):
                dimple(T, x, y)
            if how == 'drop':
                T.sprite(['.ppp', 'pPPp', '.qq.'], x - 2, y + 1, ink(5))
            elif how:
                cake(T, how, x, y - up, TONE[(3 * r + 5 * i) % 8] - (1.7 if r == 0 else 1.3 if r == 1 else 0), how in ('edge', 'on edge') or how == 'gold' and (r + 2 * i) % 5 > 2)


def steam(T, art, p):
    """Soft threads over the back of the pan that lean slowly to and fro and end below the cook's chin."""
    for k, (x, tall) in enumerate(((21, 9), (28, 8), (35, 12)) if art else ((12, 11), (24, 8), (35, 12))):
        turn = 2 * np.pi * (p / BEATS + k / 3)
        for y in range(39 - tall if art else max(28, 39 - tall), 39):
            u = (39 - y) / tall
            at = x + 1.6 * np.sin(.55 * y + turn) + 2.0 * u * np.sin(turn)
            T.lift((YY == y) & (np.abs(XX - np.round(at)) <= (1 if u < .6 else 0)), 1.5 if u < .75 else 1.0)


def scene(p, art):
    t = (p + START) % BEATS
    T = Tones()
    back(T, art)
    if art:
        face(T, 'up' if 15 <= t < 20 else 'left' if 2 <= t < 11 or t in (21, 22) else 'mid' if t in (1, 20) else 'right')
    hand = at_pose(OTHERS, t)
    n = MANY if t >= 21 or t < 9 else sum(1 for i in range(MANY - 1) if t >= 11 + i)
    k = t if t > 12 else t + 32
    melt = None if n < MANY or k < 22 else at_pose({22: 0, 25: 1, 28: 2, 31: 3, 34: 4}, k)
    white = np.clip((k - 28) / 6, 0, 1) * .8 if n == MANY else 0
    where = {5: (0, 2), 6: (0, 5), 7: (0, 10), 8: None, 9: (8, 0)}.get(t, (0, 0))
    at = AT[art][hand]
    if hand == 'shake' and t % 2 and t > 25:
        at = (at[0], at[1] + 1) if art else (at[0] - 1, at[1])
    behind = art or hand in ('rim', 'push', 'push on', 'bring', 'set')
    held = {'shake': 'shaker', 'butter': 'butter'}.get(hand, '')
    if behind:
        other_arm(T, art, at, held)
    if t < 16 or t > 23:
        standing(T)
    table(T, art, t)
    if 15 <= t < 26:
        laid(T)
    steam(T, art, p % BEATS)
    if where:
        plate(T, n, melt, white, *where)
    if not behind:
        other_arm(T, art, at, held)
    if t >= 26 or t < 3:
        snow(T, art, t)
    flying(T, art, t)
    if t in HAND:
        tool, tip, grip = HAND[t]
    else:
        i = {**TURN, **LEAP, **POUR}[t]
        x, y = spot(WORK, i + 1)
        tool, tip, grip = ('pours', (x, y - 3), (hand_over(x, art), y - 12)) if t in POUR else ('fork', (x + 2 - 5 * (i == MANY - 1), y + (t in LEAP)), (hand_over(x, art), y - 11 + (t in LEAP)))
    fork_arm(T, art, tip, grip, tool)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'little pancakes')


if __name__ == '__main__':
    skies = {'the apron': [(0, pk.shade('nl_nightblue', 2.8)), (27, pk.shade('nl_nightblue', 2.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
