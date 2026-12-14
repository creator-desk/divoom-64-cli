"""beignets: Beignets, a design of the Louisiana series.

The picture. A small round marble table on a French Quarter sidewalk in warm morning sun, seen from a seat at it,
large across the lower half. On a pale blue plate three square, puffy beignets lie piled, two side by side and one
leaning on them, golden-brown where the fried sides show and buried under drifts of powdered sugar that spill over
their edges on to the plate and the marble. Beside them a thick white cup of café au lait with a pale froth top
stands on its saucer, steam rising off it, and a folded paper napkin lies at the table's front. A wrought-iron café
chair's curly back shows behind the table on the left. Behind, softly out of focus and paler: the street, and across
it a peach stucco house with a tall door behind green louvred shutters, an iron-lace balcony along the top with a
fern hanging under it, a banana plant in a pot behind the cup, and passers-by as soft shapes. No café's name, colours or
awning, no lettering.

Something alive. A house sparrow, 8 px long, a warm brown back with a dark wing bar, a pale buff breast and a grey cap, flutters in from the left on to the table's
edge, looks round, hops nearer, pecks twice at a few grains of sugar, hops along, looks up as a breath of breeze
lifts a faint puff of sugar off the top beignet, and flutters off to the left. The puff drifts right and settles on
the marble. Steam curls off the cup all the while, and leafy sun-dapples slide slowly over the table.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): every mover changes on two
frames of three and holds on the third. Frame 0: the beignets and the coffee, steam rising, no bird.

How it is drawn. The street behind is painted in ramp steps, then softened (a 1-2-1 blur) and mixed toward a warm
morning haze, so it sits back. The beignets are solids in the table's plane: a rounded square footprint, its top
domed and drifted with sugar, its fried sides lit from the left, drawn by splatting points with a depth key so the
pile overlaps itself properly. The sparrow is a set of hand-drawn sprites at whole pixels, never rotated, mirrored
for its way out.

The face. The clock and the date sit on the house's still, pale stucco wall. The table and the beignets lie below
row 28; the steam leans right and rises above row 28 only in the right-hand side columns; nothing changes at
x 10-54 above row 28.

The shared la_ ramps are the Louisiana series' (from french_quarter_rain.py); the la_beignet_ ramps are this
picture's own (stucco, shutters, fern and plant, flagstones, marble, dough, sugar, plate, china, coffee).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'beignets'
FRAMES, SPEED = 48, 200
META = {"title": "Beignets", "category": "everyday",
        "description": "Three beignets under drifts of powdered sugar and a café au lait on a marble sidewalk table "
                       "in the French Quarter, while a sparrow hops up for crumbs. #neworleans #beignets #pixelart"}
TEXT = pk.TEXT

pk.register_ramps({
    # the Louisiana series' light (shared with french_quarter_rain.py)
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    # this picture's own
    'la_beignet_stucco': pk.make_ramp(['#3E2238', '#7A4450', '#C07A6C', '#EAA88A', '#FFCCAA', '#FFEAD4']),
    'la_beignet_shutter': pk.make_ramp(['#0A1C1C', '#123628', '#1E5236', '#2E6E44', '#4C8C56', '#80B078']),
    'la_beignet_leaf': pk.make_ramp(['#0C2018', '#164020', '#286428', '#468C30', '#7CB444', '#BEDC7C']),
    'la_beignet_pot': pk.make_ramp(['#3A1820', '#6E2E2C', '#A84C38', '#D2744C', '#F0A070', '#FFD0A8']),
    'la_beignet_flag': pk.make_ramp(['#3A2E44', '#5E5064', '#8A7A84', '#B6A49E', '#DCC8B4', '#FAEAD2']),
    'la_beignet_marble': pk.make_ramp(['#5C5078', '#8E84A4', '#BEB4C4', '#E2D8D8', '#F6ECE0', '#FFFAF0']),
    'la_beignet_dough': pk.make_ramp(['#3E1C16', '#7A3C1E', '#B06428', '#D88E38', '#F0B85C', '#FFE09A']),
    'la_beignet_sugar': pk.make_ramp(['#8A7EA6', '#B0A6C4', '#D6CEDE', '#F0EAEA', '#FFFBF2', '#FFFFFC']),
    'la_beignet_plate': pk.make_ramp(['#2C3A6C', '#4A62A0', '#7C98C8', '#A8C0DC', '#D0E0EC', '#F0F6F6']),
    'la_beignet_china': pk.make_ramp(['#6C6488', '#9C94B4', '#C8C0D4', '#EAE2E4', '#FBF5EC', '#FFFFF8']),
    'la_beignet_cafe': pk.make_ramp(['#3A1E16', '#6A3A24', '#9C6038', '#C8935E', '#E8C08E', '#FAE4C0']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- the street behind, out of focus

FAR_WALK = 33      # the far sidewalk's first row (the house's foot is the row above)
STREET = 36        # the street's first row

FERN = ['..dd..',
        '.abba.',
        'abbbba',
        'bcbbcb',
        'c.cb.c',
        '...c..']


def backdrop(art):
    """The house across the street, the far sidewalk and the street, painted crisp, then softened and hazed."""
    im = np.zeros((N, N, 3))
    yy, xx = np.mgrid[0:N, 0:N]
    # the stucco: sunlit, a little brighter up and to the left, the balcony's soft shadow along the top
    for y in range(N):
        for x in range(N):
            s = 7.6 + 0.35 * (pk.vnoise(x, y, 5.0, 3) - 0.5) - 0.012 * x + 0.01 * (20 - y)
            if y <= 5:
                s -= 1.6 * smoothstep((5.5 - y) / 3.0)
            im[y, x] = ramp('la_beignet_stucco', s)
    # the balcony: lace over the wall's top rows, the floor's lit edge, shade-toned brackets
    btm = 8 if art else 2
    for x in range(N):
        for y in range(0, btm):
            if art and y < btm - 4:
                continue
            p = (x + (y % 2) * 2) % 4
            if y == btm - 4 and art:
                im[y, x] = ramp('la_iron', 3.2)                  # the top rail
            elif p in (0, 1) or y == btm - 1:
                im[y, x] = im[y, x] * 0.35 + ramp('la_iron', 2.2) * 0.65
        im[btm, x] = ramp('la_iron', 4.6)
        im[btm + 1, x] = ramp('la_beignet_stucco', 5.4)
        im[btm + 2, x] = ramp('la_beignet_stucco', 6.4)
    if art:
        for y in range(0, btm - 4):                             # the upper storey's wall above the rail
            for x in range(N):
                im[y, x] = ramp('la_beignet_stucco', 6.0 + 0.3 * pk.vnoise(x, y, 4.0, 9))
    for bx in range(4, N, 11):
        im[btm + 1, bx] = ramp('la_beignet_stucco', 4.2)
        im[btm + 2, bx + 1] = ramp('la_beignet_stucco', 5.0)
    # a fern hanging under the balcony, left of the clock
    fx = 12
    for j, row in enumerate(FERN):
        for i, ch in enumerate(row):
            x, y = fx - 2 + i, btm + 1 + j
            if ch == 'a':
                im[y, x] = ramp('la_beignet_leaf', 4.6 + 0.5 * pk.noise(x, y, 1))
            elif ch == 'b':
                im[y, x] = ramp('la_beignet_leaf', 3.2 + 0.6 * pk.noise(x, y, 2))
            elif ch == 'c':
                im[y, x] = ramp('la_beignet_leaf', 2.0 + 0.5 * pk.noise(x, y, 3))
            elif ch == 'd':
                im[y, x] = ramp('la_beignet_pot', 2.0)
    # the door on the left: a moulding, a fanlight, and closed louvred shutters in bottle green
    dx0, dx1, dtop = 1, 9, 14
    for y in range(dtop - 1, FAR_WALK):
        for x in range(dx0 - 1, dx1 + 2):
            if x in (dx0 - 1, dx1 + 1) or y == dtop - 1:
                im[y, x] = ramp('la_beignet_stucco', 8.4 if x != dx1 + 1 else 5.6)
            elif y < dtop + 3:
                im[y, x] = ramp('la_sky', 6.4 + (0.8 if x < 4 else 0))         # the fanlight holds the pale sky
            elif y == dtop + 3:
                im[y, x] = ramp('la_beignet_stucco', 8.2)
            else:
                r = y - dtop - 4
                s = 3.0 + (1.0 if r % 2 == 0 else 0) + (0.4 if x < 5 else -0.2)
                im[y, x] = ramp('la_beignet_shutter', s)
    if art:
        # a tall window in the middle, one shutter folded back, the room dark behind
        wx0, wx1, wtop = 28, 35, 16
        for y in range(wtop - 1, 31):
            for x in range(wx0 - 2, wx1 + 3):
                if x in (wx0 - 2, wx1 + 2) or y == wtop - 1:
                    im[y, x] = ramp('la_beignet_stucco', 8.4 if x != wx1 + 2 else 5.6)
                elif x == wx0 - 1:
                    im[y, x] = ramp('la_beignet_shutter', 3.6 + (0.9 if (y - wtop) % 2 == 0 else 0))
                elif x <= wx0 + 3:
                    im[y, x] = ramp('la_beignet_shutter', 3.0 + (1.0 if (y - wtop) % 2 == 0 else 0))
                else:
                    im[y, x] = col('#2A2440') * (1 - 0.03 * (y - wtop)) + col('#6A4A50') * 0.03 * (y - wtop)
    # the banana plant in its pot, on the right: long broad leaves arching out from a stem
    px0, px1, ptop = 51, 60, 26
    for y in range(ptop, FAR_WALK):
        w = 0 if y < ptop + 1 else 1
        for x in range(px0 + w, px1 + 1 - w):
            im[y, x] = ramp('la_beignet_pot', 6.0 - 0.35 * (x - px0) - (1.4 if y == ptop else 0))
    for y in range(17, ptop):
        im[y, 55] = ramp('la_beignet_leaf', 3.6)
        im[y, 56] = ramp('la_beignet_leaf', 2.6)
    leaves = [  # (start x, start y, end x, end y, bulge, half-width)
        (55, 19, 47, 9, -3, 2.2), (56, 18, 62, 2, -2, 2.4), (55, 21, 46, 25, -3, 2.0),
        (56, 20, 67, 14, -3, 2.4), (55, 17, 51, 1, 2, 2.0), (56, 23, 66, 29, -2, 2.0),
        (55, 22, 49, 16, -2, 2.0)]
    for i, (sx, sy, ex, ey, bulge, hw) in enumerate(leaves):
        for t in np.linspace(0, 1, 60):
            cx = sx + (ex - sx) * t
            cy = sy + (ey - sy) * t + bulge * 4 * t * (1 - t)
            w = hw * (0.6 + 1.6 * t * (1 - t) * 2) * (1 - 0.6 * t ** 3)
            nx, ny = -(ey - sy), (ex - sx)
            ln = math.hypot(nx, ny)
            nx, ny = nx / ln, ny / ln
            for o in np.linspace(-w, w, 9):
                x, y = int(round(cx + nx * o)), int(round(cy + ny * o))
                if 0 <= x < N and 0 <= y < N:
                    split = pk.noise(int(t * 14), i, 7) < 0.3 and o * (1 if ny > 0 else -1) > 0.3 * w
                    if split:
                        continue
                    lit = 0.9 if o * ny < 0 else 0.0
                    im[y, x] = ramp('la_beignet_leaf', 3.4 + lit + 0.8 * t - (0.9 if abs(o) < 0.4 else 0))
    # the house's foot, the far sidewalk and the street
    for x in range(N):
        im[FAR_WALK - 1, x] = ramp('la_beignet_stucco', 5.0)
        for y in range(FAR_WALK, STREET):
            im[y, x] = ramp('la_beignet_flag', 6.2 - 0.4 * (y - FAR_WALK) + 0.3 * pk.noise(x // 4, y, 5))
        for y in range(STREET, N):
            im[y, x] = ramp('la_beignet_flag', 3.6 + 0.4 * pk.vnoise(x, y * 2, 3.0, 6) + 0.1 * (y - STREET))
    # two passers-by on the far sidewalk, as soft shapes: a gold shirt and a lilac dress
    for (x0, shirt, legs) in ((14, '#E8B04A', '#3C3858'), (40, '#B48CC8', '#B48CC8')) if art else ((14, '#E8B04A', '#3C3858'),):
        for y in range(24, FAR_WALK + 1):
            for dx in (0, 1, 2):
                x = x0 + dx
                if y <= 25:
                    if dx < 2:
                        im[y, x] = col('#5A3A30') if y == 24 else col('#B07858')
                elif y <= 29:
                    im[y, x] = col(shirt) * (0.85 if dx == 2 else 1.0)
                elif dx < 2 or legs == shirt:
                    im[y, x] = col(legs) * (0.85 if dx else 1.0)
    # out of focus: a 1-2-1 blur, mixed toward the morning's warm haze
    soft = im.copy()
    for axis in (0, 1):
        soft = (np.roll(soft, 1, axis) + 2 * soft + np.roll(soft, -1, axis)) / 4
    soft[0], soft[-1], soft[:, 0], soft[:, -1] = im[0], im[-1], im[:, 0], im[:, -1]
    out = im * 0.35 + soft * 0.65
    haze = col('#FFE6C4')
    out = out + (haze - out) * 0.18
    return out


# ---- the table, the plate, the beignets, the cup

TABLE = (32.0, 51.5, 37.0, 10.6)     # centre x, centre y, half-width, half-height of the marble top
PLATE = (25.0, 44.5, 22.5, 7.8)
CUP = (55.0, 36.0)                  # the centre of the cup's rim
LIGHT = np.array([-0.55, 0.35, 0.76])   # from the upper left, a little in front
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def in_ellipse(x, y, e, grow=0.0):
    cx, cy, rx, ry = e
    return ((x + 0.5 - cx) / (rx + grow)) ** 2 + ((y + 0.5 - cy) / (ry + grow)) ** 2 <= 1.0


def paint_table(im, mask):
    """The marble top with soft grey veins, its rounded edge, the iron pedestal and the sidewalk under it."""
    cx, cy, rx, ry = TABLE
    for y in range(N):
        for x in range(N):
            if y >= 56 and not in_ellipse(x, y, TABLE):
                # the near sidewalk in the table's shade
                im[y, x] = ramp('la_beignet_flag', 2.6 + 0.4 * pk.vnoise(x, y * 2, 4.0, 21))
                mask[y, x] = 1
    for y in range(N):
        for x in range(N):
            edge = in_ellipse(x, y - 2, TABLE) and not in_ellipse(x, y, TABLE)
            if in_ellipse(x, y, TABLE):
                d = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
                vein = pk.vnoise(x * 0.8 + y * 1.6, y * 0.6, 3.0, 23)
                s = 7.1 - 0.9 * (x + 0.5 - cx) / rx * 0.6 - 0.6 * d + 0.4 * (pk.vnoise(x, y * 2, 6.0, 24) - 0.5)
                if 0.47 < vein < 0.53:
                    s -= 1.0
                im[y, x] = ramp('la_beignet_marble', s)
                mask[y, x] = 2
            elif edge:
                below = not in_ellipse(x, y - 1, TABLE)
                im[y, x] = ramp('la_beignet_marble', (4.4 if below else 6.2) - 0.8 * max(0, (x - cx) / rx))
                mask[y, x] = 3
    for y in range(56, N):                                   # the pedestal
        for x in range(29, 34):
            if mask[y, x] == 1:
                im[y, x] = ramp('la_iron', 2.6 + (1.4 if x == 30 else 0) - (0.8 if x == 33 else 0))


def paint_chair(im):
    """The curly back of a wrought-iron café chair behind the table on the left."""
    pts = []
    # a hoop: two uprights and a rounded top, and two slender bars inside it meeting the top (no rail across)
    for y in range(31, 45):
        pts += [(1, y), (11, y)]
    for t in np.linspace(math.pi, 2 * math.pi, 40):
        pts.append((int(round(6 + 5 * math.cos(t))), int(round(31 + 4 * math.sin(t)))))
    for y in range(28, 45):
        pts += [(4, y), (8, y)] if y >= 29 else []
    for (x, y) in set(pts):
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = ramp('la_iron', 2.6 + (1.4 if x in (1, 4) else 0))


def plate_paint(im):
    """A pale blue plate: its rim, a slightly darker well, the thickness along its front."""
    cx, cy, rx, ry = PLATE
    for y in range(N):
        for x in range(N):
            if in_ellipse(x, y - 1, PLATE) and not in_ellipse(x, y, PLATE):
                im[y, x] = ramp('la_beignet_plate', 3.6 - 0.6 * max(0, (x - cx) / rx))
            elif in_ellipse(x, y, PLATE):
                rim = not in_ellipse(x, y, PLATE, grow=-2.0)
                s = (7.6 if rim else 6.6) - 0.8 * (x + 0.5 - cx) / rx
                if rim and not in_ellipse(x, y + 1, PLATE, grow=-1.2) and y < cy:
                    s += 0.5
                im[y, x] = ramp('la_beignet_plate', s)


# three beignets on the plate: (u, v) of the footprint's centre in the plate's plane, half-side, turn (deg), base
# height, thickness, how deep their sugar lies
BEIGNETS = [
    (-9.2, -3.8, 8.2, 16, 0.0, 5.0, 0.8),
    (9.0, -2.8, 8.0, -14, 0.0, 5.2, 0.8),
    (-0.5, 2.8, 8.4, 5, 4.2, 5.4, 1.0),
]
TILT = [0.0, 0.0, -0.12]    # how the base rises toward the back, per unit of v: the top one leans forward on the two
SQUASH = 0.42


def beignet_points():
    """Every visible surface point of the pile: (screen x, screen y, depth key, colour), the top surface domed and
    drifted with sugar, the sides fried golden-brown, lit from the left."""
    cx, cy = PLATE[0], PLATE[1]
    pts = []
    for bi, (u0, v0, a, rot, hb, H, sug) in enumerate(BEIGNETS):
        th = math.radians(rot)
        c, s = math.cos(th), math.sin(th)
        for u in np.arange(-a * 1.3, a * 1.3, 0.2):
            for v in np.arange(-a * 1.3, a * 1.3, 0.2):
                p, q = c * u + s * v, -s * u + c * v
                ang = math.atan2(q, p)
                ae = a * (1 + 0.07 * math.sin(3 * ang + bi) + 0.05 * math.sin(5 * ang + 2 * bi))
                f = (abs(p) / ae) ** 3.2 + (abs(q) / ae) ** 3.2
                if f > 1:
                    continue
                inner = math.sqrt(max(0.0, 1 - f))
                h0 = hb + TILT[bi] * v
                top = h0 + H * (0.5 + 0.5 * inner ** 0.6)
                # the sugar: a drift heaped in the middle, thinning and breaking up toward the edge
                n = pk.vnoise(u * 1.4 + 9 * bi, v * 1.4, 2.2, 31 + bi)
                sd = sug * (1.4 * inner - 0.35 + 0.7 * (n - 0.5))
                top_s = top + max(0.0, sd) * 1.4
                X = cx + u0 + u
                base_y = cy + SQUASH * (v0 + v)
                # the top surface's normal, from the dome's slope
                eps = 0.25

                def ht(uu, vv):
                    pp, qq = c * uu + s * vv, -s * uu + c * vv
                    ff = (abs(pp) / a) ** 3.2 + (abs(qq) / a) ** 3.2
                    ii = math.sqrt(max(0.0, 1 - min(ff, 1.0)))
                    nn = pk.vnoise(uu * 1.4 + 9 * bi, vv * 1.4, 2.2, 31 + bi)
                    dd = sug * (1.4 * ii - 0.35 + 0.7 * (nn - 0.5))
                    return H * (0.5 + 0.5 * ii ** 0.6) + max(0.0, dd) * 1.4
                gu = (ht(u + eps, v) - ht(u - eps, v)) / (2 * eps)
                gv = (ht(u, v + eps) - ht(u, v - eps)) / (2 * eps) + TILT[bi]
                nrm = np.array([-gu, -gv, 1.0])
                nrm /= np.linalg.norm(nrm)
                lit = float(np.dot(nrm, LIGHT))
                if sd > 0.12:
                    grain = pk.vnoise(u * 2.2 + 5 * bi, v * 2.2, 1.4, 60 + bi) - 0.5
                    colour = ramp('la_beignet_sugar', 2.0 + 3.6 * lit + 0.6 * min(1.0, sd) + 1.4 * grain)
                elif sd > -0.05:
                    t = (sd + 0.05) / 0.17                       # a dusting over the dough
                    colour = ramp('la_beignet_dough', 3.4 + 2.6 * lit) * (1 - 0.6 * t) + \
                        ramp('la_beignet_sugar', 2.0 + 3.0 * lit) * 0.6 * t
                else:
                    colour = ramp('la_beignet_dough', 3.2 + 2.8 * lit)
                pts.append((X, base_y - top_s, (v0 + v) + 0.42 * top_s + 0.001, colour))
                # the fried side, a column from the base to the top's rim, at the footprint's edge
                if f > 0.55:
                    gp = 3.2 * abs(p) ** 2.2 * math.copysign(1, p) / ae ** 3.2
                    gq = 3.2 * abs(q) ** 2.2 * math.copysign(1, q) / ae ** 3.2
                    nu, nv = c * gp - s * gq, s * gp + c * gq
                    ln = math.hypot(nu, nv) or 1.0
                    side = np.array([nu / ln, nv / ln, 0.25])
                    side /= np.linalg.norm(side)
                    sl = float(np.dot(side, LIGHT))
                    for h in np.arange(h0, top, 0.25):
                        z = (h - h0) / max(0.1, top - h0)
                        st = 2.2 + 2.6 * sl + 1.2 * z - (0.8 if z < 0.2 else 0)
                        st += 0.5 * (pk.vnoise(u * 2 + h * 3, v * 2, 1.5, 40 + bi) - 0.5)
                        sc = ramp('la_beignet_dough', st)
                        lip = pk.vnoise(ang * 5.0 + 7 * bi, 0, 1.0, 50)
                        if z > 1.0 - 0.45 * smoothstep((lip - 0.5) / 0.2):
                            sc = ramp('la_beignet_sugar', 2.6 + 2.4 * sl)       # the drift spilling over the rim
                        pts.append((X, base_y - h, (v0 + v) + 0.42 * h, sc))
    return pts


def paint_beignets(im):
    key = np.full((N, N), -1e9)
    for (x, y, k, c) in beignet_points():
        xi, yi = int(math.floor(x)), int(math.floor(y))
        if 0 <= xi < N and 0 <= yi < N and k > key[yi, xi]:
            key[yi, xi] = k
            im[yi, xi] = c
    pile = key > -1e9
    # where a nearer beignet stands over a farther one, the farther one's pixels along the edge fall in its shade:
    # each beignet reads as its own
    out = im.copy()
    for y in range(N):
        for x in range(N):
            if not pile[y, x]:
                continue
            for (dx, dy) in ((0, 1), (1, 0), (-1, 0), (0, -1)):
                xx, yy = x + dx, y + dy
                if 0 <= xx < N and 0 <= yy < N and pile[yy, xx] and key[yy, xx] - key[y, x] > 2.5:
                    out[y, x] = im[y, x] * 0.55 + ramp('la_beignet_dough', 0.6) * 0.45
                    break
    im[:] = out
    return pile


def paint_cup(im):
    """A thick white cup of café au lait on its saucer: the froth top in a rim, the body lit from the left, a loop
    handle on the right, the saucer's ellipse, and the cup's shadow on the marble to the right."""
    cx, ry = CUP
    sx, sy = cx, 46.6
    # the shadow on the marble
    for y in range(N):
        for x in range(N):
            if in_ellipse(x, y, (sx + 6.5, sy + 1.6, 8.5, 2.6)) and in_ellipse(x, y, TABLE):
                im[y, x] = im[y, x] * 0.82 + ramp('la_beignet_marble', 4.0) * 0.18
    # the saucer
    for y in range(N):
        for x in range(N):
            if in_ellipse(x, y - 1, (sx, sy, 9.5, 2.6)) and not in_ellipse(x, y, (sx, sy, 9.5, 2.6)):
                im[y, x] = ramp('la_beignet_china', 4.4 - 0.8 * (x - sx) / 9.5)
            elif in_ellipse(x, y, (sx, sy, 9.5, 2.6)):
                im[y, x] = ramp('la_beignet_china', 7.6 - 1.2 * (x + 0.5 - sx) / 9.5)
    # the body: rows 37..46, a little narrower at the foot
    top, foot = 37, 46
    for y in range(top, foot + 1):
        t = (y - top) / (foot - top)
        hw = 6.0 - 1.2 * t ** 2
        for x in range(N):
            dx = (x + 0.5 - cx) / hw
            if abs(dx) <= 1:
                s = 7.8 - 2.6 * dx - 1.6 * dx ** 4 + (0.6 if dx < -0.55 and dx > -0.85 else 0) - 0.6 * t
                im[y, x] = ramp('la_beignet_china', s)
    # the handle: a loop on the right, the marble seen through it
    for (x, y, s) in ((57, 38, 4.6), (58, 38, 4.8), (59, 39, 4.4), (59, 40, 4.0), (59, 41, 3.8), (58, 42, 3.6),
                      (57, 42, 3.4)):
        im[y, x + int(cx) - 51] = ramp('la_beignet_china', s)
    # the rim and the froth
    for y in range(33, 40):
        for x in range(N):
            if in_ellipse(x, y, (cx, ry + 0.5, 6.2, 2.2)):
                inner = in_ellipse(x, y, (cx, ry + 0.6, 5.0, 1.5))
                if inner:
                    d = ((x + 0.5 - cx) / 5.0) ** 2 + ((y + 0.5 - ry - 0.6) / 1.5) ** 2
                    s = 4.6 - 1.4 * d + 0.4 * pk.noise(x, y, 61) - 0.3 * (x - cx) / 5
                    im[y, x] = ramp('la_beignet_cafe', s)
                else:
                    im[y, x] = ramp('la_beignet_china', 8.6 - 1.4 * (x + 0.5 - cx) / 6.2)


def napkin(im):
    """A folded paper napkin at the table's front, a little turned, its fold a shade darker."""
    poly = [(42.5, 52.4), (53.5, 51.0), (55.2, 56.0), (44.2, 57.6)]

    def inside(px, py):
        sgn = None
        for i in range(4):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % 4]
            c = (x2 - x1) * (py - y1) - (y2 - y1) * (px - x1)
            if sgn is None:
                sgn = c > 0
            elif (c > 0) != sgn:
                return False
        return True
    for y in range(N):
        for x in range(N):
            if inside(x + 0.5, y + 0.5):
                fold = abs((x + 0.5 - 43.4) * 0.12 - (y + 0.5 - 52.0) * 0.98 - 2.4) < 0.6
                s = 8.8 - 0.06 * (x - 42) - (1.8 if fold else 0) - (0.9 if y + 0.5 > 55.2 + 0.1 * (x - 43) else 0)
                im[y, x] = ramp('la_beignet_china', s)
            elif inside(x + 0.5, y - 0.5) and not inside(x + 0.5, y + 0.5):
                im[y, x] = im[y, x] * 0.45 + ramp('la_beignet_marble', 3.0) * 0.55


def sugar_dust(im, pile):
    """Sugar spilled on the plate and the marble: soft drifts by the pile and a few grains, pale on the cool shade."""
    cx, cy = PLATE[0], PLATE[1]
    for y in range(36, 58):
        for x in range(2, 46):
            if pile[y, x]:
                continue
            d = math.hypot((x + 0.5 - cx) / 15.0, (y + 0.5 - cy - 1.0) / 5.0)
            n = pk.vnoise(x * 1.3, y * 2.0, 2.0, 71)
            a = max(0.0, 1.05 - 0.75 * d) * smoothstep((n - 0.35) / 0.3) * 0.7
            if a > 0.05:
                im[y, x] = im[y, x] + (ramp('la_beignet_sugar', 5.0) - im[y, x]) * min(0.75, a)
    # a light dusting all over the marble, in soft patches
    for y in range(38, 60):
        for x in range(N):
            if pile[y, x] or not in_ellipse(x, y, TABLE) or in_ellipse(x, y, PLATE, 0.5):
                continue
            n = pk.vnoise(x * 0.9, y * 1.8, 3.0, 75)
            a = 0.35 * smoothstep((n - 0.62) / 0.2)
            if a > 0.03:
                im[y, x] = im[y, x] + (ramp('la_beignet_sugar', 5.2) - im[y, x]) * a
    # the grains the sparrow pecks at, by the table's front left
    for (x, y, a) in ((12, 57, 0.7), (13, 58, 0.55), (10, 58, 0.45), (16, 57, 0.45), (18, 58, 0.35)):
        im[y, x] = im[y, x] + (ramp('la_beignet_sugar', 5.6) - im[y, x]) * a


def pile_shadow(im):
    """The pile's shadow on the plate, cast to the right."""
    for y in range(N):
        for x in range(N):
            if in_ellipse(x, y, (PLATE[0] + 6.0, PLATE[1] + 1.2, 13.0, 4.2)) and in_ellipse(x, y, PLATE, -0.5):
                im[y, x] = im[y, x] * 0.8 + ramp('la_beignet_plate', 2.2) * 0.2


_STATIC = {}


def gold_of(c):
    """What a colour turns to in the sun's warm light."""
    return np.clip(c * np.array([1.12, 1.03, 0.84]) + np.array([20, 10, -2]), 0, 255)


def static(art):
    if art in _STATIC:
        return _STATIC[art]
    im = backdrop(art)
    mask = np.zeros((N, N), int)
    paint_chair(im)
    paint_table(im, mask)
    plate_paint(im)
    pile_shadow(im)
    paint_cup(im)
    napkin(im)
    pile = paint_beignets(im)
    sugar_dust(im, pile)
    # the morning sun warms everything on the table toward gold
    for y in range(26, N):
        for x in range(N):
            if mask[y, x] in (2, 3) or pile[y, x] or (44 <= x <= 61 and 32 <= y <= 50):
                im[y, x] = im[y, x] + (gold_of(im[y, x]) - im[y, x]) * 0.35
    _STATIC[art] = (im, mask, pile)
    return _STATIC[art]


# ---- the sparrow: hand-drawn sprites, facing right, mirrored to face left

SPARROW = {
    'stand': ['....ggg.',
              't..cgwwy',
              'tbbBbwp.',
              '.bbBppp.',
              '..PPPP..',
              '...l.l..'],
    'look':  ['...ggg..',
              't.ywwgc.',
              'tbbBbpp.',
              '.bbBppp.',
              '..PPPP..',
              '...l.l..'],
    'peck':  ['........',
              't.......',
              'tbbBbbg.',
              '.bbBbcgg',
              '..PPPpwy',
              '...l.l..'],
    'hop':   ['....ggg.',
              't..cgwwy',
              'tbbBbwp.',
              '.bbBppp.',
              '..PPPP..',
              '........'],
    'up':    ['..BB....',
              '...bb.gg',
              'tt.bbcwy',
              '.tbbppp.',
              '...PPP..',
              '........'],
    'down':  ['........',
              '.....ggg',
              'tt.bbcwy',
              'BBBbbpp.',
              '..bPPP..',
              '........'],
}
SPARROW_COL = {'g': '#7E7E8E', 'c': '#9C5A34', 'w': '#F2ECE0', 'y': '#E0CCA0', 'b': '#9C6C40', 'B': '#5C3C24',
               't': '#7A5634', 'p': '#CBBCA6', 'P': '#B2A28E', 'l': '#8A6E5C'}
# the sparrow's visit, a pose a beat step: (pose, x, foot row, facing right). It keeps to the bare marble at the
# table's front left, clear of the plate's rim
VISIT = {5: ('up', -7, 54, True), 6: ('down', -4, 56, True), 7: ('stand', -1, 57, True), 8: ('look', -1, 57, True),
         9: ('stand', -1, 57, True), 10: ('hop', 1, 56, True), 11: ('stand', 3, 57, True), 12: ('peck', 3, 57, True),
         13: ('stand', 3, 57, True), 14: ('peck', 3, 57, True), 15: ('stand', 3, 57, True),
         16: ('hop', 4, 56, True), 17: ('stand', 5, 57, True), 18: ('look', 5, 57, True),
         19: ('up', 3, 55, False), 20: ('down', -1, 54, False), 21: ('up', -5, 53, False), 22: ('down', -9, 52, False)}


def lay_sparrow(im, s):
    if s not in VISIT:
        return
    pose, x0, foot, right = VISIT[s]
    rows = SPARROW[pose]
    h = len(rows)
    body = {}
    for j, row in enumerate(rows):
        r = row if right else row[::-1]
        for i, ch in enumerate(r):
            if ch in SPARROW_COL:
                body[(x0 + i, foot - h + 1 + j)] = ch
    # its soft shadow on the marble, under it and a little to the right, while it stands
    if pose in ('stand', 'look', 'peck'):
        for dx in range(1, 9):
            for dy in (0, 1):
                q = (x0 + dx + (1 if right else -1), foot + dy)
                if q not in body and 0 <= q[0] < N and 0 <= q[1] < N and not (dy == 1 and dx in (1, 8)):
                    im[q[1], q[0]] = im[q[1], q[0]] * 0.8 + col('#8A7C90') * 0.2
    for (x, y), ch in body.items():
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = col(SPARROW_COL[ch])


# ---- slow light and soft things

def dapples(im, s, mask_ok):
    """Leafy sun-dapples over the table: soft shade patches swaying slowly round a small circle once a loop, as the
    leaves overhead move in the breeze, on the beat."""
    th = 2 * math.pi * s / STEPS
    sx, sy = 2.6 * math.cos(th), 1.2 * math.sin(th)
    for y in range(30, N):
        for x in range(N):
            if not mask_ok(x, y):
                continue
            n = pk.vnoise(x - sx, (y - sy) * 1.8, 6.0, 81)
            a = 0.4 * smoothstep((n - 0.42) / 0.22)
            im[y, x] = im[y, x] * (1 - a) + im[y, x] * np.array([0.8, 0.78, 0.94]) * a


def steam(im, s, art):
    """Steam off the cup: two wisps, one tall and one short, leaning right, each pixel thickening and thinning twice a
    loop as the wisps rise. On the face it stays out of x 10-54 above row 28."""
    cx, cy = CUP
    wisps = ((0.0, 0.3, 21, 0.85, 0.0), (-2.5, 0.12, 11, 0.7, 0.45)) if art else \
        ((0.5, 0.75, 21, 0.85, 0.0), (-2.0, 0.6, 11, 0.7, 0.45))
    for (dx0, lean, length, amp, ph0) in wisps:
        for y in range(int(cy) - length, int(cy) - 1):
            j = cy - 1 - y
            xc = cx + dx0 + lean * j + 1.3 * math.sin(j / 3.2 + ph0 * 6)
            w = 1.1 + 0.13 * j
            for x in range(int(xc - w - 2), int(xc + w + 3)):
                if not (0 <= x < N and 0 <= y < N):
                    continue
                if not art and 10 <= x <= 55 and y <= 28:
                    continue
                d = abs(x + 0.5 - xc) / w
                if d >= 1.2:
                    continue
                a = amp * (1 - j / (length + 2)) * max(0.0, 1 - d / 1.2) ** 1.5
                a *= 0.6 + 0.4 * pk.vnoise(x * 1.3, y * 0.7, 2.0, 91)
                ph = ph0 + j / 14.0 + 0.15 * pk.vnoise(x, y, 3.0, 92)
                a *= 0.5 + 0.5 * math.cos(2 * math.pi * (2 * s / STEPS - ph))
                if a > 0.02:
                    im[y, x] = im[y, x] + (col('#FFFAF2') - im[y, x]) * min(0.8, a)


# the sugar puff: (beat step, centre x, centre y, strength)
PUFF = {19: (24.0, 31.5, 0.35), 20: (25.5, 30.0, 0.5), 21: (27.5, 29.6, 0.5), 22: (29.8, 29.8, 0.45),
        23: (32.0, 30.6, 0.4), 24: (34.2, 32.0, 0.34), 25: (36.2, 34.0, 0.28), 26: (37.8, 36.6, 0.2),
        27: (39.0, 39.2, 0.12), 28: (39.8, 41.0, 0.06)}


def puff(im, s):
    if s not in PUFF:
        return
    cx, cy, a0 = PUFF[s]
    r = 1.8 + 0.2 * (s - 19)
    for y in range(int(cy - 4), int(cy + 5)):
        for x in range(int(cx - 5), int(cx + 6)):
            d = math.hypot((x + 0.5 - cx) / (r * 1.3), (y + 0.5 - cy) / (r * 0.7))
            a = a0 * math.exp(-d * d) * (0.75 + 0.5 * pk.vnoise(x, y, 1.6, 95 + s))
            if a > 0.03 and 0 <= x < N and 28 <= y < N:
                im[y, x] = im[y, x] + (col('#FFFDF6') - im[y, x]) * min(0.7, a)


def frame(k, art):
    im0, mask, pile = static(art)
    im = im0.copy()
    s = beat(k)
    dapples(im, s, lambda x, y: mask[y, x] in (2,) or pile[y, x] or (44 <= x <= 61 and 33 <= y <= 50))
    puff(im, s)
    lay_sparrow(im, s)
    steam(im, s, art)
    return np.clip(im, 0, 255)


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([frame(k, art) for k in range(FRAMES)])
    return _FILM[art]


def paint(v):
    frames = film(v.art).round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'cafe_table')


def look(keys=(0, 9, 15, 20, 23, 27, 33, 42)):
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
    wall = static(False)[0]
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'wall': [(y, hexc(wall[y, 32])) for y in range(0, 28, 3)]})
    pk.finish(problems, code)
