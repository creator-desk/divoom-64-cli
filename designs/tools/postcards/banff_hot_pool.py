"""banff-hot-pool: bathers in a steaming outdoor hot pool below a limestone mountain at dusk, as the stars come out, in the Alberta series on a 64x64 LED panel.

The picture. Blue dusk in the mountains. A built pool is lit from below in warm turquoise, brightest under its far wall where the lamps are. Its far rim is one level row of pale stone over a row of dark tiles; the right rim runs down towards us,
and a broad stone edge lies at our feet. Four grown bathers are in it: a woman in yellow leans back with her elbows out along the far rim, a woman in violet and a man in a white swim shirt talk, and a bearded man in a red swim shirt wades near us.
Wisps of steam rise, cream over the water and lilac higher up. On the right stands a low timber wall with three hooks and three towels: butter, red and lilac, all of unlike lengths. Behind are dark spruces and one big mountain in the last violet
light. The place is invented and has no name.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The wading man pushes the water back, glides 3 px and rings spread round him. The woman at the rim leans her head back as the stars come out one after another. He glides
home with a second set of rings, the smallest towel stirs, she looks down again and the stars fade softly. The steam climbs all the while and closes exactly. The loop opens at pose TURN, so that frame 0 has her looking up and some stars out.

The face. The mountain stands in the left column and falls steeply beside the clock, the pool is 5 rows lower, and the stars arrive beside and under the text. Nothing at x 10-54 above row 28 changes, and the sky within 2 px of the digits is plain.

Ramps: ab_blue, _plank, _spruce, _steel, _skin, _fur, _red, _yellow, _plum and _white are the series'; the ab_banff_ ones are this design's. Helpers to copy: steam with drift and veil (wisps that close exactly and never grey), net, rings, stars,
bather (the level waterline), wall with TOWELS, pool with side and rim (a pool's corner in perspective), mountain, wood."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'banff-hot-pool'
FRAMES, SPEED = 48, 200
META = {"title": "Hot Pool, Cold Air", "category": "nature",
        "description": "Bathers soak in a steaming outdoor hot pool below a limestone mountain in Alberta at dusk, with towels on hooks and the first stars coming out. "
                       "#hotspring #alberta #pixelart"}
# the series' light pair, for dusk and night: a clock in cream and a date in canola gold
TEXT_LIGHT = ('#FFF4DC', '#FFD68C')

pk.register_ramps({
    # blue hour: night blue (0-1), royal blue (2-4), violet blue (5-6), lilac rose (7-8), peach (9-10)
    'ab_blue': pk.make_ramp(['#0A1A50', '#16388C', '#3260BE', '#7482D4', '#C89CCC', '#FFC4A4']),
    # spruce and fir: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'ab_spruce': pk.make_ramp(['#061C3E', '#0A3C50', '#14645A', '#369068', '#82BE86', '#D4ECBA']),
    # honey planks, paddles, gunwales: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'ab_plank': pk.make_ramp(['#321842', '#6A3444', '#A86644', '#DC9C5C', '#FACC90', '#FFF0D0']),
    # steel, rails, tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'ab_steel': pk.make_ramp(['#080C24', '#161E46', '#2E3C6C', '#5A70A4', '#9CB0D8', '#E6EEF8']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # ---- this design's own
    # the lit pool: deep dusk teal (0-1), sea blue-green (2-3), turquoise (4-5), warm aqua (6-7), pale mint (8), lamp cream (9-10)
    'ab_banff_pool': pk.make_ramp(['#0C3C74', '#0A6C98', '#12A2B2', '#46CEBE', '#A6EED0', '#FFF4CC']),
    # limestone in the last light: ink blue (0-1), slate violet (2-3), violet (4-5), lilac rose (6-7), rose peach (8), last gold (9-10)
    'ab_banff_rock': pk.make_ramp(['#1A2460', '#363C82', '#5E569E', '#9478B4', '#DCA2BC', '#FFD8BE']),
    # pale stone paving at dusk: ink violet (0-1), slate lilac (2-4), warm grey (5-6), cream rose (7-8), cream (9-10)
    'ab_banff_stone': pk.make_ramp(['#262A62', '#4E5088', '#857EA8', '#BCA8B4', '#ECD2BE', '#FFF2D8']),
    # a star over a dusk sky: the sky's blue (0-2), violet blue (3-5), lilac (6-7), cream (8-10)
    'ab_banff_star': pk.make_ramp(['#16388C', '#3A58B0', '#6C80CC', '#A8AAE0', '#ECDCE8', '#FFF8E4']),
})
FINE = ('ab_blue',)                    # ramps laid in quarter steps; the others in half steps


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- the sky, the stars and the mountain

def stars(T, P, q):
    """The stars. P['stars']: (column, row, brightness, the pose it starts to come out; None: it is out all loop). Each swells over three poses, holds, and fades over five at the story's end, the first to come the last to go."""
    for x, y, v, first in P['stars']:
        on = 1.0
        if first is not None:
            last = 22 + (20 - first) // 5
            on = float(ease((q - first + 1) / 3.0)) * (1 - float(ease((q - last) / 5.0)))
        if on > 0.12:
            base = T.step[y, x]
            T.dot(x, y, 'ab_banff_star', whole(base * 0.7 + (v - base * 0.7) * on, 2))


def mountain(T, P):
    """One big limestone mountain with a long back and a steep broken front. Every face is laid by hand as (polygon, step), far ones first; a faint line of bedding runs down the long back, one to about five rows."""
    jog = np.round(0.9 * (vn(0 * XX, YY, 1.7, 5) - 0.5) + 0.7 * (vn(XX, YY, 2.6, 6) - 0.5))
    for pts, step in P['far']:
        T.put(poly(pts), 'ab_banff_rock', step)
    body = poly(P['mountain'])
    T.put(body, 'ab_banff_rock', 3.0)
    for pts, step in P['faces']:
        T.put(body & poly(pts, jog), 'ab_banff_rock', step)
    here = body & (T.name == T.index('ab_banff_rock'))
    (ax, ay), slope = P['dip']
    bed = np.mod(YY - ay - slope * (XX - ax) + 0.8 * vn(XX, YY, 7.0, 8), 5.0)
    T.step = np.where(here & (bed < 1.0) & (vn(XX, YY, 3.2, 9) > 0.42), T.step - 1.0, T.step)
    lone = here[1:-1, 1:-1] & (np.abs(np.stack([T.step[:-2, 1:-1], T.step[2:, 1:-1], T.step[1:-1, :-2], T.step[1:-1, 2:]]) - T.step[1:-1, 1:-1]).min(0) > 1.2)
    T.step[1:-1, 1:-1] = np.where(lone, T.step[1:-1, :-2], T.step[1:-1, 1:-1])       # no single pixel of another tone
    for pts in P['snow']:
        on = body & poly(pts)
        T.put(on, 'ab_banff_rock', np.where(T.step > 5, 9.0, 5.6))


def wood(T, P):
    """Dark spruces behind the deck: one by one by hand as (column, tip, half width at the foot), far ones first, with ragged drooping sides and a paler left edge."""
    foot = P['deck'] - 1
    for i, (x, tip, half, light) in enumerate(P['wood']):
        tall = foot - tip + 1
        u = np.clip((YY - tip + 0.6) / tall, 0, 1)
        tier = np.mod(YY - tip + i, 3.0) / 3.0
        left = half * u ** 0.85 * (0.70 + 0.42 * tier) + 0.2
        right = half * u ** 0.85 * (0.70 + 0.42 * np.mod(tier + 0.5, 1.0)) + 0.2
        d = XX - x
        on = (YY >= tip) & (YY <= foot) & (d >= -left) & (d <= right)
        T.put(on, 'ab_spruce', whole(np.clip(1.5 + light + 1.0 * (d < -0.45 * left) - 0.6 * (d > 0.4 * right) + 0.5 * (tier < 0.3), 0, 10), 2))


# ---- the timber wall and its towels

# each towel hangs from its hook, drawn in a little at the top, with a fold or two and a level hem; a light, b middle, c shade, w the woven band above the hem
TOWELS = {
    'long': ['.abc.', '.abbc', 'aabbc', 'aabbc', 'aabcb', 'aabcb', 'aabcb', 'aabcb', 'abbcb', 'abbcb', 'abbcb', 'wwwbw', 'abbcb'],
    'short': ['.ab.', 'aabc', 'aabc', 'abbc', 'abbc', 'abcb', 'wwbw', 'abcb'],
    'middle': ['.abc.', 'aabbc', 'aabbc', 'aabcb', 'abbcb', 'abbcb', 'abbcb', 'abbcb', 'wwwbw', 'abbcb'],
}
CLOTH = {'red': dict(a=('ab_red', 5.6), b=('ab_red', 4.4), c=('ab_red', 3.0), w=('ab_red', 7.0)),
         'butter': dict(a=('ab_yellow', 7.4), b=('ab_yellow', 6.0), c=('ab_yellow', 4.2), w=('ab_yellow', 8.6)),
         'lilac': dict(a=('ab_plum', 8.0), b=('ab_plum', 7.0), c=('ab_plum', 5.2), w=('ab_plum', 9.0))}
STIR = {20: -0.6, 21: -1.0, 22: -1.0, 23: -0.6, 24: 0.0, 25: 0.6, 26: 0.6, 27: 0.0, 28: -0.6, 29: -0.6}     # how far the stirring towel's hem swings, pose by pose


def wall(T, P, q):
    """A low wall of upright honey boards with a lit top, lit a little from the pool at its foot; a row of steel hooks, and three towels."""
    x0, top, foot = P['wall']
    on = (XX >= x0) & (YY >= top) & (YY <= foot)
    board = np.floor((XX - x0) / 3.0)
    s = 3.1 + 0.9 * (_hash(board, 1.0 + 0 * board, 4) - 0.5) + 1.2 * np.clip((YY - foot + 6) / 6, 0, 1) - 0.9 * (np.mod(XX - x0, 3.0) == 2)
    T.put(on, 'ab_plank', whole(s, 2))
    T.put(on & (YY == top), 'ab_plank', 6.4)
    T.put(on & (YY == top + 1), 'ab_plank', 2.6)
    T.put(on & (XX == x0) & (YY > top), 'ab_plank', 4.6)
    for x, y, kind, cloth, stirs in P['towels']:
        T.dot(x, y - 1, 'ab_steel', 9.0)
        rows = TOWELS[kind]
        for j, row in enumerate(rows):
            dx = int(round(STIR.get(q, 0.0) * 1.4 * (j / (len(rows) - 1)) ** 1.5)) if stirs else 0
            for i, ch in enumerate(row):
                if ch != '.':
                    T.dot(x - 2 + i + dx, y + j, *CLOTH[cloth][ch])


# ---- the pool

def deck(T, P):
    """The stone paving round the pool and the pool's rim: pale level slabs along the far side, the right side running away from us."""
    far = P['deck']
    n = vn(XX / 3.0, YY, 2.0, 21)
    T.put(YY >= far, 'ab_banff_stone', whole(3.0 + 0.7 * (n > 0.6) - 0.6 * (n < 0.3) + 0.05 * (YY - far), 2))


def pool(T, P, p):
    """The water, lit from below: brightest under the far wall, where the lamps are, and deeper toward us, with a wandering net of light whose seams each circle once a loop. Its far edge lies on one row; a dark line of tiles runs under the rim."""
    far, edge = P['edge'], side(P)
    on = (YY >= far) & (XX <= edge) & (YY < P['near'])
    depth = YY - far
    s = np.interp(depth, P['light'][0], P['light'][1])
    for x, y, r, up in P['lamps']:
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.42 * r)) ** 2)
    s = s + P['net'] * net(p, far)
    T.put(on, 'ab_banff_pool', whole(np.clip(s, 1.0, 9.2), 2))


def side(P):
    """The column of the pool's right side on every row: it runs from the far corner toward us, away from the vanishing point."""
    cx, vx, vy = P['corner']
    return vx + (cx - vx) * (YY - vy) / (P['edge'] - vy)


def net(p, top, seed=7):
    """A net of light on the moving water, 0 or 1: the seams between cells whose middles each circle once a loop. The cells are flatter and closer together far away."""
    z = 34.0 / (np.clip(YY - top, 0, None) + 13.0)
    u, v = (XX - 32) * z / 4.4, 26.0 * z / 2.4
    best = np.full((2, N, N), 99.0)
    for di in range(-1, 2):
        for dj in range(-1, 2):
            i, j = np.floor(u) + di, np.floor(v) + dj
            a = 2 * math.pi * (_hash(i, j, seed) + p / BEATS)
            d = np.hypot(u - i - 0.5 - 0.30 * np.cos(a) - 0.4 * (_hash(i, j, seed + 1) - 0.5), v - j - 0.5 - 0.30 * np.sin(a) - 0.4 * (_hash(i, j, seed + 2) - 0.5))
            first = d < best[0]
            best[1] = np.where(first, best[0], np.minimum(best[1], d))
            best[0] = np.where(first, d, best[0])
    return (best[1] - best[0] < 0.11).astype(float)


def rim(T, P):
    """The pool's stone rim: along the far side a pale lip on one row over one row of dark tiles, down the right side the same, and at our feet a broad pale edge."""
    far, edge = P['edge'], side(P)
    T.put((YY == far - 1) & (XX <= edge + 2), 'ab_banff_stone', 8.0)
    T.put((YY == far) & (XX <= edge), 'ab_banff_pool', np.where(np.mod(XX, 4) < 3, 2.4, 1.4))
    d = XX - edge
    T.put((YY >= far) & (d > 0) & (d <= 1.2 + 0.10 * (YY - far)), 'ab_banff_stone', 8.2)
    T.put((YY > far) & (d > -1.0) & (d <= 0) & (YY < P['near']), 'ab_banff_pool', 2.2)
    near = P['near']
    T.put(YY >= near, 'ab_banff_stone', np.where(YY == near, 7.6, 4.6))
    for x in P['joints']:
        for y in range(near + 1, N):
            T.dot(x + (y - near) * (x - 30) // 24, y, 'ab_banff_stone', 3.8)


# ---- the steam

def drift(p, seed, across=3.4, tall=8):
    """Smooth noise for the steam, stretched upward, that climbs exactly 32 rows in a loop and so closes."""
    u, v = (XX + 0.35 * YY) / across, (YY + p * 32.0 / BEATS) / tall
    i, j = np.floor(u), np.floor(v)
    a, b = u - i, v - j
    a, b, m = a * a * (3 - 2 * a), b * b * (3 - 2 * b), 32 // tall
    at = lambda di, dj: _hash(i + di, np.mod(j + dj, m), seed)
    return (at(0, 0) * (1 - a) + at(1, 0) * a) * (1 - b) + (at(0, 1) * (1 - a) + at(1, 1) * a) * b


def steam(P, p, set_):
    """How thick the steam is at each pixel, 0 to 1, in flat strengths a fourteenth apart. P[set_]: wisps as (column at the water, row it leaves the water, rows it climbs, how far it leans, half width below, half width above, strength, turn):
    each bends to and fro as it climbs, widens, and wears thin and ragged to nothing. The bend and the grain climb together, once round in a loop."""
    much = np.zeros((N, N))
    for i, (x, y, tall, lean, w0, w1, k, turn) in enumerate(P[set_]):
        u = np.clip((y - YY) / tall, 0, 1)
        mid = x + lean * u ** 1.3 + (0.5 + 3.0 * u ** 0.8) * np.sin(2 * math.pi * (1.3 * u - p / BEATS + turn))
        wide = w0 + (w1 - w0) * u + 2.2 * np.clip(1 - u / 0.14, 0, 1)
        shape = np.exp(-1.2 * np.abs((XX - mid) / wide) ** 2.4) * np.clip(u * 9, 0, 1)
        grain = drift(p, 31 + i)
        worn = np.clip((0.42 + 1.1 * grain) - 1.0 * u ** 1.5, 0, 1) * (1 - u) ** 0.4                 # it wears away from the top down
        much = np.maximum(much, k * shape * worn)
    low = np.exp(-((YY - P['edge'] - 0.5) / 2.6) ** 2) * (XX < side(P) + 3)                # a thin low haze where the water meets the cold rim
    much = np.maximum(much, 0.85 * low * np.clip(drift(p, 50, 6.0, 8) - 0.30, 0, 1))
    if 'calm' in P:
        x0, x1, row = P['calm']
        much = much * np.where((XX >= x0) & (XX <= x1), np.clip((YY - row) / 6.0, 0, 1), 1.0)
    return np.floor(np.clip(much, 0, 0.78) * 14 + 0.2) / 14


WARM, BLUE = np.array(rgb('#FFE9CE'), float), np.array(rgb('#B4B0EA'), float)


def veil(im, P, much):
    """Lay the steam over the picture: cream and warm over the lit water, lilac blue higher up."""
    t = np.clip((P['edge'] + 3 - YY) / 16.0, 0, 1)[..., None]
    tint = WARM * (1 - t) + BLUE * t
    return im + (tint - im) * much[..., None]


# ---- the bathers

# h hair, H its lit side, b a short beard, z shaded skin, s skin, S lit skin, e an eye, m the mouth; c cloth in shade, C cloth
LEANING = {
    'rest': ['......hhhhh......', '.....hhhhhHh.....', '....hhhhSSSh.....', '....hhsSSSSh.....', '....hhseSeSh.....', '....hhsSSSSh.....', '.....hhsmSh......', '.......zss.......',
             '....zssCssSCSS...', '..zzsssCssSCSSSS.', '.zzz.zCCCCCCCs.SSS', '.zz..zcCCCCCCs..SS', '.....zccCCCCCs...', '.....zccCCCCCs...'],
    'up': ['.....hhhhh.......', '....hhhhSSS......', '...hhhhsSeSS.....', '...hhhssSSSS.....', '...hhhssSSs......', '....hhzsSSS......', '.....hhzsS.......', '.......zss.......',
           '....zssCssSCSS...', '..zzsssCssSCSSSS.', '.zzz.zCCCCCCCs.SSS', '.zz..zcCCCCCCs..SS', '.....zccCCCCCs...', '.....zccCCCCCs...'],
}
LEFT = {
    'talk': ['...hhhhh.....', '..hhhhhhH....', '..hhhhSSS....', '.hhhhsSSS....', '.hhhhsSeS....', '.hhhssSSSS...', '..hhzsSSS....', '...hhzsSS....', '...h.zss.....', '..zssCssSC...', '.zsssCCsCCSS.', 'zsssCCCCCCSSS', 'zssscCCCCCcSS'],
}
RIGHT = {
    'talk': ['....hhhhh....', '...hHhhhhh...', '...SSShhhh...', '...SSSshhh...', '...SeSsshh...', '..SSSSsszh...', '...SSSsszz...', '...SSSszz....', '....Sszz.....', '...CCsszccc..', '..CCCCCccccc.', '.CCCCCCcccccc', '.CCCCCCcccccc'],
}
WADING = {
    'rest': ['.....hhhhh.......', '....hhhhhHh......', '....hhhsSSH......', '....hhssSSS......', '....hsesSeS......', '....bssSSSS......', '....bbsmmS.......', '.....bbbbb.......', '......zss........',
             '...cccsssCCC.....', '..cccccsCCCCCC...', '.ccccCCCCCCCCCC..', '.cccCCCCCCCCCCCSS', '.cc.cCCCCCCCC.SSS'],
    'push': ['.....hhhhh.......', '....hhhhhHh......', '....hhhsSSH......', '....hhssSSS......', '....hsesSeS......', '....bssSSSS......', '....bbsmmS.......', '.....bbbbb.......', '......zss........',
             '...cccsssCCC.....', '..cccccsCCCCCC...', '.ccccCCCCCCCCC...', 'zzccCCCCCCCCC....', 'zz..cCCCCCCCC....'],
}
WEAR = {
    'leaning': dict(h=('ab_fur', 0.8), H=('ab_fur', 2.6), z=('ab_skin', 3.4), s=('ab_skin', 4.6), S=('ab_skin', 5.6), e=('ab_skin', 1.4), m=('ab_skin', 3.4), c=('ab_yellow', 4.0), C=('ab_yellow', 5.8)),
    'left': dict(h=('ab_fur', 3.6), H=('ab_fur', 5.2), z=('ab_skin', 6.4), s=('ab_skin', 7.6), S=('ab_skin', 8.8), e=('ab_skin', 3.0), m=('ab_red', 6.6), c=('ab_plum', 3.4), C=('ab_plum', 4.8)),
    'right': dict(h=('ab_fur', 0.4), H=('ab_fur', 1.8), z=('ab_skin', 1.8), s=('ab_skin', 2.8), S=('ab_skin', 4.2), e=('ab_skin', 0.4), m=('ab_skin', 2.4), c=('ab_white', 2.6), C=('ab_white', 4.8)),
    'wading': dict(h=('ab_fur', 1.6), H=('ab_fur', 3.2), z=('ab_skin', 5.2), s=('ab_skin', 6.2), S=('ab_skin', 7.4), e=('ab_skin', 1.6), m=('ab_skin', 4.4), b=('ab_fur', 2.8), c=('ab_red', 3.4), C=('ab_red', 4.8)),
}


def bather(F, P, rows, x, line, wear):
    """One bather, cut off by the water on the row `line`: a broken pale line of light along the body."""
    F.sprite(rows, x, line - 1, WEAR[wear])
    last = rows[-1]
    a, b = x + len(last) - len(last.lstrip('.')), x + len(last.rstrip('.')) - 1
    for i in range(a - 1, b + 2):
        F.dot(i, line, 'ab_banff_pool', 5.6 if i in (a - 1, b + 1, a + 4, b - 4) else 7.6)
    for i in range(a + 1, b, 1):
        if (i - a) % 5 not in (0, 3) and line + 1 < P['near']:
            F.dot(i, line + 1, 'ab_banff_pool', 2.0)


def rings(T, P, q):
    """Ripples round the bather who moves: from each of P['rings'] (column, row, first pose) two flat rings spread, a pale crest with a darker trough behind it, only their near and far arcs, weaker as they grow."""
    water = T.name == T.index('ab_banff_pool')
    for x, y, first in P['rings']:
        for late in (0, 4):
            n = (q - first - late) % BEATS
            if n < 10:
                r = 8.5 + 1.5 * n
                d = np.hypot(XX - x, (YY - y) / 0.34)
                arc = water & (np.abs(XX - x) < 0.72 * r) & (YY > P['edge'] + 1)
                k = 2.8 * (1 - n / 10.0) ** 0.5
                T.step = np.where(arc & (np.abs(d - r) < 1.9), np.clip(T.step + k, 0, 9), np.where(arc & (np.abs(d - r + 3.8) < 1.7), T.step - 0.5 * k, T.step))


def scene(art, p=0):
    P, q = PLAN[art], (p + TURN) % BEATS
    T = Tones()
    T.put(YY < N, 'ab_blue', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    stars(T, P, q)
    mountain(T, P)
    wood(T, P)
    deck(T, P)
    wall(T, P, q)
    pool(T, P, p)
    rings(T, P, q)
    rim(T, P)
    return T


def people(art, p=0):
    P, q = PLAN[art], (p + TURN) % BEATS
    F = Tones()
    up = 10 <= q < 27
    bather(F, P, LEANING['up' if up else 'rest'], *P['leaning'], 'leaning')
    bather(F, P, LEFT['talk'], *P['left'], 'left')
    bather(F, P, RIGHT['talk'], *P['right'], 'right')
    x, y = P['wading']
    bather(F, P, WADING['push' if q in PUSH else 'rest'], x + GLIDE[q], y, 'wading')
    return F


TURN = 14                              # the pose of the story the loop opens on, so that frame 0 has her looking up and some stars out
PUSH = (3, 4, 19, 20)                                                     # the poses in which the wading man pushes the water back
GLIDE = [0] * 4 + [1, 1, 2, 2] + [3] * 12 + [2, 2, 1, 1] + [0] * 8        # and how far he has glided

PLAN = {
    True: dict(
        sky=[(0, 0.75), (8, 1.75), (16, 3.0), (24, 4.75), (30, 6.5)], deck=31, edge=35, near=60, corner=(46, 26, 20),
        far=((((38, 31), (44, 25), (50, 22), (54, 24), (64, 20), (64, 31)), 4.4),),
        mountain=((-2, 32), (-2, 21), (6, 15), (13, 10), (20, 5.4), (22, 4.6), (24, 5), (26, 8), (29, 10), (31, 14), (35, 17), (38, 22), (43, 26), (46, 32)),
        faces=((((-4, 34), (-4, 12), (22, 2), (23, 5), (20, 10), (23, 15), (19, 21), (21, 34)), 6.6),
               (((4, 18), (9, 14), (8, 20), (12, 32), (3, 32), (5, 24)), 5.0), (((14, 11), (18, 8), (15, 15), (18, 22), (16, 32), (12, 32), (13, 20)), 5.2),
               (((26, 8), (29, 11), (28, 16), (32, 23), (30, 32), (26, 32), (27, 20), (25, 13)), 4.4), (((33, 16), (36, 19), (39, 25), (40, 32), (36, 32), (35, 23)), 4.2),
               (((21, 5), (23, 5), (24, 9), (22, 14), (24, 20), (22, 24), (20, 16), (21, 10)), 1.8)),
        dip=((22, 5), -0.55), snow=(((15, 10), (19, 7), (18, 10), (15, 13)), ((27, 11), (29, 12), (30, 16), (28, 15)), ((7, 17), (10, 14), (10, 17), (8, 20))),
        wood=((2, 22, 4, 0), (8, 25, 3, 0.4), (13, 23, 4, 0), (18, 26, 3, 0.4), (23, 24, 4, 0), (28, 26, 3, 0.3), (33, 22, 4, 0), (38, 25, 3.4, 0.4), (43, 21, 4.4, 0), (48, 24, 4, 0), (53, 12, 5, 0), (60, 9, 6, 0.2)),
        wall=(46, 13, 33), towels=((49, 17, 'middle', 'butter', False), (55, 17, 'long', 'red', False), (61, 17, 'short', 'lilac', True)),
        light=((0, 2, 6, 14, 26), (5.4, 5.0, 4.1, 2.9, 1.9)), lamps=((6, 39, 7, 1.8), (26, 39, 7, 1.8), (43, 39, 7, 1.6)), net=0.7, joints=(8, 22, 37, 52),
        leaning=(4, 39), left=(21, 50), right=(36, 50), wading=(1, 58), rings=((9, 57, 3), (11, 57, 19)),
        steam=((21, 39, 27, 5, 1.5, 3.6, 1.4, 0.0), (33, 42, 32, 4, 1.7, 4.0, 1.45, 0.45), (43, 39, 24, 3, 1.4, 3.2, 1.3, 0.75), (1, 41, 24, 3, 1.5, 3.0, 1.2, 0.2)),
        stars=((4, 4, 9.6, None), (40, 6, 9.6, None), (33, 3, 8.2, 2), (11, 2, 8.0, 5), (47, 3, 8.6, 8), (2, 11, 8.2, 11), (44, 12, 8.0, 13), (57, 5, 9.2, 15), (36, 11, 7.8, 17), (51, 8, 8.0, 19), (61, 2, 8.4, 20)),
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.0), (8, 1.8), (18, 2.8), (25, 3.6), (30, 5.0), (37, 7.0)], deck=36, edge=40, near=62, corner=(46, 26, 25),
    far=((((30, 37), (38, 31), (46, 27), (52, 23), (58, 18), (62, 16), (66, 17), (66, 37)), 4.0),),
    mountain=((-2, 37), (-2, 15), (2, 12), (5, 8), (8, 6), (10, 6), (12, 9), (14, 14), (15, 20), (17, 25), (21, 28), (27, 31), (34, 33), (41, 37)),
    faces=((((-4, 40), (-4, 8), (9, 3), (10, 8), (8, 13), (10, 19), (7, 26), (9, 40)), 6.8), (((1, 15), (4, 11), (3, 17), (6, 24), (4, 40), (0, 40), (2, 24)), 5.2),
           (((11, 8), (14, 13), (13, 20), (16, 27), (14, 40), (11, 40), (12, 26), (11, 16)), 4.6), (((16, 23), (18, 27), (23, 30), (25, 40), (20, 40), (18, 31)), 4.4), (((27, 31), (33, 34), (34, 40), (29, 40)), 4.2),
           (((9, 6), (10, 6), (11, 12), (9, 17), (11, 23), (9, 28), (8, 20), (8, 12)), 1.8)),
    dip=((8, 6), -0.6), snow=(((4, 11), (7, 7), (7, 11), (4, 14)), ((12, 11), (13, 13), (13, 17), (12, 16)), ((-1, 22), (2, 18), (2, 22), (0, 25))),
    wood=((5, 30, 3.4, 0.3), (2, 29, 4, 0), (8, 31, 3, 0.4), (13, 29, 4, 0), (18, 32, 3, 0.4), (23, 30, 4, 0), (28, 32, 3, 0.3), (33, 29, 4, 0), (38, 31, 3.4, 0.4), (43, 28, 4.4, 0), (48, 30, 4, 0)),
    wall=(46, 19, 38), towels=((49, 23, 'middle', 'butter', False), (55, 23, 'long', 'red', False), (61, 23, 'short', 'lilac', True)),
    light=((0, 2, 6, 14, 26), (5.6, 5.2, 4.3, 3.2, 2.3)), lamps=((6, 44, 7, 1.8), (26, 44, 7, 1.8), (43, 44, 7, 1.6)), net=0.7, joints=(8, 22, 37, 52),
    leaning=(4, 44), left=(21, 56), right=(36, 56), wading=(1, 61), rings=((9, 60, 3), (11, 60, 19)), calm=(8, 56, 28),
    steam=((21, 44, 17, 4, 1.5, 3.4, 1.45, 0.0), (33, 47, 20, 3, 1.7, 3.8, 1.5, 0.45), (43, 44, 16, 2, 1.4, 3.0, 1.4, 0.75), (1, 46, 24, 2, 1.5, 3.0, 1.2, 0.2)),
    stars=((15, 2, 9.4, None), (50, 4, 9.6, None), (33, 1, 8.0, None), (1, 4, 8.6, 2), (57, 2, 8.6, 5), (61, 6, 8.8, 8), (56, 10, 8.2, 12), (62, 13, 8.4, 15), (41, 29, 8.4, 17), (58, 15, 8.2, 20)),
)


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    im = veil(im, P, steam(P, p, 'steam'))
    people(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bathers and steam')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('ab_blue', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
