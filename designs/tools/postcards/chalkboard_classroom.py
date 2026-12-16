"""chalkboard-classroom: an empty classroom on the first morning of school, with low sun in broad beams over the desks, on a 64x64 LED panel.

The picture. Early sun comes through tall windows on the right and falls in slanting beams across rows of small oak desks with blue chairs, before anyone has come. On the front wall hangs a dark green board in a pale frame, dead level. In
the foreground is the corner of the teacher's walnut desk with a globe on its slanted brass arm and one red apple, both with their shadows on the side away from the sun. Chalk dust hangs in the beams.

The room is laid out in metres and seen by a level camera that looks straight at the front wall, so the board and every row stay level while the window wall runs away from us. A pupil's desk is 0.60 m wide and 0.70 m high, a chair's back
0.83 m, the windows 2.25 to 2.35 m from sill to head. Pixels a metre: face 14 at the front wall, 17, 22 and 33 at the three rows; art 12.5 at the front wall, 16, 21 and 32 at the rows; 40 to 70 over the teacher's desk in both. The globe
(15 and 19 px, about 0.33 and 0.37 m where it stands) and the apple (8 px, about 0.13 m) are drawn a little large, so that they can be named at 1x.

The story, once a loop (48 frames at 200 ms, 32 poses). The globe makes one full turn. The shadows of leaves stir on the floor and the desks, dust sinks through the light, and a small blue bird comes to the sill, looks round the empty room
and leaves by the way it came.

On the face the board holds the clock and the date as chalk, with nothing drawn on it; one still beam crosses it, a soft step lighter than the rest. The art has a chalk drawing there: a sun, two tulips and a house. Nothing at
x 10-54 above row 28 changes on the face. The windows have uprights only, so no bars cross.

Helpers to copy: View (a level camera; box snaps a block's near face to whole pixels, so furniture keeps straight 1 px edges), desk, trace (blocks in a room, with sun through windows and cast shadows), windows, shafts (beams with a depth,
added as steps on each material's own ramp), globe (a turning sphere with simple continents on a leaning axis), motes, uncross."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chalkboard-classroom'
FRAMES, SPEED = 48, 200
META = {"title": "Classroom", "category": "everyday", "description": "Morning sun falls through tall windows over rows of empty desks on the first day, while a globe turns beside a red apple on the teacher's desk and chalk dust drifts in the light. #school #morning #pixelart"}
TEXT = ('#FFFCEE', '#FFE892')

pk.register_ramps({
    # plaster: mauve shade (0-3), warm grey-rose (4-5), honey (6-8), cream (9-10)
    'bs_room_wall': pk.make_ramp(['#4A4468', '#75698A', '#A68F92', '#D9B98E', '#F8DD9E', '#FFF6D2']),
    # floor boards: plum (0-2), chestnut (3-5), honey (6-8), pale gold (9-10)
    'bs_room_floor': pk.make_ramp(['#3A2848', '#6A4250', '#A26A4E', '#DC9E56', '#FACB76', '#FFF0B8']),
    # desk tops: warm oak
    'bs_room_oak': pk.make_ramp(['#482C44', '#804C48', '#BC7C4C', '#E8AE62', '#FFD888', '#FFF6CC']),
    # chairs: blue to pale sky, warmed at the top
    'bs_room_blue': pk.make_ramp(['#1E2450', '#2C4480', '#3E70A8', '#6CA2C0', '#B4CEC0', '#FFF2CC']),
    # chalkboard: deep green to chalky green
    'bs_room_board': pk.make_ramp(['#0C2A30', '#153F3C', '#22584A', '#3E7658', '#7A9C70', '#D8DCA8']),
    # steel legs
    'bs_room_steel': pk.make_ramp(['#262848', '#444A6C', '#707690', '#A8A4A4', '#E0CCA8', '#FFF4D0']),
    # window paint
    'bs_room_frame': pk.make_ramp(['#6C6488', '#9A8E9C', '#CCB8A8', '#F0DCB8', '#FFF6DC', '#FFFFF4']),
    # the teacher's desk: dark walnut to red gold
    'bs_room_walnut': pk.make_ramp(['#2C1A34', '#54283C', '#86443C', '#B86C44', '#E8A864', '#FFE4AC']),
    'bs_room_red': pk.make_ramp(['#4C1038', '#8C1838', '#CC2C38', '#EC5040', '#FF9474', '#FFF0DC']),
    'bs_room_brass': pk.make_ramp(['#3C2840', '#74503C', '#B08038', '#E4B44C', '#FFE08C', '#FFF8D8']),
    # the globe: sea, land and ice with the same steps of light
    'bs_room_ocean': pk.make_ramp(['#1A2C68', '#22509C', '#2E7CC4', '#5CA8DC', '#A0D4E8', '#E8F8F0']),
    'bs_room_land': pk.make_ramp(['#1C4448', '#2A6C4C', '#4C9C4C', '#8CC054', '#CCDC80', '#F8F8CC']),
    'bs_room_ice': pk.make_ramp(['#5C6CA0', '#8494BC', '#B0C0D4', '#D8E4E4', '#F4F8F0', '#FFFFFF']),
    'bs_room_sky': pk.make_ramp(['#8CB8D8', '#A8D0E4', '#CCE6EA', '#EEF6E4', '#FFFCE4']),
    # leaves outside, in sun
    'bs_room_leaf': pk.make_ramp(['#2C6448', '#4C8C48', '#86B44C', '#C0D468', '#E8EC9C', '#FBFAD4']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
SUB = 4


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=1.0, seed=0):
    """Smooth value noise in 0..1 on arrays."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the room in metres: x to the right of the eye, y up from the floor, z away from us

class View:
    """A level camera looking straight at the front wall. far: the front wall's distance; right: the window wall's x."""

    def __init__(self, middle, horizon, eye, focal, far, right):
        self.middle, self.horizon, self.eye, self.focal, self.far, self.right = middle, horizon, eye, focal, far, right

    def scale(self, z):
        return self.focal / z

    def col(self, x, z):
        return self.middle + self.focal * x / z

    def row(self, y, z):
        return self.horizon + self.focal * (self.eye - y) / z

    def box(self, x0, x1, y0, y1, z0, z1, mat, step, thin=False):
        """A block whose near face is snapped to whole pixels, so that edges stay straight and level. thin: at least a pixel wide."""
        k = self.scale(z0)
        a, b = round(self.col(x0, z0)), round(self.col(x1, z0))
        t, u = round(self.row(y1, z0)), round(self.row(y0, z0))
        b, u = max(b, a + 1), max(u, t + 1)
        return ((a - self.middle) / k, (b - self.middle) / k, self.eye - (u - self.horizon) / k, self.eye - (t - self.horizon) / k, z0, z1, mat, step)


def desk(V, x, z):
    """A pupil's desk of oak on steel legs with a blue chair pushed half under it, seen from behind. x: its middle, z: its near edge."""
    w, d, h = 0.60, 0.44, 0.70
    e = 1.0 / V.scale(z)
    out = [V.box(x - w / 2, x + w / 2, h - 0.045, h, z, z + d, 'oak', 4.0),
           V.box(x - w / 2 + 0.05, x + w / 2 - 0.05, h - 0.15, h - 0.04, z + 0.05, z + d - 0.04, 'oak', 2.2)]
    for side in (-1, 1):
        for zz in (z + 0.02, z + d - 0.05)[:1 if V.scale(z) < 24 else 2]:
            a = x + side * (w / 2 - 0.02) - (e if side > 0 else 0)
            out.append(V.box(a, a + 0.9 * e, 0, h - 0.04, zz, zz + 0.03, 'steel', 3.0))
    cw, zc = 0.38, z - 0.20
    e = 1.0 / V.scale(zc)
    for y0, y1 in ((0.63, 0.70), (0.76, 0.83)):
        out.append(V.box(x - cw / 2, x + cw / 2, y0, y1, zc, zc + 0.03, 'blue', 3.8))
    out.append(V.box(x - cw / 2, x + cw / 2, 0.41, 0.45, zc + 0.02, zc + 0.38, 'blue', 2.6))
    for side in (-1, 1):
        a = x + side * (cw / 2) - (e if side > 0 else 0)
        out.append(V.box(a, a + 0.9 * e, 0, 0.80, zc, zc + 0.03, 'steel', 2.4))
        if V.scale(z) > 24:
            out.append(V.box(a, a + 0.9 * e, 0, 0.42, zc + 0.34, zc + 0.37, 'steel', 1.8))
    return out


SUN = np.array([-1.0, -0.66, -0.30])                     # the way the light travels: in from the right, down, and a little toward us


def in_window(P, x, y, z):
    """How much sun reaches a point: follow the light back to the window wall."""
    t = (P['right'] - x) / -SUN[0]
    yy, zz = y - SUN[1] * t, z - SUN[2] * t
    out = np.zeros(np.shape(x), bool)
    for z0, z1 in P['windows']:
        n = P['panes']
        u = (zz - z0) / (z1 - z0) * n
        out |= (zz > z0) & (zz < z1) & (yy > P['sill']) & (yy < P['head']) & (np.abs(u - np.round(u)) * (z1 - z0) / n > 0.03)
    return out, yy, zz


def trace(V, P, boxes):
    """What every sample of the panel sees of the room: material, base step, point, and whether the sun reaches it."""
    g = (np.arange(N * SUB) + 0.5) / SUB
    X, Y = np.meshgrid(g, g)
    X, Y = X.ravel(), Y.ravel()
    dx, dy = (X - V.middle) / V.focal, (V.horizon - Y) / V.focal      # per metre of depth
    best = np.full(len(X), V.far)
    mat = np.full(len(X), 'wall', dtype='<U6')
    step = np.full(len(X), 4.0)
    for t, m, s in ((np.where(dy < 0, -V.eye / np.minimum(dy, -1e-9), 1e9), 'floor', 2.9), (np.where(dx > 0, V.right / np.maximum(dx, 1e-9), 1e9), 'side', 2.6), (np.where(dy > 0, (P['roof'] - V.eye) / np.maximum(dy, 1e-9), 1e9), 'wall', 5.6)):
        on = t < best
        best[on], mat[on], step[on] = t[on], m, s
    for x0, x1, y0, y1, z0, z1, m, s in boxes:
        lo, hi = np.full(len(X), z0), np.full(len(X), z1)
        side = np.zeros(len(X), int)
        for d, a, b, o, tag in ((dx, x0, x1, 0.0, 1), (dy, y0, y1, V.eye, 2)):
            dd = np.where(np.abs(d) < 1e-9, 1e-9, d)
            ta, tb = (a - o) / dd, (b - o) / dd
            n, f = np.minimum(ta, tb), np.maximum(ta, tb)
            side = np.where(n > lo, tag, side)
            lo, hi = np.maximum(lo, n), np.minimum(hi, f)
        on = (lo < hi) & (lo < best)
        best[on], mat[on] = lo[on], m
        step[on] = (s + np.where(side == 2, 1.4, np.where(side == 1, -0.9, 0.0)))[on]
    px, py, pz = dx * best, V.eye + dy * best, best
    lit, wy, wz = in_window(P, px, py, pz)
    top = mat == 'walnut'
    lit = np.where(top, (pz + 0.9 * px > P['pool'][0]) & (pz + 0.9 * px < P['pool'][1]), lit)      # the teacher's desk takes one plain pool of light
    for x0, x1, y0, y1, z0, z1, m, s in boxes:                          # shadows of the furniture
        lo, hi = np.full(len(X), 0.012), np.full(len(X), 9.0)
        for p, d, a, b in ((px, SUN[0], x0, x1), (py, SUN[1], y0, y1), (pz, SUN[2], z0, z1)):
            ta, tb = (a - p) / -d, (b - p) / -d
            lo, hi = np.maximum(lo, np.minimum(ta, tb)), np.minimum(hi, np.maximum(ta, tb))
        lit &= ~(lo < hi)
    return dict(mat=mat, step=step, x=px, y=py, z=pz, lit=lit, wy=wy, wz=wz)


def cells(a):
    return a.reshape(N, SUB, N, SUB).swapaxes(1, 2).reshape(N, N, SUB * SUB)


MATS = ('wall', 'side', 'floor', 'oak', 'blue', 'steel', 'board', 'frame', 'walnut', 'glass')
RAMP = dict(wall='bs_room_wall', side='bs_room_wall', floor='bs_room_floor', oak='bs_room_oak', blue='bs_room_blue', steel='bs_room_steel', board='bs_room_board', frame='bs_room_frame', walnut='bs_room_walnut')


def windows(V, P, R):
    """Paint the window wall's openings into the traced samples: frames with uprights only, a fanlight above, leaves and sky beyond."""
    on = R['mat'] == 'side'
    y, z = R['y'], R['z']
    for z0, z1 in P['windows']:
        m = 0.07
        out = on & (z > z0 - m) & (z < z1 + m) & (y > P['sill'] - m) & (y < P['head'] + m)
        R['mat'][out], R['step'][out] = 'frame', 6.0
        n = P['panes']
        u = (z - z0) / (z1 - z0) * n
        glass = out & (z > z0) & (z < z1) & (y > P['sill']) & (y < P['head']) & ((np.abs(u - np.round(u)) * (z1 - z0) / n > P['bar'] / 2) | (y > P['fan']))
        glass &= np.abs(y - P['fan']) > 0.04
        R['mat'][glass] = 'glass'
    shelf = on & (np.abs(y - P['sill'] + 0.08) < 0.05)
    R['mat'][shelf], R['step'][shelf] = 'frame', 7.4


def view_out(P, X, Y, w):
    """The view through the glass: pale sky above sunlit leaves."""
    edge = P['trees'] + 3.2 * (vn(X, 0 * X, 3.1, 5) - 0.5) * 2
    lump = vn(X + 0.5 * math.sin(w), Y + 0.3 * math.sin(2 * w), 2.3, 7)
    leaf = 3.0 + 3.6 * lump + 0.10 * (P['trees'] - Y)
    sky = 8.6 + 0.02 * Y
    return Y > edge, np.round(leaf), sky



LAND = ('............LLLL....................', '......LLLL..LLLL...........LLLL.....', '.LLLLLLLLLL..LL....LLLLLLLLLLLLLLLLL', '...LLLLLLLLL.....L.LLLLLLLLLLLLLLLL.',
        '.....LLLLLLL.....LLLLLLLLLLLLLLLL...', '......LLLLL......LLLLLLLLLLLLLLLL...', '.......LLL......LLLLLLL..LLLLLL.....', '........LL......LLLLLLLL.LL.LL......',
        '.........LLLL....LLLLLL.....LLL.....', '..........LLLLL....LLLL.....LLL.L...', '..........LLLLL....LLL.L.....LLLL...', '...........LLL.....LLL.......LLLLL..',
        '...........LL.......LL.......LLLL...', '...........LL......................L', '...........L........................', '....................................',
        '....................................', '....................................')
EARTH = np.array([[float(c == 'L') for c in r] for r in LAND])
TILT = math.radians(23.5)


def globe(im, cx, cy, r, turn):
    """A school globe on a slanted axis: cx, cy its middle (half pixels are fine), r its radius, turn in radians. A brass arm holds both poles and runs into a round foot."""
    top, low = cy - r, cy + r
    ax, ay = math.sin(TILT), -math.cos(TILT)                             # the axis leans to the right
    brass = lambda st: colours('bs_room_brass', np.array(float(st)))     # noqa: E731
    foot = int(round(low + 0.36 * r))
    half = int(round(0.5 * r))
    mid = int(round(cx - 0.5 - 0.12 * r))
    for y in range(int(low) - 1, foot):                                  # the stem
        for x in (mid, mid + 1):
            im[y, x] = brass(3.0 if x == mid else 6.5)
    for j, (w, st) in enumerate(((half - 2, 6.2), (half, 4.2))):
        for x in range(mid - w, mid + w + 2):
            im[foot - 1 + j, x] = brass(st + 2.2 * (x > mid + w * 0.3) - 1.2 * (x < mid - w * 0.4))
    R = r + 1.1
    for q in np.linspace(0, math.pi, 160):                               # the arm: half a ring from pole to pole, on the left
        c, s_ = math.cos(q), math.sin(q)
        x, y = cx + R * (c * ax - s_ * -ay), cy + R * (c * ay - s_ * ax)
        X, Y = int(math.floor(x)), int(math.floor(y))
        if 0 <= X < N and 0 <= Y < N:
            im[Y, X] = brass(7.4 if y < cy - 0.3 * r else 5.2 if y < cy + 0.5 * r else 3.4)
    for Y in range(int(top) - 1, int(low) + 2):
        for X in range(int(cx - r) - 1, int(cx + r) + 2):
            if not (0 <= X < N and 0 <= Y < N):
                continue
            g = (np.arange(4) + 0.5) / 4
            gx, gy = np.meshgrid((X + g - cx) / r, (Y + g - cy) / r)
            d = gx * gx + gy * gy
            on = d < 1
            if on.sum() < 8:
                continue
            gx, gy = gx[on], gy[on]
            gz = np.sqrt(1 - gx * gx - gy * gy)                          # toward us
            up = gx * ax + gy * ay
            e = gx * -ay + gy * ax                                       # east on the face of the globe
            lat, lon = np.arcsin(np.clip(up, -1, 1)), np.arctan2(e, gz) - turn
            v, u = (math.pi / 2 - lat) / math.pi * 18 - 0.5, np.mod(lon / (2 * math.pi) * 36 + 18, 36) - 0.5
            v0, u0 = np.floor(v).astype(int), np.floor(u).astype(int)
            fv, fu = v - v0, u - u0
            at = lambda j, i: EARTH[np.clip(j, 0, 17), np.mod(i, 36)]    # noqa: E731
            val = (at(v0, u0) * (1 - fu) + at(v0, u0 + 1) * fu) * (1 - fv) + (at(v0 + 1, u0) * (1 - fu) + at(v0 + 1, u0 + 1) * fu) * fv
            ice = (v > 14.9).mean() >= 0.5
            land = not ice and (val >= 0.5).mean() >= 0.5
            light = float((gx * 0.72 - gy * 0.46 + gz * 0.52).mean())
            st = round(2 * (3.6 + 4.2 * light)) / 2
            st = min(max(st, 1.5), 8.0)
            im[Y, X] = colours('bs_room_ice' if ice else 'bs_room_land' if land else 'bs_room_ocean', np.array(st))


APPLE = ('....k.GG', '...kgGG.', '.rrkkRR.', 'rrRrrRWR', 'qrRRRRWS', 'qrRRRRRS', 'qrrRRRRR', '.qrrRRR.', '..qqrr..')
APPLE_TONES = dict(k=('bs_room_walnut', 1.0), g=('bs_room_leaf', 1.0), G=('bs_room_leaf', 4.4), q=('bs_room_red', 1.6), r=('bs_room_red', 3.4), R=('bs_room_red', 5.0), S=('bs_room_red', 6.2), W=('bs_room_red', 9.4))


def lay(im, rows, x, foot, tones):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            X, Y = x + i, foot - len(rows) + 1 + j
            if ch in tones and 0 <= X < N and 0 <= Y < N:
                im[Y, X] = colours(tones[ch][0], np.array(float(tones[ch][1])))


def shafts(P, X, Y):
    """How far each pixel lies inside the beams, 0..1 in thirds, and the depth each beam hangs at. Each beam is two lines that slant down to the left and part a little."""
    out = []
    for (x, y0, y1), slope, part, z, strength in P['beams']:
        d = x - X
        a, b = y0 + slope * d, y1 + (slope + part) * d
        inside = np.clip(np.minimum(Y + 0.5 - a, b - Y - 0.5) / 1.5 + 0.5, 0, 1)
        out.append((np.round(inside * 3) / 3 * strength * (X < x), z))
    return out


def uncross(im):
    """Take out the small plus shapes that a ragged edge of light leaves: the middle pixel takes the colour of a corner."""
    L = im @ np.array([0.299, 0.587, 0.114])
    c = np.stack([L[1:-1, 1:-1], L[:-2, 1:-1], L[2:, 1:-1], L[1:-1, :-2], L[1:-1, 2:]])
    d = np.stack([L[:-2, :-2], L[:-2, 2:], L[2:, :-2], L[2:, 2:]])
    for y, x in zip(*np.nonzero((c.min(0) > d.max(0) + 9) | (c.max(0) < d.min(0) - 9))):
        im[y + 1, x + 1] = im[y, x]
    return im


_ROOM = {}


def paint_room(art, p):
    """The room in pose p: everything that does not move of its own accord, with the leaves' shadows on the sunlit places."""
    P = dict(PLAN[art])
    V = View(*P['view'])
    P['right'] = V.right
    if art not in _ROOM:
        R = trace(V, P, rows_of_desks(V, P['rows'], P['xs'], P['skip']) + [V.box(*b) for b in P['table']])
        windows(V, P, R)
        g = (np.arange(N * SUB) + 0.5) / SUB
        X, Y = (a.ravel() for a in np.meshgrid(g, g))
        wall = (R['mat'] == 'wall') & (R['z'] == V.far)
        for x0, x1, y0, y1, m, s in P['flat']:                           # flat things on the front wall: columns and rows
            on = wall & (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)
            R['mat'][on], R['step'][on] = m, s
        boards = R['mat'] == 'floor'
        R['step'] = R['step'] + np.where(boards, 0.7 * (_hash(np.floor(R['x'] / 0.22), 0 * R['x'], 3) - 0.5) - 0.5 * (np.mod(R['x'] / 0.22, 1) < 0.10), 0)
        low = (R['mat'] == 'wall') & (R['y'] < 0.85) | (R['mat'] == 'side') & (R['y'] < 0.80)
        R['step'] = R['step'] - 1.0 * low
        R['code'] = cells(np.array([MATS.index(m) for m in R['mat']]))
        count = np.stack([(R['code'] == i).sum(-1) for i in range(len(MATS))], -1)
        R['best'] = count.argmax(-1)
        R['sunny'] = R['lit'] & np.isin(R['mat'], ('floor', 'oak', 'blue', 'steel', 'walnut'))
        _ROOM[art] = R
    R = _ROOM[art]
    w = 2 * math.pi * p / BEATS
    sway = 0.07 * math.sin(w) + 0.04 * math.sin(2 * w)
    leaf = vn(R['wz'] + sway, R['wy'] + 0.5 * sway, 0.30, 11) * 0.6 + vn(R['wz'] - sway, R['wy'], 0.13, 12) * 0.4
    shade = np.clip((leaf - 0.50) * 9, 0, 1) * np.clip((2.9 - R['wy']) * 1.6, 0, 1)
    step = cells(R['step'] + R['sunny'] * (P['sun'] - 1.5 * shade))
    best = R['best']
    on = R['code'] == best[..., None]
    mean = (step * on).sum(-1) / on.sum(-1)
    deep = (cells(R['z']) * on).sum(-1) / on.sum(-1)
    R['deep'] = deep
    Y, X = np.mgrid[0:N, 0:N].astype(float)
    for a, z in shafts(P, X, Y):
        mean = mean + a * (deep > z) * np.where(best == MATS.index('board'), 0.45, 1.0) * ~np.isin(best, (MATS.index('glass'), MATS.index('walnut')))
    mean = np.round((mean - P['dim'] * (best != MATS.index('glass'))) * 2) / 2
    im = np.zeros((N, N, 3))
    for i, m in enumerate(MATS):
        here = best == i
        if m == 'glass':
            leafy, tone, sky = view_out(P, X, Y, w)
            im[here & leafy] = colours('bs_room_leaf', tone)[here & leafy]
            im[here & ~leafy] = colours('bs_room_sky', sky)[here & ~leafy]
        else:
            im[here] = colours(RAMP[m], mean)[here]
    return uncross(im)


def rows_of_desks(V, rows, xs, skip=()):
    return [b for j, z in enumerate(rows) for i, x in enumerate(xs) if (j, i) not in skip for b in desk(V, x, z)]


BIRD = {'sit': ('..BBB....', 'kbebB....', '.oOBBBb..', '.oOObbBb.', '..wOObbBB', '...l.l..B'), 'look': ('..BBB....', '..Bbebk..', '.oOBBBb..', '.oOObbBb.', '..wOObbBB', '...l.l..B'),
        'up': ('.....b.', '....bb.', 'kbBBb..', '.oOBBB.', '...w.BB'), 'down': ('kbB....', '.oBBB..', '..bbBBB', '.bb..wB', '.b.....')}
BIRD_TONES = dict(B=('bs_room_ocean', 2.2), b=('bs_room_ocean', 3.8), e=('bs_room_walnut', 0), k=('bs_room_steel', 3.6), o=('bs_room_walnut', 6.6), O=('bs_room_walnut', 5.4), w=('bs_room_frame', 8.0), l=('bs_room_walnut', 1.0))
# pose, sprite, how far from its place on the sill; it comes in over the leaves and goes back the same way
VISIT = {11: ('up', 9, -9), 12: ('down', 5, -5), 13: ('up', 2, -2), 22: ('up', 2, -2), 23: ('down', 5, -5), 24: ('up', 9, -9)}
JAR = ('.pp.yy.', 'pPPpyOy', '.pPgyy.', '..ggg..', '.jjgJJ.', '.jjjJJ.', '.jjjJJ.')
JAR_TONES = dict(p=('bs_room_red', 6.6), P=('bs_room_red', 4.6), y=('bs_room_brass', 7.0), O=('bs_room_brass', 4.6), g=('bs_room_land', 2.6), j=('bs_room_ocean', 4.6), J=('bs_room_ocean', 6.6))
BAG = ('..kk..', '..s.s.', '.TTTt.', 'TTTTTt', 'TTTTTt', 'tttttd', 'TTTTTt', 'TLLLTt', 'TtttTt', '.tttd.')
BAG_TONES = dict(k=('bs_room_steel', 1.5), s=('bs_room_walnut', 3.2), T=('bs_room_brass', 6.0), t=('bs_room_brass', 5.0), d=('bs_room_brass', 3.8), L=('bs_room_brass', 7.4))
CHALK = ('y...y...y................', '..yyyy...........ww......', '.yyYYyy.........wwww.....', 'y.yYYyy.y......wwwwww....', '.yyyyyy.......wwwwwwww...', '..yyyy.........pppppp....', 'y...y...y......pbbppp....', '.......o...o...pbbppp....',
         '......ooo.ooo..pppppp....', '......ooo.ooo..pppddp....', '.......g...g...pppddp....', '.......gg..gg..pppddp....', '.gggggggggggggggggggggg..')
CHALK_TONES = dict(y=('bs_room_brass', 7.4), Y=('bs_room_brass', 8.4), w=('bs_room_frame', 7.5), p=('bs_room_red', 7.6), b=('bs_room_ocean', 7), d=('bs_room_walnut', 6.4), o=('bs_room_red', 6.6), g=('bs_room_land', 6.0))


def motes(im, art, p):
    """Chalk dust: single pixels that hang in the beams, each a little paler than the light behind it, sinking and drifting a pixel every few poses and fading at both ends of its one life in the loop."""
    P = PLAN[art]
    for n in range(P['motes'][0]):
        (x, y0, y1), slope, part, z, _ = P['beams'][n % len(P['beams'])]
        u, v, born = float(_hash(n, 1, 35)), float(_hash(n, 2, 32)), int(_hash(n, 3, 33) * BEATS)
        age = (p - born) % BEATS
        X = P['motes'][1] + (x - 3 - P['motes'][1]) * u
        Y = y0 + slope * (x - X) + (y1 - y0) * (0.2 + 0.6 * v)
        X, Y = int(X - age / 8 + 1.3 * math.sin(age / 6 + n)), int(Y + age / 9)
        life = math.sin(math.pi * (age + 0.5) / BEATS)
        if not (0 <= X < N and P['motes'][2] <= Y < N) or life < 0.25 or _ROOM[art]['deep'][Y, X] < z:
            continue
        im[Y, X] += (colours('bs_room_wall', np.array(9.6)) - im[Y, X]) * round(0.62 * life * 4) / 4


def scene(art, p):
    P = PLAN[art]
    im = paint_room(art, p)
    for y, x0, x1 in P['shade']:                                         # what stands on the teacher's desk darkens it on the side away from the sun
        im[y, x0:x1 + 1] = colours('bs_room_walnut', np.array(2.8))
    if art:
        plain = im.copy()
        lay(im, CHALK, 4, 20, CHALK_TONES)
        im += 0.10 * (plain - im)                                        # chalk lets the board show through
    else:
        lay(im, BAG, 2, 22, BAG_TONES)
    for x, y, st in P['ledge']:
        im[y, x] = colours('bs_room_frame', np.array(float(st)))
    if P['jar']:
        lay(im, JAR, *P['jar'], JAR_TONES)
    x, y = P['bird']
    if p in VISIT:
        name, dx, dy = VISIT[p]
        pier = (_ROOM[art]['best'] == MATS.index('side'))[..., None]     # it passes behind the wall between two windows
        before = im.copy()
        lay(im, [row[::-1] if p > 20 else row for row in BIRD[name]], x + dx, y + dy, BIRD_TONES)   # it has turned round to leave
        if dx > 4:
            im = np.where(pier, before, im)
    elif 14 <= p <= 21:
        lay(im, BIRD['look' if 16 <= p <= 17 or p >= 20 else 'sit'], x, y, BIRD_TONES)
    cx, cy, r = P['globe']
    motes(im, art, p)
    globe(im, cx, cy, r, 2 * math.pi * p / BEATS + P['start'])
    lay(im, APPLE, *P['apple'], APPLE_TONES)
    return im


PLAN = {
    False: dict(view=(8, 22, 1.40, 100, 7.14, 3.28), windows=((5.95, 6.95), (4.1, 5.3), (2.4, 3.6), (0.7, 1.9)), rows=(5.9, 4.5, 3.0), xs=(1.1, 2.3), skip=(), sill=0.95, head=3.3, fan=2.9, panes=3, bar=0.09, roof=3.7, trees=16, sun=3.6, dim=0.5,
                flat=((10, 53, 1, 28, 'frame', 4.0), (12, 51, 3, 26, 'board', 2.6), (10, 53, 28, 29, 'frame', 1.5)),
                table=((-1.2, 0.42, 0.69, 0.75, 1.50, 2.45, 'walnut', 3.4), (-1.2, 0.38, 0.0, 0.70, 1.54, 2.4, 'walnut', 2.2)),
                beams=(((54, 3, 16), 0.62, 0.05, 6.4, 2.8), ((54, 22, 33), 0.62, 0.05, 4.7, 3.0), ((64, 41, 54), 0.62, 0.05, 2.6, 2.4)),
                globe=(10.5, 42.0, 7.5), start=1.2, apple=(21, 60), shade=((52, 0, 7), (53, 0, 12), (58, 16, 22), (59, 14, 23), (60, 15, 24)),
                jar=None, bird=(55, 28), motes=(14, 12, 30), pool=(1.52, 2.22), ledge=tuple((x, 27, 8.5) for x in (44, 45, 47)) + tuple((x, 27, 1.0) for x in (15, 16, 17, 18))),
    True: dict(view=(-1, 20, 1.45, 100, 8.0, 2.56), windows=((6.4, 7.6), (4.7, 5.9), (3.0, 4.2), (1.3, 2.5)), rows=(6.4, 4.75, 3.1), xs=(0.60, 1.75), skip=((2, 1),), sill=0.95, head=3.2, fan=2.75, panes=3, bar=0.09, roof=3.6, trees=14, sun=3.8, dim=0.9,
               flat=((2, 29, 5, 24, 'frame', 4.0), (3, 28, 6, 23, 'board', 2.6), (2, 29, 24, 25, 'frame', 1.5)),
               table=((0.60, 2.56, 0.69, 0.75, 1.40, 2.3, 'walnut', 3.4), (0.64, 2.56, 0.0, 0.70, 1.44, 2.25, 'walnut', 2.2)),
               beams=(((32, 2, 13), 0.62, 0.05, 7.0, 2.8), ((47, 12.5, 26.5), 0.62, 0.05, 3.9, 3.3), ((53, 39, 52), 0.62, 0.05, 2.5, 3.0)),
               globe=(52.5, 42.5, 9.5), start=1.2, apple=(38, 62), shade=((55, 38, 48), (56, 37, 53), (60, 33, 39), (61, 31, 40), (62, 33, 41)),
               jar=(32, 28), bird=(39, 29), motes=(16, 4, 26), pool=(2.25, 2.95), ledge=tuple((x, 23, 9) for x in (20, 21, 23)) + tuple((x, 23, 1.0) for x in (6, 7, 8, 9))),
}


def steady(F):
    """Calm the few pixels where two small changes meet: average them over time, 1-2-1 round the loop, until none goes on and off faster than the comfort rule allows."""
    weights = np.array([0.299, 0.587, 0.114])
    touched = set()
    for _ in range(20):
        L = pk.lightness(list(F))
        bad = set(pk._flickers(F @ weights, SPEED / 1000, 11, 0.5))
        for y, x in zip(*np.nonzero(L.max(0) - L.min(0) >= 8)):
            at = pk._peaks(L[:, y, x], 7.0)
            gaps = [b - a for a, b in zip(at, at[1:] + [at[0] + FRAMES])] if len(at) > 1 else [FRAMES]
            if min(gaps) < 3:
                bad.add((int(x), int(y)))
        if not bad:
            break
        touched |= bad
        for x, y in bad:
            s = F[:, y, x]
            F[:, y, x] = ((np.roll(s, 1, 0) + 2 * s + np.roll(s, -1, 0)) / 4).round()
    print('steadied', len(touched), 'px')
    return F


_CACHE = {}


def film(art):
    """All the frames of one version. Everything steps on the shared beat, so each pose is whole."""
    if art not in _CACHE:
        _CACHE[art] = steady(np.stack([np.clip(scene(art, beat(k)), 0, 255).round() for k in range(FRAMES)]))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'globe and light')


if __name__ == '__main__':
    board = {'board': [(y, pk.shade('bs_room_board', step)) for y, step in ((0, 2.5), (20, 2.5), (63, 4.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=board)
    pk.finish(problems, code)
