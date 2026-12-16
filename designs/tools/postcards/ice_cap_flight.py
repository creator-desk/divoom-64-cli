"""ice-cap-flight: a small red ski plane over a vast ice cap, its shadow on the snow below, for the Nunavut series on a 64x64 LED panel.

The picture. A clear August evening over an ice cap, the sun low and far out on the left. The snow lies in long smooth swells, cream and rose where they turn to the sun and broad lilac and blue where they turn away. A plain red bush plane flies
to the left at a slant to us: one high wing, one propeller (a soft still blur), a cream stripe and two skis. Its shadow lies on the ice below and to the right, away from the sun, and the gap between them shows the height. Near us the ice bends
over a slope and has opened in a field of crevasses, curved, nearly parallel and unlike, deep clear blue inside. Three dark peaks (nunataks) poke through, warm on the side of the sun, each with a blue hollow scooped by the wind at its foot.
The place is invented from what such ice caps have in common.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The plane flies on past the tall peak and out on the left, its shadow after it, rising and falling over the swells. The ice lies empty while the wind lifts snow smoke
off a ridge and lets it settle. The plane comes in from the right, dips its near wing over the crevasses and levels out, which is where the loop began. Plane and shadow have both gone well before they come in again.

The face. The horizon lies lower and the plane is smaller, so that the clock and the date stand on plain sky in the series' dark pair. The peaks stand at the sides. Nothing at x 10-54 above row 28 changes.

Ramps and helpers are the opener's (narwhal_sound.py); nu_icecap_snow, nu_icecap_blue and nu_icecap_red are this picture's own. nu_cap is too bright for a whole picture of ice: nu_icecap_snow starts at a deep blue and passes through lilac.
Helpers of its own: swell (a long swell of snow from its crest line and one light curve), crevasse, nunatak, shadow (a tone laid along the ground's own ramps) and smoke."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ice-cap-flight'
FRAMES, SPEED = 48, 200
META = {"title": "Over the Ice Cap", "category": "nature",
        "description": "A small red ski plane crosses a vast ice cap in Nunavut, its shadow sliding over blue crevasses and dark peaks poking through the snow. #nunavut #icecap #pixelart"}
TEXT = ('#0A2856', '#5E1A20')         # the series' dark pair, for pale skies

pk.register_ramps({
    # ---- the series' ramps, from its opener
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # dark headland rock and granite: ink blue (0-1), slate violet (2-3), plum grey (4-5), rose brown (6-7), amber edge (8-10)
    'nu_granite': pk.make_ramp(['#141B42', '#30345E', '#585478', '#8E7680', '#CCA084', '#FFDCA6']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # ---- this picture's own
    # the ice cap under a low sun: deep blue (0-1), blue (2-3), lilac (4-5), rose (6-7), cream (8-10)
    'nu_icecap_snow': pk.make_ramp(['#38469A', '#6A74C0', '#A4A6DC', '#D2BADC', '#F8D2C6', '#FFF2DA']),
    # down in a crevasse: ink blue (0-1), deep clear blue (2-4), bright blue (5-6), aqua (7-8), pale lip (9-10)
    'nu_icecap_blue': pk.make_ramp(['#0A2470', '#0F4AA4', '#1C7CCC', '#54B2E6', '#A2DCF2', '#EAF8F6']),
    # the plane's paint: wine (0-1), deep red (2-3), red (4-5), orange red (6-7), sunlit (8-10)
    'nu_icecap_red': pk.make_ramp(['#4A1038', '#8E1834', '#D42A2C', '#F4532E', '#FF8A4C', '#FFD09A']),
})
FINE = ('nu_day',)                    # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='nu_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))

YY, XX = np.mgrid[0:N, 0:N].astype(float)
BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
SNOW, BLUE, RED, ROCK = 'nu_icecap_snow', 'nu_icecap_blue', 'nu_icecap_red', 'nu_granite'


# ---- the ice cap

def swell(T, crest, light, lean, lo, hi, deep, rim=0.8):
    """One long swell of snow, from its crest to the panel's foot (the next one covers the rest). crest: (column, row) points; light: (column, 0 to 1) points, how far it turns to the sun along its crest; lean: columns that light moves a row
    further down, so that its edges run down the slope; lo, hi: the steps of its shade and of its sunlit side; deep: the steps it loses on the way down its face."""
    top = curve(crest, XX)
    down = YY - top
    s = np.interp(XX - lean * down, *zip(*light))
    s = lo + (hi - lo) * ease(s) - deep * np.clip(down / 14.0, 0, 1.2) + rim * (down < 1)
    T.put(down >= 0, SNOW, whole(np.clip(s, 0, 10), 2))


def crevasse(T, pts, wide, skew=0.45):
    """One open crack in the ice: hand-laid (column, row) points along it, `wide` rows across at its widest, which lies `skew` of the way along, closing to nothing at both ends. We look down into it: a thin bright wall at the far edge, then clear
    blue, then the dark of its depth under the near edge, which has a pale lip where the crack is open."""
    P = along(pts, 40)
    for x in range(N):
        near = np.abs(P[:, 0] - x)
        i = int(near.argmin())
        if near[i] > 0.5:
            continue
        u, y = i / (len(P) - 1), P[i, 1]
        w = wide * math.sin(math.pi * min(1, max(0, u)) ** (math.log(0.5) / math.log(skew))) ** 0.9
        a = math.floor(y - w / 2 + 0.5)                                   # each edge is rounded by itself, so neither has teeth
        n = max(1, math.floor(y + w / 2 + 0.5) - a)
        if not 0 <= a < N:
            continue
        if w < 0.5:                                                       # the closing ends: only a crease in the snow
            T.dot(x, a, SNOW, max(0.0, T.step[a, x] - 2.0))
            continue
        for j in range(n):
            T.dot(x, a + j, BLUE, {1: (2.4,), 2: (4.0, 1.2), 3: (5.4, 2.4, 0.6)}.get(n, (6.4, 4.0, 1.8, 0.5, 0.2))[min(j, 4)])
        if n > 1 and a + n < N and T.names[T.name[a + n, x]] == SNOW:
            T.dot(x, a + n, SNOW, min(9.0, T.step[a + n, x] + 2.5))


def nunatak(T, outline_, foot, faces, shade, scoop, snow=(), dark=1.8, seed=4):
    """A dark peak poking through the ice. outline_: its crest from the left foot to the right one as (column, row) points; foot: the line where the snow meets it, higher where a drift has climbed; faces: (polygon, step), hand-laid; shade: the corners
    of the shadow it throws over the ice; scoop: (column, row, half thickness) points along the hollow the wind has dug at its foot, deep blue, with a pale lip on its outer edge; snow: (path, step), short scraps of snow on it."""
    ice = T.name == T.index(SNOW)
    T.step = np.where(ice & poly(shade), np.maximum(1.0, T.step - 2.0), T.step)
    hole = np.zeros((N, N), bool)
    for px, py, r in along(scoop, 16):
        hole |= ((XX - px) / 1.6) ** 2 + (YY - py) ** 2 < r * r
    rim = np.zeros((N, N), bool)
    rim[1:] = hole[:-1]
    T.put(ice & rim & ~hole, SNOW, np.minimum(8.5, T.step + 2.0))
    inner = hole.copy()
    inner[1:] &= hole[:-1]
    T.put(ice & hole, SNOW, np.where(inner, 1.5, 0.5))
    jog = np.round(1.2 * (vn(XX * 0, YY, 1.5, seed) - 0.5))
    on = poly(list(outline_), jog) & (YY <= np.interp(XX, *zip(*foot)))
    T.put(on, ROCK, dark)
    for pts, step in faces:
        T.put(on & poly(pts, jog), ROCK, step)
    s = T.step - 0.9 * ((np.mod(np.floor(YY + 0.3 * XX + seed), 4) == 1) & (vn(XX, YY * 3, 2.8, seed) > 0.5))
    T.step = np.where(on, np.clip(s, 0.4, 10), T.step)
    for pts, step in snow:
        for px, py in along(pts, 8):
            px, py = math.floor(px + 0.5), math.floor(py + 0.5)
            if 0 <= px < N and 0 <= py < N and on[py, px]:
                T.dot(px, py, SNOW, step)


# ---- the plane, drawn by hand for each pose: level, half way into the turn, and with the near wing down
# W w the wing's top in the sun and toward its tip; u its shaded edge; o the nose; r R the body, lit and shaded; c the cream stripe; g the windows; f the fin; t the tailplane; k the skis; l their legs; p the soft blur of the propeller

PLANE = {
    True: {
        'level': [
            'WWWW..............',
            '.WWWWWW.........f.',
            '...wWWWWW......ff.',
            '.....wWWWWW...ffR.',
            '...gggRwWWWWrrrRtt',
            'p.oggrrRwWWWWrrtt.',
            'poorrcccRwwWWWW...',
            'poccccrrrRR.wwWWW.',
            'porrrRRRR.....uuu.',
            'k..l....ll........',
            '.kkkk...l.........',
            '......k.l.........',
            '.......kkkkkkk....'],
        'half': [
            '.WWW..............',
            '..WWWW............',
            '...wWWWW........f.',
            '....wwWWW......ff.',
            '.....wwWWWW...ffR.',
            '...gggRwWWWWrrrRtt',
            'p.oggrrRwWWWWrrtt.',
            'poorrcccRwwWWW....',
            'poccccrrrRwwWWW...',
            'porrrRRRR..wwWWW..',
            'k..l....ll...uuu..',
            '.kkkk...l.........',
            '......k.l.........',
            '.......kkkkkkk....'],
        'dip': [
            '..WWW.............',
            '..wWWW............',
            '...wWWW...........',
            '....wWWW........f.',
            '....wwWWW......ff.',
            '.....wwWWW....ffR.',
            '...gggRwWWWrrrrRtt',
            'p.oggrrwwWWWrrrtt.',
            'poorrcccRwWWWR....',
            'poccccrrRwwWWW....',
            'porrrRRRR.wwWWW...',
            'k..l....llwwWWW...',
            '.kkkk...l..uwwW...',
            '......k.l...uu....',
            '.......kkkkkkk....'],
    },
    False: {
        'level': [
            '.WWW..........',
            '..wWWW......f.',
            '...wwWWW...ff.',
            '....RwWWWrrRtt',
            '..oggRwWWWrrt.',
            'poorrrRwwWW...',
            'poccccrR.uuu..',
            'porrRRR.......',
            'k..l..ll......',
            '.kkk...l......',
            '.....k.l......',
            '......kkkkk...'],
        'half': [
            '.WWW..........',
            '..wWW.........',
            '...wWWW.....f.',
            '....wWWW...ff.',
            '....RwWWWrrRtt',
            '..oggRwWWrrrt.',
            'poorrrRwWWW...',
            'poccccrRwWW...',
            'porrRRR..uuu..',
            'k..l..ll......',
            '.kkk...l......',
            '.....k.l......',
            '......kkkkk...'],
        'dip': [
            '..WW..........',
            '..wWW.........',
            '...wWW........',
            '...wwWW.....f.',
            '....wwWW...ff.',
            '....RwWWrrrRtt',
            '..oggRwWWrrrt.',
            'poorrrRwWW....',
            'poccccrwWWW...',
            'porrRRR.wWW...',
            'k..l..ll.uu...',
            '.kkk...l......',
            '.....k.l......',
            '......kkkkk...'],
    },
}
# its shadow: the same slanting shape, laid flat on the snow
SHADOW = {
    True: {
        'level': ['ssss...........', '.sssss.......s.', '...sssss....sss', '.sssssssssssss.', 'ssssssssssss...', '.......sssss...', '.........sssss.', '...........sss.'],
        'half': ['.sss...........', '..ssss.......s.', '...sssss....sss', '.sssssssssssss.', 'sssssssssss....', '......sssss....', '.......sssss...', '.........sss...'],
        'dip': ['..sss..........', '..ssss.......s.', '...ssss.....sss', '.sssssssssssss.', 'ssssssssss.....', '.....ssss......', '......ssss.....', '.......sss.....'],
    },
    False: {
        'level': ['sss.........', '.ssss.....s.', '...ssss..sss', '.ssssssssss.', 'sssssssss...', '.....ssss...', '.......ssss.'],
        'half': ['.ss.........', '..sss.....s.', '..ssss...sss', '.ssssssssss.', 'ssssssss....', '.....sss....', '......sss...'],
        'dip': ['..ss........', '..sss.....s.', '...sss...sss', '.ssssssssss.', 'sssssss.....', '....sss.....', '.....sss....'],
    },
}


def shadow(T, rows, x0, y0):
    """The plane's shadow on the snow: a soft blue, laid along the ice's own ramps, so that the ground goes on under it."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch == 's' and 0 <= x < N and 0 <= y < N:
                name, s = T.names[T.name[y, x]], T.step[y, x]
                T.step[y, x] = 0.4 + 0.14 * s if name == SNOW else max(0.0, s - 1.6)


def smoke(T, at, p):
    """Snow smoke: the wind lifts a low veil of loose snow off a ridge and carries it to the right. It only lifts the tones of what lies behind it."""
    (x0, x1), crest, tall, (first, last) = at
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return
    much = math.sin(math.pi * u) ** 1.2
    top = curve(crest, XX)
    h = (top - YY) / tall
    far = (XX - x0) / (x1 - x0)
    grain = vn((XX - 2.6 * p) / 9.0, (YY + 0.35 * XX) / 2.6, 1.0, 5)
    veil = np.clip(1.25 - h - 0.25 * (1 - far), 0, 1) * np.clip(far * 5, 0, 1) * np.clip((1 - far) * 2.5, 0, 1) * np.clip(2.6 * grain - 0.6, 0, 1.1)
    on = (h > -1.2 / tall) & (h < 1.2) & (T.name == T.index(SNOW))
    T.step = np.where(on, np.maximum(T.step, np.minimum(7.5, T.step + whole(7.0 * much * veil, 2))), T.step)


_STILL = {}


def still(art):
    """Everything that never moves."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], P['glow'])
        swell(T, *P['swells'][0])
        for n in P['peaks']:
            nunatak(T, **n)
        for s in P['swells'][1:]:
            swell(T, *s)
        for c in P['cracks']:
            crevasse(T, *c)
        uncross(T)
        _STILL[art] = T
    T, S = Tones(), _STILL[art]
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    return T


def flight(p, art):
    """The plane at the pose p: (pose, its first column, its last row, the shadow's first column and row). It flies to the left, out of the panel, and comes in again from the right for the next loop."""
    P = PLAN[art]
    q = p if p < P['gone'] else p - BEATS
    x = P['x'] - P['step'] * q
    pose = {-5: 'half', -4: 'dip', -3: 'dip', -2: 'half'}.get(q, 'level')
    sx = x + P['off']
    return pose, x, P['foot'] + math.floor((P['x'] - x) * P['climb'] + 0.5), sx, math.floor(float(curve(P['ground'], np.array(sx + 7.0))) + 0.5)


def scene(art, p=0):
    P = PLAN[art]
    T = still(art)
    smoke(T, P['smoke'], p)
    pose, x, foot, sx, sy = flight(p, art)
    if -len(SHADOW[art][pose][0]) + 4 <= sx <= N - 4:                      # never only a scrap of either at the panel's edge
        shadow(T, SHADOW[art][pose], sx, sy)
    if -len(PLANE[art][pose][0]) + 4 <= x <= N - 4:
        T.sprite(PLANE[art][pose], x, foot, INK)
    return T


INK = dict(W=(RED, 7.4), w=(RED, 6.0), u=(RED, 1.6), o=(RED, 8.0), r=(RED, 4.4), R=(RED, 2.4), c=('nu_house_yellow', 9.4), g=('nu_steel', 1.6), f=(RED, 5.2), t=(RED, 6.4), k=('nu_steel', 0.6), l=('nu_steel', 4.0), p=('nu_steel', 7.6))

PLAN = {
    True: dict(
        x=24, foot=36, step=4, climb=0.04, off=11, gone=16, ground=((-12, 44), (6, 45), (20, 49), (36, 50), (50, 47), (64, 46), (80, 48)),
        smoke=((36, 64), ((0, 31), (12, 33), (26, 37), (42, 34), (54, 29), (63, 27)), 7.0, (11, 24)),
        sky=[(0, 0.0), (8, 0.5), (12, 2.25), (16, 5.5), (19, 8.0)], glow=(-4, 17, 22, 1.6, 0.5),
        swells=(
            (((0, 19), (14, 17), (30, 15.4), (46, 16.4), (63, 19)), ((0, 0.9), (16, 0.6), (30, 0.5), (38, 0.1), (63, 0.0)), 1.0, 3.5, 8.0, 1.5),
            (((0, 28), (14, 25.4), (30, 22), (44, 23.4), (63, 28)), ((0, 0.0), (8, 0.15), (20, 0.8), (27, 0.5), (36, 0.0), (63, 0.0)), -0.6, 1.8, 7.6, 1.5),
            (((0, 31), (12, 33), (26, 37), (42, 34), (54, 29), (63, 27)), ((0, 0.0), (26, 0.0), (45, 0.55), (56, 1.0), (62, 0.6), (69, 0.1)), -1.4, 1.8, 7.8, 1.5),
            (((0, 37), (8, 37), (20, 39.6), (36, 43.4), (50, 42.4), (63, 38.6)), ((0, 1.0), (5, 0.8), (15, 0.3), (26, 0.0), (48, 0.0), (63, 0.3)), -0.3, 4.0, 8.2, 0.9),
        ),
        peaks=(
            dict(outline_=((-1, 27), (1, 20), (4, 16), (6, 12), (8, 9), (10, 6), (12.4, 5), (14.4, 7.4), (16, 10), (19, 12), (21, 16.4), (24, 20), (28, 27)), foot=((0, 22), (5, 23), (10, 25), (16, 24), (21, 22), (26, 20)),
                 shade=((12, 18), (44, 21), (42, 24), (14, 26)), scoop=((3, 23.4, 0.8), (9, 25.6, 1.7), (17, 25, 2.1), (25, 21.8, 1.3)),
                 faces=((((-2, 27), (1, 20), (6, 11), (9, 5), (11.6, 5), (9.6, 12), (7.4, 16), (9.4, 21), (8, 27)), 5.4), (((4, 16), (6, 11), (9, 5), (10.4, 7), (7.6, 12), (4.6, 18)), 7.4), (((15, 11), (19, 12), (20, 17), (24, 20), (22, 23), (17, 17)), 3.8),
                        (((9.4, 21), (13, 17), (16, 27), (8, 27)), 3.8)), snow=((((16, 11), (19, 13), (21, 17)), 5.0), (((5, 21), (8, 23)), 6.0)), seed=4),
            dict(outline_=((46, 25), (48, 18), (51, 15), (53, 10), (55, 11), (57, 14), (60, 14), (63, 18), (67, 25)), foot=((45, 20), (50, 22.4), (56, 22), (63, 20)),
                 shade=((58, 17), (67, 19), (67, 24), (56, 23)), scoop=((48, 22.2, 0.8), (54, 23.2, 1.7), (63, 21, 1.4)),
                 faces=((((45, 25), (48, 18), (51, 15), (53, 10), (53.4, 15), (51, 20), (52, 25)), 5.8), (((57, 14), (60, 14), (61, 18), (58, 24), (56, 18)), 3.4)), seed=7),
            dict(outline_=((30, 19), (33, 14), (34, 12.4), (36, 13.4), (38, 15), (41, 19)), foot=((29, 16), (34, 17.6), (41, 16)), shade=((36, 15), (47, 17), (46, 18), (35, 18)), scoop=((32, 17, 0.6), (38, 17, 0.8)),
                 faces=((((29, 19), (33, 13), (34, 12), (34.4, 19)), 6.0),), seed=2),
        ),
        cracks=(
            (((14, 41.4), (20, 42.2), (25, 44.4), (30, 45)), 1.9, 0.5),
            (((47, 45.6), (53, 46.6), (59, 50)), 1.8, 0.5),
            (((2, 44.6), (8, 45.2), (16, 48.4), (25, 49.4), (32, 53)), 3.6, 0.55),
            (((4, 52), (12, 54.6), (21, 55.4), (30, 58), (38, 63)), 4.6, 0.5),
            (((42, 57.4), (49, 57.8), (56, 60), (61, 64)), 3.4, 0.4),
            (((0, 60), (6, 61.2), (12, 64)), 3.0, 0.4),
            (((31, 40.4), (36, 41), (42, 43)), 1.4, 0.5),
            (((52, 52), (57, 53), (63, 57)), 2.4, 0.5),
        )),
    False: dict(
        x=25, foot=45, step=4, climb=0.03, off=10, gone=16, ground=((-12, 50), (6, 50), (20, 54), (34, 55), (48, 52), (64, 50), (80, 52)),
        smoke=((36, 64), ((0, 38), (12, 40), (26, 43), (42, 41), (54, 37), (63, 35.6)), 6.0, (11, 24)),
        sky=[(0, 0.25), (5, 1.0), (19, 1.5), (24, 2.75), (28, 5.5), (32, 8.0)], glow=(-4, 30, 20, 1.2, 0.5),
        swells=(
            (((0, 32), (14, 31), (30, 30), (46, 30.6), (63, 32)), ((0, 0.9), (16, 0.6), (30, 0.5), (38, 0.1), (63, 0.0)), 1.0, 3.5, 8.0, 1.5),
            (((0, 38), (14, 36.6), (30, 34), (44, 35), (63, 38)), ((0, 0.0), (8, 0.15), (20, 0.8), (27, 0.5), (36, 0.0), (63, 0.0)), -0.6, 1.8, 7.6, 1.5),
            (((0, 38), (12, 40), (26, 43), (42, 41), (54, 37), (63, 35.6)), ((0, 0.0), (26, 0.0), (45, 0.55), (56, 1.0), (62, 0.6), (69, 0.1)), -1.4, 1.8, 7.8, 1.5),
            (((0, 43), (8, 43.4), (20, 46), (36, 48.8), (50, 47.6), (63, 44.4)), ((0, 1.0), (4, 0.75), (13, 0.25), (22, 0.0), (48, 0.0), (63, 0.2)), -0.3, 3.8, 8.0, 1.2),
        ),
        peaks=(
            dict(outline_=((-9, 40), (-6, 30), (-2, 25), (1, 20), (3, 18), (4, 15), (6.6, 14.4), (8, 17), (9, 20), (12, 21), (13, 25.4), (16, 28), (19, 38)), foot=((-4, 33), (3, 35), (9, 36), (14, 34.4), (19, 33)),
                 shade=((9, 29), (34, 33), (32, 35.6), (10, 37)), scoop=((-2, 34, 0.8), (4, 36, 1.5), (11, 36.2, 1.8), (19, 33.4, 1.1)),
                 faces=((((-9, 40), (-4, 30), (1, 20), (4, 14), (6.6, 14), (4.8, 21), (2.6, 25), (4.6, 30), (3, 40)), 5.4), (((-1, 25), (1, 20), (4, 14), (5.4, 16), (2.8, 21), (0, 27)), 7.4), (((9, 20), (12, 21), (13, 25), (16, 28), (15, 32), (11, 26)), 3.8),
                        (((5, 29), (8, 26), (10, 38), (4, 38)), 3.8)), snow=((((8, 20), (9.6, 22), (11, 24)), 5.0), (((0, 31), (3, 33)), 6.0)), seed=6),
            dict(outline_=((48, 38), (51, 31), (54, 28), (56, 23), (58, 24), (60, 27), (63, 27), (66, 31), (70, 38)), foot=((48, 33), (53, 35), (59, 34.6), (64, 33)),
                 shade=((61, 30), (67, 32), (67, 36), (59, 35)), scoop=((51, 35, 0.8), (57, 35.8, 1.5), (63, 34, 1.2)),
                 faces=((((47, 38), (51, 31), (54, 28), (56, 23), (56.4, 28), (54, 33), (55, 38)), 5.8), (((60, 27), (63, 27), (64, 31), (61, 37), (59, 31)), 3.4)), seed=7),
            dict(outline_=((29, 33), (32, 28.6), (33, 27), (35, 28), (37, 29.6), (40, 33)), foot=((28, 30.6), (33, 32), (40, 30.6)), shade=((35, 29.6), (45, 31.4), (44, 32.4), (34, 32.4)), scoop=((31, 31.4, 0.6), (37, 31.4, 0.7)),
                 faces=((((28, 33), (32, 28), (33, 27), (33.4, 33)), 6.0),), seed=2),
        ),
        cracks=(
            (((15, 47.4), (20, 48), (25, 49.8), (30, 50.4)), 1.7, 0.5),
            (((47, 50), (53, 51), (59, 54)), 1.8, 0.5),
            (((2, 49.6), (8, 50.2), (15, 52.6), (23, 53.6), (29, 56.4)), 3.0, 0.55),
            (((4, 56), (12, 58), (20, 58.8), (28, 61), (33, 64)), 3.8, 0.5),
            (((40, 60.4), (47, 60.8), (54, 63), (58, 65)), 2.6, 0.4),
            (((0, 62), (5, 62.8), (9, 64.4)), 2.2, 0.4),
            (((53, 55.6), (58, 56.4), (63, 59)), 2.2, 0.5),
        )),
}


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'plane and shadow')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
