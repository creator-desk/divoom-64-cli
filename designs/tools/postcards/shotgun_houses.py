"""shotgun-houses: Shotgun Houses, a design of the Louisiana series.

The picture. A row of five narrow one-storey wooden shotgun houses in the Bywater of our own, seen front-on from
across a wet street as a late-afternoon shower clears. Each house is painted its own bold colour, coral, lemon,
turquoise, lavender and lime, and each has its own height and roof: a hipped roof with a small centred gable, a plain
hip, a camelback whose second storey rises at the back. White gingerbread trim runs under every eave, with a lacy
bracket in each corner. The houses stand on low brick piers, boarded between, with steps up to a small stoop. Every
front is a single shotgun, never symmetrical: one tall painted door to one side and one tall window to the other, of a
different width, its shutters closed, half open or folded back. A banana plant spreads its leaves at the left, a
potted fern stands on one stoop, a bicycle leans by a picket gate, and in the art version a wooden utility pole at the
right carries the power line overhead, resting on its top and sagging away on both sides. The street and the sidewalk
are wet: puddles hold the houses' colours. Above, grey-lilac rain cloud breaks over a gold late-afternoon sky. No
signs, numbers, names or lettering.

Something alive. A small grey tabby cat sits on the lemon house's stoop. As the rain clears the last drips fall from
the eaves (and, in the art version, the wire), slower and slower; the sun breaks through and warms the colours; the
puddles' reflections steady and light up gold. The cat stands, stretches long (front legs out, back up), sits again
and washes a paw. A small bird lands on the wire (on the face, on the camelback's ridge) and hops along it, then flies
on. The light softens, a few drops begin again, and the loop returns to the last of the rain.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): every mover changes on two
frames of three and holds on the third, the light included.

How it is drawn. Every surface is a ramp step (walls, trim, doors, shutters, piers, steps), so the sun's warmth is a
lift along each material's own ramp toward gold (`sun_k`). The street mirrors what stands above it, smeared into soft
streaks and mixed toward deep blue; in the puddles the mirror is sharp, rippled while drops fall and still after, and
gold when the sun is out. Figures are hand-drawn sprites at whole pixels. Drops, rings and rain are laid last, each
only where the picture itself does not change within the beat, so nothing relights within 0.6 s.

The face. The clock and the date sit on the still sky. Between x 10 and 54 every roof stays at or below row 28; the
banana leaves and the camelback's upper storey stand in the side columns. Nothing changes at x 10-54 above row 28: no
drop, rain or light there. The face has no pole or line (a pole with a short arm at its top reads as a gallows), so
its bird comes down onto the camelback's ridge at the right.

Shapes kept from reading as something else. No front has two openings alike: the door and the window differ in width,
colour and state, so no front reads as a face; the open window's curtain hangs at both sides, so its dark glass is a
plain upright pane, never an L. Bracket shadows use the wall's own shade, never dark dots. The power pole has no
crossarm and the line rests on its top, so nothing crosses it level. The bicycle's wheels are open rings joined by a
coloured frame, never two rings alone.

The la_ ramps are the Louisiana series' light, as in `french_quarter_rain.py`; the la_shotgun_ ramps are this
picture's own (painted boards, white trim, tin roofs, brick piers, banana leaves, wet concrete).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'shotgun-houses'
FRAMES, SPEED = 48, 200
META = {"title": "Shotgun Houses", "category": "creative",
        "description": "A row of brightly painted shotgun houses on a wet street in New Orleans as the rain clears, "
                       "a cat stretching on a stoop. #neworleans #rain #pixelart"}
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared), and this picture's own materials (la_shotgun_)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_river': pk.make_ramp(['#1E1418', '#3A2620', '#5E4030', '#8A6444', '#B8905E', '#E2C48C']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_wet': pk.make_ramp(['#0E0C24', '#1A1838', '#2A2850', '#3E3C66', '#5E5A84', '#8E88A8']),
    # painted weatherboards: violet shade, the colour in clear light, its sunlit face
    'la_shotgun_coral': pk.make_ramp(['#3A1832', '#7A2E44', '#C4505A', '#F07A6C', '#FFA894', '#FFDCCC']),
    'la_shotgun_lemon': pk.make_ramp(['#3C2A34', '#7A5E3C', '#C8A63C', '#F2D24C', '#FFEC8C', '#FFFAD4']),
    'la_shotgun_turq': pk.make_ramp(['#0E2238', '#164A5C', '#1E8088', '#34B4AC', '#78DCC8', '#CCF6E8']),
    'la_shotgun_lav': pk.make_ramp(['#24183E', '#4A3474', '#7A5CAC', '#A88AD4', '#CCB4EC', '#F0E4FA']),
    'la_shotgun_lime': pk.make_ramp(['#142A20', '#2E5426', '#5E9230', '#94C440', '#C4E474', '#F0FAC8']),
    # door paint: deep green, oxblood, navy
    'la_shotgun_green': pk.make_ramp(['#08180E', '#10301C', '#1C4C2A', '#2E6A3A', '#4C8C50', '#86B47C']),
    'la_shotgun_red': pk.make_ramp(['#240A18', '#4C1424', '#7A2030', '#A63238', '#CC5448', '#EE8C74']),
    'la_shotgun_navy': pk.make_ramp(['#0A0E24', '#141E40', '#203262', '#304C84', '#4C6CA4', '#7C98C4']),
    # white trim and gingerbread: lilac shade to warm white
    'la_shotgun_trim': pk.make_ramp(['#4A4868', '#7A7698', '#A8A4C0', '#D2CEDE', '#F0ECF0', '#FFFCF4']),
    # a wet tin roof: deep slate to a pale sheen
    'la_shotgun_roof': pk.make_ramp(['#141428', '#22223C', '#363654', '#4E4C6C', '#706C88', '#A09CB4']),
    # brick piers and a terracotta pot
    'la_shotgun_brick': pk.make_ramp(['#1E1020', '#3C1C28', '#6A3030', '#984838', '#C27050', '#E4A888']),
    # banana leaves: deep shade to a bright young leaf
    'la_shotgun_leaf': pk.make_ramp(['#0A1E18', '#143A20', '#226024', '#3C8A2C', '#74B43C', '#BCE07C']),
    # wet concrete: the sidewalk and the steps
    'la_shotgun_walk': pk.make_ramp(['#1C1A34', '#302C4C', '#4A4462', '#6A627C', '#948AA0', '#C8BCC8']),
    # dark glass holding a little of the sky
    'la_shotgun_glass': pk.make_ramp(['#0A0C1E', '#141A36', '#20284C', '#323E64', '#506080', '#7C8CA8']),
    # a wooden pole, weathered grey-brown
    'la_shotgun_pole': pk.make_ramp(['#181420', '#2C2430', '#463A40', '#66564E', '#8C7A66', '#B8A88C']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- layout (the same rows in both versions)

WB = 46          # each wall's last row (the sill board)
PIER = (47, 48)  # the low brick piers
WALK = (49, 50)  # the sidewalk
KERB = 51        # the kerb's lit edge; the street below it
# Each house: x0, x1 inclusive; its boards' ramp and base step; wt, the row of the eave's white fascia; its roof
# ('gable': a low hip with a small centred gable, 'hip', 'camel': a hip with a set-back second storey); the door
# (its left column, width, paint ramp and step) and the window (its left column, width, state, shutter ramp). States:
# 'shut' (both leaves closed), 'half' (one leaf closed, the other folded back on the wall, dark glass beside it),
# 'open' (both folded back, a pale curtain drawn to the sides). No front has two openings of one width, colour or
# state, and the door stands to one side: a single shotgun, never a face.
HOUSES = [
    dict(x0=-3, x1=12, wall='la_shotgun_coral', tone=5.6, wt=33, roof='gable',
         door=(8, 3, 'la_shotgun_navy', 3.8), window=(2, 3, 'half', 'la_shotgun_green')),
    dict(x0=14, x1=28, wall='la_shotgun_lemon', tone=5.9, wt=35, roof='hip',
         door=(16, 3, 'la_shotgun_red', 3.6), window=(23, 4, 'shut', 'la_shotgun_turq'), stoop=5),
    dict(x0=30, x1=42, wall='la_shotgun_turq', tone=5.4, wt=32, roof='gable',
         door=(32, 3, 'la_shotgun_lemon', 5.4), window=(37, 4, 'open', 'la_shotgun_coral'), stoop=3, plant=True),
    dict(x0=44, x1=55, wall='la_shotgun_lav', tone=5.6, wt=34, roof='hip',
         door=(51, 3, 'la_shotgun_green', 3.6), window=(46, 3, 'half', 'la_shotgun_lemon')),
    dict(x0=58, x1=68, wall='la_shotgun_lime', tone=5.4, wt=31, roof='camel',
         door=None, window=(60, 3, 'shut', 'la_shotgun_lav')),
]
LIFT = {True: 5, False: 0}   # the art version's walls stand this much taller, with taller doors and windows
POLE_X = 56               # the utility pole's left column; it runs from POLE_TOP down to the kerb
POLE_TOP = 9
# the power line in the art version: spans (start, end, sag) tied to the pole's sides. The face has neither pole nor
# line (a pole with a short arm at its top reads as a gallows); its bird comes down onto the camelback's ridge.
# The line rests on the pole's top and falls away on both sides, so nothing crosses the pole level (no cross).
WIRE = {True: [((POLE_X - 1, POLE_TOP - 0.4), (-1, POLE_TOP + 1), 8.0),
               ((POLE_X + 2, POLE_TOP - 0.4), (64, POLE_TOP + 4), 0.4)],
        False: []}
GATE_X = 43               # a short picket gate in the gap between the turquoise and lavender houses
BIKE_X = 43               # the bicycle's left column, leaning on that gate


def wire_y(art, x):
    """The power line's row at column x (a sagging curve), or None where it does not run."""
    for (xa, ya), (xb, yb), sag in WIRE[art]:
        if min(xa, xb) <= x <= max(xa, xb):
            t = (x - xa) / (xb - xa)
            return ya + (yb - ya) * t + sag * 4 * t * (1 - t)
    return None


# ---- the canvas: ramp steps (so the sun's warmth can be added later), fixed colours, part-transparent overlays

class Canvas:
    def __init__(self):
        self.ramp = np.full((N, N), '', dtype=object)
        self.step = np.zeros((N, N))
        self.fixed = {}
        self.over = {}
        self.sun_k = np.zeros((N, N))     # how strongly the sun warms each pixel
        self.mirror = np.ones((N, N))     # how strongly the street mirrors each pixel (sky and roofs less)

    def put(self, x, y, r, s, sun=1.0):
        if 0 <= x < N and 0 <= y < N:
            self.ramp[y, x] = r
            self.step[y, x] = s
            self.sun_k[y, x] = sun
            self.fixed.pop((x, y), None)
            self.over.pop((x, y), None)

    def dim(self, x, y, m):
        if 0 <= x < N and 0 <= y < N:
            self.mirror[y, x] = m

    def lay(self, x, y, r, s, a):
        if 0 <= x < N and 0 <= y < N:
            self.over[(x, y)] = (r, s, a)


def paint_roof(cv, h):
    x0, x1, wt = h['x0'], h['x1'], h['wt']
    wall, t = h['wall'], h['tone']
    # a low hipped roof of wet tin: three rows, each a pixel narrower at both ends, seams every third column
    for j in range(1, 4):
        for x in range(x0 + j - 1, x1 - j + 2):
            s = 3.3 + 0.45 * j + (0.6 if (x + 2 * j) % 3 == 0 else 0)
            if x == x0 + j - 1:
                s -= 0.8
            cv.put(x, wt - j, 'la_shotgun_roof', s, sun=0.9)
            cv.dim(x, wt - j, 0.6)
    if h['roof'] == 'gable':
        # a small centred gable in front of the hip: boards in the wall's colour under a white trim along its slopes
        cx = (x0 + x1 + 1) // 2
        for j in range(4):
            w = 3 - j
            for x in range(cx - w - 1, cx + w + 1):
                edge = x in (cx - w - 1, cx + w)
                if edge:
                    cv.put(x, wt - 1 - j, 'la_shotgun_trim', 7.6 - (0.8 if x >= cx else 0), sun=1.0)
                else:
                    cv.put(x, wt - 1 - j, wall, t + 0.4 - (0.6 if j == 0 else 0), sun=1.0)
    if h['roof'] == 'camel':
        # the camelback: a second storey set back over the rear rooms, rising in the side column
        cx0, cx1, top = x0 + 1, x1, h['wt'] - 10
        for y in range(top, wt - 3):
            for x in range(cx0, cx1 + 1):
                s = t - 0.7 + 0.35 * (pk.vnoise(x, y, 3.0, 9) - 0.5) - (1.2 if x == cx0 else 0)
                cv.put(x, y, h['wall'], s, sun=0.9)
        for x in range(cx0 - 1, cx1 + 1):
            cv.put(x, top, 'la_shotgun_trim', 7.2, sun=1.0)
            cv.put(x, top + 1, h['wall'], t - 1.6, sun=0.5)
        for j in range(1, 3):
            for x in range(cx0 - 2 + j, cx1 + 1):
                cv.put(x, top - j, 'la_shotgun_roof', 3.6 + 0.5 * j + (0.6 if (x + j) % 3 == 0 else 0), sun=0.9)
        # one small window, its shutter folded back on its left
        for y in range(top + 3, top + 7):
            cv.put(cx0 + 1, y, 'la_shotgun_lav', 4.4 + (0.6 if y % 2 else 0), sun=0.9)
            cv.put(cx0 + 2, y, 'la_shotgun_glass', 2.4 + (1.2 if y == top + 3 else 0), sun=0.3)
            cv.put(cx0 + 3, y, 'la_shotgun_glass', 1.6, sun=0.3)
        for x in range(cx0 + 1, cx0 + 4):
            cv.put(x, top + 2, 'la_shotgun_trim', 7.2, sun=1.0)
            cv.put(x, top + 7, 'la_shotgun_trim', 6.6, sun=1.0)


def paint_door(cv, h):
    dx, dw, paint, ps = h['door']
    wall, t = h['wall'], h['tone']
    top = h['otop']
    for x in range(dx - 1, dx + dw + 1):              # the head casing, white
        cv.put(x, top - 2, 'la_shotgun_trim', 7.4, sun=1.0)
    for x in range(dx, dx + dw):                      # the transom: a pane holding the pale sky
        cv.put(x, top - 1, 'la_sky', 5.2 - 0.6 * (x - dx), sun=0.8)
    for y in range(top - 1, WB):
        cv.put(dx - 1, y, wall, t + 1.1)              # the moulding's lit side
        cv.put(dx + dw, y, wall, t - 1.4)             # the reveal's shade
    for y in range(top, WB + 1):
        r = y - top
        for i in range(dw):
            s = ps + (0.5 if i == 0 else 0) - (0.5 if i == dw - 1 else 0)
            if r in (1, 5) and i == 1:
                s -= 0.7                                # the panels' recess
            cv.put(dx + i, y, paint, s, sun=0.9)


def paint_window(cv, h):
    wx, ww, state, sh = h['window']
    wall, t = h['wall'], h['tone']
    top, bot = h['otop'], WB - 3
    door_left = h['door'] is not None and h['door'][0] < wx
    for x in range(wx - 1, wx + ww + 1):
        cv.put(x, top - 2, 'la_shotgun_trim', 7.4, sun=1.0)       # the head casing
        cv.put(x, bot + 1, 'la_shotgun_trim', 6.8, sun=1.0)       # the sill
    for x in range(wx, wx + ww + 1):
        cv.put(x, bot + 2, wall, t - 1.5, sun=0.5)                # the sill's shadow
    for y in range(top - 1, bot + 1):
        cv.put(wx + ww, y, wall, t - 1.4)
    for y in range(top - 1, bot + 1):
        r = y - top + 1
        for i in range(ww):
            x = wx + i
            slat = 3.0 + (1.0 if r % 2 == 0 else 0)
            glass = 1.3 + (1.8 if r == 0 else 0) + (0.8 if i == 0 else 0) - 0.04 * r
            if state == 'shut':
                cv.put(x, y, sh, slat + (0.3 if i < ww // 2 else -0.3), sun=0.9)
            elif state == 'half':
                closed = (i < ww - 1) if door_left else (i >= 1)
                if closed:
                    cv.put(x, y, sh, slat, sun=0.9)
                else:
                    cv.put(x, y, 'la_shotgun_glass', glass, sun=0.3)
            else:
                if r < 2 or i in (0, ww - 1):
                    # a pale curtain: a valance across the top and a drape at each side, dark glass between
                    cv.put(x, y, 'la_shotgun_trim', 6.6 - 0.15 * r - (0.7 if i == ww - 1 else 0), sun=0.8)
                else:
                    cv.put(x, y, 'la_shotgun_glass', glass, sun=0.3)
    # shutters folded back on the wall beside the frame
    for y in range(top - 1, bot + 1):
        r = y - top + 1
        slat = 3.2 + (0.9 if r % 2 == 0 else 0)
        if state == 'half':
            fx = wx + ww + 1 if door_left else wx - 2
            cv.put(fx, y, sh, slat, sun=0.9)
        elif state == 'open':
            cv.put(wx - 1, y, sh, slat, sun=0.9)
            cv.put(wx + ww + 1, y, sh, slat - 0.4, sun=0.9)


def paint_house(cv, h, drips):
    x0, x1, wt, wall, t = h['x0'], h['x1'], h['wt'], h['wall'], h['tone']
    for y in range(wt, WB + 1):
        for x in range(x0, x1 + 1):
            s = t + 0.3 * (pk.vnoise(x, y, 3.0, x0 + 31) - 0.5)
            if (y - wt) % 2 == 1:
                s -= 0.3                                   # weatherboards: a faint line every second row
            if y <= wt + 3:
                s -= 1.4 - 0.35 * (y - wt)                 # the eave's shadow
            if x == x0:
                s += 0.5
            elif x == x1:
                s -= 1.1
            cv.put(x, y, wall, s)
    paint_roof(cv, h)
    # the eave: a white fascia a pixel past each end, a lacy gingerbread frieze under it, a bracket in each corner
    for x in range(x0 - 1, x1 + 2):
        cv.put(x, wt, 'la_shotgun_trim', 7.6 + (0.3 if x % 3 == 0 else 0), sun=1.0)
    for x in range(x0 + 3, x1 - 2):
        if (x - x0) % 3 != 0:
            cv.lay(x, wt + 1, 'la_shotgun_trim', 7.4, 0.5)
    for (bx, d) in ((x0, 1), (x1, -1)):
        for j, n in enumerate((3, 2, 1)):
            for i in range(n):
                cv.put(bx + d * i, wt + 1 + j, 'la_shotgun_trim', 7.3 - 0.5 * j - 0.3 * i - (0.8 if d < 0 else 0),
                       sun=1.0)
    for x in range(x0, x1 + 1):
        cv.put(x, WB, 'la_shotgun_trim', 6.0, sun=0.9)     # the sill board
    if h['door']:
        paint_door(cv, h)
    paint_window(cv, h)
    # piers: brick at each end and under the middle, a skirt of boards in the wall's shade between them
    for y in PIER:
        for x in range(x0, x1 + 1):
            cv.put(x, y, wall, t - 2.6 - 0.5 * (y - PIER[0]) - (0.4 if x % 2 else 0), sun=0.6)
        for px in (x0, x0 + 1, (x0 + x1) // 2, (x0 + x1) // 2 + 1, x1 - 1, x1):
            cv.put(px, y, 'la_shotgun_brick', 4.4 - (1.1 if px in (x0 + 1, x1, (x0 + x1) // 2 + 1) else 0)
                   - 0.4 * (y - PIER[0]), sun=0.8)
    # drips from the eave's ends and along it
    for x in (x0 - 1, x0 + 4 + (x0 % 3), x1 - 3, x1 + 1):
        drips.append((x, wt + 1))
    if not h['door']:
        return
    # steps up to the stoop: a landing at the sill's foot, a wider step below it, both concrete
    dx, dw = h['door'][0], h['door'][1]
    st = h.get('stoop', 0)
    right = dx < (x0 + x1) / 2                          # the stoop runs toward the house's middle
    lx0 = dx - 1 - (0 if right else st)
    lx1 = dx + dw + (st if right else 0)
    for x in range(lx0, lx1 + 1):
        cv.put(x, PIER[0], 'la_shotgun_walk', 6.4 + (0.5 if x == lx0 else 0) - (0.8 if x == lx1 else 0), sun=1.0)
    for x in range(dx - 2, dx + dw + 2):
        cv.put(x, PIER[1], 'la_shotgun_walk', 5.4 - (0.8 if x == dx + dw + 1 else 0), sun=1.0)
    h['_stoop'] = (lx0, lx1)


# a banana plant at the left: a short trunk and broad leaves, each a blade along a curve that arches out and droops,
# narrow at its stalk, with a pale midrib, a lit upper half and a shaded lower half, torn across in a few places.
# (start angle, end angle in degrees clockwise from straight up, length, half-width); drawn back to front
BANANA_LEAVES = {
    True: [(4, -40, 17, 2.4), (28, 120, 16, 2.3), (-30, -120, 15, 2.3), (58, 150, 11, 2.0), (-66, -160, 10, 1.9)],
    False: [(4, -52, 12, 2.2), (28, 128, 13, 2.2), (-34, -128, 11, 2.1), (60, 150, 10, 1.9), (-70, -160, 9, 1.8)],
}
BANANA_TOP = {True: 31, False: 36}
BANANA_X = 4


def paint_banana(cv, art):
    top = BANANA_TOP[art]
    for y in range(top, WALK[1] + 1):                   # the trunk: a lit right side, ringed by old leaf bases
        for i, st in enumerate((2.6, 3.8, 3.0)):
            cv.put(BANANA_X - 1 + i, y, 'la_shotgun_leaf', st + (0.6 if (y + i) % 4 == 0 else 0), sun=1.0)
            cv.dim(BANANA_X - 1 + i, y, 0.8)
    for li, (a0, a1, ln, hw) in enumerate(BANANA_LEAVES[art]):
        pts = []
        x, y = BANANA_X + 0.5, float(top)
        n = int(ln * 4)
        for i in range(n + 1):
            u = i / n
            a = math.radians(a0 + (a1 - a0) * u ** 1.6)
            pts.append((x, y, u, a))
            x += math.sin(a) / 4
            y -= math.cos(a) / 4
        P = np.array([(p[0], p[1]) for p in pts])
        x0, x1 = int(P[:, 0].min() - 3), int(P[:, 0].max() + 3)
        y0, y1 = int(P[:, 1].min() - 3), int(P[:, 1].max() + 3)
        for py in range(y0, y1 + 1):
            for px in range(x0, x1 + 1):
                if not (0 <= px < N and 0 <= py < N):
                    continue
                if not art and px >= 10 and py <= 28:
                    continue
                d = np.hypot(P[:, 0] - (px + 0.5), P[:, 1] - (py + 0.5))
                i = int(np.argmin(d))
                cx, cy, u, a = pts[i]
                w = hw * (smoothstep((u - 0.12) / 0.25)) * (1 - 0.55 * smoothstep((u - 0.7) / 0.3))
                if u < 0.12:
                    w = 0.45                                  # the stalk
                if d[i] > w + 0.1 or (i == n and d[i] > 0.5):
                    continue
                # which side of the midrib: the cross product of the leaf's direction with the offset
                side = math.sin(a) * ((py + 0.5) - cy) - (-math.cos(a)) * ((px + 0.5) - cx)
                upper = side < 0 if math.sin(a) >= 0 else side > 0
                if pk.noise(int(u * 9), li, 7) < 0.28 and d[i] > 0.6 and not upper and 0.3 < u < 0.9:
                    continue                                  # a tear across the lower half
                if d[i] < 0.5:
                    st = 6.8 - 1.0 * u
                elif upper:
                    st = 5.0 + 0.5 * (1 - u) - (0.6 if d[i] > w - 0.6 else 0)
                else:
                    st = 2.8 - 0.5 * u
                cv.put(px, py, 'la_shotgun_leaf', st, sun=1.0)
                cv.dim(px, py, 0.8)


def paint_plant(cv, h):
    """A potted fern on the stoop, at the landing's end away from the door: a terracotta pot and a fan of fronds."""
    lx0, lx1 = h['_stoop']
    x = lx1 - 3
    rows = ['a..a.',
            '.aba.',
            'abcba',
            '.ppp.',
            '.qpq.']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = x + i, PIER[0] - 5 + j
            if ch == 'a':
                cv.put(px, py, 'la_shotgun_leaf', 4.8, sun=1.0)
            elif ch == 'b':
                cv.put(px, py, 'la_shotgun_leaf', 3.4, sun=1.0)
            elif ch == 'c':
                cv.put(px, py, 'la_shotgun_leaf', 2.4, sun=0.9)
            elif ch == 'p':
                cv.put(px, py, 'la_shotgun_brick', 4.8, sun=1.0)
            elif ch == 'q':
                cv.put(px, py, 'la_shotgun_brick', 3.6, sun=0.9)


def paint_gate(cv):
    """A short white picket gate in the gap between two houses: one picket, its rails behind."""
    for y in range(40, PIER[1] + 1):
        cv.put(GATE_X, y, 'la_shotgun_trim', 6.4 if y % 2 else 5.8, sun=1.0)


# the bicycle, side on, leaning by the gate: two open wheels with a red frame between, a dark saddle and bars
BIKE = ['...ss....hh..',
        '....ffffff...',
        '.ooofs..f.oo.',
        'o..fof.f.fo.o',
        'o.f.o.ff.o..o',
        'o...o....o..o',
        '.ooo......oo.']
BIKE_COL = {'o': ('la_iron', 1.6), 'f': ('la_shotgun_red', 5.4), 's': ('la_iron', 1.2), 'h': ('la_iron', 2.4)}


def paint_bike(cv):
    for j, row in enumerate(BIKE):
        for i, ch in enumerate(row):
            if ch in BIKE_COL:
                r, s = BIKE_COL[ch]
                cv.put(BIKE_X + i, KERB - len(BIKE) + j, r, s, sun=0.6 if r == 'la_iron' else 1.0)


def paint_pole(cv):
    for y in range(POLE_TOP, KERB + 1):
        cv.put(POLE_X, y, 'la_shotgun_pole', 2.2, sun=0.5)
        cv.put(POLE_X + 1, y, 'la_shotgun_pole', 3.8 + (0.4 if y % 5 == 0 else 0), sun=1.0)
        cv.dim(POLE_X, y, 0.7)
        cv.dim(POLE_X + 1, y, 0.7)
    cv.put(POLE_X, POLE_TOP - 1, 'la_shotgun_pole', 3.2, sun=0.8)
    cv.put(POLE_X + 1, POLE_TOP - 1, 'la_shotgun_pole', 4.6, sun=1.0)
    # a small dark insulator on the pole's side where the line is tied
    cv.put(POLE_X, POLE_TOP - 2, 'la_iron', 3.0, sun=0.3)       # the insulator the line rests on
    cv.put(POLE_X + 1, POLE_TOP - 2, 'la_iron', 3.6, sun=0.4)


def paint_ground(cv):
    for y in WALK:
        for x in range(N):
            joint = (x + 3 * (y - WALK[0])) % 9 == 0
            s = 3.6 + 0.5 * pk.vnoise(x, y * 2, 4.0, 62) - (0.6 if joint else 0) + 0.4 * (y - WALK[0])
            cv.put(x, y, 'la_shotgun_walk', s, sun=0.8)
    for x in range(N):
        cv.put(x, KERB, 'la_shotgun_walk', 5.6 + 0.3 * pk.vnoise(x, 0, 3.0, 63), sun=1.0)
    for y in range(KERB + 1, N):
        for x in range(N):
            cv.put(x, y, 'la_wet', 1.6 + 0.4 * pk.vnoise(x, y * 3, 5.0, 64), sun=0.0)


def compose(cv, sky):
    im = sky.copy()
    for r in set(cv.ramp.flat) - {''}:
        m = cv.ramp == r
        table = np.array([rgb(c) for c in pk.paint_kit.RAMPS[r]], float)
        st = np.clip(cv.step, 0, len(table) - 1.0)[m]
        i = np.minimum(len(table) - 2, np.floor(st).astype(int))
        t = (st - i)[:, None]
        im[m] = table[i] * (1 - t) + table[i + 1] * t
    for (x, y), (r, s, a) in cv.over.items():
        im[y, x] = im[y, x] + (ramp(r, s) - im[y, x]) * a
    for (x, y), c in cv.fixed.items():
        im[y, x] = c
    return im


# ---- the sky: grey-lilac rain cloud breaking over late-afternoon gold

CLOUDS = {
    True: [(-4, 2, 14, 6), (12, -1, 12, 4), (30, 1, 13, 5), (46, -2, 10, 4), (22, 7, 10, 3), (-2, 12, 8, 3),
           (66, 3, 9, 6)],
    False: [(-2, 2, 12, 6), (8, -1, 10, 3), (58, -1, 10, 3), (68, 4, 8, 5), (32, -4, 16, 4)],
}
SUN_AT = {True: (50, 13), False: (62, 22)}


def cloud_at(art, x, y):
    v = 0.0
    for (cx, cy, rx, ry) in CLOUDS[art]:
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        v = max(v, math.exp(-d))
    v += 0.25 * (pk.vnoise(x, y * 1.8, 3.0, 5) - 0.5)
    return smoothstep((v - 0.32) / 0.22)


def sky_image(art, sun):
    im = np.zeros((N, N, 3))
    gx, gy = SUN_AT[art]
    for y in range(N):
        for x in range(N):
            base = 2.4 + 5.6 * smoothstep((y - 1) / 28.0)
            c = cloud_at(art, x, y)
            rim = max(0.0, c - 0.5 * cloud_at(art, x, y + 1.2) - 0.5 * cloud_at(art, x, y + 2.4))
            step = base - 2.0 * c
            if not art and 12 <= x <= 51 and 2 <= y <= 26:
                step = max(step, 2.8)
            v = ramp('la_sky', step)
            d = math.hypot(x - gx, (y - gy) * 1.3)
            near = max(0.0, 1 - d / 24)
            v = v + (ramp('la_gold', 7.0) - v) * min(1.0, rim * (0.3 + 0.6 * near))
            g = (0.2 + 0.7 * sun) * max(0.0, 1 - d / 16) ** 1.6 * (1 - 0.5 * c)
            v = v + (ramp('la_gold', 7.8) - v) * g
            im[y, x] = v
    return im


# ---- the story's timing (in beat steps s = 0..31)

def sun_level(s):
    """The sun's break: up from step 6, full 12-20, eased off by 28."""
    return pk.hold(s, STEPS, (6, 12), (20, 28))


def rain_level(s):
    """The last of the rain: easing from step 0, gone by 8, a few drops again from 25."""
    return 1.0 - pk.hold(s, STEPS, (0, 8), (25, 31))


_STATIC = {}


def static(art):
    if art in _STATIC:
        return _STATIC[art]
    cv = Canvas()
    drips = []
    houses = [dict(h, wt=h['wt'] - LIFT[art], otop=h['wt'] + 5 - LIFT[art] // 2) for h in HOUSES]
    for a, b in zip(houses, houses[1:]):                 # the narrow side alleys between the houses, in shade
        for x in range(a['x1'] + 1, b['x0']):
            for y in range(max(a['wt'], b['wt']) + 1, PIER[1] + 1):
                cv.put(x, y, 'la_wet', 2.6 - 1.2 * (y - a['wt']) / (PIER[1] - a['wt']), sun=0.3)
    for h in houses:
        paint_house(cv, h, drips)
    paint_gate(cv)
    paint_plant(cv, houses[2])
    paint_banana(cv, art)
    paint_ground(cv)
    paint_bike(cv)
    if art:
        paint_pole(cv)
    for x in range(N):                                   # the power line, its steps softened
        y = wire_y(art, x)
        if y is not None and x not in (POLE_X, POLE_X + 1):
            fy = int(math.floor(y))
            f = y - fy
            cv.lay(x, fy, 'la_iron', 2.6, min(0.9, 1.25 * (1 - f)))
            if f > 0.25:
                cv.lay(x, fy + 1, 'la_iron', 2.6, min(0.9, 1.25 * f))
    if art:
        lo = max(range(0, POLE_X - 1), key=lambda x: wire_y(art, x))
        drips += [(lo - 6, int(round(wire_y(art, lo - 6))) + 1), (lo + 7, int(round(wire_y(art, lo + 7))) + 1),
                  (lo, int(round(wire_y(art, lo))) + 1)]
    _STATIC[art] = (cv, drips, sky_image(art, 0.0), sky_image(art, 1.0), houses)
    return _STATIC[art]


# ---- figures

def lay_sprite(im, rows, colmap, x0, y_foot, alpha=1.0, flip=False):
    h = len(rows)
    for j, row in enumerate(rows):
        if flip:
            row = row[::-1]
        for i, ch in enumerate(row):
            if ch in colmap:
                x, y = x0 + i, y_foot - h + 1 + j
                if 0 <= x < N and 0 <= y < N:
                    im[y, x] = im[y, x] + (col(colmap[ch]) - im[y, x]) * alpha


# the cat, a grey tabby side on, facing right: darker stripes on its forehead and flank, a pale chest, two ears with
# a gap, one pale eye
CAT_POSES = {
    'sit': ['...a.a',
            '...hsh',
            '...hhe',
            '..bbc.',
            't.bbbc',
            't.bsbb',
            '.ttbbb'],
    'stand': ['......a.a',
              't.....hsh',
              '.t....hhe',
              '.bbsbsbbc',
              '.bbbbbbb.',
              '.l.l..l.l'],
    'stretch': ['t.........',
                '.t........',
                '.bbs......',
                '.bbbbs.a.a',
                '.l..bbbhsh',
                '.l...cchhe'],
    'wash': ['...a.a',
             '...hsh',
             '..phhe',
             '..pbc.',
             't.bbbc',
             't.bsbb',
             '.ttbbb'],
}
CAT_COL = {'a': '#6A5E5E', 'h': '#8A7E7C', 'e': '#D8DC8C', 'b': '#7E7270', 't': '#5E5254', 'l': '#5E5254',
           'p': '#B4A89E', 'c': '#B4A89E', 's': '#62585A'}
# its story, a pose a beat step: sitting, standing, a long stretch, sitting again, washing a paw
CAT_STORY = (['sit'] * 10 + ['stand'] * 2 + ['stretch'] * 4 + ['stand'] * 2 + ['sit'] * 3
             + ['wash', 'wash', 'sit', 'sit', 'wash', 'wash'] + ['sit'] * 5)


def lay_cat(im, s, art):
    h = static(art)[4][1]
    lx0, lx1 = h['_stoop']
    pose = CAT_STORY[s]
    x = {'sit': lx1 - 5, 'wash': lx1 - 5, 'stand': lx1 - 8, 'stretch': lx1 - 9}[pose]
    lay_sprite(im, CAT_POSES[pose], CAT_COL, x, WB)


# a small bird, side on and facing left (mirrored to face right): dark brown-grey, a pale breast and beak; perched it
# is a diagonal, head up and forward, tail down and back; flying, a level body under raised or lowered wings
BIRD = {
    'perch': ['.kk....',
              'okkb...',
              '.pbbb..',
              '..pbbbt',
              '...l..t'],
    'up': ['...ww..',
           '..ww...',
           'okbbbt.'],
    'down': ['okbbbt.',
             '..ww...',
             '...ww..'],
}
BIRD_COL = {'k': '#3E3036', 'b': '#56423E', 'p': '#C8A890', 't': '#3E3036', 'w': '#5E4A46', 'l': '#2C2428',
            'o': '#D89A5A'}
BIRD_LEG = 3          # the perched bird's leg column
# its path, a pose and place a beat step: (pose, left column, last row), or None for the last row on the line; the
# art version comes down onto the middle of the line, the face's onto the camelback's ridge
BIRD_PATH = {
    True: {15: ('up', 66, 6), 16: ('down', 60, 8), 17: ('up', 55, 12), 18: ('down', 49, 14), 19: ('perch', 44, None),
           20: ('perch', 44, None), 21: ('perch', 44, None), 22: ('perch', 42, None), 23: ('perch', 42, None),
           24: ('perch', 42, None), 25: ('perch', 40, None), 26: ('perch', 40, None), 27: ('perch', 40, None),
           28: ('up', 34, 12), 29: ('down', 28, 9), 30: ('up', 22, 6), 31: ('down', 16, 3)},
    False: {15: ('up', 64, 3), 16: ('down', 62, 5), 17: ('up', 61, 8), 18: ('perch', 59, None),
            19: ('perch', 59, None), 20: ('perch', 59, None), 21: ('perch', 59, None), 22: ('perch', 58, None),
            23: ('perch', 58, None), 24: ('perch', 58, None), 25: ('perch', 58, None), 26: ('perch', 58, None),
            27: ('up', 60, 9), 28: ('down', 63, 6), 29: ('up', 66, 4)},
}


def lay_bird(im, s, art):
    p = BIRD_PATH[art].get(s)
    if not p:
        return
    pose, x, foot = p
    if foot is None:
        foot = int(round(wire_y(art, x + BIRD_LEG))) - 1 if art else HOUSES[4]['wt'] - 13
    flip = not art and s >= 27
    lay_sprite(im, BIRD[pose], BIRD_COL, x, foot, flip=flip)


# ---- light

def gold_of(c):
    """What a colour turns to in the late sun's warm light."""
    return np.clip(c * np.array([1.12, 1.04, 0.86]) + np.array([22, 10, -4]), 0, 255)


def dull_of(c):
    """What a colour is under the rain cloud: a little greyer and cooler."""
    g = (c @ np.array([0.3, 0.55, 0.15]))[..., None]
    return np.clip(c * 0.78 + g * 0.22 * np.array([0.96, 0.96, 1.08]), 0, 255)


PUDDLES = [(13, 57, 10, 2.4), (41, 60, 12, 2.6), (58, 55, 6, 1.6), (29, 54, 5, 1.2), (52, 62, 6, 1.4)]


def puddle_at(x, y):
    v = 0.0
    for (cx, cy, rx, ry) in PUDDLES:
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        v = max(v, 1.0 - d)
    v += 0.3 * (pk.vnoise(x, y * 2, 3.0, 91) - 0.5)
    return smoothstep(v / 0.3)


PUDDLE = np.array([[puddle_at(x, y) if y > KERB else 0.0 for x in range(N)] for y in range(N)])


def streak_at(x):
    return 0.5 + 0.5 * pk.vnoise(x * 2.2, 0, 2.0, 71)


def ripple_shift(y, s):
    """How far a puddle's mirror row is shifted, in whole pixels, while drops fall: rows in pairs, on the beat."""
    lv = max(rain_level(s), rain_level((s - 1) % STEPS))
    if lv < 0.15:
        return 0
    ph = pk.noise((y - KERB) // 2, s, 93)
    amp = 1 if lv < 0.6 else 1
    return int(round(amp * (2 * ph - 1) * min(1.0, lv * 1.6)))


def street_reflection(im, cv, s, sun):
    deep = col('#2A2858')
    src = im.copy()
    for y in range(KERB + 1, N):
        j = y - KERB
        for x in range(N):
            p = PUDDLE[y, x]
            sx = x + (ripple_shift(y, s) if p > 0.3 else 0)
            sy = WB - (j - 1) * 1.45
            acc, wsum = np.zeros(3), 0.0
            spread = (-1, 0, 1) if p > 0.5 else (-2, -1, 0, 1, 2)
            for dy in spread:
                yy = int(round(sy + dy))
                xx = min(N - 1, max(0, sx))
                if 0 <= yy <= WB:
                    w = (1.0 - abs(dy) * 0.25) * cv.mirror[yy, xx]
                    acc += src[yy, xx] * w
                    wsum += w
            r = acc / max(wsum, 1e-6)
            r = r * (0.5 + 0.25 * p) + deep * (0.5 - 0.25 * p)
            ripple = 0.85 + 0.15 * math.cos(2 * math.pi * (y / 3.3 + 0.4 * pk.noise(x, 0, 72)))
            strength = (0.75 - 0.03 * j) * streak_at(x) * ripple * (1 - p) + 0.92 * p
            im[y, x] = im[y, x] + (r - im[y, x]) * strength
            if p > 0.05 and sun > 0:                     # gold from the clearing sky in the puddles
                g = ramp('la_gold', 6.2 + 1.4 * pk.vnoise(x * 1.5, y, 3.0, 95)) * 0.8 + col('#F0909C') * 0.2
                im[y, x] = im[y, x] + (g - im[y, x]) * sun * 0.42 * p
    for y in range(KERB + 1, N):                         # each puddle's far edge: a pale line at its waterline
        for x in range(N):
            if PUDDLE[y, x] > 0.5 and PUDDLE[y - 1, x] < 0.5:
                im[y, x] = im[y, x] * 0.6 + col('#C8C0DC') * 0.4
    for x in range(N):
        im[KERB + 1, x] = im[KERB + 1, x] * 0.7 + col('#8C88B4') * 0.3
    for y in WALK:                                       # the wet sidewalk holds a faint mirror of the piers
        for x in range(N):
            r = src[2 * PIER[1] + 1 - y, x] * 0.5 + deep * 0.5
            im[y, x] = im[y, x] + (r - im[y, x]) * 0.22


def street_frame(k, art):
    cv, drips, sky0, sky1, _ = static(art)
    s = beat(k)
    sun = sun_level(s)
    im = compose(cv, sky0 + (sky1 - sky0) * (sun if art else 0.0))
    # the light: dull under the cloud, warm in the sun, on everything but the face's still sky
    yy, xx = np.mgrid[0:N, 0:N]
    reach = np.ones((N, N))
    if not art:
        side = np.clip(np.maximum(10 - xx, xx - 54) / 4.0, 0, 1)
        reach = np.where(yy <= 27, side, 1.0)
    k_dull = (1 - sun) * 0.55 * cv.sun_k * reach
    k_gold = sun * 0.6 * cv.sun_k * reach
    im = im + (dull_of(im) - im) * k_dull[..., None]
    im = im + (gold_of(im) - im) * k_gold[..., None]
    lay_cat(im, s, art)
    street_reflection(im, cv, s, sun)
    lay_bird(im, s, art)
    return im


# ---- drops, rings and rain: laid last, each only where the picture does not change within the beat

def drip_events(art):
    """Every drop of the loop: (x, the row it gathers at, the row it lands on, the step it gathers). Each source drips
    every few steps while the rain lasts, fewer and fewer as it clears."""
    _, drips, _, _, _ = static(art)
    rnd = random.Random(17 if art else 23)
    out = []
    for (x, y) in drips:
        if not 0 <= x < N or (not art and 10 <= x <= 54 and y <= 29):
            continue
        land = WALK[0] if y > 28 else KERB + 4 + rnd.randrange(6)
        period = rnd.choice((4, 5, 6))
        ph = rnd.randrange(period)
        keep = rnd.uniform(0.15, 0.95)
        for s0 in range(ph, STEPS, period):
            if rain_level(s0) > keep:
                out.append((x, y, land, s0))
    return out


def lay_drops(im, s, art, ok):
    """A drop gathers at its source for a step, then falls 3 px a step, a short splash where it lands."""
    for (x, y0, land, s0) in drip_events(art):
        age = (s - s0) % STEPS
        if age == 0:
            pts = [(x, y0, 0.55)]
        else:
            yy = y0 + 3 * age - 1
            if yy >= land + 3:
                continue
            if yy >= land:
                pts = [(x - 1, land, 0.35), (x + 1, land, 0.35)] if yy - land < 3 else []
            else:
                pts = [(x, yy, 0.8), (x, yy - 1, 0.35)]
        for (px, py, a) in pts:
            if 0 <= px < N and 0 <= py < N and ok(px, py) and (art or not (10 <= px <= 54 and py <= 28)):
                im[py, px] = im[py, px] + (col('#E6F0FF') - im[py, px]) * a


def ring_events():
    rnd = random.Random(31)
    out = []
    for s0 in range(STEPS):
        for _ in range(2):
            for _ in range(20):
                x, y = rnd.uniform(3, 60), rnd.uniform(KERB + 2, N - 1)
                if PUDDLE[int(y), int(x)] > 0.6:
                    break
            out.append((x, y, s0, rnd.random()))
    return out


def lay_rings(im, s, ok):
    """Rings in the puddles where drops land: they spread over three steps and fade."""
    for (cx, cy, s0, r0) in ring_events():
        age = (s - s0) % STEPS
        if age >= 3 or r0 > rain_level(s0) * 0.9:
            continue
        r = 0.6 + 1.2 * age
        a = (0.42, 0.28, 0.14)[age]
        pts = set()
        for ang in range(0, 360, 10):
            pts.add((int(round(cx + r * math.cos(math.radians(ang)))),
                     int(round(cy + 0.4 * r * math.sin(math.radians(ang))))))
        for (px, py) in pts:
            if KERB + 2 <= py < N and 0 <= px < N and ok(px, py):
                im[py, px] = im[py, px] + (col('#B4B0D8') - im[py, px]) * a


def streaks():
    rnd = random.Random(53)
    return [(rnd.uniform(-4, 72), rnd.uniform(0, 1), rnd.uniform(0, 1)) for _ in range(14)]


def lay_rain(im, s, art, ok):
    """Soft, sparse streaks of the last rain: 4 px long, leaning a little; how many fall follows rain_level."""
    lv = rain_level(s) - 0.25
    for (x0, ph, thresh) in streaks():
        if thresh > lv:
            continue
        y = int(round(((s / 11 + ph) % 1.0) * (N + 10) - 5))
        for j in range(4):
            yy = y - j
            xx = int(round(x0 - 0.25 * yy))
            if 0 <= xx < N and 0 <= yy < N and ok(xx, yy) and (art or not (10 <= xx <= 54 and yy <= 28)):
                im[yy, xx] = im[yy, xx] + (col('#D0D6F0') - im[yy, xx]) * (0.42 - 0.07 * j)


_FILM = {}


def film(art):
    if art in _FILM:
        return _FILM[art]
    static(art)
    base = np.stack([street_frame(k, art) for k in range(FRAMES)])
    lum = base @ np.array([0.299, 0.587, 0.114])
    moving = np.abs(np.roll(lum, -1, axis=0) - lum) > 3
    busy = np.zeros_like(moving, dtype=bool)
    for d in range(-3, 4):
        busy |= np.roll(moving, d, axis=0)
    step_busy = {}
    for k in range(FRAMES):
        step_busy[beat(k)] = step_busy.get(beat(k), np.zeros((N, N), bool)) | busy[k]
    out = []
    for k in range(FRAMES):
        im = base[k].copy()
        s = beat(k)

        def ok(x, y, s=s):
            return not step_busy[s][y, x]
        lay_rings(im, s, ok)
        lay_drops(im, s, art, ok)
        lay_rain(im, s, art, ok)
        out.append(np.clip(im, 0, 255))
    out = np.stack(out)
    held = calm_blinks(out)
    print('art' if art else 'face', 'held:', len(held), 'px')
    _FILM[art] = out
    return out


def calm_blinks(film):
    """Hold the few pixels whose light peaks again within 0.6 s: through the dip between two such peaks the pixel
    keeps the first peak's colour, so it changes once instead of twice (as in french_quarter_rain.py)."""
    L = pk.lightness(film)
    held = set()
    for y, x in zip(*np.nonzero(np.ptp(L, axis=0) >= 8)):
        for _ in range(12):
            pairs = []
            for seq in [L[:, y, x]] + [np.round(L[:, y, x] / q) * q for q in (3, 6, 10)]:
                i0 = int(np.argmin(seq))
                peaks = sorted((i0 + s) % FRAMES for s in pk._peaks(seq, 6.0))
                if len(peaks) >= 2:
                    pairs += [(a, b) for a, b in zip(peaks, peaks[1:] + [peaks[0] + FRAMES]) if b - a < 3]
            if not pairs:
                break
            a, b = pairs[0]
            for k in range(a + 1, b + 1):
                film[k % FRAMES, y, x] = film[a % FRAMES, y, x]
            L[:, y, x] = pk.lightness(film[:, y:y + 1, x:x + 1])[:, 0, 0]
            held.add((int(x), int(y)))
    return held


def paint(v):
    frames = film(v.art).round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'bywater')


def look(keys=(0, 6, 12, 18, 24, 30, 36, 42)):
    """A quick review without building: the listed frames of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        fr = film(art)
        name = 'art' if art else 'face'
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, k in enumerate(keys):
            im.paste(Image.fromarray(fr[k].round().astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(keys):
            f = Image.fromarray(fr[k].round().astype('uint8'))
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}.png'))


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    sky = static(False)[2]
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'clearing': [(y, hexc(sky[y, 32])) for y in range(0, 28, 3)]})
    pk.finish(problems, code)
