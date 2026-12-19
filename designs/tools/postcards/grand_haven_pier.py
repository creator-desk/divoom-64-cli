"""grand-haven-pier: the red light at the end of the south pier at Grand Haven, Michigan, at sunset, on a 64x64 LED panel.

The picture. Seen from the beach beside it, so that the pier lies dead level: deck, catwalk and rail each keep to one row across the panel. At the lake end stands the outer light: not a tower but a red gabled house
on a tall pale concrete base that comes to an edge toward the lake, under a grey metal roof, with a small red lantern at the lake end of its ridge. From its floor a dark steel catwalk runs back along the pier on
evenly spaced legs, each a splayed pair under a round arch. Three anglers fish from the shoreward part of the deck, each in another pose. A long northern sunset, violet and rose over amber; the lake is deep blue and turquoise
and carries the light in broken gold and rose bands. The round inner tower stands a hundred metres further in, off the panel.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A wave bursts at the pier's end, washes over the deck before the light and drains off the wall in threads. The lamp warms up and fades again, once. A second,
lower wave runs along the wall and slaps up beneath the light, its spray leaning the other way. One angler lifts the rod, casts and settles; a gull glides past. Then the first swell comes in again.

The face. The light is drawn again, smaller, and everything lies below the text; nothing at x 10-54 above row 28 changes.

The light comes from the left, low over the lake. Helpers and most ramps are the Michigan opener's (sleeping_dunes_overlook.py); `mi_pier_*` are this picture's own."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'grand-haven-pier'
FRAMES, SPEED = 48, 200
META = {"title": "Pier Light", "category": "nature",
        "description": "The red lighthouse at the end of the long pier at Grand Haven at sunset: waves burst over the deck, anglers fish under the raised catwalk and the lamp slowly warms. "
                       "#michigan #lighthouse #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in dark cherry
TEXT = ('#06304C', '#66062C')
SAFE = {'mi_sunset': 3.0}             # the lowest step of the sky behind the text

# Ramps: shadow .. full light, 11 steps (0-10). The first ones are the opener's.
pk.register_ramps({
    # long northern sunset: blue violet (0-1), lilac (2-3), rose (4-5), coral (6), apricot (7-8), honey gold (9-10)
    'mi_sunset': pk.make_ramp(['#5266CC', '#9484DA', '#E08EC4', '#FF9A94', '#FFC07C', '#FFE9A6']),
    # Great Lakes water by day: deep blue (0-2), strong blue (3), blue-green (4-5), turquoise (6-7), pale turquoise over sand (8), shine (9-10)
    'mi_lake': pk.make_ramp(['#0C3478', '#1558A6', '#1488BE', '#22B8C4', '#86E0D0', '#F6FCE8']),
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # red paint of a lighthouse or a barn: plum (0-1), deep red (2-3), red (4-5), coral red (6-7), sunlit (8-10)
    'mi_red': pk.make_ramp(['#3A1044', '#7C1C48', '#BE2C3A', '#EA5440', '#FF9A72', '#FFDCBA']),
    # warm lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mi_lamp': pk.make_ramp(['#1E1C5C', '#622A6C', '#C2504E', '#FF963A', '#FFD06A', '#FFF8D4']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # crane grey: ink violet (0-1), slate (2-3), blue grey (4-5), dove blue (6-7), pale (8-10)
    'mi_crane': pk.make_ramp(['#1E1E50', '#424A82', '#6E80B4', '#A0B2D8', '#D2DCEE', '#FAFAF4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
    # the light's concrete base and the deck's edge in low sun: violet (0-1), lilac blue (2-4), rose pearl (5-6), peach cream (7-8), warm white (9-10)
    'mi_pier_stone': pk.make_ramp(['#3A3478', '#6E6CB4', '#A6A0D4', '#E6C0CC', '#FFE2BC', '#FFF6E0']),
    # sunset light on the water: deep blue (0-1), violet (2-3), rose (4-5), coral (6), amber (7-8), gold (9-10)
    'mi_pier_gleam': pk.make_ramp(['#123C86', '#5A4AA8', '#C0609C', '#FF8A78', '#FFB65E', '#FFE89C']),
    # spray in low sun: lake blue (0-1), blue (2-3), lilac blue (4-5), pale lilac (6), rose white (7-8), cream white (9-10)
    'mi_pier_spray': pk.make_ramp(['#1A5CA6', '#4E8CCC', '#92B4E6', '#CED2F2', '#FFEDE6', '#FFFDF0']),
    # the pier's steel wall: ink violet (0-2), plum (3-4), rust rose (5-6), lit (7-10)
    'mi_pier_wall': pk.make_ramp(['#1A1448', '#352058', '#5E3064', '#98506A', '#D88A74', '#FFD0A0']),
})
FINE = ('mi_sunset',)                 # the ramp laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mi_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the light, the pier and the catwalk

def light_house(T, P, glow):
    """The outer light. P['house']: first column of the long wall, its width, the gable's width (odd), the heights of base, wall and gable. glow: the lamp, 0 to 1."""
    x0, L, G, B, W, R = P['house']
    D = P['deck']
    xm, xr = x0 + L, x0 + L + G - 1
    mid, eave = xm + G // 2, D - B - W - 1
    # the concrete base: a lit side and a shaded one that meet on a hard edge, a coping, the foot spreading to the edge that splits the waves
    T.put((XX >= x0 - 1) & (XX < xm) & (YY >= D - B) & (YY < D), 'mi_pier_stone', 7.6)
    T.put((XX >= xm) & (XX <= xr + 1) & (YY >= D - B) & (YY < D), 'mi_pier_stone', 3.6)
    T.put((XX >= x0 - 2) & (XX < xm) & (YY >= D - 3) & (YY < D), 'mi_pier_stone', 7.0)
    T.put((XX >= x0 - 2) & (XX < xm) & (YY == D - B), 'mi_pier_stone', 9.4)
    T.put((XX >= xm) & (XX <= xr + 1) & (YY == D - B), 'mi_pier_stone', 5.0)
    # red walls
    T.put((XX >= x0) & (XX < xm) & (YY > eave) & (YY < D - B), 'mi_red', 6.4)
    T.put((XX >= xm) & (XX <= xr) & (YY > eave) & (YY < D - B), 'mi_red', 3.6)
    T.put((XX >= x0) & (XX < xm) & (YY == eave + 1), 'mi_red', 4.0)                                  # under the eaves
    # the gable and the roof that runs back from it to the lake end, its ridge level
    for j in range(R + 1):
        y = eave - j
        half = int(round((G / 2) * (1 - j / R))) if j < R else 0
        a, b = mid - half, mid + half
        T.put((YY == y) & (XX >= a) & (XX <= b), 'mi_red', 3.6)
        T.put((YY == y) & (XX >= a - L - 1) & (XX < a), 'mi_crane', 8.4 if j == R else 6.4 if j % 2 else 5.8)
        T.dot(a, y, 'mi_crane', 8.0)                                                                  # the lit edge of the roof
        T.dot(b + (j < R), y, 'mi_ink', 2.6)                                                          # its far edge, in shade
    for i in P['panes']:                                                                              # windows of the long wall
        for j in range(P['pane']):
            T.dot(x0 + i, eave + 3 + j, 'mi_ink', 1.6)
    a, w, h = P['door']
    for j in range(h):                                                                                # the big door toward the catwalk
        for i in range(w):
            T.dot(xm + a + i, D - B - 1 - j, 'mi_ink', 0.8 if i else 2.2)
    # the lantern at the lake end of the ridge
    cx, g, w, h = P['lantern']
    top = eave - R
    for j in range(2):                                                                                # its red foot on the roof
        for i in range(-w, w + 1):
            T.dot(cx + i, top + j, 'mi_red', 6.4 if i < 0 else 4.6 if i == 0 else 3.2)
    for i in range(-g, g + 1):                                                                        # gallery
        T.dot(cx + i, top - 1, 'mi_ink', 3.4 if i < 0 else 1.4)
    for j in range(h):
        for i in range(-w, w + 1):
            if abs(i) == w:
                T.dot(cx + i, top - 2 - j, 'mi_red', 5.6 if i < 0 else 2.6)
            else:
                T.dot(cx + i, top - 2 - j, 'mi_lamp', whole(7.2 + 2.2 * glow - (0.8 if i > 0 else 0) - 0.5 * (j == 0), 2))
    y = top - 2 - h
    for half in P['cap']:                                                                             # its red roof, then the vent
        for i in range(-half, half + 1):
            T.dot(cx + i, y, 'mi_red', 7.4 if i < 0 else 5.0 if i == 0 else 3.4)
        y -= 1


def lamp_light(T, P, glow):
    """The steps the lamp adds to the sky round it, soft and wide."""
    cx, g, w, h = P['lantern']
    x0, L, G, B, W, R = P['house']
    cy = P['deck'] - B - W - 1 - R - 2 - (h - 1) / 2
    d = np.hypot(XX - cx, YY - cy) / P['halo']
    on = (T.name == T.index('mi_sunset')) & (YY >= P['still'])
    T.step[on] = (T.step + whole(1.5 * glow * np.clip(1.25 - d, 0, 1), 4))[on]


def pier(T, P):
    """The pier from the side: its deck, steel wall and wet foot, each on its own rows from the lake end to the panel's edge."""
    D, x0 = P['deck'], P['end']
    on = XX >= x0
    T.put(on & (YY == D), 'mi_pier_stone', 8.0)
    T.put(on & (YY == D + 1), 'mi_pier_wall', 5.4)
    T.put(on & (YY > D + 1) & (YY <= D + P['wall']), 'mi_pier_wall', np.where((XX - x0) % 3 == 0, 1.2, 3.0))
    T.put(on & (YY == D + P['wall']), 'mi_pier_wall', 0.8)
    T.put((XX == x0) & (YY > D) & (YY <= D + P['wall']), 'mi_pier_wall', 7.0)                         # the end wall catches the sun


def catwalk(T, P):
    """The raised catwalk: floor on one row with its shadow under it, rail on one row, posts that stop at the rail, and legs on the deck, the same on both sides of their middle."""
    a, floor, rail = P['catwalk']
    for x in range(a, N):
        T.dot(x, floor, 'mi_ink', 3.6)
        T.dot(x, floor + 1, 'mi_ink', 0.8)
        T.dot(x, rail, 'mi_ink', 2.4)
    for m in P['legs']:
        for s in (-1, 1):
            for j, (off, y) in enumerate((o, floor + 2 + j) for j, o in enumerate(P['leg'])):
                T.dot(m + s * off, y, 'mi_ink', 4.6 if s < 0 else 3.4)
        for i in range(-P['leg'][0], P['leg'][0] + 1):                                                # the head of the arch
            T.dot(m + i, floor + 2, 'mi_ink', 3.0)
        for q in (m - P['bay'] // 4, m - P['bay'] // 4 + P['bay'] // 2):                              # posts stand half a bay apart all along, between the legs and never over them
            for y in range(rail + 1, floor):
                if a <= q < N:
                    T.dot(q, y, 'mi_ink', 1.6)


# ---- the anglers: h hair or cap, s skin, c jacket, d jacket in shade, t legs, q the far leg, b a bucket or box

ANGLERS = {
    'hold': ['.hh.', '.sh.', 'sccd', '.cd.', '.tq.', '.tq.'],
    'lift': ['.hh.', 'ssh.', '.ccd', '.cd.', '.tq.', '.tq.'],
    'back': ['.hh.', '.shs', '.ccd', '.cd.', '.tq.', '.tq.'],
    'lean': ['.hh.', '.hs.', '.dcs', '.dc.', '.qt.', '.qt.'],
    'edge': ['.hh.', '.sh.', 'sccd', '.ccd', 'ttt.', 't.q.', 't.q.'],      # sits on the deck's edge, legs over the side
}
LOOKS = (dict(c=('mi_butter', 6.6), d=('mi_butter', 4.0), h=('mi_fur', 0.6), s=('mi_skin', 7.0), t=('mi_ink', 1.8), q=('mi_ink', 0.8)),
         dict(c=('mi_teal', 6.4), d=('mi_teal', 3.6), h=('mi_white', 7.0), s=('mi_skin', 5.0), t=('mi_denim', 4.0), q=('mi_denim', 2.8)),
         dict(c=('mi_white', 8.4), d=('mi_white', 4.6), h=('mi_fur', 2.6), s=('mi_skin', 7.4), t=('mi_denim', 3.0), q=('mi_denim', 1.8)))


def rod(T, x0, y0, x1, y1):
    """A thin rod on a slope, dark against the sky and honey pale against the water and the wall."""
    n = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(n + 1):
        x, y = math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5)
        if 0 <= x < N and 0 <= y < N:
            T.dot(x, y, *(('mi_fur', 0.8) if T.names[T.name[y, x]] in ('mi_sunset', 'mi_pier_stone') else ('mi_butter', 7.6)))


# the casting angler at each pose: which drawing, the hand, the rod's tip (columns and rows from the head's top left)
CAST = {**{p: ('back', (3, 1), (5, -1)) for p in (14, 15)}, **{p: ('lift', (0, 1), (-3, -1)) for p in (16, 17)}, 18: ('hold', (0, 2), (-4, 4)), 19: ('hold', (0, 2), (-4, 4))}


def anglers(T, P, p):
    for x, pose, hand, tip, look in P['anglers']:
        if pose == 'cast':
            pose, hand, tip = CAST.get(p, ('hold', hand, tip))
        rows = ANGLERS[pose]
        head = P['deck'] - (5 if P['short'] else 6)
        if P['short']:                                                  # five pixels tall on the face: one row of leg
            rows = rows[:4] + rows[5:]
        rod(T, x + hand[0], head + hand[1], x + tip[0], head + tip[1])
        T.sprite(rows, x, head + len(rows) - 1, LOOKS[look])


# ---- water

def sea(T, P, p):
    """The lake: deep blue far out, turquoise where the light goes through the swells near us, and the sunset in hand-laid broken bands."""
    H, D = P['horizon'], P['deck']
    foot = D + P['wall']
    far = np.interp(YY, [H, H + 1, foot, foot + 3, N], [4.0, 2.4, 1.6, 2.6, 1.0])
    T.put(YY >= H, 'mi_lake', whole(far, 2))
    for x, y, long, s in SWELLS:                                        # long turquoise swells
        for i in range(long):
            if x + i < N and foot + 1 + y < N:
                T.dot(x + i, foot + 1 + y, 'mi_lake', s - (1.0 if i in (0, 1, long - 2, long - 1) else 0))
    for x, y, long, s, at in [(0, H - foot - 1, 3, 8.0, 5), (1, H - foot + 1, 2, 6.0, 12)] + BANDS:                          # the sky's light in broken pieces: each swells a little and fades once a loop
        u = abs((p - at + BEATS / 2) % BEATS - BEATS / 2) / 7.0
        for i in range(long):
            if x + i < N and foot + 1 + y < N:
                T.dot(x + i, foot + 1 + y, 'mi_pier_gleam', whole(s + (1.2 * (1 - u * u) if u < 1 else 0) - (1.4 if i in (0, long - 1) and long > 2 else 0), 2))


# how far a burst has grown, and how far it has worn away, at each pose of its life
GROWN = (0.22, 0.40, 0.56, 0.70, 0.83, 0.93, 1.0, 1.0, 0.95, 0.86, 0.74, 0.60, 0.46, 0.32)
WORN = (0, 0, 0, 0, 0, 0, 0, 0.10, 0.24, 0.38, 0.50, 0.62, 0.74, 0.86)


def burst(T, P, w, p):
    """A wave breaking on the pier. w: the place it breaks at; the fan of spray by hand as (degrees from straight up, reach), tall and short jets in no order; how much wider than high it lies; the pose it starts at; its drops; the threads
    of water that run off afterwards and the stretch of deck it washes."""
    age = (p - w['at']) % BEATS
    D, foot = P['deck'], P['deck'] + P['wall']
    x0, y0 = w['place']
    if age < len(GROWN):
        dx, dy = (XX - x0) / (w['flat'] * (1.7 - 0.7 * min(1, GROWN[age] + 0.1 * (age > 6)))), y0 - YY
        a, r = np.degrees(np.arctan2(dx, dy)), np.hypot(dx, dy)
        fray = vn(a / 5.0, r / 7.0, 1.0, w['seed'])
        reach = np.interp(a, [q[0] for q in w['fan']], [q[1] for q in w['fan']]) * GROWN[age]
        u = r / np.maximum(reach * (0.74 + 0.46 * fray), 0.1)
        hole = vn(XX / 1.5 + 0.35 * np.sin(YY / 4.0), (YY - 1.6 * age) / 9.0, 1.0, w['seed'] + 3)
        on = (dy >= 0) & (u <= 1) & ((WORN[age] < 0.05) | (hole > WORN[age] * (0.55 + 0.45 * u)))
        q, z = [f[0] for f in w['fan']], [f[1] for f in w['fan']]
        bent = a + 7.0 * (vn(r, 0 * r, 5.0, w['seed'] + 5) - 0.5)
        flank = np.interp(bent + 3, q, z) - np.interp(bent - 3, q, z)     # the side of a jet that faces the sun climbs, the other falls
        tone = np.select([flank > 1.0, flank > -1.4], [9.4, 7.8], 5.6) - 1.0 * (a > 24) * (flank <= 1.0) 
        tone = np.where(r < 6, 8.6 - 1.6 * (vn(XX, YY, 2.6, w['seed'] + 9) > 0.64), tone)          # the thick heart has no rays
        if WORN[age] == 0:                                              # while it stands, every jet hangs together from the foot up
            for y in range(int(y0) - 1, -1, -1):
                low = on[y + 1]
                on[y] &= low | np.roll(low, 1) | np.roll(low, -1)
        else:                                                           # no pinholes, which look like eyes
            for _ in range(2):
                q = np.pad(on, 1).astype(int)
                on = on | (q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:] >= 3)
        T.put(on, 'mi_pier_spray', whole(tone, 1))
    for x, y, a, b in w['drops']:
        if a <= age < b:
            T.dot(x, y + (age - a) // 2, 'mi_pier_spray', 9.0)
        if age >= 2:                                                    # foam spreading from the foot, in unlike pieces
            for x, long, y in w['foam']:
                for i in range(long - (age > 9)):
                    if 0 <= x + i < N:
                        T.dot(x + i, foot + y, 'mi_pier_spray', (8.4 if y < 2 else 6.0) - 0.25 * max(0, age - 6))
    since = age - 7
    for x, late, last in w['threads']:                                  # water running off: threads down the wall
        a = since - late
        if 0 <= a < last and x >= P['end']:
            for y in range(D + max(0, a - last + 4), min(foot, D + 1 + int(a * 1.5)) + 1):
                T.dot(x, y, 'mi_pier_spray', 7.0 if (y - a) % 4 else 5.0)
    if 0 <= since < 8:                                                  # the wet deck shines
        for x in range(max(w['wash'][0], P['end']), w['wash'][1] - since):
            T.dot(x, D, 'mi_pier_spray', 9.0 - 0.4 * since)


def swell(T, P, w, p):
    """The swell that comes in before a burst: a slanting ridge with a lit turquoise face and a broken crest, one row nearer the pier each pose."""
    for lead, (a, b, y, crest) in w['ridge'].items():
        if (p - w['at'] + lead) % BEATS:
            continue
        for x in range(max(0, a), min(N, b)):
            u = (x - a) / (b - a)
            r = int(round(y + w['slant'] * u))
            edge = min(x - a, b - 1 - x)
            for j, s in enumerate((6.2 if edge > 3 else 4.6, 5.0, 4.0, 0.6)):
                if edge >= 3 * j and r + j < N:
                    T.dot(x, r + j, 'mi_lake', s)
            if crest and edge > 2 and vn(x, 0, 2.6, 5 + a) < crest:
                T.dot(x, r, 'mi_pier_spray', 8.6)


# w white, g grey wing, d its dark tip, y bill: the far wing short and back, the near one long and forward
GULL = {'glide': ['.........dd', 'd......ggg.', '.gg..ggg...', '...wwgg....', '.ywwwwww...', '....www....'], 'bank': ['.......gdd.', '.....ggg...', '.gggwgg....', 'd..wwww....', '.ywwwwww...', '....www....']}


def gull(T, P, p):
    """A gull glides along the pier toward the lake: climbing over the lantern in the art version, passing behind the light on the face. No scrap of it is drawn at the light's edges."""
    a, y0, y1, hide = P['gull']
    i = p - a
    if 0 <= i < 19:
        x = 60 - 4 * i
        if x > -7 and (not hide or x >= hide[1] - 3 or x <= hide[0] - 7):
            T.sprite(GULL['bank' if 5 <= i < 11 else 'glide'], x, int(round(y0 + (y1 - y0) * min(1, i / 12))), dict(w=('mi_white', 8.6), g=('mi_crane', 3.6), d=('mi_ink', 2.0), y=('mi_butter', 5.0)))


def flat_cloud(T, rows):
    """A flat cloud from hand-laid level runs: (column, row, length, step of the sky's ramp)."""
    for x, y, long, s in rows:
        T.put((YY == y) & (XX >= x) & (XX < x + long), 'mi_sunset', s)


# ---- the picture
FAN = [(-78, 8), (-62, 13), (-50, 10), (-38, 18), (-28, 15), (-17, 25), (-10, 21), (0, 30), (6, 22), (14, 26), (22, 17), (30, 21), (39, 14), (48, 18), (58, 13), (68, 17), (78, 12), (88, 15)]
LOW = [(-88, 8), (-70, 11), (-55, 8), (-40, 13), (-30, 10), (-19, 14), (-10, 11), (0, 14), (6, 12), (15, 18), (23, 13), (30, 16), (39, 10), (50, 13), (62, 8), (74, 11), (88, 8)]
BANDS = [(1, 0, 5, 7.0, 3), (3, 1, 3, 5.6, 9), (11, 2, 2, 6.0, 12), (0, 3, 7, 7.6, 6), (5, 4, 7, 8.4, 12), (14, 5, 3, 5.0, 20), (1, 6, 4, 6.6, 16), (3, 7, 9, 7.8, 8), (0, 9, 5, 7.0, 24), (5, 10, 8, 8.0, 18),
         (22, 3, 4, 6.0, 20), (25, 4, 6, 7.0, 26), (20, 8, 3, 5.4, 10), (22, 9, 8, 7.4, 16),
         (39, 2, 3, 4.6, 24), (41, 3, 6, 6.4, 30), (38, 7, 3, 4.2, 8), (40, 8, 5, 5.8, 22), (56, 4, 4, 4.8, 18), (58, 5, 5, 5.8, 12), (55, 9, 6, 5.2, 0)]
SWELLS = [(9, 1, 13, 4.4), (25, 2, 11, 4.0), (17, 6, 15, 5.0), (46, 5, 9, 4.2), (50, 1, 12, 3.8), (36, 9, 12, 4.4), (8, 9, 12, 4.4), (50, 7, 14, 4.0), (0, 8, 3, 4.6), (29, 11, 16, 3.6), (4, 11, 14, 4.0)]
PLAN = {
    True: dict(
        horizon=44, deck=47, wall=5, end=3, still=0, halo=8.0, short=False,
        sky=[(0, 0.5), (8, 1.5), (16, 2.75), (24, 4.25), (31, 5.75), (37, 7.25), (43, 9.0)],
        clouds=[(36, 8, 14, 3.75), (30, 9, 29, 4.5), (39, 10, 18, 5.5), (50, 28, 14, 6.75), (44, 29, 20, 7.5)],
        house=(8, 9, 11, 9, 8, 6), panes=(1, 4, 7), pane=3, door=(4, 4, 5), lantern=(12, 4, 3, 4), cap=(4, 3, 2, 1, 0),
        catwalk=(29, 38, 35), legs=(35, 49, 63), leg=(2, 2, 2, 2, 3, 3, 3), bay=14,
        anglers=[(41, 'cast', (0, 2), (-3, -1), 0), (47, 'edge', (0, 3), (-4, 8), 1), (54, 'lean', (3, 2), (7, 7), 2)],
        waves=[dict(at=26, foam=[(0, 9, 1), (11, 6, 1), (19, 3, 1), (4, 7, 2), (14, 3, 2)], place=(4, 53), fan=FAN, flat=0.92, seed=3, drops=[(1, 23, 5, 9), (2, 19, 6, 8)], threads=[(5, 2, 8), (9, 3, 7), (14, 2, 9), (19, 3, 7), (24, 1, 6)], wash=(3, 27), slant=-3,
                    ridge={6: (-8, 14, 62, 0), 5: (-6, 17, 60, 0.3), 4: (-5, 20, 58, 0.4), 3: (-4, 23, 57, 0.5), 2: (-3, 25, 55, 0.6), 1: (-2, 26, 54, 0.7)}),
               dict(at=8, foam=[(5, 4, 1), (12, 10, 1), (25, 4, 1), (9, 5, 2), (18, 6, 2)], place=(17, 53), fan=LOW, flat=0.92, seed=12, drops=[], threads=[(8, 2, 7), (13, 1, 8), (18, 3, 7), (24, 2, 6)], wash=(6, 27), slant=0,
                    ridge={5: (-9, 22, 59, 0.2), 4: (-4, 28, 57, 0.3), 3: (2, 33, 56, 0.4), 2: (3, 34, 55, 0.5), 1: (5, 32, 54, 0.6)})],
        gull=(8, 23, 5, None)),
}
PLAN[False] = dict(
    PLAN[True], horizon=50, deck=53, wall=4, end=4, still=28, halo=6.0, short=True,
    sky=[(0, 3.0), (8, 3.0), (24, 3.5), (30, 4.0), (38, 5.0), (44, 6.5), (49, 8.5)],
    clouds=[(45, 29, 14, 4.5), (39, 30, 25, 5.75)],
    house=(9, 8, 9, 8, 6, 5), panes=(1, 4, 6), pane=2, door=(4, 3, 4), lantern=(12, 3, 2, 3), cap=(3, 2, 1, 0),
    catwalk=(27, 45, 42), legs=(34, 48, 62), leg=(2, 2, 2, 3, 3, 3), bay=14,
    anglers=[(40, 'cast', (0, 2), (-3, -1), 0), (46, 'edge', (0, 3), (-4, 7), 1), (53, 'lean', (3, 2), (7, 6), 2)],
    waves=[dict(PLAN[True]['waves'][0], place=(4, 57), fan=[(a, 0.84 * r) for a, r in FAN], drops=[(1, 34, 5, 9)], wash=(4, 25),
                ridge={k: (a, b, y + 5, c) for k, (a, b, y, c) in PLAN[True]['waves'][0]['ridge'].items()}),
           dict(PLAN[True]['waves'][1], place=(16, 57), fan=[(a, 0.84 * r) for a, r in LOW], wash=(6, 25),
                ridge={k: (a, b, y + 5, c) for k, (a, b, y, c) in PLAN[True]['waves'][1]['ridge'].items()})],
    gull=(8, 35, 40, (9, 25)))


def lamp_at(p):
    """The lamp warms up once a loop and fades, slowly."""
    return float(ease(1 - abs(p - 13) / 11.0)) if abs(p - 13) < 11 else 0.0


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='mi_sunset')
    flat_cloud(T, P['clouds'])
    sea(T, P, p)
    glow = lamp_at(p)
    lamp_light(T, P, glow)
    gull(T, P, p)
    pier(T, P)
    catwalk(T, P)
    light_house(T, P, glow)
    anglers(T, P, p)
    for w in P['waves']:
        swell(T, P, w, p)
        burst(T, P, w, p)
    step, name, up = T.step.copy(), T.name.copy(), YY < P['deck'] + P['wall']
    uncross(T)                                                          # on the water only: figures and walls stay as drawn
    T.step[up], T.name[up] = step[up], name[up]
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lakeside')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, v in SAFE.items() for i in range(round(v * 10), 101)) >= 4.55
    skies = {'sunset': [(y, pk.shade('mi_sunset', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
