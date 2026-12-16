"""cambridge-bay-first-aurora: the first green aurora of the season over a small harbour town, for the Nunavut series on a 64x64 LED panel.

The picture. A clear night in the middle of August, when the nights at Cambridge Bay have only just turned dark: a band of fading peach still lies along the flat horizon. One long curtain of green light hangs across the sky. It follows a
single bending line, doubles back on itself in soft folds, is brightest along its lower edge and wears away upward in fine upright rays. Below stands a small town on a low level shore: plain boxy houses on short legs, dim reds, blues and
ochres, warm windows in ones and twos, one street lamp. On the still harbour a sailing boat lies at a round mooring buoy, her sail stowed along a boom that slopes to the stern. Green and gold light lies on the water in broken level pieces. Two
neighbours stand on the near bank and look up, one pointing. The town is invented from what such harbours have in common.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A fold of light travels slowly along the curtain from one side to the other, brightening as it goes and thinning out behind, and the light on the water follows it.
One house window goes warm and later dims. The boat swings a pixel on her mooring and back. The curtain is in its first shape again when the loop ends.

The face. The clock has plain night sky. The curtain hangs tall in the side column on the right and runs away low under the date into the distance on the left. Nothing at x 10-54 above row 28 changes.

The nu_ ramps, Tones and the helpers down to `along` are the opener's (narwhal_sound.py)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cambridge-bay-first-aurora'
FRAMES, SPEED = 48, 200
META = {"title": "First Aurora", "category": "nature",
        "description": "The first green aurora of the season ripples over a small harbour town in Nunavut: warm windows, a sailing boat on her mooring, two neighbours looking up. #nunavut #aurora #pixelart"}
# the series' light pair, for dusk and night: a clock in cotton white and a date in low-sun amber
TEXT = ('#F6FAFF', '#FFD084')
SKY = 'nu_cambridge_sky'
SAFE_SKY = 4.4                        # the highest step of that sky that may lie behind the text

# The series' ramps this picture uses (the opener's), and its own, nu_cambridge_*: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the sky an hour after the first real dusk: night blue (0-2), royal blue (3-4), steel blue (5-6), dusty rose (7-8), peach (9-10)
    SKY: pk.make_ramp(['#0B1748', '#12306E', '#1E4C92', '#5C76B4', '#C08FA8', '#F6B084']),
    # the curtain, laid over that sky: deep teal (0-1), sea green (2-3), soft green (4-6), pale green (7-8), green white (9-10)
    'nu_cambridge_curtain': pk.make_ramp(['#0E4470', '#107A78', '#22AC76', '#54D884', '#A6F4A4', '#F0FFD0']),
    # the harbour under it: ink blue (0-1), night blue (2-3), teal (4-5), green (6-7), pale green (8-10)
    'nu_cambridge_water': pk.make_ramp(['#081A48', '#0E3468', '#125C7C', '#229A7C', '#66D88C', '#CFF8B8']),
    # lamp and window light on that water: night blue (0-1), plum (2-3), copper (4-5), amber (6-7), cream (8-10)
    'nu_cambridge_gold': pk.make_ramp(['#0E2A5C', '#543A68', '#A85C50', '#EE9A48', '#FFD47C', '#FFF2C4']),
    # the flat ground at night: ink (0-1), slate blue (2-3), grey green (4-5), lamplit straw (6-8), cream (9-10)
    'nu_cambridge_ground': pk.make_ramp(['#0C1440', '#1C2C58', '#385468', '#8A7A5C', '#E0B468', '#FFE8A8']),
    # red house paint: plum (0-1), deep red (2-3), red (4-5), warm red (6-7), coral edge (8-10)
    'nu_house_red': pk.make_ramp(['#3A1242', '#7E1C40', '#C42E38', '#EC5840', '#FF9A70', '#FFE0BC']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # blue house paint: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'nu_house_blue': pk.make_ramp(['#12205C', '#20469A', '#3A78CC', '#70AAE4', '#B4D8F2', '#FFF4DC']),
    # green house paint: ink green (0-1), deep green (2-3), green (4-5), fresh green (6-7), pale (8-10)
    'nu_house_green': pk.make_ramp(['#0E2E50', '#14605C', '#2C9268', '#72BE7C', '#C0E09A', '#FFF8C8']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # lit windows, lamps, and what stands in their light: night violet (0-1), plum (2-3), brick (4), orange (5-6), honey (7-8), cream (9-10)
    'nu_window': pk.make_ramp(['#1A2260', '#5A2E68', '#B8544E', '#FF9C42', '#FFD674', '#FFF8DA']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets, life jackets, forklifts in orange: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'nu_orange': pk.make_ramp(['#4A1840', '#A4343A', '#EE622E', '#FF9844', '#FFC888', '#FFF0D6']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jackets in plum and lilac: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nu_plum': pk.make_ramp(['#24165A', '#522E86', '#8854B4', '#BA90D6', '#E4C8EC', '#FFF4F8']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
})
FINE = (SKY, 'nu_cambridge_curtain')          # ramps laid in quarter steps; the others in half steps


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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the curtain

RAYS = 5                              # the seed of its fine rays, chosen by eye


def curtain(path, p, clear=None):
    """The northern lights at the pose p. path: the hem, hand-laid from far to near as (column, row, rows the rays reach up, strength, how freely it moves from 0 to 1) points; it may double back on itself, and where it does the light adds up, as in a real fold. The rays belong
    to the curtain and move only as it moves. A fold of light travels from the path's start to its end once a loop: it pushes the hem out and back, brightens the rays by four fifths and lifts them, and is off both ends at the first pose. clear: the part of the sky left plain for the text.
    Returns the light in each pixel (0 to about 1.5), and that of the thin violet hem under it."""
    P = along(path, 40)
    way = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), 1.6 * np.diff(P[:, 1])))])
    s = np.arange(0, way[-1], 0.125)
    x, hem, reach, much, free = (np.interp(s, way, P[:, i]) for i in range(5))
    u = s / way[-1]
    d = (u - (-0.24 + 1.48 * p / BEATS)) / 0.085
    wave = free * np.exp(-d ** 2)
    size = reach / 16
    x = x + 5.0 * size * d * wave                                     # the fold opens the curtain ahead of it and gathers it behind
    hem = hem + 2.2 * size * wave
    much = much * (1 + 0.8 * wave - 0.32 * free * np.exp(-((d + 2.7) / 1.7) ** 2))
    real = np.concatenate([[0], np.cumsum(0.125 * 16 / np.maximum(reach[1:], 8))])   # length along the curtain itself: its far part is drawn smaller, rays and all
    fine, broad = vn(real, 0 * s, 1.6, RAYS), vn(real, 0 * s, 5.6, RAYS + 1)
    reach = reach * (0.78 + 0.3 * broad + 0.4 * (fine - 0.5)) * (1 + 0.25 * wave)
    much = much * (0.50 + 0.55 * fine + 0.45 * broad)
    rows = np.arange(N)[:, None] + 0.0
    v = (hem - rows) / reach
    up = np.where(v >= 0, np.exp(-2.3 * np.clip(v, 0, 9)) * np.clip(1.15 - v, 0, 1) ** 0.8, np.clip(1 - (rows - hem), 0, 1))
    low = np.clip(1 - np.abs(rows - hem - 1.3) / 1.4, 0, 1)
    light, violet = np.zeros((N, N + 2)), np.zeros((N, N + 2))
    c = np.floor(x - 0.5).astype(int)
    f = x - 0.5 - c
    for col, w in ((c, 1 - f), (c + 1, f)):
        on = (col >= 0) & (col < N)
        for k in np.nonzero(on)[0]:
            light[:, col[k]] += up[:, k] * much[k] * w[k] * 0.125
            violet[:, col[k]] += low[:, k] * much[k] * w[k] * 0.125
    light, violet = light[:, :N], violet[:, :N]
    if clear:                                                               # plain sky round the clock and date: (first column, last column, last row)
        a, b, low = clear
        keep = np.maximum(np.clip((YY - low) / 2.5, 0, 1), np.clip(np.maximum(a - XX, XX - b) / 2.5, 0, 1))
        light, violet = light * keep, violet * keep
    return light, violet


def lit(im, sky, light, violet, most=8.2):
    """Lay the curtain over the sky's pixels `sky` of the picture im: its tone climbs the curtain's own ramp as the light adds up, in half steps, and the thinnest light lets the sky through."""
    s = np.round(2 * most * (1 - np.exp(-1.25 * light))) / 2
    a = np.clip(s / 2.5, 0, 1)[..., None]
    h = (np.round(8 * np.clip(0.55 * violet - 0.45 * light, 0, 0.42)) / 8)[..., None]
    c = im * (1 - a) + colours('nu_cambridge_curtain', s) * a
    c = c * (1 - h) + np.array([116., 78., 176.]) * h
    im[sky] = c[sky]


# ---- the town

def cabin(T, x, foot, wide, tall, paint, roof='flat', panes=(), side=2, light=0.0, flip=False):
    """A plain boxy northern house at night on short legs: a dim front `wide` px by `tall`, a darker end wall `side` px wide on the right (flip: on the left), a low roof that jutts 1 px. roof: flat (one row), low (two rows, the long side of a
    shallow pitch), gable (the broad end of one). panes: warm windows as (column, row, width, height, step), counted from the front's top left corner."""
    top = foot - tall                                                       # the legs take the last row
    a, b = (x - side, x) if flip else (x + wide, x + wide + side)
    T.put((XX >= x) & (XX < x + wide) & (YY >= top) & (YY < foot), paint, 2.7 + light - 0.5 * (YY == foot - 1))
    T.put((XX >= a) & (XX < b) & (YY >= top) & (YY < foot), paint, 1.0 + light)
    l, r = min(x, a), max(x + wide, b) - 1
    T.put((XX >= l - 1) & (XX <= r + 1) & (YY == top - 1), 'nu_steel', 4.5 + light)
    if roof == 'low':
        T.put((XX >= l + 1) & (XX <= r - 1) & (YY == top - 2), 'nu_steel', 5.0 + light)
    if roof == 'gable':
        T.put((XX >= x + 1) & (XX <= x + wide - 2) & (YY == top - 1), paint, 2.7 + light)
        T.put((XX >= x + 1) & (XX <= x + wide - 2) & (YY == top - 2), 'nu_steel', 4.5 + light)
    T.put((XX >= l) & (XX <= r) & (YY == foot), 'nu_cambridge_ground', 0.4)
    for c in range(l, r + 1, 3):
        T.dot(c, foot, 'nu_steel', 3.0)
    for c, j, w, h, step in panes:
        for i in range(w):
            for k in range(h):
                T.dot(x + c + i, top + j + k, 'nu_window', step - 0.9 * (k > 0))


# the sailing boat, bow to the right: W hull in the green light, w its softer side, b the dark line at the water, c cabin, o its lit port, m the sail stowed along the boom under its blue cover
BOAT = ['....mmm.......',
        '.mmmm.........',
        'm..ccccccc....',
        '..ccoocccc..WW',
        'WWWWWWWWWWWWW.',
        '.wwwwwwwwwww..',
        '..bbbbbbbbb...']
BOAT_INK = dict(W=('nu_white', 6.4), w=('nu_white', 3.4), b=('nu_steel', 0.8), c=('nu_white', 4.4), o=('nu_window', 8.0), m=('nu_house_blue', 4.6))


def sailing_boat(T, x, water, mast=15):
    """She lies on the row `water`, her left column at x: a bare mast that leans a little aft, no spreaders, a boom on its after side only that slopes to the stern, and one thin stay to the bow."""
    T.sprite(BOAT, x, water, BOAT_INK)
    deck = water - 3
    for j in range(mast):
        T.dot(x + 8 - math.floor(3.0 * j / mast), deck - 1 - j, 'nu_white', 5.6)


PEOPLE = {
    # seen a little from behind, heads tipped back to the sky; h hair, n and q knitted hats, s skin, j and k jacket and its shaded side, t trousers, u boots
    'point': ['.qqq....', 'qqqqs..s', '.hhs.jj.', '.jjjjj..', 'kjjj....', 'kjjj....', 'kjjj....', '.ttt....', '.t.t....', '.u.u....'],
    'look': ['.nnn.', 'nnnns', '.hsss', '.ccc.', 'dcccc', 'dcccc', 'dccc.', '.ttt.', '.t.t.', '.u.u.']}
PEOPLE_INK = dict(q=('nu_teal', 5.0), h=('nu_hair', 3.0), n=('nu_orange', 4.6), s=('nu_skin', 6.4), j=('nu_house_yellow', 5.2), k=('nu_house_yellow', 2.6), c=('nu_house_blue', 5.6), d=('nu_house_blue', 3.4), t=('nu_denim', 3.0), u=('nu_steel', 1.4))


# ---- the water

def in_box(x, y, boxes):
    return any(a <= x <= b and c <= y <= d for a, b, c, d in boxes)


def harbour(T, top, light, calm, seed=4):
    """Still night water below the row `top`: level bands, deeper toward us, with the curtain's light on it in broken level pieces on every second row. light: the curtain's, whose brightness over each part of the water follows it; calm: boxes (first column, last column, first row, last row) of plain dark water behind the people's heads, round the buoy and behind the mast, where a level light would make a cross."""
    t = (YY - top) / (N - top)
    n = vn(XX / 9.0, YY * 1.1, 1.0, seed)
    T.put(YY >= top, 'nu_cambridge_water', whole(2.6 - 1.4 * t + 0.5 * (n > 0.72) - 0.5 * (n < 0.22), 2))
    over = np.convolve(np.pad(light.sum(0), 4, mode='edge'), np.ones(9) / 9, mode='valid')
    for y in range(top + 1, N, 2):
        u = (y - top) / (N - top)
        x, i = -int(6 * _hash(float(y), 2.0, seed)), 0
        while x < N:
            long = 2 + int((3 + 6 * u) * _hash(float(y), float(i), seed + 1) ** 1.5 * 1.4)
            gap = 2 + int((3 + 5 * u) * _hash(float(y), float(i), seed + 2))
            a, b = max(x, 0), min(x + long, N)
            if b > a and _hash(float(y), float(i), seed + 5) > 0.15:
                s = 1.9 + 6.4 * (1 - math.exp(-(over[a:b].mean() / 7.0) ** 1.6)) * (1.0 - 0.5 * u) * (0.45 + 0.75 * _hash(float(y), float(i), seed + 3))
                for c in range(max(a - 1, 0), min(b + 1, N)):
                    if in_box(c, y, calm):
                        continue
                    T.dot(c, y, 'nu_cambridge_water', whole(s - (1.6 if c < a or c >= b else 0), 2))
            x, i = x + long + gap, i + 1


def gold(T, x, top, deep, warm, calm):
    """The light of one window or lamp on that water: level pieces on every second row below `top`, narrow and bright first, then wider, dimmer and a little out of line."""
    for j in range(1, deep if warm > 3 else 0, 2):
        u = j / deep
        long = 1 + int(round(0.6 + 1.6 * _hash(float(j), float(x), 5)))
        at = x - long // 2 + int(round(2.4 * u * (_hash(float(j), 7.0 + x, 5) - 0.5)))
        for i in range(long):
            if 0 <= at + i < N and not in_box(at + i, top + j, calm):
                T.dot(at + i, top + j, 'nu_cambridge_gold', whole(warm * (1 - 0.5 * u), 2))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (14, 2.2), (25, 3.8), (31, 5.4), (36, 7.2), (40, 9.2)],
        hem=((-8, 26, 12, .55, 1), (3, 27.6, 12, .7, 1), (12, 28, 13, .8, 1), (20, 28.6, 13, 1, 1), (29, 27, 14, 1.05, 1), (35, 24.4, 15, .9, 1), (33, 21.6, 15, .75, 1), (26, 19.4, 16, .8, 1), (24, 17, 16, .85, 1), (29, 15, 16, .95, 1), (40, 15.6, 17, 1.05, 1),
             (51, 19, 19, 1.1, 1), (60, 18.5, 19, 1, 1), (72, 12, 17, .9, 1)), clear=None,
        stars=((6, 5, 8), (14, 11, 6.5), (3, 14, 6), (19, 4, 6.5), (44, 24, 6.5), (58, 27, 6), (10, 1, 6)),
        ground=41, back=42, front=44, water=46, tall=5, boat=(38, 53), people=(8, 61),
        bank=((-1, 57.6), (10, 57.8), (22, 58.6), (34, 60.6), (44, 63.6))),
    False: dict(
        sky=[(0, 1.0), (14, 2.2), (25, 3.8), (33, 5.2), (39, 7.2), (43, 9.2)],
        hem=((-8, 32, 13, .6, 1), (4, 34, 12, .7, 1), (14, 34.4, 10, .75, 1), (28, 35.4, 10, .9, 1), (40, 34.6, 10, 1, .9), (50, 32.4, 12, 1, .6), (56, 30, 15, .95, .5), (55, 27.2, 17, .75, .2), (50, 25.4, 19, .8, 0), (49, 23, 20, .85, 0),
             (53, 21.6, 21, .95, .2), (60, 23, 22, 1.05, .8), (72, 18, 21, .95, 1)), clear=(16.5, 46.5, 24.5),
        stars=((6, 5, 8), (12, 12, 6.5), (3, 17, 6), (14, 2, 6)),
        ground=44, back=45, front=47, water=49, tall=4, boat=(38, 56), people=(8, 62),
        bank=((-1, 59), (10, 59.2), (22, 60), (32, 61.6), (40, 64))),
}


def window(p):
    """How warm the one changing window is, 0 to 1: it comes on over five poses and dims over seven."""
    return float(ease((p - 6) / 5) * (1 - ease((p - 21) / 7)))


def town(T, P, p):
    g, b, f = P['ground'], P['back'], P['front']
    T.put((YY >= g) & (YY < P['water']), 'nu_cambridge_ground', whole(1.6 + 0.8 * (vn(XX / 3.0, YY * 1.4, 1.0, 3) > 0.55), 1))
    T.put((YY == P['water'] - 1), 'nu_cambridge_ground', 0.6)
    h = P['tall']
    for x, wide, paint, roof, panes, light in ((6, 3, 'nu_house_green', 'flat', ((1, 1, 1, 2, 7.2),), -0.7), (38, 4, 'nu_house_red', 'low', ((1, 1, 2, 1, 7.6),), -0.9), (51, 4, 'nu_house_yellow', 'flat', ((1, 1, 1, 1, 7.4),), -1.2)):
        cabin(T, x, b, wide, h - 1, paint, roof, panes, light=light)
    cabin(T, -3, f, 5, h, 'nu_house_red', 'gable', ((4, 1, 1, 2, 8.4),))
    cabin(T, 13, f, 6, h, 'nu_house_blue', 'low', ((1, 1, 2, 2, 1.0 + 7.4 * window(p)),))
    cabin(T, 24, f, 7, h, 'nu_house_yellow', 'gable', ((1, 1, 2, 2, 8.4), (5, 2, 1, 2, 7.2)), light=-0.6)
    cabin(T, 59, f, 8, h, 'nu_house_green', 'low', ((2, 1, 2, 2, 8.4),), flip=True)
    x, y = 35, f                                                            # the street lamp and its pool of light
    d = np.hypot((XX - x) / 5.5, (YY - y) / 1.7) + 0.2 * (vn(XX, YY, 2.0, 6) - 0.5)
    here = (T.name == T.index('nu_cambridge_ground')) & (YY < P['water'] - 1)
    T.step = np.where(here, np.clip(T.step + whole(5.6 * np.exp(-(d * 1.2) ** 2), 1), 0, 8.5), T.step)
    for j in range(1, 8):
        T.dot(x, y - j, 'nu_steel', 3.2)
    T.dot(x, y - 8, 'nu_window', 9.4)
    T.dot(x - 1, y - 8, 'nu_window', 8.0)


def scene(art, p=0):
    P = PLAN[art]
    sky, T = Tones(), Tones()
    sky.put(YY < N, SKY, whole(np.interp(YY, *zip(*P['sky'])), 4))
    for x, y, step in P['stars']:
        sky.dot(x, y, 'nu_white', step - 3)
    light, violet = curtain(P['hem'], p, P['clear'])
    (x, y), (u, w) = P['people'], P['boat']
    calm = ((x - 2, x + 17, y - 11, N), (u + 16, u + 25, w - 3, w + 2), (u + 4, u + 11, 0, w - 4))
    harbour(T, P['water'], light, calm)
    town(T, P, p)
    for x, deep, warm in ((1, 7, 7.6), (14, 5, 2.0 + 5.4 * window(p)), (25, 10, 7.4), (35, 10, 8.4), (61, 11, 7.4)):
        gold(T, x, P['water'], deep, warm, calm)
    sway = int(10 <= p < 22)
    x, w = P['boat']
    for j, a, b, s in ((1, 2, 5, 6.0), (1, 7, 12, 5.5), (3, 4, 9, 5.0), (3, 11, 13, 4.5), (5, 6, 8, 4.5)):
        for c in range(a, b):
            T.dot(x + sway + c, w + j, 'nu_cambridge_water', s + 1)
    sailing_boat(T, x + sway, w)
    T.put((YY == w - 1) & (XX > x + 13 + sway) & (XX < x + 19) & (XX % 2 == 0), 'nu_white', 1.4)                            # the mooring line and its round buoy
    T.sprite(['.OO.', 'OWOo', 'Oooo', '.kk.'], x + 19, w + 1, dict(o=('nu_orange', 3.6), O=('nu_orange', 5.0), W=('nu_orange', 7.6), k=('nu_cambridge_water', 0.4)))
    top = np.interp(XX, *zip(*P['bank'])) - 0.8 * (vn(XX, 0 * XX, 1.4, 9) > 0.62)
    T.put(YY >= top, 'nu_cambridge_ground', whole(np.where(YY - top < 1, 4.6, 2.8 + 1.0 * (vn(XX / 2.4, YY, 1.2, 8) > 0.6)), 1))
    x, y = P['people']
    T.sprite(PEOPLE['point'], x, y, PEOPLE_INK)
    T.sprite(PEOPLE['look'], x + 11, y + 1, PEOPLE_INK)
    return sky, light, violet, T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    sky, light, violet, T = scene(art, p)
    sky.lay(im)
    lit(im, YY < PLAN[art]['ground'], light, violet)
    T.lay(im)
    if not art and p:                                                       # the clock's space never changes
        im[:28, 10:55] = frame_at(0, False)[:28, 10:55]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'first aurora')


if __name__ == '__main__':
    for t in TEXT:
        assert min(pk.contrast(rgb(t), rgb(pk.shade(SKY, i / 10))) for i in range(round(SAFE_SKY * 10) + 1)) >= 4.55
    skies = {'first dark night': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
