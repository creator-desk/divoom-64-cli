"""smokies-wildflowers: Trillium Creek, the opener of the Tennessee series.

The picture. A late April morning in the Smokies, close to the ground. A mossy bank fills the left, and five white
trillium stand on it, each turned and tilted its own way: three broad petals round a small yellow heart over a whorl of
three broad leaves, with small violets low in the moss. On the right a creek tumbles down three steps between mossy
ledges and boulders, dark pools between the falls. At the bottom a red salamander with dark spots lies on a wet stone.
Behind are soft green haze, a few far trunks and broad faint shafts of sun from the left.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The salamander lifts its head, walks a few steps along the stone and
turns back. A drop falls on one trillium, which nods and rises again. The salamander comes home and turns round. The
creek slides all the while, and the light on it swells to the middle of the loop and fades. Frame 0: all at rest.

The face. The same bank and creek, lower and smaller, under open haze, with trunks in the side columns only; nothing at
x 10-54 above row 28 moves.

For the rest of the series.

Text, day: TEXT, a hemlock-green clock and a russet date, dark on pale. Every pixel behind the text and within 2 px of it
has relative luminance TEXT_MIN_LUMA or more; SAFE gives the lowest step of each ramp that does.
Text, dark scenes: TEXT_DARK, a lamp-cream clock and a peach date, light on dark. Every such pixel has relative
luminance TEXT_DARK_MAX_LUMA or less; SAFE_DARK gives the highest step. Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from high on the left (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay);
- haze_sky (lit haze with a warm place), crowns (one layer of hazy woods), trunk (a far trunk), shafts (faint sun);
- boulder (a rounded wet stone with a moss cap), bank (a mossy slope in cushions), creek (stepped falls and pools);
- blade, new_canvas and pixels (a petal or leaf laid in a tilted plane, each pixel given whole to one blade), trillium,
  trillium_leaves, plant, violets;
- salamander and POSES (a small newt seen from above), and curve, curve2, vn, ease, whole, colours, beat.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'smokies-wildflowers'
FRAMES, SPEED = 48, 200
META = {"title": "Trillium Creek", "category": "nature",
        "description": "White trillium and violets cover a mossy bank beside a tumbling creek in the Smokies, and a red "
                       "salamander takes a short walk on a wet stone. #tennessee #wildflowers #pixelart"}
# the series' day pair, dark on pale haze: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')
# the series' pair for dusk, night, indoor and cave scenes, light on dark: a lamp-cream clock and a peach date
TEXT_DARK = ('#FFEFC4', '#FFBE88')
# the luminance allowed behind each pair for 4.5:1, set by its date
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.303, 0.094
# the lowest step of each ramp that is safe behind TEXT, and the highest that is safe behind TEXT_DARK (None: no step is)
SAFE = {'tn_sky': 2.5, 'tn_dusk': 6.1, 'tn_haze': 4.4, 'tn_moss': 5.8, 'tn_leaf': 5.0, 'tn_stone': 6.1, 'tn_water': 5.2,
        'tn_petal': 2.7, 'tn_violet': 6.5, 'tn_rust': 6.2, 'tn_timber': 6.3, 'tn_lamp': 4.9, 'tn_pink': 6.4, 'tn_teal': 4.9}
SAFE_DARK = {'tn_sky': None, 'tn_dusk': 2.9, 'tn_haze': 0.7, 'tn_moss': 2.7, 'tn_leaf': 2.0, 'tn_stone': 3.2,
             'tn_water': 2.3, 'tn_petal': 0.1, 'tn_violet': 3.0, 'tn_rust': 3.0, 'tn_timber': 3.3, 'tn_lamp': 2.2,
             'tn_pink': 3.0, 'tn_teal': 2.5}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # hazy day sky: teal far up (0-2), soft green haze (3-6), green-gold (7-8), sun in haze (9-10)
    'tn_sky': pk.make_ramp(['#2C6480', '#5496A0', '#8CC0A8', '#BCDAA4', '#E2EAAE', '#FFF2C0']),
    # sunset, dusk and night sky: indigo night (0-2), violet (3-4), rose (5-6), peach to gold (7-10)
    'tn_dusk': pk.make_ramp(['#1C1C52', '#3C3284', '#7448A0', '#BE5E9C', '#F08478', '#FFB868', '#FFE2A0']),
    # mountain and forest layers: near blue-green (0-2), middle (3-5), far soft green (6-8), sunlit haze (9-10)
    'tn_haze': pk.make_ramp(['#1C4E5E', '#34767A', '#5A9C88', '#8ABE94', '#BAD8A2', '#E6ECBA']),
    # moss, pasture, sunny woods: hemlock shade (0-2), moss (3-5), sunlit moss (6-8), glow (9-10)
    'tn_moss': pk.make_ramp(['#0C2E38', '#1C5240', '#447C34', '#82A834', '#C0CC4C', '#F2EC94']),
    # new leaves, broad leaves, ferns: teal shade (0-2), leaf (3-5), new leaf (6-8), light through it (9-10)
    'tn_leaf': pk.make_ramp(['#0A3440', '#12604E', '#2E9252', '#6EBE54', '#B2DE70', '#EAF6B0']),
    # wet stone, cave rock, concrete: blue shade (0-3), slate (4-5), lichen green (6-7), lit buff (8-10)
    'tn_stone': pk.make_ramp(['#1A2242', '#2E3C66', '#486890', '#6E9E9C', '#ACBC88', '#F0E0AC']),
    # creek, river, lake: deep pool (0-2), teal (3-5), aqua (6-7), foam in soft light (8-10)
    'tn_water': pk.make_ramp(['#0C2C4C', '#12566C', '#2A8894', '#66B8B4', '#B0DECC', '#F8F6DC']),
    # white petals, paint, feathers: blue-violet shade (0-3), lilac (4-5), soft white (6-8), cream (9-10)
    'tn_petal': pk.make_ramp(['#4A4C92', '#7C82C0', '#AAB6DC', '#D2DEF0', '#F0F2DA', '#FFFAE4']),
    # violets, rhododendron shade, quilts: deep violet (0-2), violet (3-5), lilac (6-8), pale (9-10)
    'tn_violet': pk.make_ramp(['#2A1A62', '#502C9C', '#7C48CC', '#A474EA', '#CEA8F8', '#F2DCFC']),
    # salamander, barn red, brick, hot chicken: maroon (0-2), red (3-5), orange (6-7), peach (8-10)
    'tn_rust': pk.make_ramp(['#3A1238', '#7A1E34', '#C03A28', '#EE6A30', '#FFA45C', '#FFDCA4']),
    # old timber, bark, wooden rooms, horses: plum-brown (0-2), chestnut (3-5), honey (6-7), sunlit (8-10)
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    # lamps, windows, bulbs: plum and rust (0-3), orange (4-5), amber (6-7), gold to cream bulb (8-10)
    'tn_lamp': pk.make_ramp(['#3E1A48', '#8A3040', '#D4602C', '#F89C34', '#FFCE6C', '#FFF2C6']),
    # neon pink: unlit tube and its wet reflection (0-3), tube edge (4-5), neon (6-7), hot core (8-10)
    'tn_pink': pk.make_ramp(['#2E1050', '#6E1A78', '#C02A90', '#FA4CA0', '#FF8CBC', '#FFD4DC']),
    # neon teal: unlit tube and its wet reflection (0-3), tube edge (4-5), neon (6-7), hot core (8-10)
    'tn_teal': pk.make_ramp(['#0C1E4C', '#0C4A78', '#0C8A9C', '#1CCCBC', '#74F0D0', '#D8FCE0']),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
SUN = (-0.60, -0.80)                  # toward the sun: high on the left, through the haze


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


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
            im[on] = colours(name, whole(s, 2))[on]


# ---- haze and forest

def haze_sky(T, stops, warm):
    """Lit haze: stops of (row, step of tn_sky); warm: (x, row, reach, lift) where the sun comes through."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.7 * r)) ** 2)
    T.put(YY < N, 'tn_sky', whole(s, 2))


def crowns(T, line, foot, top, low, seed=0, size=7.0):
    """One hazy layer of woods: rounded crowns along `line`, paler toward the foot (steps top to low of tn_haze)."""
    c = curve(line, XX) - 0.34 * size * np.abs(np.sin(XX / size * math.pi + 2.4 * vn(XX, 0 * XX, 8, seed))) \
        + 1.4 * (vn(XX, 0 * XX, 2.4, seed + 1) - 0.5)
    t = np.round(c)
    d = np.clip((YY - t) / max(1.0, foot - 20.0), 0, 1)
    s = top + (low - top) * d + 1.3 * (vn(XX + 0.5 * YY, YY, 3.4, seed + 2) - 0.5)
    T.put((YY >= t) & (YY <= foot), 'tn_haze', whole(s, 2))


def trunk(T, pts, step, name='tn_haze', seed=0):
    """A trunk in haze: pts (x, row, width), foot last; its sunny side a step lighter, fading at the foot."""
    ys = [q[1] for q in pts]
    cx, w = np.interp(YY, ys, [q[0] for q in pts]), np.interp(YY, ys, [q[2] for q in pts])
    on = (XX >= np.round(cx - w / 2)) & (XX < np.round(cx + w / 2)) & (YY >= ys[0]) & (YY <= ys[-1])
    u = (XX - cx) / w
    s = step - 1.5 * u + 0.9 * (vn(XX * 1.7, YY * 0.35, 1.6, seed) - 0.5) + 1.4 * ease((YY - ys[-1] + 9) / 12)
    T.put(on, name, whole(s, 1))


def shafts(beams):
    """Broad faint shafts of sun, as steps to add: beams (x at row 0, half width, strength); they fall to the right."""
    s = np.zeros((N, N))
    for x, half, strength in beams:
        d = np.abs(XX - (x + 0.62 * YY)) / half
        s = np.maximum(s, strength * ease(1.5 - d))
    return s


# ---- stones, moss, water

def boulder(T, cx, cy, rx, ry, seed=0, moss=0.5, step=3.0, foot=None, square=2.6):
    """A rounded wet stone lit from the sun's side, with moss on its top. moss 0..1; foot: the waterline's row."""
    a = np.arctan2((YY - cy) / ry, (XX - cx) / rx)
    wob = 1 + 0.16 * (vn(3 + 2.2 * np.cos(a), 3 + 2.2 * np.sin(a), 1.0, seed) - 0.5) * 2
    d = (np.abs((XX - cx) / rx) ** square + np.abs((YY - cy) / ry) ** square) ** (1 / square) / wob
    on = d <= 1
    if foot is not None:
        on &= YY <= foot
    nx, ny = (XX - cx) / rx, (YY - cy) / ry
    nz = np.sqrt(np.clip(1.15 - nx ** 2 - ny ** 2, 0.05, 1))
    light = nx * SUN[0] + ny * SUN[1] + 0.35 * nz
    s = step + 2.6 * light + 0.9 * (vn(XX, YY * 1.4, 2.6, seed + 1) - 0.5)
    T.put(on, 'tn_stone', whole(np.clip(s, 0.4, 7.0)))
    top = on & (ny < -1 + 2 * moss + 0.55 * (vn(XX, 0 * YY, 2.6, seed + 2) - 0.5) - 0.25 * nx)
    m = 4.0 + 2.8 * light + 1.5 * (vn(XX, YY, 1.9, seed + 3) - 0.5)
    if moss > 0:
        T.put(top, 'tn_moss', whole(np.clip(m, 1, 8)))
    return on


def creek(P, p, light):
    """The creek at pose p: pools and slanting steps between the two banks. Returns Tones.
    P['steps']: (lip points, drop points) from far to near; every fall is threads that slide down and foam at its foot."""
    T = Tones()
    xl, xr = curve2(P['left'], YY), curve2(P['right'], YY)
    on = (XX >= np.round(xl)) & (XX <= np.round(xr)) & (YY >= np.round(curve(P['steps'][0][0], XX)))
    u = (XX - xl) / np.maximum(1, xr - xl)
    # pools first: deep and dark, with level gleams that drift sideways
    s = 1.3 + 1.2 * (vn(XX * 0.28 + 2.0 * _hash(0 * XX, np.floor(YY / 2), 4), np.floor(YY / 2) * 1.0, 1.0, 5) - 0.4)
    drift = 2 * math.pi * p / BEATS
    s = s + 0.55 * np.sin(XX * 0.42 + 2.1 * np.floor(YY / 2) + drift)
    ledge = np.zeros((N, N), bool)
    for i, (lip, drop, strands) in enumerate(P['steps']):
        top = np.round(curve(lip, XX) + 1.9 * (vn(XX, 0 * XX, 2.3, 80 + i) - 0.5))
        h = curve(drop, XX)
        foot = np.round(top + h)
        after = (YY >= top)
        v = (YY - top) / np.maximum(1, h)
        # below the foot: foam that thins out on the pool
        reach = 1.2 + 2.0 * vn(XX, 0 * XX, 3.0, 20 + i)
        wet = np.zeros((N, N), bool)
        for a, b in strands:
            spread = (1.5 if i else 0.8) * ease(v) - 0.5 + 1.2 * (vn(0 * XX + a, YY, 1.6, 50 + i) - 0.5)
            wet |= (XX >= np.round(a - spread)) & (XX <= np.round(b + spread))
        under = wet[np.clip(foot.astype(int) - 1, 0, N - 1), XX.astype(int)]
        if i:
            under = under | np.roll(under, 1, 1) | np.roll(under, -1, 1) | np.roll(under, 2, 1)
        foam = ease(1 - (YY - foot) / reach) * (YY >= foot) * np.where(under, 1.0, 0.25)
        ledge = np.where(after, (YY < foot) & ~wet, ledge)
        s = np.where(after, np.maximum(s, 1.8 + 6.2 * foam), s)
        fall = after & (YY < foot)
        lean = XX + P['lean'] * (YY - top)
        thread = vn(lean, 0 * XX + 7 * i, 1.35, 30 + i)
        phase = 16 * vn(lean, 0 * XX, 2.2, 40 + i)
        dash = 0.5 + 0.5 * np.cos(2 * math.pi * (YY - 2 * p + phase) / 16)
        f = 9.0 - 2.4 * np.sin(np.clip(v, 0, 1) * math.pi * 0.86) ** 1.2 + 4.4 * (thread - 0.5) + 1.0 * (dash - 0.5)
        s = np.where(fall, f, s)
        # the smooth dark tongue just above the lip
        s = np.where((YY == top - 1) | (YY == top - 2), np.maximum(s, 3.2 - 0.8 * (YY == top - 2)), s)
    s = s + light * ease(1.35 - np.abs(XX - P['glow'][0] - 0.5 * (YY - P['glow'][1])) / 9) * (0.6 + 0.08 * s)
    T.put(on, 'tn_water', whole(np.clip(s, 0.8, 9.8), 2))
    rock = 2.0 + 2.2 * (vn(XX, YY * 1.6, 2.6, 61) - 0.4) + 1.6 * (np.roll(ledge, 1, 0) < ledge)
    T.put(on & ledge, 'tn_stone', whole(np.clip(rock, 0.6, 5)))
    for i, (lip, _, _) in enumerate(P['steps']):
        d = YY - np.round(curve(lip, XX)) + np.round(2.2 * vn(XX, 0 * XX, 2.6, 63 + i))
        cap = (d >= 0) & (d < 3)
        near = ledge | np.roll(ledge, -1, 0) | np.roll(ledge, -2, 0)
        T.put(on & near & cap, 'tn_moss', whole(6.6 - 1.3 * d + 1.2 * (vn(XX, YY, 2.0, 64) - 0.5)))
    return T


def curve2(pts, y):
    """A column for every row, through (column, row) points."""
    return curve([(b, a) for a, b in pts], y)


def bank(T, line, right=None, seed=0):
    """A mossy slope below `line`: cushions of moss in soft swells, each lit on its sunny top and dark at its foot."""
    top = np.round(curve(line, XX) + 1.2 * (vn(XX, 0 * XX, 2.4, seed) - 0.5))
    on = YY >= top
    if right is not None:
        on &= XX <= np.round(curve2(right, YY) + 1.4 * (vn(0 * XX, YY, 2.2, seed + 9) - 0.5))
    depth = YY - top
    s = 4.6 - 2.4 * ease(depth / 34.0)
    h = np.zeros((N, N))
    for j in range(7):                                  # cushions, back to front
        line_j = top + 2 + j * 5.2 + 2.6 * np.sin(XX / (5.2 + 0.5 * j) + 1.9 * j + seed)
        d = YY - line_j
        h = np.where(d >= 0, 1.9 * np.exp(-d / 2.2) - 0.9 * ease(d / 6), h)
    s = s + h + 1.2 * (vn(XX, YY, 2.1, seed + 2) - 0.5) + 1.4 * (depth <= 0.5)
    T.put(on, 'tn_moss', whole(np.clip(s, 0.6, 7.6)))
    return on


# ---- the flowers

S = 6                                 # sub-samples a pixel each way


def blade(canvas, centre, size, angle, squash, face, cup, half, tag, peak=0.75, wave=0.0):
    """Splat one petal or leaf into a sub-sampled canvas. It lies in a plane that is foreshortened by `squash` along
    the direction `face` (an angle on the panel) and flares toward the viewer by `cup`. canvas: (tag, across, along)."""
    t, s = np.meshgrid(np.linspace(0.02, 1, 130), np.linspace(-1, 1, 110))
    w = half * np.sin(np.pi * t ** peak) ** 0.85 * (1 + wave * np.sin(9 * t + 2 * angle))
    a, b = t, s * w
    X, Y = a * np.cos(angle) - b * np.sin(angle), a * np.sin(angle) + b * np.cos(angle)
    fx, fy = math.cos(face), math.sin(face)
    along, side = X * fx + Y * fy, -X * fy + Y * fx
    rise = cup * (1.5 * t - 0.9 * t * t) * math.sqrt(max(0, 1 - squash ** 2))
    along = along * squash + rise
    px = centre[0] + size * (along * fx - side * fy)
    py = centre[1] + size * (along * fy + side * fx)
    ix, iy = np.round((px + 0.5) * S - 0.5).astype(int), np.round((py + 0.5) * S - 0.5).astype(int)
    ok = (ix >= 0) & (ix < N * S) & (iy >= 0) & (iy < N * S)
    canvas[0][iy[ok], ix[ok]] = tag
    canvas[1][iy[ok], ix[ok]] = s[ok]
    canvas[2][iy[ok], ix[ok]] = t[ok]


def new_canvas():
    return [np.full((N * S, N * S), -1), np.zeros((N * S, N * S)), np.zeros((N * S, N * S))]


def pixels(canvas, tags, need=0.5):
    """Give each pixel whole to the blade that covers most of it: (tag or -1, mean across, mean along)."""
    def cells(a):
        return a.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, S * S)
    tag, s, t = (cells(a) for a in canvas)
    count = np.stack([(tag == i).sum(-1) for i in range(tags)], -1)
    best = np.where(count.sum(-1) >= need * S * S, count.argmax(-1), -1)
    mine = tag == best[..., None]
    n = np.maximum(1, mine.sum(-1))
    return best, (s * mine).sum(-1) / n, (t * mine).sum(-1) / n


def trillium_leaves(T, x, y, r, spin, tilt=0.5, light=0.0):
    """The whorl of three broad pointed leaves under the flower."""
    c = new_canvas()
    order = sorted(range(3), key=lambda i: math.sin(spin + i * 2.0944))
    for i in order:
        blade(c, (x, y), r, spin + i * 2.0944, tilt, math.pi / 2, -0.10, 0.40, i, 0.80)
    best, s, t = pixels(c, 3)
    for i in range(3):
        a = spin + i * 2.0944
        lit = 4.6 + 1.1 * (math.cos(a) * SUN[0] + 0.6 * math.sin(a) * SUN[1]) + light
        side = np.sign(math.sin(a) * SUN[0] - math.cos(a) * SUN[1]) or 1
        tone = lit + np.where(-s * side > 0.12, 1.4, np.where(-s * side < -0.35, -1.2, 0)) - 1.6 * (1 - t) ** 2
        T.put(best == i, 'tn_leaf', whole(tone))


def trillium(T, x, y, r, spin, squash, face, light=0.0, rim=None, cup=0.28):
    """One white trillium: three broad wavy petals round a small yellow heart. (x, y): the heart; r: a petal's length;
    spin: the first petal's angle; squash: 1 seen straight on, 0.4 from the side; face: where the flower looks."""
    c = new_canvas()
    fx, fy = math.cos(face), math.sin(face)
    angles = [spin, spin + 2.17, spin + 4.14]           # never an even three-way star
    sizes = [1.0, 0.93, 1.06]
    order = sorted(range(3), key=lambda i: math.cos(angles[i] - face))
    for i in order:
        blade(c, (x, y), r * sizes[i], angles[i], squash, face, cup, 0.43, i, 0.82, 0.05)
    best, s, t = pixels(c, 3)
    on = best >= 0
    if rim is not None:
        pad = np.pad(on, 1)
        T.put((pad[:-2, 1:-1] | pad[1:-1, :-2]) & ~on & rim, 'tn_leaf', 1.6)
    for k, i in enumerate(order):
        a = angles[i]
        lit = 8.3 + 1.2 * (math.cos(a) * SUN[0] + math.sin(a) * SUN[1]) + light
        side = np.sign(math.sin(a) * SUN[0] - math.cos(a) * SUN[1]) or 1
        tone = lit + np.where(-s * side < -0.45, -1.8, 0) - 2.6 * ease((0.42 - t) / 0.35)
        T.put(best == i, 'tn_petal', whole(np.clip(tone, 2, 9.8)))
        for j in order[k + 1:]:                         # the shade a nearer petal throws
            p = np.pad(best == j, 1)
            edge = (best == i) & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:])
            T.put(edge, 'tn_petal', 3.4)
    hx, hy = x + 0.10 * r * fx * (1 - squash), y + 0.10 * r * fy * (1 - squash)
    if r >= 6:
        for dx, dy, v in ((0, 0, 7.8), (1, 0, 6.6), (0, 1, 6.2), (-1, 1, 7.4)):
            T.dot(hx + dx, hy + dy, 'tn_lamp', v)
    else:
        T.dot(hx, hy, 'tn_lamp', 7.4)
        T.dot(hx + 1, hy, 'tn_lamp', 6.2)


def stem(T, x0, y0, x1, y1):
    n = int(2 * max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(x0 + (x1 - x0) * (i / n) ** 1.3, y0 + (y1 - y0) * i / n, 'tn_leaf', 6.0)


def plant(T, F, nod=0, rim=None):
    """One whole plant: (x, y, r, spin, squash, face), the leaves' (dx, dy, r, spin). nod: rows the flower dips."""
    x, y, r, spin, squash, face, (dx, dy, lr, lspin) = F
    trillium_leaves(T, x + dx, y + dy, lr, lspin)
    stem(T, x, y + nod, x + dx, y + dy)
    trillium(T, x, y + nod, r, spin, squash, face, rim=rim)


VIOLET = {'a': ['vw.v', 'uvyw', '.vu.'], 'b': ['v.w', 'wyv', 'uv.'], 'c': ['vw', 'uv'], 'd': ['.v', 'wu']}
VIOLET_INK = {'u': ('tn_violet', 3.4), 'v': ('tn_violet', 5.2), 'w': ('tn_violet', 7.0), 'y': ('tn_lamp', 7.6)}


def violets(T, spots):
    """Small violets low in the moss, each over a round dark leaf."""
    for x, y, kind in spots:
        for dx, dy in ((-1, 1), (0, 1), (1, 1), (2, 1), (-1, 0), (2, 0), (0, 2), (1, 2)):
            T.dot(x + dx, y + dy, 'tn_leaf', 2.0 if dy < 2 else 3.6)
        T.sprite(VIOLET[kind], x - 1, y + 1, VIOLET_INK)


# ---- the salamander

SAL = {'o': ('tn_rust', 5.4), 'O': ('tn_rust', 6.5), 'r': ('tn_rust', 4.2), 's': ('tn_rust', 2.4),
       'e': ('tn_rust', 0.4), 'l': ('tn_rust', 5.2)}
POSES = {
    'rest': ['.....r..OO',
             '...oOsOOeO',
             'ooooOOsOO.',
             'o...r..r..'],
    'up':   ['........OO',
             '.....r.OeO',
             '...oOsOOO.',
             'ooooOOsO..',
             'o...r..r..'],
    'a':    ['....r...OO',
             '...oOsOOeO',
             'ooooOOsOO.',
             'o....r..r.'],
    'b':    ['......r.OO',
             'o..oOsOOeO',
             '.oooOOsOO.',
             '...r..r...'],
    'bend': ['.OO.....',
             'OeOO.r..',
             '.OOsO...',
             '..rOOs..',
             '...OOoo.',
             '..r..ooo'],
}


def salamander(T, P, p):
    """The salamander at pose p: rests, lifts its head, walks a few steps along the stone, turns and comes back."""
    pose, dx, flip = sal_at(p)
    x, foot = P['sal']
    rows = POSES[pose]
    T.sprite(rows, x + dx, foot, SAL, flip=flip)


def sal_at(p):
    """(pose, columns from its spot, facing left)."""
    if p < 3 or p >= 26:
        return 'rest', 0, False
    if p < 6:
        return 'up', 0, False
    if p < 10:
        return 'ab'[p % 2], p - 5, False
    if p < 12:
        return 'rest', 4, False
    if p < 14:
        return 'bend', 5, False
    if p < 17:
        return 'rest', 4, True
    if p < 21:
        return 'ab'[p % 2], 20 - p, True
    if p < 24:
        return 'rest', 0, True
    return 'bend', 1, True


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 3.6), (14, 4.9), (28, 6.2), (40, 6.6)], warm=(18, 11, 20, 1.5),
        far=[(0, 12), (14, 18), (30, 21), (46, 18), (64, 9)], mid=[(0, 17), (16, 24), (34, 27), (50, 22), (64, 14)],
        trunks=[(7, 2.2, 5.6, 30), (25, 1.6, 6.2, 30), (35, 2.0, 5.2, 30), (47, 3.2, 3.8, 32), (59, 4.6, 2.4, 34)],
        beams=[(-8, 5, 1.0), (12, 6, 1.3), (33, 3.4, 0.8)],
        glow=(46, 40), drop=(8, 1, 22), left=[(37, 24), (34, 31), (33, 38), (36, 45), (39, 52), (38, 58), (34, 64)],
        right=[(42, 24), (46, 31), (51, 38), (57, 45), (62, 52), (66, 58), (68, 64)],
        steps=[([(30, 28.6), (50, 29.4)], [(30, 4), (50, 4)], [(39, 43)]),
               ([(30, 37), (44, 38), (58, 39)], [(30, 5), (58, 5)], [(42, 51)]),
               ([(34, 47.4), (50, 48), (66, 46.6)], [(34, 5), (66, 6)], [(46, 58)])],
        lean=0.15,
        bank=[(0, 27), (14, 27), (28, 30), (38, 37), (48, 60)], edge=[(34, 24), (35, 32), (34, 40), (37, 50), (40, 56), (38, 64)],
        stones=[(61, 32, 8, 6.4, 1, 0.65, 3.2), (57, 39, 5, 4, 3, 0.55, 3.0),
                (63, 48, 4.4, 6, 6, 0.55, 2.8)],
        rest=(52, 62, 11.5, 7), sal=(46, 61), over=[(0, 28), (34, 29), (42, 27.4), (52, 29), (64, 25)],
        plants=[(26, 27, 5.6, 0.75, 0.8, 0.9, (0, 6, 6.5, 0.4)), (8, 31, 8.6, -0.95, 0.8, 0.3, (1, 9, 10, 2.8)),
                (24, 43, 10.5, 0.15, 0.86, 0.9, (1, 11, 13, 0.1)), (9, 52, 9.4, 0.95, 0.84, 2.6, (1, 10, 12, 0.7)),
                (31, 58, 6.6, 0.8, 0.66, -1.2, (0, 6, 8, 2.5))],
        nod=1, violets=[(17, 33, 'b'), (3, 43, 'b'), (36, 50, 'b'), (18, 60, 'a'), (16, 29, 'c'), (33, 37, 'c'), (12, 43, 'b'), (22, 62, 'c'), (37, 46, 'd')]),
    False: dict(
        sky=[(0, 3.3), (10, 4.1), (24, 5.5), (36, 6.5)], warm=(26, 16, 24, 0.9),
        far=[(0, 24), (14, 29), (30, 31), (46, 29), (64, 22)], mid=[(0, 28), (16, 33), (34, 35), (50, 32), (64, 26)],
        trunks=[(3, 3.4, 4.6, 40), (8, 1.4, 6.0, 38), (61, 4.4, 3.0, 42), (56, 1.6, 5.2, 38)],
        beams=[(-8, 5, 0.8), (12, 7, 0.9)],
        glow=(47, 46), drop=(7, 9, 31), left=[(39, 33), (37, 38), (36, 44), (39, 50), (41, 56), (37, 64)],
        right=[(43, 33), (47, 38), (53, 44), (59, 50), (64, 56), (67, 64)],
        steps=[([(30, 36.6), (50, 37.2)], [(30, 4), (50, 4)], [(42, 45)]),
               ([(30, 43), (44, 43.8), (58, 44.4)], [(30, 4), (58, 4)], [(43, 52)]),
               ([(34, 51), (50, 51.6), (66, 50.4)], [(34, 4), (66, 5)], [(47, 59)])],
        lean=0.15,
        bank=[(0, 36), (14, 36), (28, 38.6), (38, 44), (48, 62)], edge=[(36, 33), (37, 40), (36, 46), (39, 54), (41, 58), (38, 64)],
        stones=[(60, 41, 6, 5, 1, 0.65, 3.2), (56, 47, 4.4, 3, 3, 0.55, 3.0),
                (63, 50, 4, 5, 6, 0.55, 2.8)],
        rest=(53, 64, 11, 7.6), sal=(47, 62), over=[(0, 37), (36, 37.4), (43, 35.6), (52, 37), (64, 34)],
        plants=[(27, 38, 5.4, 0.45, 0.84, 2.4, (0, 5, 6, 0.4)), (7, 40, 7.8, -0.95, 0.8, 0.3, (1, 8, 9, 2.8)),
                (22, 50, 9, 0.15, 0.86, 0.9, (1, 9, 11, 0.1)), (8, 58, 7.8, 0.95, 0.84, 2.6, (1, 8, 10, 0.7)),
                (32, 59, 6.2, 0.35, 0.78, 0.8, (0, 5, 7, 2.5))],
        nod=1, violets=[(16, 43, 'b'), (34, 50, 'a'), (35, 45, 'c'), (18, 39, 'c'), (33, 54, 'c')]),
}
NOD = {17: 1, 18: 2, 19: 2, 20: 1, 21: 1}      # the rows the struck flower dips, by pose
DROP = {13: 0.0, 14: 0.3, 15: 0.65, 16: 1.0}   # how far the drop has fallen, by pose


def swell(p):
    """The light on the creek, 0..1: rises to the middle of the loop and sinks again."""
    return 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        B = Tones()
        haze_sky(B, P['sky'], P['warm'])
        crowns(B, P['far'], 46, 6.0, 7.2, 2, 8)
        crowns(B, P['mid'], 46, 4.6, 7.0, 7, 6)
        for i, (x, w, step, foot) in enumerate(P['trunks']):
            trunk(B, [(x, -1, w), (x + 0.6, foot * 0.6, w * 1.05), (x + 0.2, foot, w * 1.5)], step - 1.0, seed=i)
        G = Tones()
        crest = np.round(curve(P['over'], XX) + 1.6 * (vn(XX, 0 * XX, 2.6, 71) - 0.5))
        B.put(YY >= crest, 'tn_moss', whole(3.6 + 2.4 * (vn(XX, YY, 2.4, 70) - 0.5) + 1.6 * (YY <= crest + 1)
                                            - 1.6 * ease((YY - crest) / 14)))
        bank(G, P['bank'], P['edge'], 3)
        R = Tones()
        for cx, cy, rx, ry, seed, moss, step in P['stones']:
            boulder(R, cx, cy, rx, ry, seed, moss, step)
        cx, cy, rx, ry = P['rest']
        boulder(R, cx, cy, rx, ry, 11, 0.0, 1.5, square=2.8)
        violets(G, P['violets'])
        _STILL[art] = im, B, G, R
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im0, B, G, R = still(art)
    im = im0.copy()
    beam = shafts(P['beams'])
    B.lay(im, beam)
    creek(P, p, swell(p)).lay(im)
    G.lay(im, 0.8 * beam)
    R.lay(im, 0.8 * beam)
    F = Tones()
    salamander(F, P, p)
    for i, plan in enumerate(P['plants']):
        plant(F, plan, NOD.get(p, 0) if i == P['nod'] else 0, G.step >= 0)
    if p in DROP:
        x, top, low = P['drop']
        y = top + round((low - top) * DROP[p])
        for j, v in ((0, 8.6), (1, 9.6), (2, 7.4)):
            F.dot(x, y + j - 1, 'tn_petal', v)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'flowers')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items()}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.5
    skies = {'haze': [(y, pk.shade('tn_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
