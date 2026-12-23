"""eureka-springs-steps: misty dusk in Eureka Springs, Arkansas: painted Victorian houses stacked up a wooded hill, a stone stair turning between them, a small tram coming round the bend, on a 64x64 LED panel.

The picture. We look across a narrow street from upstairs on its other side. The street bends round the foot of the hill and goes out of sight behind the last shop, at the left, inside a low limestone
wall. Shops stand on it, a rose painted one with a balcony and a stone one with jars in its window; behind their roofs the hill climbs to the right, house over house, each plumb on its own level, in
blue, sage, rose and cream, with copper oaks between. A long limestone stair goes up from the street, straight away from us as far as a landing with a lamp, and from there to the right along a wall, with
an iron handrail, to a lane in front of the upper houses. Near us at the right is the corner of a house on our side, and a neighbour on its balcony with a watering can and a fern.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The tram comes round the bend toward us, turns, waits a moment at the stair and goes out behind the neighbour's balcony.
As it draws clear someone in a yellow coat starts up the stair with a bag, rests on the landing, climbs the second flight and is gone behind the near house. Six windows (five on the face) come on and dim away one after another.
The neighbour waters the fern, then holds the can and looks on. One of a couple at a shop window turns to the other. A cat on a step watches the street. Mist slides between the roofs.

How the loop closes. The tram leaves behind the balcony, the street is empty for a third of the loop, and it comes round the bend again, as on its next round. The person in yellow is out of sight behind the near
house before the next one, dressed alike, comes out from behind the tram: one person a tram. Each window's light is timed round the loop. The mist is one bank that drifts a pixel a pose and
a second, half a loop behind, which fades in as the first fades out, so that it never jumps back.

The face. Plain dusk sky holds the clock and date in the light pair; the hill keeps low under them and climbs only at the right, beside them; nothing moves above row 29 there.

The place. The town centre lies in a narrow valley, its houses climbing both sides; its streets wind and few cross at a right angle; walls, walks and public stairs are native limestone. The streetcars, and their
rails and wire, went in the 1920s; the trolleys and open-sided trams of today run on rubber tyres. All the houses, shops and the tram are invented, and nothing carries letters.

Scale. Art: the eye 8 m up, its level at row 18; the shops at 3.0-4.1 px a metre (a storey 3 m = 10 rows, a door with its light 2.6 m = 9), the tram 7.3 m long at 3.7 px a metre = 27 px as it waits,
and 12 rows for about 2.9 m, a row over true so that its passengers show; people in the street 9 rows, about a quarter over true; the lane's houses about 2 px a metre, the neighbour 9. A step of 0.18 m is
half a pixel: each drawn step stands for two to four. Face: the tram 21 x 10 px, people 7 rows, the neighbour as in the art.

From the opener (`hawksbill_crag.py`) and Bathhouse Row: the ar_* ramps, the light text pair, `Tones` and the painting helpers, `glow`. New here: `Town` (tones that remember their distance, for the mist),
`house`, `porch`, `window`, `masonry`, `flight_up` and `flight_side` (a stair from its foot and from the side), `tram` (its side and face in any proportion, for a bend), `mist`, `road`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'eureka-springs-steps'
FRAMES, SPEED = 48, 200
META = {"title": "The Crooked Town", "category": "creative",
        "description": "Misty dusk in Eureka Springs, Arkansas: painted Victorian houses climb a steep wooded hill, a long stone stair turns between them, shop windows glow and a small red tram comes round the bend. "
                       "#arkansas #eurekasprings #pixelart"}
# the series' light text pair, for dusk and night skies
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # the series' ramps, from its opener
    'ar_dusk': pk.make_ramp(['#17193A', '#2A2C56', '#484674', '#7C5E86', '#CE7C78', '#FBB888']),
    'ar_night': pk.make_ramp(['#080C1E', '#101A36', '#1C2C52', '#34486E', '#667A98', '#C6CCD0']),
    'ar_mist': pk.make_ramp(['#46587A', '#6C82A2', '#98AABE', '#C4C8C8', '#EADCC2', '#FFF3DA']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_brick': pk.make_ramp(['#28182C', '#542C3A', '#86463E', '#B26C50', '#D89C76', '#F6D2AC']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_millred': pk.make_ramp(['#280E20', '#5C1828', '#982A2A', '#C84C36', '#EA8A60', '#FFCCA2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_paint_green': pk.make_ramp(['#12242A', '#224840', '#3C6E56', '#6C9670', '#AAC29A', '#E6ECCA']),
    'ar_elk': pk.make_ramp(['#1E1620', '#42302E', '#6E5038', '#A27C50', '#D0AC7C', '#F4E2BC']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'ar_bluff': pk.make_ramp(['#24263C', '#444860', '#6E6C76', '#A2947E', '#D8C098', '#FCEBC4']),
    # ---- this design's own
    # house paint at dusk: every one goes to violet in the shade and to a warm tint where a lamp or the last light lies on it
    'ar_town_cream': pk.make_ramp(['#2A2850', '#524E78', '#887C98', '#C2AAA4', '#EED2B0', '#FFF2D2']),
    'ar_town_sage': pk.make_ramp(['#1C2A46', '#36506A', '#587E7C', '#88A888', '#BECFA0', '#EFF0CC']),
    'ar_town_rose': pk.make_ramp(['#2E2048', '#64386A', '#A05A78', '#D08484', '#F0B49C', '#FFE4C8']),
    'ar_town_blue': pk.make_ramp(['#1C2450', '#344882', '#5074AA', '#7EA2C0', '#B4CACC', '#ECF0E0']),
    # roofs: slate and old red shingle under a violet sky
    'ar_town_roof': pk.make_ramp(['#1C1836', '#342A50', '#544466', '#806478', '#B08E8C', '#E4C6AC']),
    # wet street: ink violet, plum, and lamplight lying in it
    'ar_town_wet': pk.make_ramp(['#17183A', '#2C2C56', '#4C4672', '#80647C', '#DC9A5C', '#FFE09C']),
    # mist: violet, lilac, rose cream
    'ar_town_mist': pk.make_ramp(['#2C2E5E', '#50528A', '#7C78A8', '#AE9CB4', '#DEBEB4', '#FFE6CC']),
})
FINE = ('ar_dusk', 'ar_night', 'ar_mist', 'ar_town_mist')   # quarter steps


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m




# ---- the town

class Town(Tones):
    """Tones that also remember how far away each pixel is: `haze` is set before painting, 0 on the street and 1 at the top of the hill, and the mist reads it back."""

    def __init__(self):
        super().__init__()
        self.haze, self.far = 0.0, np.zeros((N, N))

    def put(self, on, name, step):
        super().put(on, name, step)
        self.far[on] = self.haze

    def dot(self, x, y, name, step):
        super().dot(x, y, name, step)
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.far[y, x] = self.haze

    def copy(self):
        out = Town()
        out.step, out.name, out.names, out.far = self.step.copy(), self.name.copy(), list(self.names), self.far.copy()
        return out


TRIM = 'ar_town_cream'


def window(T, x, row, w, h, lit=0.0, trim=5.8):
    """A tall sash window: two panes one above the other with the meeting rail between them, a lintel over them."""
    T.put(box(x, row - 1, x + w - 1, row - 1), TRIM, trim)
    if lit > 0.02:
        T.put(box(x, row, x + w - 1, row + h - 1), 'ar_lamp', whole(0.6 + (5.9 - 0.25 * (YY - row)) * lit, 2))
    else:
        T.put(box(x, row, x + w - 1, row + h - 1), 'ar_slate', whole(2.6 - 0.35 * (YY - row), 2))
    if h > 3:
        bar = box(x, row + (h - 1) // 2, x + w - 1, row + (h - 1) // 2)
        T.lift(bar, -1.5 if lit > 0.3 else 0.9)


def house(T, x0, x1, eave, base, paint, t=5.0, roof=('hip', 4), side=0, deep=1.8, stone=0):
    """One house, plumb and level: a clapboard front from column x0 to x1, a shaded side wall `side` columns wide (left when negative), a roof and a cream eave. `stone`: rows of limestone at its foot."""
    kind, h = roof
    front = box(x0, eave, x1, base)
    T.put(front, paint, whole(t - 0.5 * ((YY - eave) % 2 == 1) - 0.05 * (XX - x0), 2))
    if side:
        a, b = (x1 + 1, x1 + side) if side > 0 else (x0 + side, x0 - 1)
        T.put(box(a, eave, b, base), paint, whole(t - deep - 0.4 * ((YY - eave) % 2 == 1), 2))
    L, R = min(x0, x0 + side), max(x1, x1 + side)
    if kind == 'gable':                                # its gable toward us, the roof running back over the side wall
        m = (x0 + x1) / 2.0
        for i in range(h):
            r = eave - 1 - i
            half = (x1 - x0) / 2.0 + 1.0 - i * ((x1 - x0) / 2.0 + 1.0) / h
            a, b = int(np.ceil(m - half)), int(np.floor(m + half))
            if side:
                sa, sb = (b + 1, R + 1 - i // 2) if side > 0 else (L - 1 + i // 2, a - 1)
                T.put(box(sa, r, sb, r), 'ar_town_roof', whole(3.0 + 0.3 * i, 2))
            T.put(box(a, r, b, r), paint, t - 0.3)
            T.dot(a, r, TRIM, 6.6)
            T.dot(b, r, TRIM, 5.0)
    elif kind == 'flat':
        T.put(box(L - 1, eave - 2, R + 1, eave - 2), TRIM, 6.4)
        T.put(box(L, eave - 1, R, eave - 1), TRIM, whole(4.6 - 1.6 * ((XX - x0) % 3 == 1), 2))        # brackets under the cornice
    else:
        for i in range(h):
            r = eave - 1 - i
            cut = i if kind == 'hip' else i // 3
            T.put(box(L - 1 + cut, r, R + 1 - cut, r), 'ar_town_roof', whole(3.6 + 0.35 * i - 0.5 * ((XX + i) % 4 == 0), 2))
        T.put(box(L - 1, eave - 1, R + 1, eave - 1), TRIM, whole(5.6 - 1.4 * ((XX > x1) & (side > 0) | (XX < x0) & (side < 0)), 2))
    if stone:
        T.put(box(L, base - stone + 1, R, base), 'ar_bluff', whole(3.6 - 0.7 * vn(XX, YY * 2.0, 1.5, 4) - 0.9 * ((XX > x1) & (side > 0) | (XX < x0) & (side < 0)), 2))


def porch(T, x0, x1, roof, floor, posts, rail=True, roofing='ar_town_roof', t=5.8):
    """An open porch or balcony before a wall: the wall falls into shade, posts of cream wood carry a thin roof on small brackets, a rail and its balusters stand on the floor's edge."""
    T.lift(box(x0, roof, x1, floor - 1), -1.5)
    T.put(box(x0 - 1, roof - 1, x1 + 1, roof - 1), roofing, 4.6)
    for x in posts:
        T.put(box(x, roof, x, floor - 1), TRIM, t)
        for s in (-1, 1):
            if x0 <= x + s <= x1:
                T.dot(x + s, roof, TRIM, t - 1.4)
    if rail:
        T.put(box(x0, floor - 2, x1, floor - 2), TRIM, t + 0.6)
        under = box(x0, floor - 1, x1, floor - 1)
        T.put(under, 'ar_town_roof', 2.4)                     # the posts end at the rail, so that the two never cross
        T.put(under & (XX % 2 == x0 % 2) & ~np.isin(XX, posts), TRIM, t - 1.6)
    T.put(box(x0, floor, x1, floor), TRIM, t - 0.8)


def crowns(T, spots, seed=1, t=3.6):
    """Copper oaks: each a clump of small billows, lit from the upper left where the sky is still light. spots: (x, row, radius, ramp)."""
    rng = np.random.default_rng(seed)
    for j, (cx, cy, r, name) in enumerate(spots):
        n = max(3, int(r * 1.7))
        billows = sorted([(cx + rng.uniform(-0.75, 0.75) * r, cy + rng.uniform(-0.55, 0.6) * r, r * rng.uniform(0.42, 0.62)) for _ in range(n)] + [(cx, cy, r * 0.75)], key=lambda b: b[1])
        for x, y, q in billows:
            a, b = (XX + 0.5 - x) / q, (YY + 0.5 - y) / (q * 0.85)
            on = a * a + b * b < 1 + 0.5 * (vn(XX, YY, 1.6, 20 + j) - 0.5)
            light = -0.5 * a - 0.8 * b + 0.9 * (vn(XX + 5 * j, YY, 1.7, 33) - 0.5)
            T.put(on, name, whole(t + 1.2 * light - (1.0 if name == 'ar_pine' else 0.0), 2))


def masonry(T, on, t=4.0, seed=3):
    """Dry limestone laid in uneven courses: broken level joints, stones of unlike tone, moss low down."""
    course = np.floor((YY + 0.6 * vn(XX, YY * 0, 9.0, seed)) / 2.0)
    stone = _hash(np.floor((XX + 3.7 * course) / (3.0 + (course % 2))), course, seed)
    joint = (np.mod(YY + 0.6 * vn(XX, YY * 0, 9.0, seed), 2.0) < 1.0) & (stone > 0.35)
    T.put(on, 'ar_bluff', whole(t - 0.8 + 1.3 * (stone - 0.5) - 0.7 * joint, 2))


def flight_up(T, foot, head, seed=0):
    """A flight seen from its foot, going away from us and up: treads that catch the light, risers in shade, no two landings alike. foot, head: (x0, x1, row)."""
    (a0, b0, r0), (a1, b1, r1) = foot, head
    r, k = r0, 0
    pattern = (2, 1, 2, 1, 1, 2, 1, 1, 1, 1, 1, 1)
    while r > r1:
        dark = pattern[k % len(pattern)]
        for i in range(dark + 1):
            row = r - i
            if row <= r1:
                break
            u = (r0 - row) / float(r0 - r1)
            x0, x1 = int(round(a0 + (a1 - a0) * u)), int(round(b0 + (b1 - b0) * u))
            tread = i == dark
            T.put(box(x0, row, x1, row), 'ar_bluff', whole((6.0 if tread else 3.3) + 0.8 * u - 0.10 * (XX - x0) + 0.5 * (vn(XX, YY, 2.0, 8) - 0.5), 2))
        r -= dark + 1
        k += 1


def flight_side(T, x0, r0, x1, r1, floor):
    """A flight seen from the side, climbing along a wall from (x0, r0) to (x1, r1): lit treads of unlike width on a stone wall that reaches down to `floor`. Returns the tread's row for each column."""
    rows = {}
    n = r0 - r1
    edges = [x0 + (x1 - x0 + 1) * i / float(n) + 0.35 * np.sin(2.4 * i) for i in range(n + 1)]
    for x in range(x0, x1 + 1):
        i = max(0, min(n - 1, sum(1 for e in edges[1:] if x >= round(e))))
        rows[x] = r0 - i
    for x, r in rows.items():
        on = box(x, r + 1, x, floor(x))
        T.put(on, 'ar_bluff', whole(3.0 - 0.9 * (_hash(np.floor((x + 2 * (YY // 2)) / 3.0), YY // 2, 5) > 0.6) + 0.4 * (YY % 2), 2))
        T.dot(x, r, 'ar_bluff', 6.6)
        T.dot(x, r + 1, 'ar_bluff', 4.6)
    return rows


LANTERN = ['.d.',
           'dDd',
           'WWw',
           'WWw',
           'ddd']
LANTERN_INK = dict(W=('ar_lamp', 9.4), w=('ar_lamp', 7.8), d=('ar_iron', 2.6), D=('ar_iron', 4.0))


def lantern(T, x, foot, tall):
    """A street lamp: one post, a lantern on top as wide as its cap, no arm."""
    T.put(box(x, foot - tall, x, foot), 'ar_iron', 2.4)
    T.dot(x, foot, 'ar_iron', 3.4)
    T.sprite(LANTERN, x - 1, foot - tall, LANTERN_INK)
    return x + 0.5, foot - tall - 1.0


# ---- the tram

def tram(T, x, foot, side, front, h, lamp=1.0):
    """The town's little tram on rubber tyres, coming toward us and turning to our right: `side` columns of open side, then `front` columns of its face; a rounded cream roof, red below, lamplit inside."""
    x, w = int(round(x)), side + front
    y0 = foot - h + 1
    r = lambda v: y0 + int(round(v * h / 12.0))
    on = lambda a, b, ra, rb: box(x + a, ra, x + b, rb)
    cut = 2 if w > 9 else 1
    T.put(on(cut, w - 1 - cut, y0, y0), 'ar_town_cream', 7.0)
    T.put(on(0, w - 1, y0 + 1, y0 + 1), 'ar_town_cream', whole(6.2 - 1.4 * (XX >= x + side), 2))
    T.put(on(0, w - 1, y0 + 2, r(7) - 1), 'ar_lamp', whole(7.0 - 0.45 * (YY - y0 - 2), 2))
    T.put(on(0, w - 1, y0 + 2, y0 + 2), 'ar_millred', 5.0)
    T.put(on(0, w - 1, r(7), r(7)), 'ar_town_cream', 6.6)
    T.put(on(0, w - 1, r(7) + 1, foot - 1), 'ar_millred', whole(5.6 - 0.9 * (YY - r(7) - 1) - 0.8 * (XX >= x + side), 2))
    T.put(on(1, w - 2, foot, foot), 'ar_iron', 0.8)
    if side > 4:
        n = max(1, int(round(side / 6.0)))
        looks = [(('ar_hair', 1.0), ('ar_skin', 4.4), ('ar_cloth_teal', 4.4)), (('ar_hair', 6.6), ('ar_skin', 7.0), ('ar_cloth_plum', 4.6)), (('ar_hair', 3.0), ('ar_skin', 6.0), ('ar_cloth_green', 4.6)),
                 (('ar_hair', 0.8), ('ar_skin', 3.0), ('ar_cloth_yellow', 4.4)), (('ar_hair', 5.0), ('ar_skin', 7.4), ('ar_denim', 4.6))]
        posts = [int(round(side * i / float(n))) for i in range(n + 1)]
        for i in range(n):
            a, b = posts[i], posts[i + 1]
            if b - a > 4 and i != 1:                             # one bench stays empty
                c, top = x + a + 2, r(3)
                hair, skin, coat = looks[(i * 2) % 5]
                T.dot(c, top, *hair)
                T.dot(c + 1, top, *hair)
                T.dot(c, top + 1, *hair)
                T.dot(c + 1, top + 1, *skin)
                T.put(box(c - (1 if h > 10 else 0), top + 2, c + 1, r(7) - 1), *coat)
        for q in posts[:-1]:
            T.put(on(q, q, y0 + 2, r(7) - 1), 'ar_town_cream', 5.8)
        for q in ((2, side - 5) if side > 12 else (1,)):         # its wheels
            T.put(on(q, q + 2, foot - 1, foot), 'ar_iron', 0.8)
            T.dot(x + q + 1, foot - (1 if h > 10 else 0), 'ar_iron', 5.0)
    if front > 1:
        T.put(on(side, side + front - 1, r(3), r(7) - 1), 'ar_lamp', whole(4.6 - 0.4 * (YY - r(3)), 2))
        T.put(on(side, side, y0 + 2, r(7) - 1), 'ar_town_cream', 5.0)
        T.put(on(w - 1, w - 1, y0 + 2, r(7) - 1), 'ar_town_cream', 4.4)
        if front >= 4:                                           # the driver
            T.put(on(side + 1, side + 2, r(3), r(3)), 'ar_hair', 1.4)
            T.put(on(side + 1, side + 2, r(3) + 1, r(3) + 1), 'ar_skin', 5.0)
            T.put(on(side + 1, side + 2, r(3) + 2, r(7) - 1), 'ar_cloth_navy', 3.4)
        T.dot(x + w - 1, r(9), 'ar_lamp', 10)
        if front >= 5:
            T.dot(x + side, r(9), 'ar_lamp', 10)


# ---- the people

CLIMB = {                                          # up the lower flight with their back to us, a bag of shopping at one side; a rest on the landing; up the upper flight to the right
    'back0': ['.hhh..', '.hhh..', '..s...', '.CCc..', 'CCCcA.', 'CCCcA.', '.CCcBB', '.p.pBB', '.p.p..', '.o....'],
    'back1': ['.hhh..', '.hhh..', '..s...', '.CCc..', 'CCCcA.', 'CCCcA.', '.CCcBB', '.p.pBB', '.p.p..', '...o..'],
    'rest': ['.hhh..', '.SSh..', '.Ss...', '.CCc..', 'ACCcc.', 'ACCcc.', '.CCc..', '.pp.BB', '.pp.BB', '.oo.BB'],
    'side0': ['.hh..', 'hhS..', '.sS..', 'CCc..', 'CCcA.', 'CCcA.', '.ppBB', '.p.BB', 'o..o.'],
    'side1': ['.hh..', 'hhS..', '.sS..', 'CCc..', 'CCcA.', 'CCcA.', '.ppBB', '.ppBB', '.oo..'],
}
CLIMB_SMALL = {
    'back0': ['.hh.', '.hh.', 'CCc.', 'CCcA', '.cBB', 'ppBB', 'o.p.'],
    'back1': ['.hh.', '.hh.', 'CCc.', 'CCcA', '.cBB', 'ppBB', 'p.o.'],
    'rest': ['.hh.', '.Sh.', 'CCc.', 'CCcc', '.CcB', '.ppB', '.oo.'],
    'side0': ['.hh.', '.hS.', 'CCc.', 'CCA.', '.cBB', '.pBB', '.o.o'],
    'side1': ['.hh.', '.hS.', 'CCc.', 'CCA.', '.cBB', '.pBB', '.oo.'],
}
CLIMB_INK = dict(h=('ar_hair', 2.6), S=('ar_skin', 6.8), s=('ar_skin', 5.2), C=('ar_cloth_yellow', 5.4), c=('ar_cloth_yellow', 3.8), A=('ar_cloth_yellow', 6.6), B=('ar_town_cream', 7.0), p=('ar_denim', 3.4), o=('ar_hair', 0.8))
COUPLE = {
    0: ['.hh..kk.', '.hS..Tk.', '.SS..TT.', 'AAa..bBB', 'AAaSTbBB', 'AAa..bBB', '.pp..qq.', '.pp..qq.', '.oo..oo.'],
    1: ['.hh..kk.', '.hS..kk.', '.SS..TT.', 'AAa..bBB', 'AAaST.BB', 'AAa..bBB', '.pp..qq.', '.pp..qq.', '.oo..oo.'],
}
COUPLE_SMALL = {0: ['.hh.kk.', '.hS.Tk.', 'AAa.bBB', 'AAaSbBB', 'AAa.bBB', '.pp.qq.', '.oo.oo.'], 1: ['.hh.kk.', '.hS.kk.', 'AAa.bBB', 'AAaSbBB', 'AAa.bBB', '.pp.qq.', '.oo.oo.']}
COUPLE_INK = dict(h=('ar_hair', 0.8), k=('ar_hair', 6.0), S=('ar_skin', 3.6), T=('ar_skin', 7.2), A=('ar_cloth_teal', 4.6), a=('ar_cloth_teal', 3.0), B=('ar_cloth_plum', 5.0), b=('ar_cloth_plum', 3.4),
                  p=('ar_cloth_navy', 2.6), q=('ar_bark', 2.8), o=('ar_hair', 0.6))
CAT = ['.g.g....', '.GGG....', '.GGg....', '.GGGg...', 'GGGGg..t', 'GGGGgg.t', 'GGGGggtt', '.GGgtt..']          # from behind, watching the street
CAT_SMALL = ['.g.g..', '.GGg..', 'GGGg.t', 'GGGgtt', '.GGt..']
CAT_INK = dict(g=('ar_white', 3.6), G=('ar_white', 5.4), t=('ar_white', 4.4))

GARDENER = {                                       # the neighbour on the near balcony, facing left, a can in one hand
    'pour': ['....hhhh..', '...hhhhhh.', '...TShhhBB', '...SeShhBB', '...TSsshh.', '...nSShh..', '....Tss...', '.....ss...', '....CCcc..', '...CCCCcc.', 'SSLLLCCccc', '...CCCCccc', '...CCCCccc', '...CCCCccc', '...CCCCccc'],
    'rest': ['....hhhh..', '...hhhhhh.', '...TShhhBB', '...SeShhBB', '...TSsshh.', '...nSShh..', '....Tss...', '.....ss...', '....CCcc..', '...CCCCcc.', '...CLCCccc', '...CLLCccc', 'SSLLLCCccc', '...CCCCccc', '...CCCCccc'],
}
GARDENER_INK = dict(h=('ar_hair', 1.0), B=('ar_hair', 1.8), T=('ar_skin', 5.0), S=('ar_skin', 4.4), s=('ar_skin', 3.0), n=('ar_skin', 5.0), e=('ar_hair', 0.0), C=('ar_cloth_red', 5.4), c=('ar_cloth_red', 3.8), L=('ar_cloth_red', 6.8))
CAN = {'pour': ['...tt', '..tTTt', 'ttTTTt', 't.tTT.'], 'rest': ['..tt..', 't.tTTt', '.tTTTt', '..tTTt']}
CAN_INK = dict(t=('ar_white', 4.4), T=('ar_white', 6.6))
FERN = ['...f.F...', '.Ff.Ff.f.', 'F.fFfF.F.', 'fFfFfFf.F', '.RRRRRf.f', '.rRRRr..f', '..rRr....']
FERN_INK = dict(f=('ar_paint_green', 4.6), F=('ar_paint_green', 6.6), r=('ar_brick', 3.6), R=('ar_brick', 5.4))


# ---- the near balcony

def balcony(T, P):
    """The house on our side of the street: its corner wall, and a balcony on brackets."""
    x0, rail = P['balcony']
    wall = box(59, P['wall'], 63, N)
    T.put(wall, 'ar_town_sage', whole(2.8 - 0.4 * (YY % 2) + 0.25 * (XX - 59), 2))
    T.put(box(58, P['wall'], 58, rail + 6), TRIM, 4.8)
    T.put(box(56, P['wall'] - 2, 63, P['wall'] - 1), 'ar_town_roof', 3.0)
    T.put(box(57, P['wall'], 63, P['wall']), TRIM, 4.6)


def balcony_front(T, P):
    x0, rail = P['balcony']
    on = box(x0, rail + 1, 63, rail + 5)
    T.put(on, 'ar_town_wet', 1.2)
    T.put(on & (XX % 3 != x0 % 3), TRIM, whole(3.9 - 0.5 * ((XX - x0) % 3 == 2), 2))
    T.put(box(x0, rail, 63, rail), TRIM, 6.4)
    T.put(box(x0, rail, x0 + 1, rail + 6), TRIM, 6.2)
    T.put(box(x0 - 1, rail + 6, 63, rail + 6), TRIM, 5.8)
    T.put(box(x0, rail + 7, 63, rail + 8), 'ar_town_sage', 2.0)
    T.put(box(x0 + 2, rail + 9, 63, N), 'ar_town_wet', 0.8)
    for i in range(4):
        T.put(box(x0 + 1, rail + 9 + i, x0 + 4 - i, rail + 9 + i), TRIM, 3.6)


# ---- light, mist and water

def glow(out, lights, on=None):
    """Lamplight in the damp air round each lamp: soft steps of gold."""
    for x, y, r, k in lights:
        d = np.hypot(XX + 0.5 - x, YY + 0.5 - y)
        a = np.round(np.clip(1 - d / (r * 1.7), 0, 1) ** 1.5 * 0.42 * k * 10) / 10
        a = (a * (1 if on is None else on))[..., None]
        out[:] = out * (1 - a) + np.array([255.0, 190, 104]) * a


def mist(out, far, P, p):
    """Mist between the roofs: thickest at the top of the hill and in the valley at the left, thin on the stair, none on the street. It drifts one pixel a pose; as it goes, a copy half a loop behind fades in over it."""
    k = 0.0
    w = p / float(BEATS)
    for lag, share in ((p, 1 - abs(2 * w - 1)), ((p + BEATS // 2) % BEATS, abs(2 * w - 1))):
        x = XX - lag
        k = k + share * (0.65 * vn(x, YY * 2.4, 11.0, 61) + 0.35 * vn(x, YY * 2.0, 5.0, 62))
    bank = ease((k - 0.40) / 0.26)
    low = np.clip((YY - P['mist'][0]) / 6.0, 0, 1) * np.clip((P['mist'][1] - YY) / 6.0, 0, 1)
    a = 0.14 * far + 0.58 * np.minimum(1.0, 1.7 * far) * bank * low * (far > 0.05)
    a = np.round(a * 14) / 14
    a[YY < P['still']] = (np.round(far * 0.18 * 14) / 14)[YY < P['still']]
    bank = np.where(YY < P['still'], 0.35, bank)
    c = colours('ar_town_mist', whole(3.0 + 2.7 * bank * low - 0.02 * (32 - YY), 4))
    out[:] = out * (1 - a[..., None]) + c * a[..., None]


def shine(T, spots):
    """Light lying in the wet street: broken level strokes under each lit thing. spots: (x, row, half width, reach, steps)."""
    wet = T.isa('ar_town_wet') & (T.far < 0.1)
    for x, y, w, reach, k in spots:
        d = YY - y
        a = np.exp(-((XX + 0.5 - x) / (w * (1 + 0.05 * np.maximum(d, 0)))) ** 4) * (d >= 0) * np.exp(-np.maximum(d, 0) / float(reach))
        T.lift(wet, whole(a * k * (0.25 + 1.1 * vn(XX * 0.45, YY * 2.3, 1.6, 9)), 2))


# ---- the two pictures

PLAN = {
    True: dict(balcony=(42, 52), wall=20, gardener=(49, 52), fern=(41, 51), mist=(2, 44), still=0,
               tram={24: (8, 45, 0, 6, 8), 25: (5, 46, 0, 6, 8), 26: (3, 47, 2, 6, 9), 27: (3, 49, 7, 5, 9), 28: (5, 51, 12, 5, 10), 29: (8, 52, 17, 4, 11), 30: (12, 53, 21, 3, 11), 31: (16, 54, 24, 3, 12), 0: (18, 54, 24, 3, 12),
                     1: (18, 54, 24, 3, 12), 2: (20, 54, 24, 3, 12), 3: (23, 55, 25, 3, 12), 4: (27, 55, 25, 3, 12), 5: (31, 55, 25, 3, 12), 6: (34, 55, 25, 3, 12), 7: (37, 56, 26, 2, 13), 8: (41, 56, 26, 2, 13),
                     9: (45, 56, 26, 2, 13), 10: (49, 56, 26, 2, 13), 11: (53, 56, 26, 2, 13), 12: (57, 56, 26, 2, 13)},
               behind=(10, 48), couple=(8, 48), cat=(11, 58),
               far=[(0, 42), (9, 46), (23, 48), (40, 50), (63, 52)], out=[(40, 11), (43, 7), (45, 3), (47, 1), (50, 1), (53, 4), (56, 10), (59, 17), (63, 25)], steps=[(10, 19, 59), (5, 13, 61)],
               up=((29, 46), (30, 34), (36, 34)), pace=1.75,
               glim=[(11, 31, 2, 5, 3, 20), (20, 31, 2, 5, 14, 29), (7, 21, 2, 4, 18, 36), (27, 17, 2, 3, 7, 24), (36, 13, 2, 4, 24, 43), (44, 13, 2, 4, 10, 28)]),
    False: dict(balcony=(42, 57), wall=30, gardener=(49, 57), fern=(41, 56), mist=(26, 48), still=29,
                tram={24: (7, 53, 0, 5, 7), 25: (4, 54, 0, 5, 7), 26: (3, 55, 2, 5, 7), 27: (3, 56, 5, 5, 8), 28: (5, 57, 9, 4, 8), 29: (8, 58, 13, 3, 9), 30: (13, 59, 16, 3, 9), 31: (17, 60, 18, 3, 10), 0: (18, 60, 18, 3, 10),
                      1: (18, 60, 18, 3, 10), 2: (20, 60, 18, 3, 10), 3: (23, 60, 18, 3, 10), 4: (26, 60, 19, 3, 10), 5: (30, 60, 19, 3, 10), 6: (33, 61, 19, 3, 10), 7: (36, 61, 20, 2, 10), 8: (40, 61, 20, 2, 10),
                      9: (44, 61, 20, 2, 10), 10: (48, 61, 20, 2, 10), 11: (52, 61, 20, 2, 10), 12: (57, 61, 20, 2, 10)},
                behind=(8, 55), couple=(8, 55), cat=(8, 62),
                far=[(0, 50), (8, 53), (20, 55), (36, 56), (63, 58)], out=[(47, 10), (50, 5), (52, 2), (54, 1), (56, 1), (58, 3), (60, 7), (63, 15)], steps=[(5, 14, 63)],
                up=((26, 54), (26, 46), (34, 46)), pace=1.5,
                glim=[(9, 42, 1, 4, 3, 20), (17, 42, 2, 4, 14, 29), (5, 38, 2, 3, 18, 36), (22, 36, 2, 3, 7, 24), (39, 34, 2, 3, 10, 28)]),
}
SKY = {True: [(0, 1.8), (8, 2.8), (16, 4.0), (24, 5.4), (32, 6.6)], False: [(0, 1.8), (10, 2.7), (25, 4.1), (32, 5.4), (42, 6.8)]}


def sky_steps(stops, rows):
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def wood(T, crest, seed, t, r=(2.2, 3.4), rows=6):
    """The wooded hill: crown over crown of copper oaks from the crest down."""
    rng = np.random.default_rng(seed)
    for j in range(rows):
        q = r[0] + (r[1] - r[0]) * j / rows
        for x in np.arange(-2 + 1.3 * (j % 2), 67, q * 1.3):
            y = np.interp(x, [a for a, _ in crest], [b for _, b in crest]) + j * q * 1.35 + rng.uniform(-0.8, 0.8) + q * 0.5
            c = rng.uniform()
            name = 'ar_pine' if c < 0.2 else 'ar_hickory' if c > 0.94 else 'ar_oak'
            crowns(T, [(x, y, q * rng.uniform(0.9, 1.2), name)], seed=int(rng.integers(1, 9999)), t=t + rng.uniform(-0.4, 0.4) + 0.12 * j)


def rail_up(T, rows, posts, h):
    """The iron handrail of the upper flight."""
    for x, r in rows.items():
        T.dot(x, r - h, 'ar_iron', 3.4)
        if x in posts:
            T.put(box(x, r - h + 1, x, r - 1), 'ar_iron', 3.0)


def shop_window(T, x0, r0, x1, r1, goods):
    T.put(box(x0 - 1, r0 - 1, x1 + 1, r1 + 1), TRIM, 5.6)
    T.put(box(x0, r0, x1, r1), 'ar_lamp', whole(7.0 - 0.35 * (YY - r0), 2))
    for x, y, name, st in goods:
        T.dot(x0 + x, r0 + y, name, st)


HATS = [(4, 1, 'ar_millred', 5.4), (5, 1, 'ar_millred', 4.4), (3, 2, 'ar_millred', 4.4), (4, 2, 'ar_millred', 4.4), (5, 2, 'ar_millred', 3.6), (5, 4, 'ar_cloth_navy', 3.6), (4, 5, 'ar_cloth_navy', 3.0), (5, 5, 'ar_cloth_navy', 3.0)]
JARS = [(0, 5, 'ar_millred', 4.4), (0, 4, 'ar_millred', 5.4), (2, 5, 'ar_cloth_green', 4.4), (3, 5, 'ar_cloth_green', 4.4), (2, 4, 'ar_cloth_green', 5.4), (3, 4, 'ar_cloth_green', 5.4), (5, 5, 'ar_cloth_teal', 4.0),
        (0, 1, 'ar_cloth_plum', 4.6), (1, 1, 'ar_cloth_plum', 4.6), (3, 1, 'ar_cloth_navy', 4.0), (5, 1, 'ar_millred', 4.4), (6, 1, 'ar_millred', 4.4)] + [(x, 2, 'ar_bark', 4.0) for x in range(7)]


def road(T, far, out):
    """The street in its bend: wet asphalt with the sheen of the wheel tracks running round with it, a stone walk under the shops, and a low limestone wall round the outside, which closes in behind the last
    shop so that the street goes out of sight. far: the walk's edge as (x, row); out: the outer wall as (row, x)."""
    f = np.interp(XX, [a for a, _ in far], [b for _, b in far])
    g = np.interp(YY, [a for a, _ in out], [b for _, b in out])
    n = np.interp(XX, [b for a, b in out if a > 49], [a for a, b in out if a > 49])
    u = np.clip((YY - f) / np.maximum(n - f, 1), 0, 1)
    T.put(YY >= f, 'ar_town_wet', whole(2.0 + 0.9 * np.exp(-((u - 0.36) / 0.07) ** 2) + 0.9 * np.exp(-((u - 0.72) / 0.07) ** 2) + 0.7 * vn(XX * 0.5, YY * 1.6, 2.0, 9), 2))
    walk = (YY >= f) & (XX >= far[1][0])
    T.put(walk & (YY < f + 2), 'ar_bluff', whole(4.6 - 0.8 * (XX % 5 == 2), 2))
    T.put(walk & (YY >= f + 2) & (YY < f + 3), 'ar_town_wet', 1.0)
    yard = (XX + 0.5 < g) & (YY >= out[0][0])
    T.put(yard, 'ar_oak', 1.6)
    keep = T.copy()
    crowns(T, [(1, 48, 2.6, 'ar_oak'), (2, 54, 2.8, 'ar_oak'), (6, 58, 2.4, 'ar_pine'), (1, 61, 3.4, 'ar_oak'), (9, 63, 2.8, 'ar_oak')], 23, 3.4)
    for k in ('step', 'name', 'far'):
        getattr(T, k)[~yard] = getattr(keep, k)[~yard]
    masonry(T, yard & (XX + 0.5 >= g - 5) & (YY > 50), 3.4, 8)
    T.put(yard & (XX + 0.5 >= g - (2 if out[0][0] else 1) - 0.6 * (YY > 52)), 'ar_bluff', whole(5.8 - 1.2 * (YY < 47), 2))


def steps(T, blocks):
    """The first steps of a stair that goes down on our side of the street."""
    for x0, x1, row in blocks:
        T.put(box(x0, row + 1, x1, 63), 'ar_bluff', whole(3.2 - 0.6 * (YY % 2), 2))
        T.put(box(x0, row, x1, row), 'ar_bluff', 6.6)


def art_town(T, P):
    T.haze = 0.0
    T.put(YY < N, 'ar_dusk', whole(sky_steps(SKY[True], YY), 4))
    T.haze = 0.85
    wood(T, [(-4, 28), (4, 25), (12, 20), (22, 15), (34, 10), (46, 6), (64, 3)], 5, 3.4)
    house(T, 38, 45, 7, 14, 'ar_town_cream', 5.0, ('hip', 3), side=-3)
    window(T, 40, 9, 1, 3, 0.8)
    window(T, 43, 9, 2, 3)
    crowns(T, [(35, 13, 2.6, 'ar_oak'), (48, 12, 3.0, 'ar_oak'), (62, 9, 3.4, 'ar_pine')], 7, 3.6)
    T.haze = 0.54                                              # the lane's houses
    house(T, 21, 29, 15, 25, 'ar_town_sage', 5.0, ('gable', 5), side=3)
    window(T, 24, 13, 2, 2, 0.0)
    window(T, 22, 17, 2, 3, 0.9)
    window(T, 27, 17, 2, 3)
    porch(T, 21, 32, 21, 24, (21, 26, 32))
    house(T, 34, 46, 11, 23, 'ar_town_rose', 5.2, ('hip', 4), side=3)
    window(T, 36, 13, 2, 4)
    window(T, 40, 13, 2, 4, 1.0)
    window(T, 44, 13, 2, 4)
    porch(T, 34, 49, 18, 22, (34, 39, 45, 49))
    house(T, 53, 63, 8, 21, 'ar_town_cream', 5.0, ('gable', 6), side=0)
    window(T, 55, 11, 2, 3, 0.8)
    window(T, 60, 11, 2, 3)
    porch(T, 53, 63, 15, 19, (53, 58, 63))
    lane = lambda x: np.interp(x, [18, 34, 50, 63], [26, 24, 23, 21])
    T.haze = 0.32                                              # the wall that carries the lane, and the garden under it
    under = (YY >= np.round(lane(XX))) & (XX >= 17)
    masonry(T, under, 3.4)
    T.put(under & (YY < np.round(lane(XX)) + 1), 'ar_bluff', 5.6)
    crowns(T, [(24, 29, 2.6, 'ar_oak'), (62, 27, 3.6, 'ar_oak')], 11, 3.8)
    house(T, 5, 15, 19, 34, 'ar_town_blue', 4.6, ('gable', 6), side=3)
    window(T, 7, 21, 2, 4, 0.0)
    window(T, 11, 21, 2, 4, 1.0)
    crowns(T, [(1, 33, 3.4, 'ar_oak'), (20, 28, 3.0, 'ar_oak')], 13, 3.8)
    T.haze = 0.15
    rows = flight_side(T, 38, 35, 57, 23, lambda x: 40)
    rail_up(T, rows, (43, 50, 56), 4)
    crowns(T, [(56, 34, 3.4, 'ar_oak')], 17, 3.8)
    T.haze = 0.0
    house(T, 10, 22, 28, 47, 'ar_town_rose', 5.2, ('flat', 0), side=2)
    window(T, 11, 31, 2, 5, 0.0)
    window(T, 15, 31, 2, 5, 1.0)
    window(T, 20, 31, 2, 5, 0.0)
    porch(T, 10, 22, 30, 37, (10, 14, 22), roofing='ar_paint_green')
    masonry(T, box(23, 34, 26, 48), 2.8)
    road(T, P['far'], P['out'])
    steps(T, P['steps'])
    masonry(T, box(35, 38, 63, 49), 3.7, 6)
    T.put(box(35, 37, 63, 37), 'ar_bluff', 6.4)
    flight_up(T, (25, 35, 48), (27, 34, 35))
    T.put(box(26, 35, 38, 35), 'ar_bluff', 6.8)
    T.put(box(35, 36, 38, 36), 'ar_bluff', 3.4)
    lights = [lantern(T, 37, 34, 9)]
    shop_window(T, 12, 40, 17, 45, HATS)
    shop_window(T, 38, 41, 44, 46, JARS)
    T.put(box(37, 38, 46, 39), 'ar_millred', whole(5.4 - 1.2 * (YY == 39), 2))
    T.put(box(20, 39, 22, 47), 'ar_town_blue', 3.0)
    T.put(box(20, 40, 21, 42), 'ar_lamp', 5.0)
    return rows, lights


def face_town(T, P):
    """The same corner from a little farther back, under the clock: the hill keeps low below the date and climbs at the right, beside it."""
    T.haze = 0.0
    T.put(YY < N, 'ar_dusk', whole(sky_steps(SKY[False], YY), 4))
    T.haze = 0.85
    wood(T, [(-4, 40), (4, 37), (14, 34), (28, 31), (44, 30), (52, 29), (56, 21), (60, 14), (64, 11)], 5, 3.4, (1.9, 2.8))
    crowns(T, [(62, 12, 3.6, 'ar_oak'), (60, 17, 3.0, 'ar_oak'), (57, 21, 2.8, 'ar_pine'), (55, 26, 2.8, 'ar_oak'), (52, 30, 2.6, 'ar_oak')], 29, 3.8)
    T.haze = 0.5
    house(T, 57, 63, 21, 33, 'ar_town_cream', 5.0, ('gable', 5), side=-2)
    window(T, 58, 23, 2, 3, 0.8)
    window(T, 62, 23, 2, 3)
    T.haze = 0.32
    house(T, 18, 25, 35, 42, 'ar_town_sage', 5.0, ('gable', 5), side=2)
    window(T, 19, 36, 1, 3, 0.9)
    window(T, 22, 36, 2, 3)
    porch(T, 18, 27, 39, 42, (18, 22, 27))
    house(T, 30, 42, 33, 41, 'ar_town_rose', 5.2, ('hip', 3), side=3)
    window(T, 36, 34, 2, 3, 1.0)
    window(T, 39, 34, 2, 3)
    porch(T, 30, 45, 38, 41, (30, 35, 41, 45))
    crowns(T, [(50, 37, 2.8, 'ar_oak'), (54, 34, 2.4, 'ar_pine')], 19, 3.8)
    lane = lambda x: np.interp(x, [16, 34, 50, 63], [43, 42, 40, 38])
    T.haze = 0.32
    under = (YY >= np.round(lane(XX))) & (XX >= 15)
    masonry(T, under, 3.4)
    T.put(under & (YY < np.round(lane(XX)) + 1), 'ar_bluff', 5.6)
    crowns(T, [(22, 45, 1.8, 'ar_oak'), (62, 41, 3.0, 'ar_oak')], 11, 3.8)
    house(T, 4, 11, 37, 47, 'ar_town_blue', 4.6, ('gable', 5), side=2)
    window(T, 5, 38, 2, 3, 0.0)
    window(T, 8, 38, 2, 3, 1.0)
    crowns(T, [(1, 45, 2.6, 'ar_oak'), (15, 40, 2.0, 'ar_oak')], 13, 3.8)
    T.haze = 0.15
    rows = flight_side(T, 35, 47, 51, 39, lambda x: 50)
    rail_up(T, rows, (43, 50), 3)
    T.haze = 0.0
    house(T, 8, 19, 41, 54, 'ar_town_rose', 5.2, ('flat', 0), side=1)
    window(T, 9, 42, 1, 4, 0.0)
    window(T, 13, 42, 2, 4, 1.0)
    window(T, 17, 42, 2, 4, 0.0)
    porch(T, 8, 19, 41, 47, (8, 11, 19), roofing='ar_paint_green')
    masonry(T, box(21, 46, 23, 55), 2.8)
    road(T, P['far'], P['out'])
    steps(T, P['steps'])
    masonry(T, box(32, 50, 63, 56), 3.7, 6)
    T.put(box(32, 49, 63, 49), 'ar_bluff', 6.4)
    flight_up(T, (22, 31, 55), (23, 30, 47))
    T.put(box(23, 47, 34, 47), 'ar_bluff', 6.8)
    T.put(box(31, 48, 34, 48), 'ar_bluff', 3.4)
    lights = [lantern(T, 33, 46, 8)]
    shop_window(T, 10, 49, 15, 53, [(5, 1, 'ar_millred', 5.0), (4, 2, 'ar_millred', 4.0), (5, 2, 'ar_millred', 4.0), (5, 4, 'ar_cloth_navy', 3.0)])
    shop_window(T, 35, 51, 40, 54, [(0, 3, 'ar_millred', 4.8), (2, 3, 'ar_cloth_green', 4.8), (3, 3, 'ar_cloth_green', 4.8), (5, 3, 'ar_cloth_teal', 4.4), (1, 0, 'ar_cloth_plum', 4.6), (4, 0, 'ar_cloth_navy', 4.0)] + [(x, 1, 'ar_bark', 4.0) for x in range(6)])
    T.put(box(17, 48, 18, 54), 'ar_town_blue', 3.0)
    T.put(box(17, 49, 18, 50), 'ar_lamp', 5.0)
    return rows, lights


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Town()
        rows, L = (art_town if art else face_town)(T, PLAN[art])
        T.lift(~T.isa('ar_lamp', 'ar_dusk', 'ar_oak'), -0.9)               # the light is going
        # lamplight on the stone round the landing
        for x, y in L:
            d = np.hypot((XX + 0.5 - x) * 0.8, YY + 0.5 - y - 2)
            T.lift(T.isa('ar_bluff') & (T.far < 0.5) & (YY < P['far'][-1][1] - 1), whole(2.2 * np.clip(1 - d / 15.0, 0, 1), 2))
        shine(T, [(14.5, 48, 4.0, 6, 4.2), (41, 50, 4.5, 6, 4.2), (30, 49, 3.0, 5, 1.6)] if art else [(12.5, 55, 3.5, 5, 4.2), (37, 57, 3.5, 5, 4.2), (27, 56, 3.0, 4, 1.6)])
        _STILL[art] = (T, rows, L)
    return _STILL[art]


def lit_at(p, on, off):
    """How far a window's lamp is up: it comes on over four poses from `on` and dims away over seven from `off`, counted round the loop."""
    a, b = (p - on) % BEATS, (off - on) % BEATS
    return float(ease(a / 4.0) * (1 - ease((a - b) / 7.0))) if a < b + 7 else 0.0


def climber(T, P, p, rows):
    """Someone with a bag: seen at the stair's foot as the tram draws clear, up the lower flight, a rest on the landing, up the other flight and away behind the corner before the tram is back."""
    (fx, fr), (lx, lr), (sx, _) = P['up']
    q = p if p >= 6 else p + BEATS
    C = CLIMB if P is PLAN[True] else CLIMB_SMALL
    k = 2 if P is PLAN[True] else 1
    if q < 15:
        u = (q - 6) / 9.0
        T.sprite(C['back%d' % (q % 2)], round(fx + (lx - fx) * u) - k, round(fr + (lr - fr) * u), CLIMB_INK)
    elif q < 22:
        T.sprite(C['rest'], lx - k, lr, CLIMB_INK)
    elif q < 25:
        T.sprite(C['side%d' % (q % 2)], lx - k + 2 * (q - 21), lr, CLIMB_INK)
    else:
        x = int(round(sx + 1 + (q - 25) * P['pace']))
        if x <= max(rows):
            T.sprite(C['side%d' % (q % 2)], x - k, rows[max(x, min(rows))], CLIMB_INK)


def frame_at(p, art):
    P = PLAN[art]
    S, rows, L = still(art)
    T = S.copy()
    T.haze = 0.0
    for x, y, w, h, on, off in P['glim']:
        k = lit_at(p, on, off)
        if k > 0.02:
            pane = box(x, y, x + w - 1, y + h - 1) & T.isa('ar_slate') & (T.step < 4)
            T.put(pane, 'ar_lamp', whole(0.8 + (5.0 - 0.25 * (YY - y) - 1.4 * (YY == y + (h - 1) // 2) * (h > 3)) * k, 2))
    climber(T, P, p, rows)
    x, foot = P['couple']
    T.sprite((COUPLE if art else COUPLE_SMALL)[1 if 8 <= p < 20 else 0], x, foot + 1, COUPLE_INK)
    if p in P['tram']:
        tx, tf, side, front, h = P['tram'][p]
        before = T.copy()
        shine(T, [(tx + (side + front) / 2.0, tf + 1, (side + front) / 2.0, 3.5, 3.4), (tx + side + front + 3, tf, 3.5, 2.5, 2.6)])
        tram(T, tx, tf, side, front, h)
        if p in (24, 25):
            hide = (XX >= P['behind'][0]) & (YY <= P['behind'][1])
            for k in ('step', 'name', 'far'):
                getattr(T, k)[hide] = getattr(before, k)[hide]
    T.sprite(CAT if art else CAT_SMALL, *P['cat'], CAT_INK)
    out = np.zeros((N, N, 3))
    T.lay(out)
    mist(out, T.far, P, p)
    F = Tones()
    balcony(F, P)
    gx, gf = P['gardener']
    pose = 'pour' if p % 32 < 10 or p >= 28 else 'rest'
    F.sprite(GARDENER[pose], gx, gf, GARDENER_INK)
    F.sprite(FERN, P['fern'][0], P['fern'][1], FERN_INK)
    F.sprite(CAN[pose], gx - (3 if pose == 'pour' else 4), gf - (5 if pose == 'pour' else 2), CAN_INK)
    if pose == 'pour':                                            # a thread of water, broken into drops
        for i in range(3):
            if (i + p) % 3:
                F.dot(gx - 4, gf - 6 + i, 'ar_white', 7.4)
    balcony_front(F, P)
    F.lay(out)
    glow(out, [(x, y, 6.5, 1.0) for x, y in L], (F.step < 0) * 1.0)
    return out


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'row')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    skies = {'misty dusk': [(y, pk.shade('ar_dusk', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
