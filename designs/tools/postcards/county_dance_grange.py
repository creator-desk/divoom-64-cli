"""county-dance-grange: a small white hall glowing on the dark prairie while a country dance goes round inside, for the Montana series on a 64x64 LED panel.

The picture. A clear August night. A low, wide hall of plain white clapboard stands alone on the grass: a shallow gable under a tin roof, two square-headed windows, one tin lamp and wide green double doors folded back. It has no
steeple, bell, pole or board. Light falls from the doors over two low steps and the prairie. Inside, two couples in jeans, shirts and summer dresses dance on a honey floor, and over their heads a fiddler, a guitarist and a bass
player stand on a low stage. Pickups of invented shapes are parked at unlike angles, one with two straw bales in its bed; someone leans on the rail of another. Behind them the land runs level to a last band of teal, and the rest is stars.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, at the tune's own pace). Both couples turn, the partners changing sides at every half turn, and by turns she goes under his arm. One couple steps on the first
frame of each beat and the other on the second, so the doorway never changes all at once. The fiddler bows every beat. The listener at the pickup nods along, looks up at the stars for a while and goes back to nodding. The light on the
grass breathes and a few stars swell and fade.

The face. The hall stands nine rows lower under a flatter gable, and every dancer is a row shorter. Nothing at x 10-54 above row 28 changes.

Helpers: hall (a symmetrical front from its middle column), room, COUPLE and DANCE (four drawings of a couple and their order), BAND, TRUCKS."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'county-dance-grange'
FRAMES, SPEED = 48, 200
META = {"title": "Grange Hall Dance", "category": "creative",
        "description": "A little white hall glows on the dark Montana prairie: couples turn past the open doors, a fiddle, a guitar and a bass play on the stage, and pickups wait in the grass under the northern stars. "
                       "#montana #countrydance #pixelart"}
# the series' light pair, for dusk and night: a clock in warm cream and a date in apricot
TEXT_LIGHT = ('#FFF2D4', '#FFD0A0')
TEXT_LIGHT_MAX_LUMA = 0.112

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # ---- the series' ramps, from going_to_the_sun.py
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    # bright aqua cloth: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mt_aqua': pk.make_ramp(['#10305E', '#126A8A', '#22A4AC', '#5CD4C8', '#AEF0DE', '#F2FEF2']),
    # cherry-red paint of the bus, a tractor, a barn: plum (0-1), deep cherry (2-3), cherry (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'mt_red': pk.make_ramp(['#3C0A3C', '#7E0E40', '#C2163C', '#F03E3C', '#FF8E72', '#FFDCC4']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # flowers in lilac and pink (lupine, aster, fireweed): violet (0-2), orchid (3-5), pink lilac (6-7), white (8-10)
    'mt_bloom': pk.make_ramp(['#44308C', '#8048BC', '#C86CD0', '#F49EDA', '#FFD4EA', '#FFFCF8']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # ---- this design's own
    # a clear northern night with the last light: ink blue (0-1), deep blue (2-4), blue (5-6), teal (7-8), pale green glow (9-10)
    'mt_grange_sky': pk.make_ramp(['#080E3C', '#0E1E60', '#183C86', '#1E6A94', '#46A098', '#B4DCA0']),
    # stars on it: blue (0-2), blue-white (3-7), cream (8-10)
    'mt_grange_star': pk.make_ramp(['#1C3478', '#3C5CA4', '#7090CC', '#A8C0E8', '#E0E8F4', '#FFFAE0']),
    # white clapboard at night: blue violet (0-1), lilac blue (2-4), pearl rose (5-6), lamplit cream (7-10)
    'mt_grange_wall': pk.make_ramp(['#2C3278', '#5C62A6', '#A09ECC', '#D4C2CC', '#F8DAB8', '#FFF2CC']),
    # the lit room: plum (0-1), rose brown (2-3), copper (4-5), honey (6-7), gold (8), cream (9-10)
    'mt_grange_room': pk.make_ramp(['#361640', '#74304A', '#B8583E', '#EC9440', '#FFCC68', '#FFF2BC']),
    # prairie grass from night into lamplight: ink blue-green (0-1), dark green (2-3), olive (4-5), gold green (6-7), gold (8-10)
    'mt_grange_grass': pk.make_ramp(['#08183C', '#0C3048', '#2C5044', '#7C7C3C', '#D4AC4C', '#FFE08C']),
})
FINE = ('mt_grange_sky',)               # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


WARM = ('mt_grange_wall', 'mt_grange_grass')


# ---- the night and the prairie

def night(T, P):
    """The sky down to a last band of teal, with hand-placed stars of unlike brightness."""
    T.put(YY < N, 'mt_grange_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [s for _, s in P['sky']]), 4))
    for x, y, s in P['stars']:
        T.dot(x, y, 'mt_grange_star', s)


def twinkle(T, P, p):
    """Every third star swells and fades once a loop, each at its own time."""
    for k, (x, y, s) in enumerate(P['stars']):
        if k % 3 == 0 and not (P['still'] and 8 < x < 56 and y < 29):
            T.dot(x, y, 'mt_grange_star', whole(s - 2.2 * (0.5 - 0.5 * math.cos(2 * math.pi * (p / BEATS + k * 0.137))), 2))


def prairie(T, P, breath=0.0):
    """Dark grass from a low far horizon to our feet, in short upright strokes, with the light of the doors lying over it in one widening pool."""
    top, (x0, x1), foot = P['horizon'], P['door'][:2], P['foot']
    far = top + 0.9 * (vn(XX, 0 * XX, 13.0, 4) > 0.55)
    T.put(YY >= far, 'mt_grange_grass', whole(0.6 + 1.5 * np.clip((YY - top) / 9, 0, 1) + 1.5 * (vn(XX, YY / 2.6, 1.5, 7) - 0.5), 2))
    d = (YY - foot + 1) / 10.0
    side = np.maximum(np.maximum(x0 - XX, XX - x1), 0) / (1.2 + 5.0 * np.clip(d, 0, 2))
    pool = (5.6 + breath) * np.exp(-(side * 1.1) ** 2) * np.exp(-np.clip(d, 0, 9) * 0.62) * (YY > foot)
    T.step = np.where(T.name == T.index('mt_grange_grass'), np.clip(T.step + whole(pool * (0.86 + 0.28 * vn(XX, YY / 2.2, 1.6, 9)), 2), 0, 9), T.step)


# ---- the hall

def hall(T, P):
    """The front of the hall, the same on both sides of its middle: clapboard, a low gable, square windows, one lamp, and wide double doors folded back. No steeple, no board, no pole."""
    cx, half, eave, apex, foot = P['cx'], P['half'], P['eave'], P['apex'], P['foot']
    x0, x1, top = P['door']
    off = np.abs(XX - cx)
    roof = apex + (off * (eave - apex) / (half + 2))
    wall = (off <= half) & (YY <= foot) & (YY > roof)
    lamp = 3.4 * np.exp(-(np.hypot(XX - cx, (YY - P['lamp'] - 1) * 1.25) / 7.5) ** 2)
    doors = 1.6 * np.exp(-(np.maximum(0, off - (x1 - cx)) / 4.5) ** 2) * (YY > top - 3)
    T.put(wall, 'mt_grange_wall', whole(3.9 + 0.8 * lamp + 0.8 * doors - 0.8 * ((YY - foot) % 3 == 0) - 0.7 * (off > half - 1), 2))
    T.put((off <= half + 2) & (np.floor(YY - roof + 0.5) == 0), 'mt_grange_wall', whole(6.2 + 0.5 * lamp, 2))       # the pale edge board
    T.put((off <= half + 2) & (np.floor(YY - roof + 0.5) == -1), 'mt_steel', 5.4)                                         # the tin roof behind it
    T.put(wall & (np.floor(YY - roof + 0.5) == 1), 'mt_grange_wall', whole(2.2 + lamp, 2))                              # its shadow on the boards
    T.put((off <= half) & (YY == foot), 'mt_grange_wall', 1.6)                                                           # the stone foot
    for s in (-1, 1):
        w0, w1 = P['window']                                                                                             # columns from the middle
        w = s * (XX - cx)
        a, b = P['panes']
        T.put((w >= w0 - 1) & (w <= w1 + 1) & (YY >= a - 1) & (YY <= b + 1), 'mt_grange_wall', 6.4)
        T.put((w >= w0) & (w <= w1) & (YY >= a) & (YY <= b), 'mt_grange_room', whole(8.2 - 1.0 * (YY > (a + b) / 2) - 0.6 * (w == w1), 2))
        u = w - (x1 - cx)                                                                                                  # a door leaf folded back: two panels in a plain frame
        leaf = (u > 0) & (u <= 3) & (YY >= top) & (YY < foot)
        low = (YY - top) / (foot - top)
        sunk = (u == 2) & (((low > 0.08) & (low < 0.45)) | ((low > 0.55) & (low < 0.92)))
        T.put(leaf, 'mt_aqua', whole(3.4 + 1.0 * (u == 1) - 1.6 * sunk, 2))
    T.put((off <= x1 - cx + 3) & (YY == top - 1), 'mt_grange_wall', 8.0)
    y = P['lamp']
    for i in (-2, -1, 0, 1, 2):                                                                                           # a flat tin shade, wider below, over a wide warm bulb: nothing stands up from it
        T.dot(cx + i, y, 'mt_steel', 4.6 if abs(i) < 2 else 2.6)
        if abs(i) < 2:
            T.dot(cx + i, y - 1, 'mt_steel', 5.6)
            T.dot(cx + i, y + 1, 'mt_grange_room', 10 - 1.4 * abs(i))
    for j, (more, tone) in enumerate(((0, 6.4), (1, 5.2))):                                                               # two steps down to the grass
        T.put((XX >= x0 - more) & (XX <= x1 + more) & (YY == foot + j), 'mt_grange_room', tone)
        T.put((XX >= x0 + 2) & (XX <= x1 - 2) & (YY == foot + j), 'mt_grange_room', tone + 1.0)


def room(T, P):
    """What the open doors show: a cream back wall, a low stage, a honey floor."""
    x0, x1, top = P['door']
    foot, stage = P['foot'], P['stage']
    here = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY < foot)
    T.put(here, 'mt_grange_room', whole(9.0 - 0.9 * (np.abs(XX - P['cx']) > 7) - 0.7 * (np.abs(XX - P['cx']) > 10), 2))
    T.put(here & (YY == top), 'mt_grange_room', 7.4)
    T.put(here & (YY >= stage), 'mt_grange_room', 2.2)                                                                    # the front of the stage
    T.put(here & (YY == stage), 'mt_grange_room', 6.6)
    T.put(here & (YY >= foot - 4), 'mt_grange_room', whole(6.6 - 0.8 * ((XX + (YY - foot) * 0.8 * np.sign(XX - P['cx'])) % 5 < 1), 2))


# ---- the people

# a couple, 12 rows high, without their arms (ARMS). The man: h hair or hat, s skin, c shirt, C its lit edge, t jeans, u boots; the woman: g hair, z skin, d dress, D its lit edge, o shoes
COUPLE = {
    'face': ['.hhh...ggg.', '.hhss.zzgg.', '.hses.zegg.', '..ss..zzgg.', '.cCC...Dd..', '.ccc...dddg', '.ccc...ddd.', '.ccc...ddd.', '.ttt..ddddd', '.ttt..ddddd', '.t.t...z.z.', '.u.uu.oo.o.'],
    'back': ['..hhhh.....', '..hhhhggg..', '..hhhhzeg..', '...ss.zzg..', '..cCCC.....', '..cccc.d...', '..cccc.d...', '..ccccdd...', '..ttttddd..', '..ttttddd..', '..t..t.z...', '..u..uuo...'],
    'turn': ['...gggg....', '.hhgggg....', '.seggggg...', '.ssgggg....', '...zzDD....', '.cCdddDD...', '.ccddddd...', '.cc.ddd....', '..tdddddd..', '..tdddddd..', '..t.z..z...', '.uu.oo.o...'],
    'twirl': ['...........', '.hhh.......', '.hhss..ggg.', '.hses.gggg.', '..ss..zegg.', '.cCC...zz..', '.ccc...Dd..', '.ccc...ddd.', '.ccc...ddd.', '.ttt..ddddd', '.ttt.dddddd', '.t.t..z..z.', '.u.uu.o..oo'],
}


# their arms, laid over them, by letter and (column, row from the top): each is a little over four pixels from the shoulder over the elbow to the hand. In the twirl her own hand lies in his, the arm behind her head
ARMS = {
    'face': (('c', [(0, 6), (0, 7)]), ('s', [(1, 8), (2, 8)]), ('C', [(2, 6), (3, 7), (4, 7)]), ('s', [(5, 6), (5, 7)]), ('z', [(7, 6), (7, 7), (6, 6), (6, 5), (5, 5)]), ('z', [(10, 6), (10, 7), (10, 8), (9, 8)])),
    'back': (('c', [(1, 5), (0, 6), (0, 7)]), ('s', [(0, 8), (1, 8)]), ('z', [(6, 4), (5, 4), (4, 4), (4, 5)]), ('C', [(6, 5), (6, 6), (7, 7)]), ('s', [(8, 7), (8, 6)]), ('z', [(5, 7), (4, 7)])),
    'turn': (('c', [(0, 6), (0, 7)]), ('s', [(0, 8), (1, 8)]), ('z', [(3, 6), (2, 7), (1, 7), (1, 6)]), ('z', [(8, 6), (9, 5), (10, 5), (10, 4)])),
    'twirl': (('c', [(0, 7), (0, 8)]), ('s', [(1, 9), (2, 9)]), ('c', [(4, 4), (5, 3)]), ('s', [(5, 2), (5, 1), (6, 1)]), ('z', [(7, 1)]), ('z', [(9, 6), (10, 7), (10, 8), (10, 9), (9, 9)])),
}


def shorter(rows):
    """The same drawing a row shorter, for the face: one row under the shoulders goes."""
    return rows[:-5] + rows[-4:]


# the colours of the two couples
PAIRS = (dict(h=('mt_bison', 1.6), s=('mt_skin', 7.2), c=('mt_denim', 4.2), C=('mt_denim', 6.4), t=('mt_steel', 2.4), u=('mt_bison', 1.2),
              g=('mt_bison', 4.6), z=('mt_skin', 7.8), d=('mt_red', 4.8), D=('mt_red', 6.6), o=('mt_white', 6.4), e=('mt_skin', 4.0)),
         dict(h=('mt_steel', 0.8), s=('mt_skin', 4.2), c=('mt_aqua', 4.0), C=('mt_aqua', 6.4), t=('mt_denim', 1.6), u=('mt_bison', 1.2),
              g=('mt_bison', 2.0), z=('mt_skin', 5.0), d=('mt_butter', 6.2), D=('mt_butter', 8.6), o=('mt_red', 4.0), e=('mt_skin', 1.2)))
# the dance, sixteen beats a loop: (drawing, mirrored, columns from the couple's own place). Every turn brings the partners to each other's side and back, and twice a loop she goes under his arm
DANCE = (
    [('face', 0, 0), ('back', 0, 0), ('face', 1, 0), ('turn', 0, -1), ('face', 0, -1), ('twirl', 0, 0), ('twirl', 0, 0), ('face', 0, 0),
     ('back', 0, 0), ('face', 1, 0), ('turn', 0, 0), ('face', 0, 0), ('back', 0, -1), ('face', 1, -1), ('twirl', 1, 0), ('turn', 0, 0)],
    [('twirl', 0, 0), ('face', 0, 0), ('turn', 0, 1), ('face', 1, 1), ('back', 0, 0), ('face', 0, 0), ('turn', 0, 0), ('face', 1, 0),
     ('twirl', 1, 0), ('back', 0, 0), ('face', 0, 0), ('turn', 0, 1), ('face', 1, 1), ('back', 0, 1), ('face', 0, 0), ('twirl', 0, 0)])


def dancers(T, P, p):
    """Two couples turn side by side, always with clear floor between them. The first steps on the first frame of each beat, the second on the next."""
    x0, x1, _ = P['door']
    for k, left in ((0, x0 + 1), (1, x1 - 11)):
        what, flip, more = DANCE[k][((p - k) // 2) % 16]
        rows = shorter(COUPLE[what]) if P['squeeze'] else COUPLE[what]
        T.sprite(rows, left + more, P['foot'] - 1, PAIRS[k], flip=flip)
        for ink, spots in ARMS[what]:
            for a, b in spots:
                T.dot(left + more + (10 - a if flip else a), P['foot'] - len(rows) + b, *PAIRS[k][ink])


# the band, seen over the dancers' heads: the fiddler (two bowings), the guitarist, the bass player (two leans)
BAND = {
    'fiddle': (['.hhh....', '.hhss..w', '.hses.w.', '..ssfw..', '.cCCwff.', '.ccwcccs', '.Ccsccc.', '.CCc....', '.ttt....', '.t.t....'],
               ['.hhh....', '.hhss...', '.hses...', '..ssf.w.', '.cCCfwf.', '.cccwccs', 'Cccwccc.', 'Ccwc....', '.Cst....', '.t.t....']),
    'guitar': (['..kkk...', '.kkkkk..', '..sse...', '..sss..n', '.cCCc.ns', 'cccccns.', 'cfffnc..', 'cffof...', '.ssf....', '.ttt....'],
               ['..kkk...', '.kkkkk..', '..sse...', '..sss..n', '.cCCc.ns', 'cccccns.', 'cfsfnc..', 'csfof...', '.fff....', '.ttt....']),
    'bass': (['..n.....', '..n.hhhh', '..nnsshh', '..n.essh', '..nscCcc', '.fffccc.', '.fffcCc.', '..fsscc.', '.ffff.t.', '.ffff.t.'],
             ['..n.....', '..n.....', '..n.hhhh', '..nnsshh', '..n.essh', '.ffscCcc', '.fffccc.', '..ffcCc.', '.ffss.t.', '.ffff.t.']),
}
PLAYERS = dict(fiddle=dict(h=('mt_bison', 4.2), s=('mt_skin', 6.6), e=('mt_skin', 2.4), c=('mt_bloom', 2.2), C=('mt_bloom', 4.2), f=('mt_plank', 5.6), w=('mt_steel', 1.0), t=('mt_steel', 2.0)),
               guitar=dict(k=('mt_bison', 2.4), s=('mt_skin', 5.6), e=('mt_skin', 1.0), c=('mt_denim', 1.8), C=('mt_denim', 4.4), f=('mt_plank', 6.6), o=('mt_bison', 1.4), n=('mt_plank', 2.2), t=('mt_steel', 2.6)),
               bass=dict(h=('mt_steel', 0.8), s=('mt_skin', 3.8), e=('mt_skin', 0.6), c=('mt_aqua', 2.2), C=('mt_aqua', 4.4), f=('mt_plank', 3.8), n=('mt_plank', 1.4), t=('mt_steel', 1.6)))


def band(T, P, p):
    x0, _, _ = P['door']
    for who, at, state in (('fiddle', 1, (p // 2) % 2), ('guitar', 9, ((p + 1) // 2) % 2), ('bass', 16, ((p - 1) // 4) % 2)):
        T.sprite(BAND[who][state], x0 + at, P['stage'] - 1, PLAYERS[who], light=1.2)                   # a step lighter than the dancers, so that they stand back


# ---- the pickups: invented shapes, no badge and no grille

TRUCKS = {
    # from behind and to one side, its nose to the right: r tailgate, t its top edge, c cab, G g glass, S the side, C its lit edges, K tyres, h hubs, b bumper, L a lamp that is off
    'near': ['..........ccccCC....', '.........cGGcGgC....', '.........cGGcGgCC...', '.........cGGcGGgC...', 'tttttTTTTccccCCCCCC.', 'rrrrrSSSSdSSSSSSSSCC', 'rrrrrSSSSdSSSSSSSSSC', 'rrrrrSSSSdSSSSSSSSSS', 'LrrrLSKKKSSSSSSKKKSS', 'bbbbbKKKKKSSSSKKKKKb', '.KK..KKhKK....KKhKK.', '......KKK......KKK..'],
    # its nose away and to the left, more of the side showing, two bales in its bed
    'other': ['....Cccccccc......', '...CgCGGGGGc......', '..CggCGGGGGcyyyyy.', '..CggCGGGGGcyYyyY.', 'CCCCCCcccccYyyyYy.', 'SSSSSSSSTttttttttt', 'SSSSSSSSSrrrrrrrrr', 'SSSSSSSSSrrrrrrrrr', 'SKKSSSSKKLrrrrrrrL', '.KK.SSKKKbbbbbbbbb', '......KKK......KK.', '.......KK......KK.'],
    # far off, side on
    'far': ['.....cccc.....', '....cGGcGc....', '....cGGcGc....', 'CCCCCCCCCitttt', 'SSSSSSSSSiSSSS', 'SKKSSSSSSSKKSS', '.KK.......KK..'],
}


def truck(T, kind, x, foot, ramp, tone, flip=False):
    """One parked pickup in its own paint: in the dark behind, with the hall's light along its side."""
    T.sprite(TRUCKS[kind], x, foot, dict(r=(ramp, tone), t=(ramp, tone + 1.4), i=('mt_steel', 1.0), c=(ramp, tone + 0.4), C=(ramp, tone + 3.0), S=(ramp, tone + 2.2), T=(ramp, tone + 3.4), G=('mt_steel', 2.4), g=('mt_steel', 4.6), y=('mt_butter', 4.6), Y=('mt_butter', 3.4),
                                             K=('mt_steel', 0.4), h=('mt_steel', 5.0), d=(ramp, tone + 0.6), b=('mt_steel', 5.6), L=('mt_red', 3.6)), flip=flip)


WHO = {   # someone behind the bed of the near pickup with both arms on its rail, seen from the shoulders up: k cap, h hair, s skin, e eye, j jacket, J its lit edge
    'rest': ['.kkk..', '.kkkk.', '.hse..', '.hss..', '.jjJ..', 'jjjJJ.', 'jjjsJs'],
    'nod': ['......', '.kkk..', '.kkkk.', '.hse..', '.jjJ..', 'jjjJJ.', 'jjjsJs'],
    'up': ['..kk..', '.kkkss', '.hhse.', '..ss..', '.jjJ..', 'jjjJJ.', 'jjjsJs'],
}
WEAR = dict(k=('mt_denim', 6.2), h=('mt_bison', 2.4), s=('mt_skin', 7.0), e=('mt_skin', 3.0), j=('mt_bloom', 2.6), J=('mt_bloom', 5.4))


def listener(T, P, p):
    """Nods to every second beat, then looks up at the stars for a while."""
    x, foot = P['listener']
    T.sprite(WHO['up' if 14 <= p < 24 else 'nod' if p % 4 in (1, 2) else 'rest'], x, foot, WEAR)


# ---- the two versions

PLAN = {
    True: dict(
        still=False, squeeze=False, sky=[(0, 0.8), (14, 1.6), (26, 2.9), (34, 4.7), (39, 6.9), (42, 9.2)],
        stars=((4, 5, 9.4), (9, 12, 5.0), (13, 3, 6.4), (2, 18, 7.0), (19, 8, 8.4), (24, 2, 5.2), (28, 11, 6.2), (33, 4, 9.8), (40, 8, 5.4), (44, 2, 7.2), (49, 12, 8.8), (53, 5, 5.0), (58, 9, 6.6), (61, 2, 9.0), (60, 17, 5.6),
               (7, 23, 8.2), (11, 28, 5.2), (3, 30, 6.0), (15, 17, 6.0), (62, 30, 7.0), (37, 1, 4.6), (22, 15, 4.8)),
        horizon=42, cx=37, half=23, eave=25, apex=13, foot=51, door=(25, 49, 28), stage=40, lamp=23, window=(18, 21), panes=(31, 41),
        trucks=(('far', -1, 46, 'mt_denim', 2.2, False), ('near', 0, 63, 'mt_aqua', 2.6, False), ('other', 46, 63, 'mt_red', 2.8, False)), listener=(2, 55)),
    False: dict(
        still=True, squeeze=True, sky=[(0, 1.0), (14, 2.0), (26, 3.2), (37, 4.8), (45, 7.4), (50, 9.6)],
        stars=((3, 4, 9.2), (7, 13, 5.4), (2, 21, 7.0), (5, 30, 8.4), (2, 38, 5.6), (58, 3, 6.4), (61, 9, 9.4), (57, 17, 5.4), (62, 24, 7.6), (59, 31, 6.2), (61, 39, 8.0), (22, 1, 6.0), (36, 0, 7.4), (47, 1, 5.2)),
        horizon=50, cx=32, half=23, eave=34, apex=28, foot=57, door=(20, 44, 37), stage=47, lamp=33, window=(18, 21), panes=(39, 49),
        trucks=(('near', 0, 63, 'mt_aqua', 2.6, False), ('other', 46, 63, 'mt_red', 2.8, False)), listener=(2, 55)),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    night(T, P)
    prairie(T, P, 0.5 * math.sin(2 * math.pi * p / BEATS))
    hall(T, P)
    room(T, P)
    uncross(T)                                                            # the still picture only: over moving figures it would eat pixels out of them
    twinkle(T, P, p)
    band(T, P, p)
    dancers(T, P, p)
    listener(T, P, p)
    for t in P['trucks']:
        truck(T, *t)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dance')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('mt_grange_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
