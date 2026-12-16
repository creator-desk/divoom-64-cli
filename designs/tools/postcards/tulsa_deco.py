"""tulsa-deco: Art Deco towers in Tulsa in the last sun, for the Oklahoma series.

The picture. A small group of towers of the 1920s and 1930s, all invented, seen across a wide, quiet street. The tallest climbs in setbacks, its cream piers running up between tall dark strips of glass to a
crown of blue-green tile, with bold zigzags of teal and terracotta on each shoulder. A brick tower, a tiled one and plainer ones stand round it at unlike heights. The sun is low on the left: above the edge of the
shadow the stone is gold and rose, below it everything is violet-blue. Three street lamps have just come on, with soft pools on the pavement; a few windows and shops glow.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A flock of pigeons makes one wide turn round the tallest tower: pale in the sun on the near side, which we see higher up, dark once they
have turned and pass behind the tower. Two windows come on, one after the other, through plum and rose, and later go out. A walker crosses the lamps' pools, and leaves as a look-alike arrives.

The face. The tall tower rises in the right-hand column and the brick one in the left; plain dusk sky lies behind the clock and the date. The pigeons turn below row 28.

For copying: lay_tower (a tower from tiers of letters), MAT (each material in the sun and in the shade), zigzag, sunlit (the edge of the shadow), lamp_post and glow_steps, birds and BIRDS.
Tones, uncross and the small helpers come from tallgrass_bison.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tulsa-deco'
FRAMES, SPEED = 48, 200
META = {"title": "Tulsa Deco", "category": "creative",
        "description": "Art Deco towers in Tulsa catch the last sun, zigzags and terracotta, pigeons turning round the tallest as the street lamps come on. "
                       "#oklahoma #artdeco #pixelart"}
# the series' dusk pair, light on dark: an ice-blue clock and a wild-rose date
TEXT = ('#D4ECFF', '#FFBCCE')

# The first six ramps are the series' own (tallgrass_bison.py); the ok_tulsa_ ones are this picture's.
pk.register_ramps({
    # dusk and night sky: night blue (0-2), slate indigo (3-4), violet (5-6), rose (7), peach ember (8-10)
    'ok_dusk': pk.make_ramp(['#0B1030', '#19244E', '#33407A', '#625896', '#A66C98', '#E6947A', '#FFCE8C']),
    # blue-green pool: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8), foam (9-10)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # river and puddle water: slate ink (0-2), slate blue (3-5), lilac (6), peach shine (7-8), gold (9-10)
    'ok_river': pk.make_ramp(['#1C2850', '#3A5080', '#6A80AC', '#A8A0BE', '#ECBCA4', '#FFE6B4']),
    # terracotta and brick: plum shade (0-2), brick (3-4), terracotta (5-6), warm buff (7-8), cream (9-10)
    'ok_brick': pk.make_ramp(['#2C183C', '#5E2C42', '#944440', '#BE6C50', '#E2A276', '#FEDEAE']),
    # painted steel, trucks, boats, grain bins: navy (0-2), slate paint (3-5), pale blue-green (6-7), warm edge (8-10)
    'ok_steel': pk.make_ramp(['#151E40', '#2A4266', '#4A6E8E', '#82A2B0', '#C6D0C4', '#FFF2CC']),
    # lamps, floodlights, lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ok_lamp': pk.make_ramp(['#2C1842', '#6C2E4E', '#B8543E', '#F0923A', '#FFCE64', '#FFF6CC']),
    # cream stone from evening shade to the last sun: blue-violet (0-3), mauve and rose (4-6), gold (7-8), cream (9-10)
    'ok_tulsa_stone': pk.make_ramp(['#1E2454', '#3C4080', '#6C5C9C', '#B87898', '#F4B480', '#FFECBC']),
    # paving and asphalt under the lamps: night violet (0-2), mauve (3-4), rose (5-6), amber (7-8), cream (9-10)
    'ok_tulsa_road': pk.make_ramp(['#1C1E48', '#343468', '#5C4C80', '#A86C78', '#F0AC64', '#FFE8AC']),
    # a pigeon, turned away (0-2) and in the sun (6-9)
    'ok_tulsa_wing': pk.make_ramp(['#1A1A40', '#34346A', '#6C6896', '#B0A4BC', '#F0D8C4', '#FFF4DC']),
})
FINE = ('ok_dusk',)                   # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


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


# ---- the towers. Every letter is a material: its ramp, its step in the sun and its step in the shade.
#   C c cream stone, a pier and a recess; W a sunny edge; T t blue-green tile; R r terracotta; S dark glass; s the panel between two windows; B b warm brick; P p plain far stone
MAT = {'W': ('ok_tulsa_stone', 9.6, 3.6), 'C': ('ok_tulsa_stone', 8.6, 3.0), 'c': ('ok_tulsa_stone', 7.2, 2.4), 'T': ('ok_pool', 5.6, 2.9), 't': ('ok_pool', 3.8, 1.9),
       'R': ('ok_brick', 5.2, 2.6), 'r': ('ok_brick', 3.8, 1.8), 'S': ('ok_river', 1.7, 0.6), 's': ('ok_river', 2.6, 1.0),
       'B': ('ok_brick', 6.2, 2.9), 'b': ('ok_brick', 5.2, 2.3), 'P': ('ok_tulsa_stone', 6.8, 3.2), 'p': ('ok_tulsa_stone', 5.6, 2.7)}


def sunlit(x, y, line):
    """How much of the last sun reaches a place, 0 .. 1: all of it above the shadow's edge, none five rows below; the edge climbs a little to the right."""
    return float(ease((line - 0.05 * x - y + 2.5) / 5.0))


def lay_tower(T, tiers, line):
    """One tower from its tiers, top down: (first column, top row, last row, columns of the front as letters, columns of its shaded right side, ornament). The front's letters run down the whole tier;
    ornament: rows of letters by their place below the top, which replace them ('.' keeps the front). The side is out of the sun and one row lower at its far end."""
    for x0, top, foot, front, side, bands in tiers:
        n = len(front)
        for y in range(top, foot + 1):
            row = bands.get(y - top, front)
            for i in range(n):
                ch = row[i] if row[i] != '.' else front[i]
                ramp, sun, dim = MAT[ch]
                T.dot(x0 + i, y, ramp, dim + (sun - dim) * sunlit(x0 + i, y, line))
            for i in range(side):
                if y - top < (1 if i > side * 0.6 else 0):
                    continue
                ch = row[n - 1 - (i % 4)]
                ch = ch if ch != '.' else front[n - 1 - (i % 4)]
                ramp, sun, dim = MAT[ch]
                T.dot(x0 + n + i, y, ramp, dim - 0.5 + 0.30 * (sun - dim) * sunlit(x0 + i, y, line))


def rows(first, text):
    """Ornament rows from a drawing: {row below the top: letters}."""
    return {first + j: r for j, r in enumerate(text.split())}


def lay_rows(T, x, y, text, key):
    for j, r in enumerate(text.split()):
        for i, ch in enumerate(r):
            if ch in key:
                T.dot(x + i, y + j, *key[ch])


# ---- the street
def lamp_post(T, x, foot, tall):
    """A plain round globe on a post, no arm and no collar: a solid block, cream in the middle, its post dark."""
    for y in range(foot - tall + 1, foot + 1):
        T.dot(x, y, 'ok_river', 0.2)
    T.dot(x - 1, foot, 'ok_river', 0.2)
    T.dot(x + 1, foot, 'ok_river', 0.2)
    for j, r in enumerate(('npn', 'prq', 'nqn')):
        for i, ch in enumerate(r):
            T.dot(x - 1 + i, foot - tall - 2 + j, 'ok_lamp', {'n': 7.4, 'p': 8.6, 'q': 8.2, 'r': 9.8}[ch])


def glow_steps(lamps, pave):
    """The steps the lamps add: a soft level pool on the ground and a fainter round one on the wall behind."""
    out = np.zeros((N, N))
    for x, foot, tall in lamps:
        r = np.hypot((XX - x) / 10, (YY - foot - 0.5) / 4.2)
        out = np.maximum(out, np.where(YY >= pave, 5.2 * (1 - ease(r)), 0))
        r = np.hypot(XX - x, YY - (foot - tall - 1)) / 8
        out = np.maximum(out, np.where(YY < pave, 2.4 * (1 - ease(r)), 0))
    return whole(out, 2)


def zigzag(n, above, band, below, peak=3):
    """Rows of one bold zigzag for a front n columns wide: a 2 px band, mirrored about the middle, one material above it and one below."""
    out = []
    for y in range(peak + 2):
        r = ''
        for i in range(n):
            d = int(abs(i - (n - 1) / 2))
            h = peak - abs(d % (2 * peak) - peak)
            at = y - (peak - h)
            r += above if at < 0 else band if at < 2 else below
        out.append(r)
    return ' '.join(out)


def panels(front, first, last, every=5):
    """The panels between windows: every few rows the dark strips turn one shade lighter."""
    return {y: front.replace('S', 's') for y in range(first, last, every)}


def join(*parts):
    return {k: v for part in parts for k, v in part.items()}


H2, H6, H10 = 'CC', 'CCTTCC', 'CCTTCCTTCC'
H14, H22, H30 = 'CCSSCCSSCCSSCC', 'CCSSCCSSCCSSCCSSCCSSCC', 'CCSSCCSSCCSSCCSSCCSSCCSSCCSSCC'
PLAN = {
    True: dict(
        sky=[(0, 2.5), (10, 3.6), (20, 5.0), (30, 6.2), (42, 7.6), (54, 8.6)], line=39, pave=56, kerb=58,
        back=[[(0, 46, 56, 'p' * 64, 0, {})], [(57, 20, 22, 'PPPPPPPP', 0, {0: 'WWWWWWWW'}), (55, 23, 56, 'PPpPPpPPp', 0, {0: 'WWWWWWWWW'})],
              [(17, 27, 28, 'PPPP', 1, {}), (14, 29, 56, 'PPpPPpPPp', 3, {0: 'WWWWWWWWW'})]],
        towers=[
            [(4, 21, 23, 'RRR', 1, {0: 'WWW'}), (2, 24, 26, 'BBBBBBB', 1, {0: 'WWWWWWW'}),
             (0, 27, 56, 'BBSSBBBSSBB', 3, join(rows(0, 'WWWWWWWWWWW ' + zigzag(11, 'R', 'T', 'C')), panels('BBSSBBBSSBB', 11, 25)))],
            [(54, 33, 34, 'WWWWWWWWWW', 0, {}), (52, 35, 56, 'CSSCCCSSCCCS', 0, join(rows(0, 'WWWWWWWWWWWW ' + zigzag(12, 't', 'C', 'T')), panels('CSSCCCSSCCCS', 8, 17)))],
            [(36, 7, 10, H2, 0, {0: 'WW'}), (34, 11, 14, H6, 1, {0: 'WWWWWW'}), (32, 15, 18, H10, 2, {0: 'WWWWWWWWWW'}),
             (30, 19, 38, H14, 3, join(rows(0, 'W' * 14 + ' ' + zigzag(14, 'R', 'T', 'C')), panels(H14, 10, 20))),
             (26, 39, 49, H22, 4, join(rows(0, 'W' * 22 + ' ' + zigzag(22, 'T', 'R', 'C')), panels(H22, 10, 11))),
             (24, 50, 56, 'C' * 26, 5, rows(0, 'C' * 26 + ' ' + 'c' * 26))]],
        door=(33, 50), glow=[(7, 40, 2, 4, 7), (36, 46, 2, 3, 6.6), (58, 46, 2, 4, 7)], wake=[(28, 46, 2, 3, 7.4, 9, 27), (2, 49, 2, 3, 7.4, 14, 23)],
        shops=[(1, 53, 4, 3), (7, 53, 3, 3), (44, 53, 4, 3), (55, 52, 6, 4)],
        lamps=[(5, 57, 9), (20, 57, 9), (48, 57, 9)],
        car=(6, 62), walker=(0, 57), pair=(28, 57)),
}
PLAN[False] = dict(
    sky=[(0, 2.5), (12, 3.2), (24, 4.0), (28, 4.7), (34, 6.0), (42, 7.6), (54, 8.6)], line=45, pave=56, kerb=58,
    back=[[(0, 48, 56, 'p' * 64, 0, {})], [(12, 41, 56, 'PPpPPpPPp', 3, {0: 'WWWWWWWWW'})], [(43, 42, 56, 'PpPPpPPp', 2, {0: 'WWWWWWWW'})]],
    towers=[
        [(2, 13, 15, 'RRRR', 1, {0: 'WWWW'}), (0, 16, 18, 'BBBBBBBB', 1, {0: 'WWWWWWWW'}),
         (0, 19, 56, 'BSSBBSSB', 2, join(rows(0, 'WWWWWWWW ' + zigzag(8, 'R', 'T', 'C', 2)), panels('BSSBBSSB', 8, 31, 6)))],
        [(28, 38, 39, 'TTTT', 1, {0: 'WWWW'}), (24, 40, 56, 'CSSCCSSCCSSC', 3, join(rows(0, 'WWWWWWWWWWWW TTTTTTTTTTTT TTTTTTTTTTTT CCCCCCCCCCCC'), panels('CSSCCSSCCSSC', 9, 12)))],
        [(58, 4, 6, H2, 0, {0: 'WW'}), (56, 7, 10, H6, 1, {0: 'WWWWWW'}),
         (55, 11, 29, 'CSSCCSSC', 1, join(rows(0, 'W' * 8 + ' ' + zigzag(8, 'R', 'T', 'C')), panels('CSSCCSSC', 9, 19))),
         (52, 30, 46, H14, 0, join(rows(0, 'W' * 14 + ' ' + zigzag(14, 'T', 'R', 'C')), panels(H14, 9, 14))),
         (49, 47, 56, 'C' * 16, 0, rows(0, 'C' * 16 + ' ' + 'c' * 16))]],
    door=(54, 50), glow=[(1, 44, 2, 4, 7), (33, 48, 2, 3, 7)], wake=[(25, 46, 2, 3, 7.4, 9, 27), (54, 42, 2, 3, 7.4, 14, 23)],
    shops=[(0, 53, 4, 3), (6, 53, 2, 3), (25, 53, 4, 3), (33, 53, 3, 3)],
    lamps=[(11, 57, 9), (40, 57, 9), (51, 57, 9)], car=(17, 62), walker=(0, 57), pair=(44, 57), ring=(33.0, 32.5, 26.0, 2.9), hidden=True, small=True)


def ground(T, P):
    for y in range(P['pave'], N):
        for x in range(N):
            if y < P['kerb']:
                T.dot(x, y, 'ok_tulsa_road', 2.8 + 0.4 * ((x // 5 + y) % 2))
            elif y == P['kerb']:
                T.dot(x, y, 'ok_tulsa_road', 3.8)
            elif y == P['kerb'] + 1:
                T.dot(x, y, 'ok_tulsa_road', 0.6)
            else:
                T.dot(x, y, 'ok_tulsa_road', 1.5 + 0.8 * round(float(vn(x * 0.16, y * 1.0, 1.0, 4)) * 2) / 2)


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    S, T = Tones(), Tones()
    S.put(YY < N, 'ok_dusk', whole(np.interp(YY, *zip(*P['sky'])), 4))
    for tower in P['back']:
        lay_tower(T, tower, P['line'])
    for tower in P['towers']:
        lay_tower(T, tower, P['line'])
    for x, y, w, h in P['shops']:
        for j in range(h):
            for i in range(w):
                T.dot(x + i, y + j, 'ok_lamp', 5.6 + 1.2 * (j > 0) - 1.2 * (i + j < 2))
    x, y = P['door']
    lay_rows(T, x, y, '..CCCC.. .CCCCCC. CgCggCgC ClCllClC ClCllClC ClCllClC',
             {'g': ('ok_lamp', 6.0), 'l': ('ok_lamp', 7.4), 'C': ('ok_tulsa_stone', 5.2)})
    for x, y, w, h, s in P['glow']:
        for j in range(h):
            for i in range(w):
                T.dot(x + i, y + j, 'ok_lamp', s - 0.8 * (j == 0))
    ground(T, P)
    lift = glow_steps(P['lamps'], P['pave'])
    _STILL[art] = S, T, lift
    return _STILL[art]


# pigeons flying right, by hand: far wing, body, near wing. The letters are steps 0 .. 9 of ok_tulsa_wing
BIRDS = {
    'big': {'up': ['qq...r.', '.qq.rr.', '..pqrr.', 'oopqqqr', '...oo..'],
            'down': ['....qr.', 'oopqqqr', '..qqq..', '.qqp...']},
    'mid': {'up': ['qq....', '.qqq..', '..pqqr', '.ooo..'],
            'down': ['...qr.', 'opqqqr', '.pqq..', '.qq...']},
    'far': {'up': ['q...r', '.qqr.', '.oo..'], 'down': ['.qqr.', 'qoo.r']},
}
# each bird: how far behind the first it flies (radians of the ring), columns wider, rows lower
FLOCK = {True: [(-0.09, 0.2, 1.3), (0.47, 2.9, -0.1), (0.97, 3.9, 0.3), (1.5, 3.8, 0.6), (2.03, 3.6, 1.1), (2.54, 3.5, 0.7), (3.1, 2.9, 0.7)],
         False: [(0.0, -1.8, -0.6), (0.57, -0.8, 0.2), (1.24, 0.5, 0.3), (2.0, 1.6, 0.4), (2.72, 0.6, 0.1), (3.22, 1.0, 0.5)]}
START = {True: 12 * math.pi / BEATS, False: 4 * math.pi / BEATS}    # where on the ring the first bird is at frame 0


def birds(p, art):
    """The flock at pose p: (far side?, x, y, drawing, flipped, light) for each bird."""
    P, out = PLAN[art], []
    cx, cy, rx, ry = P.get('ring', (37.0, 10.2, 25.0, 7.4))
    for i, (lag, dr, dy) in enumerate(FLOCK[art]):
        a = 2 * math.pi * p / BEATS - lag + START[art]
        x, y = cx + (rx + dr) * math.sin(a), cy - ry * math.cos(a) + dy
        near = math.cos(a)
        if P.get('small'):
            y = max(y, 29.6)
        elif near > 0 and abs(x - cx) < 8:          # clear of the tower's top
            y = min(y, 2.0)
        kind = 'big' if near > 0.55 and not P.get('small') else 'mid' if near > -0.1 else 'far'
        out.append((near < 0 or P.get('hidden', False), x, y, BIRDS[kind]['up' if (p + i) % 2 else 'down'], math.cos(a) < 0, near, i))
    return out


def lay_bird(T, b, cover=None):
    """One pigeon, pale in the sun and dark once it has turned; left out when the towers (cover) hide more than a third of it."""
    far, x, y, art, flip, near, i = b
    w, h = len(art[0]), len(art)
    light = 0.0 if near > -0.1 else -5.6
    x0, y0 = int(round(x - w / 2)), int(round(y - h / 2))
    if cover is not None:
        px = [(x0 + (w - 1 - k if flip else k), y0 + j) for j, r in enumerate(art) for k, ch in enumerate(r) if ch != '.']
        if sum(0 <= a < N and bool(cover[c, a]) for a, c in px) > len(px) / 3:
            return
    for j, r in enumerate(art):
        for k, ch in enumerate(r[::-1] if flip else r):
            if ch != '.':
                T.dot(x0 + k, y0 + j, 'ok_tulsa_wing', 'jklmnopqrs'.index(ch) + light)


WALK = {0: ['.sh.', '.cd.', '.cd.', '.cd.', '.tq.', 't..q'], 1: ['.sh.', '.cd.', '.cd.', '.cd.', '.tq.', '.tq.']}
STAND = ['sh', 'cd', 'cd', 'cd', 'tq', 'tq']
FOLK = [dict(h='#33203A', s='#E8A878', c='#F0C478', d='#A8684C', t='#2C2850', q='#4A4470'), dict(h='#7C4630', s='#F0B48C', c='#58B0A8', d='#2C6C84', t='#2A2A54', q='#484878'),
        dict(h='#1C1830', s='#A0644C', c='#E87C60', d='#9C4454', t='#2C2850', q='#4A4470')]
CAR = ['.....LLLLL.....',
       '....LvgbvgL....',
       'lllllggbggbllll',
       'obbbbbbbbbbbbbr',
       'bkkkbbbbbbkkkbb',
       'dkxkddddddkxkdd',
       '.kkk......kkk..']
CAR_INK = dict(b='#A84850', l='#F0A088', L='#C87070', d='#5C2848', g='#1C2850', v='#7C88B8', k='#14122C', x='#8C88A4', o='#FFE4A0', r='#E05040')


def figure(im, art, x, foot, ink, flip=False, wrap=False):
    for j, row in enumerate(art):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(art) + 1 + j
            if wrap:
                q = q[0] % N, q[1]
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def lit_window(p, on, off):
    """A window's step at pose p: dark, plum, rose, orange, gold, and the same way back."""
    up = [1.2, 2.4, 3.8, 5.4]
    if on <= p < on + 4:
        return up[p - on]
    if on + 4 <= p < off:
        return None
    if off <= p < off + 4:
        return up[3 - (p - off)]
    return -1


def frame_at(p, art):
    P = PLAN[art]
    S, T, lift = still(art)
    im = np.zeros((N, N, 3))
    S.lay(im)
    B = Tones()
    flock = birds(p, art)
    for b in flock:
        if b[0]:
            lay_bird(B, b, T.step >= 0)
    B.lay(im)
    T.lay(im, lift, ('ok_tulsa_stone', 'ok_brick', 'ok_tulsa_road'))
    F = Tones()
    for x, y, w, h, s, on, off in P['wake']:
        v = lit_window(p, on, off)
        if v != -1:
            for j in range(h):
                for i in range(w):
                    F.dot(x + i, y + j, 'ok_lamp', (s if v is None else v) - 0.8 * (j == 0))
    for q in P['lamps']:
        lamp_post(F, *q)
    F.lay(im)
    x, y = P['pair']
    figure(im, STAND, x, y, FOLK[1])
    figure(im, STAND, x + 3, y, FOLK[2], True)
    x, y = P['walker']
    figure(im, WALK[p % 2], x + 2 * p, y, FOLK[0], True, True)
    figure(im, CAR, *P['car'], CAR_INK)
    F = Tones()
    for b in flock:
        if not b[0]:
            lay_bird(F, b)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'evening')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('ok_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
