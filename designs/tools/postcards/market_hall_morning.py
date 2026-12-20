"""market-hall-morning: an old brick market hall on Saturday: pumpkins, cheese wheels, a stack of bacon buns, a fiddler, baskets on arms; Ontario, on a 64x64 LED panel.

The picture. A clear October Saturday morning in an Ontario town, seen from across the square in front of its old market hall. The hall is two storeys of red brick under a low hipped roof of
blue-grey slate with two chimneys: a pale stone cornice and string course, stone quoins at the corners, a row of round-headed windows upstairs whose dark glass holds a corner of sky, and at the
ground a row of five tall round-arched openings, the middle one wider, with the market lit warm inside them and counters of produce. A scarlet maple stands at the left and an orange and gold
one at the right. On the square of pink granite setts the market has come outside: a heap of pumpkins (orange, a pale one, a gold one) on the left, a table under a cream and green awning with
a cheese board on it (a wheel on its side, a wide wheel with a wedge cut out, a small wheel in front), and a red-clothed table with a low tray of bacon buns. A shopper in a mustard jumper waits between the stalls with a basket on his arm; at the
right a fiddler in a green jacket plays to the square. Nothing carries a name, a sign, a letter or a flag.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a shopper in a plum coat, a basket of leeks and apples on her arm, walks along the front edge of the square,
below the other people's heads, past the stalls and the fiddler, and out at the right; the square is quiet for a while; she comes in again from the left and reaches her place at frame 0. All the while the fiddler bows, a
stroke of eight poses.

The face. The clock sits in the clear sky. The hall's roof keeps below row 28 between the side columns; the maples rise only in the side columns; everything that moves is low on the panel.
The face's square is shallower, so its hall stands farther off and its people are drawn smaller (rows left out of the same drawings).

Scale (a person is 1.7 m). The eye is 1.6 m up, the horizon on row 44 of the art; a point on the square whose foot is on row y is (y - 44) / 1.6 px a metre. The hall's front is about 21 m off
(3.1 px a metre): 9 m to the cornice is 28 rows, its arches 4 m. The stalls stand on row 55 (6.9 px a metre): a table 0.8 m is 6 rows, an awning 2.2 m about 15. The fiddler and the waiting
shopper stand on row 57 (8.1 px a metre): 14 rows, drawn 15. The walker keeps to the front edge, her feet on row 63, drawn 15 rows (a little small for that depth, so that her
head passes below theirs). Pumpkins 30-50 cm are 4-7 px.

Ramps (on_*) and the helpers beat, vn, ease, colours, whole, Tones, poly, uncross, inks, curve, veil and sky are copied from the opener (algonquin_canoe_maples.py on ontario-a). Here: `roof`,
`facade` (with `bays` and `inside`), `square`, `shadow`, `maple`, `pumpkins`, `table`, `awning`, `cheese` (with `wheel` and `cut_drum`), `buns`, the people (`FIDDLER` with its `BOW`, `WALKER`, `SHOPPER`) and `drop`, which
makes the face's smaller figures by leaving rows out."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'market-hall-morning'
FRAMES, SPEED = 48, 200
META = {"title": "Market Morning", "category": "creative",
        "description": "A Saturday morning at an old brick market hall in Ontario: pumpkins heaped by the arches, cheese wheels stacked on a table, a pile of bacon buns, a fiddler playing and shoppers with baskets on their arms. "
                       "#ontario #market #pixelart"}
# the series' text pair for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

pk.register_ramps({
    # ---- skies
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), haze (9-10)
    'on_day': pk.make_ramp(['#163A98', '#2858BA', '#4A84D4', '#88B4E6', '#C6DEF2', '#F4F2EA']),
    # soft overcast and cloud-broken day: slate (0-3), grey lilac (4-6), pearl (7-10)
    'on_overcast': pk.make_ramp(['#2C3252', '#4E5676', '#7A829E', '#A8AEC4', '#D2D4E0', '#F6F4F0']),
    # sunset and dusk to blue hour: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'on_dusk': pk.make_ramp(['#121848', '#302E70', '#644488', '#BC5E80', '#F49870', '#FFDCA2']),
    # rain at dusk: ink (0-2), slate (3-5), wet grey (6-8), pale (9-10)
    'on_rain': pk.make_ramp(['#0C1224', '#1C263E', '#323E5A', '#545E7A', '#8A90A6', '#C8C8D0']),
    # starry night: ink (0-2), night blue (3-5), stars and the moon (8-10)
    'on_night': pk.make_ramp(['#04061A', '#0A1236', '#162652', '#30467C', '#7A8CBC', '#EEF0FF']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'on_haze': pk.make_ramp(['#2A3468', '#4A5486', '#76739C', '#A496AE', '#CCBCC6', '#EEE4E6']),
    # ---- trees
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'on_scarlet': pk.make_ramp(['#2C0C28', '#64142E', '#A8202C', '#E0382A', '#FF7A4C', '#FFD0AE']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'on_ember': pk.make_ramp(['#34122A', '#782A28', '#C04E20', '#F2841E', '#FFB64E', '#FFE8B2']),
    # gold maple, birch and aspen gold: olive shade (0-2), ochre (3-4), gold (5-6), lemon lit (7-10)
    'on_gold': pk.make_ramp(['#382A28', '#785424', '#BC8A1C', '#ECBC2A', '#FFE07A', '#FFF6D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'on_spruce': pk.make_ramp(['#08121E', '#0E2430', '#1A3C40', '#2C5A4E', '#5A8670', '#A8C8A8']),
    # cedar and white pine, greener: (0-2) shade, (3-5) green, (6-10) lit
    'on_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # birch bark, white paint: blue grey (0-3), grey (4-6), white (7-10)
    'on_birch': pk.make_ramp(['#2A2C3E', '#585C72', '#9294A8', '#C8C8D2', '#ECEAE6', '#FFFFFA']),
    # blueberry scrub, sumac: deep wine (0-2), crimson (3-5), rose lit (6-10)
    'on_scrub': pk.make_ramp(['#200C22', '#4A1430', '#7E1E36', '#B23440', '#E46C5C', '#FFC0A4']),
    # ---- water
    # deep lake blue: ink (0-2), deep blue (3-5), blue (6-7), pale shine (8-10)
    'on_lake': pk.make_ramp(['#060C26', '#0C1C44', '#183264', '#2C528C', '#6A90C0', '#C8DCF0']),
    # turquoise shallows: deep teal (0-2), teal (3-5), turquoise (6-8), foam (9-10)
    'on_shallows': pk.make_ramp(['#0C283C', '#125866', '#1C8C90', '#4CBEB2', '#A0E6D6', '#EEFFF6']),
    # ---- rock
    # pink granite, with grey blue in its cracks and shade: blue grey (0-2), mauve (3-4), pink (5-7), pale (8-10)
    'on_granite': pk.make_ramp(['#1E2236', '#464A64', '#80707E', '#B88A88', '#E0B4A4', '#FAE2D4']),
    # grey granite and slate: (0-2) shade, (3-6) grey, (7-10) lit
    'on_greystone': pk.make_ramp(['#1A1E2E', '#3C4256', '#666E86', '#96A0B2', '#C8CED8', '#F2F4F6']),
    # white quartzite (Killarney): blue shade (0-3), pale grey (4-6), white (7-10)
    'on_quartzite': pk.make_ramp(['#383C5A', '#747A98', '#AEB4CA', '#DCE0EA', '#F4F4F6', '#FFFFFF']),
    # white limestone (Niagara escarpment, Bruce): warm grey shade (0-3), buff (4-6), cream (7-10)
    'on_limestone': pk.make_ramp(['#383230', '#6C6258', '#9E9482', '#CCC2AC', '#ECE4CE', '#FFFAEE']),
    # ---- town
    # wet street at dusk: ink (0-2), slate (3-5), sheen (6-10)
    'on_wet': pk.make_ramp(['#0A0C16', '#1A1E2E', '#2E3446', '#4C5266', '#7E8296', '#C4C6D0']),
    # red brick: shade (0-2), brick (3-5), lit (6-10)
    'on_brick': pk.make_ramp(['#24101A', '#5A1E22', '#8E3428', '#BE5A3A', '#E08E64', '#F8CCA8']),
    # warm lamplight, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'on_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # mist, steam, spray (laid as a veil toward one pale step)
    'on_mist': pk.make_ramp(['#5A6890', '#8A96B4', '#B6BED2', '#DCE0EA', '#F2F2F4', '#FFFFFF']),
    # ---- things and people (cloth, skin, wood, steel), copied from Idaho's opener with their names changed
    'on_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'on_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'on_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'on_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'on_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'on_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'on_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'on_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'on_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'on_wood': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    'on_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
FINE = ('on_day', 'on_overcast', 'on_dusk', 'on_rain', 'on_night', 'on_haze', 'on_lake')      # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light and mirrors follow each material's own ramp. A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def veil(im, thick, ramp='on_mist', step=8.0, most=0.85, levels=6):
    """Lay mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# ---- sky and far hills

def sky(T, stops, ramp='on_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift) round the low sun's side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the hall: an old two-storey market hall of red brick seen front on across its square, a low hipped slate roof, a pale stone cornice, string course and sills, a row of round-headed
# windows upstairs and a row of tall round-arched openings at the ground, the middle one wider, the market lit inside them

def bays(P):
    """The ground storey's openings as (left, right) columns, piers between: five, the middle one wider."""
    x, pier, wide, mid = P['x0'], P['pier'], P['open'], P['mid']
    out = []
    x += pier
    for i in range(5):
        w = mid if i == 2 else wide
        out.append((x, x + w - 1))
        x += w + pier
    return out


def hall_span(P):
    b = bays(P)
    return b[0][0] - P['pier'], b[-1][1] + P['pier']


def roof(T, P):
    """A low hipped roof of blue-grey slate: the front slope a little lit, the right hip lit by the sun on the right, the left hip in shade, a pale ridge, faint courses of slate; two brick chimneys
    on the ridge where the panel has room for them."""
    x0, x1 = hall_span(P)
    ridge, eave, over, inset = P['ridge'], P['eave'], P['over'], P['hip']
    for y in range(ridge, eave + 1):
        k = (y - ridge) / max(1, eave - ridge)
        a = x0 - over + (1 - k) * inset
        b = x1 + over - (1 - k) * inset
        for x in range(int(np.ceil(a)), int(np.floor(b)) + 1):
            s = 4.2 - 0.25 * (y - ridge) - 0.4 * ((y - ridge) % 2 == 0)
            if y == ridge:
                s = 6.6
            elif x < a + 2:
                s = 2.6
            elif x > b - 2:
                s = 5.6
            if y == eave:
                s = 2.0
            T.dot(x, y, 'on_steel', s)
    for cx in P.get('chimneys', ()):
        for y in range(ridge - 4, ridge + 1):
            T.dot(cx, y, 'on_brick', 3.0)
            T.dot(cx + 1, y, 'on_brick', 4.6)
        T.dot(cx - 1, ridge - 4, 'on_limestone', 5.0)
        T.dot(cx, ridge - 4, 'on_limestone', 6.0)
        T.dot(cx + 1, ridge - 4, 'on_limestone', 6.6)
        T.dot(cx + 2, ridge - 4, 'on_limestone', 6.6)


def facade(T, P):
    """The brick front: courses a step darker every second row, stone dressings, the windows' dark glass with a corner of sky, and the arches' warm insides with the market's stalls in them."""
    x0, x1 = hall_span(P)
    top, string, base = P['cornice'], P['string'], P['base']
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= base)
    brick = 4.0 + 0.5 * (vn(XX / 2.0, YY / 1.0, 1.0, 71) - 0.5) - 0.6 * (YY % 2 == 1) + 0.25 * (XX > x1 - 3)
    T.put(on, 'on_brick', whole(brick, 2))
    # the corners' stone quoins, long and short by turns
    for y in range(top + 1, base - 1):
        w = 2 if ((y - top) // 2) % 2 == 0 else 1
        for d in range(w):
            T.dot(x0 + d, y, 'on_limestone', 4.8)
            T.dot(x1 - d, y, 'on_limestone', 6.0)
    T.put((XX >= x0 - 1) & (XX <= x1 + 1) & (YY == top), 'on_limestone', 7.2)
    T.put((XX >= x0) & (XX <= x1) & (YY == top + 1), 'on_brick', 2.2)
    T.put(on & (YY == string), 'on_limestone', 6.6)
    T.put(on & (YY == string + 1), 'on_brick', 2.6)
    T.put(on & (YY >= base - 1), 'on_greystone', np.where(YY == base - 1, 5.2, 3.8))
    for i, (a, b) in enumerate(bays(P)):
        cx = (a + b) / 2.0
        r = (b - a + 1) / 2.0
        spring = P['arch'] + r
        hole = (np.abs(XX - cx) < r) & (YY >= P['arch']) & (YY <= base - 2) & ((YY >= spring) | (((XX - cx) / r) ** 2 + ((YY - spring) / r) ** 2 < 1.0))
        ring = (np.abs(XX - cx) < r + 1) & (YY >= P['arch'] - 1) & (YY < spring) & (((XX - cx) / (r + 1)) ** 2 + ((YY - spring) / (r + 1)) ** 2 < 1.0) & ~hole
        T.put(ring, 'on_limestone', 6.4)
        inside(T, hole, a, b, P, i)
        ww = P['win'] + (2 if i == 2 else 0)
        wa = int(round(cx - (ww - 1) / 2.0))
        for y in range(P['wtop'], P['wbot'] + 1):
            for x in range(wa, wa + ww):
                if y == P['wtop'] and x in (wa, wa + ww - 1):
                    continue
                corner = (x == wa + (0 if y > P['wtop'] else 1)) and y <= P['wtop'] + 1
                T.dot(x, y, 'on_lake', 5.6 if corner else 2.4 if y < P['wtop'] + 3 else 2.0)
        for x in range(wa - 1, wa + ww + 1):
            T.dot(x, P['wbot'] + 1, 'on_limestone', 6.8)
        for x in range(wa + 1, wa + ww - 1):
            T.dot(x, P['wtop'] - 1, 'on_brick', 5.6)
        T.dot(wa - 1, P['wtop'], 'on_brick', 5.6)
        T.dot(wa + ww, P['wtop'], 'on_brick', 5.6)


def inside(T, hole, a, b, P, i):
    """The inside of an arch: the market lit warm through the hall, brightest at head height in the middle, darker at the sides and under the arch's head; low down a dark counter."""
    cx = (a + b) / 2.0
    w = b - a + 1
    side = np.abs(XX - cx) / (w / 2.0)
    s = 5.4 - 1.6 * side ** 2 - 0.5 * np.clip(P['arch'] + w / 2.0 + 1 - YY, 0, 9)
    T.put(hole, 'on_lamp', whole(np.clip(s, 1.2, 5.6), 2))
    c = P.get('counter', 4)
    cnt = hole & (YY >= P['base'] - c)
    T.put(cnt, 'on_wood', whole(2.2 - 0.3 * (YY - (P['base'] - c)), 2))


def square(T, P):
    """The market square of pink granite setts in the morning sun: paler far off, deeper toward us, a faint grain laid in perspective rows."""
    on = YY > P['base']
    d = (YY - P['base']) / (N - P['base'])
    s = 6.2 - 1.6 * d + 0.5 * (vn(XX / (1.5 + 6 * d), YY / 0.7, 1.0, 81) - 0.5)
    T.put(on, 'on_granite', whole(s, 2))


def shadow(T, x0, x1, row, rows=1):
    """A soft shadow on the setts, cast to the left and toward us by the sun high on the right."""
    for j in range(rows):
        for x in range(int(x0), int(x1) + 1):
            if 0 <= row + j < N and 0 <= x < N and T.names[T.name[row + j, x]] == 'on_granite':
                T.step[row + j, x] = max(0.0, T.step[row + j, x] - 1.4)


# ---- the maples beside the hall: a dark crown first, then overlapping billows each lit at its upper right (the sun is high on the right), a trunk with a lit right edge and two limbs into the crown

def maple(T, trunk, crown, seed, ramps, clip=None):
    tx, ty0, ty1 = trunk
    cx, cy, rx, ry = crown
    for y in range(ty0, ty1 + 1):
        T.dot(tx - 1, y, 'on_wood', 1.0)
        T.dot(tx, y, 'on_wood', 1.8)
        T.dot(tx + 1, y, 'on_wood', 3.2)
    T.dot(tx - 2, ty1, 'on_wood', 1.0)
    T.dot(tx + 2, ty1, 'on_wood', 2.4)
    # two limbs leaving the trunk into the crown, one to each side
    for i in range(1, 5):
        T.dot(tx - 1 - i, ty0 - i, 'on_wood', 1.4)
        T.dot(tx + 1 + (i + 1) // 2, ty0 - 1 - i, 'on_wood', 2.8)
    body = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 + 0.5 * (vn(XX / 2.0, YY / 2.0, 1.0, seed) - 0.5) < 1
    if clip is not None:
        body &= clip
    T.put(body, 'on_scarlet', whole(1.4 + 0.6 * vn(XX / 2.0, YY / 2.0, 1.0, seed + 1), 2))
    for i in range(40):
        a = 2 * np.pi * _hash(float(i), 1.0, seed)
        q = np.sqrt(_hash(float(i), 2.0, seed))
        bx, by = cx + 0.85 * rx * q * np.cos(a), cy + 0.85 * ry * q * np.sin(a)
        r = 1.6 + 1.4 * _hash(float(i), 3.0, seed)
        u, v = (XX - bx) / (r * 1.1), (YY - by) / r
        turn = np.arctan2(v, u)
        dd = np.hypot(u, v) - 0.12 * np.sin(5 * turn + i)
        here = (dd < 1) & body
        lit = np.hypot(u - 0.45, v + 0.5)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2)
        tone = tone - 1.4 * float(np.clip(0.5 * ((cx - bx) / rx + (by - cy) / ry), 0, 1))
        ramp = ramps[int(_hash(float(i), 4.0, seed) * len(ramps))]
        T.put(here, ramp, whole(tone, 2))


# ---- the stalls on the square

def pumpkins(T, heap):
    """A heap of pumpkins: each a round, a little wider than tall, with upright ribs a step darker, lit at its upper right, a short stem; drawn from the back of the heap to the front."""
    for cx, cy, rx, ry, ramp, base in heap:
        u, v = (XX - cx) / rx, (YY - cy) / ry
        on = u ** 2 + v ** 2 < 1
        lit = np.hypot(u - 0.45, v + 0.55)
        tone = base + np.select([lit < 0.5, lit < 1.0], [1.6, 0.6], -0.8)
        rib = (np.abs(np.abs(u) - 0.5) < 0.5 / rx) & (np.abs(v) < 0.8)
        T.put(on, ramp, whole(tone - 1.2 * rib, 2))
        T.put(on & (YY == np.floor(cy + ry - 0.5)), ramp, whole(base - 1.6, 2))
        sx, sy = int(round(cx + 0.2)), int(np.floor(cy - ry + 0.2))
        T.dot(sx, sy, 'on_pine', 2.4)
        if ry > 2.4:
            T.dot(sx, sy - 1, 'on_pine', 3.4)


def table(T, x0, x1, top, foot, cloth='on_teal'):
    """A trestle table under a cloth to the ground: a lit top edge, the cloth's front in shade, darker at its hem, and its short shadow on the setts to the left."""
    for y in range(top, foot + 1):
        for x in range(x0, x1 + 1):
            T.dot(x, y, cloth, 5.6 if y == top else 3.6 - 0.2 * (y - top) + (0.6 if x == x1 else 0.0))
    shadow(T, x0 - 2, x1 - 2, foot + 1)


def wheel(T, cx, cy, r):
    """A cheese wheel standing on its side: a round face of ochre cloth rind, a darker ring at its edge, lit toward the upper right."""
    d = np.hypot(XX - cx, YY - cy)
    on = d < r
    lit = ((XX - cx) - (YY - cy)) / max(r, 1.0)
    T.put(on, 'on_gold', whole(np.where(d > r - 1, 2.6, 4.4 + 1.2 * (lit > 0.6)), 2))


def cut_drum(T, x0, w, foot, cut):
    """A wide wheel lying flat with a wedge cut out at the front: its side of orange rind, its top deep cheddar gold, and in the notch the pale cut faces. cut: the notch's first column."""
    for y in (foot - 1, foot):
        for x in range(x0, x0 + w):
            if y == foot and x in (x0, x0 + w - 1):
                continue
            T.dot(x, y, 'on_ember', 3.2 if y == foot else (3.8 if x < x0 + w - 2 else 5.0))
    for x in range(x0, x0 + w):
        T.dot(x, foot - 2, 'on_gold', 5.0 if x < x0 + w - 2 else 6.2)
    for x in range(x0 + 1, x0 + w - 1):
        T.dot(x, foot - 3, 'on_gold', 5.4 if x < x0 + w - 2 else 6.4)
    for y in (foot - 2, foot - 1, foot):
        T.dot(cut, y, 'on_gold', 7.0)
        T.dot(cut + 1, y, 'on_gold', 8.0)
    T.dot(cut + 1, foot - 3, 'on_gold', 7.0)


def cheese(T, back, front, drum):
    """The cheese board: a big wheel standing on its side at the back, a wide wheel lying flat with a wedge cut out, a small wheel on its side in front of it."""
    wheel(T, *back)
    cut_drum(T, *drum)
    wheel(T, *front)


def awning(T, x0, x1, top, foot):
    """A plain market awning on two thin posts: a canvas in cream and green stripes three rows deep, widening a column each side as it slopes down, the stall's back in its shade under it
    down to the table. The posts stop under the canvas, so nothing crosses."""
    for y in range(top + 3, foot + 1):
        for x in range(x0 + 1, x1):
            T.dot(x, y, 'on_wood', 1.2 + (0.4 if x == x1 - 1 else 0.0))
    for y in range(top, top + 3):
        for x in range(x0 - (y > top), x1 + 1 + (y > top)):
            stripe = ((x - x0) // 2) % 2 == 0
            T.dot(x, y, 'on_white' if stripe else 'on_pine', (6.4 if stripe else 4.4) - 0.9 * (y - top) + (0.6 if x >= x1 - 1 else 0.0))
    for x in (x0, x1):
        for y in range(top + 3, foot + 1):
            T.dot(x, y, 'on_wood', 2.2 if x == x0 else 4.0)


# a bacon bun, 3 px: a toasted top, the pink slice of peameal bacon showing right across it, the bun's base
BUN = ['oOo',
       'ppP',
       'bbb']
BUN_INK = dict(o=('on_fur', 3.8), O=('on_fur', 5.2), p=('on_scrub', 6.8), P=('on_scrub', 7.6), b=('on_fur', 2.8))


def buns(T, x, foot, n=3):
    """A low wide tray of small bacon buns on a dark board: a front row of n whole buns, each 3 px with a column of gap, and behind it a second row of n showing only their toasted tops,
    set half a bun over so the tops run as one broken band."""
    for x_ in range(x - 1, x + 4 * n + 1):
        T.dot(x_, foot + 1, 'on_wood', 2.0)
    for k in range(n):
        for i, s in enumerate((3.8, 5.0, 4.4)):
            T.dot(x + 2 + 4 * k + i, foot - 3, 'on_fur', s - 0.6)
    for k in range(n):
        T.sprite(BUN, x + 4 * k, foot, BUN_INK)


# ---- people (a person is 1.7 m): near the stalls 8 px a metre, 14 rows. Each has a neck, a lit cheek, soft eyes a step under the skin, sleeves two rows thick, plain modern clothes.

# the fiddler, deep brown skin, in profile facing left toward the stalls, the fiddle out from under the chin to the left hand, the bow in the right hand in front of the chest.
# h hair, H its lit edge, s skin, c lit cheek, e eye, n neck, F fiddle, f its shade, d its neck and scroll, k hand, a sleeve, j J green jacket (shade, lit), q Q jeans, z shoes
FIDDLER = ['....hhh....',
           '...shhhH...',
           '..sesEhH...',
           '...sccH....',
           'ddFFFFnjj..',
           'kkffFFjjjJ.',
           '.aaajjjjjJ.',
           '...jjjjjJJ.',
           '....jjjjJ..',
           '....jjjjJ..',
           '....qqqQ...',
           '....qq.Q...',
           '....qq.Q...',
           '....qq.Q...',
           '...zzz.zz..']
FIDDLER_INK = dict(h=('on_fur', 0.6), H=('on_fur', 2.6), s=('on_skin', 3.6), c=('on_skin', 5.0), e=('on_skin', 1.4), E=('on_skin', 2.6), n=('on_skin', 2.6), F=('on_ember', 4.4), f=('on_ember', 3.0),
                   d=('on_fur', 1.0), k=('on_skin', 3.8), a=('on_pine', 3.0), j=('on_pine', 3.4), J=('on_pine', 5.2), q=('on_denim', 1.6), Q=('on_denim', 2.8), z=('on_steel', 1.0))
# the bow, from the right hand in front of the chest up across the fiddle by the bridge, sliding along its length over a stroke of eight poses: its two ends from the sprite's corner
BOW = [((5, 8), (-2, 1)), ((5, 8), (-2, 1)), ((5, 8), (-2, 1)), ((6, 9), (-1, 2)), ((6, 9), (-1, 2)), ((6, 9), (-1, 2)), ((6, 9), (-1, 2)), ((5, 8), (-2, 1))]


def drop(rows, gone):
    """A smaller drawing of a figure for the face, where the square is shallower: the listed rows left out, so the edges stay crisp."""
    return [r for i, r in enumerate(rows) if i not in gone]


def fiddler_rows(p):
    """The fiddler at pose p with the bow drawn in: w the bow's hair and stick, k the hand on it."""
    rows = [list(r) for r in FIDDLER]
    (ax, ay), (bx, by) = BOW[p % len(BOW)]
    n = max(abs(bx - ax), abs(by - ay))
    for i in range(n + 1):
        t = i / n
        x, y = int(round(ax + (bx - ax) * t)), int(round(ay + (by - ay) * t))
        if 0 <= x < len(rows[0]) and 0 <= y < len(rows):
            rows[y][x] = 'w'
    rows[ay][ax] = 'k'
    return [''.join(r) for r in rows]


def fiddler(T, x, foot, p, gone=()):
    rows = drop(fiddler_rows(p), gone)
    T.sprite(rows, x, foot, dict(FIDDLER_INK, w=('on_wood', 7.6)))
    shadow(T, x - 3, x + 6, foot + 1)


# a shopper walking right, fair skin, brown hair to the shoulders, a plum coat, a wicker basket on her near forearm with leeks and red apples in it; four poses of the walk
# h hair, H lit hair, s skin, c lit cheek, e eye, n neck, m M coat, a sleeve, k hand, B basket, b its shade, g leek green, r apple, q jeans, z boots
WALKER_TOP = ['..hhh...',
              '.hhhHh..',
              '.hhsse..',
              '.hhscs..',
              '..nns...',
              '.mmMMM..',
              '.mmmMa..',
              '.mmmBaB.',
              '.mmBggB.',
              '.mmBrBB.',
              '.mmbBBb.']
WALKER_LEGS = [['..qqq...', '.qq.q...', '.q...q..', 'q....q..', 'zz...zz.'],
               ['..qq....', '..qq....', '..qq....', '..qq....', '..zzz...'],
               ['..qqq...', '..q.qq..', '.q...q..', '.q...q..', 'zz...zz.'],
               ['..qq....', '..qq....', '..qq....', '..qq....', '..zzz...']]
WALKER_INK = dict(h=('on_fur', 2.4), H=('on_fur', 4.4), s=('on_skin', 8.0), c=('on_skin', 9.0), e=('on_skin', 5.0), n=('on_skin', 7.0), m=('on_plum', 2.6), M=('on_plum', 4.0),
                  a=('on_plum', 3.2), B=('on_wood', 5.6), b=('on_wood', 4.0), g=('on_pine', 4.6), r=('on_red', 4.6), q=('on_denim', 2.2), z=('on_fur', 0.8))


def walker(T, x, foot, p, gone=()):
    rows = drop(WALKER_TOP + WALKER_LEGS[p % 4], gone)
    T.sprite(rows, x, foot, WALKER_INK)
    shadow(T, x - 2, x + 4, foot + 1)


# a shopper standing at the bun stall, facing right, tan skin, short black hair, a mustard jumper, a basket on his arm held out in front
SHOPPER = ['..hHH...',
           '.hhhhs..',
           '.hhsse..',
           '..hscs..',
           '..nns...',
           '.yyYYY..',
           '.yyyYa..',
           '.yyyYaa.',
           '.yyyBkB.',
           '.yyBgrB.',
           '..qqbb..',
           '..qqq...',
           '..qqq...',
           '..qqq...',
           '..zzzz..']
SHOPPER_INK = dict(h=('on_fur', 0.8), H=('on_fur', 2.8), s=('on_skin', 6.2), c=('on_skin', 7.4), e=('on_skin', 3.4), n=('on_skin', 5.2), y=('on_yellow', 3.0), Y=('on_yellow', 4.6), a=('on_yellow', 3.6),
                   k=('on_skin', 6.0), B=('on_wood', 5.6), b=('on_wood', 4.0), g=('on_pine', 4.6), r=('on_ember', 5.0), q=('on_steel', 2.4), z=('on_fur', 0.8))


# ---- the plan of each version (x, row)

PLAN = {
    True: dict(
        sky=[(0, 5.2), (10, 6.6), (24, 7.8), (34, 8.4)],
        hall=dict(x0=5, pier=3, open=7, mid=9, ridge=13, eave=20, over=2, hip=9, cornice=21, wtop=24, wbot=31, win=3, string=34, arch=37, base=49, chimneys=(17, 45), counter=2),
        maples=[((3, 33, 51), (5, 17, 9.5, 16.0), 91, ('on_scarlet', 'on_scarlet', 'on_ember')),
                ((61, 36, 51), (61, 24, 6.5, 13.0), 93, ('on_ember', 'on_gold', 'on_ember'))],
        heap=[(10, 51.5, 2.8, 2.2, 'on_ember', 5.0), (15, 51.0, 3.0, 2.4, 'on_orange', 4.6),
              (9, 55.0, 3.4, 2.6, 'on_orange', 4.8), (15, 55.0, 3.4, 2.8, 'on_ember', 5.0), (19, 55.5, 2.2, 1.9, 'on_white', 4.6)],
        awning2=(21, 32, 37, 47), table=(21, 32, 48, 54), cheese=((23.5, 45.0, 2.6), (26.5, 46.0, 1.8), (26, 7, 47, 29)),
        bun_table=(38, 49, 49, 55), buns=(38, 48, 3),
        fiddler=(52, 57), shopper=(32, 57), walker=(63, 63), walk_from=0, gone=dict(walker=(12,))),
    False: dict(
        sky=[(0, 4.4), (4, 5.0), (26, 6.2), (40, 6.8)],
        hall=dict(x0=10, pier=2, open=6, mid=8, ridge=28, eave=31, over=2, hip=5, cornice=32, wtop=34, wbot=38, win=2, string=40, arch=43, base=53, counter=2),
        maples=[((3, 40, 54), (4, 29, 6.5, 13.0), 91, ('on_scarlet', 'on_scarlet', 'on_ember')),
                ((60, 42, 54), (60, 33, 5.0, 10.5), 93, ('on_ember', 'on_gold', 'on_ember'))],
        heap=[(11, 55.5, 2.4, 1.9, 'on_ember', 5.0), (15.5, 55.0, 2.6, 2.1, 'on_orange', 4.6),
              (9.5, 58.5, 3.0, 2.3, 'on_orange', 4.8), (15, 58.5, 3.0, 2.4, 'on_ember', 5.0), (19, 59.0, 2.2, 1.7, 'on_white', 4.6)],
        awning2=(22, 30, 45, 51), table=(22, 30, 52, 58), cheese=((23.5, 49.6, 2.1), (25.6, 50.3, 1.5), (25, 6, 51, 28)),
        bun_table=(38, 45, 53, 59), buns=(39, 52, 2),
        fiddler=(48, 59), shopper=(31, 59), walker=(63, 63), walk_from=0,
        gone=dict(fiddler=(7, 11, 12), walker=(6, 11, 12, 13), shopper=(6, 11, 12))),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)
SIDES = ~((YY < 28) & (XX >= 10) & (XX <= 54))

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        h = P['hall']
        roof(T, h)
        facade(T, h)
        square(T, h)
        for trunk, crown, seed, ramps in P['maples']:
            maple(T, trunk, crown, seed, ramps, clip=None if art else SIDES)
        pumpkins(T, P['heap'])
        awning(T, *P['awning2'])
        table(T, *P['table'])
        cheese(T, *P['cheese'])
        table(T, *P['bun_table'], cloth='on_red')
        buns(T, *P['buns'])
        T.sprite(drop(SHOPPER, P['gone'].get('shopper', ())), P['shopper'][0], P['shopper'][1], SHOPPER_INK)
        shadow(T, P['shopper'][0] - 2, P['shopper'][0] + 4, P['shopper'][1] + 1)
        uncross(T)
        _STILL[art] = T
    return _STILL[art]


LAP = 96          # the walker's round: 3 px a pose, hidden for the part beyond the panel's edges


def walker_x(p, art):
    return (PLAN[art]['walk_from'] + 3 * p + 16) % LAP - 16


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    fiddler(T, P['fiddler'][0], P['fiddler'][1], p, P['gone'].get('fiddler', ()))
    walker(T, walker_x(p, art), P['walker'][1], p, P['gone'].get('walker', ()))
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'market')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(48, 101)) >= 4.55
    skies = {'market morning': [(y, pk.shade('on_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
