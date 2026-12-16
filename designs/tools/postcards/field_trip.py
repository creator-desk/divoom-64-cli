"""Field Trip: a class gazes up at a dinosaur skeleton in a grand museum hall, light from a high skylight. Back to School, 2027-09-02.

The picture: a hall of our own design, pale sandstone piers and three round arches standing level on one base course, their deep
teal openings behind the bones, a level cornice and a long skylight in the vault. Soft shafts of afternoon light fall from the
skylight over a mounted long-necked plant eater, Giraffatitan, seen from its left side: its long tail drooping to the left, a
ridge of spines along the back, separate curved ribs with dark between them, four pillar legs on a low stone plinth, and a long
neck rising almost straight up to a small head in profile. One thin steel rod holds the tail. On the floor in front, a class
seen from behind looks up: a teacher in a denim jacket, a child in a wheelchair, four more children in unlike colours.

The animal: the Berlin mount of Giraffatitan brancai (Museum fur Naturkunde) is 13.27 m high and about 22 m long along its
spine (22.46 m in its first description); its forelegs are longer than its hind legs, so the back slopes down from the shoulders, and the neck
stands at about 65 to 70 degrees. The bones here are laid out in metres from a published side view (a published skeletal drawing of
2022, scaled as the same skeleton), then printed at 3.3 px to the metre in both versions: 13.3 m stands 44 rows high, and the
22 m along the spine span 48 columns from tail tip to snout, the neck being raised.

Scale, one camera: the eye stands 2.4 m above the floor at the head of the steps, its horizon on row 44 of the art, 45 px focal
length. The class stands 6 m away (7.5 px a metre): the children of about 1.2 to 1.35 m are 9 and 10 px, the teacher of 1.7 m
13 px, the child in the wheelchair 11 px with the chair. The skeleton's middle is 13.6 m away (3.3 px a metre) and the back wall 20 m (2.25).

The story, one a loop on a shared beat of three frames: dust drifts down the shafts; a cloud passes over the skylight, and the
light on the bones dims a little and comes back, sliding from the tail to the head; the girl in red points up and lowers her
arm; the boy in yellow with a blue backpack hops twice; the girl beside the teacher tugs her sleeve, and the teacher bends to her and straightens.
The bones stay still. Frame 0 shows the light at its best on them.

The face: the same hall lower down. The vault above the bones, a plain deep teal in shade, is the ground for the light clock
and date; the neck rises to the right of the date and the head turns away from it.

Helpers: Tones, colours, whole, vn (from school_bus.py); Skeleton (bones in metres, printed at any scale), hall, shafts, motes,
CLASS (children of 9 and 10 px from behind, a wheelchair, a teacher of 13 px).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'field-trip'
FRAMES, SPEED = 48, 200
META = {"title": "Field Trip", "category": "everyday",
        "description": "A class on a field trip gazes up at a huge long-necked dinosaur skeleton in a grand museum hall, "
                       "soft light falling from a high skylight. #backtoschool #dinosaur #pixelart"}
# cream and pale gold on the teal shade of the vault
TEXT = ('#FFF6E4', '#F6D48E')

pk.register_ramps({
    # warm sandstone: teal-brown shade (0-3), sand (4-6), sunlit (7-10)
    'bs_trip_stone': pk.make_ramp(['#1C3440', '#3E4E52', '#76664E', '#AC8A62', '#D6B07E', '#F6DCAA']),
    # the deep blue-green shade of the arches and the vault
    'bs_trip_shade': pk.make_ramp(['#071820', '#0C2A34', '#123E48', '#1E5658', '#3A7470', '#7CA496']),
    # the bones: the palest and warmest thing in the hall
    'bs_trip_bone': pk.make_ramp(['#3E3038', '#74584C', '#AE8E6E', '#DEC49C', '#F8E6C2', '#FFFAEA']),
    # the polished floor
    'bs_trip_floor': pk.make_ramp(['#142630', '#2C3C40', '#5A5A50', '#8C7C64', '#B8A07A', '#E2CA9C']),
    # the skylight's glass
    'bs_trip_glass': pk.make_ramp(['#3C5A66', '#6E8E96', '#A6C0BE', '#D4E4D8', '#F2F4E6', '#FFFFF6']),
    'bs_trip_steel': pk.make_ramp(['#10161E', '#222A34', '#3E4650', '#646C76', '#949AA0', '#CACED0']),
    # the series' children (as in school_bus.py) and a mustard cardigan
    'bs_kid_skin': pk.make_ramp(['#2A1020', '#5C2E2C', '#8E4E34', '#BC7846', '#E2A678', '#FFDABA']),
    'bs_kid_hair': pk.make_ramp(['#160E26', '#2E1A30', '#5C2E30', '#A2522E', '#DC9448', '#F8DC9C']),
    'bs_kid_red': pk.make_ramp(['#4A1038', '#8C1C42', '#CE2C42', '#F45850', '#FF9484', '#FFD2C4']),
    'bs_kid_blue': pk.make_ramp(['#141C58', '#1C3A96', '#2462CC', '#3E92EC', '#86C2FA', '#D4EEFF']),
    'bs_kid_violet': pk.make_ramp(['#281650', '#4A2C86', '#7448B8', '#A074DC', '#CCA8F2', '#F0E2FF']),
    'bs_kid_green': pk.make_ramp(['#0E2E38', '#145440', '#268046', '#56AE4E', '#A2D66E', '#E6F6B4']),
    'bs_kid_denim': pk.make_ramp(['#161A42', '#28346A', '#3E5490', '#5C7CB4', '#8CA8D0', '#C6D6EA']),
    'bs_trip_mustard': pk.make_ramp(['#3A2018', '#7A4A18', '#B8801C', '#E4B030', '#F8D664', '#FFF0B0']),
})
STONE, SHADE, BONE, FLOOR, GLASS, STEEL = ('bs_trip_' + w for w in ('stone', 'shade', 'bone', 'floor', 'glass', 'steel'))
SKIN, HAIR, RED, BLUE, VIOLET, GREEN, DENIM = ('bs_kid_' + w for w in ('skin', 'hair', 'red', 'blue', 'violet', 'green', 'denim'))
MUSTARD = 'bs_trip_mustard'
FINE = (SHADE, STONE)                  # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel, so that light is laid along each material's own ramp. -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by):
        on = on & (self.step >= 0)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        y0 = foot - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version, in panel rows and columns

PLAN = {
    True: dict(scale=3.3, hip=25, foot=50, plinth=(6, 57), floor=54, wallfoot=49, cornice=13, spring=27, arches=((2, 14), (21, 42), (49, 61)),
               sky=(0, 4), people=0),
    False: dict(scale=3.3, hip=33, foot=55, plinth=(8, 60), floor=58, wallfoot=54, cornice=27, spring=41, arches=((-4, 6), (20, 43), (57, 67)),
                sky=(0, 2), people=0),
}


# ---- the hall

def hall(T, P, art):
    """Vault, skylight, cornice, three round arches on sandstone piers, base course, floor."""
    sk0, sk1 = P['sky']
    c = P['cornice']
    # the vault in teal shade, a little lighter toward the skylight
    T.put(YY < c, SHADE, whole(np.clip(2.9 - 0.05 * np.abs(XX - 31.5) + (0.6 if art else 0.2) * (YY < 6) - 0.03 * YY, 1.4, 3.2), 4))
    if art:
        # coffers: two level rows of sunk panels either side of the skylight, symmetrical
        for x0 in (2, 8, 49, 55):
            T.box(x0, 1, x0 + 3, 3, SHADE, 1.4)
            T.box(x0, 5, x0 + 3, 6, SHADE, 1.6)
    # the skylight: a long lantern of glass with upright bars only
    a, b = (15, 48) if art else (20, 43)
    T.box(a - 1, sk0, b + 1, sk1 + 1, STONE, 3.0)
    T.box(a, sk0, b, sk1, GLASS, 8.4)
    T.put((XX >= a) & (XX <= b) & (YY <= sk1) & (YY >= sk0) & (YY == sk1), GLASS, 6.6)
    for x in range(a + 3, b - 1, 5):
        T.box(x, sk0, x, sk1, STONE, 4.4)
    # the wall below the cornice: sandstone, its arches dark teal
    T.put((YY > c) & (YY <= P['wallfoot']), STONE, whole(5.0 - 0.6 * vn(XX, YY, 3.0, 4) - 0.02 * (YY - c), 4))
    # the cornice: a lit edge, a moulding and a shadow, level across the whole hall
    T.box(0, c - 1, 63, c - 1, STONE, 7.4)
    T.box(0, c, 63, c, STONE, 5.6)
    T.box(0, c + 1, 63, c + 1, STONE, 2.2)
    sp = P['spring']
    for (x0, x1) in P['arches']:
        cx, r = (x0 + x1) / 2.0, (x1 - x0 + 1) / 2.0
        inside = (XX >= x0) & (XX <= x1) & (YY <= P['wallfoot']) & ((YY >= sp) | (np.hypot(XX - cx, (YY - sp) * 1.0) <= r - 0.3))
        ring = (np.hypot(XX - cx, YY - sp) <= r + 1.3) & (YY < sp) & ~inside
        T.put(ring, STONE, 6.4)
        depth = np.clip((YY - (sp - r)) / (P['wallfoot'] - sp + r), 0, 1)
        T.put(inside, SHADE, whole(1.0 + 1.6 * depth - 0.3 * (np.abs(XX - cx) / r), 4))
        T.put(ring & (np.hypot(XX - cx, YY - sp) > r + 0.4) & (YY >= sp - r * 0.8), STONE, 7.2)
        # the impost: a short level ledge at the springing on each side
        T.box(x0 - 2, sp, x0 - 1, sp, STONE, 7.6)
        T.box(x1 + 1, sp, x1 + 2, sp, STONE, 7.6)
    # pilasters: a lit edge down each pier's left side
    for (x0, x1) in P['arches']:
        T.put((XX == x1 + 2) & (YY > sp) & (YY < P['wallfoot'] - 2), STONE, 6.8)
    # the base course and the floor
    w = P['wallfoot']
    T.box(0, w - 2, 63, w, STONE, 3.6)
    T.box(0, w - 2, 63, w - 2, STONE, 4.6)
    T.put(YY > w, FLOOR, whole(4.3 + 0.12 * (YY - w) - 0.5 * vn(XX, YY * 3, 6.0, 8), 2))
    T.put((YY > w) & (np.floor(XX - 0.9 * (YY - w) - 31.5) % 13 == 0), FLOOR, 2.4)
    # the plinth: its top lit, its front in shade
    p0, p1 = P['plinth']
    f = P['foot']
    T.box(p0, f, p1, f, STONE, 7.2)
    T.box(p0, f + 1, p1, f + 1, STONE, 6.0)
    T.box(p0, f + 2, p1, P['floor'] - 1, STONE, 5.2)
    T.box(p0, f + 2, p1, f + 2, STONE, 4.4)
    T.box(p0, P['floor'], p1, P['floor'], FLOOR, 3.4)


# ---- the skeleton, in metres from the hip joint (x forward toward the head, y up from the plinth)

TAIL = [(-0.5, 3.95), (-1.6, 3.7), (-2.8, 3.2), (-4.0, 2.65), (-5.3, 2.15), (-6.6, 1.75), (-7.4, 1.55)]
BACK = [(-0.5, 3.95), (0.4, 4.2), (1.4, 4.6), (2.4, 5.0), (3.2, 5.3)]
NECK = [(3.2, 5.3), (3.7, 6.6), (4.1, 8.2), (4.5, 9.8), (4.9, 11.2), (5.4, 12.3), (5.9, 12.9)]
RIBS = (0.45, 1.05, 1.65, 2.25)    # where each rib leaves the spine, from the back
SKULL = ['.KK..',                       # the head, 1 m long: the arch over the nose, one eye socket, the jaw
         'KkKKK.',
         'KoKkkK',
         '.kkkk.']


class Skeleton:
    def __init__(self, P):
        self.s, self.hx, self.fy = P['scale'], P['hip'], P['foot']

    def at(self, x, y):
        return self.hx + x * self.s, self.fy - y * self.s

    def path(self, pts, per=3.0):
        """Panel places along a line of points in metres, about `per` samples a pixel."""
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            a, b = self.at(x0, y0), self.at(x1, y1)
            n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * per) + 1
            for j in range(n):
                t = j / n
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        out.append(self.at(*pts[-1]))
        return out


def bone_line(B, pts, w, lit=8.4, shade=6.4, step=None):
    """A bone along panel points: width w px, its upper-left edge lit."""
    for x, y in pts:
        for i in range(int(round(w))):
            B.dot(x, y + i, BONE, step if step is not None else (lit + 0.8 if i == 0 else shade if i == int(round(w)) - 1 and w > 1.5 else lit))


def leg(B, S, pts, w, far=False):
    """A leg from the hip or shoulder to the foot, as straight pillar bones with a knob at the joint, the foot spread on the plinth."""
    tone = 4.2 if far else 8.2
    for n, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        ww = w if n == 0 else max(1, w - 1)
        for x, y in S.path([(x0, y0), (x1, y1)]):
            if far and y < S.fy - 2.3 * S.s:
                continue
            for i in range(ww):
                B.dot(x + i, y, BONE, tone + (0.9 if i == 0 and not far else -1.4 if i == ww - 1 and ww > 1 else 0))
    if not far:
        jx, jy = S.at(*pts[1])
        B.dot(jx - 1, jy, BONE, tone - 0.4)
    fx, fy = S.at(*pts[-1])
    for i in (-1, 0, 1, 2, 3):
        B.dot(fx + i, fy - 1, BONE, tone - (1.8 if i in (-1, 3) else 0.4))


def skeleton(P):
    """The mounted skeleton as Tones of its own (bones and one steel rod), and a mask of where its bones are."""
    S = Skeleton(P)
    B = Tones()
    # far legs first, darker
    leg(B, S, [(-0.5, 3.6), (-0.1, 1.9), (-0.4, 0.3), (-0.4, 0.0)], 2, far=True)
    leg(B, S, [(2.4, 3.7), (2.2, 1.9), (2.3, 0.3), (2.3, 0.0)], 2, far=True)
    # the steel rod under the tail
    rx, ry = S.at(-3.9, 2.55)
    for y in range(int(round(ry)) + 1, S.fy + 1):
        B.dot(rx, y, STEEL, 3.2)
    # the tail: two pixels near its root, one toward the tip, chevrons hanging under it every second column
    pts = S.path(TAIL)
    for j, (x, y) in enumerate(pts):
        f = j / len(pts)
        bone_line(B, [(x, y)], 3 if f < 0.2 else 2 if f < 0.55 else 1)
    for x, y in pts[:: int(2 * 3)][1:-2]:
        B.dot(x, y + 2, BONE, 5.6)
    # the back: the spine and a ridge of separate spines on top
    back = S.path(BACK)
    bone_line(B, back, 3, lit=8.0, shade=6.0)
    done = set()
    for x, y in back:
        c = int(round(x))
        if c % 2 == 0 and c not in done:
            done.add(c)
            B.dot(c, y - 1, BONE, 9.2)
    # the hips: the broad plate of the ilium over the joint, lit on top
    hx, hy = S.at(0.0, 3.95)
    for dx, dy, t in ((-2, 0, 7.6), (-1, -1, 9.2), (0, -1, 9.2), (1, -1, 9.0), (2, 0, 8.0), (-1, 0, 8.4), (0, 0, 8.4), (1, 0, 8.4),
                      (-1, 1, 6.4), (0, 1, 7.0), (1, 1, 6.4), (2, 1, 5.6), (-2, -1, 8.6), (2, -1, 8.6), (3, 0, 7.0), (-3, 0, 6.6),
                      (0, -2, 9.4), (-1, -2, 9.0), (1, -2, 9.0)):
        B.dot(hx + dx, hy + dy, BONE, t)
    # ribs: separate curves bowing forward, the longest in the middle, dark between them
    for r in RIBS:
        top = np.interp(r, [p[0] for p in BACK], [p[1] for p in BACK])
        low = 2.15 + 0.6 * ((r - 1.6) / 1.4) ** 2
        x0, y0 = S.at(r, top)
        x1, y1 = S.at(r, low)
        n = int(round(y1 - y0))
        for j in range(2, n + 1):
            t = j / n
            x = x0 + 0.9 * math.sin(math.pi * t) - 0.7 * t + 0.5
            B.dot(x, y0 + j, BONE, 8.4 if j < n * 0.7 else 7.4)
    # the near legs: hind, then fore, which is longer
    leg(B, S, [(0.1, 3.6), (0.5, 1.9), (0.2, 0.3), (0.2, 0.0)], 3)
    leg(B, S, [(3.3, 3.8), (3.1, 1.9), (3.3, 0.3), (3.3, 0.0)], 3)
    # the shoulder blade, over the front ribs
    bone_line(B, S.path([(2.9, 5.3), (3.5, 3.8)]), 2, lit=8.8, shade=7.0)
    # the neck: long vertebrae with a darker joint every third pixel, a thin line of neck ribs in front
    neck = S.path(NECK)
    for j, (x, y) in enumerate(neck):
        B.dot(x, y, BONE, 9.0)
        B.dot(x + 1, y, BONE, 7.4 if int(y) % 3 else 5.0)
    for x, y in neck[6:-6:2]:
        B.dot(x + 2, y + 1, BONE, 5.2)
    # the head, in profile, at the neck's top
    x, y = S.at(*NECK[-1])
    B.sprite(SKULL, int(round(x)) - 1, int(round(y)) + 1, dict(K=(BONE, 9.0), k=(BONE, 7.0), o=(BONE, 1.4)))
    return B, S


# ---- light from the skylight: shafts slanting down to the right, and a cloud passing

SHAFTS = ((10.0, 5.5, 1.0), (21.0, 3.5, 0.8), (28.5, 2.5, 0.55))     # where each crosses row 0, its half width, its strength
SLANT = 0.42                            # columns a row


def shafts(P, art):
    """How strongly the shafts light each pixel, 0..1 (a soft edge, fading toward the floor)."""
    a = np.zeros((N, N))
    for x0, hw, s in SHAFTS:
        d = np.abs(XX - (x0 + SLANT * YY))
        a = np.maximum(a, s * np.clip((hw + 1.2 - d) / 2.4, 0, 1))
    a *= np.clip(1.15 - YY / 80.0, 0, 1)
    if not art:
        a *= np.clip((YY - 28) / 5.0, 0, 1)      # on the face the shafts fade in below the date
    return a


def cloud(k, x):
    """How much of the light a passing cloud takes, 0..1, at frame k and column x: once a loop, from the tail to the head."""
    b = k // 3 + (1 if k % 3 == 2 else 0)
    u = (b - 4.0 - x / 16.0) / 7.0
    return 0.0 if not 0 < u < 1 else math.sin(math.pi * u) ** 2


# ---- the class, seen from behind. The light is high on the left: a capital is the lit tone of its small letter

KID_LEGS = ['.jj.', '.j.j', '.o.o']
CLASS = {
    # the girl in red who points, black hair in a ponytail
    'point': {0: ['.hh....s', 'hHhh..c.', 'shhh.c..', 'RRrrc...', 'RRrr....', 'RRrr....'] + KID_LEGS,
              1: ['.hh.....', 'hHhh....', 'shhh..cs', 'RRrrcc..', 'RRrr....', 'RRrr....'] + KID_LEGS,
              2: ['.hh.....', 'hHhh....', 'shhh....', 'RRrrr...', 'RRrrs...', 'RRrr....'] + KID_LEGS},
    # the boy in yellow who hops, short brown curls, a blue backpack
    'hop': {0: ['..hh.', '.hHhh', '.shhs', 'MPPpm', 'MPPpm', 'MPppm', '.jj..', '.j.j.', '.o.o.'],
            1: ['..hh.', '.hHhh', '.shhs', 'MPPpm', 'MPPpm', 'MPppm', '.jj..', '.jjj.', '.o.o.']},
    # the girl beside the teacher in green, two puffs of dark hair; she tugs the sleeve
    'tug': {0: ['..hh.', '.hHhh', 'hhhh.', '.GGgg', '.GGgg', '.GGgg', '..jj.', '..j.j', '..o.o'],
            1: ['..hh.', '.hHhh', 'hhhh.', '.GGgg', 'sGGgg', '.GGgg', '..jj.', '..j.j', '..o.o']},
    # a boy in violet, fair hair, cap of hair cut short
    'violet': {0: ['.hh.', 'hHhh', '.hh.', 'VVvv', 'VVvv', 'VVvv', 'Vvvv'] + KID_LEGS},
    # a child in a wheelchair, side on, facing the bones, blue jumper
    'chair': {0: ['..hh...', '.hhHs..', '..hs...', 'k.BBb..', 'k.BBb..', 'kBBBjjj', '.www..j', 'w...w.o', 'w.X.w..', 'w...w..', '.www...']},
}
TEACHER = {0: ['..hh...', '.hHhh..', '.hhhs..', '..hs...', '.MMmm..', 'MMMmmm.', 'MMMmms.', '.MMmm..', '.Mmmm..', '.jjjj..', '.jj.j..', '.jj.j..', '.oo.oo.'],
           1: ['.......', '...hh..', '..hHhh.', '..hhhs.', '.MMMmms', 'MMMmm..', 'MMMmm..', '.MMmm..', '.Mmmm..', '.jjjj..', '.jj.j..', '.jj.j..', '.oo.oo.']}
INKS = {
    'point': dict(h=(HAIR, 0.6), H=(HAIR, 2.6), s=(SKIN, 3.4), c=(RED, 4.4), R=(RED, 6.4), r=(RED, 4.6), j=(DENIM, 3.0), o=(HAIR, 0.4)),
    'hop': dict(h=(HAIR, 2.4), H=(HAIR, 4.4), s=(SKIN, 7.4), M=(MUSTARD, 8.0), m=(MUSTARD, 6.0), P=(BLUE, 5.8), p=(BLUE, 4.0), j=(DENIM, 4.6), o=(RED, 3.2)),
    'tug': dict(h=(HAIR, 0.4), H=(HAIR, 2.0), s=(SKIN, 3.4), G=(GREEN, 6.4), g=(GREEN, 4.6), j=(DENIM, 2.4), o=(HAIR, 0.4)),
    'violet': dict(h=(HAIR, 7.2), H=(HAIR, 8.6), V=(VIOLET, 6.6), v=(VIOLET, 4.8), j=(DENIM, 2.2), o=(HAIR, 0.6)),
    'chair': dict(h=(HAIR, 1.2), H=(HAIR, 3.0), s=(SKIN, 5.0), B=(BLUE, 6.6), b=(BLUE, 4.6), j=(DENIM, 3.4), o=(RED, 3.4), w=(STEEL, 5.4), k=(STEEL, 3.4), X=(STEEL, 8.6)),
    'teacher': dict(h=(HAIR, 3.4), H=(HAIR, 5.0), s=(SKIN, 7.0), M=(DENIM, 6.6), m=(DENIM, 4.8), j=(HAIR, 0.8), o=(HAIR, 0.2)),
}
# where each stands: column, foot row
PLACES = {True: dict(teacher=(3, 62), tug=(10, 63), chair=(15, 62), violet=(23, 61), point=(30, 62), hop=(38, 63)),
          False: dict(teacher=(1, 62), tug=(8, 63), chair=(13, 62), violet=(20, 61), point=(26, 62), hop=(33, 63))}
# one letter a beat of three frames, sixteen beats a loop: a is pose 0, b pose 1, c pose 2
CAST = dict(point='aaaaaaaabcccccba', hop='aaaaabababaaaaaa', tug='aaaaaaaaaabbbaaa', teacher='aaaaaaaaaaabbaaa')
LATE = dict(point=1, hop=2, tug=1, teacher=2)


def pose(who, k):
    b = ((k - LATE.get(who, 0)) % FRAMES) // 3
    return 'abc'.index(CAST[who][b]) if who in CAST else 0


def motes(art, k):
    """Dust in the shafts: each mote drifts down a shaft a pixel a beat, fading in and out once on its way."""
    out = []
    for i, (sx, y0, ph) in enumerate(((10, 8, 0), (21, 14, 5), (12, 30, 10), (24, 26, 3), (9, 20, 13), (29, 6, 8))):
        u = ((k + 3 * i) // 3 + ph) % 16
        y = y0 + u
        x = sx + SLANT * y + (i % 2)
        a = math.sin(math.pi * u / 16.0)
        if a > 0.3 and (art or y > 31):
            out.append((int(round(x)), int(y), 1.0 if a > 0.7 else 0.5))
    return out


def picture(art, k=0):
    P = PLAN[art]
    T = Tones()
    hall(T, P, art)
    B, S = skeleton(P)
    on = B.step >= 0
    T.step[on] = B.step[on]
    T.name[on] = [T.index(B.names[i]) for i in B.name[on]]
    # light: the shafts lift every material, a cloud takes some of it from the tail to the head
    light = shafts(P, art)
    dim = np.array([[cloud(k, x) for x in range(N)]] * N)
    if not art:
        dim[(XX >= 10) & (XX <= 54) & (YY <= 27)] = 0
    bone = T.name == T.index(BONE)
    lift = light * (1.0 - 0.55 * dim) * np.where(bone, 1.6, 2.2) - np.where(bone, 0.8, 0.0)
    T.lift(np.ones((N, N), bool), whole(lift, 2))
    for x, y, a in motes(art, k):
        T.lift((XX == x) & (YY == y), a)
    # the class in front
    for who, (x, foot) in PLACES[art].items():
        if who == 'teacher':
            T.sprite(TEACHER[pose(who, k)], x, foot, INKS[who])
        else:
            rows = CLASS[who][pose(who, k)]
            T.sprite(rows, x, foot - (1 if who == 'hop' and pose(who, k) else 0), INKS[who])
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'hall')


def ground():
    """The face's vault as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(4, 26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'vault': ground()})
    pk.finish(problems, code)
