"""okc-canal-dusk: a small water taxi on the canal between old brick warehouses in Oklahoma City at dusk, for the Oklahoma series.

The picture. The canal comes toward us as a broad ribbon of blue-violet water between two rows of red-brick warehouses, three and four floors high, their tall windows lit here and there. The walls run toward one
point right of the middle, where a plain flat footbridge crosses against the last rose of the sky. One small open boat, teal and cream, with a light flat roof on thin posts, a driver and a lamp at the
stern, glides toward us. The trees on both walks are wound with tiny warm lights that follow trunk and limbs and never blink; a few people walk, and two sit at a cafe table under an awning.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The boat glides forward a few pixels, a soft wake opens behind it and the reflected light breaks there. The passenger in the bow waves; a
person on the bridge waves back. The two ducks turn to look. The boat idles and drifts back to its place as the water settles.

The face. Tall warehouses stand in the side columns; between them lies plain dusk sky behind the clock and the date. Everything else is below row 28.

For copying: warehouses (a brick wall in perspective from hand-placed window columns), lit_tree (limbs by hand, lights along them), canal (sky and walls turned over on the water), glints (window light as broken
level dashes), taxi (the boat). Tones, uncross and the small helpers come from tallgrass_bison.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'okc-canal-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Oklahoma City Canal", "category": "creative",
        "description": "A small water taxi glides along the canal between old brick warehouses in Oklahoma City at dusk, warm lights wound through the trees. "
                       "#oklahoma #canal #pixelart"}
# the series' dusk pair, light on dark: an ice-blue clock and a wild-rose date
TEXT = ('#D4ECFF', '#FFBCCE')

# The first five ramps are the series' own (tallgrass_bison.py); the ok_canal_ ones are this picture's.
pk.register_ramps({
    # dusk and night sky: night blue (0-2), slate indigo (3-4), violet (5-6), rose (7), peach ember (8-10)
    'ok_dusk': pk.make_ramp(['#0B1030', '#19244E', '#33407A', '#625896', '#A66C98', '#E6947A', '#FFCE8C']),
    # blue-green pool, here the boat's teal paint: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # river and puddle water, here dark glass: slate ink (0-2), slate blue (3-5), lilac (6), peach shine (7-8), gold (9-10)
    'ok_river': pk.make_ramp(['#1C2850', '#3A5080', '#6A80AC', '#A8A0BE', '#ECBCA4', '#FFE6B4']),
    # lamps, floodlights, lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ok_lamp': pk.make_ramp(['#2C1842', '#6C2E4E', '#B8543E', '#F0923A', '#FFCE64', '#FFF6CC']),
    # old red brick from evening shade to lamplight: plum (0-2), brick red (3-5), terracotta (6-7), amber (8-10)
    'ok_canal_brick': pk.make_ramp(['#24163E', '#4E2446', '#863848', '#B4503F', '#DE8450', '#FFCB84']),
    # the canal: ink blue (0-1), blue-violet (2-4), violet (5-6), rose (7-8), peach (9-10)
    'ok_canal_water': pk.make_ramp(['#0E1640', '#1F2A62', '#39408A', '#6656A0', '#AE7098', '#F2A488']),
    # brick turned over in the water: ink violet (0-2), wine (3-5), dull rose (6-8)
    'ok_canal_deep': pk.make_ramp(['#121540', '#261E50', '#44285A', '#6C3A60', '#A05E6C']),
    # stone walks and coping at dusk: violet (0-3), mauve (4-5), rose stone (6-7), lamplit buff (8-10)
    'ok_canal_stone': pk.make_ramp(['#221E4A', '#423A6C', '#74608A', '#B48A90', '#ECBE92', '#FFE8BC']),
    # leaves at dusk, dark to lit from inside by the small lights: ink teal (0-2), deep leaf (3-5), olive gold (6-10)
    'ok_canal_leaf': pk.make_ramp(['#0C1C3C', '#14384A', '#24584C', '#58743E', '#B09A48', '#F4CC74']),
    # cream paint: blue-violet shade (0-3), lilac (4-5), cream (6-10)
    'ok_canal_cream': pk.make_ramp(['#3A3868', '#75709C', '#B8A8B8', '#F0D8BC', '#FFF4D8']),
})
FINE = ('ok_dusk', 'ok_canal_water')  # laid in quarter steps; the others in half steps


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


# ---- the warehouses. Every height is a slope: rows above the horizon for each column away from the vanishing point, so one number makes a line that runs toward it

def warehouses(T, vp, walls):
    """Brick fronts in perspective, far ones first. Each: x0, x1 its columns; top, foot the slopes of its parapet and its foot; step, seed its brick; floors [(slope of the sill, slope of the head)];
    cols [(first column, columns wide, a step of light or None for each floor)]; coping the tone of the top course."""
    vx, hz = vp
    for w in walls:
        x0, x1 = w['x0'], w['x1']
        out = max(abs(x0 - vx), abs(x1 - vx))

        def up(slope, d, soft=w.get('soft', 0.5)):
            """The row of a level line of the wall. Lines above the eye fall only part of the way that true perspective would take them, or a steep flat parapet reads as a pitched roof."""
            return round(hz - slope * (d + (out - d) * soft * (slope > 0)))
        for x in range(max(0, x0), min(N - 1, x1) + 1):
            d = abs(x - vx)
            top, foot = up(w['top'], d), round(hz + w['foot'] * d)
            for y in range(max(0, top), foot + 1):
                course = math.floor((hz - y) / (d + (out - d) * 0.5) * w.get('courses', 18))
                b = math.floor(w.get('bond', 420) / d + 0.5 * (course % 2))
                s = w['step'] + 1.3 * (float(_hash(b, course, w['seed'])) - 0.5) * min(1, d / 18)
                s += 1.1 * max(0, 1 - (foot - y) / (0.34 * d + 1))      # lamplight from the walk
                if y == top:
                    s = w.get('coping', 6.0)
                elif y == top + 1 and d > 9:
                    s = w['step'] - 1.4
                T.dot(x, y, 'ok_canal_brick', s)
            if x in (x0, x1) and w.get('edge', x0) == x:
                for y in range(max(0, top), foot + 1):
                    T.dot(x, y, 'ok_canal_brick', w['step'] + 1.4)
        for c0, n, lights in w.get('cols', ()):
            d = abs(c0 + (n - 1) / 2 - vx)
            for (lo, hi), s in zip(w['floors'], lights):
                a, b = up(hi, d), up(lo, d)
                for y in range(a, b + 1):
                    for x in range(c0, c0 + n):
                        if y == a and n > 2 and x in (c0, c0 + n - 1):
                            continue                         # the low brick arch
                        if s is None:
                            T.dot(x, y, 'ok_river', 1.6 + 1.0 * (x - c0 + y - a < 2))
                        else:
                            T.dot(x, y, 'ok_lamp', s - 1.2 * (y == a) - 0.6 * (y == b))
                if b - a > 1:
                    for x in range(c0, c0 + n):
                        T.dot(x, b + 1, 'ok_canal_brick', 6.0 if s is None else 7.0)


def bank(T, vp, side, wall, kerb, water, x_end):
    """One walk: from the foot of the wall to the kerb, then the low stone wall down to the water, as slopes; from the panel's edge to column x_end."""
    vx, hz = vp
    for x in (range(0, x_end + 1) if side < 0 else range(x_end, N)):
        d = abs(x - vx)
        a, b, c = round(hz + wall * d) + 1, round(hz + kerb * d), round(hz + water * d)
        for y in range(a, c + 1):
            if y < b:
                T.dot(x, y, 'ok_canal_stone', 4.6 + 0.8 * round(float(vn(x * 0.5, y * 1.5, 2.0, 3)) * 2) / 2)
            elif y == b:
                T.dot(x, y, 'ok_canal_stone', 7.0)
            else:
                j = math.floor(150 / d + 0.5 * ((y - b) // 2 % 2))
                T.dot(x, y, 'ok_canal_stone', (0.6 if y == c else 2.4 + 0.9 * float(_hash(j, (y - b) // 2, 5))))


def water_line(P, x):
    """The row of the water's edge at column x."""
    vx, hz = P['vp']
    return hz + P['edge'][0 if x < vx else 1] * abs(x - vx)


def canal(T, P):
    """The water: the sky turned over down its middle, the brick walls turned over on both sides, all in level ripples."""
    vx, hz = P['vp']
    for y in range(int(hz) + 1, N):
        for x in range(N):
            if y <= water_line(P, x) or y < P['far']:
                continue
            q = x + 2.2 * (float(vn(x * 0.16, y * 0.9, 1.0, 12)) - 0.5) * (1 + (y - hz) / 12)
            d = abs(q - vx)
            side = 0 if q < vx else 1
            lip = P['mirror'][side] * d                      # where the parapet's reflection ends
            up = 2 * hz - y
            rip = round((float(vn(x * 0.13, y * 1.0, 1.0, 31)) - 0.5) * 4) / 2
            if y - hz > lip:
                s = float(np.interp((y - hz) / (N - hz), [0, 0.12, 0.3, 0.6, 1], [8.2, 7.0, 5.4, 3.9, 2.9]))
                T.dot(x, y, 'ok_canal_water', s + 0.55 * rip)
            else:
                s = 4.2 - 1.6 * (y - hz) / (N - hz) + 0.6 * rip
                T.dot(x, y, 'ok_canal_deep', s)


# ---- trees: limbs by hand, leaves in loose dusk clumps, small lights along trunk and limbs
def trail(path):
    """The pixels of a bent line, one after another."""
    out = []
    for a, b in zip(path, path[1:]):
        for q in pk.line(*a, *b):
            if not out or out[-1] != q:
                out.append(q)
    return out


def lit_tree(T, tree, part):
    """part 'leaves': the dark crown behind; 'wood': the trunk, the limbs and their lights, then a few leaves in front."""
    if part == 'leaves':
        for i, (x, y, rx, ry, s) in enumerate(tree['leaves']):
            r = np.hypot((XX - x) / rx, (YY - y) / ry) + 0.75 * (vn(XX, YY, 1.7, 40 + i + tree['seed']) - 0.5)
            tone = s + 1.2 * (YY < y - 0.3 * ry) - 1.0 * (YY > y + 0.45 * ry) + 1.4 * (vn(XX, YY, 1.5, 60 + i) > 0.62)
            T.put(r < 1, 'ok_canal_leaf', whole(tone, 2))
        return
    lights = []
    for n, (path, wide) in enumerate(tree['limbs']):
        line = trail(path)
        for x, y in line:
            for i in range(wide):
                T.dot(x + i, y, 'ok_canal_brick', 1.0 + 1.4 * (i == 0))
        skip = tree['gaps'][n]
        for k, (x, y) in enumerate(line):                    # the string winds round the wood: a light every second row, on either side by turns
            if k % 2 == n % 2 and k // 2 not in skip:
                lights.append((x + (k // 2 % wide if wide > 1 else 0), y, (8.8, 7.2, 8.0)[(k // 2 + n) % 3]))
    glow = np.zeros((N, N))
    for x, y, s in lights:
        glow = np.maximum(glow, np.clip(1.3 - np.hypot(XX - x, YY - y) / 2.4, 0, 1))
    own = (T.name == T.index('ok_canal_leaf')) & (T.step >= 0)
    T.step[own] += whole(2.0 * glow, 2)[own]
    for x, y, s in lights:
        T.dot(x, y, 'ok_lamp', s)


# ---- the footbridge
def footbridge(T, B):
    """A plain flat bridge: one lit row of deck over one dark row, a thin rail with posts that stop at the deck. rise: rows the deck climbs to its middle."""
    x0, x1, y0, rise = B
    mid = (x0 + x1) / 2
    for x in range(x0, x1 + 1):
        y = y0 - (rise if abs(x - mid) < (x1 - x0) * 0.27 else 0)
        T.dot(x, y, 'ok_canal_stone', 7.6)
        T.dot(x, y + 1, 'ok_canal_stone', 1.2)
        T.dot(x, y - 3, 'ok_canal_stone', 3.0)
        if (x - x0) % 3 == 0:
            for j in (1, 2):
                T.dot(x, y - j, 'ok_canal_stone', 2.0)


# ---- the boat, drawn column by column: the bow at the left and nearer, every line climbing a little toward the stern
#    H hull, teal; h its lit bow; C cream strip; R roof; r its edge; P post; k waterline
def taxi(T, B, dx, dy, wave):
    n, x0, f = B['long'], B['at'][0] + dx, B['at'][1] + dy
    climb, deep, gap = B['climb'], B['deep'], B['gap']
    line = [f - round(i * climb / (n - 1)) for i in range(n)]
    rail = [line[i] - deep + (1 if i > n * 0.55 else 0) for i in range(n)]
    a, b = B['roof']
    under = f - deep - gap                                    # the row of the roof's edge at its near end
    roof = {i: under - round((i - a) * B['tilt'] / (b - a)) for i in range(a, b + 1)}
    for i in range(a, b + 1):                                 # inside: the warm dusk under the roof
        for y in range(roof[i] + 1, rail[i]):
            T.dot(x0 + i, y, 'ok_canal_water', 2.6 if y < rail[i] - 2 else 1.4)
    for i in range(n):
        low = line[i]
        for y in range(rail[i], low + 1):
            if i == 0 and (y == rail[i] + 0 or y >= low - 0):
                continue
            if y == rail[i]:
                T.dot(x0 + i, y, 'ok_canal_cream', 8.4 if i < n * 0.6 else 7.4)
            elif y == low:
                T.dot(x0 + i, y, 'ok_canal_water', 0.0)
            else:
                T.dot(x0 + i, y, 'ok_pool', (5.2 if i < 4 else 4.0) - 1.1 * (y == low - 1))
    for i in range(1, n - 1):                                 # its colours turned over in the water, as broken level dashes
        for q, ramp, s in ((1, 'ok_pool', 2.6), (3, 'ok_canal_cream', 3.4)):
            if (i + q) % 7 < (4 if q == 1 else 3) and line[i] + q < N and T.step[line[i] + q, x0 + i] >= 0:
                T.dot(x0 + i, line[i] + q + (1 if q == 1 else 0), ramp, s)
    for q in (2, 4, 6):                                       # and its lamp's light
        T.dot(x0 + n - 1 + (q // 2) % 2, line[-1] + q, 'ok_lamp', 7.0 - 0.4 * q)
        T.dot(x0 + n - (q // 2) % 2, line[-1] + q, 'ok_lamp', 5.2 - 0.4 * q)
    for i, (kind, ink) in B['crew'].items():
        base = rail[i] - 1
        art = B['people'][kind if not (kind == 'bow' and wave) else 'wave' + str(wave)]
        for j, row in enumerate(art):
            for c, ch in enumerate(row):
                if ch in ink:
                    T.dot(x0 + i + c - (len(row) - 2 if len(row) > 3 else 0), base - len(art) + 1 + j, *ink[ch])
    for i in B['posts']:
        for y in range(roof[i] + 1, rail[i]):
            T.dot(x0 + i, y, 'ok_canal_cream', 5.4)
    for i in range(a, b + 1):
        T.dot(x0 + i, roof[i], 'ok_canal_cream', 4.6)
        T.dot(x0 + i, roof[i] - 1, 'ok_canal_cream', 9.0 if i < b - 1 else 7.6)
        if a + 1 < i:
            T.dot(x0 + i, roof[i] - 2, 'ok_canal_cream', 7.4)
    i = B['lamp']
    T.dot(x0 + i, rail[i] - 1, 'ok_lamp', 9.6)
    T.dot(x0 + i, rail[i] - 2, 'ok_lamp', 8.0)


def awning(T, x0, x1, y, tall, vp, ramp, step):
    """A plain sloping cloth over a ground-floor window, its hem falling toward the viewer with the wall."""
    for x in range(x0, x1 + 1):
        a = round(vp[1] - y * abs(x - vp[0]))
        for j in range(tall):
            if j < tall - 1 or (x - x0) % 3 < 2:              # a hem in soft scallops
                T.dot(x, a + j, ramp, step + 1.4 * (j == 0) - 1.2 * (j == tall - 1))


def who(hair, skin, coat, shade):
    return {'h': hair, 's': skin, 'c': coat, 'd': shade}


SKIN, TAN, DEEP = ('ok_canal_stone', 8.4), ('ok_canal_stone', 7.2), ('ok_canal_brick', 5.6)
DARK, AUBURN = ('ok_canal_brick', 0.0), ('ok_canal_brick', 3.6)
CORAL, BLUE, SAND, JADE = ('ok_canal_brick', 6.6), ('ok_river', 4.2), ('ok_canal_cream', 6.2), ('ok_pool', 5.6)
FOLK = [who(('ok_canal_brick', 4.4), SKIN, SAND, ('ok_canal_cream', 4.4)), who(DARK, TAN, CORAL, ('ok_canal_brick', 4.6)), who(AUBURN, SKIN, JADE, ('ok_pool', 3.8)), who(DARK, DEEP, SAND, ('ok_canal_cream', 4.4)),
        who(DARK, SKIN, BLUE, ('ok_river', 2.6))]

# ---- the people on the walks and the bridge: small, plain, of today
SMALL = {'stand': ['.h', '.s', 'cd', 'cd', '.t', '.t'], 'walk': ['.h.', '.s.', 'cd.', 'cd.', '.tt', 't.t'], 'sit': ['h.', 's.', 'cd', 'ct', '.t'],
         'bridge': ['hh..', 'hs..', 'cc..', 'cc..', 'tt..'], 'bridgeup': ['..s.', 'hhc.', 'hsc.', 'cc..', 'cc..', 'tt..'], 'bridgeout': ['...s', 'hhc.', 'hsc.', 'cc..', 'cc..', 'tt..'],
         'cafe': ['hh....kk', 'hs.yy.sk', 'cc.ww.mm', 'cdwwwwnm', 'cd.vv.nm', 'tt.vv.tt']}


def person(T, kind, x, foot, ink, flip=False):
    rows = SMALL[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in ink:
                T.dot(x + i, foot - len(rows) + 1 + j, *ink[ch])


# two ducks, side on: a green head, a brown one; h head, e cheek, o bill, b back, w flank, l pale breast, u the dark water under them
DUCK = {'right': ['....hh.', 'b...heo', 'bbbbll.', '.wwwwl.', 'uuuuuu.'], 'half': ['...hh..', 'b..ee..', 'bbbbll.', '.wwwwl.', 'uuuuuu.'],
        'left': ['.hh....', 'oeh...b', '.llbbbb', '.lwwww.', '.uuuuuu']}
DRAKE = {'h': ('ok_pool', 3.4), 'e': ('ok_pool', 4.8), 'o': ('ok_lamp', 6.4), 'b': ('ok_canal_stone', 5.4), 'w': ('ok_canal_stone', 8.0), 'l': ('ok_canal_brick', 4.6), 'u': ('ok_canal_water', 0.4)}
HEN = {'h': ('ok_canal_brick', 4.6), 'e': ('ok_canal_stone', 7.0), 'o': ('ok_lamp', 5.6), 'b': ('ok_canal_brick', 5.2), 'w': ('ok_canal_stone', 7.0), 'l': ('ok_canal_brick', 6.4), 'u': ('ok_canal_water', 0.4)}


def lay_sprite(T, rows, x, y, key, flip=False):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in key:
                T.dot(x + i, y + j, *key[ch])


CREW_L = {'bow': ['.hh.', '.ss.', 'cccd', 'cccd'], 'wave1': ['.s...', '.chh.', '.css.', '.cccd', '.cccd'], 'wave2': ['s....', '.chh.', '.css.', '.cccd', '.cccd'],
          'sit': ['hh.', 'ss.', 'ccd', 'ccd'], 'drive': ['.hh', '.ss', 'ccd', 'ccd', 'ccd']}
# the boat: n columns long; climb: rows its lines rise to the stern; crew {column: (pose, colours)}
BOAT = {True: dict(long=25, at=(11, 56), climb=4, deep=5, gap=6, tilt=2, roof=(6, 23), posts=(6, 23), lamp=24,
                   crew={3: ('bow', dict(FOLK[1], h=FOLK[0]['h'], s=SKIN)), 8: ('sit', FOLK[0]), 12: ('sit', FOLK[2]), 16: ('sit', FOLK[3]), 20: ('drive', FOLK[4])}, people=CREW_L),
        False: dict(long=22, at=(13, 59), climb=3, deep=4, gap=5, tilt=1, roof=(6, 20), posts=(6, 20), lamp=21,
                    crew={3: ('bow', dict(FOLK[1], h=FOLK[0]['h'], s=SKIN)), 8: ('sit', FOLK[0]), 12: ('sit', FOLK[2]), 16: ('drive', FOLK[4])}, people=CREW_L)}
L = None
PLAN = {
    True: dict(
        vp=(40, 33), far=36, edge=(0.425, 0.60), mirror=(1.16, 2.2),
        sky=[(0, 2.0), (8, 3.1), (16, 4.6), (22, 6.0), (27, 7.4), (32, 8.6)],
        walls=[
            dict(x0=26, x1=31, top=0.62, foot=0.17, step=3.4, seed=4, floors=[(0.16, 0.36)], cols=[(28, 1, [7.0])]),
            dict(x0=19, x1=25, top=0.80, foot=0.17, step=4.2, seed=3, floors=[(-0.08, 0.10), (0.20, 0.38), (0.50, 0.68)], cols=[(20, 2, [7.4, L, 7.2]), (23, 2, [L, 7.4, L])]),
            dict(x0=11, x1=18, top=0.66, foot=0.17, step=3.2, seed=2, floors=[(-0.10, 0.08), (0.20, 0.40)], cols=[(12, 2, [7.2, 7.6]), (16, 2, [7.2, L])]),
            dict(x0=0, x1=10, top=0.80, foot=0.17, step=4.0, seed=1, floors=[(-0.12, 0.05), (0.15, 0.28), (0.37, 0.50), (0.59, 0.71)],
                 cols=[(1, 3, [7.4, 7.6, L, 7.2]), (6, 3, [7.4, L, 7.4, L])]),
            dict(x0=47, x1=51, top=1.0, foot=0.28, step=4.0, seed=6, edge=51, floors=[(-0.05, 0.25), (0.42, 0.75)], cols=[(48, 1, [7, L]), (50, 1, [L, 7.4])]),
            dict(x0=52, x1=63, top=1.36, foot=0.28, step=4.8, seed=5, edge=52, courses=13, bond=250,
                 floors=[(-0.16, 0.10), (0.28, 0.50), (0.62, 0.84), (0.96, 1.16)], cols=[(54, 2, [7.4, 7.4, L, L]), (58, 3, [7.4, L, 7.6, L]), (62, 2, [L, 7.2, L, 7.4])])],
        banks=[(-1, 0.17, 0.30, 0.425, 29), (1, 0.28, 0.43, 0.60, 48)],
        awnings=[(0, 5, 0.06, 4, 'ok_pool', 4.0), (57, 61, 0.14, 4, 'ok_canal_cream', 5.6)],
        trees=[dict(seed=1, leaves=[(13, 14, 7, 5, 2.4), (21, 17, 5, 4, 2.0), (7, 19, 5, 4, 1.8), (16, 21, 7, 3.5, 2.6)],
                    limbs=[([(15, 40), (14, 33), (15, 26)], 2), ([(14, 27), (10, 21), (6, 18)], 1), ([(16, 27), (20, 22), (23, 14)], 1), ([(15, 25), (17, 19), (14, 8)], 1), ([(11, 21), (9, 15), (10, 12)], 1)],
                    gaps=[(3,), (2,), (4,), (2, 6), (1,)]),
               dict(seed=2, leaves=[(58, 16, 6, 4.5, 2.4), (63, 20, 4, 4, 1.8), (53, 21, 4, 3.5, 2.2)],
                    limbs=[([(58, 40), (58, 33), (57, 27)], 2), ([(57, 28), (53, 23), (52, 17)], 1), ([(58, 27), (61, 21), (59, 11)], 1)],
                    gaps=[(4,), (1, 4), (3,)])],
        bridge=(28, 49, 29, 1),
        bridge_folk=(38, dict(FOLK[4], h=AUBURN)), folk=[('stand', 21, 38, FOLK[1], False), ('walk', 10, 40, FOLK[0], False), ('stand', 53, 38, FOLK[3], False)], cafe=(0, 43),
        glints=[(4, 7.2), (8, 6.4), (13, 7.4), (20, 6.8), (24, 6.0), (55, 7.0), (61, 7.6)],
        ducks=[(44, 50, 'drake'), (47, 57, 'hen')]),
}
PLAN[False] = dict(
    PLAN[True], vp=(38, 42), far=45, edge=(0.37, 0.56), mirror=(1.16, 2.0),
    sky=[(0, 2.0), (12, 2.9), (24, 4.0), (28, 4.9), (33, 6.4), (37, 7.6), (41, 8.6)],
    walls=[
        dict(x0=24, x1=28, top=0.80, foot=0.15, step=3.4, seed=4, floors=[(-0.05, 0.22), (0.38, 0.62)], cols=[(26, 2, [7.0, L])]),
        dict(x0=17, x1=23, top=0.60, foot=0.15, step=4.2, seed=3, floors=[(-0.08, 0.12), (0.24, 0.44)], cols=[(18, 2, [7.4, L]), (21, 2, [L, 7.4])]),
        dict(x0=9, x1=16, top=0.44, foot=0.15, step=3.2, seed=2, floors=[(-0.10, 0.07), (0.17, 0.32)], cols=[(10, 2, [7.2, 7.6]), (14, 2, [7.2, L])]),
        dict(x0=0, x1=8, top=0.88, foot=0.15, step=4.0, seed=1, floors=[(-0.11, 0.05), (0.18, 0.34), (0.42, 0.57), (0.65, 0.79)],
             cols=[(0, 3, [7.4, 7.6, L, 7.2]), (5, 3, [7.4, L, 7.4, L])]),
        dict(x0=46, x1=54, top=0.80, foot=0.26, step=4.0, seed=6, edge=54, floors=[(-0.05, 0.20), (0.38, 0.62)], cols=[(47, 1, [7, L]), (49, 2, [L, 7.4]), (52, 2, [7.2, L])]),
        dict(x0=55, x1=63, top=1.34, foot=0.26, step=4.8, seed=5, edge=55, courses=13, bond=250,
             floors=[(-0.14, 0.08), (0.28, 0.48), (0.60, 0.80), (0.92, 1.12)], cols=[(57, 2, [7.4, 7.4, L, L]), (61, 3, [7.4, L, 7.6, L])])],
    banks=[(-1, 0.15, 0.27, 0.37, 27), (1, 0.26, 0.40, 0.56, 46)],
    awnings=[(0, 4, 0.07, 4, 'ok_pool', 4.0), (60, 63, 0.12, 4, 'ok_canal_cream', 5.6)],
    trees=[dict(seed=1, leaves=[(13, 33, 5, 3.6, 2.4), (19, 33.5, 4.5, 3.4, 2.0), (9, 36, 4, 3, 1.8), (15, 37, 6, 2.6, 2.6)],
                limbs=[([(14, 48), (13, 43), (14, 39)], 2), ([(13, 40), (9, 35), (8, 31)], 1), ([(15, 40), (19, 36), (20, 31)], 1), ([(14, 39), (15, 34), (13, 30)], 1)],
                gaps=[(2,), (2,), (3,), (1,)]),
           dict(seed=2, leaves=[(58, 30, 5, 4, 2.4), (63, 33, 4, 4, 1.8), (54, 34, 3.5, 3, 2.2)],
                limbs=[([(58, 48), (58, 43), (57, 39)], 2), ([(57, 40), (54, 36), (54, 31)], 1), ([(58, 39), (61, 34), (59, 27)], 1)],
                gaps=[(3,), (1,), (3,)])],
    bridge=(27, 47, 39, 1), bridge_folk=(36, dict(FOLK[4], h=AUBURN)), folk=[('stand', 20, 46, FOLK[1], False), ('walk', 9, 48, FOLK[0], False), ('stand', 52, 46, FOLK[3], False)], cafe=(0, 51),
    glints=[(4, 7.2), (9, 6.4), (14, 7.4), (20, 6.8), (53, 6.8), (60, 7.6)],
    ducks=[(42, 52, 'drake'), (46, 58, 'hen')])

def glints(T, P, B, p):
    """Window and tree light on the water: level dashes under each light, on every second row, broken and out of line; near the boat's path they slip a column as the wake passes."""
    vx, hz = P['vp']
    for i, (x, s) in enumerate(P['glints']):
        top = int(water_line(P, x)) + 2
        for j, y in enumerate(range(top, min(N, top + 17), 2)):
            r, u = float(_hash(i, j, 77)), float(_hash(i, j, 91))
            if r < 0.08 + 0.06 * j or any(dx - 3 < x < dx + 8 and dy - 2 < y < dy + 6 for dx, dy, _ in P['ducks']):
                continue
            if B['at'][0] - 8 < x < B['at'][0] + 7 and y < B['at'][1] - B['deep'] + 3:
                continue                                     # keeps the passenger in the bow clear
            n = 2 + int(u * 2.4)
            c = x - n // 2 + int(r * 10) % 2 + stir(B, p, x, y)
            for q in range(n):
                T.dot(c + q, y, 'ok_lamp', s - 1.0 - 1.4 * (q in (0, n - 1)) - 0.12 * (y - top))


# the boat at each pose: columns forward (to the left), rows down
def glide(p):
    """Forward four pixels in eight poses, a rest, and the same way back on the eddy."""
    if p < 4:
        return 0
    if p < 12:
        return (p - 2) // 2
    if p < 20:
        return 4
    return max(0, 4 - (p - 18) // 2)


def stir(B, p, x, y):
    """How far a dash of light behind the boat has slipped at pose p: out once as the wake reaches it, back once as the water settles."""
    x0, f = B['at']
    if not (x0 - 5 <= x <= x0 + B['long'] + 13 and f - 7 <= y <= f + 7):
        return 0
    late = int((x0 + B['long'] + 13 - x) * 0.1)
    return (1 if y // 2 % 2 else -1) if 6 + late <= p < 18 + late else 0


def wake(T, P, B, p):
    """Two soft ripples that open behind the stern while the boat glides, and fade as it rests."""
    grow = float(np.interp(p, [4, 9, 15, 21], [0, 1, 1, 0], left=0, right=0))
    if grow <= 0.05:
        return
    x0, f = B['at'][0] - glide(p) + B['long'], B['at'][1] - B['climb'] + glide(p) // 4
    for i in range(int(14 * grow)):
        a = i // 4                                           # each ripple a few level dashes, four columns to a step
        if i % 4 == 3:
            continue
        for y in (f - 2 - a, f + 1 + a // 2):
            x = x0 + i + (1 if y > f else 0)
            if 0 <= x < N and 0 <= y < N and y > water_line(P, x) + 1:
                T.dot(x, y, 'ok_canal_water', 5.8 + 1.2 * grow - 0.12 * i)


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    T.put(YY < N, 'ok_dusk', whole(np.interp(YY, *zip(*P['sky'])), 4))
    vx, hz = P['vp']
    far = (YY > hz - 0.6 - 1.6 * vn(XX, 0 * XX, 2.2, 8)) & (YY <= P['far']) & (np.abs(XX - vx) < 14)
    T.put(far, 'ok_canal_leaf', whole(2.0 + 1.2 * vn(XX, YY, 2, 9), 2))
    canal(T, P)
    own = T.name == T.index('ok_canal_deep')                 # under each light the dark water is a little warmer
    for x, s in P['glints']:
        a = 2.2 * np.clip(1.25 - np.abs(XX - x) / 2.6, 0, 1) * np.clip(1.1 - (YY - water_line(P, x)) / 20, 0, 1)
        T.step[own] += whole(a, 2)[own]
    warehouses(T, P['vp'], P['walls'])
    for q in P['awnings']:
        awning(T, *q[:4], P['vp'], *q[4:])
    for b in P['banks']:
        bank(T, P['vp'], *b)
    for tree in P['trees']:
        lit_tree(T, tree, 'leaves')
    footbridge(T, P['bridge'])
    for tree in P['trees']:
        lit_tree(T, tree, 'wood')
    uncross(T)
    _STILL[art] = T
    return T


def frame_at(p, art):
    P, B, S = PLAN[art], BOAT[art], still(art)
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    G = Tones()
    glints(G, P, B, p)
    on = (G.step >= 0) & np.isin(T.name, [T.index('ok_canal_water'), T.index('ok_canal_deep')])
    for y, x in zip(*np.where(on)):
        T.dot(x, y, 'ok_lamp', G.step[y, x])
    wake(T, P, B, p)
    person(T, 'cafe', *P['cafe'], dict(FOLK[4], h=AUBURN, t=DARK, k=DARK, m=JADE, n=('ok_pool', 3.8), w=('ok_canal_cream', 7.4), v=('ok_canal_cream', 4.4), y=('ok_lamp', 8.6)))
    for kind, x, foot, ink, flip in P['folk']:
        person(T, kind, x, foot, dict(ink, t=DARK), flip)
    x, ink = P['bridge_folk']
    x0, x1, y0, rise = P['bridge']
    back = 14 <= p < 20
    person(T, ('bridgeup' if p % 2 else 'bridgeout') if back else 'bridge', x, y0 - rise - 1, dict(ink, t=DARK))
    for i, (x, y, kind) in enumerate(P['ducks']):
        a, z = 7 + 3 * i, 21 + 3 * i
        pose = 'left' if a < p < z else 'half' if p in (a, z) else 'right'
        lay_sprite(T, DUCK[pose], x, y, DRAKE if kind == 'drake' else HEN)
    g = glide(p)
    taxi(T, B, -g, g // 4, (1 + p % 2) if 8 <= p < 14 else 0)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'evening')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('ok_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
