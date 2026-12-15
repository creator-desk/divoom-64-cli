"""rodeo-dusk: a horse and rider lean hard round a barrel in a small-town rodeo arena at dusk, for the Oklahoma series.

The picture. A palomino and its rider, in a plain coral shirt, jeans and a light hat, lean into the turn round one plain turquoise drum. The arena floor is raked red earth with a pool of floodlight on it. Behind it stand a
board fence and low wooden bleachers full of people in warm half-light. Two floodlight poles carry their lamps in a solid block and send broad soft beams down into the dusty air. The sky is slate and indigo with a last
band of rose and ember over the top bench.

The story, once a loop (48 frames at 200 ms). The horse gallops in from the left beyond the barrel, rounds it by the right in six leaning poses, its hooves under it and its back level, and runs out to the left on this side of it. Its hooves throw a fan of
dust, which swells in the light, hangs and thins; a ripple of raised arms passes along the benches; the arena is quiet; then a look-alike gallops in and reaches the pose of frame 0.
The rider steps on the even frames only, and the dust, the light and the arms on the odd ones, so nothing blinks and no step changes more than a twentieth of the panel.

The face. The benches and the arena lie below row 28 and the poles stand in the side columns; plain dusk sky lies behind the clock and the date.

For copying: solids, GALLOP and cast (a horse and rider of round solids, posed by hand, turned and leaned whole, each pixel given to the material that covers most of it), way (the run round the barrel), puffs and dusty (the fan
of dust), crowd and seat (people on benches) with arms, beam, lay_barrel. Tones, uncross and the small helpers come from tallgrass_bison.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rodeo-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Small-Town Rodeo", "category": "creative",
        "description": "A horse and rider lean hard round a barrel in a small-town rodeo arena at dusk, dust hanging in the floodlights, the wooden bleachers full. "
                       "#oklahoma #rodeo #pixelart"}
# the series' dusk pair, light on dark: an ice-blue clock and a wild-rose date
TEXT = ('#D4ECFF', '#FFBCCE')

# The first ramps are the series' own (tallgrass_bison.py); the ok_rodeo_ ones are this picture's.
pk.register_ramps({
    # dusk and night sky: night blue (0-2), slate indigo (3-4), violet (5-6), rose (7), peach ember (8-10)
    'ok_dusk': pk.make_ramp(['#0B1030', '#19244E', '#33407A', '#625896', '#A66C98', '#E6947A', '#FFCE8C']),
    # mist and far hills: slate (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ok_mist': pk.make_ramp(['#5670A0', '#7E90BE', '#AAB0D4', '#D2C8DE', '#F2DAD2', '#FFF0D8']),
    # ripe wheat and dry grass: plum shade (0-2), bronze (3-4), gold (5-6), pale gold (7-8), cream (9-10)
    'ok_wheat': pk.make_ramp(['#52305A', '#8A5048', '#BE803A', '#E4AC46', '#F8D272', '#FFF2B8']),
    # blue-green pool: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8), foam (9-10)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # river and puddle water: slate ink (0-2), slate blue (3-5), lilac (6), peach shine (7-8), gold (9-10)
    'ok_river': pk.make_ramp(['#1C2850', '#3A5080', '#6A80AC', '#A8A0BE', '#ECBCA4', '#FFE6B4']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # white-painted concrete, boards and paint: slate-blue shade (0-2), blue-grey (3-5), lilac-white (6), cream (7-10)
    'ok_white': pk.make_ramp(['#44548A', '#7486B4', '#A6B2D0', '#D6D4DE', '#F8E6CE', '#FFF8E4']),
    # terracotta and brick: plum shade (0-2), brick (3-4), terracotta (5-6), warm buff (7-8), cream (9-10)
    'ok_brick': pk.make_ramp(['#2C183C', '#5E2C42', '#944440', '#BE6C50', '#E2A276', '#FEDEAE']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # painted steel, trucks, boats, grain bins: navy (0-2), slate paint (3-5), pale blue-green (6-7), warm edge (8-10)
    'ok_steel': pk.make_ramp(['#151E40', '#2A4266', '#4A6E8E', '#82A2B0', '#C6D0C4', '#FFF2CC']),
    # lamps, floodlights, lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ok_lamp': pk.make_ramp(['#2C1842', '#6C2E4E', '#B8543E', '#F0923A', '#FFCE64', '#FFF6CC']),
    # ground and grass under a lamp at night: blue dark (0-2), dusky olive (3-4), old gold (5-7), warm light (8-10)
    'ok_lamplit': pk.make_ramp(['#101E40', '#263C50', '#5A5A46', '#A27E42', '#E6B25C', '#FFEAB0']),
    # dark umber coats: near black (0-1), dark umber (2-3), umber (4-5), brown (6), gold rim (7-8), bright rim (9-10)
    'ok_umber': pk.make_ramp(['#140C26', '#2E1C34', '#52302E', '#82502F', '#D8923E', '#FFD88C']),
    # violet flowers (coneflower, thistle, verbena): plum (0-2), violet (3-5), pale violet (6-7), blush (8-10)
    'ok_violet': pk.make_ramp(['#46286A', '#7C489C', '#B07AC4', '#DAAADC', '#F4D2EA', '#FFF2F2']),
    # raked arena earth under floodlights: wine shade (0-2), red-brown (3-5), lit copper (6-7), apricot (8-10)
    'ok_rodeo_earth': pk.make_ramp(['#2A1238', '#58203C', '#8C3A3A', '#B45A40', '#DC8C58', '#FFCC94']),
    # dust in the light: wine (0-1), red-brown (2-3), copper rose (4-5), apricot (6-7), cream (8-10)
    'ok_rodeo_dust': pk.make_ramp(['#4C1E3C', '#84383C', '#B8604A', '#E09464', '#FACA94', '#FFF0CC']),
    # a palomino coat: plum shade (0-2), tan (3-4), gold (5-7), pale gold (8-10)
    'ok_rodeo_coat': pk.make_ramp(['#4A2440', '#86503E', '#C48442', '#F2BA62', '#FFDE98', '#FFF4CC']),
    # its mane and tail: lilac shade (0-3), cream (5-10)
    'ok_rodeo_mane': pk.make_ramp(['#5C4A78', '#9484A4', '#D0BCC0', '#FAE8D0', '#FFFAEC']),
    # the rider's shirt: wine (0-2), raspberry (3-5), coral light (7-10)
    'ok_rodeo_shirt': pk.make_ramp(['#4A1040', '#8C1C48', '#D03458', '#F8666C', '#FFB49C']),
    # jeans: navy (0-2), denim (3-6), pale (8-10)
    'ok_rodeo_denim': pk.make_ramp(['#10153C', '#243068', '#3C5AA4', '#6C90D0', '#B4CCEC']),
    # skin in warm light: plum (0-2), brown (3-5), peach (6-10)
    'ok_rodeo_skin': pk.make_ramp(['#3A1C3C', '#70404C', '#B07058', '#E8A680', '#FFD8B0']),
    # the barrel's paint, one plain turquoise: deep teal (0-2), turquoise (4-6), pale (8-10)
    'ok_rodeo_barrel': pk.make_ramp(['#0A2850', '#0E5878', '#1498A0', '#4CD0C0', '#C0F8DC']),
})
FINE = ('ok_dusk',)                   # laid in quarter steps; the others in half steps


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


# ---- the horse and rider: one small figure of round solids in metres (x forward, y to its left, z up), posed by hand, turned and leaned whole, and seen from a little above.
# Four moments of the gallop. For each: how high the body rides and how far the forehand drops, then knee and hoof of the near and the far foreleg and hock and hoof of both hind legs (x, z)
GALLOP = {
    'gather': dict(up=0.06, dip=0.00, fore=(((0.62, 0.62), (0.28, 0.42)), ((0.52, 0.52), (0.12, 0.30))), hind=(((-0.50, 0.50), (-0.02, 0.16)), ((-0.34, 0.46), (0.18, 0.12)))),
    'push': dict(up=0.00, dip=-0.10, fore=(((0.86, 0.82), (0.74, 0.42)), ((0.80, 0.66), (0.52, 0.36))), hind=(((-0.98, 0.52), (-0.92, 0.02)), ((-0.78, 0.48), (-0.48, 0.02)))),
    'reach': dict(up=0.02, dip=0.02, fore=(((0.88, 0.66), (1.22, 0.34)), ((0.78, 0.56), (0.96, 0.14))), hind=(((-1.08, 0.60), (-1.44, 0.26)), ((-1.00, 0.46), (-1.22, 0.08)))),
    'land': dict(up=-0.02, dip=0.08, fore=(((0.66, 0.48), (0.80, 0.02)), ((0.54, 0.46), (0.36, 0.02))), hind=(((-0.94, 0.70), (-1.14, 0.46)), ((-0.82, 0.62), (-0.86, 0.32)))),
    # the turn: hindquarters a little low, hind hooves planted under the body, the forelegs apart
    'sit': dict(up=-0.03, dip=-0.07, fore=(((0.80, 0.68), (0.54, 0.48)), ((1.02, 0.82), (1.46, 0.38))), hind=(((-1.04, 0.54), (-0.86, 0.04)), ((-0.76, 0.50), (-0.44, 0.04))), wide=0.17, proud=0.12),
    'plant': dict(up=-0.02, dip=-0.04, fore=(((0.70, 0.54), (0.64, 0.04)), ((0.84, 0.74), (0.66, 0.42))), hind=(((-1.02, 0.54), (-0.90, 0.04)), ((-0.84, 0.50), (-0.54, 0.04))), wide=0.19, proud=0.12),
    'square': dict(up=-0.02, dip=-0.04, fore=(((0.72, 0.58), (0.82, 0.10)), ((0.62, 0.52), (0.60, 0.04))), hind=(((-0.90, 0.50), (-0.72, 0.04)), ((-0.96, 0.52), (-0.84, 0.04))), wide=0.17, proud=0.14),
}
STRIDE = ('gather', 'push', 'reach', 'land')


def solids(pose, look=0.0, sway=0.0):
    """The figure as tapering rods: (material, from, to, thickness there, thickness here). look: how far head and neck bend to its left; sway: the tail's swing."""
    G = GALLOP[pose]
    u, d, side, proud = G['up'], G['dip'], G.get('wide', 0.15), G.get('proud', 0)

    def b(x, y, z):                    # a point of the body, with the forehand up or down
        return x, y, z + u - d * (x + 0.2) * 0.9
    L = []
    for near, y in ((0, side), (1, -side)):
        for limb, root, r in ((G['fore'], (0.46, 0.98), (0.135, 0.085, 0.06)), (G['hind'], (-0.62, 1.02), (0.20, 0.10, 0.065))):
            (kx, kz), (hx, hz) = limb[near]
            a, k, h = b(root[0], y, root[1]), (kx, y, kz + u), (hx, y * 0.9, hz + u * 0.5)
            L += [('coat', a, k, r[0], r[1]), ('leg', k, h, r[1] * 0.9, r[2]), ('hoof', h, (h[0] + 0.07, h[1], h[2] - 0.0), 0.07, 0.07)]
    L += [('coat', b(-0.62, 0, 1.17), b(0.0, 0, 1.12), 0.34, 0.33), ('coat', b(0.0, 0, 1.12), b(0.42, 0, 1.16), 0.33, 0.33)]
    ear = 0.08 if proud else 0.05
    poll, nose = b(1.06, look * 0.55, 1.74 + proud), b(1.44 - proud * 0.4, look * 0.95, 1.36 + proud * 1.2)
    L += [('coat', b(0.44, 0, 1.30), b(0.80, look * 0.22, 1.54 + proud * 0.5), 0.26, 0.19), ('coat', b(0.80, look * 0.22, 1.54 + proud * 0.5), poll, 0.19, 0.135), ('coat', poll, nose, 0.145, 0.085),
          ('nose', nose, (nose[0] + 0.03, nose[1], nose[2] - 0.04), 0.095, 0.09), ('coat', (poll[0] - 0.04, poll[1] + 0.07, poll[2] + 0.1), (poll[0] - 0.02, poll[1] + 0.09, poll[2] + 0.25), ear, ear - 0.015),
          ('coat', (poll[0] - 0.04, poll[1] - 0.07, poll[2] + 0.1), (poll[0] - 0.02, poll[1] - 0.09, poll[2] + 0.25), ear, ear - 0.015)]
    L += [('eye', (poll[0] + 0.11, poll[1] + y, poll[2] - 0.05), (poll[0] + 0.13, poll[1] + y * 1.02, poll[2] - 0.07), 0.05, 0.05) for y in (0.11, -0.11)]
    L += [('mane', (poll[0] + 0.12, poll[1], poll[2] + 0.03), (nose[0] + 0.03, nose[1], nose[2] + 0.10), 0.055, 0.055)]          # a white blaze
    for t, back in ((0.15, 0.20), (0.42, 0.30), (0.7, 0.32), (0.96, 0.26)):              # the mane in four flying locks
        x, y, z = 0.46 + 0.6 * t, look * 0.5 * t, 1.50 + (0.36 + proud) * t
        L.append(('mane', b(x, y, z), b(x - back, y + sway * 0.12, z + (0.10 if proud else 0.17)), 0.08 if proud else 0.10, 0.055))
    tail = [(-0.92, 0, 1.30), (-1.14, sway * 0.2, 1.42), (-1.42, sway * 0.6, 1.34), (-1.74, sway, 1.20)]
    L += [('mane', b(*p), b(*q), r, s) for p, q, r, s in zip(tail, tail[1:], (0.07, 0.10, 0.11), (0.10, 0.11, 0.05))]
    # the rider: plain shirt, jeans, boots, a light hat, hair tied back; a plain saddle
    L += [('saddle', b(-0.26, 0, 1.46), b(0.14, 0, 1.45), 0.13, 0.12), ('saddle', b(-0.06, 0.27, 1.22), b(-0.06, -0.27, 1.22), 0.12, 0.12)]
    hip, neck = b(-0.08, 0, 1.64), b(0.12 - proud, 0, 2.10)
    for y in (0.2, -0.2):
        L += [('jeans', (hip[0], y * 0.6, hip[2]), b(0.24, y * 1.75, 1.40), 0.13, 0.105), ('jeans', b(0.24, y * 1.75, 1.40), b(0.04, y * 1.9, 1.00), 0.10, 0.075),
              ('boot', b(0.04, y * 1.9, 0.94), b(0.18, y * 1.9, 0.90), 0.075, 0.06),
              ('shirt', (neck[0], y * 0.95, neck[2] - 0.04), b(0.26, y * 1.35, 1.80), 0.08, 0.07), ('skin', b(0.28, y * 1.3, 1.79), b(0.50, y * 0.4, 1.74), 0.055, 0.055)]
    L += [('shirt', hip, neck, 0.17, 0.19), ('skin', (neck[0] + 0.07, 0, neck[2] + 0.24), (neck[0] + 0.09, 0, neck[2] + 0.22), 0.145, 0.14),
          ('hair', (neck[0] - 0.02, 0, neck[2] + 0.25), (neck[0] - 0.07, 0, neck[2] + 0.18), 0.15, 0.12), ('hair', (neck[0] - 0.10, 0, neck[2] + 0.16), (neck[0] - 0.36, sway * 0.3, neck[2] + 0.06), 0.085, 0.05)]
    hat = neck[2] + 0.37
    L += [('hat', (neck[0] + 0.28 * math.cos(a), 0.22 * math.sin(a), hat), (neck[0] + 0.05, 0, hat), 0.045, 0.05) for a in np.arange(0, 6.28, 0.35)]
    L += [('hat', (neck[0] + 0.02, 0, hat + 0.08), (neck[0] + 0.07, 0, hat + 0.13), 0.14, 0.12)]
    return L


MATTER = ('coat', 'leg', 'hoof', 'nose', 'mane', 'saddle', 'jeans', 'boot', 'shirt', 'skin', 'hair', 'hat', 'eye')
LAMPS = np.array([-0.45, -0.35, 0.82])          # toward the lamps: left, a little toward us, and above
CAMERA = math.radians(14)                       # how far from above we look
FINER = 6                                       # sub-pixels to a pixel


def cast(L, yaw, lean, scale, box=44, above=CAMERA, planted=False):
    """The figure turned to a heading (degrees: 0 runs right, 90 away from us, -90 toward us) and leaned to its right by `lean` degrees, as {(column, row): (material, light 0..1)} from the ground
    point under it. Each pixel is whole: the material that covers most of it, with that material's mean light. above: how far from above we look; planted: lean over the hooves and leave every hoof on the ground."""
    w = box * FINER
    deep, what, lit = np.full((w, w), -1e9), np.full((w, w), -1), np.zeros((w, w))
    c, s, cl, sl = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.cos(math.radians(lean)), math.sin(math.radians(lean))
    ce, se = math.cos(above), math.sin(above)
    k = scale * FINER

    def world(p):
        x, y, z = p
        y, z = (y - z * sl, z * cl) if planted else (y * cl - z * sl, z * cl + y * sl)
        return np.array([x * c - y * s, x * s + y * c, z])       # right, away, up
    lamp = LAMPS / np.linalg.norm(LAMPS)
    for name, p, q, r0, r1 in L:
        a, b = world(p), world(q)
        n = max(2, int(np.linalg.norm(b - a) / 0.03))
        for i in range(n + 1):
            t = i / n
            m, r = a + (b - a) * t, r0 + (r1 - r0) * t
            px, py = box / 2 * FINER + m[0] * k, (box - 6) * FINER - (m[2] * ce + m[1] * se) * k
            near = -m[1] * ce + m[2] * se
            x0, x1, y0, y1 = int(px - r * k), int(px + r * k) + 2, int(py - r * k), int(py + r * k) + 2
            if x0 < 0 or y0 < 0 or x1 > w or y1 > w:
                x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(w, y1)
                if x0 >= x1 or y0 >= y1:
                    continue
            gy, gx = np.mgrid[y0:y1, x0:x1]
            u, v = (gx + 0.5 - px) / (r * k), -(gy + 0.5 - py) / (r * k)
            f = 1 - u * u - v * v
            on = f > 0
            f = np.sqrt(np.maximum(f, 0))
            dd = near + f * r
            on &= dd > deep[y0:y1, x0:x1]
            normal = u * lamp[0] + (v * se - f * ce) * lamp[1] + (v * ce + f * se) * lamp[2]
            deep[y0:y1, x0:x1][on], what[y0:y1, x0:x1][on], lit[y0:y1, x0:x1][on] = dd[on], MATTER.index(name), normal[on]
    out = {}
    W = what.reshape(box, FINER, box, FINER).transpose(0, 2, 1, 3).reshape(box, box, -1)
    I = lit.reshape(box, FINER, box, FINER).transpose(0, 2, 1, 3).reshape(box, box, -1)
    D = deep.reshape(box, FINER, box, FINER).transpose(0, 2, 1, 3).reshape(box, box, -1)
    thin = {MATTER.index(n): m for n, m in (('leg', 1.5), ('hoof', 1.4), ('nose', 1.2), ('skin', 1.5), ('hat', 1.5), ('hair', 1.1), ('mane', 1.15), ('eye', 3.2))}
    for j, i in zip(*np.where((W >= 0).sum(2) >= 0.40 * FINER ** 2)):
        n = np.bincount(W[j, i][W[j, i] >= 0], minlength=len(MATTER)).astype(float)
        for m, f in thin.items():
            n[m] *= f
        m = int(n.argmax())
        at = W[j, i] == m
        out[int(i - box // 2), int(j - (box - 6))] = (MATTER[m], float(I[j, i][at].mean()), float(D[j, i][at].max()))
    return out


# the ramp of each material, with its steps from shade to full light
PAINT = {'coat': ('ok_rodeo_coat', 2.6, 7.5), 'leg': ('ok_rodeo_coat', 2.4, 7.0), 'hoof': ('ok_umber', 2.0, 4.0), 'nose': ('ok_rodeo_coat', 0.6, 3.0), 'mane': ('ok_rodeo_mane', 3.0, 10.0), 'saddle': ('ok_umber', 1.6, 5.0),
         'jeans': ('ok_rodeo_denim', 2.4, 8.0), 'boot': ('ok_umber', 1.4, 3.6), 'shirt': ('ok_rodeo_shirt', 2.6, 8.4), 'skin': ('ok_rodeo_skin', 3.6, 9.0), 'hair': ('ok_umber', 2.0, 5.6),
         'eye': ('ok_umber', 0.4, 0.8), 'hat': ('ok_rodeo_mane', 4.0, 10.0)}
# the heart of the turn, by step: pose, heading, lean, bend of the neck, swing of the tail, columns to the side. Nearer to a side view than the path itself, so that back, neck and legs read; every hoof that is down stays down
TURN = {21: ('square', -47, 26, -0.05, 0.1, 0), 22: ('plant', -112, 28, -0.1, 0.1, 1), 23: ('plant', -132, 28, -0.2, 0.1, 0), 0: ('sit', -142, 28, -0.25, 0.1, -1)}
_CAST = {}


def rider(pose, yaw, lean, scale, look, sway, turning=False):
    """One pose of the horse and rider as {(column, row): (ramp, step)}, in four flat tones a material."""
    key = pose, yaw, lean, scale, look, sway, turning
    if key not in _CAST:
        out, px = {}, cast(solids(pose, look, sway), yaw, lean, scale, above=math.radians(6) if turning else CAMERA, planted=turning)
        front = max(d for _, _, d in px.values())
        for q, (m, light, d) in px.items():
            ramp, dark, full = PAINT[m]
            t = min(3, max(0, math.floor((light + 0.25) / 1.2 * 4))) / 3
            back = (0.4 if turning else 1.8) * min(1, max(0, (front - d - 0.7) / 0.9)) if m in ('coat', 'leg') else 0          # what is further off is darker, so a head stands out from its body
            out[q] = ramp, dark + (full - dark) * t - back
        _CAST[key] = out
    return _CAST[key]


# ---- the plan. way: for each of the 24 steps of a loop (two frames each) the column and row of the ground under the horse, heading, lean, size and bend of the neck; None: the arena is empty
STEPS = FRAMES // 2


def way(cx, cy, rx, ry, near, far, out, into):
    """The run: in from the left beyond the barrel, round it by the right, and away to the left on this side of it."""
    W = {}
    size = lambda foot: round(far + (near - far) * (foot - cy + ry) / (2 * ry), 2)  # noqa: E731
    for n, turn, lean, look in ((19, 12, 12, 0), (20, 36, 24, 0), (21, 57, 33, 0.1), (22, 76, 38, -0.05), (23, 108, 42, -0.2), (0, 135, 44, -0.28), (1, 155, 34, -0.35), (2, 172, 20, -0.2)):
        a = math.radians(turn)
        foot = cy - ry * math.cos(a)
        W[n] = round(cx + rx * math.sin(a)), round(foot), -turn, lean, size(foot), look
    x = W[2][0]
    for n in range(3, 11):
        x -= out
        if x > -8:
            W[n] = x, cy + ry - (n - 2) // 2, 180, 6, round(0.95 * near, 2), 0
    x = W[19][0]
    for n in range(18, 12, -1):
        x -= into
        if x > -7:
            W[n] = x, cy - ry, 0, 4, far, 0
    return W


PLAN = {
    True: dict(
        sky=[(0, 1.6), (6, 2.6), (11, 4.0), (15, 5.6), (18, 7.2), (21, 8.2)],
        stand=(16, 30, 5), seats=3, fence=31, floor=37, dust_top=27,
        barrel=(14, 53, 9, 11), way=way(22, 53, 21, 6, 8.7, 7.8, 8, 7),
        poles=[(7, 4, 36), (57, 7, 36)], cones=[((7, 6), (24, 56), 4, 17, 2.4), ((57, 9), (42, 54), 4, 14, 2.4)]),
    False: dict(
        sky=[(0, 1.8), (10, 2.5), (19, 3.5), (25, 4.0), (27, 5.6), (29, 7.2), (32, 8.4)],
        stand=(29, 40, 4), seats=3, fence=41, floor=46, dust_top=34,
        barrel=(17, 57, 7, 9), way=way(25, 57, 17, 5, 7.8, 6.6, 7, 6),
        poles=[(4, 5, 45), (59, 8, 45)], cones=[((4, 7), (17, 62), 3, 13, 2.2), ((59, 10), (46, 62), 3, 12, 2.2)]),
}
SHIRTS = (('ok_river', 3.4), ('ok_brick', 3.8), ('ok_river', 4.6), ('ok_pool', 2.4), ('ok_wheat', 3.4), ('ok_violet', 1.8), ('ok_brick', 5.0), ('ok_river', 2.4), ('ok_lamplit', 4.0), ('ok_wood', 5.0), ('ok_rodeo_shirt', 2.6))
HAIR = (('ok_umber', 1.4), ('ok_umber', 3.4), ('ok_umber', 2.2), ('ok_wheat', 4.4), ('ok_umber', 0.8), ('ok_mist', 5.4), ('ok_wood', 4.4))


def crowd(P, seed=5):
    """The people on the benches, far row first: (column, row of the hair, shirt, hair, skin step, turned left?, wide?, child?)."""
    top, foot, pitch = P['stand']
    out = []
    for r in range(P['seats']):
        x, y, i = -1 - r % 2, top + r * pitch, 0
        while x < N + 1:
            a, b, c, d = (float(_hash(i, r, seed + k)) for k in range(4))
            if a > 0.06:
                out.append((x, y + (b > 0.6) - (b < 0.2 and r > 0), SHIRTS[int(c * 10.99)], HAIR[int(d * 6.99)], (5.4, 4.8, 3.4, 5.8)[int(a * 37) % 4], (b * 13) % 1 > 0.5, d > 0.35, b > 0.9))
            x += 3 + (d > 0.35) + (a > 0.8)
            i += 1
    return out


def seat(T, who, deep, arms=0):
    """One small person from the waist up: two pixels of hair over a face, and a shirt. arms: 1 half raised, 2 up."""
    x, y, (ramp, step), (hair, tone), skin, left, wide, child = who
    w = 3 if wide else 2
    T.dot(x, y, hair, tone + 0.8)
    T.dot(x + 1, y, hair, tone + 0.8)
    T.dot(x + (0 if left else 1), y + 1, 'ok_rodeo_skin', skin)
    T.dot(x + (1 if left else 0), y + 1, hair, tone)
    for j in range(2, deep):
        for i in range(w):
            T.dot(x + i - (wide and left), y + j, ramp, step - 0.8 * (i == (w - 1)) - 0.5 * (j - 2))
    if not child:
        T.dot(x + left, y + deep, 'ok_river', 0.8 + wide)
    for side in ((), (x + 2,), (x - 1, x + 2))[arms]:            # half up is one hand: two level ones make a cross
        T.dot(side, y + 2 - arms, 'ok_rodeo_skin', skin + 1.0)
        if arms == 2:
            T.dot(side, y - 1, 'ok_rodeo_skin', skin + 2.0)


def beam(q):
    """The steps one floodlight adds to the dusty air: strong near the lamps and down its middle, in three flat levels."""
    (x0, y0), (x1, y1), w0, w1, up = q
    t = (YY - y0) / (y1 - y0)
    mid, half = x0 + (x1 - x0) * t, w0 / 2 + (w1 - w0 / 2) * t
    edge = np.abs(XX - mid) / np.maximum(half, 0.5)
    lit = np.where(edge < 0.55, 1.0, np.where(edge < 0.8, 0.66, np.where(edge < 1.0, 0.33, 0.0)))
    return up * lit * np.where(t < 0, 0, 1) * (1 - 0.35 * np.clip(t, 0, 1)) * np.clip((1.12 - t) / 0.25, 0, 1)


_STILL = {}


def still(art):
    """All that never moves, as tones, with the light of the floods."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    T.put(YY < N, 'ok_dusk', whole(np.interp(YY, *zip(*P['sky'])), 4))
    top, foot, pitch = P['stand']
    T.put((YY >= top + 2) & (YY <= foot), 'ok_wood', 1.6)
    for r in range(P['seats']):
        T.put(YY == top + r * pitch + pitch - 1, 'ok_wood', np.where(vn(XX + 13 * r, YY, 5.0, 9) > 0.4, 3.6, 2.6))
        T.put(YY == top + r * pitch + pitch, 'ok_wood', 1.0)
    folk = crowd(P)
    for who in folk:
        seat(T, who, pitch - 1)
    # board fence: two boards with a gap, the posts only in the gap
    f = P['fence']
    for j, s in enumerate((5.6, 4.0, None, 5.0, 3.4, None)[:P['floor'] - f]):
        if s is None:
            T.put(YY == f + j, 'ok_wood', 0.8)
            T.put((YY == f + j) & (XX % 11 == 4), 'ok_wood', 4.2)
            for q in P['poles']:                                # no dark gap runs up to a dark pole: the two would make a cross
                T.put((YY == f + j) & (np.abs(XX - q[0]) <= 2), 'ok_wood', 3.8)
        else:
            T.put(YY == f + j, 'ok_wood', s - 0.8 * (vn(XX, YY, 7.0, 3) > 0.6))
    # raked earth: long shallow furrows that close up into the distance
    d = np.maximum(0.01, (YY - P['floor'] + 1) / (N - P['floor']))
    bow = np.hypot((XX - P['barrel'][0]) * 0.36, YY - P['barrel'][1] + 34)          # furrows bow round the near side, 2 to 3 rows apart
    s = 3.7 + 0.7 * d - 0.8 * (np.floor(bow) % 3 == 0) * (vn(XX, YY * 3, 8.0, 8) > 0.28)
    for (x, y), up, reach in ((P['cones'][0][1], 2.0, 30), (P['cones'][1][1], 1.8, 26)):
        r = np.hypot((XX - x) / reach, (YY - y) / (reach * 0.36))
        s = s + up * np.round(3 * np.clip(1.25 - r, 0, 1)) / 3
    T.put(YY >= P['floor'], 'ok_rodeo_earth', whole(s, 2))
    T.put(YY == P['floor'], 'ok_rodeo_earth', 2.0)
    air = np.maximum(beam(P['cones'][0]), beam(P['cones'][1])) * np.where(YY < P['floor'], 1.0, 0.55)
    for x, y, foot in P['poles']:
        for j in range(y + 3, foot):
            T.dot(x, j, 'ok_steel', 1.0)
        for j, r in enumerate(('orqro', 'qsrsq', 'orsqo', 'kkkkk')):
            for i, ch in enumerate(r):
                T.dot(x - 2 + i, y - 1 + j, 'ok_lamp' if ch != 'k' else 'ok_steel', {'k': 1.2, 'o': 7.6, 'q': 8.2, 'r': 9.0, 's': 10}[ch])
    _STILL[art] = T, folk, air
    return _STILL[art]


def lay_barrel(T, x, foot, w, h):
    """A plain steel drum in one colour: an oval lid, two rolled ribs, lit on the left."""
    for j in range(h):
        for i in range(w):
            if j in (0, h - 1) and i in (0, w - 1):
                continue
            t = (i + 0.5) / w
            s = 7.6 if t < 0.2 else 6.4 if t < 0.5 else 4.6 if t < 0.8 else 2.8
            if j < 2:
                s = 8.8 if j == 0 else 3.4 + 2.4 * (t < 0.5)
            elif j in (h // 3 + 1, 2 * h // 3 + 1):
                s += 1.2
            elif j == h - 1:
                s -= 1.6
            T.dot(x - w // 2 + i, foot - h + 1 + j, 'ok_rodeo_barrel', s)


AGES = 11                              # steps that a puff of dust lives
SWELL = (0.35, 0.8, 1.0, 1.0, 0.95, 0.85, 0.72, 0.58, 0.44, 0.3, 0.16)


def puffs(P, n):
    """The puffs in the air at step n, oldest first: (column, row, half width, half height, thickness, age 0..1). In the turn the hooves throw a fan of them outward and up; on the straight
    each stride leaves a low one behind. They slow down, swell, climb and thin."""
    out = []
    for age in range(AGES):
        m = (n - age) % STEPS
        if m not in P['way']:
            continue
        x, foot, yaw, lean, size, _ = P['way'][m]
        k, t, a = size / 10, age / (AGES - 1), math.radians(yaw)
        fan = ((0.3, 0.15), (0.8, 0.4), (1.2, 0.75), (1.5, 0.35)) if lean > 14 else ((0.3, 0.25),)
        for i, (wide, high) in enumerate(fan):
            h1, h2 = float(_hash(m, i, 5)), float(_hash(m, i, 8))
            go = 1 - (1 - t) ** 2.2                             # quick at first, then hanging
            dx, dy = -math.cos(a), math.sin(a)                  # back along the run
            ox, oy = -math.sin(a), -math.cos(a)                 # and outward from the turn
            throw = (13.0 if lean > 14 else 5.0) * k * wide
            px = x + 7 * k * dx + throw * go * (0.75 * ox + 0.65 * dx) + 2 * (h1 - 0.5)
            py = foot - 1 - (12.0 if lean > 14 else 5.0) * k * high * go - 4 * k * t * h2 + 0.3 * throw * go * oy * 0.3
            big = (0.75 + 0.5 * h2) * k * (1.0 if lean > 14 else 0.8)
            out.append((px, py, (3.2 + 7.6 * t ** 0.7) * big, (2.2 + 4.4 * t ** 0.7) * big, SWELL[age] * (1.0 if lean > 14 else 0.7), t))
    return sorted(out, key=lambda q: -q[5])


def dusty(im, P, n):
    """The picture with the dust of step n: balls lit from above, cream on the crown and copper below, laid in three strengths so that billows keep an edge."""
    thick, tone = np.zeros((N, N)), np.full((N, N), 5.5)
    for x, y, rx, ry, much, t in puffs(P, n):
        rag = 1 + 0.5 * (vn(XX + 7 * round(x), YY, 3.4, 41) - 0.5)
        u, v = (XX - x) / (rx * rag), (YY - y) / (ry * rag)
        q = np.sqrt(u ** 2 + v ** 2)
        s = 6.2 + 1.8 * np.clip(-0.45 * u - 0.95 * v, -1, 1) - 0.8 * t
        a = np.clip(2.6 * (1 - q), 0, 1) * much * np.clip((YY - P['dust_top']) / 10.0, 0, 1)
        tone = np.where(a > 0.4 * thick, tone + (s - tone) * np.clip(a * 1.5, 0, 1), tone)
        thick = np.maximum(thick, a) + 0.18 * np.minimum(thick, a)
    w = np.select([thick > 0.72, thick > 0.45, thick > 0.2], [0.8, 0.54, 0.27], 0.0)[..., None]
    return im * (1 - w) + colours('ok_rodeo_dust', whole(np.clip(tone, 3.0, 8.6), 1)) * w, w[..., 0]


def haze(n):
    """How much dust hangs in the beams at step n, 0 .. 1 in quiet steps: it swells after the turn and thins before the next run."""
    return (0.5, 0.5, 0.75, 0.75, 1, 1, 1, 1, 1, 1, 0.75, 0.75, 0.75, 0.5, 0.5, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.5)[n % STEPS]


def arms(x, n):
    """The ripple along the benches at step n: hands half up, up, half up, as it passes a column from left to right."""
    at = (n - 4) - x / 8.0
    return 2 if 0.5 <= at < 2.5 else 1 if -0.5 <= at < 3.5 else 0


_AIR = {}


def air(art):
    """The ground behind the rider at each of the 24 steps: scene, raised arms, light and dust. No pixel changes by more than 11 L* at a time for the dust."""
    if art not in _AIR:
        P = PLAN[art]
        T0, folk, light = still(art)
        want = []
        for n in range(STEPS):
            T = Tones()
            T.step, T.name, T.names = T0.step.copy(), T0.name.copy(), list(T0.names)
            for who in folk:
                up = arms(who[0], n)
                if up and not (not art and who[1] < 31):
                    seat(T, who, P['stand'][2] - 1, up)
            h = haze(n)
            lift = light * np.where(art | (YY >= 29), 0.55 + 0.45 * h, 0.775)
            im = np.zeros((N, N, 3))
            T.lay(im, whole(lift, 2), ('ok_dusk', 'ok_wood', 'ok_river', 'ok_brick', 'ok_white', 'ok_pool', 'ok_wheat', 'ok_violet', 'ok_rodeo_shirt', 'ok_lamplit', 'ok_leaf', 'ok_umber', 'ok_rodeo_skin', 'ok_mist', 'ok_rodeo_earth'))
            want.append(dusty(im, P, n)[0])
        now = want[0]
        for _ in range(2):
            laid = []
            for w in want:
                gap = np.abs(np.diff(pk.lightness([now, w]), axis=0)[0])
                now = now + (w - now) * np.minimum(1, 13 / np.maximum(gap, 1e-6))[..., None]
                laid.append(now)
        _AIR[art] = laid
    return _AIR[art]


def frame_at(k, art):
    """Frame k: the rider steps on the even frames, everything else on the odd ones."""
    P = PLAN[art]
    n = k // 2
    im = air(art)[((k + 1) // 2) % STEPS].copy()
    on = P['way'].get(n)
    bx, bf, bw, bh = P['barrel']

    def shadow(x, foot, w):
        s = ((XX - x) / w) ** 2 + ((YY - foot) / 1.5) ** 2 <= 1
        s &= YY > P['floor']
        im[s] = im[s] * 0.55 + colours('ok_rodeo_earth', np.array(1.0)) * 0.45
    shadow(bx + 2, bf, bw * 0.75)
    F = Tones()
    if on:
        x, foot, yaw, lean, size, look = on
        shadow(x + 1, foot, 1.2 * size * abs(math.cos(math.radians(yaw))) + 0.5 * size)
        if n in TURN:
            pose, yaw, lean, look, sway, aside = TURN[n]
            px = rider(pose, yaw, lean, size, look, sway, True)
            x, foot = x + aside, foot + 1                                       # the hooves stand in the middle of the shadow
        else:
            px = rider(STRIDE[n % 4], yaw, lean, size, look, (0.75 if lean > 14 else 0.1) + 0.2 * (n % 2))
    if on and on[1] <= bf:
        for (i, j), (ramp, step) in px.items():
            F.dot(x + i, foot + j, ramp, step)
    lay_barrel(F, bx, bf, bw, bh)
    if on and on[1] > bf:
        for (i, j), (ramp, step) in px.items():
            F.dot(x + i, foot + j, ramp, step)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'arena')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('ok_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
