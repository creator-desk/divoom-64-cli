"""union-station-hall: a winter morning in the great hall of Chicago's Union Station, where a traveller sleeps on a long oak bench and a pigeon that got in takes an interest in the ticket; Illinois, on a 64x64 LED panel.

The picture. We sit low in one vast room and look down its length. Two rows of stone columns run away to the far wall, a ribbed barrel of frosted glass arches over all of it, and two wide soft shafts of sun come down through dusty air onto the left colonnade and the far wall.
Small travellers with cases cross the polished marble. In front stands a long bench with a rolled rail; on it a man in a green coat, chin sunk in a thick scarf, a blue suitcase, and between them the pigeon.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A ticket sticks out of the sleeper's coat pocket. The pigeon takes it by the corner, tugs, and has it. The man stirs; the bird drops the ticket and, by the time he has his eyes on it, is studying the ceiling.
He looks at the ticket, at the bird, and then up himself, to see what is so interesting. While he does, the bird peeks at him. He picks the ticket up, pushes it deep into the pocket, keeps his hand on it and nods off again.

How the loop closes. There is one ticket and it is never out of sight but for the time it is in the pocket under his hand. As he falls asleep the hand slides back to his lap and draws the ticket's corner out with it. The pigeon looks round to the right, looks back, and steps up to it: frame 0. The traveller in red comes in at the right, stops, and goes back out there; the two far ones are alike and half a way apart, so each ends the loop where the other began it. Nobody walks behind the sleeper: `folk` refuses it.

The camera. `hall` casts 25 rays a pixel through a room given in metres: walls, columns, doorways, an elliptical barrel and the floor, seen from 1.6 m up. The shafts are not drawn: each ray adds up how much sunlit air it passes (`sunlit`), so they are soft, wide and lie behind the near columns. `polish` mirrors the room faintly in the marble.
The ribs of the barrel run one way only, across it.

The face. The horizon lies ten rows lower, so that clock and date stand on the glass alone, with the dark text pair; the bench drops by five rows. Nothing changes at x 10-54 above row 28, dust included.

Facts, from written sources (the Chicago Architecture Center, the American Planning Association's page on the station and Wikipedia; for the bird the Missouri Department of Conservation and Cornell's bird guide): the barrel-vaulted skylight is 219 feet (67 m) long and 115 feet (35 m) above the floor; Corinthian columns, marble floor, brass lamps and long oak benches; a pigeon is about 32 cm long, with a small head, short pink legs and two dark bars on the wing.

Where it departs from them. The hall is 66 m long, 31 wide and 33.5 high, with 16.6 m columns, 33 pixels for the second one on the left and 12 for the last; there are fewer columns than in the room, their capitals are plain, and lamps, statues, clock, signs and boards are left out. The winter sun stands much lower than these shafts, which fall at some 60 degrees.
At the bench a metre is 20 pixels, but the man's head is half as large again as life, the pigeon, 13 pixels long, about twice, so that it can act, and the ticket is 15 by 20 cm. Nobody feeds it, and it gets nothing.

New here for the series: the ramps il_travertine, il_skylight, il_hallfloor, il_oak, il_pigeon and il_leather; the helpers `sunlit`, `hall`, `room`, `polish`, `dust`, `bench`, `suitcase`, `head`, `traveller`, `ticket`, `pigeon`, `folk`, `tale`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'union-station-hall'
FRAMES, SPEED = 48, 200
META = {"title": "The Great Hall", "category": "creative",
        "description": "Winter light falls through a barrel skylight in Chicago while a traveller sleeps on a long bench and a pigeon takes an interest in the ticket. "
                       "#chicago #pigeon #pixelart"}
# the series' dark text pair, for pale skies and pale glass
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the opener, lakefront_sea_smoke.py
    'il_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'il_domegold': pk.make_ramp(['#4A2A10', '#8C5614', '#C88A20', '#EAB844', '#F8DC88', '#FFF6D4']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'il_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'il_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'il_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'il_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'il_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'il_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'il_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'il_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'il_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'il_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    # ---- new here
    # warm stone: plum shade, clay, honey, cream in the sun
    'il_travertine': pk.make_ramp(['#3A2C42', '#6C5058', '#A07C6A', '#CDAB84', '#ECD3A8', '#FFF3D6']),
    # winter sky through frosted glass: grey pearl to warm cream
    'il_skylight': pk.make_ramp(['#7C8AA8', '#A0AEC2', '#C2CACE', '#DCD8C8', '#F0E4C6', '#FFF5DC']),
    # pink marble worn smooth
    'il_hallfloor': pk.make_ramp(['#3C2E44', '#6A525E', '#977876', '#C09F8E', '#E4CAAC', '#FFF0D2']),
    # oak benches, rubbed bright
    'il_oak': pk.make_ramp(['#28142A', '#552A2C', '#8A4E32', '#BA7A42', '#E0B06C', '#F9E0AC']),
    # a pigeon's slate
    'il_pigeon': pk.make_ramp(['#1A1E34', '#36405E', '#5A6A8C', '#8898B4', '#B8C4D2', '#EAEEEC']),
    # a leather suitcase
    'il_leather': pk.make_ramp(['#1E1A34', '#2E3A5A', '#46608A', '#6E8CB0', '#A6BECE', '#E4ECE8']),
})
FINE = ('il_skylight', 'il_travertine', 'il_hallfloor')          # quarter steps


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

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def limb(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the hall in metres: X right of our eye, H up from the floor, Z along. One level pinhole camera, 1.6 m up; f: pixels for a metre at one metre; vx, hz: where the hall runs to; fore: rows the bench and its people are moved down
EYE = 1.6
PLAN = {True: dict(vx=41, hz=34, f=40.0, fore=0), False: dict(vx=38, hz=44, f=40.0, fore=5)}
LEFT, RIGHT, LONG = -20.5, 10.5, 66.0                      # the two long walls and the far one
MID, HALF = (LEFT + RIGHT) / 2, (RIGHT - LEFT) / 2
SPRING, RISE = 19.5, 14.0                                  # where the barrel begins and how far it goes on up
PITCH, FIRST, BACK, ROUND = 9.4, 10.5, 2.4, 1.1            # columns: spacing, the first, how far the wall stands behind them, radius
SUN = (-0.52, -1.0, -0.16)                                 # the way the light falls
# where the sun comes through the skylight: from, to along the hall, from, to across it, strength
CLEAR = ((43.0, 47.0, 0.5, 8.5, 1.0), (21.5, 25.0, -1.5, 5.0, 1.0), (10.5, 14.0, 10.0, 19.0, 0.55))
SUB = 5                                                    # rays a pixel, each way


def soft(v, a, b, w):
    """1 inside a..b, fading over w at both ends."""
    return ease((v - a) / w + 0.5) * (1 - ease((v - b) / w + 0.5))


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def sunlit(X, H, Z, ways=CLEAR):
    """How much sun reaches a point: follow the light back up to the skylight."""
    t = 30.0 - H
    x, z = X - SUN[0] * t, Z - SUN[2] * t
    return sum(k * soft(z, a, b, 2.5) * soft(x, c, d, 3.0) for a, b, c, d, k in ways)


GLASS, RIB, STONE, SHAFT, GILT, DARK, FLOOR = range(7)
INKS = ('il_skylight', 'il_skylight', 'il_travertine', 'il_travertine', 'il_travertine', 'il_window', 'il_hallfloor')
_HALL = {}


def hall(art):
    """Cast SUB x SUB rays a pixel: what each meets, its tone, and how much lit air it passes. Returns material, step and light for every pixel."""
    if art in _HALL:
        return _HALL[art]
    P = PLAN[art]
    o = (np.arange(N * SUB) + 0.5) / SUB
    px, py = np.meshgrid(o, o)
    dx, dy = (px - P['vx']) / P['f'], (P['hz'] - py) / P['f']
    far = 1e9
    # the far wall, the floor, the long walls
    best = np.full(px.shape, LONG)
    mat = np.full(px.shape, STONE)
    H = EYE + dy * best
    step = 2.3 + 0.7 * (H > SPRING) - 0.5 * (np.abs(H - SPRING) < 0.8)
    # an even row of tall doorways in it, lit from beyond
    u = (dx * LONG - MID) / 6.0
    post = np.abs(u - np.round(u)) < 0.16
    way = (np.abs(u) < 2.5) & (H < 16.0) & ~post
    step = np.where(post & (H < 16.0), 3.3, step)
    step = np.where(way, 1.2, step)
    door = way & (H < 7.0) & (np.floor(u) != 0)
    mat[door], step[door] = DARK, np.where(np.floor(u) == -2, 4.2, 3.4)[door]
    t = np.where(dy < -1e-6, -EYE / np.minimum(dy, -1e-6), far)
    on = t < best
    best[on], mat[on] = t[on], FLOOR
    step[on] = 3.2
    for side, wall in ((-1, LEFT - 0.0), (1, RIGHT + 0.0)):
        t = np.where(side * dx > 1e-6, (wall + side * BACK) / np.where(side * dx > 1e-6, dx, 1), far)
        h = EYE + dy * t
        on = (t < best) & (h < 17.0) & (h > 0)
        z = t[on]
        bay = (z - FIRST) / PITCH
        n = np.floor(bay)
        q = np.abs(bay - n - 0.5)
        best[on], mat[on] = z, STONE
        s = 1.5 - 0.03 * (17.0 - h[on]) + (0.3 if side < 0 else 0.0)
        s = s + 0.5 * (np.abs(h[on] - 8.6) < 0.35)
        step[on] = s
        gap = np.zeros(on.shape, bool)
        gap[on] = (q < 0.3) & (h[on] < 7.4)
        mat[gap] = DARK
        step[gap] = (3.6 + 0.9 * (np.floor((t[gap] - FIRST) / PITCH) % 3 == 1) + 0.12 * (7.4 - h[gap]))
        # the band over the columns
        t = np.where(side * dx > 1e-6, wall / np.where(side * dx > 1e-6, dx, 1), far)
        h = EYE + dy * t
        on = (t < best) & (h >= 16.6) & (h <= SPRING)
        best[on], mat[on] = t[on], STONE
        step[on] = (3.5 + 1.3 * (h[on] > 18.8) - 1.2 * (np.abs(h[on] - 18.4) < 0.3) + (0.6 if side < 0 else -0.6))
        # the columns
        for i in range(9):
            zc = FIRST + PITCH * i
            if zc > LONG - 3:
                break
            xc = wall + side * 0.4
            for r, h0, h1, kind in ((ROUND, 1.0, 15.0, SHAFT), (1.4, 0.0, 1.0, SHAFT), (1.5, 15.0, 16.6, GILT)):
                a = dx * dx + 1
                b = dx * xc + zc
                c = xc * xc + zc * zc - r * r
                D = b * b - a * c
                t = np.where(D > 0, (b - np.sqrt(np.maximum(D, 0))) / a, far)
                h = EYE + dy * t
                on = (t < best) & (h >= h0) & (h < h1) & (t > 0)
                nx, nz = (dx[on] * t[on] - xc) / r, (t[on] - zc) / r
                # light from the hall's middle and from the near side, each column with a share of its own
                own = (0.0, 0.5, -0.4, 0.7, 0.1, -0.3, 0.6, 0.0, 0.3)[(i * 2 + (side > 0) * 3) % 9]
                lit = np.clip(-side * nx * 0.95 - nz * 0.1, -1, 1)
                best[on], mat[on] = t[on], kind
                step[on] = (3.4 if side < 0 else 2.3) + 1.9 * lit + own + (0.7 if kind == GILT else 0) + (0.6 if h0 == 0.0 else 0) - 0.03 * np.maximum(0, 6 - h[on])
    # the barrel
    a = (dx / HALF) ** 2 + (dy / RISE) ** 2
    b = dx * MID / HALF ** 2 + dy * (SPRING - EYE) / RISE ** 2
    c = (MID / HALF) ** 2 + ((SPRING - EYE) / RISE) ** 2 - 1
    D = np.maximum(b * b - a * c, 0)
    t = (b + np.sqrt(D)) / np.maximum(a, 1e-9)
    h = EYE + dy * t
    on = (h > SPRING) & (t < best) & (t > 0)
    ang = np.arctan2((h[on] - SPRING) / RISE, (dx[on] * t[on] - MID) / HALF)          # 0 at the right, pi at the left
    best[on], mat[on] = t[on], GLASS
    z = t[on]
    g = (2.4 if art else 1.9) + 1.0 * np.cos(ang - 1.0) - 0.012 * z
    rib = np.abs(((z / 5.5) % 1.0) - 0.5) * 5.5 < 0.42
    step[on] = np.maximum(0.75, g - np.where(rib, 1.2 * np.clip(1.25 - z / 80, 0.3, 1) * (0.35 + 0.65 * np.abs(np.cos(ang)) ** 0.7), 0))
    # how much lit air lies before it, and sun on the thing itself
    X, Y, Z = dx * best, EYE + dy * best, best
    air = np.zeros(px.shape)
    for k in range(90):
        s = (k + 0.5) / 90
        a = sunlit(X * s, EYE + dy * best * s, Z * s, CLEAR[1:2])      # over the glass only the near shaft, which runs on past the panel's top
        air += (a + np.where(mat == GLASS, 0, sunlit(X * s, EYE + dy * best * s, Z * s, CLEAR[::2]))) * best / 90
    hit = sunlit(X, Y, Z) * (mat != GLASS) * (Y < 30)
    # a pixel takes what most of its rays meet, and their mean tone
    cut = lambda v: v.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)  # noqa: E731
    M, S = cut(mat), cut(step)
    votes = np.stack([(M == k).sum(2) for k in range(7)], 2)
    win = votes.argmax(2)
    same = M == win[..., None]
    out = win, (S * same).sum(2) / same.sum(2), cut(air).mean(2), cut(hit).mean(2)
    _HALL[art] = out
    return out


def room(T, art):
    win, step, air, hit = hall(art)
    for k, name in enumerate(INKS):
        on = win == k
        v = step + np.where((k != GLASS) & (k != DARK), 2.0 * hit, 0)
        if k == FLOOR:
            depth = EYE * PLAN[art]['f'] / np.maximum(YY + 0.5 - PLAN[art]['hz'], 0.4)
            wide = (XX - PLAN[art]['vx']) * depth / PLAN[art]['f']
            v = v + 0.5 * (vn(wide * 0.5 + 40, depth * 0.35, 1.0, 11) - 0.5)
        T.put(on, name, whole(v, 4))
# ---- the bench, seen from in front and a little above; rows for the art, `fore` lower on the face
def bench(T, art):
    d = PLAN[art]['fore']
    x1 = 60
    top, seat, front = 46 + d, 55 + d, 58 + d
    T.put(box(0, front + 1, 63, 63), 'il_hallfloor', whole(1.3 + 0.0 * XX, 2))          # its shadow on the floor
    back = box(0, top + 2, x1, seat - 1)
    grain = 0.5 * (vn(XX * 0.35, YY * 1.5, 1.0, 51) - 0.5)
    T.put(back, 'il_oak', whole(3.9 - 0.14 * (YY - top) + grain, 2))
    for x in (15, 33, 50):                                 # joints between its boards, at unlike distances
        T.lift(back & (XX == x), -0.7)
    T.put(box(0, top, x1, top + 1), 'il_oak', 5.6)        # the rolled top rail, light along it
    T.put(box(0, top, x1, top), 'il_oak', 7.0)
    T.lift(back & (YY == top + 2), -1.2)
    T.put(box(0, seat, x1, front - 1), 'il_oak', whole(5.4 + 0.5 * (YY - seat) + grain, 2))
    T.put(box(0, front, x1, front), 'il_oak', 7.2)
    T.put(box(0, front + 1, x1, front + 2), 'il_oak', 2.6)
    T.put(box(0, front + 3, x1, front + 3), 'il_oak', 1.4)
    # the end: a solid board with a rolled arm
    T.put(box(x1 - 1, top - 1, x1 + 2, 63), 'il_oak', 3.6)
    T.put(box(x1 - 1, top - 1, x1 - 1, 63), 'il_oak', 5.0)
    T.put(box(x1 - 1, top - 2, x1 + 1, top - 1), 'il_oak', 6.6)
    arm = box(x1 - 2, seat - 5, x1 + 2, seat - 3)
    T.put(arm, 'il_oak', 4.6)
    T.put(arm & (YY == seat - 5), 'il_oak', 7.0)
    T.put(box(x1 + 2, front - 1, x1 + 2, 63), 'il_oak', 2.2)


CASE = ['....HHHH....',
        '....H..H....',
        '.oLLLLLLLLo.',
        'olllllllllld',
        'lllllllllldd',
        'aabaaaaaabaD',
        'llbllllllbld',
        'llllllllllld',
        'llllllllllld',
        'aabaaaaaabaD',
        'llbllllllbld',
        'lllllllllldd',
        '.dddddddddd.']


def suitcase(T, art):
    """A blue hard case with two straps, standing on the bench."""
    d = PLAN[art]['fore']
    T.put(box(47, 56 + d, 59, 56 + d), 'il_oak', 3.4)
    T.sprite(CASE, 46, 56 + d, dict(H=('il_oak', 2.6), o=('il_oak', 5.0), L=('il_leather', 6.4), l=('il_leather', 4.4), d=('il_leather', 3.0), a=('il_oak', 4.6), D=('il_oak', 3.2), b=('il_domegold', 6.8)))


# ---- the traveller. h g b hat; r hair; l s S skin, lit, plain, shaded; k eye; x a lid; n nose; m mouth
FACE = {'front': ['..ghghg..', '.hghghgH.', '.bbbbbbB.', '.rslllsr.', 'askslsksa', '.sssnsss.', '.sssssss.', '.ssoMoss.', '..sssss..'],
        'down': ['..ghghg..', '.hghghgH.', '.bbbbbbB.', '.rsssssr.', '.sssssss.', '.sxsssxs.', '.sssnsss.', '.sssssss.', '..sssss..'],
        'side': ['..ghghg..', '.hghghgH.', '.bbbbbbB.', '.rrssll..', '.rrsskl..', '..rsslln.', '..sssll..', '..ssssm..', '...ssss..']}
SKIN = 3.3
INK = dict(s=('il_skin', SKIN), l=('il_skin', SKIN + 0.8), S=('il_skin', SKIN - 0.8), n=('il_skin', SKIN + 1.5), m=('il_skin', SKIN - 1.0), M=('il_skin', SKIN - 1.0), o=('il_skin', SKIN - 0.5), x=('il_skin', SKIN - 1.0), a=('il_skin', SKIN - 0.5), k=('il_hair', 0.0), r=('il_hair', 8.0),
           h=('il_cloth_rust', 4.0), g=('il_cloth_rust', 5.0), H=('il_cloth_rust', 3.0), b=('il_cloth_rust', 6.4), B=('il_cloth_rust', 5.0))
WHO_X = 18                                                # the traveller's middle column


def head(T, d, kind, dy, eyes):
    rows = [list(r) for r in FACE[kind]]
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c == 'k' and eyes in ('shut', 'low'):
                r[i] = 'x'
    if kind == 'side' and eyes == 'low':                   # looking down, the mouth lies in the scarf's shade
        rows = [['s' if c == 'm' else c for c in r] for r in rows]
    if eyes == 'up':                                       # looking up: the eyes a row higher
        j = next(j for j, r in enumerate(rows) if 'k' in r)
        for i in (2, 6):
            rows[j - 1][i], rows[j][i] = 'k', 's'
    T.sprite([''.join(r) for r in rows], WHO_X - 4, 35 + d + dy + len(rows) - 1, INK)


def arm(T, pts, v, r=1.6):
    on = limb(pts[0], pts[1], r + 0.2, r) | limb(pts[1], pts[2], r, r - 0.2)
    T.lift((shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on & T.isa('il_cloth_green'), -1.0)
    T.put(on, 'il_cloth_green', v)
    T.lift(on & ~shifted(on, 0, 1), 0.8)
    T.lift(on & ~shifted(on, 0, -1), -0.7)


def fist(T, x, y):
    T.sprite(['ab.', 'bbc', '.cc'], x - 1, y + 1, dict(a=('il_skin', SKIN + 1.4), b=('il_skin', SKIN + 0.5), c=('il_skin', SKIN - 0.6)))


def traveller(T, art, a):
    d, x = PLAN[art]['fore'], WHO_X
    n = 45 + d                                            # the scarf's middle row
    b = a['breath']
    # legs, then the coat over the lap
    for q in (-6, 2):
        T.put(box(x + q, 58 + d, x + q + 4, 63), 'il_denim', 2.4)
        T.lift(box(x + q, 58 + d, x + q, 63), 0.8)
    coat = poly([(x - 3, n), (x + 4, n), (x + 8, n + 3), (x + 10.4, n + 8), (x + 10.8, 58 + d), (x - 9.6, 58 + d), (x - 8.4, n + 9), (x - 7, n + 3)])
    T.put(coat, 'il_cloth_green', whole(3.2 + 0.5 * (XX < x - 3) - 0.5 * (XX > x + 5), 2))
    lap = box(x - 8, 55 + d, x + 9, 58 + d)
    T.put(lap & coat, 'il_cloth_green', 4.4)
    T.lift(lap & coat & (YY == 58 + d), -1.4)
    T.lift(coat & (XX == x) & (YY > n + 3), -0.9)
    arm(T, ((x - 6, n + 4), (x - 7, n + 8), (x - 2.4, 56 + d)), 4.2)
    fist(T, x - 1, 56 + d)
    hx, hy = a['hand']
    ex = (x + 7 + min(max(hx - x - 7, -1), 3) * 0.4, n + 8)
    arm(T, ((x + 6, n + 4), ex, (hx - 0.8, hy + d)), 3.8)
    # the pocket on the hip, its flap lit, and what sticks out of it
    T.put(box(x + 7, 53 + d, x + 10, 55 + d), 'il_cloth_green', 2.4)
    if a['up']:
        ticket(T, x + 8, 53 + d - a['up'], a['up'])
    T.put(box(x + 7, 53 + d, x + 10, 53 + d), 'il_cloth_green', 5.4)
    fist(T, hx, hy + d)
    # the scarf, thick, wound twice; the chin sinks into it
    s = 44 + d - b
    head(T, d, a['head'], a['dy'], a['eyes'])
    wrap = (np.abs(XX - x) <= 5) & (YY >= s) & (YY <= s + 3) & ~((np.abs(XX - x) == 5) & ((YY == s) | (YY == s + 3)))
    T.put(wrap, 'il_wool', whole(7.6 - 0.7 * (YY == s + 3) - 0.9 * ((XX + (YY - s) * 2) % 4 == 0), 2))
    tail = box(x - 5, s + 4, x - 3, s + 9)
    T.put(tail, 'il_wool', whole(6.8 - 1.2 * ((YY - s) % 3 == 0), 2))


def ticket(T, x, y, tall=4, flat=False):
    """A cream card with one red edge and nothing on it. Its corner is (x, y)."""
    if flat:
        T.put(box(x, y, x + 4, y + 1), 'il_paint_cream', 8.6)
        T.put(box(x, y, x, y + 1), 'il_cloth_red', 5.0)
        T.put(box(x, y + 2, x + 4, y + 2), 'il_oak', 3.4)
    else:
        T.put(box(x, y, x + 2, y + tall - 1), 'il_paint_cream', 8.6)
        T.put(box(x, y, x + 2, y), 'il_cloth_red', 5.0)


# ---- the pigeon, facing left. h H head; e eye; k bill; c the white over it; g p the neck's green and plum; b B breast; w W wing, d its two bars; t tail; r legs
BODY = ['..bbpWWWW.....',
        '.bbbwwwwdWW...',
        '.bbbwwwdwwdW..',
        '.Bbbbwdwwdwttt',
        '..BBbbwwwwWttt',
        '...BBBBBB.....']
LEGS = {0: ['....r..r......', '...rr.rr......'], 1: ['.....rr.......', '....rrr.......']}
BIRD = {'stand': ['...hhh........', '..hehhH.......', '.kchhhH.......', '...gghh.......', '..gppgW.......'] + BODY,
        'up': ['..k...........', '..kch.........', '...hehh.......', '...hhhH.......', '...gghh.......', '..gppgW.......'] + BODY,
        'right': ['...hhh........', '..Hhheh.......', '..Hhhhck......', '..hhgg........', '..gppgW.......'] + BODY,
        'reach': ['...hhh...........', '..hehhg..........', '.kchhggpWW.......', '...hhgppWWWWW....', '.....bbbwwwwdWW..', '.....bbbwwwdwwdW.', '.....BbbbwdwwdwttT', '......BBbbwwwwWttt', '.......BBBBBB....']}
FEATHER = dict(h=('il_pigeon', 3.6), H=('il_pigeon', 2.6), e=('il_cloth_rust', 7.0), k=('il_pigeon', 0.6), c=('il_pigeon', 9.6), g=('il_greens', 4.6), p=('il_cloth_plum', 5.0), b=('il_pigeon', 6.2), B=('il_pigeon', 4.8),
               w=('il_pigeon', 7.8), W=('il_pigeon', 6.8), d=('il_pigeon', 2.8), t=('il_pigeon', 3.6), T=('il_pigeon', 2.4), r=('il_gullleg', 4.6))


def pigeon(T, art, kind, x, step):
    d = PLAN[art]['fore']
    rows = BIRD[kind]
    legs = [('...' + r) if kind == 'reach' else r for r in LEGS[step]]
    T.put(box(x + (6 if kind == 'reach' else 3), 57 + d, x + (15 if kind == 'reach' else 11), 57 + d), 'il_oak', 4.4)
    T.sprite(rows + legs, x, 57 + d, FEATHER)


# ---- far off across the floor
WALK = {0: ['.hh..', '.ff..', 'ccc..', 'cccq.', 'ccc.q', '.ll.B', '.l.lB'], 1: ['.hh..', '.ff..', 'ccc..', 'cccq.', 'ccc.q', '.ll.B', '.ll.B']}
FAR = {4: ['h.', 'c.', 'cb', 'l.'], 3: ['h.', 'cb', 'l.'], 2: ['c', 'l']}


def folk(T, art, p):
    """Everyone keeps to the right of the sleeper: two who stand and talk in the light; one with a wheeled case who comes in from the right, stops by the near column and goes back out;
    and two alike, half a way apart, who step out between the near columns and walk the length of the hall into a lit doorway, a walk of two loops."""
    P = PLAN[art]
    hz, lit = P['hz'], hall(art)[3]
    seen = np.zeros((N, N), bool)

    def walker(x, foot, rows, ink, flip=False, edge=N):
        W = Tones()
        on = W.sprite(rows, x, foot, ink, flip=flip) & (XX < edge)
        W.lift(on, 1.6 * float(np.clip(lit[min(63, foot), int(np.clip(x + 1, 0, 63))], 0, 1)))
        for name in W.names:
            T.put(on & W.isa(name), name, W.step)
        seen[on] = True

    near = int(P['vx'] + (RIGHT - 0.7) * P['f'] / (FIRST + PITCH))         # the left edge of the near column on the right, which hides who is behind it
    for way in sorted(((p + 10) / 64, (p + 42) / 64)):
        X, Z = 12.5 - 8.5 * min(1.0, way * 1.6), 22.0 + 43.0 * way
        tall = 4 if Z < 36 else 3 if Z < 53 else 2
        if way < 0.98:
            walker(int(round(P['vx'] + X * P['f'] / Z)), hz + int(round(EYE * P['f'] / Z)), FAR[tall], dict(h=('il_hair', 2.6), c=('il_cloth_plum', 3.0), b=('il_leather', 2.4), l=('il_shutter_black', 1.6)), edge=near)
    st = dict(h=('il_hair', 3.0), f=('il_skin', 4.2), c=('il_cloth_teal', 3.4), l=('il_shutter_black', 1.6), q=('il_steel', 2.4), B=('il_cloth_rust', 3.6))
    walker(29, hz + 5, ['hh', 'ff', 'cc', 'cc', 'cc', 'll', 'll'], st)
    walker(32, hz + 5, ['.h', '.f', 'cc', 'cc', '.l', '.l'], dict(st, h=('il_wool', 7.0), f=('il_skin', 3.4), c=('il_cloth_yellow', 4.0)))
    walker(26, hz + 5, ['BB', 'BB'], st)
    q = (p + 17) % 32                                      # 0-7 standing, then out, away while the two far ones step out, and in again
    x = 53 + (2 * (q - 7) if 7 < q <= 13 else 2 * (32 - q) if q > 13 else 0)
    walker(x, hz + 6, WALK[p // 2 % 2 if q > 7 else 1], dict(h=('il_hair', 1.4), f=('il_skin', 6.6), c=('il_cloth_red', 4.0), l=('il_shutter_black', 1.6), q=('il_steel', 3.0), B=('il_leather', 2.0)), flip=7 < q <= 13)
    assert not seen[:, WHO_X - 6:WHO_X + 7].any()          # nobody behind the sleeper's head or beside it
STILL = {}


def still(art):
    if art not in STILL:
        T = Tones()
        room(T, art)
        STILL[art] = T
    return STILL[art]


def polish(im, art):
    """The worn marble gives back a little of what stands over it, less and less toward us."""
    win = hall(art)[0]
    hz = PLAN[art]['hz']
    old = im.copy()
    for y in range(hz + 1, N):
        up = max(0, 2 * hz - y - 1)
        row = old[up]
        row = (np.roll(row, 1, 0) + 2 * row + np.roll(row, -1, 0)) / 4
        a = 0.34 * np.clip(1 - (y - hz) / 26.0, 0, 1)
        on = win[y] == FLOOR
        im[y, on] += ((row - im[y]) * a)[on]


def tale(p):
    """What everyone does at pose p: the traveller (head, how far it has sunk, eyes, hand, breath), the ticket, the pigeon (drawing, column, legs)."""
    a = dict(head='down', dy=2, eyes='shut', hand=(19, 56), breath=int(p % 8 in (2, 3, 4)), up=3)
    bird, card = ('reach', 28, 0), None
    if p in (2, 3):
        a.update(up=4)
    if p == 4:
        a.update(up=5)
    if p >= 5:
        bird = ('stand', 32, 0)
        a.update(up=0)
    if p in (5, 6):
        card = (31, 47)
    if p == 6:
        a.update(dy=1)
    if 7 <= p <= 25:
        a.update(head='front', dy=0, eyes='open', breath=0)
        bird = ('up', 33, 0)
    if p == 7:
        bird, card = ('stand', 33, 0), (31, 51)
    if 8 <= p <= 18:
        card = (30, 56)
    if 9 <= p <= 11:
        a.update(head='side', eyes='low', dy=1)
    if 12 <= p <= 13 or p == 16:
        a.update(head='side')
    if p in (14, 15):
        a.update(eyes='up')
        bird = ('stand', 33, 0)
    if p == 17:
        a.update(head='side', eyes='low', dy=1, hand=(26, 55))
    if p == 18:
        a.update(head='side', eyes='low', dy=1, hand=(29, 55))
    if p == 19:
        a.update(head='side', eyes='low', dy=1, hand=(28, 51))
        card = (27, 47)
    if p == 20:
        a.update(eyes='low', dy=1, hand=(27, 51), up=2)
    if 21 <= p <= 26:
        a.update(hand=(27, 53), eyes='low' if p < 23 else 'shut', dy=1)
    if p == 23:
        a.update(eyes='open', dy=0)
    if p == 24:
        a.update(eyes='shut', dy=1)
    if p >= 25:
        a.update(head='down', dy=1 if p == 25 else 2, eyes='shut')
    if p == 26:
        bird = ('stand', 33, 0)
    if p == 27:
        a.update(hand=(25, 52), up=2)
        bird = ('stand', 33, 0)
    if p >= 28:
        a.update(up=3)
        bird = ('right', 33, 0)
    if p >= 30:
        bird = ('stand', 32 if p == 30 else 31, 1 if p == 30 else 0)
    return a, card, bird


def dust(im, art, p):
    """A few specks that sink through the lit air, one row in four poses; each is back after a loop, and none is in the clock's space on a face."""
    _, _, air, _ = hall(art)
    win = hall(art)[0]
    for i in range(26):
        x = int(64 * _hash(i, 3, 17))
        top = 8 * int(8 * _hash(i, 4, 17)) + int(8 * _hash(i, 5, 17))
        y = top - top % 8 + (top + p // 4) % 8
        if y >= PLAN[art]['hz'] + 3 or (not art and y < 30) or win[y, x] == GLASS or air[y, x] < 0.9:
            continue
        im[y, x] += (np.array([255.0, 244.0, 214.0]) - im[y, x]) * 0.4 * min(1.0, air[y, x] / 2.4)


def scene(p, art):
    T = still(art).copy()
    im = np.zeros((N, N, 3))
    T.lay(im)
    win, _, air, _ = hall(art)
    polish(im, art)
    W = Tones()
    folk(W, art, p)
    W.lay(im)
    a = np.clip(air / 4.4, 0, 1) * np.where(win == GLASS, 0.55, 0.5)
    im += (np.array([255.0, 230.0, 180.0]) - im) * a[..., None]
    dust(im, art, p)
    F = Tones()
    bench(F, art)
    suitcase(F, art)
    who, card, bird = tale(p)
    d = PLAN[art]['fore']
    if card and card[1] == 56:
        ticket(F, card[0], card[1] + d - 1, flat=True)
    traveller(F, art, who)
    pigeon(F, art, *bird)
    if card and card[1] != 56:
        ticket(F, card[0], card[1] + d)
        if p == 19:
            fist(F, who['hand'][0], who['hand'][1] + d)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'station')


if __name__ == '__main__':
    skies = {'glass': [(0, pk.shade('il_skylight', 1.5)), (25, pk.shade('il_skylight', 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
