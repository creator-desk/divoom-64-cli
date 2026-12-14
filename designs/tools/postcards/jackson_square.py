"""jackson-square: Jackson Square, a design of the Louisiana series.

The picture. Late afternoon over Jackson Square, seen from the flagstones in front of it. A white cathedral of our
own rises in the middle: three spires (a tall slender central one over its tower, two shorter ones on the flanking
towers), each ending in a plain point, never a cross; a white façade in two storeys with pilasters, arched windows and
three arched doors, cream in the low gold sun with lilac shade on the towers' right faces. No clock, no statues, no
signs. On both sides the long red-brick buildings of the square run back toward it in perspective, three storeys
with deep cast-iron galleries, rows of tall dark windows and chimneys on the roof: the left one in warm shade, the
right one lit. Palms and banana plants stand over the square's black iron fence, whose railings end in spear tips
(points, not crosses), with a round flower bed in the middle of the garden instead of a statue. In front, along the
fence, four painters' easels (tripods with small canvases of plain colour patches, no pictures and no text), a
painter on a stool at one and another standing at the last. A flock of pigeons pecks on the warm flagstones. Above,
a warm blue sky paling to gold, the sun's glow just off the left edge.

Something alive. A passer-by in a teal shirt walks in from the left; the pigeons burst up from the flagstones in a
flutter, wheel once round the square (over the cathedral in the art version, in front of it on the face) and drift
down to settle where they were. The passer-by stops at an easel on the right to look, then walks on. The seated
painter dabs at her canvas, the palm fronds sway, and the low sun warms the cathedral a little and lets go.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): every mover changes on two
frames of three and holds on the third. Frame 0: the square calm, pigeons on the flagstones.

How it is drawn. Every surface is painted in ramp steps; the sun's warmth is a second still picture of the lit
surfaces (cathedral, the right building, palm tops) mixed in by one envelope on the beat. The side buildings are
drawn column by column in perspective toward a vanishing point at the cathedral's foot: each pixel is turned back
into its row at the near end (`near_row`), so storeys, galleries and windows recede together. Figures, easels and
birds are hand-drawn sprites at whole pixels; small birds are fixed sprites (an uneven V and an arch, one tone)
mirrored for direction, never rotated.

The face. The clock and the date sit on the still sky. The cathedral is drawn lower and smaller for it (central spire
tip at row 26); the side buildings rise high only in the side columns. Nothing changes at x 10-54 above row 28: the
pigeons wheel in front of the façade, below it, and the sun's warmth fades out beside it.

Ramps: the series' la_ ramps (from french_quarter_rain.py: la_sky, la_gold, la_dusk, la_cypress, la_iron,
la_window, la_carnival_*) and this picture's own la_jackson_ ramps (sky, white stucco, brick, flagstones, leaves,
wood, pigeon grey, slate).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'jackson-square'
FRAMES, SPEED = 48, 200
META = {"title": "Jackson Square", "category": "creative",
        "description": "The white three-spired cathedral rises over Jackson Square in late-afternoon gold, painters' "
                       "easels stand along the iron fence and a flock of pigeons lifts off the flagstones. "
                       "#neworleans #jacksonsquare #pixelart"}
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared, as in french_quarter_rain.py), and this picture's own (la_jackson_)

pk.register_ramps({
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    # a late-afternoon sky over the square: warm blue overhead, through lilac-cream, to gold at the horizon
    'la_jackson_sky': pk.make_ramp(['#5E7CBE', '#7E9AD0', '#A6B6DA', '#D2CCD4', '#F4D8B8', '#FFE6B4']),
    # the cathedral's white stucco: lilac shade, cream, warm white in the sun
    'la_jackson_white': pk.make_ramp(['#3E3866', '#6E6698', '#A49AC0', '#D6CCD8', '#F6E8D8', '#FFF8EA']),
    # old red brick: violet shade to a sunlit orange-red
    'la_jackson_brick': pk.make_ramp(['#2E1628', '#5A2232', '#8E3838', '#BC5440', '#E07C54', '#FFB07C']),
    # dry flagstones, warm: violet shade, sandstone, a pale gold sheen
    'la_jackson_flag': pk.make_ramp(['#3E3248', '#6E5C68', '#9E8680', '#C8AC94', '#E6CCA8', '#FFEACA']),
    # palms and banana leaves: deep shade to a sunlit yellow-green
    'la_jackson_leaf': pk.make_ramp(['#0E2420', '#1A3E2A', '#2E6030', '#5A8A38', '#98BC58', '#D8E494']),
    # easel wood
    'la_jackson_wood': pk.make_ramp(['#2A1820', '#563028', '#8A5636', '#BA8650', '#E2B676', '#FFE2A8']),
    # pigeon grey
    'la_jackson_pigeon': pk.make_ramp(['#22202E', '#3E3C52', '#5E5C78', '#8482A0', '#ACAAC0', '#D8D6E2']),
    # slate roofs, blue-grey
    'la_jackson_slate': pk.make_ramp(['#1C1A2C', '#302E46', '#48465E', '#66647A', '#8A889A', '#B6B2BC']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- layout, per version (True: the art version, False: the face)

LAYOUT = {
    True: dict(
        vp=46.0,                 # the vanishing point's row (the cathedral's foot)
        # the cathedral: central spire tip, central tower's top and foot, the flanking spires' tips and towers' tops,
        # the façade's cornice, string course and foot; x of the façade's ends; tower half-widths
        tip=3, ctop=16, side_tip=12, side_top=22, cornice=26, string=35, base=45, fx0=16, fx1=47,
        # the side buildings at their near end (x 0 / x 63): roof, cornice, floor lines, ground; where they end
        roof=10, bcornice=12, floors=(25, 38), ground=56, bend=15, xv=60.0,
        # the fence: spear tips, top rail, bottom rail, curb
        tips=46, rail=47, brail=53, curb=54,
        easel_foot=56, ground_y=57,
        pig_rows=(58, 61), walk_foot=62,
        palms=[(12, 46, 27), (51, 46, 28)],      # x, trunk foot, crown centre row
        sun=(-6, 30),
    ),
    False: dict(
        vp=53.0,
        tip=26, ctop=33, side_tip=29, side_top=35, cornice=38, string=45, base=52, fx0=19, fx1=44,
        roof=16, bcornice=18, floors=(30, 42), ground=60, bend=9, xv=60.0,
        tips=52, rail=53, brail=57, curb=58,
        easel_foot=58, ground_y=59,
        pig_rows=(60, 63), walk_foot=63,
        palms=[(12, 52, 35), (51, 52, 36)],
        sun=(-6, 34),
    ),
}
CX = 31.5


def calm_zone(x, y):
    """The face's still space: nothing changes at x 10-54 above row 28."""
    return 10 <= x <= 54 and y <= 28


# ---- the canvas: an image in float RGB, and a second one for the sun's warmth

class Canvas:
    def __init__(self):
        self.im = np.zeros((N, N, 3))
        self.lit = np.zeros((N, N, 3))      # each pixel in the warmer sun
        self.set = np.zeros((N, N), bool)

    def put(self, x, y, r, s, warm=0.0):
        """A pixel of ramp r at step s; `warm` is how many steps the sun's swell lifts it."""
        if 0 <= x < N and 0 <= y < N:
            self.im[y, x] = ramp(r, s)
            self.lit[y, x] = ramp(r, s + warm) if warm else self.im[y, x]
            if warm and r != 'la_jackson_sky':
                self.lit[y, x] = self.lit[y, x] + (gold_of(self.lit[y, x]) - self.lit[y, x]) * 0.25 * warm
            self.set[y, x] = True

    def fix(self, x, y, c):
        if 0 <= x < N and 0 <= y < N:
            self.im[y, x] = self.lit[y, x] = col(c) if isinstance(c, str) else np.array(c, float)
            self.set[y, x] = True


def gold_of(c):
    """What a colour turns to in warmer sun."""
    return np.clip(c * np.array([1.08, 1.0, 0.86]) + np.array([18, 8, -4]), 0, 255)


# ---- the sky

def paint_sky(cv, L, art):
    gx, gy = L['sun']
    for y in range(N):
        for x in range(N):
            s = 1.0 + 7.4 * smoothstep((y - 0) / 50.0)
            if not art:
                s = 1.4 + 7.0 * smoothstep((y - 2) / 50.0)
            c = ramp('la_jackson_sky', s)
            d = math.hypot(x - gx, (y - gy) * 1.2)
            g = 0.75 * max(0.0, 1 - d / 34) ** 1.8
            c = c + (ramp('la_gold', 8.2) - c) * g
            cv.im[y, x] = cv.lit[y, x] = c


# ---- the cathedral

def spire(cv, cx, tip, foot, w_foot, warm):
    """A slender pointed spire from a 2 px point at `tip` widening to w_foot at `foot`: lit left half, lilac right half,
    a 1 px darker edge on the right. It only widens downward (never a wider row above a narrower one)."""
    for y in range(tip, foot + 1):
        t = (y - tip) / max(1, foot - tip)
        w = 2 + 2 * int(round((w_foot - 2) / 2 * t))
        x0 = int(round(cx - w / 2 + 0.5))
        for i in range(w):
            x = x0 + i
            if i < w / 2:
                s = 8.6 - 0.6 * t + (0.4 if i == 0 and w > 2 else 0)
            else:
                s = 4.6 - 0.4 * t - (0.8 if i == w - 1 and w > 2 else 0)
            cv.put(x, y, 'la_jackson_white', s, warm)


def arch_opening(cv, x0, top, w, h, r, s, warm=0.0, dark_left=True):
    """A dark arched opening: its top row is narrower by one at each side (the arch), a darker column at its lit side."""
    for y in range(top, top + h):
        for i in range(w):
            if y == top and w >= 3 and i in (0, w - 1):
                continue
            ss = s + (0.6 if (y - top) > h * 0.6 else 0) - (0.5 if dark_left and i == 0 else 0)
            cv.put(x0 + i, y, r, ss, warm)


def paint_cathedral(cv, L, art):
    W = 'la_jackson_white'
    fx0, fx1 = L['fx0'], L['fx1']
    cornice, string, base = L['cornice'], L['string'], L['base']
    tw = 6                                                     # flanking tower width
    lt0, rt1 = fx0 + 1, fx1 - 1                                # flanking towers: left x lt0..lt0+tw-1, right ..rt1
    lt1, rt0 = lt0 + tw - 1, rt1 - tw + 1
    # the body of the façade
    for y in range(cornice, base + 1):
        for x in range(fx0, fx1 + 1):
            s = 7.6 + 0.3 * pk.vnoise(x, y, 3.0, 5) - 0.25 * (x - fx0) / (fx1 - fx0)
            if y >= base - 1:
                s -= 0.8
            cv.put(x, y, W, s, 1.0)
    # the flanking towers stand a little proud: lit left edge, shaded right edge, up to side_top
    for (a, b) in ((lt0, lt1), (rt0, rt1)):
        for y in range(L['side_top'], base + 1):
            for x in range(a, b + 1):
                s = 8.2 + 0.2 * pk.vnoise(x, y, 2.5, 7)
                if x == b:
                    s = 5.4
                elif x == a:
                    s = 9.0
                if y >= base - 1:
                    s -= 0.8
                cv.put(x, y, W, s, 1.0)
        # the tower's top: a lit cornice and a shadowed row under it
        for x in range(a - 1, b + 2):
            cv.put(x, L['side_top'], W, 9.2 if x <= (a + b) / 2 else 6.2, 1.0)
            cv.put(x, L['side_top'] + 1, W, 5.6, 0.8)
        # its spire
        spire(cv, (a + b) / 2, L['side_tip'], L['side_top'] - 1, tw - 2 if art else 4, 0.8)
    # the façade's cornice, with a low pediment over the central bay
    for x in range(fx0, fx1 + 1):
        cv.put(x, cornice, W, 9.4, 1.0)
        cv.put(x, cornice + 1, W, 5.8, 0.8)
    # central tower: from ctop to the cornice, with a belfry opening; its spire above
    cw = 8 if art else 6
    c0 = int(round(CX - cw / 2 + 0.5))
    c1 = c0 + cw - 1
    for y in range(L['ctop'], cornice):
        for x in range(c0, c1 + 1):
            s = 8.0 + 0.2 * pk.vnoise(x, y, 2.5, 9)
            if x == c1:
                s = 5.2
            elif x == c0:
                s = 9.0
            cv.put(x, y, W, s, 1.0)
    for x in range(c0 - 1, c1 + 2):
        cv.put(x, L['ctop'], W, 9.4 if x <= CX else 6.0, 1.0)
        cv.put(x, L['ctop'] + 1, W, 5.4, 0.8)
    if art:
        # the belfry: one tall arched opening in deep shade (no louvres, no bars)
        arch_opening(cv, c0 + 2, L['ctop'] + 3, 4, 6, 'la_dusk', 1.6)
        # a second, lower stage of the tower: a lit band
        for x in range(c0 - 1, c1 + 2):
            cv.put(x, L['ctop'] + 10, W, 9.0 if x <= CX else 5.8, 1.0)
        # spire
        spire(cv, CX, L['tip'], L['ctop'] - 1, 6, 0.8)
    else:
        arch_opening(cv, c0 + 2, L['ctop'] + 2, 2, 3, 'la_dusk', 1.6)
        spire(cv, CX, L['tip'], L['ctop'] - 1, 4, 0.8)
    # string course between the storeys
    for x in range(fx0, fx1 + 1):
        cv.put(x, string, W, 9.2, 1.0)
        cv.put(x, string + 1, W, 6.0, 0.8)
    # pilasters on the central bay's sides (lit stripes with a shaded edge)
    bays = [(lt1 + 1, c0 - 1), (c1 + 1, rt0 - 1)]
    for (a, b) in bays:
        for y in range(cornice + 2, base - 1):
            if y in (string, string + 1):
                continue
            cv.put(a, y, W, 9.0, 1.0)
            cv.put(a + 1, y, W, 6.4, 0.8)
    # windows of the upper storey: arched, dark glass with a warm glint
    if art:
        uw_top, uw_h = cornice + 3, string - cornice - 4
        arch_opening(cv, c0 + 2, uw_top, 4, uw_h, 'la_dusk', 2.0)
        for (a, b) in ((lt0, lt1), (rt0, rt1)):
            arch_opening(cv, a + 2, uw_top + 1, 2, uw_h - 1, 'la_dusk', 2.0)
        for (a, b) in bays:
            m = (a + 2 + b) // 2
            arch_opening(cv, m - 1, uw_top + 1, 3, uw_h - 1, 'la_dusk', 2.2)
        # three arched doors in the lower storey, the central one tallest
        dtop = string + 3
        arch_opening(cv, c0 + 1, dtop, 6, base - dtop, 'la_dusk', 1.4)
        for (a, b) in ((lt0, lt1), (rt0, rt1)):
            arch_opening(cv, a + 1, dtop + 2, 4, base - dtop - 2, 'la_dusk', 1.4)
        for (a, b) in bays:
            m = (a + 2 + b) // 2
            arch_opening(cv, m - 1, dtop + 3, 3, base - dtop - 4, 'la_dusk', 2.2)
    else:
        arch_opening(cv, c0 + 1, cornice + 2, 4, string - cornice - 2, 'la_dusk', 2.0)
        for (a, b) in ((lt0, lt1), (rt0, rt1)):
            arch_opening(cv, a + 2, cornice + 2, 2, string - cornice - 2, 'la_dusk', 2.0)
        dtop = string + 2
        arch_opening(cv, c0 + 1, dtop, 4, base - dtop + 1, 'la_dusk', 1.4)
        for (a, b) in ((lt0, lt1), (rt0, rt1)):
            arch_opening(cv, a + 1, dtop + 1, 3, base - dtop, 'la_dusk', 1.4)


# ---- the side buildings, in perspective

def near_row(L, x, y):
    """The row at the building's near end (x 0) that the pixel (x, y) of its face would be at, and its depth (1 at the
    near end). Its lines meet far off to the side (x = xv), so the long front recedes gently."""
    z = L['xv'] / (L['xv'] - x)
    return L['vp'] + (y - L['vp']) * z, z


def paint_building(cv, L, art, side):
    """A long red-brick building of three storeys with deep iron galleries along both upper floors, running from the
    panel's edge back toward the cathedral. side: -1 left (in warm shade), +1 right (lit). No gallery posts: an upright
    through a rail makes a cross at this size, so the galleries are level bands of rail, lace and floor."""
    B = 'la_jackson_brick'
    lit = side > 0
    base = 6.0 if lit else 4.2
    warm = 0.8 if lit else 0.2
    f1, f2 = L['floors']
    bend = L['bend']
    xs = range(0, bend + 1) if side < 0 else range(N - 1 - bend, N)
    for x in xs:
        xe = x if side < 0 else N - 1 - x            # mirrored column, 0 at the near end
        for y in range(N):
            r0, z = near_row(L, xe, y)
            u = (z - 1.0) / 0.052 + 0.45             # depth in bays
            bay = u - math.floor(u)
            if r0 < L['roof'] - 3:
                continue
            if r0 < L['roof']:
                # the slate roof's edge with its chimneys
                if L['roof'] - r0 < 2.5 and (r0 > L['roof'] - 1.5 or (bay < 0.3 and int(u) % 2 == 0)):
                    cv.put(x, y, 'la_jackson_slate', 3.0 + (1.0 if lit else 0), 0.4)
                continue
            if r0 < L['bcornice']:
                cv.put(x, y, 'la_jackson_white', 7.0 if lit else 4.6, warm)
                continue
            if r0 > L['ground'] + 1:
                continue
            s = base + 0.5 * pk.vnoise(xe * 2, r0 * 0.6, 2.0, 11 + side) - 0.2 * (z - 1)
            put = None
            # tall windows (French doors) of each storey, one per bay: dark glass with a lighter frame head
            top = L['bcornice'] + 2 if r0 < f1 else (f1 + 2 if r0 < f2 else f2 + 3)
            bot = f1 - 4 if r0 < f1 else (f2 - 4 if r0 < f2 else L['ground'] - 1)
            if top <= r0 <= bot and 0.36 < bay < 0.7:
                put = ('la_dusk', (1.6 if lit else 1.2) + (0.9 if r0 < top + 1.2 else 0), 0.2)
            elif top - 1.2 <= r0 < top and 0.3 < bay < 0.76:
                put = (B, s + 1.4, warm)                                  # the window's lit lintel
            # each gallery: the floor's lit edge, its shadow under it, the top rail, and the lace between, laid
            # part-transparent over the brick
            for fl in (f1, f2):
                if fl - 1 < r0 <= fl:
                    put = ('la_iron', 4.4 if lit else 3.4, 0.2)
                elif fl < r0 <= fl + 1:
                    put = (B, s - 1.6, 0.3)
                elif fl - 4 < r0 <= fl - 3:
                    put = ('la_iron', 3.0 if lit else 2.2, 0.2)
                elif fl - 3 < r0 <= fl - 1:
                    lace = (int(u * 4) + int(r0 - fl)) % 2 == 0
                    if lace:
                        put = ('mix', (B, s - 0.6), ('la_iron', 1.6), 0.7)
            if put is None:
                cv.put(x, y, B, s, warm)
            elif put[0] == 'mix':
                (r1, s1), (r2, s2), al = put[1], put[2], put[3]
                cv.put(x, y, r1, s1, warm)
                cv.im[y, x] = cv.im[y, x] * (1 - al) + ramp(r2, s2) * al
                cv.lit[y, x] = cv.lit[y, x] * (1 - al) + ramp(r2, s2) * al
            else:
                cv.put(x, y, *put)


def paint_flanks(cv, L, art):
    """The low stucco buildings either side of the cathedral (where the side buildings end short of it): an arcade of
    dark arches below, a row of windows above, a slate mansard roof with two small dormers."""
    a0, a1 = L['bend'] + 1, L['fx0'] - 1
    if a1 < a0:
        return
    top, base = L['cornice'] + 1, L['base']
    for (x0, x1, lit) in ((a0, a1, False), (N - 1 - a1, N - 1 - a0, True)):
        for x in range(x0, x1 + 1):
            for y in range(top - 3, base + 1):
                if y < top:
                    if y == top - 3 and (x - x0) % 3 != 1:
                        continue
                    cv.put(x, y, 'la_jackson_slate', 3.0 + (y - top + 3) * 0.6, 0.3)
                    continue
                s = (6.4 if lit else 4.8) - (0.8 if y >= base - 1 else 0)
                r = 'la_jackson_flag'
                k = (x - x0) % 3
                if y >= base - 4 and k != 0 and not (y == base - 4 and k == 2):
                    r, s = 'la_dusk', 1.6
                elif top + 2 <= y <= top + 3 and k == 1:
                    r, s = 'la_dusk', 1.8
                cv.put(x, y, r, s, 0.8 if lit else 0.3)


# ---- palms, banana plants, the garden

# a palm's fronds from its crown: points relative to the crown's centre, drooping, leaflets on the lower side
FRONDS = [
    [(0, 0), (-2, -1), (-4, -1), (-6, 0), (-7, 1)],
    [(0, 0), (2, -1), (4, -1), (6, 0), (7, 2)],
    [(0, 0), (-1, -2), (-2, -3), (-4, -3)],
    [(0, 0), (1, -2), (3, -3), (4, -3)],
    [(0, 0), (-2, 1), (-4, 2), (-5, 4)],
    [(0, 0), (2, 1), (4, 2), (5, 4)],
]


def frond_pts(f, sway):
    """The pixels of a frond, its last two points moved `sway` px sideways."""
    pts = []
    for i, (a, b) in enumerate(zip(f, f[1:])):
        for (x, y) in pk.line(a[0], a[1], b[0], b[1]):
            n = len(f) - 1
            dx = sway if i >= n - 2 and (x, y) != a else 0
            if i == n - 1:
                dx = sway
            pts.append((x + dx, y))
    out = []
    for p in pts:
        if p not in out:
            out.append(p)
    return out


def paint_palm(im, lit_im, L, art, px, foot, cy, sway, lit_side):
    """A palm: a slim trunk leaning a little, a crown of drooping fronds with leaflets hanging under them in clumps."""
    lean = 1 if px < CX else -1
    for y in range(cy + 1, foot + 1):
        t = (foot - y) / max(1, foot - cy)
        x = int(round(px + lean * 1.4 * t * t))
        for (xx, s) in ((x, 4.4 if lit_side else 3.4), (x + 1, 2.6)):
            if 0 <= xx < N:
                c = ramp('la_jackson_wood', s - (0.6 if (y % 3 == 0) else 0))
                im[y, xx] = c
                lit_im[y, xx] = c
    cx = int(round(px + lean * 1.4)) + (1 if lean > 0 else 0)
    for j, f in enumerate(FRONDS):
        sw = sway * (1 if j % 2 == 0 else 1)
        pts = frond_pts(f, sw if j < 2 or j >= 4 else 0)
        for i, (dx, dy) in enumerate(pts):
            x, y = cx + dx, cy + dy
            if 0 <= x < N and 0 <= y < N:
                s = 3.2 + (0.8 if dy < 0 else 0)
                im[y, x] = ramp('la_jackson_leaf', s)
                lit_im[y, x] = ramp('la_jackson_leaf', s + (0.9 if lit_side else 0.4))
            # leaflets on the lower side only, in clumps with gaps
            if i >= 1 and (i % 3) != 2:
                yy = y + 1
                if 0 <= x < N and 0 <= yy < N:
                    s = 2.0 + 0.6 * pk.noise(x, yy, j)
                    im[yy, x] = ramp('la_jackson_leaf', s)
                    lit_im[yy, x] = ramp('la_jackson_leaf', s + 0.4)
    # the crown's heart
    for (dx, dy) in ((0, 0), (1, 0), (0, 1), (1, 1)):
        x, y = cx + dx, cy + dy
        if 0 <= x < N:
            im[y, x] = lit_im[y, x] = ramp('la_jackson_leaf', 1.6)


BANANA = ['..aa....bb.',
          '.aAA..bBB..',
          'aAA..bBB...',
          '.A.ccBB....',
          '...cCCc....',
          '..cCC.CC...',
          '.cC.s...C..',
          '....s......']


def paint_banana(cv, x0, y0, flip=False):
    """A banana plant: broad paddle leaves leaning out from a short stem, a pale midrib side and a darker side."""
    for j, row in enumerate(BANANA):
        for i, ch in enumerate(row[::-1] if flip else row):
            x, y = x0 + i, y0 + j
            if ch in 'abc':
                cv.put(x, y, 'la_jackson_leaf', 3.4 + 0.5 * pk.noise(x, y, 3), 0.6)
            elif ch in 'ABC':
                cv.put(x, y, 'la_jackson_leaf', 5.0 + 0.4 * pk.noise(x, y, 4), 0.8)
            elif ch == 's':
                cv.put(x, y, 'la_jackson_leaf', 2.2, 0.2)


def paint_garden(cv, L, art):
    """Behind the fence: dark shrubs and lawn edge, a round flower bed in the middle (no statue), banana plants."""
    top = L['tips'] - 3
    for y in range(top, L['curb']):
        for x in range(N):
            n = pk.vnoise(x, y, 3.0, 21)
            edge = top + 1.5 * pk.vnoise(x, 0, 4.0, 22) - 0.5
            if y < edge:
                continue
            cv.put(x, y, 'la_jackson_leaf', 1.4 + 1.4 * n + 0.2 * (L['curb'] - y), 0.3)
    # the flower bed: a low round mound in the middle (no statue), flowers dotted over it
    for x in range(int(CX) - 6, int(CX) + 8):
        h = 2 if abs(x + 0.5 - CX) < 4.5 else 1
        for j in range(h):
            y = top - j + 1
            cv.put(x, y, 'la_jackson_leaf', 3.6 - 0.8 * j, 0.4)
            if (x * 3 + j * 5) % 4 == 0:
                cv.put(x, y, 'la_window', 3.2, 0.3)


# ---- the fence

def paint_fence(cv, L, art):
    """The square's black iron fence: upright bars every second column ending in spear tips, a top and bottom rail,
    thicker posts with a round ball on top, on a stone curb. The tip is a separate lighter point above the rail."""
    tips, rail, brail, curb = L['tips'], L['rail'], L['brail'], L['curb']
    posts = [3, 21, 42, 60]
    for x in range(N):
        bar = x % 2 == 0
        if bar:
            cv.put(x, tips, 'la_iron', 5.2, 0.4)
            for y in range(rail, brail + 1):
                cv.put(x, y, 'la_iron', 1.6 + (0.6 if y == rail + 1 else 0))
        cv.put(x, rail, 'la_iron', 3.0, 0.2)
        cv.put(x, brail, 'la_iron', 2.6)
        for y in range(brail + 1, curb + 1):
            cv.put(x, y, 'la_jackson_flag', 2.6 + (0.8 if y == brail + 1 else 0), 0.4)
    for p in posts:
        for y in range(rail - 1, brail + 1):
            cv.put(p, y, 'la_iron', 3.4)
            cv.put(p + 1, y, 'la_iron', 1.4)
        cv.put(p, rail - 2, 'la_iron', 5.0, 0.4)          # the ball on top: 2 px wide over 2 rows
        cv.put(p + 1, rail - 2, 'la_iron', 3.0)
        cv.put(p, rail - 3, 'la_iron', 4.4, 0.4)
        cv.put(p + 1, rail - 3, 'la_iron', 2.8)
        cv.put(p, tips, 'la_iron', 3.4)
        cv.put(p + 1, tips, 'la_iron', 1.4)


def paint_flagstones(cv, L, art):
    """Warm flagstones in courses that widen toward the viewer, each cut at its own places with faint joints."""
    y0 = L['curb'] + 1
    course_rows = []
    y, h = y0, 1
    while y < N:
        course_rows.append((y, min(N - 1, y + h - 1)))
        y += h
        h = min(h + 1, 4)
    for ci, (a, b) in enumerate(course_rows):
        w = 5 + 2 * ci
        off = int(w * pk.noise(ci, 3, 31))
        for yy in range(a, b + 1):
            for x in range(N):
                joint = (x + off) % w == 0 or yy == a
                s = 5.6 + 0.4 * pk.vnoise(x, yy * 2, 4.0, 32) + 0.25 * (yy - y0) / 8
                if joint:
                    s -= 0.7
                cv.put(x, yy, 'la_jackson_flag', s, 0.6)


# ---- easels and figures (sprites written in letters)

def lay(im, rows, legend, x0, y0, flip=False):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in legend:
                x, y = x0 + i, y0 + j
                if 0 <= x < N and 0 <= y < N:
                    c = legend[ch]
                    im[y, x] = col(c) if isinstance(c, str) else c


# an easel seen from the front: a mast above the canvas, the canvas, then three legs: two splayed, one straight back
EASEL = ['...m...',
         '.CCCCC.',
         '.CCDDC.',
         '.EECDD.',
         '.EEEDD.',
         '.wwmww.',
         '.w.m.w.',
         'w..m..w',
         'w..m..w']
EASEL_FACE = ['..m..',
              'CCCDC',
              'EECDD',
              'EEEDD',
              'wwmww',
              'w.m.w',
              'w.m.w']
# canvases: plain patches of colour, three tones each
CANVASES = [('#4C86C8', '#F4C04C', '#2E6A44'),     # blue over gold over green
            ('#E0647A', '#F6D6A0', '#7A3C8C'),
            ('#3A9C9A', '#F08A4A', '#FFE29A'),
            ('#8A44B4', '#F4C04C', '#E0647A')]


def easel_spots(L, art):
    if art:
        return [(2, 0), (14, 1), (42, 2), (54, 3)]
    return [(3, 0), (15, 1), (43, 2), (55, 3)]


def paint_easels(cv, L, art):
    rows = EASEL if art else EASEL_FACE
    for (x0, ci) in easel_spots(L, art):
        c1, c2, c3 = CANVASES[ci]
        leg = {'m': ramp('la_jackson_wood', 4.0), 'w': ramp('la_jackson_wood', 6.6)}
        y0 = L['easel_foot'] - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                x, y = x0 + i, y0 + j
                if ch == 'm':
                    cv.fix(x, y, leg['m'])
                elif ch == 'w':
                    cv.fix(x, y, leg['w'])
                elif ch == 'C':
                    cv.fix(x, y, c1)
                elif ch == 'D':
                    cv.fix(x, y, c2)
                elif ch == 'E':
                    cv.fix(x, y, c3)


# the seated painter, facing right toward her easel: dark hair, a mustard shirt, jeans, a stool; her arm in 3 poses
PAINTER = {
    'rest': ['.HH..',
             '.HF..',
             '.SS..',
             '.SSa.',
             '.JJJJ',
             '.s..J',
             '.s..K'],
    'reach': ['.HH..',
              '.HFaa',
              '.SS..',
              '.SS..',
              '.JJJJ',
              '.s..J',
              '.s..K'],
    'dab': ['.HH...',
            '.HF...',
            '.SSaab',
            '.SS...',
            '.JJJJ.',
            '.s..J.',
            '.s..K.'],
}
PAINTER_COL = {'H': '#2A1618', 'F': '#8A5A3E', 'S': '#D49A2E', 'a': '#8A5A3E', 'b': '#E0647A',
               'J': '#2E3A64', 'K': '#1A1420', 's': '#6E4A34'}
# her strokes: a pose each beat step
PAINT_STORY = ('rest rest reach dab dab reach dab reach rest rest rest reach dab dab dab reach rest rest rest rest '
               'reach dab reach dab dab reach rest rest rest rest rest rest').split()

# the standing painter at the last easel, facing left, palette in hand
STANDER = ['HH.',
           'FH.',
           'SS.',
           'SSp',
           'TT.',
           'TT.',
           'TT.',
           'KK.']
STANDER_COL = {'H': '#3A2420', 'F': '#C08A62', 'S': '#5E8EC8', 'p': '#E2B676', 'T': '#4A3A36', 'K': '#1A1420'}

# the passer-by, facing right: dark hair, a teal shirt, jeans; two walking poses and a standing one
WALKER = {
    0: ['HH.',
        'HF.',
        'SS.',
        'SS.',
        'SS.',
        'JJ.',
        'JJ.',
        'J.J',
        'K.K'],
    1: ['HH.',
        'HF.',
        'SS.',
        'SS.',
        'SS.',
        'JJ.',
        'JJ.',
        'JJ.',
        'KK.'],
    'look': ['.HH',
             '.HF',
             '.SS',
             '.SS',
             '.SS',
             '.JJ',
             '.JJ',
             '.JJ',
             '.KK'],
}
WALKER_COL = {'H': '#1E1416', 'F': '#C68C64', 'S': '#2C9AA0', 'J': '#2A3458', 'K': '#141018'}


def walker_at(s, art):
    """The passer-by's place and pose at beat step s, or None: in from the left at step 2, 3 px a step; stops at the
    third easel 15-21; walks off right."""
    stop = 36 if art else 37
    if s < 2:
        return None
    x = -3 + 3 * (s - 2)
    if x < stop:
        return x, s % 2
    t_stop = 2 + (stop + 3) / 3
    if s < 21:
        return stop, 'look' if s >= math.ceil(t_stop) + 1 else 1
    x = stop + 3 * (s - 20)
    if x > N + 1:
        return None
    return x, s % 2


# ---- pigeons

PIG_GROUND = {
    'up': ['..h.',
           'tbb.',
           '.BB.'],
    'peck': ['....',
             'tbb.',
             '.BBh'],
}
PIG_FLY = {
    'v': ['L....', '.L..L', '..LL.'],          # wings raised: an uneven V
    'arch': ['.LLL.', 'L...L', '.....'],         # wings down: an arch
    'glide': ['.....', 'LLLLL', '.....'],
}
PIG_COL = {'h': '#4A4862', 'b': '#9290AA', 'B': '#6C6A86', 't': '#4E4C66'}
PIG_FLY_COL = '#5A5876'


FLIGHT = 15        # beat steps from a pigeon's lift-off to its landing


def pigeons(art):
    """Each pigeon's home on the flagstones, which way it faces, its lane in the flock (a sideways offset) and its lag
    behind the flock's lead (beat steps). Pigeons in one lane are 2 steps apart, so none flies through a pixel another
    has just left."""
    L = LAYOUT[art]
    r0, r1 = L['pig_rows']
    rows = (r0 - 2, r0, r1 - 2) if art else (r0 - 2, r0 - 1, r1 - 2)
    homes = [(15, 1), (20, 0), (24, 2), (28, 1), (31, 0), (34, 2), (38, 1), (41, 0), (44, 2), (48, 1), (22, 1), (36, 0)]
    out = []
    for i, (x, r) in enumerate(homes[:12]):
        lane = i % 4
        lag = 2 * (i // 4) + 0.7 * lane
        out.append(dict(hx=x, hy=rows[r], face=1 if (i * 5) % 3 else -1, lane=(-6, -2, 2, 6)[lane] * (1 if art else 0.5),
                        lag=lag, start=8 + int(lag), i=i))
    return out


def flock_path(art, u):
    """The flock's centre at u in 0..1 of its wheel: once round the square, starting low on the left."""
    if art:
        cx, cy, rx, ry = 32, 23, 22, 14
    else:
        cx, cy, rx, ry = 32, 39, 19, 5
    th = math.pi * (1.1 + 2.0 * u)
    return cx + rx * math.cos(th), cy + ry * math.sin(th), -math.sin(th), math.cos(th) * ry / rx


def pigeon_at(p, s, art):
    """(x, y, sprite, flip) of a pigeon at beat step s. It lifts at its own start, joins the flock's wheel in its lane
    and drifts down to land home FLIGHT steps later."""
    a = p['start']
    b = a + FLIGHT
    if s < a or s >= b:
        quiet = s < 5 or s >= b + 1
        pose = 'peck' if quiet and p['i'] % 3 == 0 and (s // 2 + p['i']) % 3 == 0 else 'up'
        return p['hx'], p['hy'], ('g', pose), p['face'] < 0
    t = (s - a + (p['lag'] - int(p['lag']))) / FLIGHT
    e = math.sin(math.pi * min(1.0, t)) ** 0.6
    fx, fy, dx, dy = flock_path(art, t)
    n = math.hypot(dx, dy) or 1.0
    fx += -dy / n * p['lane']
    fy += dx / n * p['lane']
    x = p['hx'] * (1 - e) + fx * e
    y = p['hy'] * (1 - e) + fy * e
    if not art:
        y = max(y, 30)
    flip = dx < 0
    if s >= b - 2:
        pose = 'glide'
    else:
        pose = 'v' if (s - a) % 2 == 0 else 'arch'
    return int(round(x)), int(round(y)), ('f', pose), flip


def flock_at(s, art):
    """Every pigeon at beat step s, each flying one moved up or down in 3 px steps until its sprite keeps a pixel
    clear of those already placed: two birds touching read as one odd shape (an X, a long bar)."""
    placed, out = [], []
    for p in pigeons(art):
        x, y, sp, fl = pigeon_at(p, s, art)
        if sp[0] == 'f':
            for dy in (0, 3, -3, 6, -6):
                yy = y + dy
                if not art and yy < 30:
                    continue
                if all(abs(x - qx) > 5 or abs(yy - qy) > 3 for (qx, qy) in placed):
                    y = yy
                    break
            placed.append((x, y))
        out.append((x, y, sp, fl))
    return out


def lay_pigeon(im, x, y, sprite, flip):
    kind, pose = sprite
    if kind == 'g':
        lay(im, PIG_GROUND[pose], PIG_COL, x - 1, y, flip)
    else:
        lay(im, PIG_FLY[pose], {'L': PIG_FLY_COL}, x - 2, y - 1, flip)


# ---- the story

def sun_level(s):
    """The low sun warms the cathedral a little: up from step 8, full 13-20, eased off by 27."""
    return pk.hold(s, STEPS, (8, 13), (20, 27))


def sway_at(s):
    """The palm fronds' sway: tips 1 px over for a few steps, twice a loop."""
    return 1 if (6 <= s < 11) or (19 <= s < 24) else 0


_STATIC = {}


def static(art, sway):
    key = (art, sway)
    if key in _STATIC:
        return _STATIC[key]
    L = LAYOUT[art]
    cv = Canvas()
    paint_sky(cv, L, art)
    paint_cathedral(cv, L, art)
    paint_building(cv, L, art, -1)
    paint_building(cv, L, art, +1)
    paint_flanks(cv, L, art)
    im, lit = cv.im, cv.lit
    for (px, foot, cy) in L['palms']:
        paint_palm(im, lit, L, art, px, foot, cy, sway if px < CX else -sway, px > CX)
    paint_banana(cv, 3, L['tips'] - 8)
    paint_banana(cv, 50, L['tips'] - 8, flip=True)
    paint_garden(cv, L, art)
    paint_fence(cv, L, art)
    paint_flagstones(cv, L, art)
    paint_easels(cv, L, art)
    _STATIC[key] = (cv.im.copy(), cv.lit.copy())
    return _STATIC[key]


def sun_mask(art):
    m = np.ones((N, N))
    if not art:
        for y in range(N):
            for x in range(N):
                if y <= 28:
                    side = max(10 - x, x - 54) / 4.0
                    m[y, x] = min(1.0, max(0.0, side))
                elif y <= 32 and 10 <= x <= 54:
                    m[y, x] = (y - 28) / 4.0
    return m


def frame(k, art):
    L = LAYOUT[art]
    s = beat(k)
    base, lit = static(art, sway_at(s))
    sun = sun_level(s)
    im = base + (lit - base) * (sun * sun_mask(art))[..., None]
    im = im.copy()
    # figures behind the walker: the painters, then the pigeons, then the passer-by in front
    ex = easel_spots(L, art)
    px = ex[1][0] - 5
    lay(im, PAINTER[PAINT_STORY[s]], PAINTER_COL, px, L['easel_foot'] - 6)
    sx = ex[3][0] + (6 if art else 5)
    lay(im, STANDER, STANDER_COL, min(sx, N - 3), L['easel_foot'] - 7, flip=True)
    birds = flock_at(s, art)
    for (x, y, sp, fl) in sorted(birds, key=lambda b: b[1]):
        lay_pigeon(im, x, y, sp, fl)
    w = walker_at(s, art)
    if w:
        x, pose = w
        lay(im, WALKER[pose], WALKER_COL, x, L['walk_foot'] - 8)
    return np.clip(im, 0, 255)


_FILM = {}


def film(art):
    if art in _FILM:
        return _FILM[art]
    out = np.stack([frame(k, art) for k in range(FRAMES)])
    _FILM[art] = out
    return out


def paint(v):
    frames = film(v.art).round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'square')


def look(keys=(0, 9, 12, 15, 18, 21, 24, 30)):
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
    sky = static(False, 0)[0]
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'afternoon': [(y, hexc(sky[y, 32])) for y in range(0, 28, 3)]})
    pk.finish(problems, code)
