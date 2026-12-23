"""spreewald-punt: a flat black punt with blankets and a little iron stove glides across a still, misty canal in the Spreewald, between bare alders and past a log house with its woodpile, and a kingfisher dives in front of us;
Germany, on a 64x64 LED panel.

The picture. A pale morning at the very end of winter. Two canals meet: one runs away from us into the mist between banks of straw-coloured sedge, the punt goes by on the other. Behind it stands a dark log house under a steep reed
roof with moss on it, blue window frames, one window lit, wood smoke from the chimney, a long stack of split wood beside it and a landing with a second punt tied up. The alders are bare, each with one clear trunk, their red-brown
catkins swelling. We stand under another alder at the right edge; on its bare twig sits the kingfisher, the one strong colour. Sedge in the lower corners and a skin of thin ice at the left.

The people. In the bow a woman with silver hair, then a man in a red cap, the stove, a woman pouring from a flask, a child in a teal cap, and at the stern the one who pushes, in a padded jacket. All sit up and talk under their
blankets, in clothes of today, facing the way they go.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The kingfisher crouches, drops off its twig and goes in with a small splash; the child's arm shoots out and everybody looks round. It comes up with a small
silver fish, carries it back to the twig, turns it and swallows it. The punt meanwhile is let run slowly and then pushed on out at the left; the waves from its stern run out behind it and bend the reflections of the house and the alders.

How the loop closes. The kingfisher is back on its own twig in its own pose. The punt that comes in at the right is not turned round or run backwards: it is the next one, drawn the same, 110 columns behind, and frame 47 runs
into frame 0 in the middle of its glide. The pole makes four pushes a loop, and mist, smoke and ripples come back to where they were.

The face. Plain sky holds the clock and nothing moves above row 27 between columns 10 and 54; the house, the punt and the kingfisher are all whole below it or beside it. The chimney's smoke lies down level under the cold air.

The place, from written sources: punts of up to about 9.5 by 1.9 m, pushed from the stern with a pole of up to 4 m; low log houses under steep reed roofs on islands between the canals. The view, the house and the people are invented.

Scale. The person at the stern is 14 rows, about 8 px a metre; the punt, 51 columns, is then some 6.4 m, about two thirds of the length of the longest ones. The pole is 20 to 24 px, some 3 m. The house at 2.8 px a metre is 20 rows (7 m)
in the art, 15 on the face. The kingfisher, 0.17 m, is 13 rows, so it sits about ten times nearer to us than the punt."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'spreewald-punt'
FRAMES, SPEED = 48, 200
META = {"title": "Spreewald", "category": "nature",
        "description": "A misty morning at the end of winter in the Spreewald: a flat punt with blankets and a small stove glides down a still canal between alders, past a timber house and its woodpile, "
                       "and a kingfisher dives for its breakfast. #spreewald #kingfisher #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_mist': pk.make_ramp(['#4A5C80', '#7087A6', '#9CB0C2', '#C6CDD0', '#EADCCA', '#FFF3E0']),
    'de_meadow': pk.make_ramp(['#1E2A34', '#3C4C48', '#66705A', '#94946C', '#C2B88A', '#EADEB8']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_ice': pk.make_ramp(['#1E4468', '#3A729A', '#6AA2C0', '#A2C8D8', '#D4E6E8', '#F8FAF2']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    'de_thatch': pk.make_ramp(['#26222E', '#4A4040', '#74644E', '#A08C64', '#CCB88A', '#F0E2BC']),
    'de_twig': pk.make_ramp(['#2A2440', '#4A3A54', '#6E5464', '#967470', '#C29E86', '#EACCAA']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_alder': pk.make_ramp(['#201E2E', '#3C3844', '#625858', '#8E7E6C', '#BAA686', '#E8D8B2']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_limewood': pk.make_ramp(['#3C2830', '#745040', '#AC7E54', '#D8AE74', '#F4D6A2', '#FFF2D4']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_smoke': pk.make_ramp(['#3A4666', '#5E6E8C', '#8A98AC', '#B4BCC2', '#DAD8CC', '#F6EEDC']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_paint_blue': pk.make_ramp(['#121C46', '#1E3A78', '#3464AC', '#6494CC', '#A6C6E0', '#E8F0F0']),
    'de_kingfisher': pk.make_ramp(['#0C2044', '#10457C', '#1C78AE', '#4CAACC', '#9AD6DE', '#EAF6EC']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    # ---- this picture's own
    # a pearl sky over mist: blue grey (0-4), pearl (5-7), a breath of rose cream where the sun is coming (8-10)
    'de_spree_sky': pk.make_ramp(['#5C7088', '#7C92A4', '#9CAFB8', '#BCC8C6', '#DCD8C8', '#F6E6CC']),
    # still canal water, brown-green and clear: deep (0-3), the sky in it (6-10)
    'de_spree': pk.make_ramp(['#101E22', '#1F3536', '#3A5452', '#64807C', '#98ACA6', '#D0D6CA']),
    # last year's sedge: olive foot, straw blades
    'de_sedge': pk.make_ramp(['#2A2A24', '#544A32', '#8A7446', '#BC9C5C', '#DEC384', '#F6E6B8']),
    # tarred planks
    'de_tar': pk.make_ramp(['#0E0E16', '#1C1C24', '#302E34', '#4C464A', '#746A68', '#A89C92']),
    # alder catkins, swelling: red brown
    'de_catkin': pk.make_ramp(['#2A141E', '#54242A', '#863C32', '#B0603E', '#D29460', '#F0CC98']),
    # the kingfisher's breast and cheek
    'de_kf_orange': pk.make_ramp(['#4A1A18', '#8E3A1C', '#CC6020', '#F08A30', '#FFB868', '#FFE4B8']),
    # its back and tail, the brightest blue in the picture
    'de_kf_blue': pk.make_ramp(['#0A1C50', '#0C3C8C', '#0C68C4', '#1C9CE4', '#6CD2F4', '#D4F6FC']),
})
FINE = ('de_mist', 'de_foam', 'de_smoke', 'de_spree_sky', 'de_spree', 'de_ice')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the plan of each version

# bank: the waterline by column, (column, row): the far bank, the mouth of the canal that runs away from us, the far bank again; far: the row of its far end, where the two straight banks meet (a wide or rounded end is a dome); punt: the hull's row on the water and its left column at pose 0;
# house: left column, row of its foot, columns long, rows of wall, rows of roof; perch: the kingfisher's left column and the row of its feet; dip: where it goes in; sky: (row, step) stops
PLAN = {
    True: dict(bank=[(-1, 37), (34, 37), (45, 30), (46, 30), (59, 38), (64, 39)], far=30, punt=(47, 1),
               house=(7, 35, 22, 7, 12),
               alders=[(3, 36, 40, 3.5, 7.0, 3.2, 0.9, 3, 2), (41, 34, 27, 2.0, 5.0, 4.0, 0.7, 4), (45, 31, 13, -1.0, 3.0, 5.0, 0.42, 6), (52, 34, 22, -3.0, 5.0, 4.4, 0.55, 5)], perch=(43, 9), go=(38, 17), dive=(46, 38), dip=(48, 57), up=((46, 40), (43, 20)), sky=[(0, 4.3), (10, 5.3), (20, 7.0), (30, 8.6)]),
    False: dict(bank=[(-1, 45), (34, 45), (45, 40), (46, 40), (59, 46), (64, 47)], far=40, punt=(55, 1),
                house=(6, 43, 19, 5, 9),
                alders=[(3, 44, 44, 2.0, 5.0, 3.2, 0.9, 3, 2), (36, 42, 13, 1.0, 3.6, 4.0, 0.7, 4), (43, 41, 9, -1.0, 2.4, 5.0, 0.42, 6), (51, 43, 14, -1.0, 3.6, 4.4, 0.55, 5)], perch=(51, 27), go=(46, 31), dive=(49, 43), dip=(50, 60), up=((48, 44), (48, 30)), sky=[(0, 3.0), (12, 3.5), (27, 4.6), (34, 6.8), (41, 8.4)]),
}
# the punt's strides, pixels a pose: it comes in, is let run slowly past the kingfisher, and goes on
STRIDE = [2, 1] + [2] * 6 + [3, 5, 5] + [5] * 11 + [5, 4, 4, 3] + [2] * 6
LAP = sum(STRIDE)                      # columns from one punt to the next
LONG = 51


def line_at(pts, x):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def punts(art, p):
    """The left ends of the punts at pose p: the one in the picture, and the one a lap behind it, which comes in at the right as the first leaves."""
    x = PLAN[art]['punt'][1] - sum(STRIDE[:p])
    return x, x + LAP


# ---- the land

def mix(im, x, y, name, step, a):
    """One pixel of a ramp laid over the picture at strength a."""
    x, y = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + colours(name, np.array(float(step))) * a


def stroke(im, pts, name, step, a=1.0, thick=1):
    """A branch through (column, row) points, `thick` pixels wide, paler on its left where the light comes from."""
    seen = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            x, y = int(np.floor(x0 + (x1 - x0) * i / n + 0.5)), int(np.floor(y0 + (y1 - y0) * i / n + 0.5))
            if (x, y) not in seen:
                seen.append((x, y))
                for k in range(thick):
                    mix(im, x + k, y, name, step + (1.4 if k == 0 and thick > 1 else 0), a)


def haze(im, cx, cy, rx, ry, seed, step, a):
    """The haze of an alder's bare twigs and catkins: a thin veil of red brown, uneven and open at its edge, the sky showing through."""
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    k = np.clip(1.15 - d, 0, 0.7) / 0.7 * np.clip(2.6 * vn(XX / 1.5 + 0.35 * YY, YY / 2.4, 1.0, seed) - 0.55, 0, 1) * a
    k = np.round(k * 8)[..., None] / 8
    im[:] = im * (1 - k) + colours('de_catkin', np.full((N, N), step)) * k


def alder(im, x, foot, tall, lean, spread, tone, a, seed, thick=1, floor=0):
    """A bare alder: one clear trunk right to its tip, leaning a little; side branches left and right by turns, each climbing and ending in a fork, never level and never paired; a haze of twigs.
    a: how much of it the mist lets through; floor: the highest row it may reach."""
    at = lambda u: x + lean * u ** 1.4
    haze(im, at(0.68), foot - tall * 0.64, spread * 1.05, tall * 0.40, seed, 3.6 + tone * 0.3, 0.62 * a)
    for i in range(6):
        u = 0.30 + 0.105 * i + 0.03 * float(_hash(i, 1, seed))
        side = 1 if (i + seed) % 2 else -1
        reach = spread * (0.95 - 0.12 * i) * (0.75 + 0.4 * float(_hash(i, 2, seed)))
        bx, by = at(u), foot - tall * u
        mx, my = bx + side * reach * 0.55, by - reach * 0.75
        stroke(im, [(bx, by), (mx, my), (bx + side * reach, my - reach * 0.35)], 'de_alder', tone + 0.6, 0.85 * a)
        stroke(im, [(mx, my), (mx + side * reach * 0.12, my - reach * 0.75)], 'de_alder', tone + 0.9, 0.7 * a)
    stroke(im, [(at(u), foot - tall * u) for u in np.linspace(0.5, 1, 6)], 'de_alder', tone, a)
    stroke(im, [(at(u), foot - tall * u) for u in np.linspace(0, 0.5, 6)], 'de_alder', tone, a, thick)


def house(T, art):
    """The log house: a long front of squared logs under a steep reed roof with mossy patches, blue window frames, a chimney; the stacked wood along the end by the landing."""
    x0, foot, long, wall, roof = PLAN[art]['house']
    x1, eave = x0 + long - 1, foot - wall
    on = box(x0 + 1, eave + 1, x1 - 1, foot)
    T.put(on, 'de_timber', whole(2.7 + 0.5 * (vn(XX / 7.0, YY * 1.7, 1.0, 5) - 0.5) + 0.5 * ((YY - eave) % 2 == 0), 2))
    T.put(on & (YY == eave + 1), 'de_timber', 1.2)                       # the eave's shade
    T.put(on & (YY == foot), 'de_slate', 3.6)                            # the stone footing
    # the roof: reed, its ends leaning in, thick at the eave
    for r in range(roof + 1):
        y = eave - r
        lean = int(round(0.34 * r))
        T.put(box(x0 - 1 + lean, y, x1 + 1 - lean, y), 'de_thatch', whole(3.9 + 0.12 * r + 1.3 * (vn(XX / 1.6, YY / 5.0, 1.0, 7) - 0.5), 2))
        T.dot(x0 - 1 + lean, y, 'de_thatch', 5.4)
    T.put((YY == eave) & box(x0 - 1, 0, x1 + 1, 63), 'de_thatch', 2.2)
    top = eave - roof
    T.put(box(x0 + int(0.34 * roof) - 1, top - 1, x1 - int(0.34 * roof) + 1, top - 1), 'de_thatch', 2.6)      # the ridge
    moss = T.isa('de_thatch') & (vn(XX / 4.5, YY / 3.0, 1.0, 12) > 0.70) & (YY > top) & (YY < eave)
    T.put(moss, 'de_meadow', 3.6)
    cx = x0 + (long * 2) // 5                                            # the chimney
    T.put(box(cx, top - 3, cx + 1, top - 1), 'de_cloth_red', 2.0)
    T.put(box(cx, top - 3, cx, top - 1), 'de_cloth_red', 3.0)
    # a door, and two windows of unlike width
    y = eave + 2
    d = x0 + long // 2 + 1
    T.put(box(d, y, d + 1, foot - 1), 'de_paint_blue', 3.0)
    for a, w, lit in ((x0 + 3, 4 if art else 3, 1), (x1 - 4 if art else x1 - 3, 2, 0)):
        h = 3 if art else 2
        T.put(box(a - 1, y, a + w, y + h - 1), 'de_paint_blue', 5.6)
        T.put(box(a, y, a + w - 1, y + h - 1 - (1 if art else 0)), 'de_lamp' if lit else 'de_slate', 5.0 if lit else 2.0)
    return cx, top - 4


def land(art):
    """All that stands still behind the water. Returns its Tones and the top of the chimney."""
    P = PLAN[art]
    bank, h = line_at(P['bank'], XX), P['far']
    T = Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(np.ones((N, N), bool), 'de_spree_sky', s)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the far wood, two depths of it, only a tone in the mist: ragged tops and faint trunks
    k = 1.0 if art else 0.72
    for up, seed, a in ((11, 21, 0.30), (7, 22, 0.52)):
        top = h - k * up * (0.35 + 1.0 * vn(XX / 6.0, 0 * XX, 1.0, seed)) - 1.6 * k * vn(XX / 1.4, 0 * XX, 1.0, seed + 9)
        if not art:
            top = np.maximum(top, 30)
        w = np.where((YY >= np.round(top)) & (YY <= bank), a * (0.80 + 0.40 * (vn(XX / 1.3, YY / 3.5, 1.0, seed + 3) - 0.5)) * np.clip(0.55 + 0.45 * (h - YY) / 6.0, 0.35, 1), 0)
        w = np.round(w * 20)[..., None] / 20
        im = im * (1 - w) + colours('de_twig', np.full((N, N), 4.2)) * w
    T = Tones()
    # the ground
    g = bank - (3.2 * k + 0.8) * np.clip((np.abs(XX - 45.5) - 0.5) / 5.0, 0, 1) + 0.8 * (vn(XX / 3.0, 0 * XX, 1.0, 31) - 0.5)
    on = (YY >= np.round(g)) & (YY <= bank)
    T.put(on, 'de_sedge', whole(4.6 - 0.9 * (YY - g) / 3 + 1.8 * (vn(XX / 1.5, YY / 1.5, 1.0, 33) - 0.5), 2))
    T.lay(im)
    for t in P['alders']:
        alder(im, *t)
    T = Tones()
    chimney = house(T, art)
    x0, foot, long, wall, roof = P['house']
    # the woodpile: stacked under a strip of roof, cut ends in close uneven rows
    a, b, hi = (x0 + long + 1, x0 + long + 10, 6) if art else (x0 + long + 1, x0 + long + 8, 4)
    T.put(box(a, foot - hi + 1, b, foot), 'de_limewood', 1.8)
    for c in range(hi // 2):                                             # split ends of unlike width and colour, courses two rows deep, dark between them
        x, i, y = a - c % 2, 0, foot - 2 * c
        while x <= b:
            w, tone = 2 + (_hash(i, c, 57) > 0.45), 3.4 + 2.6 * float(_hash(i, c, 46))
            for u in range(w):
                if a <= x + u <= b:
                    T.dot(x + u, y - 1, 'de_limewood', tone)
                    if u != (i + c) % w:
                        T.dot(x + u, y, 'de_limewood', tone - 1.2)
            x, i = x + w + (_hash(i, c, 58) > 0.6), i + 1
    T.put(box(a - 1, foot - hi, b + 1, foot - hi), 'de_thatch', 3.2)
    # the landing with the other punt tied to it
    y = P['bank'][0][1]
    q = 0
    T.put(box(q, y - 2, q + 7, y - 2), 'de_timber', 6.0)
    T.put(box(q, y - 1, q + 7, y - 1), 'de_timber', 1.4)
    T.put(box(2, y, 2, y) | box(6, y, 6, y), 'de_timber', 1.4)
    T.lay(im)
    return im, chimney


def moored(T, art):
    """The other punt, tied up at the landing: the same flat boat, empty, its benches showing."""
    x, y = (15, 39) if art else (12, 47)
    w = 15 if art else 12
    T.put(box(x, y - 1, x + w, y - 1), 'de_tar', 8.0)
    T.put(box(x, y, x + w, y), 'de_tar', 3.4)
    T.put(box(x + 2, y + 1, x + w - 2, y + 1), 'de_tar', 1.4)
    T.put(box(x - 1, y - 2, x + 1, y - 2) | box(x + w - 1, y - 2, x + w + 1, y - 2), 'de_tar', 8.0)
    for i in (5, 9):
        T.put(box(x + i, y - 2, x + i + 1, y - 2), 'de_limewood', 4.4)
    T.put(box(x - 4, y - 5, x - 4, y), 'de_timber', 2.6)                 # its post, and the rope to it
    T.dot(x - 3, y - 3, 'de_limewood', 4.0)
    T.dot(x - 2, y - 2, 'de_limewood', 4.0)


# ---- mist and smoke

VEILS = {True: [(29, 2.6, 0.62, 0.00, 1), (35.4, 1.2, 0.34, 0.40, 2), (22, 2.4, 0.26, 0.70, 3)],
         False: [(39.0, 2.0, 0.55, 0.00, 1), (44.4, 0.9, 0.30, 0.40, 2), (34, 1.8, 0.22, 0.70, 3)]}


def mist(im, art, p):
    """A few soft level veils over the far bank, each thickening and thinning once a loop."""
    for row, deep, thick, phase, seed in VEILS[art]:
        mid = row + 1.6 * (vn(XX / 13.0, 0 * XX, 1.0, seed + 60) - 0.5)
        a = np.exp(-((YY - mid) / deep) ** 2) * (0.35 + 0.95 * vn(XX / 12.0, YY / 5.0, 1.0, seed + 70))
        x0, _, long, _, _ = PLAN[art]['house']
        a = np.where((XX >= x0 - 1) & (XX <= x0 + long + (10 if art else 8)), 0.35 * a, a)        # the house stands nearer than most of the mist
        a = a * thick * (0.72 + 0.28 * np.cos(2 * np.pi * (p / BEATS + phase)))
        a = np.where(YY < (0 if art else 29), 0, np.clip(np.round(a * 12) / 12, 0, 0.75))[..., None]
        im = im * (1 - a) + colours('de_mist', np.full((N, N), 6.6)) * a
    return im


def canal_mist(im, art, p):
    """Mist lying on the far end of the canal, so that it runs away out of sight."""
    h = PLAN[art]['far']
    a = np.exp(-((YY - h - 0.5) / (3.0 if art else 2.2)) ** 2) * np.clip(1.2 - np.abs(XX - 45.5) / 7.0, 0, 1) * (0.6 + 0.6 * vn(XX / 9.0, YY / 3.0, 1.0, 77))
    a = a * 0.62 * (0.78 + 0.22 * np.cos(2 * np.pi * (p / BEATS + 0.25)))
    a = np.clip(np.round(a * 14) / 14, 0, 0.7)[..., None]
    return im * (1 - a) + colours('de_mist', np.full((N, N), 6.4)) * a


def smoke(im, art, p, top):
    """Wood smoke from the chimney: one unbroken thread that widens, leaning left; on the face it lies down level under the cold air."""
    cx, y0 = top
    for i in range(16 if art else 11):
        y = y0 - i if art else y0 + 1 - min(1, i // 3)
        x = cx - 0.30 * i - 0.02 * i * i + 0.9 * np.sin(i / 3.0 - 2 * np.pi * p / BEATS) * min(1, i / 5.0) if art else cx - i
        w = 0.8 + 0.16 * i if art else 0.8
        if not art and y < 29:
            continue
        a = 0.62 * (1 - i / (18.0 if art else 12.0))
        for c in range(N):
            k = np.clip(w + 0.5 - abs(c - x - 0.5), 0, 1) * a
            if k > 0.03 and 0 <= y < N:
                im[y, c] = im[y, c] * (1 - k) + colours('de_smoke', np.array(8.2)) * k
    return im


def stove_smoke(im, x, y, p):
    """The little stove's smoke, a thin grey wisp that trails astern. x, y: the pipe's mouth."""
    for i in range(7):
        c = x + 0.10 * i * i + 0.5 * np.sin(i * 1.1 - 2 * np.pi * p / 8)
        mix(im, c, y - i, 'de_smoke', 7.6, 0.60 - 0.07 * i)
        if i > 2:
            mix(im, c + 1, y - i, 'de_smoke', 7.6, 0.34 - 0.04 * i)


# ---- the water

def ripples(art, p):
    """What the punt and the dive do to the water: how far each pixel is stirred, 0..1, and the ripple's own rise and fall, -1..1."""
    P = PLAN[art]
    y0 = P['punt'][0]
    d = np.abs(YY - y0) * np.where(YY < y0, 1.7, 1.0)
    stir, wave = np.zeros((N, N)), np.zeros((N, N))
    for lap in (-1, 0):
        x = P['punt'][1] - sum(STRIDE[:p]) + LAP * (lap + 1) + LONG - 4                # the stern on this lap
        t = (XX - x) / 4.2 - 0.62 * d                                    # poses since the wave from the stern came by here
        e = ease(t / 1.5) * (1 - ease((t - 2.0) / 7.0)) * np.clip(1.1 - d / 24.0, 0, 1)
        e = np.where(XX > x, e, 0)
        stir, wave = np.maximum(stir, e), wave + e * np.sin(t * 1.35)
    cx, cy = P['dip']
    q = p - DIP
    if 0 <= q < 9:                                                       # the ring from the dive
        r = np.hypot((XX - cx) / 2.6, YY - cy)
        e = np.exp(-((r - 0.9 - 0.75 * q) / 0.9) ** 2) * (1 - q / 9.0)
        stir, wave = np.maximum(stir, e), wave + 1.5 * e
    return stir, np.clip(wave, -1.5, 1.5)


def water(art, p, im):
    """Still water: the banks, the house and the sky upside down in it, column by column from each one's own waterline, darker toward us, bent where a ripple runs."""
    P = PLAN[art]
    bank = np.round(line_at(P['bank'], XX))
    wet = YY >= bank
    depth = np.clip((YY - P['far']) / (N - 1.0 - P['far']), 0, 1)
    stir, wave = ripples(art, p)
    still = np.round(1.3 * depth * (pvn_row(YY) - 0.5) * 2)              # calm water is never quite flat: whole rows a pixel aside
    pull = np.round(2.6 * stir * np.sin(YY * 1.9 + p * 0.8)).astype(int) + still.astype(int)
    xs = np.clip(XX.astype(int) + pull, 0, N - 1)
    b = np.round(line_at(P['bank'], xs))
    ys = np.clip(np.round(b - 1 - (YY - b) * (0.92 if art else 1.05)), 0, N - 1).astype(int)
    m = im[ys, xs]
    m = sum(im[np.clip(ys + v, 0, N - 1), np.clip(xs + u, 0, N - 1)] * (3 - abs(u)) * (2 - abs(v)) for u in (-2, -1, 0, 1, 2) for v in (-1, 0, 1)) / 36.0      # soft: the water blurs what it doubles
    m = m * np.array([0.80, 0.93, 0.95])                                 # clear brown-green water keeps the greens and blues
    base = colours('de_spree', whole(4.0 - 2.6 * depth + 0.8 * (vn(XX / 14.0, YY / 1.6, 1.0, 81) - 0.5), 4))
    keep = np.round((0.80 - 0.28 * depth) * 16)[..., None] / 16
    out = base * (1 - keep) + m * keep
    out = out * (0.96 - 0.20 * depth[..., None])
    long = vn(XX / 11.0, YY * 1.0, 1.0, 84) * (1 - stir)                 # a few long still streaks of sky
    streak = np.where((long > 0.74) & (YY > bank + 1), 0.16, 0)[..., None]
    out = out * (1 - streak) + colours('de_spree_sky', np.full((N, N), 6.0)) * streak
    lift = np.round(np.clip(wave, -1.2, 1.2) * 4) / 4
    up, down = np.clip(lift, 0, 2)[..., None], np.clip(-lift, 0, 2)[..., None]
    out = out * (1 - 0.20 * up) + colours('de_foam', np.full((N, N), 6.0)) * 0.20 * up
    out = out * (1 - 0.16 * down) + colours('de_spree', np.full((N, N), 1.6)) * 0.16 * down
    im = im.copy()
    im[wet] = out[wet]
    edge = (YY == bank) & ((XX < 44) | (XX > 47))                        # the wet foot of the bank
    im[edge] = im[edge] * 0.35 + colours('de_sedge', np.array(0.6)) * 0.65
    return im


def pvn_row(y):
    return vn(0 * y + 3.3, np.floor(y / 2) * 1.37, 1.0, 88)


# ---- the people

HEAD = {'side': ['.hhh.', 'hhhhh', 'lssHH', 'lesaH', '.lss.'], 'back': ['.hhh.', 'hhhhh', 'HHssl', 'Hasel', '.ssl.']}


def head(T, x, y, look, skin, hair, cap=None):
    """A head of five by five pixels, its top left at (x, y): `look` side (the way the punt goes) or back (over the shoulder). skin: the step of its middle tone; hair, cap: (ramp, step)."""
    top = cap or hair
    dark = 0.4 if skin < 5 else 1.0
    ink = {'h': top, 'H': hair, 's': ('de_skin', skin), 'l': ('de_skin', skin + (1.4 if skin < 5 else 1.0)), 'e': ('de_hair', dark if skin >= 3 else 0.0), 'a': ('de_skin', skin - 0.6)}
    if cap:                                                              # a cap leaves one column of hair behind the ear
        T.sprite([row.replace('HH', 'sH' if look == 'side' else 'Hs') for row in HEAD[look]], x, y + 4, ink)
        for i in range(5):                                               # a knitted cuff, paler than the crown
            T.dot(x + i, y + 1, cap[0], cap[1] + 1.6)
    else:
        T.sprite(HEAD[look], x, y + 4, ink)
        for i in range(1, 4):
            T.dot(x + i, y, hair[0], hair[1] + 1.0)


def coat(T, x, y, w, h, name, step):
    """A seated or standing upper body: lit in front (left), shaded behind."""
    T.put(box(x, y, x + w - 1, y + h - 1), name, step)
    T.put(box(x, y, x, y + h - 1), name, step + 1.2)
    T.put(box(x + w - 1, y + 1, x + w - 1, y + h - 1), name, step - 1.2)


def blanket(T, x, y, name, step):
    """A checked wool blanket over somebody's lap: it lies along the thigh, bends over the knee and hangs to the boards. x: its front, y: the rail's row."""
    for j, (a, b) in enumerate(((1, 7), (0, 7), (0, 7))):
        for i in range(a, b + 1):
            fold = -1.0 if i == 5 - j else 0.0    # one soft fold from the hip to the foot
            T.dot(x + i, y - 3 + j, name, step + (1.2, 0.4, 0.0)[j] + (0.6 if i == a else -0.8 if i == b else 0) + fold)


def hem(T, x, y, name, step):
    """Where a blanket hangs over the punt's side: one straight edge."""
    T.put(box(x, y, x + 5, y), name, step)


def crew(T, x, y, p):
    """Everyone in the punt; x: its left end, y: the row of its rail."""
    turned = 3 <= p <= 9                                                 # the splash: they look round
    pour = 24 <= p or p <= 1
    # a woman with silver hair and a red coat, in the bow
    coat(T, x + 7, y - 5, 5, 5, 'de_cloth_red', 4.0)
    blanket(T, x + 2, y, 'de_cloth_yellow', 3.4)
    head(T, x + 7, y - 10, 'back' if 4 <= p <= 9 else 'side', 7.4, ('de_smoke', 7.4))
    # a man with deep brown skin and a red cap
    coat(T, x + 16, y - 5, 5, 5, 'de_cloth_green', 4.4)
    blanket(T, x + 11, y, 'de_cloth_navy', 5.0)
    head(T, x + 16, y - 10, 'back' if turned or pour else 'side', 3.2, ('de_hair', 0.6), ('de_cloth_red', 4.4))
    # the stove: a small iron drum with its pipe and a glow at the draught
    T.put(box(x + 22, y - 3, x + 25, y - 1), 'de_iron', 2.6)
    T.put(box(x + 22, y - 3, x + 22, y - 1), 'de_iron', 4.4)
    T.put(box(x + 22, y - 4, x + 25, y - 4), 'de_iron', 6.0)
    T.put(box(x + 24, y - 9, x + 24, y - 5), 'de_iron', 6.4)
    T.dot(x + 23, y - 2, 'de_lamp', 5.2)
    # a woman with brown skin and black hair, with a flask and a cup
    coat(T, x + 33, y - 5, 5, 5, 'de_cloth_plum', 4.6)
    blanket(T, x + 28, y, 'de_cloth_teal', 3.4)
    head(T, x + 33, y - 10, 'back' if turned else 'side', 4.8, ('de_hair', 0.8))
    if pour:                                                             # the flask tips, the cup under it
        for dx, dy, n, s in ((30, -6, 'de_steel', 8.0), (31, -6, 'de_steel', 5.4), (29, -5, 'de_steel', 6.4), (31, -5, 'de_skin', 4.8), (32, -5, 'de_cloth_plum', 5.2), (28, -4, 'de_lamp', 4.6),
                             (27, -3, 'de_plaster', 8.8), (28, -3, 'de_plaster', 7.0), (29, -3, 'de_skin', 4.8)):
            T.dot(x + dx, y + dy, n, s)
    else:                                                                # the cup held in both hands
        for dx, dy, n, s in ((30, -5, 'de_plaster', 8.8), (30, -4, 'de_plaster', 7.4), (31, -4, 'de_skin', 4.8), (32, -4, 'de_cloth_plum', 4.6)):
            T.dot(x + dx, y + dy, n, s)
    # a child in a teal cap, tucked in beside; one arm goes out at the kingfisher
    T.put(box(x + 38, y - 4, x + 41, y - 1), 'de_cloth_yellow', 5.2)
    T.put(box(x + 41, y - 4, x + 41, y - 1), 'de_cloth_yellow', 4.0)
    T.sprite(['.cc.', 'CCCC', 'lssh' if not turned else 'hssl', 'lesh' if not turned else 'hsel', '.ss.'], x + 38, y - 5,
             {'c': ('de_cloth_teal', 5.0), 'C': ('de_cloth_teal', 7.0), 'l': ('de_skin', 9.0), 's': ('de_skin', 8.2), 'e': ('de_hair', 1.0), 'h': ('de_hair', 5.0)})
    if 1 <= p <= 8:
        T.dot(x + 42, y - 4, 'de_cloth_yellow', 5.2)
        T.dot(x + 43, y - 5, 'de_skin', 8.4)


def punt(T, x, y, p):
    """The flat black punt, square at both ends, low in the water, going left; x: its left end, y: its lowest row."""
    crew(T, x, y - 3, p)
    ferry(T, x + 45, y - 3, y, p)
    T.put(box(x, y - 3, x + LONG - 1, y - 3), 'de_tar', 7.4)
    T.put(box(x, y - 2, x + LONG - 1, y - 2), 'de_tar', 3.4)
    T.put(box(x + 1, y - 1, x + LONG - 2, y - 1), 'de_tar', 2.4)
    T.put(box(x + 3, y, x + LONG - 4, y), 'de_tar', 1.0)
    hem(T, x + 2, y - 3, 'de_cloth_yellow', 2.8)
    hem(T, x + 28, y - 3, 'de_cloth_teal', 2.8)
    T.put(box(x - 1, y - 4, x + 1, y - 4), 'de_tar', 7.8)                # the bow, a flat square end that lifts a little
    T.put(box(x - 1, y - 3, x + 1, y - 3), 'de_tar', 5.0)


def ferry(T, x, y, sea, p):
    """The one who stands at the stern in a bright padded jacket and pushes: x: the left of the body, y: the rail, sea: the water's row."""
    q = p % 8                                                            # four pushes a loop
    hx, hy = x + 4, y - 8
    out = (5, 8, 11, 14, 16, 13, 8, 5)[q]                                # how far behind the hands the pole's tip is
    low = (1, 1, 1, 1, 0, -3, -4, -2)[q]                                 # the tip: in the water, or lifted clear on the way forward
    grip = (11, 9, 7, 5, 4, 5, 8, 10)[q]                                 # how much of the pole stands above the hands
    tx, ty = hx + out, sea + low
    run = np.hypot(tx - hx, ty - hy)
    ux, uy = (tx - hx) / run, (ty - hy) / run
    n = int(max(abs(tx - hx), abs(ty - hy)))
    pts = [(hx + (tx - hx) * i / n, hy + (ty - hy) * i / n) for i in range(n + 1)]
    for a, b in [(hx - ux * i, hy - uy * i) for i in range(grip, 0, -1)] + pts:
        T.dot(a, b, 'de_limewood', 5.0 if b < sea - 5 else 2.4)
    T.put(box(x + 1, y - 4, x + 2, y - 1), 'de_denim', 3.4)
    T.put(box(x + 3, y - 4, x + 4, y - 1), 'de_denim', 2.2)
    T.put(box(x + 1, y - 1, x + 4, y - 1), 'de_hair', 2.0)
    coat(T, x, y - 9, 5, 5, 'de_cloth_teal', 5.0)
    T.put(box(x, y - 7, x + 4, y - 7), 'de_cloth_teal', 3.8)
    head(T, x, y - 14, 'back' if 3 <= p <= 9 else 'side', 6.6, ('de_hair', 3.4), ('de_cloth_navy', 3.6))
    T.dot(hx, hy, 'de_skin', 7.0)
    T.dot(x + 3, hy + 1, 'de_cloth_teal', 6.4)


def double(im, U, art, p):
    """The punt and its people upside down in the water, shorter and fading downward, broken by the ripples."""
    y0 = PLAN[art]['punt'][0]
    pic = np.zeros((N, N, 3))
    U.lay(pic)
    on = U.step >= 0
    stir, _ = ripples(art, p)
    for y in range(y0 + 1, min(N, y0 + 16)):
        j = y - y0
        src = int(round(y0 + 1 - j * 1.15))
        for x in range(N):
            c = min(N - 1, max(0, x + int(round(1.6 * stir[y, x] * np.sin(y * 1.9)))))
            if on[src, c]:
                a = 0.62 - 0.035 * j
                im[y, x] = im[y, x] * (1 - a) + pic[src, c] * a * 0.62 + colours('de_spree', np.array(2.4)) * a * 0.38


# ---- close to us

def near(T, art):
    """The alder we stand under, at the right edge: its trunk, a branch with catkins and little cones across the top corner, and the bare twig over the water; sedge and a skin of ice in the corners."""
    a, b = (61, 24) if art else (62, 41)                                 # the trunk's left side, and the row the twig leaves it
    for y in range(N):
        x0 = a + int(round(0.9 * np.sin(y / 17.0 + (0.4 if art else 0.9)) - (0.5 if y > 52 else 0)))
        for x in range(x0, N):
            T.dot(x, y, 'de_bark', (4.6 if x == x0 else 2.6) + (0.9 if _hash(x, y // 3, 71) > 0.72 else 0))
    if art:
        limb = [(62, 6), (56, 3), (50, 2), (45, 0)]
        for (x0, y0), (x1, y1) in zip(limb, limb[1:]):
            for i in range(9):
                T.dot(x0 + (x1 - x0) * i / 8.0, y0 + (y1 - y0) * i / 8.0, 'de_bark', 3.4)
        for x, y, n in ((58, 4, 6), (57, 4, 4), (52, 3, 4), (51, 3, 5), (46, 1, 4)):        # catkins, hanging in twos and ones
            for i in range(n):
                T.dot(x, y + i, 'de_catkin', 7.0 if i % 2 else 5.6)
        for x, y in ((54, 0), (60, 2)):                                  # last year's cones, small and dark
            T.dot(x, y, 'de_bark', 3.4)
            T.dot(x, y + 1, 'de_bark', 2.4)
    else:
        for x, y, n in ((60, 3, 4), (59, 5, 3), (60, 14, 3)):
            T.dot(61, y - 1, 'de_bark', 2.6)
            for i in range(n):
                T.dot(x, y + i, 'de_catkin', 7.0 if i % 2 else 5.6)
    x1, y1 = (40, 18) if art else (46, 36)
    n = a - x1
    for i in range(n + 1):                                               # the twig the kingfisher sits on
        T.dot(a - i, b - (b - y1) * (i / n) ** 1.3, 'de_bark', 3.0 if i < n - 5 else 4.0)
    for u, up in ((0.90, 2), (0.30, 3)):
        x, y = a - n * u, b - (b - y1) * u ** 1.3
        for i in range(1, up + 1):
            T.dot(x - i * 0.6, y - i, 'de_bark', 3.6)
        T.dot(x - up * 0.6, y - up, 'de_catkin', 4.4)
    # sedge at the water's edge, in the two lower corners: overlapping blades from one foot
    for foot, seed, blades in ((-1, 61, 13), (62, 52, 9)):
        for i in range(blades):
            h = (5 + 7 * float(_hash(i, 3, seed))) * (1 if art else 0.62)
            lean = (float(_hash(i, 4, seed)) - (0.25 if foot < 9 else 0.75)) * 0.9
            x = foot + (i * 0.75 if foot < 9 else -i * 0.8)
            for j in range(int(h) + 1):
                T.dot(x + lean * j * (0.4 + 0.6 * j / h), 63 - j, 'de_sedge', 2.6 + 4.6 * j / h + 1.2 * (float(_hash(i, 5, seed)) - 0.5))


def ice(im, art):
    """A skin of thin ice in the near corner: clear at its rim, a little frost on it, one crack; the water dark beside it."""
    edge = 53.5 if art else 58.0
    line = edge + (0.05 * XX ** 1.5 if art else 0.055 * XX ** 1.4) + 1.6 * (vn(XX / 3.0, 0 * XX, 1.0, 55) - 0.5)
    on = (YY >= np.round(line)) & (XX < 27)
    rim = on & ~shifted(on, 0, 1)
    k = np.where(on, 0.34 + 0.22 * (vn(XX / 7.0, YY / 1.8, 1.0, 56) > 0.55), 0)
    k = np.where(rim, 0.66, k)
    crack = on & (np.abs(YY - (60.5 - 0.35 * (XX - 14) + 0.8 * np.sin(XX))) < 0.5) & (XX > 8) & (XX < 19) & art
    k = np.where(crack, 0.60, k)[..., None]
    im[:] = im * (1 - k) + colours('de_ice', np.full((N, N), 6.6)) * k


# ---- the kingfisher

KF = {
    'perch': ['....BBBB........',
              '...BbBbBB.......',
              '..obBbBbBB......',
              'kkkkeoowBB......',
              '..KKwoowBBB.....',
              '....wwoobBBb....',
              '....OooobBCBb...',
              '....OoooobCCBb..',
              '....OooooobCCbb.',
              '.....OoooobBCCb.',
              '......OooodbBCC.',
              '.......rrd.bbCCb',
              '............bbCb'],
    'upright': ['....BBBB.....',
                '...BbBbBB....',
                '..obBbBbBB...',
                'kkkkeoowBB...',
                '..KKwoowBBB..',
                '....wwoobBBb.',
                '....OooobBCB.',
                '....OoooobCCb',
                '....OoooobCCb',
                '....OoooobCCb',
                '.....OooobCCb',
                '......rrdbCCb',
                '.........bCb.'],
    'go': ['.......bBB.....',
           '......bBBBb....',
           '......bBCBb....',
           '...BBbBBCb.....',
           '..BbBBBCCBb....',
           'kkoeowBCCCbBB..',
           '.KwwooobBCCCBB.',
           '....OooobbbbB..',
           '.....Ooo.......'],
    'dive': ['......BB',
             '.....BCB',
             '....BCCb',
             '...oBCCb',
             '..oobCb.',
             '..OobBb.',
             '.wOoBb..',
             '.oeBb...',
             '.kBb....',
             'kk......',
             'k.......'],
    'up': ['.....bBBb......',
           '...BBbBBBb.....',
           '..BbBBbBCBb....',
           'fkoeowBBCCb....',
           'FkwwooobCCCb...',
           'f...OooobCCBB..',
           '.....Oooo.bCCB.',
           '..........bb.B.'],
    'home': ['..BBBB.........',
             '.BbBbBB........',
             'fkoeowBBb......',
             'FkwwoobBBBbb...',
             'f..OooobBCBBBb.',
             '...OoooobCCbBBb',
             '....OooobCCb.bb',
             '.....Ooodb.....',
             '......rr.......'],
    'wash': ['.....g..',
             '..f.....',
             'g...f..g',
             '.f.gf.f.',
             '..gffg..'],
    'drops': ['......g.',
              '........',
              '.g......',
              '........',
              '...gf.g.'],
}
KINK = {'B': ('de_kf_blue', 4.6), 'b': ('de_kf_blue', 2.6), 'C': ('de_kf_blue', 7.2), 'o': ('de_kf_orange', 6.0), 'O': ('de_kf_orange', 7.4), 'd': ('de_kf_orange', 4.2), 'w': ('de_plaster', 9.0),
        'k': ('de_iron', 1.4), 'K': ('de_iron', 2.6), 'e': ('de_iron', 0.0), 'r': ('de_cloth_red', 5.0), 'f': ('de_foam', 8.6), 'F': ('de_steel', 6.0), 'g': ('de_foam', 6.0)}
DIP = 4                                # the pose of the splash


def kingfisher(T, art, p):
    """Its morning: it bobs on the twig, drops, goes in with a ring of splash, comes up with a small fish, swallows it and sits as before."""
    P = PLAN[art]
    rest = list(KF['perch' if art else 'upright'])
    x, y = P['perch']
    if p == 2:
        T.sprite(KF['go'], P['go'][0], P['go'][1] + 8, KINK)
    elif p == 3:
        T.sprite(KF['dive'], P['dive'][0], P['dive'][1] + 10, KINK)
    elif p in (4, 5):
        T.sprite(KF['wash' if p == 4 else 'drops'], P['dip'][0] - 3, P['dip'][1], KINK)
    elif p == 6:
        T.sprite(KF['up'], P['up'][0][0], P['up'][0][1] + 7, KINK, flip=True)
    elif p == 7:
        T.sprite(KF['home'], P['up'][1][0], P['up'][1][1] + 8, KINK, flip=True)
    else:
        if p in (1, 25, 27):                                             # it crouches: the head comes down a row
            rest = rest[:7] + rest[8:]
        if 8 <= p <= 12:                                                 # the fish hangs from its bill
            for i, bit in ((4, 'fF'), (5, 'fFF'), (6, '.fF'), (7, '..F'), (8, '.F.F')):
                rest[i] = bit + rest[i][len(bit):]
        elif p in (13, 14):                                              # and is turned to go down
            rest[2] = 'ff' + rest[2][2:]
        T.sprite(rest, x, y + 12, KINK)


def scene(art, p):
    P = PLAN[art]
    im, chimney = LAND[art][0].copy(), LAND[art][1]
    im = smoke(im, art, p, chimney)
    im = mist(im, art, p)
    im = canal_mist(water(art, p, im), art, p)
    U = Tones()
    moored(U, art)
    U.lay(im)
    U = Tones()
    for x in punts(art, p):
        punt(U, x, P['punt'][0], p)
    double(im, U, art, p)
    U.lay(im)
    for x in punts(art, p):
        stove_smoke(im, x + 24, P['punt'][0] - 13, p)
    ice(im, art)
    U = Tones()
    if p in (DIP, DIP + 1):
        kingfisher(U, art, p)
        near(U, art)
    else:
        near(U, art)
        kingfisher(U, art, p)
    U.lay(im)
    return im


LAND = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        LAND[art] = land(art)
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canal')


if __name__ == '__main__':
    skies = {'spree morning': [(y, pk.shade('de_spree_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
