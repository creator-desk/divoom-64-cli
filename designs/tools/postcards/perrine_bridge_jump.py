"""perrine-bridge-jump: a parachute opens under the high arch of the Perrine Bridge at Twin Falls, the green river far below, a kayaker looking up; Idaho, held for 2028, on a 64x64 LED panel.

The picture. Late morning in the Snake River canyon at Twin Falls, seen from the water a little downstream of the bridge, looking up the canyon. The Perrine Bridge crosses high overhead from one rim to the
other: a level road deck carried by evenly spaced steel posts on one tall, symmetrical steel arch whose feet stand on the talus just above the river. The arch rib is a truss whose bracing runs in single
diagonals (a zigzag), never an X. Black basalt walls rise on both sides, rimrock cliffs over steep talus; the sun is high in the south-east, so the north wall on the left is lit warm and the south wall on the
right lies in its own shadow. Beyond the bridge the canyon bends away to the right, and its far wall closes the view in a blue haze. The river is deep green, mirroring the lit wall in broken bands. Under the
arch a BASE jumper's plain red ram-air canopy hangs open in the blue, the jumper under it; near us a kayaker in a yellow kayak, helmet and life jacket, the paddle resting across the boat, tips their head back to
watch.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the canopy under the arch. It drifts slowly down and across toward the right bank and lands out of sight behind a
boulder; a quiet moment; then the next jumper leaves the deck, falls as a speck, the canopy opens small under the arch and glides toward us, growing, to where the loop began. Only one canopy is ever in the air.
The kayaker's head follows: up to the right with the drifting canopy, then high up to the deck for the next jump.

The face. The deck runs level across the panel on row 27, under the date; the sky above it is still. Everything that moves lies below row 28.

Scale (a person is 1.7 m). One camera for each version, its eye 1.5 m above the water: a point X m across, Y m ahead and Z m above the water lies at column 31.5 + X f / Y and row H - (Z - 1.5) f / Y.
Art f = 110 px, H = 44; face f = 88 px, H = 50. The bridge stands 580 m ahead (art 0.19 px a metre: the 303 m arch is 57 px across, the deck 148 m over the water is 28 rows above it; face 0.152 px a metre,
46 px and 22 rows). The canopy, 8 m wide, is drawn at its own distance, 8 f / Y px: it opens 575 m out at 110 m (2 px) and glides toward us at about five to one to 176 m out and 31 m up in the art (5 px,
frame 0), 141 m out and 24 m up on the face (5 px), then down behind the boulder about 150 m out (120 m on the face). The kayaker is 8 px a metre (14 m out in the art, 11 m on the face): a 24 px kayak of 3 m, and seated, 12 rows from the
waterline to the helmet. The boulder that hides the landing is 2.5 m high, 35 m out.

Copied from the opener (sawtooth_stanley_dawn.py on idaho-a): the text pair TEXT, the ramps id_day, id_sage, id_red, id_orange, id_yellow, id_denim, id_teal, id_skin, id_fur, id_white, id_steel; Tones, poly,
uncross, inks, vn, ease, colours, whole, beat. Its own ramps, id_perrine_*: rust steel, basalt, talus, haze on the far canyon, the green river.

Helpers here: `ground` and `look` (the canyon as a height field, ray-traced through the camera, with the sun's cast shadow), `bridge` (deck, posts, arch truss), `canopy` (a ram-air canopy at 1 to 5 px),
`kayaker`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'perrine-bridge-jump'
FRAMES, SPEED = 48, 200
META = {"title": "Perrine Bridge", "category": "nature",
        "description": "A BASE jumper's parachute opens under the high steel arch of the Perrine Bridge at Twin Falls, Idaho, while a kayaker on the green Snake River far below looks up. "
                       "#idaho #bridge #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

pk.register_ramps({
    # copied from the opener
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    'id_sage': pk.make_ramp(['#2A3440', '#4A5C5A', '#768A78', '#A2B096', '#CED6BC', '#F2F4E4']),
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # ---- Perrine's own
    # weathered steel, the bridge: ink (0-1), deep rust (2-3), rust (4-5), copper (6-7), pale copper (8-9), sunlit (10)
    'id_perrine_rust': pk.make_ramp(['#1C0E1C', '#40202A', '#6C3630', '#9A5634', '#C88A5C', '#F0C89A']),
    # black basalt, warm where the sun is on it: blue black (0-1), coal (2-3), charcoal (4-5), warm grey (6-7), lit brown grey (8-9), sunlit tan (10)
    'id_perrine_basalt': pk.make_ramp(['#0C0E1E', '#1C1E30', '#343240', '#584E50', '#8A7666', '#C6AC8C']),
    # talus, dry grass between the boulders: blue black (0-1), slate (2-3), umber (4-5), tawny (6-7), straw (8-9), pale straw (10)
    'id_perrine_talus': pk.make_ramp(['#141626', '#30303E', '#584E4A', '#8C7656', '#BCA06C', '#E6D09C']),
    # the far canyon in late-morning haze: deep blue (0-1), slate blue (2-3), blue grey (4-5), haze (6-7), pale haze (8-9), white haze (10)
    'id_perrine_far': pk.make_ramp(['#22305A', '#3C4C7C', '#5E6E9A', '#8494B6', '#AAB8CE', '#D4DEE8']),
    # the green Snake River: ink green (0-1), deep green (2-3), green (4-5), jade (6-7), pale jade (8-9), shine (10)
    'id_perrine_river': pk.make_ramp(['#081E26', '#0E3A3C', '#1A5E50', '#368468', '#7AB49A', '#D6ECDC']),
})
FINE = ('id_day', 'id_perrine_far', 'id_perrine_river')      # ramps laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour (from the opener). A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Still parts only; `keep`: pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hit = (c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)
        if keep is not None:
            hit &= ~keep[1:-1, :-2]
        hits = list(zip(*np.where(hit)))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- the camera: eye 1.5 m over the water, looking level up the canyon

CAM = {True: dict(f=110.0, H=47.0), False: dict(f=88.0, H=51.0)}
EYE = 1.5
BRIDGE_Y = 580.0                      # m to the bridge
SUN = np.array([0.587, 0.49, 0.643])  # toward the sun: south (+X, right), east (+Y, ahead), up; late morning in September
SUN = SUN / np.linalg.norm(SUN)


def project(art, X, Y, Z):
    c = CAM[art]
    k = c['f'] / Y
    return 31.5 + X * k, c['H'] - (Z - EYE) * k


# ---- the canyon as a height field

def centre(Y):
    """The canyon's middle line: straight past the bridge, then bending away to the right (south), so that its north wall closes the view broadside."""
    return np.where(Y > 900, (Y - 900) ** 2 / 700.0, 0.0)


def ground(X, Y):
    """The canyon floor and walls (m above the river) at (X across, Y ahead); below 0 is the river. Profile from the river outward: a gently rising talus apron to about 150 m, steep talus to 188 m, a lower
    cliff, a bench, the rimrock to the rim at 148 m; the south wall (right) a little nearer the river."""
    w = X - centre(Y)
    a = np.abs(w) - 6 * (w > 0) + 16 * (vn(Y / 9.0, w * 0 + 3 * (w > 0), 1.0, 11) - 0.5) + 5 * (vn(Y / 3.0, w / 6.0, 1.0, 12) - 0.5)
    z = np.select([a < 46, a < 150, a < 188, a < 196, a < 206, a < 214],
                  [-3.0 + 0 * a, (a - 46) * 0.24, 25 + (a - 150) * 1.1, 67 + (a - 188) * 3.7, 96 + (a - 196) * 0.4, 100 + (a - 206) * 6.0], 148.0 + 0 * a)
    bumps = 2.0 * vn(X / 22.0, Y / 22.0, 1.0, 13) * ((a > 50) & (a < 188))
    return z + bumps


_LOOK = {}


def look(art):
    """Trace the canyon through each pixel: what it hits (the material's ramp and step), how far, and the river's surface mirroring the canyon in broken bands. Cached per version."""
    if art in _LOOK:
        return _LOOK[art]
    c = CAM[art]
    dx, dz = (XX - 31.5) / c['f'], (c['H'] - YY) / c['f']

    def trace(dx, dz, z0):
        ts = np.geomspace(4.0, 6000.0, 900)
        Xs, Zs = dx[None] * ts[:, None, None], z0 + dz[None] * ts[:, None, None]
        G = ground(Xs, np.broadcast_to(ts[:, None, None], Xs.shape))
        below = (Zs <= np.maximum(G, 0.0))
        hit = below.any(0)
        first = np.argmax(below, 0)
        t = np.where(hit, ts[first], np.inf)
        Xh, Zh = dx * t, z0 + dz * t
        return hit, t, Xh, Zh

    hit, t, Xh, Zh = trace(dx, dz, EYE)
    water = hit & (Zh <= 0.6) & (ground(np.where(hit, Xh, 0), np.where(hit, t, 1)) < 0)
    # the material at each land pixel, lit by the sun with the rim's cast shadow
    Xg, Yg = np.where(hit, Xh, 0.0), np.where(hit, t, 10.0)
    e = 1.5
    gx = (ground(Xg + e, Yg) - ground(Xg - e, Yg)) / (2 * e)
    gy = (ground(Xg, Yg + e) - ground(Xg, Yg - e)) / (2 * e)
    nrm = np.stack([-gx, -gy, np.ones_like(gx)])
    nrm /= np.linalg.norm(nrm, axis=0)
    lit = np.clip(np.tensordot(SUN, nrm, 1), 0, 1)
    Zg = ground(Xg, Yg)
    shadow = np.zeros((N, N), bool)
    for s in np.geomspace(2.0, 600.0, 70):
        shadow |= ground(Xg + SUN[0] * s, Yg + SUN[1] * s) > Zg + SUN[2] * s + 0.5
    sun = lit * (~shadow)
    cliff = (Zg > 64) & (np.hypot(gx, gy) > 1.6)
    crack = (_hash(np.floor((Xg + 0.4 * Yg) / 22.0), 1.0, 3) > 0.6) & cliff & (Zg > 96)
    sage = (vn(Xg / 16.0, Yg / 16.0, 1.0, 21) > 0.8) & ~cliff & (Zg < 60) & (Zg > 1)
    blocks = vn(Xg / 34.0, Zg / 14.0 + Yg / 80.0, 1.0, 22)
    far = np.clip((Yg - 800) / 500, 0, 1)
    base_rock = 3.4 + 4.4 * sun - 1.0 * crack + 0.8 * (blocks > 0.6) - 0.6 * (blocks < 0.3)
    base_talus = 3.4 + 3.8 * sun + 0.6 * (blocks > 0.62) - 0.8 * (blocks < 0.28)
    T = Tones()
    land = hit & ~water
    near = land & (far < 0.5)
    T.put(near & cliff, 'id_perrine_basalt', whole(base_rock, 2))
    T.put(near & ~cliff, 'id_perrine_talus', whole(base_talus, 2))
    T.put(near & sage, 'id_sage', whole(1.6 + 3.4 * sun, 2))
    # the far canyon in haze, laid down from each column's own skyline so that it is one smooth wall: a lit lip, the rimrock a darker band three or four rows deep, the talus below paler and smooth (a row of
    # upright marks would read as a skyline or a forest)
    fw = land & (far >= 0.5)
    first = np.where(fw.any(0), np.argmax(fw, 0), N)[None, :]
    deep = YY - first
    rim_rows = 3 + (vn(XX / 9.0, 0 * XX, 1.0, 24) > 0.5)
    band = np.where(deep < 1, 4.8, np.where(deep <= rim_rows, 2.8, 4.0 + 0.12 * (deep - rim_rows)))
    T.put(fw, 'id_perrine_far', whole(band, 2))
    # the sky
    sky = ~hit
    T.put(sky, 'id_day', sky_steps(art))
    # the river: deep green, mirroring the canyon above it (the picture turned over about the horizon) recoloured on the river's own ramp by brightness, in level bands broken by ripples; nearer, less
    # mirror and more of the water's own deep green
    im = np.zeros((N, N, 3))
    T.lay(im)
    g = im @ np.array([0.299, 0.587, 0.114])
    H = int(round(c['H']))
    src = np.clip(2 * H - YY.astype(int), 0, N - 1).astype(int)
    shift = np.round(1.2 * (vn(0 * XX + 5, YY / 1.0, 1.0, 33) - 0.5)).astype(int)   # each row's ripple slides the mirror a pixel
    seen = g[src, np.clip(XX.astype(int) + shift, 0, N - 1)]
    dist = np.where(water, t, 1.0)
    graze = np.clip((dist - 12) / 150, 0, 1)                 # far water mirrors more
    breaks = vn(XX / 7.0, YY / 0.8, 1.0, 31) < 0.22 + 0.2 * (1 - graze)
    step = 3.8 + (seen / 255.0) * (4.6 + 1.2 * graze)
    step = np.where(breaks, 3.8 + 1.0 * graze, step)
    T.put(water, 'id_perrine_river', whole(step, 4))
    _LOOK[art] = (T, np.where(hit, t, np.inf), water)
    return _LOOK[art]


def sky_steps(art):
    """The sky on id_day by row: a full clear blue overhead paling toward the canyon; on the face every row behind the text is step 5 or more."""
    stops = SKY[art]
    return whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4)


SKY = {True: [(0, 5.2), (16, 6.2), (30, 6.9), (47, 7.2)],
       False: [(0, 4.8), (4, 5.6), (25, 6.2), (34, 6.8), (51, 7.2)]}


# ---- the bridge, in its own plane 580 m ahead

def bridge(T, art, dist):
    """The Perrine Bridge from the side: a level deck (a pale rail, a dark slab, a girder) from edge to edge; one symmetrical arch whose rib is a truss of two chords and a single zigzag of diagonals; posts
    between arch and deck and approach piers beyond its feet, all 1 px and evenly spaced, each ending on the chord or the deck, never through it. Hidden where nearer land stands in front."""
    c = CAM[art]
    k = c['f'] / BRIDGE_Y
    front = dist > BRIDGE_Y

    def row(Z):
        return c['H'] - (Z - EYE) * k
    rail = int(round(row(150.5)))
    S, Zc, Zf, half = 151.5, 133.0, 25.0, 1.3       # half span (m), the rib's middle at the crown and at the feet (m), its half depth (px)
    X = (XX - 31.5) / k
    u = np.clip(X / S, -1, 1)
    zm = Zf + (Zc - Zf) * (1 - u ** 2)
    ym = row(zm)                                   # the rib's middle line (row) in each column
    slope = np.gradient(ym[0])                     # rows a column
    cosn = 1 / np.sqrt(1 + slope ** 2)
    n = (YY - ym) * cosn[None, :]                  # across the rib, px (+ below)
    span = np.abs(X) <= S + 1.5 / k
    rib = span & (np.abs(n) <= half + 0.5)
    # arc length along the rib, px, from the crown out (so that both halves match)
    s_col = np.concatenate([[0], np.cumsum(np.sqrt(1 + slope[1:] ** 2))])
    s_col = s_col - np.interp(31.5, np.arange(N), s_col)
    s = np.abs(s_col)[None, :] + 0 * YY
    P = 4.0
    tri = 2 * np.abs((s / P) % 1.0 - 0.5) * 2 - 1        # -1 .. 1, a zigzag
    web = rib & (np.abs(n - tri * (half - 0.2)) < 0.55)
    chord = rib & (np.abs(n) > half - 0.5)
    top = chord & (n < 0)
    lower = chord & (n > 0)
    T.put(front & top, 'id_perrine_rust', 4.8)
    T.put(front & lower, 'id_perrine_rust', 3.4)
    T.put(front & web & ~chord, 'id_perrine_rust', 4.0)
    # the deck: a pale rail, the slab's dark edge, the girder
    deck = (XX >= 0)
    T.put(front & deck & (YY == rail), 'id_white', 4.6)
    T.put(front & deck & (YY == rail + 1), 'id_perrine_rust', 1.6)
    T.put(front & deck & (YY == rail + 2), 'id_perrine_rust', 3.8)
    # posts every 3 px, symmetrical about the middle (31.5 +- 1.5 +- 3i), from the girder down to the rib's top chord, or beyond the feet to the ground
    top_row = np.full(N, 99)
    for x in range(N):
        on = np.where(top[:, x] & front[:, x])[0]
        if len(on):
            top_row[x] = on.min()
    for x in range(N):
        if (abs(x - 31.5) - 1.5) % 3 != 0:
            continue
        y0 = rail + 3
        if abs(X[0, x]) <= S:
            y1 = top_row[x] - 1
        else:
            y1 = N - 1
        for y in range(y0, y1 + 1):
            if not front[y, x] or dist[y, x] < np.inf and dist[y, x] < BRIDGE_Y + 40 and abs(X[0, x]) > S:
                break
            T.dot(x, y, 'id_perrine_rust', 3.4 if abs(X[0, x]) <= S else 3.0)
    return dict(rail=rail, k=k)


# ---- the canopy and the jumper

# a plain red ram-air canopy seen from below and in front, by its width in px: R its lit leading edge, r the wing, d the wing tips drooping, l lines (faint, laid as half the ground), j the jumper, k helmet
CANOPY = {
    5: ['.RRR.', 'rrrrr', 'd...d', '.l.l.', '..k..', '..j..'],
    4: ['.RR.', 'rrrr', 'd..d', '.lk.', '..j.'],
    3: ['RRR', 'd.d', '.k.', '.j.'],
    2: ['RR', '.k', '.j'],
    1: ['r', 'j'],
    0: ['j'],
}
CANOPY_INK = dict(R=('id_red', 6.4), r=('id_red', 4.8), d=('id_red', 3.4), k=('id_fur', 1.0), j=('id_steel', 1.4))


def canopy(T, x, y, wide):
    """The canopy at (x, y), the middle of its top row; `wide`: its width in px (0: a jumper in freefall)."""
    rows = CANOPY[wide]
    w = len(rows[0])
    x0 = int(round(x - (w - 1) / 2))
    y0 = int(round(y))
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            X, Y = x0 + i, y0 + j
            if not (0 <= X < N and 0 <= Y < N):
                continue
            if ch == 'l':
                T.step[Y, X] = max(0.0, T.step[Y, X] - 1.6)          # a line: the ground behind darkened
            elif ch in CANOPY_INK:
                T.dot(X, Y, *CANOPY_INK[ch])


# the flight, as 3D points (X across, Y ahead, Z up), per version: A where frame 0 holds it, L the landing behind the boulder, D the jump off the deck, O where the canopy opens
FLIGHT = {True: dict(A=(14.0, 176.0, 31.0), L=(30.0, 150.0, 3.0), D=(-12.0, 578.0, 147.0), O=(-12.0, 575.0, 110.0)),
          False: dict(A=(11.0, 141.0, 24.0), L=(30.0, 120.0, 3.0), D=(-12.0, 578.0, 147.0), O=(-12.0, 575.0, 104.0))}
# poses: the first canopy holds, then drifts to land; quiet; the next jumper leaves the deck, falls, opens and glides to A
HOLD, LAND, JUMP, OPEN, BACK = 3, 15, 18, 21, 32


def flight(art, p):
    """Where the canopy is at pose p, (x, row, width px), or None while nobody is in the air."""
    F = FLIGHT[art]

    def at(a, b, t):
        return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
    if p < HOLD:
        pt, wide = F['A'], None
    elif p < LAND:
        t = (p - HOLD) / (LAND - HOLD)
        pt, wide = at(F['A'], F['L'], 0.4 * t + 0.6 * t * t), None
    elif p < JUMP:
        return None
    elif p < OPEN:
        t = (p - JUMP) / (OPEN - JUMP)
        pt, wide = at(F['D'], F['O'], t * t), 0
    else:
        t = (p - OPEN + 1) / (BACK - OPEN + 1)
        t = 0.15 + 0.85 * ease(t) if p > OPEN else 0.0
        pt, wide = at(F['O'], F['A'], t), None
    x, y = project(art, *pt)
    if wide is None:
        wide = int(np.clip(round(8 * CAM[art]['f'] / pt[1]), 1, 5))
        if p == OPEN:
            wide = 1                                  # the canopy just blooming
    return x, y, wide


# ---- the kayaker, 8 px a metre, side on facing right: a high bow, a low stern; helmet, life jacket, the paddle resting across the cockpit (its near blade shows over the hull below the hands)

KAYAKER = {
    # head tipped back, looking up and to the right (at the canopy)
    'up right': ['............hHH...........',
                 '...........hHHHH..........',
                 '...........hHHHHs.........',
                 '...........kzSeSs.........',
                 '............zSSs..........',
                 '............zzs...........',
                 '...........oOOOO..........',
                 '..........aoOOOOAA........',
                 '..........aoOOOO.AAn......',
                 '...........oOOOO...nn...YY',
                 '..yyyyyyyyyccccccyybbYYYYY',
                 '.yyyyyyyyyyyyyyyyybbyyyyy.',
                 '...wwwwwwwwwwwwwwwwwwwww..'],
    # head right back, looking high up (at the deck)
    'up': ['............hHHs..........',
           '...........hHHHSs.........',
           '...........hHHeSs.........',
           '...........kzSSs..........',
           '............zSs...........',
           '............zzs...........',
           '...........oOOOO..........',
           '..........aoOOOOAA........',
           '..........aoOOOO.AAn......',
           '...........oOOOO...nn...YY',
           '..yyyyyyyyyccccccyybbYYYYY',
           '.yyyyyyyyyyyyyyyyybbyyyyy.',
           '...wwwwwwwwwwwwwwwwwwwww..'],
}
KAYAK_INK = dict(H=('id_teal', 6.4), h=('id_teal', 4.0), k=('id_fur', 1.2), S=('id_skin', 5.0), s=('id_skin', 4.0), z=('id_skin', 2.8), e=('id_skin', 1.6), n=('id_skin', 4.4),
                 O=('id_orange', 5.6), o=('id_orange', 4.0), a=('id_denim', 2.6), A=('id_denim', 4.6), b=('id_steel', 3.4), c=('id_steel', 1.2),
                 Y=('id_yellow', 6.4), y=('id_yellow', 4.6), w=('id_perrine_river', 1.4))
KAYAK = {True: (8, 59), False: (8, 63)}         # left column and waterline row


# ---- the near boulder that hides the landing: hand-laid basalt in the river by the right bank, 35 m out

def boulder(T, art):
    """A rounded basalt boulder standing in the river, its top lit by the high sun and its face toward us in shade, cut level by the water at its foot."""
    x0, foot = (51, 51) if art else (51, 54)
    pts = [(x0, foot), (x0 + 0.5, foot - 3), (x0 + 2.5, foot - 6), (x0 + 6, foot - 8), (x0 + 10, foot - 8.5), (x0 + 13, foot - 7), (x0 + 14, foot)]
    on = poly(pts)
    rim = on & ~np.roll(on, 1, axis=0)
    under = on & np.roll(on, 1, axis=0) & ~np.roll(on, 2, axis=0)
    tone = 2.2 + 1.2 * (vn(XX / 2.0, YY / 2.0, 1.0, 41) > 0.55) - 0.8 * (YY > foot - 2)
    T.put(on, 'id_perrine_basalt', whole(tone, 2))
    T.put(under, 'id_perrine_basalt', 5.0)
    T.put(rim, 'id_perrine_basalt', 6.6)
    T.put(on & (YY == foot), 'id_perrine_river', 1.2)
    return on


PLAN = {}


def still(art):
    """The still picture: canyon, river, bridge, boulder; with the bridge's pixels marked."""
    if art not in PLAN:
        T, dist, water = look(art)
        T = T.copy()
        b = bridge(T, art, dist)
        boulder(T, art)
        uncross(T)
        PLAN[art] = (T, b)
    return PLAN[art]


def scene(art, p=0):
    T0, b = still(art)
    T = T0.copy()
    f = flight(art, p)
    if f is not None:
        x, y, wide = f
        canopy(T, x, y, wide)
        boulder(T, art)                              # the boulder stands in front of the landing
    x, foot = KAYAK[art]
    pose = 'up' if JUMP - 1 <= p < OPEN + 3 else 'up right'
    T.sprite(KAYAKER[pose], x, foot, KAYAK_INK)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'jump')


if __name__ == '__main__':
    # the sky behind the face's text: id_day step 4.9 or more is safe behind the dark pair
    assert min(pk.contrast(rgb(t), rgb(pk.shade('id_day', i / 10))) for t in TEXT for i in range(49, 101)) >= 4.55
    face_sky = SKY[False]
    skies = {'perrine day': [(y, pk.shade('id_day', s)) for y, s in face_sky]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
