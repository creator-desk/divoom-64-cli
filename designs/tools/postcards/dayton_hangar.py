"""dayton-hangar: two volunteers lower a sheet of new cloth over the bare wooden ribs of an old yellow biplane, a third moves the propeller a quarter turn by hand, and a sparrow that
builds in the roof is the first to land on the new wing; The Restorers in Dayton, Ohio, for 9 March 2029, on a 64x64 LED panel.

The picture. A dim hangar under the arch of a roof truss, with hanging lamps. The biplane stands at a slant, nose to the left and body running away to the right. It is built from
points in metres and seen from a little above, so that all wings share one slope. Three wings are covered and yellow; the lower one on our side shows its thin ribs between two
spars, with the floor behind them, and ends in a round bow. One volunteer stands between body and wing, one at the wing's tip, and they hold the sheet between them. The third
stands beside the propeller's circle. On a ledge at the foot of the arch lies the nest.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The sheet hangs in a shallow curve between four hands, touches the ribs in the middle first and is then drawn
flat, so that the ribs show through faintly, while the propeller is moved a quarter turn and let go. The sparrow leans out and loses its straw, still a little green, which sails
down onto the new cloth. All look up. The sparrow comes after it, stands on the wing between two people who keep still, picks the straw up and carries it home.

How the loop closes. Its feet have left a crease in the cloth, so the two lift the sheet once more to lay it again, and the propeller is moved back by the same quarter turn. The
sparrow sits on its nest with the same straw in its bill.

The face. The clock and the date stand on plain dim wall under the arch with the light text pair; nothing changes at columns 10-54 above row 28. The art version stands nine rows
higher, with two more lamps, a tool box and a roll of cloth on the floor.

Facts, each from a page or handbook that was read. The fabric chapter of a handbook for aviation technicians, as one maker of covering materials offers it: flat blankets of
polyester are spread over the wing and held with clamps or clothespins, not pulled tighter than relaxed but without wrinkles; final gluing often means lifting the fabric, wetting
the structure and pressing it down again; an ordinary household iron then shrinks it, nearly 5 percent at 250 degrees Fahrenheit and 10 percent at 350; a cord is laced round the
ribs. Skytamer Images on a trainer of the 1940s: spruce spars and ribs, covered with fabric. Wikipedia on the same trainer: 7.54 m long, 9.80 m span, 2.95 m high, two seats, two
blades. The Wooden Propeller site: the first number of a maker's model is the length in inches, and that trainer's is a 98, which is 2.49 m. The Aircraft Owners and Pilots
Association on turning by hand: hands flat on the front of the blade, no fingers round its edge, step away from the circle, and treat the propeller as if the ignition were always
on. Wright State University and the Aircraft Owners and Pilots Association on Dayton: up to 40 volunteers with a dozen staff restored one old aircraft there, and a biplane of 1917
is being put together from thousands of pieces. The eOrganic pages on nests in farm buildings: house sparrows build in February and March, on barn rafters too. Wikipedia: they are
14 to 18 cm long and breed inside warehouses and factories. No museum, company or person is shown.

Sizes, at 10 px to the metre. The body is 6.2 m from cowl to tail, the wings 3 to 3.3 m from the middle to the tip and 1.45 m deep, the propeller 2.3 m. The people are 21 px, about
a fifth over life, so that their heads can be read. The sparrow is 6 px, four times life, and the nest 9 px.

Where it departs from them. The plane is a plain two-seater of our own, shorter than the trainer, with more room between its wings, so that a head fits there. No bracing wires are
drawn, and the struts near the tip are left off the wing at work, so that the cloth can pass. The sheet is lowered in one piece and nobody is seen to glue, iron or lace it. The
ribs are five and the bow at the tip, far fewer than in life, and next to the body they stay bare. The covered wings are finished in yellow, the new cloth is still white. One hand
moves the propeller, where the advice is written for two. The propeller goes back the way it came; whether a restorer would do that depends on the engine.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dayton-hangar'
FRAMES, SPEED = 48, 200
META = {"title": "The Restorers", "category": "creative",
        "description": "Two volunteers lower a sheet of new cloth over the bare wooden ribs of an old yellow biplane in a lamplit hangar in Dayton, Ohio, and a third moves the propeller a quarter turn by hand. A sparrow building in the roof lets a straw fall, and is the first to land on the new wing. "
                       "#aviation #ohio #pixelart"}
# the series' light text pair, for shaded rock, night, dusk, halls and workshops
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_hangardim': pk.make_ramp(['#121A22', '#28363C', '#46585A', '#76867E', '#B2B69E', '#F2ECCC']),
    'oh_wingyellow': pk.make_ramp(['#4E2E16', '#9A6414', '#DC9E1C', '#FACA3C', '#FFE888', '#FFFBDC']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_shedfloor': pk.make_ramp(['#14162A', '#322F42', '#5C5054', '#927C68', '#CEAE80', '#F8E2B4']),
    'oh_sailcloth': pk.make_ramp(['#46588E', '#7E94BE', '#B4C6DC', '#E2E6E6', '#F8F2E2', '#FFFEF6']),
    'oh_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'oh_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'oh_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'oh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'oh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'oh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
    'oh_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'oh_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ()


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


# ---- the plan: the biplane in metres (f forward, w toward the wing at work, z up), seen at a slant from a little above
RISE = {True: 6, False: -3}
YAW, PITCH, SCALE = np.radians(33), np.radians(20), 10.0
MID = (28.4, 56.0)                                                            # where the middle of the plane stands on the floor
LOW, HIGH = .95, 3.12                                                         # the two wings
CHORD, TIP = 1.45, 2.98
FRONT = {'low': 1.0, 'high': 1.2}
HUB = (1.95, 0, 1.80)
BLADE = 1.15


def P(f, w, z):
    s, c = np.sin(YAW), np.cos(YAW)
    return (MID[0] - SCALE * (f * s - w * c), MID[1] - SCALE * z * np.cos(PITCH) + SCALE * (f * c + w * s) * np.sin(PITCH))


class Plan:
    """Draws polygons and lines given in metres into a painting, `up` rows higher."""

    def __init__(self, T, art):
        self.T, self.up = T, RISE[art]

    def at(self, q):
        x, y = P(*q)
        return x, y - self.up

    def face(self, pts, name, step):
        self.T.put(poly([self.at(q) for q in pts]), name, step)

    def line(self, a, b, name, step):
        (x0, y0), (x1, y1) = self.at(a), self.at(b)
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            self.T.dot(np.floor(x0 + (x1 - x0) * t), np.floor(y0 + (y1 - y0) * t), name, step)


Y = 'oh_wingyellow'


def axis(f):
    return 1.72 + (f - 1.6) * .12


def camber(c):
    """Height of a wing's upper side over its chord, c from 0 at the front to 1."""
    return .17 * np.sin(np.pi * np.clip(c, 0, 1) ** .6)


def wing(D, z, lead, a, b, cut=0.0):
    """A covered wing from w = a to b: taut cloth; cut: how much shorter its rear edge is at b, for a rounded tip."""
    for c0, c1, v in ((0, .22, 6.6), (.22, .6, 5.4), (.6, 1.0, 4.6)):
        D.face([(lead - c0 * CHORD, a, z + camber(c0)), (lead - c0 * CHORD, b - cut * c0 ** 2, z + camber(c0)), (lead - c1 * CHORD, b - cut * c1 ** 2, z + camber(c1)), (lead - c1 * CHORD, a, z + camber(c1))], Y, v)
    D.line((lead, a, z - .05), (lead, b, z - .05), Y, 2.6)


def body(D):
    """The body from the tail to the cowl, in rings."""
    e = axis(-4.3)
    D.face([(-4.3, 0, e), (-4.45, 0, e + .9), (-4.2, 0, e + 1.25), (-3.8, 0, e + 1.15), (-3.1, 0, e + .25)], Y, 3.6)
    D.line((-3.82, 0, e + 1.1), (-3.15, 0, e + .3), Y, 5.6)
    D.face([(-4.4, -.8, e + .1), (-3.6, -.7, e + .1), (-3.6, .7, e + .1), (-4.4, .8, e + .1)], Y, 5.4)
    R = [(1.7, .5), (.75, .53), (-1.2, .5), (-2.8, .34), (-4.3, .13)]
    t = np.linspace(0, 2 * np.pi, 17)
    for (f1, r1), (f0, r0) in list(zip(R, R[1:]))[::-1]:
        for a0, a1 in zip(t, t[1:]):
            m = (a0 + a1) / 2
            if np.cos(m) * np.sin(YAW) * np.cos(PITCH) + np.sin(m) * np.sin(PITCH) < -.05:
                continue
            v = np.interp(np.sin(m), (-1, -.2, .5, 1), (1.6, 3.2, 4.8, 6.8))
            D.face([(f, r * np.cos(a), axis(f) + r * np.sin(a)) for f, r, a in ((f0, r0, a0), (f0, r0, a1), (f1, r1, a1), (f1, r1, a0))],
                   Y if f1 < 1 else 'oh_gatesteel', whole(v if f1 < 1 else v - .4, 2))
    for f in (.1, -.95):                                                   # the two seats
        D.face([(f + .3 * np.cos(a), .27 * np.sin(a), axis(f) + .5) for a in t], 'oh_darkwood', 3.0)


def wheels(D):
    for w in (-.75, .75):
        for f in (1.25, .55):
            D.line((f, .3 * np.sign(w), 1.2), (.95, w, .4), 'oh_gatesteel', 3.4)
        t = np.linspace(0, 2 * np.pi, 17)
        for r, n, v in ((.40, 'oh_blackiron', 1.4), (.18, 'oh_gatesteel', 5.0)):
            D.face([(.95 + r * np.cos(a), w, .40 + r * np.sin(a)) for a in t], n, v)


def nose(D):
    t = np.linspace(0, 2 * np.pi, 25)
    for r, n, v in ((.5, 'oh_gatesteel', 5.6), (.40, 'oh_blackiron', 1.4)):
        D.face([(1.72, r * np.cos(a), axis(1.7) + r * np.sin(a)) for a in t], n, v)
    for a in np.radians((90, 162, 234, 306, 18)):                             # five cylinders
        D.line((1.74, .14 * np.cos(a), axis(1.7) + .14 * np.sin(a)), (1.74, .33 * np.cos(a), axis(1.7) + .33 * np.sin(a)), 'oh_gatesteel', 2.4)


def blade(a, r):
    """A point of the propeller: r along the blade at angle a (degrees over the level, on the side of the one who turns it)."""
    a = np.radians(a)
    return HUB[0], -r * np.cos(a), HUB[2] + r * np.sin(a)


def propeller(D, a):
    """Two wooden blades, broad in the middle, and the metal hub."""
    on = np.zeros((N, N), bool)
    for g in (0, 180):
        root, mid, tip = (D.at(blade(a + g, k)) for k in (0, .55, BLADE - .06))
        on |= thick(np.subtract(root, .5), np.subtract(mid, .5), .7, 1.25) | thick(np.subtract(mid, .5), np.subtract(tip, .5), 1.25, .8)
    D.T.put(on, 'oh_varnish', 3.4)
    D.T.put(on & ~shifted(on, 0, 1), 'oh_varnish', 5.2)
    D.face([(HUB[0], .13 * np.cos(t), HUB[2] + .13 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 13)], 'oh_gatesteel', 6.6)


def bow(c):
    """How far out the wing at work reaches at c of its chord: a round bow from the front edge to the rear one."""
    return TIP + .32 - .62 * (1 - c) ** 3 - .62 * c ** 2.4


BAYS = np.linspace(.68, 2.7, 5)                                                # where the ribs stand, from the body outward


def bones(D):
    """The wing at work: thin curved ribs, the lighter front spar in its rounded nose, the rear spar, the rear edge and the round bow at the tip; between them one sees the floor, in shade."""
    L = FRONT['low']
    c = np.linspace(0, 1, 13)
    at = lambda k, w, z=0: (L - k * CHORD, w, LOW + camber(k) + z)
    on = poly([D.at(at(k, .42)) for k in c] + [D.at(at(k, bow(k))) for k in c[::-1]])
    D.T.put(on & D.T.isa('oh_paint_blue'), 'oh_elmbark', 3.0)
    D.T.lift(on, -1)
    D.line(at(.62, .42), at(.62, bow(.62)), 'oh_honeywood', 4.0)
    for w in BAYS:
        for k0, k1 in zip(c, c[1:]):
            D.line(at(k0, w), at(k1, w), 'oh_honeywood', 6.8)
    for k0, k1 in zip(c, c[1:]):
        D.line(at(k0, bow(k0)), at(k1, bow(k1)), 'oh_honeywood', 6.0)
    D.line(at(1, .42), at(1, bow(1)), 'oh_honeywood', 4.6)
    D.line(at(0, .42), at(0, bow(0)), 'oh_honeywood', 7.6)
    D.line(at(0, .42, -.1), at(0, bow(0) - .5, -.1), 'oh_honeywood', 3.6)


def sheet(D, h, dent):
    """The new cloth between two pairs of hands, its ends h metres over the ribs. In the air it hangs between them in one shallow curve, which touches the ribs in the middle first; laid down it takes the wing's own shape.
    Returns where the near and the far hand hold it at the body, the same at the tip, and the spot where the straw lands, as (column, row)."""
    L = FRONT['low'] + .03
    air = min(1, h * 3)
    us = np.linspace(0, 1, 23)

    def q(u, k):
        c = k + (1 - k) * .5 * air
        a = .98 + (.78 - .55 * k) * air
        b = bow(c) + (.3 * c ** 2.4 + .2 * (1 - k) - .1) * air
        return L - c * CHORD, a + (b - a) * u, LOW + .05 + camber(c) + max(0, h - 2.1 * h ** .5 * u * (1 - u))
    for a, b in zip(us, us[1:]):
        m = (a + b) / 2
        fold = air * (np.sin(2 * np.pi * m * 3) > .2)
        for k0, k1, v in ((0, .25, 8.6), (.25, .62, 7.8), (.62, 1, 7.0)):
            D.face([q(a, k0), q(b, k0), q(b, k1), q(a, k1)], 'oh_sailcloth', v - fold)
        d = (.11 + .13 * air) * (1 - b ** 8)
        f0, f1 = q(a, 0), q(b, 0)
        D.face([f0, f1, (f1[0], f1[1], f1[2] - d), (f0[0], f0[1], f0[2] - d)], 'oh_sailcloth', 4.6 if air == 0 else 6.6 - 1.2 * fold)
    if not air:                                                               # the ribs showing through the taut cloth
        c = np.linspace(.1, .95, 9)
        for w in BAYS[2:]:
            for k0, k1 in zip(c, c[1:]):
                D.line(*((L - k * CHORD, w, LOW + .05 + camber(k)) for k in (k0, k1)), 'oh_sailcloth', 5.6)
    if dent:                                                                  # the crease the sparrow leaves
        x, y = D.at(q(.72, .45))
        for i, v in ((-2, 5.6), (-1, 4.6), (0, 4.6), (1, 5.4)):
            D.T.dot(np.floor(x) + i, np.floor(y) + (i > -1), 'oh_sailcloth', v)
    return [D.at(q(u, k)) for u, k in ((.34 - .34 * air, .3 - .3 * air), (.28 - .26 * air, 1), (1, .5 - .4 * air), (1, .92), (.72, .45))]


# ---- the people. Heads look right in the letters and are turned as needed
HEAD = {'on': ['.hhhh..', 'hhhhhh.', 'hhhsss.', 'hhsses.', 'hSssssn', '.smmss.', '.sssss.'],
        'up': ['.hhhh..', 'hhhhss.', 'hhhses.', 'hhssssn', 'hSmmss.', '.sssss.', '..sss..']}
FOLK = {'cloth': dict(skin=('oh_skindeep', 4.8), hair=('oh_hair', 8.8), coat=('oh_cloth_red', 4.0), legs=('oh_denim', 3.6)),
        'rib': dict(skin=('oh_skinrose', 6.2), hair=('oh_hair', 1.0), coat=('oh_paint_blue', 4.4), legs=('oh_elmbark', 3.4)),
        'prop': dict(skin=('oh_skin', 5.4), hair=('oh_hair', .8), coat=('oh_cloth_teal', 3.8), legs=('oh_denim', 2.8))}
BONE = 4.6
ARMS = {}


def person(T, who, x, foot, look, side, lean=0, dip=0):
    """x: the third of the six columns of the trunk, foot: the row of the shoes. side 1: looks right."""
    f = FOLK[who]
    n, v = f['legs']
    far = x + 1 if side > 0 else x - 2
    for y in range(foot - 7 + dip, foot):
        k = side * int(round(dip * .7 * (1 - abs(y - foot + 3) / 4))) if dip else 0
        T.put(box(x - 2 + k, y, x + 1 + k, y), n, v)
        T.dot(far + k, y, n, v - 1.2)
    T.put(box(x - (3 if side < 0 else 2), foot, x + (1 if side < 0 else 2), foot), 'oh_darkwood', 2.4)
    n, v = f['coat']
    for j in range(7):                                                        # shoulders to hem, the lean spread over the rows
        k = int(round(lean * (6 - j) / 6))
        y = foot - 13 + j + dip
        T.put(box(x - 3 + k + (j == 0), y, x + 2 + k - (j == 0), y), n, v - (j == 6))
        T.dot((x - 3 if side > 0 else x + 2) + k, y, n, v - 1 if j else v)
    (sn, sv), (hn, hv) = f['skin'], f['hair']
    T.sprite(HEAD[look], (x - 3 if side > 0 else x - 4) + lean, foot - 14 + dip, dict(h=(hn, hv), s=(sn, sv), S=(sn, sv - .4), n=(sn, sv + .4), m=(sn, sv - .9), e=('oh_hair', 0)), side < 0)


def arm(T, art, who, part, a, c, side, dim=0.0):
    """Two equal bones from the shoulder a to the wrist c, the elbow solved between them; a hand out of reach stops the build."""
    a, c = np.array(a, float), np.array(c, float)
    d = float(np.hypot(*(c - a)))
    if d > 2 * BONE:
        raise ValueError(f'{who} {part}: hand out of reach, {a} to {c}, {d:.1f}')
    out = side * np.sqrt(BONE ** 2 - d * d / 4) / max(d, .1)
    e = np.array([(a[0] + c[0]) / 2 - (c[1] - a[1]) * out, (a[1] + c[1]) / 2 + (c[0] - a[0]) * out])
    ARMS.setdefault((art, who, part), []).append((tuple(np.round(a, 1)), tuple(np.round(e, 1)), tuple(np.round(c, 1))))
    n, v = FOLK[who]['coat']
    T.put(thick(a, e, 1.25, 1.0) | thick(e, c, 1.0, .85), n, v + 1.4 - dim)


def hand(T, who, c, dim=0.0, flip=False):
    n, v = FOLK[who]['skin']
    T.sprite(['tss', 'sss'], int(round(c[0])) - 1, int(round(c[1])) + 1, dict(s=(n, v + .6 - dim), t=(n, v + 1.0 - dim)), flip)


# ---- the sparrow, looking left
BIRD = {'sit': ['.BBb..', 'kwcBb.', '.wuBBb', '..uuBt', '..l.l.'],
        'lean': ['......', '.BBb..', 'kwcBBb', '.uuBBt', '..l.l.'],
        'peck': ['....bt', '..bBBb', '.BbBBu', 'kwcuu.', '...l..'],
        'up': ['...Bt..', '.BBbB..', 'kwcBBbt', '..uuu..', '.......'],
        'down': ['.BBb...', 'kwcBBbt', '..uBb..', '...tB..', '.......']}


STALK = ('oh_cloth_green', 8.6)                                                # the straw, still a little green


def sparrow(T, x, y, how, straw, flip=False):
    """x: the column of the bill (of the tail when turned), y: the row of the feet."""
    T.sprite(BIRD[how], x, y, dict(b=('oh_sparrow', 3.0), B=('oh_sparrow', 4.6), c=('oh_sparrow', 1.2), w=('oh_sparrow', 8.4), u=('oh_sparrow', 6.4), k=('oh_blackiron', 3.0), t=('oh_sparrow', 2.4), l=('oh_sparrow', 5.6)), flip)
    if straw:
        j = next(i for i, q in enumerate(BIRD[how]) if 'k' in q)
        bx, by = (x + len(BIRD[how][0]) - 1 if flip else x), y - 4 + j
        for i, k in ((-1, -1), (0, 1), (1, 2)):                               # held crosswise: a slant with one end before the bill and one under it
            T.dot(bx + (-i if flip else i), by + k, *STALK)


NEST = ['.s....s..', '..sSs.Sss', 'sSSdsSSsS', '.dsSSdsS.']


def roof(T, art):
    """The arch of the roof truss: two curved chords with slanted webs between, and the ledge at its foot with the nest."""
    r = -5 if art else 0
    deep = 2 if art else 0
    arch = lambda x: 19 + r - 18.5 * (1 - (np.abs(x - 31.5) / 33.0) ** 2.6) + deep
    lo, hi = np.floor(arch(XX)), np.floor(arch(XX) - 6)
    T.put(YY < hi, 'oh_hangardim', 1.0)
    T.put((YY >= hi) & (YY < lo), 'oh_hangardim', 1.4)
    for i in range(12):                                                       # the webs, leaning by turns
        x0 = 31.5 + (i - 6) * 7
        for a, b in ((x0, x0 + 3.5), (x0 + 7, x0 + 3.5)):
            for t in np.linspace(0, 1, 16):
                x = a + (b - a) * t
                y = (arch(a) - 6) * (1 - t) + arch(b) * t
                T.dot(np.floor(x), np.floor(y), 'oh_gatesteel', 1.8)
    T.put((YY == lo) | (YY == lo + 1), 'oh_gatesteel', 2.6)
    T.put(YY == hi, 'oh_gatesteel', 2.2)
    y = 20 + r + deep
    for x0, x1 in ((0, 8), (55, 63)):
        T.put(box(x0, y, x1, y), 'oh_gatesteel', 4.0)
        T.put(box(x0, y + 1, x1, y + 1), 'oh_gatesteel', 1.8)


def lamp(T, x, y0, y):
    """A hanging lamp: cord, shade, a lit rim and its glow on the wall."""
    for k in (1.6, 1.0):                                                      # a cone of light in two soft steps
        T.lift((np.abs(XX - x) <= 1.4 + k * (YY - y) * .55) & (YY > y) & (YY - y < 5 + 3 * k) & T.isa('oh_hangardim'), .5)
    T.put(box(x, y0, x, y - 3), 'oh_blackiron', 2.0)
    for j, w in enumerate((0, 1, 2)):
        T.put(box(x - w, y - 2 + j, x + w, y - 2 + j), 'oh_gatesteel', 3.0 - .5 * j)
    T.put(box(x - 2, y + 1, x + 2, y + 1), 'oh_lamp', 8.6)
    T.put(box(x - 1, y + 2, x + 1, y + 2), 'oh_lamp', 7.0)


def hall(T, art):
    r = -RISE[art]
    T.put(XX >= 0, 'oh_hangardim', whole(np.interp(YY, (0, 12, 25, 40), (1.8, 2.4, 3.2, 3.8)), 2))
    roof(T, art)
    for x, y0, y in ((4, 6, 11), (20, 1, 7), (43, 1, 7)) if art else ((4, 11, 15),):
        lamp(T, x, y0, y)
    f = 47 + r
    T.put(YY >= f, 'oh_shedfloor', whole(np.interp(np.hypot((XX - 34) / 34, (YY - 58 - r) / 9), (0, .5, 1, 1.4), (5.0, 4.6, 3.4, 2.6)), 2))
    T.sprite(NEST, 55, 16 if art else 19, dict(s=('oh_straw', 5.8), S=('oh_straw', 3.0), d=('oh_straw', 1.4)))


def things(T, art):
    """On the floor before the plane: a tool box and a roll of cloth."""
    if not art:
        return
    for j, v in enumerate((7.0, 8.2, 7.2, 5.6, 4.0)):                         # the roll
        T.put(box(43 + (j == 0), 57 + j, 55 - (j in (0, 4)), 57 + j), 'oh_sailcloth', v)
    T.put(np.hypot((XX - 43) / 2.2, (YY - 59) / 2.6) <= 1, 'oh_sailcloth', 5.6)
    T.put(box(43, 59, 43, 59), 'oh_darkwood', 2.4)
    T.put(box(42, 62, 56, 62), 'oh_shedfloor', 2.0)
    T.put(box(10, 57, 20, 61), 'oh_cloth_green', 3.4)                         # the tool box
    T.put(box(10, 57, 20, 57), 'oh_cloth_green', 5.0)
    T.put(box(10, 59, 20, 59), 'oh_cloth_green', 2.0)
    T.put(box(13, 55, 17, 55) | box(13, 56, 13, 56) | box(17, 56, 17, 56), 'oh_gatesteel', 4.6)
    T.put(box(10, 62, 21, 62), 'oh_shedfloor', 2.0)


def high(y, art):
    """Where a row of the plan lies in each version: in the art the nest stands 3 rows higher and the plane 6, on the face the plane 3 lower."""
    return int(round(y - np.interp(y, (18, 40), (3, 6) if art else (0, -3))))


def scene(p, art):
    p %= BEATS
    T = Tones()
    hall(T, art)
    D = Plan(T, art)
    r = -RISE[art]
    wing(D, LOW, FRONT['low'], -TIP - .6, -.4)
    for w in (-.45, .45):
        D.line((.5, w * .8, 2.1), (.75, w, HIGH), 'oh_varnish', 5.0)
    wing(D, HIGH, FRONT['high'], -TIP - .6, 0)
    body(D)
    look = at_pose(EYES, p)
    bx, by = 36, 56 + r
    h = at_pose(LIFT, p)
    air = min(1, h * 3)
    c0, c1, a0, a1, spot = sheet(Plan(Tones(), art), h, False)
    c0, c1, a0, a1 = ((x + i * air, y - 1.6 + k) for (x, y), i, k in ((c0, -1, .6 + .7 * air), (c1, .6, 1.7 * air - .5), (a0, -.7, .4 + .9 * air), (a1, -.4, .8 * air - .5)))
    person(T, 'rib', bx, by, look[1], 1)
    wheels(D)
    bones(D)
    for f in (.35, .85):
        D.line((f, .7, LOW + .1), (f + .22, .7, HIGH), 'oh_varnish', 5.0)
    sheet(D, h, 21 < p < 27)
    arm(T, art, 'rib', 'far', (bx + .4, by - 11.8), (c1[0] - 1, c1[1] + .4), 1, 1.8)
    hand(T, 'rib', c1, .8)
    arm(T, art, 'rib', 'near', (bx - .2, by - 11.2), c0, 1)
    hand(T, 'rib', c0)
    near = lambda m: sum(shifted(m, *d).astype(int) for d in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    own = T.isa('oh_paint_blue', 'oh_skinrose')                               # no crumbs of cloth or wood between sleeve and chest
    T.put(~own & (near(own) > 2) & T.isa('oh_sailcloth', 'oh_honeywood'), 'oh_paint_blue', 3.4)
    white = T.isa('oh_sailcloth')
    T.put(white & (near(white) == 0) & (near(own) > 0), 'oh_paint_blue', 3.4)
    wing(D, HIGH, FRONT['high'], 0, TIP, .6)
    nose(D)
    turn = at_pose(TURN, p)
    # the one at the propeller
    cx, cy = 3, 54 + r
    push, dip = at_pose(PUSH, p)
    grip = at_pose(GRIP, p)
    person(T, 'prop', cx, cy, look[2], 1, push, dip)
    propeller(D, turn)
    if grip:
        c = D.at(blade(turn, .88))
        arm(T, art, 'prop', 'near', (cx + .4 + push, cy - 11.2 + dip), (c[0] - 1.6, c[1]), 1)
        hand(T, 'prop', (c[0] - 1, c[1]))
    else:
        arm(T, art, 'prop', 'near', (cx - .4, cy - 11.2), (cx + 1.6, cy - 6.4), 1)                 # the hand is in the pocket
    # the one at the tip
    ax, ay = 60, 57 + r
    arm(T, art, 'cloth', 'far', (ax - 1.6, ay - 11.4), (a1[0] + 1.6, a1[1] + .6), -1, 2.0)
    hand(T, 'cloth', a1, .8, True)
    person(T, 'cloth', ax, ay, look[0], -1)
    arm(T, art, 'cloth', 'near', (ax + .2, ay - 11.2), (a0[0], a0[1]), -1)
    hand(T, 'cloth', a0, 0, True)
    things(T, art)
    s = at_pose(STRAW, p)
    if s:
        x, y, k = s
        if y is None:
            x, y = spot[0] + 1, spot[1] + 1 - r
        else:
            y = high(y, art) - r
        for i in (-1, 0, 1):
            T.dot(x + i, np.floor(y) + r + k * i, STALK[0], 7.0 if s[1] is None else STALK[1])
    b = at_pose(FLY, p)
    up = -3 if art else 0
    x, y, how, has, flip = b
    if y is None:
        x, y = int(spot[0]) + x, int(spot[1]) + 1
    else:
        y = high(y, art) if y > 20 else y + up
    sparrow(T, x, y, how, has, flip)
    im = np.zeros((N, N, 3))
    T.lay(im)
    warm = np.round(4 * np.clip((YY - 28 - r) / 8, 0, 1) * np.clip(1.5 - np.hypot((XX - 32) / 34, (YY - 48 - r) / 20), 0, 1)) / 4
    return np.clip(im * (1 + warm[..., None] * np.array([.06, .01, -.07])), 0, 255)       # the lamps' warm light over plane and floor


LIFT = {0: .36, 2: .3, 3: .22, 4: .1, 5: 0, 27: .1, 28: .22, 29: .3, 30: .36}
TURN = {0: 30, 2: 12, 3: -6, 4: -24, 5: -42, 6: -60, 24: -42, 25: -24, 26: -6, 27: 12, 28: 30}
PUSH = {0: (0, 0), 4: (1, 0), 5: (1, 1), 6: (2, 3), 7: (0, 0), 23: (2, 3), 24: (1, 1), 25: (1, 0), 26: (0, 0)}      # lean and bent knees
GRIP = {0: False, 1: True, 7: False, 23: True, 29: False}
EYES = {0: ('on', 'on', 'on'), 8: ('up', 'on', 'on'), 9: ('up', 'up', 'up'), 12: ('on', 'on', 'on'), 15: ('up', 'up', 'on'), 17: ('on', 'on', 'on'), 22: ('up', 'up', 'up'), 25: ('on', 'on', 'on')}
STRAW = {0: None, 7: (56, 23, 1), 8: (54, 27, -1), 9: (51, 32, 1), 10: (50, 37, -1), 11: (49, 42, 1), 12: (0, None, 0), 19: None}
FLY = {0: (57, 16, 'sit', True, False), 5: (57, 17, 'lean', True, False), 7: (57, 17, 'lean', False, False), 13: (57, 16, 'sit', False, False), 14: (57, 17, 'lean', False, False),
       15: (56, 26, 'up', False, False), 16: (45, 36, 'down', False, False), 17: (-1, None, 'sit', False, False), 18: (-1, None, 'peck', False, False), 19: (-1, None, 'sit', True, False), 22: (46, 36, 'up', True, True), 23: (56, 26, 'down', True, True),
       24: (57, 16, 'sit', True, False)}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the restorers')


if __name__ == '__main__':
    walls = {'hangar wall': [(y, pk.shade('oh_hangardim', s)) for y, s in ((0, 1.8), (12, 2.4), (25, 3.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
