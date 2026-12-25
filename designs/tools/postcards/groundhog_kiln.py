"""groundhog-kiln: a night firing near Seagrove, North Carolina; a potter tips salt into the top of a long low brick kiln, a glow runs along its cracks and the flame at the chimney leaps; in the North Carolina series, for 4 April 2028.

The picture. Night over dark pines, with a warm haze low down. A brick vault, longer than high and half sunk in earth, runs from its fire mouth in front back to a square chimney with a flame standing out of it. The potter, with a long grey plait, a canvas apron and long leather gloves, stands on the bank behind the kiln, level with its crest, a crock of salt at her feet. On the left two helpers sit on upturned buckets before the woodpile: a man in a green jacket and a teenager in a blue hoodie. Finished jars stand in front on the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She tips the scoop over a hole in the crest, the salt falls in and a white puff comes out. Only then does the glow set out from the hole; it runs crack by crack along the kiln, reaches the chimney and climbs it, and the flame leaps to twice its height. She has lowered the scoop and turned round to watch. The man leans back from the light; the teenager does so one beat late, and so far that a foot leaves the ground.

How the loop closes. The flame sinks, the cracks cool in the order in which they lit, the two settle, and she turns back to the crock, dips the scoop, lifts it heaped and holds it over the hole. Nothing is lost: the crock is there to be dipped into, and salt goes in many times in one firing.

The face. Clock and date stand on the plain night with the light text pair. The chimney is at the right edge, so that the flame has the whole height beside the clock; nothing moves above row 28 between columns 10 and 54. On the art version everything stands five rows higher, with stars above and more of the yard in front.

Facts, each from a page that was read. The North Carolina Pottery Center: in a kiln of the Seagrove type table salt goes in through the fire mouth and through openings in the top of the arch, at about 2400 degrees Fahrenheit. The North Carolina State Historic Preservation Office, on such kilns in general: a fire mouth at one end and the chimney at the other; those for salt glaze in the east of the state were 16 to 20 feet long and 6 to 8 feet wide; flames stand high out of the chimney during a firing. An encyclopedia on the bucket of five gallons: 14 inches high, 12 across.

Sizes. The potter is 18 px for about 1.65 m, so 11 px to the metre. Kiln: 12 px high, 1.1 m; 40 px long with its chimney, 3.7 m, where a small one has 4.9 m: it runs away from us at a slant. Chimney: 21 px, 1.9 m. A bucket is 4 px high and 4 to 5 across, 0.36 m and a little over 0.4 m.

Where it departs from them. The chimney is narrower than the kiln; many are as wide. The glow in the cracks and its slow run are heightened; so is the time, for a salting takes far longer than ten seconds. The scoop is a long one, about 0.6 m from fist to lip. The bricks are drawn far too large, since a true one would be less than a pixel high. The crock stands nearer the hole than anyone would leave it.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'groundhog-kiln'
FRAMES, SPEED = 48, 200
META = {"title": "Firing Night", "category": "creative",
        "description": "Night near Seagrove, North Carolina. A long low brick kiln burns with a flame standing out of its chimney. The potter tips a scoop of salt in at the top, and a glow runs crack by crack along the bricks until the flame leaps up. The two helpers on their buckets lean back from the light, the younger one a beat late. "
                       "#northcarolina #pottery #kiln #night #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'nc_kilnnight': pk.make_ramp(['#0C0E22', '#1C1C3C', '#3C2E4E', '#7A464E', '#C47A50', '#F8D698']),
    'nc_kilnbrick': pk.make_ramp(['#1C1220', '#46242A', '#7E3E30', '#B8643C', '#E89E60', '#FFE0AC']),
    'nc_crackglow': pk.make_ramp(['#4A1016', '#9A2214', '#E2520E', '#FF9420', '#FFD468', '#FFF8D8']),
    'nc_saltflame': pk.make_ramp(['#5A1A34', '#B03E22', '#F07C1E', '#FFBC40', '#FFE696', '#FFFDEE']),
    'nc_boatplank': pk.make_ramp(['#4E2A24', '#8E5632', '#C88C4E', '#E8BC7C', '#F8E0B0', '#FFF8E2']),
    'nc_horsechestnut': pk.make_ramp(['#3A1A1A', '#7A361E', '#B85E2C', '#E08E4A', '#F8C488', '#FFF0D2']),
    'nc_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'nc_yard': pk.make_ramp(['#14121E', '#30242E', '#603C34', '#A0603A', '#DC9C60', '#FCE0B4']),
    'nc_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'nc_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nc_vat': pk.make_ramp(['#141C2C', '#38485E', '#647A90', '#98AEBC', '#CAD8DC', '#F8FAF4']),
    'nc_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nc_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nc_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nc_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nc_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nc_flour': pk.make_ramp(['#6A6284', '#A296A8', '#D2C4BE', '#ECE2D0', '#FAF4E4', '#FFFEF8']),
})
# drawn in quarter steps
FINE = ('nc_kilnnight',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan. All but the sky stands DY rows higher on the art version, which shows more of the ground before the kiln
DY = {False: 0, True: -5}
# the kiln, a brick vault pushed back from its front: the middle, half width, height and foot row of the near arch and of the far one
NEAR, FAR = (30, 7.4, 12.4, 59), (56, 6.6, 11.6, 55)
STACK = (55, 62, 34)                                                          # the chimney: first and last column, top row
PORT = 33                                                                     # the column of the hole the salt goes in at


def ramp(p, table):
    """A number that moves in straight lines through (pose, value) points."""
    return float(np.interp(p, *zip(*table)))


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def flare(p):
    """How far the flame has leapt, 0 to 1: it answers when the glow reaches the chimney."""
    return ramp(p, ((0, 0), (12, 0), (14, .3), (15, .55), (16, .8), (17, 1), (19, 1), (21, .8), (24, .45), (28, .1), (30, 0), (31, 0)))


def heat(p, x):
    """The glow in the cracks at column x, 0 to 1: it sets out from the hole when the salt is in and runs to the chimney, where it lasts longest."""
    came = p - 2 - (x - PORT) / 2.1
    return float(np.interp(came, (-.5, 1.5, 8, 15), (0, 1, .75, 0)))


# ---- the kiln
def vault():
    """For each pixel of the kiln how far back it lies (0 the near arch, 1 the far one) and its height along the arch in degrees (90: the crest)."""
    back, up = np.full((N, N), -1.0), np.zeros((N, N))
    for u in np.linspace(1, 0, 101):
        cx, a, h, foot = (n + (f - n) * u for n, f in zip(NEAR, FAR))
        i, j = np.abs(XX - cx) / a, np.maximum(0, foot - YY) / h
        on = (i ** 2.5 + j ** 2.5 <= 1) & (YY <= foot)
        back[on] = u
        up[on] = np.degrees(np.arctan2(foot - YY, XX - cx))[on]
    return back, up


BACK, UP = vault()
CREST = [int(np.nonzero(BACK[:, x] >= 0)[0].min()) if (BACK[:, x] >= 0).any() else 99 for x in range(N)]
# the cracks lie in the joints under the first and second course. One figure for each column from CRACK on: how many rows below the crest; a dot is a gap
CRACK = PORT + 1
FLUE = ((56, 47), (56, 46), (57, 45), (57, 44), (58, 43), (58, 42), (58, 41), (59, 40))
CRACKS = ('.222222.22222.222222', '...5555555.55555.55.')


def bricks(T, p, dy):
    """The kiln: courses that run along it, thin cracks with the glow that passes through them, the near arch with its fire mouth, and the holes along the top."""
    f = flare(p)
    K = Tones()
    K.put(BACK >= 0, 'nc_kilnbrick', whole(3.8 + 1.4 * np.clip((UP - 15) / 70, 0, 1) + .5 * f * (XX > 48), 2))
    for x in range(PORT + 1, N):                                              # short bricks in courses of three rows, each half a brick on; clearest near the arch
        fade = max(.7, 1.5 - .8 * (x - PORT) / 22)
        crest = CREST[min(55, x)]
        for y in range(crest, N):
            if BACK[y, x] > 0:
                k, j = divmod(y - crest, 3)
                at = x + 3 * (k % 2)
                low = j == 2 or at % 5 == 0
                K.step[y, x] += (-fade if low else .5 * fade * ((at // 5 + k) % 2)) + .4 * (k == 0)
    for row in CRACKS:
        for i, ch in enumerate(row):
            if ch != '.':
                x = CRACK + i
                y, h = CREST[x] + int(ch), heat(p, x)
                for v in (-1, 1):                                             # the bricks beside a crack take a little of its light
                    if K.names[K.name[y + v, x]] == 'nc_kilnbrick' and BACK[y + v, x] > 0:
                        K.step[y + v, x] = max(K.step[y + v, x], min(6, K.step[y + v, x] + 1.2 * h))
                K.dot(x, y, 'nc_crackglow', whole(np.array(2.6 + 4.6 * h), 2))
    # the near arch: a ring of eight bricks round the front, and in it the fire mouth with a flat floor and two burning slabs
    cx, a, h, foot = NEAR
    K.put(BACK == 0, 'nc_kilnbrick', np.where(np.digitize(UP, (25, 47, 67, 90, 113, 133, 155)) % 2, 6.0, 4.0))
    inner = ((np.abs(XX - cx) / (a - 2.2)) ** 2.5 + (np.maximum(0, foot - YY) / (h - 2.2)) ** 2.5 <= 1) & (BACK == 0)
    K.put(inner, 'nc_kilnbrick', 2.6)
    mouth = (((XX - cx) / 3.6) ** 2 + (np.maximum(0, foot - 4 - YY) / 4.4) ** 2 <= 1) & (YY <= foot - 2)
    lit = .5 * f + .8 * heat(p, PORT)
    K.put(mouth, 'nc_crackglow', whole(3.4 + 3.2 * np.clip((YY - foot + 8) / 6, 0, 1) - .5 * np.abs(XX - cx) / 2 + lit, 2))
    for x0, y0, n in ((28, foot - 3, 4),):
        for i in range(n):
            if mouth[y0, x0 + i]:
                K.dot(x0 + i, y0 - i // 2, 'nc_kilnbrick', 1.8)
    for x in (PORT, PORT + 7, PORT + 14):                                     # the holes in the crest: a dark brick lies over each but the one in use
        h = heat(p, x)
        for i in (0, 1):
            for j in (0, 1):
                K.dot(x + i, CREST[x] + j, *(('nc_crackglow', 3.4 + 4.4 * h) if x == PORT else ('nc_kilnbrick', 2.2)))
    for y, x in zip(*np.nonzero(K.name >= 0)):
        if 0 <= y + dy < N:
            T.dot(x, y + dy, K.names[K.name[y, x]], K.step[y, x])


def stack(T, p, dy):
    """The square chimney at the far end, a course of brick standing out round its top."""
    x0, x1, y0 = STACK
    f = flare(p)
    T.put(box(x0, y0 + dy, x1, 55 + dy), 'nc_kilnbrick', whole(3.8 + (.8 + .8 * f) * np.clip(1 - (YY - dy - y0) / 9, 0, 1), 2))
    for y in range(y0 + 3, 56):                                               # the same courses, fainter
        k, j = divmod(y - y0 - 3, 3)
        for x in range(x0, x1 + 1):
            at = x + 2 * (k % 2)
            T.step[y + dy, x] += -.8 if j == 2 or at % 4 == 3 else .4 * ((at // 4 + k) % 2)
    for x, y in FLUE:                                                         # the crack that carries the glow on up the chimney
        T.dot(x, y + dy, 'nc_crackglow', whole(np.array(2.6 + 4.6 * heat(p, 55 + (51 - y) * .5)), 2))
    T.put(box(x0 - 1, y0 + dy, x1 + 1, y0 + 1 + dy), 'nc_kilnbrick', 5.6 + .6 * f)
    T.put(box(x0 - 1, y0 + 2 + dy, x1 + 1, y0 + 2 + dy), 'nc_kilnbrick', 2.4)


def flame(T, p, dy):
    """The flame that stands out of the chimney: broad at the foot, a soft edge, a slow lean; tall when the salt has reached it."""
    top, cx = STACK[2] + dy, (STACK[0] + STACK[1]) / 2
    a = 2 * np.pi * p / BEATS
    h = 11 + 9.5 * flare(p) + 1.0 * np.sin(2 * a + 1)
    t = (top - YY) / h                                                        # 0 at the foot, 1 at the tip
    lean = 1.3 * np.sin(2 * a - 2.4 * t) * np.clip(t, 0, 1) - .6 * np.clip(t, 0, 1)
    wide = 3.7 * np.clip(1 - t, 0, 1) ** .7 * (.86 + .34 * np.sin(np.pi * np.clip(t * 1.6, 0, 1)))
    d = np.abs(XX - cx - lean) / np.maximum(.4, wide)
    on = (t > 0) & (t < 1) & (d <= 1) & (XX >= STACK[0])
    T.put(on, 'nc_saltflame', whole(3.4 + 4.6 * np.clip(1 - d, 0, 1) * (1.15 - .6 * t) + .6 * (t < .5), 1))
    b = (top - YY) / (h * (.62 + .08 * np.sin(a)))                             # a second, shorter tongue on the side away from the lean
    d = np.abs(XX - cx - 2.0 - .8 * np.sin(2 * a + 1 - 2 * b)) / np.maximum(.4, 1.9 * np.clip(1 - b, 0, 1) ** .7)
    T.put((b > .3) & (b < 1) & (d <= 1) & ~on, 'nc_saltflame', 3.4)


# ---- behind the kiln
def sky(T, p, art):
    """The night: ink above, embers of haze low down, a wide still glow round the chimney; only below the date does it move with the flame."""
    stops = ((0, .6), (16, 1.6), (26, 4.2), (32, 6.0), (41, 7.2)) if art else ((0, .8), (12, 1.6), (25, 3.0), (31, 5.4), (37, 6.8), (46, 7.2))
    dy = DY[art]
    s = np.interp(YY, *zip(*stops))
    d = np.hypot((XX - 58) * .8, YY - 30 - dy)
    f = flare(p)
    moves = 1.0 if art else np.where(XX > 54, 1.0, np.clip((YY - 27) / 7, 0, 1))
    glow = (1.0 + .9 * f * moves) * np.clip(1 - d / 22, 0, 1)
    T.put(YY >= 0, 'nc_kilnnight', whole(s + glow * 1.6 - .9 * np.clip((24 - XX) / 24, 0, 1) * (YY > 27 + dy), 4))


STARS = ((6, 5, 6), (17, 11, 5), (27, 4, 6), (38, 9, 5), (45, 3, 6), (9, 18, 5), (31, 17, 5))


def pines(T, dy):
    """Pines far behind on the left, one dark mass with an uneven top that sinks toward the kiln."""
    for cx, top, w in ((2, 31, 5), (9, 35, 4), (15, 32, 5), (23, 37, 5), (29, 40, 4)):
        for y in range(top + dy, 50 + dy):
            r = (y - top - dy) * .34 + .3 + 1.1 * ((y - top - dy) % 4 == 3) - .5 * ((y - top - dy) % 4 == 0)
            T.put((YY == y) & (np.abs(XX - cx) <= min(w, r)), 'nc_kilnnight', 3.0)


def ground(T, p, dy):
    """The ground: the bank behind the kiln, level with its crest, and the trodden yard before it, lit from the fire mouth."""
    f = flare(p)
    for x in range(N):                                                        # the bank
        top = (46 + round(1.4 * float(vn(x / 9.0, 0, 1.0, 12)) - .4)) if x < 23 else CREST[min(55, max(PORT - 2, x))] - 1
        T.put((XX == x) & (YY >= top + dy), 'nc_yard', 2.4 if x < 23 else 1.6)
        T.put((XX == x) & (YY == top + dy), 'nc_yard', 3.2)
    d = np.hypot((XX - 29) * .6, (YY - dy - 60) * 1.2)
    s = 2.0 + .9 * np.clip((24 - XX) / 8, 0, 1) + (3.4 + .6 * f + .5 * heat(p, PORT)) * np.clip(1 - d / 17, 0, 1) + .4 * (vn(XX / 7.0, YY / 1.5, 1.0, 3) > .62)
    T.put(YY >= 48 + dy, 'nc_yard', whole(s, 2))


def heaped(T, dy):
    """The earth against the kiln's side, its edge uneven, with a few tufts."""
    for x in range(38, N):
        top = 58 - round((x - 38) * .14 + 1.2 * float(vn(x / 5.0, 0, 1.0, 21)))
        T.put((XX == x) & (YY >= top + dy) & (YY <= 60 + dy), 'nc_yard', whole(2.0 + .4 * (vn(XX / 5.0, YY / 1.5, 1.0, 8) > .55), 2))
        T.dot(x, top + dy, 'nc_yard', 3.0)


LOG = {5: ['.bbb.', 'bwWWb', 'bwwWb', 'cwwwb', '.ccb.'], 4: ['.bb.', 'bwWb', 'cwwb', '.cb.']}
WOOD = ((0, 45, 5), (5, 45, 5), (10, 45, 4), (14, 45, 5), (2, 41, 5), (7, 41, 5), (12, 41, 5), (0, 37, 4), (4, 37, 5), (9, 37, 4), (6, 33, 4))


def woodpile(T, dy):
    """The woodpile: round ends of pine, unlike in size and tone, each row lying in the hollows of the one below."""
    for k, (x, y, n) in enumerate(WOOD):
        s = 5.0 - .6 * (k * 2 % 3)
        T.sprite(LOG[n], x, y + dy, dict(b=('nc_haywood', 2.8), c=('nc_haywood', 1.2), w=('nc_boatplank', s - .8), W=('nc_boatplank', s)))


JAR = {'tall': ['.GGgd.', '..od..', 'hGGgdh', 'GGgggd', 'GGgggd', 'GGgggd', '.Gggd.'], 'low': ['GGGggd', '.oood.', 'GGgggd', 'GGgggd', 'gggggd']}


def jars(T, dy, art):
    """Salt-glazed jars from an earlier firing, wide at the mouth, an ear on each shoulder."""
    C = dict(o=('nc_steel', 3.4), O=('nc_steel', 1.6), g=('nc_vat', 4.2), G=('nc_vat', 5.6), d=('nc_vat', 2.6), h=('nc_vat', 3.4))
    for how, x, y in (('low', 49, 62), ('tall', 57, 62)) if not art else (('low', 49, 66), ('tall', 57, 65)):
        T.sprite(JAR[how], x, y + dy, C)


# ---- limbs: two bones of one length each, the joint found from both ends
ARM, REST = 3.0, 2.7                                                          # each half of the potter's arm, and of a helper's


def joint(a, c, bone, side):
    """The elbow between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    d = d or 1
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def limb(T, a, c, bone, side, upper, lower):
    """An arm from shoulder a to hand c: the upper arm in one cloth, the forearm in another."""
    b = joint(a, c, bone, side)
    for q in stroke(b, c):
        T.dot(*q, *lower)
    for q in stroke(a, b):
        T.dot(*q, *upper)


# ---- the people, each drawn facing right on a sheet of its own round column X0, its feet on row Y0, then set down either way round
X0, Y0 = 32, 40


def ink(skin, hair, top, legs, light=0.0):
    """h hair, H lit hair, s skin, n nose, m mouth, e eye, d shut eye, w top, W lit, v shade, j trousers, J the far leg, k shoe, a apron, A lit, t its tie, b bucket, B lit, c its rim. light: how much the flame adds in front."""
    return dict(h=hair, H=(hair[0], hair[1] + 1.2), s=(skin[0], skin[1] + light), n=(skin[0], skin[1] + light), m=(skin[0], skin[1] - .8 + light), e=('nc_hair', 0), d=(skin[0], skin[1] - 2.2), w=top, W=(top[0], top[1] + 1.2 + light),
                v=(top[0], top[1] - 1.2), j=legs, J=(legs[0], legs[1] - 1.4), k=('nc_haywood', 1.6), a=('nc_paint_cream', 5.0), A=('nc_paint_cream', 5.8), t=('nc_paint_cream', 3.4),
                b=('nc_vat', 5.4), B=('nc_vat', 7.4), c=('nc_vat', 3.4))


WHO = {'potter': (('nc_skinlight', 6.0), ('nc_hair', 8.4), ('nc_cloth_plum', 4.6), ('nc_denim', 2.4)),
       'man': (('nc_skinbrown', 5.6), ('nc_hair', .4), ('nc_cloth_green', 4.6), ('nc_haywood', 5.0)),
       'teen': (('nc_skinlight', 6.0), ('nc_horsechestnut', 3.0), ('nc_paint_blue', 4.6), ('nc_denim', 4.4))}
HEAD = {'potter': ['.hhHh.', 'hhhHH.', 'hhhss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],
        'man': ['.hhhh.', 'hhhhhh', 'hhsss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],
        'teen': ['.hHhh.', 'hhhhHh', 'HhhsH.', 'hhses.', 'hHsssn', '.smms.', '.ssss.']}
GLOVE = ('nc_paint_yellow', 4.4)
BODY = ['.wwt.', 'vwwtA', 'vwwaA', 'vwwaA', 'tttaA', 'jaaaA', 'jaaaA', 'jaaaA', 'jjaaA', 'jj.J.', 'jj.J.', 'kk.kk']
SCOOP = 4.6                                                                   # from the fist to the middle of the scoop's bowl


def potter(T, lean=0, near=(5.0, -8.7), bowl=(9.0, -6.4), tip=False, salt=0, light=0.0, nod=0):
    """The potter, 18 px, facing right on the sheet. lean: how far the shoulders are ahead of the feet; near: the hand with the scoop; bowl: the middle of its bowl; salt: how full it is, 0 to 2; tip: its front hangs a row lower."""
    C = ink(*WHO['potter'], light)
    P = lambda q: (X0 + q[0], Y0 + q[1])
    if abs(np.hypot(bowl[0] - near[0], bowl[1] - near[1]) - SCOOP) > .35:
        raise ValueError(f'the scoop is {np.hypot(bowl[0] - near[0], bowl[1] - near[1]):.2f} px long, not {SCOOP}')
    top = -11
    far = (-4.0, -5.2)                                                        # the far arm hangs behind her back, its elbow out behind, the glove clear of the skirt
    limb(T, P((lean - 1.6, top + 1.2)), P(far), ARM, 1, (C['w'][0], C['w'][1] - .6), (GLOVE[0], GLOVE[1] - 1.0))
    for i in (0, -1):
        T.dot(X0 + round(far[0]) + i, Y0 + round(far[1]), GLOVE[0], GLOVE[1] - 1.0)
    for j, row in enumerate(BODY):
        T.sprite([row], X0 - 2 + int(round(lean * max(0, 5 - j) / 5)), Y0 + top + j, C)
    T.sprite(HEAD['potter'], X0 + lean - 2, Y0 + top - 1 + nod, C)
    for w in range(6):                                                        # the plait down her back
        T.dot(X0 + lean - 3, Y0 + top - 4 + w + nod, 'nc_hair', 8.0 if w % 2 else 6.8)
    x, y = (int(np.floor(v + .5)) for v in P(bowl))
    for q in stroke(P(near), (x - 1, y - 1)):
        T.dot(*q, 'nc_steel', 6.0)
    for i, j in ((-1, -1), (0, -1), (0, 0), (1, 0)) if tip else ((-1, -1), (-1, 0), (0, 0), (1, 0)):
        T.dot(x + i, y + j, 'nc_steel', 7.6)
    for i, j in ((), ((1, -1), (0, -2)), ((0, -1), (1, -1), (0, -2)))[salt]:
        T.dot(x + i, y + j, 'nc_flour', 9.0)
    limb(T, P((lean + .2, top + 1.0)), P(near), ARM, 1, C['W'], GLOVE)
    x, y = (int(np.floor(v + .5)) for v in P(near))
    for i, j in ((0, 0), (0, -1), (1, 0), (1, -1), (0, 1)):                   # the fist round the handle, wider than the wrist
        T.dot(x + i, y + j, GLOVE[0], GLOVE[1] + (.8 if j < 0 else 0))


SEAT = ['.bBBb', '.bbBb', 'bbbBb', 'ccccc']


def helper(T, who, lean=0, light=0.0, toes=0):
    """A helper seated on an upturned bucket, facing right; lean: how many columns the head has gone back; toes: the near foot lifted by a row."""
    C = ink(*WHO[who], light)
    P = lambda q: (X0 + q[0], Y0 + q[1])
    T.sprite(SEAT, X0 - 1, Y0, C)
    T.sprite(['..J', '..J', '..J', '..J'], X0 + 5, Y0 - 1, C)          # the far leg
    T.sprite(['kk'], X0 + 7, Y0, C)
    for j, row in enumerate(['vwwW', 'vwwW', 'vwwW', 'vwwW']):
        T.sprite([row], X0 - int(round(lean * (4 - j) / 4)), Y0 - 7 + j, C)
    T.sprite(['jjjjjj', '...jjj'], X0 + 1, Y0 - 3, C)
    T.sprite(['jj', 'jj', 'jj', 'kkk'] if not toes else ['jj', 'jj', 'jkk', 'kk.'], X0 + 5, Y0 - (0 if not toes else 1), C)
    T.sprite(HEAD[who], X0 - 1 - lean, Y0 - 8, C)
    hand = (5.6 - (lean > 1), -5.2)                                          # leaning far back it slides up the thigh a little
    limb(T, P((1.6 - .7 * lean, -6.6)), P(hand), REST, 1, C['W'], C['W'])
    for i, j in ((0, 0), (1, 0), (2, 1)):                                     # the hand lies on the knee
        T.dot(X0 + 5 - (lean > 1) + i, Y0 - 5 + j, *C['s'])


def place(B, L, cx, foot, d=1):
    """Set a sheet down: its middle column on cx, its foot row on foot, facing right (d 1) or left (-1)."""
    for y, x in zip(*np.nonzero(L.name >= 0)):
        u, w = cx + d * (x - X0), foot + y - Y0
        if 0 <= u < N and 0 <= w < N:
            B.dot(u, w, L.names[L.name[y, x]], L.step[y, x])


# ---- who does what, pose by pose. The potter: the state and the way she faces
POSES = dict(tip=dict(lean=1, tip=True, salt=1), empty=dict(lean=1, tip=True), back=dict(near=(3.9, -8.4), bowl=(7.5, -5.5)), watch=dict(near=(3.6, -8.6), bowl=(7.3, -5.8)),
             over=dict(lean=1, near=(4.4, -8.8), bowl=(7.4, -5.3)), dip=dict(lean=1, near=(4.6, -6.8), bowl=(6.2, -2.5), nod=1),
             lift=dict(near=(4.4, -8.6), bowl=(8.9, -7.6), salt=2), carry=dict(lean=1, near=(5.0, -8.8), bowl=(9.5, -7.8), salt=2))
POTTER = {0: ('tip', -1), 2: ('empty', -1), 4: ('back', -1), 9: ('watch', 1), 23: ('back', -1), 25: ('over', -1), 26: ('dip', -1), 28: ('lift', -1), 30: ('carry', -1)}
MAN = {0: (0, 0), 15: (1, 0), 25: (0, 0)}                                     # lean and lifted toes
TEEN = {0: (0, 0), 17: (1, 0), 18: (2, 1), 23: (1, 0), 27: (0, 0)}
AT, FEET = 44, 46                                                             # the potter's column and the row she stands on


PUFFS = (['.oo', 'aoo'], ['.oo.', 'oooa', '.aoo'], ['oo..', 'ooa.', '.aoa', '..a.'], ['oa..', 'ao..', '..a.'])


def salt(T, p, dy):
    """The salt: it leaves the scoop, falls in at the hole, and a white puff comes out as it turns to vapour."""
    y0 = FEET - 4 + dy
    for y in {0: (40, 41), 1: (43, 44)}.get(p, ()):
        T.dot(PORT, y + dy, 'nc_flour', 7.4)
    for k, puff in enumerate(PUFFS):
        if p == 2 + k:
            T.sprite(puff, PORT - 1 - (0, 2, 4, 5)[k], y0 + 3 - k - (k > 1), dict(o=('nc_paint_cream', 9.4 - 1.3 * k), a=('nc_paint_cream', 7.0 - .9 * k)))


def crock(T, dy):
    """The crock with the salt, on the bank before her feet."""
    T.sprite(['WwWW', 'oOOo', 'dgGg', 'dggg'], AT - 7, FEET + dy, dict(W=('nc_flour', 9.0), w=('nc_flour', 7.4), o=('nc_steel', 4.0), O=('nc_steel', 6.0), g=('nc_steel', 5.0), G=('nc_steel', 7.0), d=('nc_steel', 3.0)))


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    dy = DY[art]
    T = Tones()
    f = flare(p)
    sky(T, p, art)
    if art:
        for x, y, s in STARS:
            T.dot(x, y, 'nc_kilnnight', s)
    pines(T, dy)
    ground(T, p, dy)
    woodpile(T, dy)
    flame(T, p, dy)
    stack(T, p, dy)
    how, d = at_pose(POTTER, p)
    if how != 'dip':
        crock(T, dy)
    L = Tones()
    potter(L, light=.8 * f if d > 0 else 0, **POSES[how])
    place(T, L, AT, FEET + dy, d)
    if how == 'dip':                                                          # the bowl goes down into the salt
        crock(T, dy)
    bricks(T, p, dy)
    salt(T, p, dy)
    heaped(T, dy)
    jars(T, dy, art)
    for who, table, x, foot in (('man', MAN, 2, 61), ('teen', TEEN, 13, 62)):
        lean, toes = at_pose(table, p)
        L = Tones()
        helper(L, who, lean, .8 * f, toes)
        place(T, L, x, foot + dy)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night')


if __name__ == '__main__':
    walls = {'the night behind the clock': [(0, pk.shade('nc_kilnnight', .8)), (12, pk.shade('nc_kilnnight', 1.6)), (25, pk.shade('nc_kilnnight', 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
