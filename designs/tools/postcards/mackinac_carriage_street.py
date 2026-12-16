"""mackinac-carriage-street: a horse carriage and a bicycle pass on the main street of Mackinac Island, where there are no cars, for the Michigan series on a 64x64 LED panel.

The picture. Late morning, seen straight on from across the road. Five wooden shopfronts in unlike paints (sky blue, butter, white with an upper porch, rose, sage) stand over plain cloth awnings, with boxes of red geraniums and, in
the art version, two hanging baskets; the shops under the awnings lie in shade. Past the last house, at the street's end, a slice of turquoise strait, a wooded shore and one sail. On the road two bay horses side by side draw an open red
carriage with a cream canopy, three benches and people in T-shirts, a cap and a sun hat. Nearer to us someone rides a bicycle with a small dog sitting in the front basket. A visitor with a rucksack and a parked bicycle on the pavement.
No sign, letter or flag anywhere: every board and awning is blank.

The story, once a loop (48 frames at 200 ms). The carriage rolls off to the left at a walk while the cyclist passes the other way on the near side; the dog turns its head to look up at the horses, and the baskets sway a pixel. The
street lies quiet, then the carriage comes in again from the right and the cyclist from the left, each back in its own place as the loop closes.

How it stays calm. The carriage goes on 4 px at every even frame on a round of 96 columns, the cyclist 5 px at every odd frame on one of 120, so the two never change together. The carriage with its team is 39 px long: while the last
bench leaves, the first nose has not yet come in, so nothing is seen twice. What moves is kept within about 20 L* of what it passes (red wheels on a mauve road, pale shop glass behind the people).

The face. The same fronts, lower and simpler, with their roofs under the date; only the outer blue one is taller. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: horse (HORSE, FORE, HIND: a walk of four poses at 4 px a pose, hooves planted), carriage (CARRIAGE, WHEEL: three spokes, never a cross), cyclist (BIKE, RIDER, LEGS, DOG), window, geraniums, basket, awning,
shop, gable, balcony."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mackinac-carriage-street'
FRAMES, SPEED = 48, 200
META = {"title": "Island Without Cars", "category": "creative",
        "description": "Horse carriages and bicycles on Mackinac Island, where there are no cars: two bay horses walk an open carriage past painted shopfronts and red geraniums, and a small dog "
                       "rides by in a bicycle basket. #michigan #mackinac #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')

# The series' ramps used here, shadow .. full light, 11 steps (0-10), and at the end this street's own.
pk.register_ramps({
    # clear day sky, late afternoon: azure (0-2), soft azure (3-4), pale blue (5-6), pearl (7-8), honey cream (9-10)
    'mi_day': pk.make_ramp(['#3A94E2', '#64B2EE', '#94CEF4', '#C4E4F6', '#F2ECE2', '#FFF0C8']),
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # red paint of a lighthouse or a barn: plum (0-1), deep red (2-3), red (4-5), coral red (6-7), sunlit (8-10)
    'mi_red': pk.make_ramp(['#3A1044', '#7C1C48', '#BE2C3A', '#EA5440', '#FF9A72', '#FFDCBA']),
    # weathered wood, docks and planks: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mi_wood': pk.make_ramp(['#2A2256', '#564A80', '#9270A0', '#CC9EA4', '#ECCCAE', '#FFF0D2']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # flowers in lilac and pink, water lilies and cloth: violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mi_bloom': pk.make_ramp(['#4A2E88', '#8A4CB8', '#CC72CE', '#F2A4DC', '#FFD8EC', '#FFFCF8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),    # car paint and cloth, coral: wine (0-1), rose red (2-3), coral (4-6), salmon (7-8), shine (9-10)
    'mi_coral': pk.make_ramp(['#4C1448', '#98284E', '#E0524C', '#FF8668', '#FFBA9A', '#FFECDA']),
    # this street's house paints, each from blue-violet shade (0-3) to late-morning sun (6-9): white,
    'mi_mackinac_white': pk.make_ramp(['#3E4A94', '#6C7EC0', '#9CB0DC', '#CAD6EC', '#F4F0E6', '#FFFEF6']),
    # butter,
    'mi_mackinac_butter': pk.make_ramp(['#4C3C80', '#8A6490', '#C49A88', '#EEC878', '#FFE294', '#FFF6CE']),
    # sage,
    'mi_mackinac_sage': pk.make_ramp(['#26406E', '#3E6C80', '#649888', '#94BC92', '#C2DAAA', '#EEF6D6']),
    # rose,
    'mi_mackinac_rose': pk.make_ramp(['#4A3480', '#82508E', '#BE7290', '#E89A9C', '#FFC2B4', '#FFE8DC']),
    # sky blue;
    'mi_mackinac_sky': pk.make_ramp(['#26388A', '#3A62B0', '#5A90CC', '#86B8E2', '#B8DCF0', '#EAF8FA']),
    # its road and pavement: plum shade (0-2), mauve grey (3-5), warm grey (6-7), pale (8-10)
    'mi_mackinac_road': pk.make_ramp(['#342C64', '#5C5288', '#867AA4', '#B2A2B2', '#D6C6BE', '#F4EADA']),
    # its horses, bay: ink plum (0-1), dark bay (2-3), bay (4-5), copper (6-7), sunlit (8-10)
    'mi_mackinac_bay': pk.make_ramp(['#1E0E2C', '#4A2036', '#863A30', '#C0623A', '#E8985C', '#FFD6A0']),
})
FINE = ('mi_day',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the carriage and its team, drawn by hand, walking to the left

# the near horse without its legs: m mane and tail, h neck and head, H its lit edge, b body, d belly, n muzzle, w blaze, e eye, c collar, r trace
HORSE = ['..m.m..............',
         '..hhmm.............',
         '.wehhmm............',
         '.whhhhmmc..........',
         'whhhhhhmmcHHHHHH...',
         'wnh.hhhhmcbbbbbbHm.',
         'nn..hhhhhcbbbbbbbbm',
         '.....hhhhcbbbbbbbbm',
         '.....hhhhcrrrrrrrrr',
         '......hhbbbbbbbbbbm',
         '........bdddddbbb.m']
# a leg for each of the four poses of a walk, its columns counted from the hip: planted ahead, below and behind, then swung forward; five rows, the last of them the hoof's
FORE = [((-1, 0), (-2, -1), (-3, -2), (-4, -3), (-5, -4)), ((0, 1), (0, 1), (0, 1), (0,), (-1, 0)), ((0, 1), (1, 2), (2, 3), (3,), (3, 4)), ((-1, 0), (-2, -1), (-3, -2), (-2,), ())]
HIND = [((-1, 0, 1), (-1, 0), (-2, -1), (-3,), (-5, -4)), ((-1, 0, 1), (0, 1), (1, 2), (1,), (-1, 0)), ((-1, 0, 1), (1, 2), (2, 3), (3, 4), (3, 4)), ((-1, 0, 1), (0, 1), (1, 2), (0, 1), ())]
FORE_AT, HIND_AT, LEG_TOP = 8, 15, 11

# the carriage without its people and wheels: C canopy, y its scalloped edge, p a post, R red side, P butter panel, k the dark frame below, t a seat's back
CARRIAGE = ['.CCCCCCCCCCCCCCCC..',
            'CCCCCCCCCCCCCCCCCC.',
            'yyCyyyCyyyCyyyCyyy.',
            '.....p.....p.....p.',
            '.....p.....p.....p.',
            '.....p.....p.....p.',
            '.....p.....p.....p.',
            '.....p.....p.....p.',
            '.....p.....p.....p.',
            '....ttt...ttt...tt.',
            'R.RRRRRRRRRRRRRRRR.',
            'RRRPPPPRPPPPRPPPPR.',
            'RRRRRRRRRRRRRRRRRR.',
            '.kkkkkkkkkkkkkkkk..']
WHEEL = [['..www..', '.w.s.w.', 'w..s..w', 'w..o..w', 'w.s.s.w', '.w...w.', '..www..'],
         ['..www..', '.ws..w.', 'w.s...w', 'w..oscw', 'w..s..w', '.w.s.w.', '..www..'],
         ['..www..', '.w..sw.', 'w...s.w', 'wcso..w', 'w..s..w', '.w..sw.', '..www..']]
# the driver and two passengers, all facing left: g cap or hat, h hair, s skin, z skin in shade, a shirt, A its shade, l legs, x rucksack
DRIVER = ['..ggg..', '.gggg..', '..ssh..', '..szh..', '...aaA.', '.ssaaA.', '.llaaA.', '.llll..']
RIDER_HAT = ['..gg..', '.gggg.', '..sh..', '..sh..', '.aaA..', '.aaAx.', '.aaAx.']
RIDER_HAIR = ['......', '..hhh.', '.sshh.', '.ssh..', '..aaA.', '.saaA.', '..aaA.']


def horse(T, x, foot, p, look):
    """One horse of the team at column x, its hooves on row `foot`; p: the pose of its walk, 0 to 3. The four legs are a quarter of a walk apart, so three hooves always stand, each on the pixels where it landed."""
    top = foot - LEG_TOP - 4
    for near, ahead in ((0, 2), (1, 0)):
        tone = look['near'] if near else look['far']
        for shape, at, late in ((FORE, FORE_AT, 1), (HIND, HIND_AT, 0)):
            leg = shape[(p + ahead - late) % 4]
            for j, cols in enumerate(leg):
                for c in cols:
                    T.dot(x + at + (0 if near else 1) + c, top + LEG_TOP + j, tone[0], tone[1] - (0.0 if j < 2 else 0.5 if j < 4 else 0.9))
    T.sprite(HORSE, x, top + len(HORSE) - 1, look['ink'])


def horse_look(light, legs, far):
    r = 'mi_mackinac_bay'
    return dict(near=legs, far=far, ink=dict(m=(r, 2.4), h=(r, 4.6 + light), H=(r, 6.6 + light), b=(r, 4.6 + light), d=(r, 3.0 + light), n=(r, 2.8), w=(r, 8.0) if light > 0 else (r, 3.0), e=(r, 0.0), c=(r, 2.6), r=(r, 2.8 + 0.3 * light)))


NEAR = horse_look(0.5, ('mi_mackinac_bay', 4.2), ('mi_mackinac_road', 2.4))
FAR = horse_look(-1.2, ('mi_mackinac_road', 2.4), ('mi_mackinac_road', 3.2))


def carriage(T, x, foot, p):
    """The open carriage with its team of two, 38 px long from the far horse's nose to the last bench, the wheels and hooves on row `foot`."""
    for y, a, b, deep in ((foot, 2, 37, 1.0), (foot + 1, 5, 41, 1.8), (foot + 2, 9, 40, 1.0)):              # its shade on the road, under it and a little to the right
        on = (YY == y) & (XX >= x + a) & (XX <= x + b)
        T.step[on] = T.step[on] - deep
    horse(T, x, foot, p + 2, FAR)
    horse(T, x + 3, foot, p, NEAR)
    x0, top = x + 21, foot - 20
    for who, at, ink in ((DRIVER, 0, dict(g=('mi_denim', 3.4), h=('mi_fur', 2.6), s=('mi_skin', 6.0), z=('mi_skin', 5.4), a=('mi_teal', 5.0), A=('mi_teal', 3.6), l=('mi_denim', 3.2))),
                         (RIDER_HAT, 6, dict(g=('mi_butter', 5.6), h=('mi_fur', 3.0), s=('mi_skin', 6.6), a=('mi_bloom', 5.6), A=('mi_bloom', 4.4), x=('mi_denim', 4.0))),
                         (RIDER_HAIR, 12, dict(h=('mi_fur', 2.0), s=('mi_skin', 4.8), a=('mi_coral', 5.6), A=('mi_coral', 4.4)))):
        T.sprite(who, x0 + at - 1, top + 9 + (who is DRIVER), ink)
    T.sprite(CARRIAGE, x0, top + len(CARRIAGE) - 1, dict(C=('mi_mackinac_butter', 8.6), y=('mi_mackinac_butter', 6.6), p=('mi_mackinac_white', 5.4), R=('mi_red', 4.6), P=('mi_butter', 3.8), k=('mi_red', 1.8), t=('mi_red', 3.6)))
    for at in (1, 10):
        T.sprite(WHEEL[p % 3], x0 + at, foot, dict(w=('mi_red', 3.6), s=('mi_red', 5.6), c=('mi_red', 5.6), o=('mi_red', 3.6)))


# ---- the cyclist with the dog, drawn by hand, riding to the right

# the bicycle: k saddle and grip, b frame, w tyre, B basket, v its weave
BIKE = ['...kk....kBBBBB.',
        '....bbbbbbvBvBv.',
        '.www.b..bwww....',
        'w...wb.bw...w...',
        'w...wbb.w...w...',
        'w...w.b.w...w...',
        '.www.....www....']
RIDER = ['.......gg.......',
         '......gggg......',
         '......hssgg.....',
         '......hss.......',
         '.....cchs.......',
         '....ccccc.......',
         '...dcccsss......',
         '...dcc...ss.....']
# the near leg, its foot down, forward, up and back
LEGS = [['....tt........', '....ttt.......', '......s.......', '......s.......', '......s.......', '......kk......', '..............'],
        ['....tttt......', '.......ts.....', '........s.....', '........s.....', '........kk....', '..............', '..............'],
        ['....tttt......', '.......ts.....', '.......s......', '.......kk.....', '..............', '..............', '..............'],
        ['....ttt.......', '......tt......', '......s.......', '.....s........', '.....kk.......', '..............', '..............']]
# the dog's head over the rim of the basket, ears up: looking ahead, half round and up at the horses: o ear, D coat, W white, e eye, n nose
DOG = {'ahead': ['.o.o.', '.DWW.', '.WeWn', '.WWW.'],
       'turn': ['.o.o.', '.DWW.', '.WeW.', '.WWn.'],
       'back': ['.o.o.', '.WWD.', 'nWeW.', '.WWW.']}


def cyclist(T, x, foot, turn, dog='ahead'):
    """The cyclist at column x, 14 px of bicycle and a basket, the tyres on row `foot`; turn: where the pedals are."""
    ink = dict(g=('mi_mackinac_white', 8.6), h=('mi_fur', 1.6), s=('mi_skin', 6.8), c=('mi_butter', 6.0), d=('mi_butter', 4.4), t=('mi_denim', 1.6), k=('mi_ink', 0.6), w=('mi_ink', 1.0), b=('mi_teal', 5.4),
               B=('mi_wood', 7.4), v=('mi_wood', 4.0), o=('mi_fur', 2.0), D=('mi_fur', 5.4), W=('mi_mackinac_white', 9.0), e=('mi_ink', 0.4), n=('mi_ink', 0.4))
    on = (YY == foot + 1) & (XX >= x + 1) & (XX <= x + 15)
    T.step[on] = T.step[on] - 1.4
    T.sprite(LEGS[(turn + 2) % 4], x, foot, dict(t=('mi_denim', 3.0), s=('mi_skin', 4.8), k=('mi_ink', 2.4)))
    T.sprite(DOG[dog], x + 10, foot - len(BIKE), ink)
    T.sprite(BIKE, x, foot, ink)
    T.sprite(LEGS[turn % 4], x, foot, ink)
    T.sprite(RIDER, x, foot - len(BIKE), ink)


# ---- the street, seen straight on from across the road: every level line stays on one row

def box(T, x0, x1, y0, y1, name, step):
    """A flat block from column x0 to x1 and row y0 to y1, the ends included."""
    T.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)


def window(T, x, y, wide, tall, paint, trim=8.0, flowers=0):
    """An upper window: one whole dark pane under a pale head, the sky's light on its upper corner; flowers: the seed of a box of red geraniums under it, none at 0."""
    box(T, x - 1, x + wide, y - 1, y - 1, *paint[:1], trim)
    box(T, x, x + wide - 1, y, y + tall - 1, 'mi_ink', 3.4)
    for j in range(tall - 1):                                            # a slanting reflection
        for i in range(wide):
            if i + j in (1, 2) and j < tall - 2:
                T.dot(x + i, y + j, 'mi_ink', 5.6)
    if flowers:
        geraniums(T, x - 1, y + tall, wide + 2, flowers)


def geraniums(T, x, y, long, seed):
    """A box of red geraniums: uneven heads of red and rose over dark leaves and one row of painted box."""
    for i in range(long):
        a = float(_hash(float(i), 2.0, seed))
        if a > 0.45:
            T.dot(x + i, y - 1, 'mi_cherry', 6.2 if a > 0.72 else 4.8)
        T.dot(x + i, y, *(('mi_cherry', 5.4) if a < 0.45 else ('mi_leaf', 3.0)))
        T.dot(x + i, y + 1, 'mi_leaf', 2.0 + 1.4 * (a > 0.6))


BASKET = ['..k..', '.rRr.', 'RrgRr', 'grRgr', '.gg.g']


def basket(T, x, y, sway=0):
    """A hanging basket of geraniums, its hook on row y; sway: the column the flowers swing by."""
    T.dot(x + 2, y, 'mi_ink', 1.6)
    T.sprite(BASKET[1:], x + sway, y + 4, dict(r=('mi_cherry', 5.0), R=('mi_cherry', 6.8), g=('mi_leaf', 3.4)))


def awning(T, x0, x1, y, paint, deep=3):
    """A plain cloth awning: its top rows in the sun, a darker hem, and a band of shade on the wall under it."""
    for j in range(deep):
        box(T, x0 - (j > 0), x1 + (j > 0), y + j, y + j, paint[0], paint[1] - (1.6 if j == deep - 1 else 0))
    box(T, x0, x1, y + deep, y + deep, 'mi_ink', 2.4)


def shop(T, x0, x1, y0, y1, paint, door, glass=7.0):
    """A shop's ground floor in the shade of its awning: one wide plain pane over a low panel, and a door at column `door`."""
    box(T, x0, x1, y0, y1, paint, 3.6)
    box(T, x0 + 1, x1 - 1, y0 + 1, y1 - 3, 'mi_ink', glass)
    box(T, x0 + 1, x1 - 1, y0 + 1, y0 + 1, 'mi_ink', glass - 1.0)
    box(T, door - 1, door + 3, y0, y1, paint, 4.2)
    box(T, door, door + 2, y0 + 1, y1, 'mi_ink', 6.0)


def gable(T, x0, x1, eave, rise, paint, light, over=1):
    """A front gable over the wall x0 to x1: the wall's own paint up to a thin pale rake, its point between the middle columns."""
    mid = (x0 + x1) / 2
    half = (x1 - x0) / 2 + over
    up = eave - YY
    edge = half * (1 - up / rise)
    d = np.abs(XX - mid)
    T.put((up >= 0) & (up < rise) & (d <= edge + 0.25), paint, light)
    T.put((up >= 0) & (up < rise) & (d <= edge + 0.25) & (d > edge - 1.1), 'mi_mackinac_white', 7.6)
    T.put((up >= 0) & (up < rise) & (d <= edge + 0.25) & (d > edge - 1.1) & (XX > mid), 'mi_mackinac_white', 5.0)


def balcony(T, x0, x1, y0, rail, paint='mi_mackinac_white'):
    """An upper porch: a level roof edge, slim posts that end on the rail, a rail over close balusters and the floor's pale edge; the wall behind it lies in shade."""
    box(T, x0, x1, y0 + 1, rail - 1, paint, 3.4)
    box(T, x0 - 1, x1 + 1, y0 - 1, y0, paint, 7.6)
    for x in (x0, x1):
        box(T, x, x, y0 + 1, rail - 1, paint, 7.6)
    box(T, x0, x1, rail, rail, paint, 8.0)
    for x in range(x0, x1 + 1):
        box(T, x, x, rail + 1, rail + 2, paint, 6.8 if (x - x0) % 2 == 0 else 4.2)
    box(T, x0, x1, rail + 3, rail + 3, paint, 7.6)


# people and a parked bicycle on the pavement: h hair, s skin, a shirt, A its shade, x rucksack, t shorts, l leg, u shoe, g hat; w tyre, b frame, k saddle and grip
WALKER = ['.hh..', '.hss.', '.hss.', 'xaaa.', 'xaaas', 'xaA..', '.tt..', '.tt..', '.ll..', '.uu..']
PARKED = ['..kk....kk...', '...bbbbbb....', '.www.b.bwww..', 'w...wbbw...w.', 'w...w.bw...w.', 'w...w..w...w.', '.www....www..']


def street(T, P, q):
    """All that stands still: the sky, the strait at the street's end, the fronts, the pavement and the road."""
    sky(T, P['sky'])
    d = P['down']                                                        # on the face everything stands lower
    H = P['sea']
    # the strait
    for y in range(H, 48 + d):
        T.put((YY == y) & (XX >= 54), 'mi_lake', [3.0, 4.6, 5.4, 6.0, 6.6, 7.0, 7.4, 7.6, 7.8][min(8, y - H)])
    box(T, 54, 64, H - 1, H - 1, 'mi_forest', 2.6)
    T.sprite(['..W', '.WW', 'WWW', '.r.'], 59, H, dict(W=('mi_mackinac_white', 8.8), r=('mi_cherry', 3.0)))
    P['fronts'](T, P, q)
    box(T, 0, 63, 45 + d, 46 + d, 'mi_mackinac_road', 6.0)
    box(T, 0, 63, 47 + d, 47 + d, 'mi_mackinac_butter', 4.8)
    worn = whole(4.5 + 0 * XX - 0.5 * (vn(XX / 9.0, YY / 1.6, 1.0, 5) > 0.66) - 0.5 * (vn(XX / 8.0, YY / 1.4, 1.0, 9) > 0.74), 2)
    for y in range(48, N):                                               # no patch of worn road under 4 px long
        cuts = [0] + [x for x in range(1, N) if worn[y, x] != worn[y, x - 1]] + [N]
        for a, b in zip(cuts, cuts[1:]):
            if b - a < 4 and a:
                worn[y, a:b] = worn[y, a - 1]
    T.put(YY >= 48 + d, 'mi_mackinac_road', worn)
    box(T, 0, 63, 48 + d, 48 + d, 'mi_mackinac_road', 3.6)


def fronts_art(T, P, q):
    w = 'mi_mackinac_white'
    # sky blue, cut by the panel's edge
    box(T, 0, 7, 6, 44, 'mi_mackinac_sky', 5.2)
    box(T, 0, 8, 4, 5, w, 7.4)
    box(T, 0, 7, 6, 6, 'mi_mackinac_sky', 3.0)
    window(T, 2, 11, 4, 8, (w,), flowers=3)
    shop(T, 0, 7, 30, 44, 'mi_mackinac_sky', 3)
    awning(T, 0, 7, 26, ('mi_mackinac_rose', 5.6))
    # butter, a broad front gable
    box(T, 8, 21, 11, 44, 'mi_mackinac_butter', 6.4)
    gable(T, 8, 21, 11, 8, 'mi_mackinac_butter', 6.4)
    window(T, 10, 14, 3, 7, (w,), flowers=5)
    window(T, 17, 14, 3, 7, (w,), flowers=8)
    shop(T, 8, 21, 30, 44, 'mi_mackinac_butter', 10)
    awning(T, 9, 20, 26, ('mi_teal', 4.4))
    # white, with an upper porch
    box(T, 22, 33, 8, 44, w, 6.0)
    balcony(T, 22, 33, 7, 21)
    window(T, 24, 11, 3, 10, (w,), 6.4)
    window(T, 29, 11, 3, 10, (w,), 6.4)
    geraniums(T, 23, 19, 4, 11)
    geraniums(T, 29, 19, 4, 14)
    shop(T, 22, 33, 30, 44, w, 29)
    awning(T, 23, 32, 26, ('mi_mackinac_sage', 4.6))
    # rose, a narrower gable
    box(T, 34, 44, 11, 44, 'mi_mackinac_rose', 5.6)
    gable(T, 34, 44, 11, 9, 'mi_mackinac_rose', 5.6)
    window(T, 37, 14, 5, 7, (w,), flowers=17)
    shop(T, 34, 44, 30, 44, 'mi_mackinac_rose', 35)
    awning(T, 35, 43, 26, ('mi_mackinac_butter', 7.0))
    # sage, its side wall turned from the sun
    box(T, 45, 52, 7, 44, 'mi_mackinac_sage', 5.6)
    box(T, 53, 54, 7, 44, 'mi_mackinac_sage', 2.4)
    box(T, 45, 55, 5, 6, w, 7.0)
    box(T, 45, 52, 7, 7, 'mi_mackinac_sage', 3.2)
    window(T, 47, 12, 4, 8, (w,), flowers=20)
    shop(T, 45, 52, 30, 44, 'mi_mackinac_sage', 48)
    awning(T, 46, 52, 26, ('mi_mackinac_sky', 4.4))
    s = SWAY[q]
    for i, x in enumerate((19, 42)):
        basket(T, x, 29, s if i else SWAY[q - 2])


def fronts_face(T, P, q):
    """The same five fronts, lower and simpler: their roofs stay under the date, and only the outer two stand taller."""
    w, low = 'mi_mackinac_white', 47
    box(T, 0, 7, 17, low, 'mi_mackinac_sky', 5.2)
    box(T, 0, 8, 15, 16, w, 7.4)
    box(T, 0, 7, 17, 17, 'mi_mackinac_sky', 3.0)
    window(T, 2, 20, 3, 6, (w,), flowers=3)
    window(T, 2, 30, 3, 5, (w,), flowers=23)
    box(T, 8, 21, 30, low, 'mi_mackinac_butter', 6.4)
    gable(T, 8, 21, 29, 5, 'mi_mackinac_butter', 6.4)
    window(T, 10, 31, 3, 4, (w,), flowers=5)
    window(T, 17, 31, 3, 4, (w,), flowers=8)
    box(T, 22, 33, 27, low, w, 6.0)
    balcony(T, 22, 33, 27, 33)
    window(T, 24, 29, 3, 4, (w,), 3.4)
    window(T, 29, 29, 3, 4, (w,), 3.4)
    box(T, 34, 44, 30, low, 'mi_mackinac_rose', 5.6)
    gable(T, 34, 44, 29, 5, 'mi_mackinac_rose', 5.6)
    window(T, 37, 31, 5, 4, (w,), flowers=17)
    box(T, 45, 52, 27, low, 'mi_mackinac_sage', 5.6)
    box(T, 53, 54, 27, low, 'mi_mackinac_sage', 2.4)
    box(T, 45, 55, 25, 26, w, 7.0)
    box(T, 45, 52, 27, 27, 'mi_mackinac_sage', 3.2)
    window(T, 47, 30, 4, 4, (w,), flowers=20)
    for x0, x1, paint, door, cloth, light in ((0, 7, 'mi_mackinac_sky', 3, 'mi_mackinac_rose', 5.6), (8, 21, 'mi_mackinac_butter', 10, 'mi_teal', 4.4), (22, 33, w, 29, 'mi_mackinac_sage', 4.6),
                                              (34, 44, 'mi_mackinac_rose', 35, 'mi_mackinac_butter', 7.0), (45, 52, 'mi_mackinac_sage', 48, 'mi_mackinac_sky', 4.4)):
        shop(T, x0, x1, 39, low, paint, door)
        awning(T, x0 + (x0 > 0), x1 - (x1 < 50), 37, (cloth, light), 2)


def walker(T, x, foot):
    T.sprite(WALKER, x, foot, dict(h=('mi_fur', 1.6), s=('mi_skin', 6.6), a=('mi_leaf', 4.2), A=('mi_leaf', 3.0), x=('mi_denim', 2.4), t=('mi_denim', 2.0), l=('mi_skin', 5.8), u=('mi_mackinac_white', 8.0)))


def parked(T, x, foot):
    T.sprite(PARKED, x, foot, dict(w=('mi_ink', 3.0), b=('mi_coral', 5.0), k=('mi_ink', 2.0)))


LONG = 40                              # the team and the carriage, from the far horse's nose to the last bench, in columns
DOG_LOOKS = {1: 'turn', 2: 'back', 3: 'back', 4: 'back', 5: 'back', 6: 'turn'}
SWAY = [0] * 3 + [1] * 4 + [0] * 3 + [-1] * 3 + [0] * 11


PLAN = {
    True: dict(down=0, sky=[(0, 0.0), (14, 1.0), (28, 3.0), (34, 5.0)], sea=35, fronts=fronts_art, team=(22, 56), bike=(2, 62), still=((walker, 15, 46), (parked, 0, 46))),
    False: dict(down=3, sky=[(0, 0.8), (10, 1.0), (24, 2.0), (38, 4.0)], sea=39, fronts=fronts_face, team=(22, 59), bike=(2, 63), still=((walker, 15, 49), (parked, 0, 49))),
}


def scene(art, k=0):
    """Frame k. The carriage goes on 4 px at every even frame and the cyclist 5 at every odd one, so that the two never change together; each is back in its own place after one loop of 24 steps."""
    P = PLAN[art]
    T = Tones()
    h, q = k // 2 % 24, (k + 1) // 2 % 24
    street(T, P, q)
    for item in P['still']:
        item[0](T, *item[1:])
    uncross(T)
    (x, foot), (bx, bf) = P['team'], P['bike']
    x = (x - 4 * h + LONG) % 96 - LONG                                   # the carriage's round, 96 columns
    if -LONG + 5 < x <= N - 5:                                           # never a scrap of it at the panel's edge, so never two of it
        carriage(T, x, foot, h)
    bx = (bx + 5 * q + 16) % 120 - 16                                    # the cyclist's, 120 columns
    if -12 < bx < N - 4:
        cyclist(T, bx, bf, q, DOG_LOOKS.get(q, 'ahead'))
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'street')


if __name__ == '__main__':
    skies = {'late morning': [(y, pk.shade('mi_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
