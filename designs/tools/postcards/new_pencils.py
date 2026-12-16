"""new-pencils: a new teal pencil turns in a little red sharpener and one long curl of shaving grows, on a pale desk with crayons, a ruler and a notebook, on a 64x64 LED panel.

The picture. A desk seen close from above in clean window light, which comes from beyond the left corner, so every shadow falls toward us and to the right. The hero is one big six-sided pencil in a colour of our own, with a scalloped edge where
paint meets wood, a dark point, a steel band and a pink rubber. Beside it lie a plain wedge sharpener with one blade and one screw, a small blue box of crayons without print, one crayon rolled free, a wooden ruler with even ticks and no
numbers, and a fresh spiral notebook with a plain lilac cover. Nothing carries a word, a number or a maker's mark.

Scale. Everything is modelled in centimetres and seen through one small camera: pencil 7 mm across its flats, crayon 8 mm, ruler 30 mm wide, sharpener 25 mm long. Near us a centimetre is about 10 px, in the middle about 7, at the notebook
about 5 (8, 6 and 4 on the face). Only the pencil's length is free: 10 cm in the art and 7 cm on the face, so that its point and its rubber are both in view.

The story, once a loop (48 frames at 200 ms, 32 poses on a beat of three frames, the third held). The pencil waits, freshly sharp, beside a ribbon at its longest. It slides into the sharpener; the old ribbon lets go and rolls off the near
edge; the free crayon rocks and settles. The pencil turns 15 degrees a pose, 240 in all, so it ends on its six-fold shape, while a new ribbon grows turn by turn out of the slot along the same line as the old one. The pencil slides out sharp, and
everything is where it began: the new ribbon is the old one drawn to its full length, so the loop closes without a jump. The shade of leaves sways over the desk once a loop.

On the face the notebook's plain cover holds the text in a dark pair: it is the one large, quiet, single-toned thing on the desk. Nothing at x 10-54 above row 28 changes.

Helpers to copy: Camera, Stage (a z-buffer for faces in centimetres with a height map for the sun's soft shadows; each pixel goes whole to the part that covers most of it), Place (a thing's own axes), tube, prism, pencil (scallops from the
cone meeting the flats), sharpener, strip with curl (a scalloped ribbon wound about a bent line), crayon, wire (a notebook's spiral)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'new-pencils'
FRAMES, SPEED = 48, 200
META = {"title": "New Pencils", "category": "everyday", "description": "A new teal pencil turns in a little sharpener and one long curl of shaving grows, on a pale desk with crayons, a ruler and a fresh notebook. #backtoschool #stilllife #pixelart"}
TEXT = ('#12184A', '#55082C')

COVER = ['#2E2A70', '#5A54AC', '#8C86D8', '#B6AEF0', '#E2DCFE']
pk.register_ramps({
    # the desk, pale birch: mauve shade (0-2), tan half shade (3-5), birch (6-8), cream sun (9-10)
    'bs_pencil_desk': pk.make_ramp(['#6A4C62', '#A07C78', '#CBA583', '#E8CD9F', '#FBEBC8']),
    # the pencil's paint: ink blue (0-1), deep teal (2-5), teal (6-7), a pale sheen (8-10)
    'bs_pencil_teal': pk.make_ramp(['#0A2444', '#0B4A62', '#0C7A80', '#2FB0A4', '#B6F0DC']),
    # cedar, for the cone and the shavings: plum brown (0-2), cedar (3-5), peach wood (6-8), cream (9-10)
    'bs_pencil_cedar': pk.make_ramp(['#5C2C3C', '#A45C48', '#DE9A66', '#F8CE98', '#FFF2D0']),
    'bs_pencil_lead': pk.make_ramp(['#14142C', '#26284A', '#4A5078', '#8A94B4', '#D0D8E8']),
    # band, blade and wire: slate (0-2), steel (3-6), bright (7-10)
    'bs_pencil_steel': pk.make_ramp(['#2C3456', '#5C6C90', '#98ACC4', '#D2E0E8', '#FFFFFA']),
    'bs_pencil_rubber': pk.make_ramp(['#7C2C5C', '#C0507C', '#F0849C', '#FFB0B4', '#FFDCD4']),
    # the sharpener and the red crayon
    'bs_pencil_red': pk.make_ramp(['#5C1038', '#A01C3C', '#E03C38', '#FF6C4C', '#FFB890']),
    'bs_pencil_blue': pk.make_ramp(['#14205C', '#1C40A0', '#2C70DC', '#60A8F4', '#BCE0FC']),
    'bs_pencil_yellow': pk.make_ramp(['#7C4024', '#C48020', '#F6BC20', '#FFDC50', '#FFF6B4']),
    'bs_pencil_green': pk.make_ramp(['#0C3C40', '#14703C', '#38A840', '#80D050', '#D8F4A0']),
    'bs_pencil_violet': pk.make_ramp(['#2C1458', '#54309C', '#8458D0', '#B48CF0', '#E4D0FC']),
    # the ruler, honey maple
    'bs_pencil_ruler': pk.make_ramp(['#5C3044', '#9C5C3C', '#D8943C', '#F4BC5C', '#FFE49C']),
    # the notebook's cover
    'bs_pencil_cover': pk.make_ramp(COVER),
    # paper: blue violet shade (0-2), grey lilac (3-5), soft white (6-8), white (9-10)
    'bs_pencil_page': pk.make_ramp(['#545A8C', '#8C94BC', '#BCC2D4', '#E4E2DE', '#FFFCF0']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


# ---- a small camera, a z-buffer and one window's light. Everything is in centimetres: x right, y away from us, z up from the desk.

SUN = np.array([-0.52, 0.30, 0.80])
SUN = SUN / np.linalg.norm(SUN)
SLIDE = -SUN[:2] / SUN[2]              # how far a shadow falls per centimetre of height
S = 5                                  # samples along each side of a panel pixel


class Camera:
    """height and back: the eye above the desk and in front of y = 0; down: degrees it looks down; focal in px."""

    def __init__(self, height, down, focal, middle=32.0, centre=32.0, x=0.0):
        a = math.radians(down)
        self.eye = np.array([x, 0.0, height])
        self.ahead, self.up = np.array([0, math.cos(a), -math.sin(a)]), np.array([0, math.sin(a), math.cos(a)])
        self.focal, self.middle, self.centre = focal, middle, centre
        g = (np.arange(N * S) + 0.5) / S
        X, Y = np.meshgrid(g, g)
        self.rays = self.ahead + ((X - middle) / focal)[..., None] * np.array([1.0, 0, 0]) - ((Y - centre) / focal)[..., None] * self.up

    def at(self, P):
        """(column, row, depth) of points in centimetres."""
        d = np.asarray(P, float) - self.eye
        z = np.maximum(d @ self.ahead, 0.05)
        return self.middle + self.focal * d[..., 0] / z, self.centre - self.focal * (d @ self.up) / z, z

    def desk(self, col, row):
        """The place on the desk, (x, y), seen at a panel place."""
        r = self.ahead + (col - self.middle) / self.focal * np.array([1.0, 0, 0]) - (row - self.centre) / self.focal * self.up
        return (self.eye - r * self.eye[2] / r[2])[:2]

    def scale(self, P):
        """Panel pixels per centimetre at a point."""
        return self.focal / float(self.at(P)[2])


CELL, LO, SIZE = 0.05, np.array([-13.0, -2.0]), 620


class Stage:
    """Faces with a z-buffer for the eye and a height map for the sun. Parts are numbered; each is one ramp and one crisp area."""

    def __init__(self, cam, base=None):
        self.cam = cam
        if base is None:
            m = N * S
            self.part, self.deep, self.step = np.zeros((m, m), int), np.full((m, m), 1e9), np.zeros((m, m))
            self.high = np.full((SIZE, SIZE), -1.0)
            self.ramps = [None]
        else:
            self.part, self.deep, self.step, self.high, self.ramps = base.part.copy(), base.deep.copy(), base.step.copy(), base.high.copy(), list(base.ramps)

    def new(self, ramp):
        self.ramps.append(ramp)
        return len(self.ramps) - 1

    def faces(self, Q, part, step, casts=True, near=0.0):
        """Q: n faces of m corners each (n, m, 3); part and step: one each or one per face."""
        Q = np.asarray(Q, float)
        n = len(Q)
        part, step = np.broadcast_to(part, n), np.broadcast_to(step, n)
        X, Y, Z = self.cam.at(Q)
        for i in range(n):
            for j in range(1, Q.shape[1] - 1):
                k = [0, j, j + 1]
                hit = _tri(X[i, k] * S, Y[i, k] * S, 1 / Z[i, k], N * S)
                if hit:
                    box, on, w = hit
                    z = 1 / np.maximum(w, 1e-6) - near
                    on = on & (z < self.deep[box])
                    self.deep[box][on], self.part[box][on], self.step[box][on] = z[on], part[i], step[i]
        if casts:
            G = (Q[..., :2] + Q[..., 2:] * SLIDE - LO) / CELL
            for i in range(n):
                for j in range(1, Q.shape[1] - 1):
                    k = [0, j, j + 1]
                    hit = _tri(G[i, k, 0], G[i, k, 1], Q[i, k, 2], SIZE)
                    if hit:
                        box, on, w = hit
                        self.high[box] = np.where(on, np.maximum(self.high[box], w), self.high[box])

    def places(self):
        return self.cam.eye + self.cam.rays * self.deep[..., None]

    def shade(self, P):
        """How much of the sun is hidden from each sample, 0..1, with a soft edge."""
        g = (P[..., :2] + P[..., 2:] * SLIDE - LO) / CELL
        out = np.zeros(P.shape[:2])
        for dx, dy in ((0, 0), (2, 1), (-2, -1), (1, -2), (-1, 2)):
            i = np.clip((g[..., 0] + dx).astype(int), 0, SIZE - 1)
            j = np.clip((g[..., 1] + dy).astype(int), 0, SIZE - 1)
            out += self.high[j, i] > P[..., 2] + 0.10
        return out / 5


def _tri(x, y, w, m):
    x0, x1 = max(0, int(x.min())), min(m, int(x.max()) + 2)
    y0, y1 = max(0, int(y.min())), min(m, int(y.max()) + 2)
    area = (x[1] - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (y[1] - y[0])
    if x0 >= x1 or y0 >= y1 or abs(area) < 1e-9:
        return None
    gx, gy = np.arange(x0, x1) + 0.5, (np.arange(y0, y1) + 0.5)[:, None]
    b = ((gx - x[0]) * (y[2] - y[0]) - (x[2] - x[0]) * (gy - y[0])) / area
    c = ((x[1] - x[0]) * (gy - y[0]) - (gx - x[0]) * (y[1] - y[0])) / area
    a = 1 - b - c
    return np.s_[y0:y1, x0:x1], (a >= -1e-6) & (b >= -1e-6) & (c >= -1e-6), a * w[0] + b * w[1] + c * w[2]


def normals(Q, out=None):
    """Unit normals of faces, turned away from the points `out` when given, else upward."""
    Q = np.asarray(Q, float)
    n = np.cross(Q[:, 2] - Q[:, 0], Q[:, -1] - Q[:, 1])
    n = n / np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]
    to = Q.mean(1) - out if out is not None else np.array([0, 0, 1.0])
    s = np.sign((n * to).sum(1))
    return n * np.where(s == 0, 1, s)[:, None]


def lit(n, low, high):
    """A step from how squarely a face meets the sun, with a little light from the room above."""
    return low + (high - low) * np.clip(0.80 * (n @ SUN) + 0.20 * n[..., 2], 0, 1)


# ---- the things on the desk. A thing lies along a direction: `at` is its place, `turn` its direction in degrees from x.

class Place:
    """A thing's own axes: s along it, t to its left, z up; lift: centimetres it rises per centimetre along s."""

    def __init__(self, x, y, turn, z=0.0, lift=0.0):
        a = math.radians(turn)
        self.o = np.array([x, y, z], float)
        s = np.array([math.cos(a), math.sin(a), lift])
        self.s = s / np.linalg.norm(s)
        self.t = np.array([-math.sin(a), math.cos(a), 0])
        self.u = np.cross(self.s, self.t)

    def __call__(self, s, t, z):
        s, t, z = np.broadcast_arrays(np.asarray(s, float), t, z)
        return self.o + s[..., None] * self.s + t[..., None] * self.t + z[..., None] * self.u


def tube(stage, P, rows, part, low, high, sides=18, spin=0.0):
    """A round thing: rows of (s, radius); part: one number, or one per band between rows."""
    f = np.linspace(0, 2 * math.pi, sides + 1) + spin
    rows = np.array(rows, float)
    ring = P(rows[:, 0, None], rows[:, 1, None] * np.cos(f), rows[:, 1, None] * np.sin(f))
    for i in range(len(rows) - 1):
        Q = np.stack([ring[i, :-1], ring[i + 1, :-1], ring[i + 1, 1:], ring[i, 1:]], 1)
        n = normals(Q, P((rows[i, 0] + rows[i + 1, 0]) / 2, 0, 0))
        p = part[i] if isinstance(part, (list, tuple)) else part
        stage.faces(Q, p, np.round(lit(n, low, high) * 2) / 2)
    for i, e in ((0, -1), (-1, 1)):
        if rows[i, 1] > 0.02:
            p = part[i] if isinstance(part, (list, tuple)) else part
            stage.faces(ring[i][None, :-1], p, lit(e * P.s[None], low, high))


THICK, CONE = 0.40, 1.75               # the pencil's corner radius and the length of its bare point


def pencil(stage, P, length, spin):
    """A six-sided pencil whose point is at s = 0. spin: degrees it has turned; it looks the same every 60. The scallops are where the cone meets the six flat faces."""
    paint, wood, lead = [stage.new('bs_pencil_teal') for _ in range(6)], stage.new('bs_pencil_cedar'), stage.new('bs_pencil_lead')
    steel, pink = stage.new('bs_pencil_steel'), stage.new('bs_pencil_rubber')
    edge = 8                                                               # slices to a face
    f = np.arange(6 * edge + 1) * 2 * math.pi / (6 * edge)
    off = np.abs((f / (math.pi / 3)) % 1.0 - 0.5) * 2                      # 0 in the middle of a face, 1 at a corner
    flat = THICK * math.cos(math.pi / 6) / np.cos((off * math.pi / 6))
    rim = CONE + 0.85 * (off ** 2 - 0.45)                                  # where the paint begins: nearest the point in the middle of a face, furthest back at a corner
    a = f + math.radians(spin)

    def ring(s, r):
        return P(s, r * np.cos(a), r * np.sin(a))
    end = length - 1.9
    body = np.stack([ring(rim, flat)[:-1], ring(end, flat)[:-1], ring(end, flat)[1:], ring(rim, flat)[1:]], 1)
    mid = a[:-1][edge // 2::edge]
    face = np.cos(mid)[:, None] * P.t + np.sin(mid)[:, None] * P.u
    tone = np.round(lit(face, 3.0, 8.2) * 2) / 2
    stage.faces(body, np.repeat(paint, edge), np.repeat(tone, edge))
    cuts = (0.0, 0.42, None)
    tip = ring(cuts[0], 0.03)
    neck = ring(cuts[1], 0.115)
    top = ring(rim, flat)
    for lo, hi, part, low, high in ((tip, neck, lead, 0.5, 4.5), (neck, top, wood, 3.5, 9.5)):
        Q = np.stack([lo[:-1], hi[:-1], hi[1:], lo[1:]], 1)
        n = np.cos((a[:-1] + a[1:]) / 2)[:, None] * P.t + np.sin((a[:-1] + a[1:]) / 2)[:, None] * P.u - 0.2 * P.s
        stage.faces(Q, part, np.round(lit(n, low, high) * 2) / 2)
    r = THICK * 0.97
    tube(stage, P, ((end, r), (end + 0.25, r), (end + 0.25, r * 1.08), (end + 0.5, r * 1.08), (end + 0.5, r), (end + 0.75, r), (end + 0.75, r * 1.08), (end + 0.95, r * 1.08)), steel, 2.0, 10)
    tube(stage, P, ((end + 0.95, r * 0.95), (length - 0.18, r * 0.95), (length, r * 0.68)), pink, 2.5, 8.6)


def prism(stage, P, plan, floor, roof, part, low, high, top=None):
    """A solid with upright sides: plan: corners (s, t) in order; roof: one height or one per corner."""
    plan = np.array(plan, float)
    roof = np.broadcast_to(np.asarray(roof, float), len(plan))
    a, b = P(plan[:, 0], plan[:, 1], floor), P(plan[:, 0], plan[:, 1], roof)
    Q = np.stack([a, np.roll(a, -1, 0), np.roll(b, -1, 0), b], 1)
    c = P(*plan.mean(0), 0)
    c = np.broadcast_to(c, (len(plan), 3)).copy()
    c[:, 2] = Q.mean(1)[:, 2]
    stage.faces(Q, part, np.round(lit(normals(Q, c), low, high) * 2) / 2)
    stage.faces(b[None], top if top is not None else part, np.round(lit(normals(b[None]), low, high) * 2) / 2)


def sharpener(stage, P, bolt):
    """A plain wedge sharpener: the pencil goes in at s = 0 and points toward s = -2.6. Its top slopes with the cone; the blade lies on it with one screw, and the slot beside the blade is where the shaving comes out."""
    red, dark, blade, screw = stage.new('bs_pencil_red'), stage.new('bs_pencil_lead'), stage.new('bs_pencil_steel'), stage.new('bs_pencil_steel')
    top = stage.new('bs_pencil_red')
    plan = ((0, -0.78), (0, 0.78), (-0.5, 0.74), (-1.3, 0.56), (-2.1, 0.60), (-2.5, 0.64), (-2.5, -0.64), (-2.1, -0.60), (-1.3, -0.56), (-0.5, -0.74))
    high = [1.15 + 0.16 * s for s, _ in plan]
    prism(stage, P, plan, 0.0, high, red, 1.5, 8.0, top)

    def slab(corners, part, step, up):
        q = np.array([[P(s, t, 1.15 + 0.16 * s + up) for s, t in corners]])
        stage.faces(q, part, step, near=0.02)
    slab(((-0.12, -0.50), (-0.12, -0.22), (-2.30, -0.10), (-2.30, -0.36)), dark, 0.5, 0.01)
    slab(((-0.10, -0.24), (-0.10, 0.50), (-2.30, 0.46), (-2.30, -0.12)), blade, 8.5, 0.06)
    slab([(-1.2 + bolt * math.cos(i), 0.14 + bolt * math.sin(i)) for i in np.linspace(0, 2 * math.pi, 10, endpoint=False)], screw, 4.0, 0.12)


def strip(stage, at, turns, first=0.0, small=0.34, big=0.62, wide=0.66, scallops=6, born=1.0, size=1.0):
    """A shaving: a thin band of cedar wound about a bent line like a ringlet, each turn a slice of a cone, with the pencil's painted, scalloped rim along its wide edge. at(v): the line's points and three axes (two across, one along) at v turns."""
    wood, back, rim, dark = [stage.new(r) for r in ('bs_pencil_cedar', 'bs_pencil_cedar', 'bs_pencil_teal', 'bs_pencil_teal')]
    small, big, wide = small * size, big * size, wide * size
    n = max(2, int(round(turns * 36)))
    v = np.linspace(0, turns, n + 1)
    a = 2 * math.pi * (v + first)
    o, e1, e2, e3 = at(v)
    wave = np.abs(((v + first) * scallops) % 1.0 - 0.5) * 2
    fade = np.minimum(1.0, np.minimum(0.35 + 2.0 * v, 0.75 + 1.5 * (turns - v)))[:, None]
    d = (np.cos(a)[:, None] * e1 + np.sin(a)[:, None] * e2) * (born + (1 - born) * np.minimum(1, v / 1.2))[:, None]

    def line(k):
        k = np.broadcast_to(k, n + 1)[:, None]
        return o + (small + (big - small) * k) * d + wide * (k - 0.5) * fade * e3
    cut, out = line(0.72 - 0.10 * wave), line(0.88 + 0.22 * wave)
    for p, q, front, behind, low, high in ((line(0), line(0.4), wood, back, 4.0, 9.6), (line(0.4), cut, wood, back, 3.4, 9.0), (cut, out, rim, dark, 2.0, 7.5)):
        Q = np.stack([p[:-1], q[:-1], q[1:], p[1:]], 1)
        m = normals(Q, (o[:-1] + o[1:]) / 2)
        away = (m * (stage.cam.eye - Q.mean(1))).sum(1) < 0               # its inner side faces us
        tone = np.where(away, lit(-m, low, high) * 0.85 - 0.5 + 5.0 * (1 - size), lit(m, low, high))
        stage.faces(Q, np.where(away, behind, front), np.round(tone * 2) / 2)


def crayon(stage, P, ramp, length=7.0):
    """A wax crayon with its point at s = 0: a blunt cone, a paper sleeve of the same colour with a plain darker band near each end."""
    wax, paper, band = stage.new(ramp), stage.new(ramp), stage.new(ramp)
    r = 0.40
    tube(stage, P, ((0, 0.13), (0.75, 0.33), (0.95, 0.36), (1.25, 0.36)), wax, 2.5, 8.5, 14)
    tube(stage, P, ((1.25, r), (1.6, r)), paper, 3.6, 9.2, 14)
    tube(stage, P, ((1.6, r), (1.9, r)), band, 0.5, 5.0, 14)
    tube(stage, P, ((1.9, r), (length - 1.1, r)), paper, 3.6, 9.2, 14)
    tube(stage, P, ((length - 1.1, r), (length - 0.8, r)), band, 0.5, 5.0, 14)
    tube(stage, P, ((length - 0.8, r), (length, r)), paper, 3.6, 9.2, 14)


def ruler(stage, P, length=30.0):
    """A wooden ruler 3 cm wide. Ticks lie along its t = +1.5 edge."""
    part, side = stage.new('bs_pencil_ruler'), stage.new('bs_pencil_ruler')
    prism(stage, P, ((0, -1.5), (length, -1.5), (length, 1.5), (0, 1.5)), 0, 0.28, side, 1.5, 6.2, part)
    return part


def notebook(stage, P, left, right, back, tall=16.0, thick=0.5):
    """A closed spiral notebook seen from its bound edge: s runs along the wire, t away from us. Its cover is plain; the wire itself is laid by hand, in wire(). back: the step of the back cover's edge."""
    cover, pages = stage.new('bs_pencil_cover'), stage.new('bs_pencil_page')
    prism(stage, P, ((left, 0), (right, 0), (right, tall), (left, tall)), 0.0, 0.10, cover, back, back)
    prism(stage, P, ((left + 0.08, 0.04), (right - 0.08, 0.04), (right - 0.08, tall), (left + 0.08, tall)), 0.10, thick - 0.08, pages, 7.5, 8.0)
    prism(stage, P, ((left, 0), (right, 0), (right, tall), (left, tall)), thick - 0.08, thick, cover, 4.0, 5.9)
    return cover


def wire(im, best, cover, row, first):
    """The notebook's wire: one loop every fourth column, bright over the edge with a dark hole behind, wherever the cover shows there."""
    for j in (-1, 0):                                                      # no lone scrap of cover between the pages and a thing in front
        for x in range(1, N):
            if best[row + j, x] == cover and best[row + j, x - 1] == cover + 1:
                im[row + j, x] = im[row + j, x - 1]
    for x in range(first, N, 4):
        if all(best[row - 2, min(N - 1, x + i)] <= cover + 1 for i in (-1, 1)) and best[row - 3, x] == cover and best[row - 1, x] == cover + 1 and best[row + 1, x] <= cover:
            for j, ramp, step in ((-3, 'bs_pencil_cover', 0.5), (-2, 'bs_pencil_steel', 9.5), (-1, 'bs_pencil_steel', 10), (0, 'bs_pencil_steel', 7), (1, 'bs_pencil_steel', 3.5)):
                im[row + j, x] = colours(ramp, np.array(float(step)))


def box(stage, P, wide, deep=4.6, ramp='bs_pencil_yellow'):
    """A small plain card box lying down, open toward -s."""
    card, inside = stage.new(ramp), stage.new(ramp)
    w, h = wide / 2, 1.02
    for q, part, up in (([(0, -w, h), (deep, -w, h), (deep, w, h), (0, w, h)], card, None), ([(0, -w, 0), (deep, -w, 0), (deep, -w, h), (0, -w, h)], card, None), ([(0, w, 0), (deep, w, 0), (deep, w, h), (0, w, h)], card, None),
                        ([(deep, -w, 0), (deep, w, 0), (deep, w, h), (deep, -w, h)], card, None), ([(0, -w, 0.02), (deep, -w, 0.02), (deep, w, 0.02), (0, w, 0.02)], inside, None)):
        Q = P(*np.array(q, float).T)[None]
        stage.faces(Q, part, np.round(lit(normals(Q, P(deep / 2, 0, h / 2)), 2.0, 7.2) * 2) / 2)
    band = stage.new(ramp)
    stage.faces(P(*np.array([(0.9, -w, h), (2.1, -w, h), (2.1, w, h), (0.9, w, h)]).T)[None], band, 9.0, near=0.04)


def between(cam, a, b, z=0.0, lift=0.0):
    """A Place whose s runs over the desk from panel place a toward panel place b."""
    (x0, y0), (x1, y1) = cam.desk(*a), cam.desk(*b)
    return Place(x0, y0, math.degrees(math.atan2(y1 - y0, x1 - x0)), z, lift)


PLAN = {
    True: dict(cam=dict(height=7.2, down=48, focal=70), pencil=((26, 38), (61, 4)), length=10.4, desk=3.7, roll=8.0, screw=0.21, slide=2.55, mouth=0.75, book=(22, 12.5, 0, 14), wire=(11, 25), ruler=((45, 74), (77, 30)), box=((12, 22), (-10, 15)), out=2.0,
               crayon=((47, 36), (68, 27)), curl=((31, 57), (40, 55)), turns=4.6, bits=((49, 58, 20, 1.4),)),
    False: dict(cam=dict(height=7.8, down=52, focal=62, centre=36), pencil=((26, 49), (60, 33)), length=6.8, desk=4.0, roll=6.0, screw=0.27, slide=2.25, mouth=0.45, book=(-2, 29, 0, 16), wire=(28, 1), ruler=((41, 74), (77, 46)), box=((11, 35), (-10, 32)), out=1.4,
                crayon=((50, 49), (70, 43)), curl=((31, 58), (40, 61)), turns=4.4, bits=()),
}
SPIN = 42                              # degrees the pencil is turned in frame 0
STEP = 15                              # degrees it turns in a pose
_STILL = {}


def still(art):
    """What never moves: the desk, the notebook, the ruler, the box and its crayons, the loose shavings."""
    P = PLAN[art]
    cam = Camera(**P['cam'])
    st = Stage(cam)
    desk = st.new('bs_pencil_desk')
    g = cam.rays[..., 2] < -1e-6
    st.deep[g] = (-cam.eye[2] / cam.rays[..., 2])[g]
    st.part[:] = desk
    st.step[:] = P['desk']
    tags = dict(desk=desk)
    c, r, a, b = P['book']
    x, y = cam.desk(c, r)
    tags['book_at'] = Place(x, y, a)
    tags['page'] = notebook(st, tags['book_at'], 0.0, b, 4.0 if art else 1.5)
    tags['wire'] = P['wire']
    tags['ruler_at'] = between(cam, *P['ruler'])
    tags['ruler'] = ruler(st, tags['ruler_at'])
    b = between(cam, *P['box'])
    box(st, b, 3.5, ramp='bs_pencil_blue')
    for i, (r, out) in enumerate((('bs_pencil_red', 0.2), ('bs_pencil_yellow', 0.0), ('bs_pencil_green', 0.35), ('bs_pencil_violet', 0.1))):
        c = Place(*(b(-out - P['out'], (i - 1.5) * 0.84, 0)[:2]), math.degrees(math.atan2(b.s[1], b.s[0])), 0.46)
        crayon(st, c, r, 5.5)
    for col, row, turn, turns in P['bits']:
        w = Place(*cam.desk(col, row), turn, 0.50 + 0.28)
        strip(st, lambda v, w=w: (w(v * 0.8, 0, 0), *(np.broadcast_to(e, (len(v), 3)) for e in (w.t, w.u, w.s))), turns, 0.1, 0.32, 0.56, 0.60)
    return cam, st, tags


def daylight(P, p, face):
    """Steps the window adds on the desk: a broad slanting patch of sun with the soft shade of leaves swaying once a loop."""
    x, y = P[..., 0], P[..., 1]
    k = x * 0.94 + y * 0.34
    patch = ease((k + 1.4) / 0.5) * (1 - ease((k - 4.6) / 0.5)) + ease((k + 6.2) / 0.5) * (1 - ease((k + 2.4) / 0.5))
    sway = 0.45 * math.sin(2 * math.pi * p / BEATS)
    leaf = vn(x + 0.5 * y + sway, y * 0.9 - 0.4 * sway, 1.7, 12)
    return 1.9 * patch * (1 - 0.75 * ease((leaf - 0.50) / 0.16))


def reduce(st, tags, p, art):
    """Samples to panel pixels: each takes the one part that covers most of it, at that part's mean step in halves."""
    P = st.places()
    step = st.step.copy()
    desk = st.part == tags['desk']
    grain = vn(P[..., 0] * 0.22 + 0.3 * vn(P[..., 0], P[..., 1], 3.0, 4), P[..., 1] * 1.5, 1.0, 3)
    step += desk * (0.7 * (grain > 0.70) - 0.7 * (grain < 0.26) + daylight(P, p, not art))
    R = tags['ruler_at']
    d = P - R.o
    s, t = d @ R.s, d @ R.t
    long = np.mod(np.floor(s / 0.5 + 0.25), 2) == 0
    tick = (np.mod(s / 0.5 + 0.25, 1.0) < 0.42) & (t > np.where(long, 0.55, 0.95))
    step = np.where((st.part == tags['ruler']) & tick, 1.0, step)
    step -= 3.0 * st.shade(P) * np.clip((step - 2.2) / 3, 0, 1)
    part = st.part.reshape(N, S, N, S).swapaxes(1, 2).reshape(N, N, S * S)
    step = step.reshape(N, S, N, S).swapaxes(1, 2).reshape(N, N, S * S)
    k = len(st.ramps)
    count = np.zeros((N, N, k), int)
    i, j = np.mgrid[0:N, 0:N]
    for q in range(S * S):
        count[i, j, part[..., q]] += 1
    best = count.argmax(-1)
    on = part == best[..., None]
    mean = np.round(((step * on).sum(-1) / on.sum(-1)) * 2) / 2
    im = np.zeros((N, N, 3))
    for name in sorted({r for r in st.ramps if r}):
        here = np.isin(best, [q for q in range(1, k) if st.ramps[q] == name])
        im[here] = colours(name, mean)[here]
    wire(im, best, tags['page'], *tags['wire'])
    return im


def curl(cam, Q, points, turns, move=(0.0, 0.0), drop=0.0):
    """The bent line a ribbon winds about, as a function of the turn: out of the sharpener Q's slot, over its side, then through (column, row) places on the desk. move: centimetres it has gone over the desk; drop: 0..1, how far it has sunk to the desk."""
    pts = np.array([Q(-0.65, -0.30, 1.35), Q(-0.60, -0.80, 1.50), Q(-0.45, -1.35, 1.05)] + [np.append(cam.desk(c, r), 0.66) for c, r in points])
    pts[:, :2] += move
    pts[:, 2] += (0.66 - pts[:, 2]) * drop
    k = np.linspace(0, turns, len(pts))

    def line(v):
        return np.stack([np.interp(v, k, pts[:, i]) for i in range(3)], 1)

    def at(v):
        o = (line(v - 0.35) + line(v) * 2 + line(v + 0.35)) / 4
        e3 = line(v + 0.4) - line(v - 0.4)
        e3 = e3 / np.linalg.norm(e3, axis=1)[:, None]
        e1 = np.cross(np.array([0, 0, 1.0]), e3)
        e1 = e1 / np.linalg.norm(e1, axis=1)[:, None]
        return o, e1, np.cross(e3, e1), e3
    return at


# the story, in poses of the shared beat
IN, TURN, OUT = (2, 7), (11, 27), (27, 31)                                  # the pencil goes in, turns, comes out sharp
LOOSE = 7                                                                  # the finished ribbon lets go and rolls off the near edge
GROWTH = (0.48, 1.25, 1.45, 1.6, 2.25, 2.35, 2.45, 2.6, 3.24, 3.36, 3.5, 3.7, 4.2, 4.3, 4.4)   # turns of the new ribbon, pose by pose from 12; lengths whose loose end would stand edge on are left out
ROCK = {8: 0.10, 9: 0.20, 10: 0.14, 11: 0.0, 12: -0.10, 13: -0.06, 14: 0.04, 15: 0.04}


def scene(art, p):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    cam, base, tags = _STILL[art]
    st = Stage(cam, base)
    A = between(cam, *P['pencil'])
    turn = math.degrees(math.atan2(A.s[1], A.s[0]))
    inside = float(ease((p - IN[0]) / (IN[1] - IN[0])) - ease((p - OUT[0]) / (OUT[1] - OUT[0])))
    body = Place(A.o[0], A.o[1], turn, 0.62, -0.02)
    tip = body(-P['slide'] * inside, 0, 0)
    pencil(st, Place(tip[0], tip[1], turn, tip[2], -0.02), P['length'], SPIN + STEP * float(np.clip(p, *TURN) - TURN[0]))
    m = body(-P['mouth'], 0, 0)
    Q = Place(m[0], m[1], turn)
    sharpener(st, Q, P['screw'])
    C = between(cam, *P['crayon'])
    c = C(0, ROCK.get(p, 0.0), 0)
    crayon(st, Place(c[0], c[1], math.degrees(math.atan2(C.s[1], C.s[0])), 0.40), 'bs_pencil_blue')
    full = P['turns']
    line = P['curl']
    if p < LOOSE or p >= OUT[0]:
        strip(st, curl(cam, Q, line, full), full, 0.1, born=0.45)
    else:
        age = p - LOOSE
        if age < 9:
            far = 0.12 * age + 0.045 * age * age
            strip(st, curl(cam, Q, line, full, (0.35 * far, -far), float(ease((age + 1) / 4))), full, 0.1 + far / P['roll'], born=0.45)
        if p >= 12:                                                        # a young curl is small and tight; it opens as it grows
            now = min(GROWTH[p - 12], full)
            strip(st, curl(cam, Q, line, full), now, 0.1, born=0.45, size=0.55 + 0.45 * float(ease(now / 1.6)))
    return reduce(st, tags, p, art)


_CACHE = {}


def film(art):
    """All the frames of one version, each pose painted once."""
    if art not in _CACHE:
        poses = [np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = [poses[beat(k)] for k in range(FRAMES)]
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pencil and shavings')


if __name__ == '__main__':
    skies = {'cover': [(0, hexc(film(False)[0][14, 32])), (63, hexc(film(False)[0][14, 32]))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
