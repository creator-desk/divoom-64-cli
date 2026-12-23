"""war-eagle-mill: a big white goose holds the yard of an old red watermill against the miller's helper and a sack of meal, on a November afternoon in the Ozarks; Arkansas, on a 64x64 LED panel.

The picture. A tall board mill of three storeys under a hipped tin roof, seen at its near corner: the wall over the water gold-red in the late sun, the wall on the yard, with a loading door on each
floor, plum in the shade. An undershot wheel stands in the pond against the lit wall, its paddles rising wet and dripping. An iron truss bridge of one lane crosses the creek behind, sky between its
posts. Gold sycamores stand about, a near one with a flaking pale trunk at the right, and the pond holds the mill's red in broken pieces. Full sacks wait on the grass.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). The helper comes forward with a sack. The goose marches up, stretches its neck and honks twice; the helper backs
off and hitches the sack up; the goose shakes out its feathers, turns round, marches back to its place and turns to face the yard again.

How the loop closes. Nobody gets by, so everyone ends where they began: the goose walks back the way it came, the helper stands where they first stood, still holding the sack. The wheel turns eight of
its fourteen paddles, which is four of its seven arms, so it looks the same at the join. In each lane on the pond a leaf comes down once a loop and every leaf rides on by the distance between two of
them, so at the join each has taken the place of the one ahead; the first in the line passes out of sight behind the near trunk or off the panel's edge. The streaks on the water move by whole
wavelengths. The drops from the paddles repeat every eight poses.

The face. The same place from a little farther off, the roof below the date, the sky plain behind the text; nothing at columns 10-54 above row 28 moves.

The place. A mill of the kind that stands on War Eagle Creek in north-west Arkansas, from written facts: a red frame building of three storeys with a hip roof, an 18-foot undershot wheel, and beside it
a one-lane truss bridge of 1907 with a curved top chord and a span of 55 m. The sides are chosen for the picture, the trees, the pond's shape and the bridge's distance are invented, and nothing is lettered.

Scale. One pinhole camera per version (`View`), the eye 4 m above the pond, the mill's corner 25 m away. Art: f = 80, 3.2 px a metre at the corner, so the mill's 14 m to the ridge (12 to 13 in life) is
about 40 rows and the wheel, 5.5 m, 17. Face: f = 54, 2.2 px a metre, the wheel 12 rows. The bridge is drawn about half as tall again as its length asks for, so that its rods can be seen. The helper, 1.7 m, stands nearer and is
16 rows; the goose, about a metre with its neck up, is nearer still and is 17 rows and 17 columns, under a tenth of the panel.

The sun is low, behind us to the right. Shapes watched: the wheel's arms are an odd number, thin and dim inside a broad rim, so that no pose is a cross; each bridge bay has one slanting rod, leaning
toward the middle; windows are two panes one above the other. The ar_* ramps, the text pair, `Tones`, `tidy`, `vn` and `beat` are the series' opener's (hawksbill_crag.py)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'war-eagle-mill'
FRAMES, SPEED = 48, 200
META = {"title": "The Old Mill", "category": "creative",
        "description": "Late sun on an old red watermill in the Ozarks: the big wheel turns, sycamore leaves ride the pond past an iron bridge, and a white goose will not let the miller's helper by with a sack of meal. "
                       "#arkansas #watermill #pixelart"}
TEXT = ('#081640', '#4C0C2A')          # the series' dark pair, for pale day skies

pk.register_ramps({
    'ar_day': pk.make_ramp(['#33527A', '#5880A6', '#86AAC6', '#B6CBD2', '#E8DCC0', '#FFF1D2']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    'ar_bluff': pk.make_ramp(['#24263C', '#444860', '#6E6C76', '#A2947E', '#D8C098', '#FCEBC4']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_hay': pk.make_ramp(['#30304A', '#625650', '#987C50', '#C8A45C', '#E8CC86', '#FFF0C0']),
    'ar_grass': pk.make_ramp(['#17262E', '#30483E', '#566A46', '#868C52', '#BEB674', '#ECE0AC']),
    'ar_gravel': pk.make_ramp(['#2A2E3E', '#50545E', '#7E7C7A', '#AEA490', '#D8C8A6', '#F8EACA']),
    'ar_jade': pk.make_ramp(['#0C2632', '#16444A', '#2A6A62', '#549280', '#98BEA2', '#DEEACA']),
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_millred': pk.make_ramp(['#280E20', '#5C1828', '#982A2A', '#C84C36', '#EA8A60', '#FFCCA2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_lichen': pk.make_ramp(['#26323A', '#46584E', '#707E62', '#9CA67C', '#C8CC9E', '#EEECC8']),
})
FINE = ('ar_day', 'ar_far', 'ar_jade', 'ar_foam')   # quarter steps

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


# ---- the view and the mill, in metres

class View:
    """A pinhole looking level, `eye` m above the pond: f px a metre at 1 m, the horizon on row h. The mill's near corner stands at (x, z); its wet wall runs away to the right, turned `turn` degrees
    out of the picture's plane, its land wall away to the left, square to it."""

    def __init__(self, f, h, eye, corner, turn):
        self.f, self.h, self.eye = f, h, eye
        a = np.radians(turn)
        self.c = np.array([(corner[0] - 31.5) * corner[1] / f, corner[1]])
        self.wet, self.land = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])

    def at(self, s, t, h):
        """The (x, row) of a point s m along the wet wall, t m along the land wall (minus: out over the water) and h m above the pond."""
        x, z = self.c + s * self.wet + t * self.land
        return 32 + self.f * x / z, self.h - self.f * (h - self.eye) / z

    def on_wall(self, X, Y, off=0.0):
        """For screen points: how far along the wet wall and how high the ray meets the plane `off` m out from it."""
        u, v = (X - 32) / self.f, (Y - self.h) / self.f
        cx, cz = self.c - off * self.land
        s = (u * cz - cx) / (self.wet[0] - u * self.wet[1])
        return s, self.eye - v * (cz + s * self.wet[1])


LONG, DEEP, FOOT, EAVE, RIDGE = 11.0, 8.6, 1.3, 9.4, 14.2          # the mill: metres along the water, back from it, the stone foot, the eaves and the ridge above the pond


def quad(V, *pts):
    return poly([V.at(*p) for p in pts])


def boards(T, on, name, base, V, wall):
    """Clapboards: level laps that follow the wall away, each with a fine darker line under it."""
    if wall == 'wet':
        s, h = V.on_wall(XX + 0.5, YY + 0.5)
    else:
        u, v = (XX + 0.5 - 32) / V.f, (YY + 0.5 - V.h) / V.f
        t = (u * V.c[1] - V.c[0]) / (V.land[0] - u * V.land[1])
        s, h = t, V.eye - v * (V.c[1] + t * V.land[1])
    lap = np.floor(h * V.f / V.c[1] / 2.0)
    T.put(on, name, whole(base + 0.5 * (np.mod(lap, 2) - 0.5) + 0.9 * (vn(s * 3, lap * 3, 3.0, 5) - 0.5), 2))


def window(T, x, row, w, h, trim, glass):
    """A sash window: white trim round two panes, one above the other."""
    x, row = int(round(x)), int(round(row))
    T.put(box(x - 1, row - 1, x + w, row + h), 'ar_white', trim)
    T.put(box(x, row, x + w - 1, row + h - 1), 'ar_slate', glass)
    if h >= 4:
        T.put(box(x, row + h // 2, x + w - 1, row + h // 2), 'ar_white', trim - 1.4)


def mill(T, V, P):
    k = V.f / V.c[1]
    wet = quad(V, (0, 0, FOOT), (LONG, 0, FOOT), (LONG, 0, EAVE + 0.4), (0, 0, EAVE + 0.4))
    land = quad(V, (0, 0, FOOT), (0, DEEP, FOOT), (0, DEEP, EAVE + 0.4), (0, 0, EAVE + 0.4))
    boards(T, land, 'ar_millred', 2.5, V, 'land')
    boards(T, wet, 'ar_millred', 6.0, V, 'wet')
    # the stone foot
    for on, base in ((quad(V, (0, 0, -0.3), (LONG, 0, -0.3), (LONG, 0, FOOT), (0, 0, FOOT)), 6.4), (quad(V, (0, 0, -0.3), (0, DEEP, -0.3), (0, DEEP, FOOT), (0, 0, FOOT)), 3.2)):
        T.put(on, 'ar_bluff', whole(base + 2.4 * (vn(XX, 1.7 * YY + 3 * np.mod(XX // 3, 2), 2.6, 8) - 0.5), 2))
    # windows and doors
    for s, h in P['wet_windows']:
        x, y = V.at(s, 0, h)
        window(T, x, y, 2, P['pane'], 8.4, 2.4)
    for t, h in P['land_windows']:
        x, y = V.at(0, t, h)
        window(T, x, y, 1 if k < 3 else 2, P['pane'], 4.8, 1.8)
    for t, h, tall in P['doors']:
        x, y = V.at(0, t, h)
        x, y, w = int(round(x)), int(round(y)), P['door']
        T.put(box(x - 1, y - tall, x + w, y), 'ar_white', 4.2)
        T.put(box(x, y - tall + 1, x + w - 1, y), 'ar_wood', 1.4)
    # corner boards and the board under the eaves
    x, y = V.at(0, 0, FOOT)
    top = V.at(0, 0, EAVE)[1]
    T.put(box(int(round(x)), int(round(top)), int(round(x)), int(round(y)) - 1), 'ar_white', 8.0)
    x1, y1 = V.at(LONG, 0, FOOT)
    T.put(box(int(round(x1)) - 1, int(round(V.at(LONG, 0, EAVE)[1])), int(round(x1)) - 1, int(round(y1)) - 1), 'ar_white', 7.4)
    # the tin roof, hipped, its eaves standing out all round
    e, r0, r1, m = 0.6, 3.4, 7.6, DEEP / 2
    a, b, c = (-e, -e, EAVE - 0.1), (LONG + 0.2, -e, EAVE - 0.1), (-e, DEEP + e, EAVE - 0.1)
    p, q = (r0, m, RIDGE), (r1, m, RIDGE)
    left, right = quad(V, a, p, c), quad(V, a, b, q, p)
    s, _ = V.on_wall(XX + 0.5, YY + 0.5)
    T.put(left, 'ar_slate', 4.0)
    T.put(right, 'ar_slate', whole(7.6 - 0.9 * (np.mod(np.floor((XX + 0.45 * YY) / 3), 2)), 2))
    for u in np.linspace(0, 1, 90):                                     # the lit edge of the ridge and the shadow under the eaves
        x, y = V.at(r0 + (r1 - r0) * u, m, RIDGE)
        T.dot(np.floor(x), np.floor(y), 'ar_slate', 9.0)
    under = shifted(right | left, 0, 1) & ~(right | left)
    T.lift(under & wet, -2.4)
    T.lift(under & land, -1.2)


def wheel_shadow(T, V, P):
    s, h = V.on_wall(XX + 0.5, YY + 0.5)
    on = np.hypot(s - P['wheel'][0] + 0.5, h - P['wheel'][1]) < P['wheel'][2] * 1.02
    T.lift(on & T.isa('ar_millred'), -3.4)
    T.lift(on & T.isa('ar_bluff'), -2.6)


PADDLES, SPOKES = 14, 7


def wheel(V, P, p):
    """The undershot wheel at pose p: two rims of broad boards, flat paddles between them and past them, seven thin arms. Laid in slices from the wall outward on a 6x grid. It turns a quarter of a
    paddle's spacing a pose, eight paddles a loop. Returns steps on ar_wood, NaN where there is none."""
    q = 6
    s0, h0, R = P['wheel']
    g = (np.arange(N * q) + 0.5) / q
    X, Y = np.meshgrid(g, g)
    tone = np.full(X.shape, np.nan)
    turn = 2 * np.pi / PADDLES * p / 4.0
    slices = np.linspace(0.35, 1.75, 9)
    for i, off in enumerate(slices):
        s, h = V.on_wall(X, Y, off)
        a, b = s - s0, h - h0
        r, ang = np.hypot(a, b) / R, np.arctan2(b, a) - turn
        dry = np.clip((b / R + 0.75) / 1.1, 0, 1)                      # wet and dark low down, on the rising side longest
        u = np.mod(ang / (2 * np.pi) * PADDLES, 1.0)
        end = i in (0, len(slices) - 1)
        front = i == len(slices) - 1
        inside = r < 0.74
        if i == 0:
            tone[inside] = 1.6                                         # the wall's shadow seen through the wheel
        board = (r > 0.66) & (r < 1.0) & (np.abs(u - 0.5) < 0.22 / np.maximum(r, 0.5))
        tone[board] = ((9.2 if front else 3.0 + 1.6 * i / len(slices)) - 2.2 * (1 - dry))[board]
        if end:
            w = np.mod(ang / (2 * np.pi) * SPOKES, 1.0)
            arm = (r < 0.70) & (np.abs(w - 0.5) * 2 * np.pi / SPOKES * r * R < 0.17)
            tone[arm] = 3.0 if front else 2.0
            ring = (r > 0.54) & (r < 0.79)
            tone[ring] = ((6.6 if front else 2.8) - 1.6 * (1 - dry) + 0.6 * a / R)[ring]
            hub = r < 0.16
            tone[hub] = 5.0 if front else 3.0
        tone[h < 0.05] = np.nan
    b = tone.reshape(N, q, N, q).transpose(0, 2, 1, 3).reshape(N, N, q * q)
    out = np.full((N, N), np.nan)
    on = np.isfinite(b).mean(-1) >= 0.5
    out[on] = np.nanmedian(b[on], axis=-1)
    hole = ~on & (sum(shifted(on, *d).astype(int) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))) >= 3)
    out[hole] = 2.6
    return out


# ---- the iron bridge

def bridge(T, P):
    """One span with a curved top chord, seen square on from far off: posts evenly spaced, one slanting rod in each bay, leaning in toward the middle and mirrored about it."""
    x0, bay, deck, rise = P['bridge']
    n = 7
    tops = [0] + [int(round(rise * (0.72 + 0.28 * (1 - (2 * abs(i - n / 2) / (n - 2)) ** 2)))) for i in range(1, n)] + [0]
    ink = ('ar_iron', 3.6)
    T.put((XX >= x0 - 14) & (XX <= x0 + n * bay + 12) & (YY == deck), 'ar_iron', 5.4)       # the deck's lit edge, with its approaches
    T.put((XX >= x0) & (XX <= x0 + n * bay) & (YY == deck + 1), 'ar_iron', 2.6)
    for i in range(n):
        a, b = x0 + i * bay, x0 + (i + 1) * bay
        rod(T, a, deck - tops[i], b, deck - tops[i + 1], *ink)                     # the top chord and the end posts
        if 0 < i < n - 1 and i != n // 2:
            lean = (a, deck - tops[i], b, deck) if i < n // 2 else (b, deck - tops[i + 1], a, deck)
            rod(T, *lean, 'ar_iron', 5.6)
    for i in range(1, n):
        T.put((XX == x0 + i * bay) & (YY >= deck - tops[i]) & (YY < deck), *ink)
    for x in (x0, x0 + n * bay):                                                            # stone piers
        T.put(box(x - 1, deck + 2, x + 1, P['far']), 'ar_bluff', 6.4)
        T.put(box(x - 1, deck + 2, x - 1, P['far']), 'ar_bluff', 4.0)


def rod(T, x0, y0, x1, y1, name, step):
    """A one-pixel line, one pixel to a column or to a row, never two side by side."""
    n = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(n + 1):
        T.dot(np.floor(x0 + (x1 - x0) * i / n + 0.5), np.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def stroke(T, pts, name, step, width=1):
    """A limb through (x, row) points, `width` pixels thick at its start and one at its end."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            T.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, name, step)
            if width > 1:
                T.dot(x0 + (x1 - x0) * t + 1, y0 + (y1 - y0) * t, name, step - 1.6)


# ---- the sycamores

def crowns(T, spec, name='ar_hickory', seed=0, floor=99):
    """Far crowns: a dark body, then billows lit from the right."""
    for i, (cx, cy, r, base, *kind) in enumerate(spec):
        leaf = vn(XX + 7 * i, YY, 1.7, 71 + seed)
        d = np.hypot((XX - cx) / r, (YY - cy) / (0.9 * r))
        on = (d < 0.84 + 0.5 * (leaf - 0.35)) & (YY < floor)
        light = 0.62 * (XX - cx) / r - 0.70 * (YY - cy) / r
        T.put(on, kind[0] if kind else name, whole(base + 2.0 * light + 2.0 * (vn(XX + 9 * i, YY, 1.5, 73 + seed) - 0.5), 2))


def sycamore(T, P):
    """The near sycamore at the right: pale upper limbs, a trunk that flakes in patches of cream, olive and brown, gold billows with sky between them."""
    tr = P['trunk']
    for pts, w in P['limbs']:
        stroke(T, pts, 'ar_bluff', 8.0, w)
    rows = np.clip(YY, tr[0][1], tr[-1][1])
    mid, half = curve([(y, x) for x, y, _ in tr], rows), curve([(y, w) for _, y, w in tr], rows)
    on = (np.abs(XX - mid) <= half) & (YY >= tr[0][1]) & (YY <= tr[-1][1])
    side = (XX - mid) / np.maximum(half, 0.5)
    T.put(on, 'ar_bluff', whole(7.2 + 1.7 * side, 2))
    patch = vn(XX * 1.0, YY * 0.62, 1.9, 37)
    low = np.clip((YY - tr[0][1]) / 40.0, 0, 1)
    T.put(on & (patch > 0.80 - 0.18 * low), 'ar_bark', whole(5.0 + 1.2 * side, 2))
    T.put(on & (patch < 0.20 + 0.06 * low), 'ar_lichen', whole(5.4 + 1.2 * side, 2))
    leaf = vn(XX, YY, 1.8, 171)
    for i, (cx, cy, r) in enumerate(P['billows']):
        d = np.hypot((XX - cx) / r, (YY - cy) / (0.82 * r))
        light = 0.60 * (XX - cx) / r - 0.70 * (YY - cy) / r
        T.put((d < 0.80 + 0.55 * (leaf - 0.35)) & (leaf > 0.15), 'ar_hickory', whole(5.6 + 2.1 * light + 2.0 * (vn(XX + 9 * i, YY, 1.5, 173) - 0.5), 2))


# ---- the pond

def mirror(T, V, P):
    """What the still water shows: each column turned over at its own waterline, a little darker, the sky as pale jade. Returns the water's mask, its ramps and steps."""
    line = np.full(N, float(P['shore']))
    xs = np.arange(N)
    s, _ = V.on_wall(xs + 0.5, np.full(N, V.h + 1.0))
    c = V.at(0, 0, 0)[0]
    end = V.at(LONG, 0, 0)[0]
    for x in xs:
        if c <= x <= end:
            line[x] = V.at(float(np.clip(s[x], 0, LONG)), 0, 0)[1]
    line[:max(0, int(round(c)))] = N                         # the yard, not the pond
    line = np.round(line)
    water = YY >= line[None, :]
    R = T.copy()
    src = np.clip(2 * line[None, :] - 1 - YY - P.get('squash', 0) * (YY - line[None, :]), 0, N - 1).astype(int)
    col = XX.astype(int)
    name, step = T.name[src, col], T.step[src, col]
    sky = np.isin(name, [T.index('ar_day'), T.index('ar_iron'), T.index('ar_far')])
    R.name[water], R.step[water] = name[water], np.clip(step - 1.5, 0, 10)[water]
    deep = (YY - line[None, :]) / 22.0
    R.put(water & sky, 'ar_jade', whole(5.9 - 2.4 * deep, 4))
    for nm, by in (('ar_white', -2.0), ('ar_hickory', -0.6), ('ar_slate', -1.0)):
        R.lift(water & R.isa(nm), by)
    R.put(water & R.isa('ar_white') & (XX > c + 6), 'ar_jade', 5.6)      # the far corner's white board is too thin to keep its shape in the water
    wood = water & R.isa('ar_wood')
    R.step[wood] = 2.4 + 0.45 * (R.step[wood] - 1.0)
    return water, R, line


def ripple(water, R, line, p):
    """The mirror broken: rows go in pairs, each pair pushed a pixel to one side by a slow wave of its own, and level streaks of open jade water slide through it by whole wavelengths a loop."""
    out = R.copy()
    pair = (YY // 2)
    d = YY - line[None, :]
    push = np.round(1.1 * np.clip(d / 6.0, 0, 1) * np.sin(2 * np.pi * (p / BEATS + pair * 0.37))).astype(int)
    col = np.clip(XX.astype(int) + push, 0, N - 1)
    row = YY.astype(int)
    ok = water & water[row, col]
    out.name[ok], out.step[ok] = R.name[row, col][ok], R.step[row, col][ok]
    long = 32.0
    phase = _hash(YY, 0 * YY, 91)
    way = np.where(_hash(YY, 0 * YY, 17) > 0.35, 1, -1)
    wave = np.cos(2 * np.pi * ((XX - way * p) / long + phase)) + 0.5 * np.cos(2 * np.pi * ((XX - way * p) / long * 2 + 3 * phase))
    streak = water & (d >= 1) & (_hash(YY, 0 * YY, 53) < 0.30 + 0.35 * np.clip(d / 14, 0, 1)) & (wave > 0.55)
    out.put(streak, 'ar_jade', whole(np.where(R.isa('ar_jade'), R.step + 1.0, 4.6 + 0.8 * _hash(YY, 0 * YY, 29)), 4))
    return out


def race(im, V, P, p):
    """White water where the paddles leave the pond, and drops that fall from the boards on the rising side, each falling a whole drop's spacing in eight poses."""
    s0, h0, R = P['wheel']
    y0 = V.at(s0, -1.0, 0)[1]
    x0, x1 = V.at(s0 - 0.8 * R, -1.0, 0)[0], V.at(s0 + 1.05 * R, -1.0, 0)[0]
    for x in range(int(x0), int(x1) + 4):
        v = 0.5 + 0.5 * np.cos(2 * np.pi * ((x - p) / 8.0))
        y = int(round(V.at(s0 + (x - (x0 + x1) / 2) / V.f * V.c[1], -1.0, 0)[1]))
        put(im, x, y, 'ar_foam', 5.0 + 2.4 * v)
        if v > 0.6 and x > (x0 + x1) / 2:
            put(im, x, y + 1, 'ar_foam', 4.4)
    for ang, start in ((18, 0), (-8, 3), (-32, 6), (42, 5)):
        a = np.radians(ang)
        x, top = V.at(s0 + 0.98 * R * np.cos(a), -1.75, h0 + 0.98 * R * np.sin(a))
        q = (p + start) % 8
        y = top + 0.6 + 0.16 * q * q + 0.7 * q
        if y < y0:
            put(im, x, y, 'ar_foam', 7.4)


def put(im, x, y, name, step):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = colours(name, np.array(float(step)))


def on_water(im, lanes, land, p):
    """Leaves riding the pond to the right, away from the wheel. In each lane one leaf comes down in every loop, where the falling one lands, and every leaf rides on by `far` px a loop until it is
    off the panel: at the join each has reached the place of the one before it."""
    for x0, y0, far, tilt, land_at in lanes:
        for i in range(12):
            q = p - land_at + BEATS * i
            if q < 0:
                continue
            x, y = x0 + far * q / BEATS, y0 + tilt * q / BEATS
            if x > N + 2:
                break
            for dx, st in ((0, 7.6), (1, 6.2)):
                c, r = int(round(x)) + dx, int(round(y))
                if 0 <= c < N and 0 <= r < N and not land[r, c]:
                    im[r, c] = colours('ar_leaf', np.array(st))


def falling(im, drops, lanes, p):
    """The leaves on their way down, each swinging from side to side and landing at its lane's start."""
    for (x0, y0, dur), (lx, ly, _, _, land_at) in zip(drops, lanes):
        q = (p - (land_at - dur)) % BEATS
        if q >= dur:
            continue
        u = q / dur
        x = x0 + (lx - x0) * u + 2.2 * np.sin(q * 0.75) * (1 - u)
        y = y0 + (ly - y0) * u
        flat = q % 4 < 2
        for dx, dy, st in ((0, 0, 8.4), (1, 0, 6.8)) if flat else ((0, 0, 7.6), (0, 1, 6.0)):
            put(im, x + dx, y + dy, 'ar_leaf', st)
# ---- the goose, drawn facing left; it faces right mirrored

HEAD_UP = ['..www............',
           'oowkww...........',
           'OOwwwv...........',
           '..vwwv...........',
           '...wwv...........',
           '...wwv...........',
           '..wwwv...........']
BODY = ['.wwwwwwwww.......',
        '.wwwwwwwwwwwww.w.',
        'wwwwwwvvvvwwwwww.',
        'wwwwwgvvvvvvwww..',
        'vwwwwwggvvvvgw...',
        '.vvwwwwwggggv....',
        '..ssvvvwvvss.....']
LEGS = {'stand': ['.....O..O........', '.....o..o........', '....oo.oo........'],
        'a': ['....O....O.......', '...o.....o.......', '..oo....oo.......'],
        'b': ['.....O..O........', '.....o..oo.......', '....oo...........']}
HONK = ['.................',
        '.................',
        'oo.www...........',
        '.ooowkww.........'[:17],
        '..rwwwwwv........',
        'oo.vwwwwwv.......',
        '.....vwwwwwwww...']
GOOSE = {
    'stand': HEAD_UP + BODY + LEGS['stand'],
    'a': HEAD_UP + BODY + LEGS['a'],
    'b': HEAD_UP + BODY + LEGS['b'],
    'honk': ['oo..www..............',
             '.ooowkww.............',
             '..rrwwwwv............',
             '.oo.vwwwwv...........',
             '......vwwwv..........',
             '.......vwwwwwwww.....',
             '......wwwwwwwwwwwww.w',
             '......wwwwwvvvvwwwwww',
             '......wwwwgvvvvvvwww.',
             '......vwwwwggvvvvgw..',
             '.......vvwwwwggggv...',
             '........ssvvwvvss....',
             '..........O...O......',
             '..........o...o......',
             '.........oo..oo......'],
    'ruffle': ['...www...............',
               '.oowkww....w...w.....',
               '.OOwwwv...www.www....',
               '...vwwv..wwvwwwvwww..',
               '...wwwvwwwwvvwwvvww..',
               '..wwwwwwwwwwvwwwvww..',
               '.wwwwwwwgwwwvvwwvvww.',
               '.wwwwwwwwgvwwvvwwwwww',
               '.vwwwwwwwwggvvvvwww..',
               '..vwwwwwwwwwwwwwww...',
               '...vvvwwwwwwwwvv.....',
               '.....ssvvwvvvss......',
               '........O..O.........',
               '........o..o.........',
               '.......oo.oo.........'],
    'turn': ['..www......',
             'oowkww.....',
             'OOwwwv.....',
             '..vwwv.....',
             '...wwv.....',
             '..wwwwv....',
             '..wwwwww...',
             '.wwwwwwwww.',
             '.wwwwwvvwww',
             'wwwwwgvvvww',
             'wwwwwwgvvw.',
             'vwwwwwwwww.',
             '.vvwwwwvv..',
             '..ssvvss...',
             '...O..O....',
             '...o..o....',
             '..oo.oo....'],
}
ANCHOR = {'stand': 6, 'a': 6, 'b': 6, 'honk': 12, 'ruffle': 9, 'turn': 4}      # the column of each drawing that stands over the goose's place
GOOSE_INK = dict(w=('ar_white', 9.0), v=('ar_white', 7.0), g=('ar_white', 5.6), s=('ar_white', 4.4), k=('ar_slate', 0.8), o=('ar_lamp', 4.6), O=('ar_lamp', 3.4), r=('ar_cloth_red', 2.6))

# ---- the miller's helper, facing right, a sack in both arms

HELPER = {
    'stand': ['...hhhh...',
              '..hhhss...',
              '..hhesks..',
              '.hhhsssS..',
              '.hh..ss...',
              '..tatat.c.',
              '.ttaaatcCc',
              '.tttattccc',
              '.TtttttsCc',
              '..AaaacccC',
              '..AaaaccCC',
              '..Aaaaa...',
              '..Aaaaa...',
              '..dd.dd...',
              '..dd.dd...',
              '..bb.bbb..'],
}
_S = HELPER['stand']
HELPER['step'] = _S[:13] + ['..ddddd...', '.dd..dd...', '.bb..bbb..']
HELPER['hitch'] = _S[:4] + ['.hh..ss.c.', '..tatatcCc', '.ttaaatccc', '.TttttsccC', '..AaaacCcC', '..AaaaccCC', '..Aaaaa...', '..Aaaaa...', '..Aaaaa...'] + _S[13:]
HELPER['back'] = ['..hhhh....', '.hhhss....', '.hhesks...', 'hhhsssS...', 'hh..ss....', '.tatat.c..', 'ttaaatcCc.', 'tttattccc.', 'TtttttsCc.', '.AaaacccC.', '..AaaccCC.', '..Aaaaa...', '..Aaaaa...',
                  '..ddddd...', '.dd..dd...', '.bbb.bbb..']
HELPER_INK = dict(h=('ar_hair', 1.6), e=('ar_skin', 4.6), s=('ar_skin', 6.0), S=('ar_skin', 5.2), k=('ar_hair', 0.2), t=('ar_cloth_teal', 4.4), T=('ar_cloth_teal', 3.0), a=('ar_white', 8.4), A=('ar_white', 6.2),
                  c=('ar_hay', 7.8), C=('ar_hay', 6.0), d=('ar_denim', 3.6), b=('ar_bark', 2.4))

# pose by pose: the goose's drawing, its place along its beat (px left of where it starts) and whether it faces right; the helper's drawing and steps forward (px)
GOOSE_STORY = ([('stand', 0, False)] * 4 + [('a', 1, False), ('b', 3, False), ('a', 4, False), ('b', 6, False), ('a', 7, False), ('b', 9, False)] + [('stand', 9, False)] * 1 + [('honk', 9, False)] * 3 + [('stand', 9, False)] * 1
               + [('honk', 9, False)] * 3 + [('stand', 9, False)] * 1 + [('ruffle', 9, False)] * 4 + [('turn', 9, False), ('turn', 9, True)]
               + [('a', 7, True), ('b', 5, True), ('a', 3, True), ('b', 1, True), ('stand', 0, True), ('turn', 0, True), ('turn', 0, False)])
HELPER_STORY = ([('stand', 0)] * 3 + [('step', 1), ('stand', 2), ('step', 3), ('stand', 4)] + [('stand', 4)] * 4 + [('back', 3), ('back', 2), ('stand', 1)] + [('stand', 1)] * 1 + [('back', 0)] * 3 + [('stand', 0)] * 2
                + [('hitch', 0)] * 3 + [('stand', 0)] * 9)
assert len(GOOSE_STORY) == BEATS and len(HELPER_STORY) == BEATS, (len(GOOSE_STORY), len(HELPER_STORY))


def goose(T, P, p):
    kind, along, right = GOOSE_STORY[p]
    rows, a = GOOSE[kind], ANCHOR[kind]
    x, foot = P['goose']
    x -= along
    x0 = x - (len(rows[0]) - 1 - a) if right else x - a
    T.sprite(rows, x0, foot, GOOSE_INK, flip=right)
    return x


def helper(T, P, p):
    kind, along = HELPER_STORY[p]
    x, foot = P['helper']
    T.sprite(HELPER[kind], x + along, foot, HELPER_INK)
    return x + along
# ---- the two versions

PLAN = {
    True: dict(view=(80.0, 30.0, 4.0, (14.0, 25.0), 38.0), shore=36, far=34, sky=[(0, 2.6), (8, 3.6), (18, 5.6), (28, 8.0)],
               wet_windows=[(1.7, 8.7), (6.4, 8.7), (1.7, 5.4)], land_windows=[(6.5, 8.3), (6.5, 5.4)], doors=[(3.6, 7.0, 6), (3.6, 4.1, 5), (3.6, 1.3, 6)], pane=4, door=3,
               wheel=(5.5, 2.3, 2.75), bridge=(29, 6, 27, 9), hills=[(20, 28), (34, 29), (46, 29), (56, 28.5), (64, 27)],
               back=[(0, 22, 7, 5.0), (4, 27, 4, 4.4), (3, 32, 8, 4.4), (37, 30, 5, 5.0), (43.5, 33, 3.0, 5.0, 'ar_oak'), (48.5, 32, 3.6, 5.2), (54, 33, 3.0, 5.0, 'ar_oak'), (58, 32, 3.4, 4.8), (62, 31, 5, 4.8)],
               bank=[(-1, 41), (12, 43.0), (15, 46), (20, 50.5), (28, 55), (38, 58.5), (50, 60), (58, 59), (64, 57)],
               turf=3.1, trunk=[(63, 4, 1.0), (62, 26, 1.6), (61, 44, 2.0), (60.5, 56, 2.6), (60, 60, 4.0)],
               limbs=[([(61.5, 14), (55, 7), (47, 3)], 1), ([(61, 20), (53, 13)], 1)],
               billows=[(62, 0, 7), (54, 1, 6), (46, 1, 4.6), (59, 8, 5), (51, 9, 3.6), (64, 14, 4), (41, 0, 2.6)],
               lanes=[(40, 43, 9, 1, 14), (46, 52, 11, 1, 27), (45, 40, 8, 0, 10)], drops=[(47, 8, 11), (52, 12, 12), (44, 5, 10)],
               goose=(44, 62), helper=(7, 51), sacks=(-3, 63)),
    False: dict(view=(54.0, 43.0, 4.0, (9.5, 25.0), 38.0), shore=47, far=46, sky=[(0, 2.7), (4, 2.95), (24, 3.2), (33, 4.4), (42, 6.8)],
                wet_windows=[(1.8, 8.4), (6.4, 8.4), (1.8, 5.2)], land_windows=[(6.3, 8.0), (6.3, 5.1)], doors=[(3.6, 6.8, 4), (3.6, 4.0, 4), (3.6, 1.3, 4)], pane=3, door=2,
                wheel=(5.9, 2.3, 2.75), bridge=(25, 5, 40, 7), hills=[(14, 41), (30, 41), (44, 41), (56, 41), (64, 41)],
                back=[(0, 36, 6, 5.0), (1, 43, 6, 4.4), (26, 43, 4, 5.4), (33, 44.5, 3.4, 5.0), (39, 45, 3, 5.0, 'ar_oak'), (45, 44.5, 3.0, 5.2), (51, 44.5, 3.4, 4.8), (56, 44.5, 3, 4.8, 'ar_oak'), (62, 43, 4, 5.4)],
                bank=[(-1, 50), (8, 51.5), (12, 54), (20, 57.5), (30, 60), (44, 61.5), (56, 61), (64, 60)],
                turf=2.8, trunk=[(62, 6, 0.8), (61.5, 26, 1.2), (60.5, 46, 1.8), (60, 57, 2.4), (59.6, 61, 3.6)],
                limbs=[([(62, 14), (56, 6), (50, 2)], 1), ([(62, 22), (57, 16)], 1)],
                billows=[(64, 0, 7), (57, 0, 5.0), (51, 0, 3.0), (57, 7, 2.6), (63, 9, 5), (64, 18, 4), (58, 14, 2.4)],
                lanes=[(38, 50, 9, 1, 14), (48, 58, 11, 1, 27)], drops=[(54, 30, 9), (57, 30, 9)],
                goose=(42, 62), helper=(3, 61), sacks=None),
}


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


SACKS = ['..c.ccC.........',
         '...cccC.........',
         '....rr..........',
         '...cCcCd...c.cC.',
         '.cccCccCCd..ccC.',
         'ccccCcccCCd..rr.',
         'cccCcccccCd.cCcC',
         'cccCcccccCdccCcc',
         'ccccccccCCdcCccc',
         'ccccccccCCdccccc',
         'ccccccccCCdccccC',
         'ccccccccCCdccccC',
         'cccccccCCCdccccC',
         '.CCCCCCCdd.CCCCd']          # full sacks of meal, blank, their necks tied with twine
SACK_INK = dict(c=('ar_hay', 7.8), C=('ar_hay', 6.0), d=('ar_hay', 3.4), r=('ar_cloth_red', 3.4))

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    V = View(*P['view'])
    T = Tones()
    T.put(YY < N, 'ar_day', whole(sky_steps(P['sky'], YY), 4))
    crest = np.round(curve(P['hills'], XX) + 1.2 * (vn(XX, 0 * XX, 5.0, 4) - 0.5))
    T.put(YY >= crest, 'ar_far', whole(7.0 - 0.2 * (YY - crest), 4))
    T.put(YY >= P['shore'] - 4, 'ar_oak', whole(2.8 + 1.4 * (vn(XX, YY, 2.0, 45) - 0.5), 2))
    T.put(YY >= P['shore'] - 2 + np.round(1.6 * (vn(XX, 0 * XX, 4.0, 44) - 0.5)), 'ar_grass', whole(4.6 + 1.6 * (vn(XX, YY, 2.0, 46) - 0.5), 2))        # the far bank
    crowns(T, P['back'], floor=P['shore'] - 1)
    bridge(T, P)
    mill(T, V, P)
    wheel_shadow(T, V, P)
    W = T.copy()                                            # with the wheel at rest, for the mirror
    w = wheel(V, P, 0)
    W.put(np.isfinite(w), 'ar_wood', np.nan_to_num(w))
    water, R, line = mirror(W, V, P)
    bank = np.round(curve(P['bank'], XX) + 1.0 * (vn(XX, 0 * XX, 2.2, 14) - 0.5))
    G = Tones()                                             # the near bank: worn earth from the mill's door to the water, turf and fallen leaves
    land = YY >= bank
    G.put(land, 'ar_grass', whole(P['turf'] + 2.0 * (vn(XX, 1.7 * YY, 3.2, 31) - 0.5) + 1.5 * ease((XX - 0.9 * (YY - 50) - 10) / 6) * ease((46 - XX) / 8), 2))
    G.put(land & (YY - bank < 1), 'ar_grass', 2.6)
    gx, gy = P['goose']
    keep = ((XX > gx - 18) & (XX < gx + 6) & (YY > gy - 3)) | (np.hypot(XX - P['helper'][0] - 4, YY - P['helper'][1] + 1) < 9)      # none under the goose's feet or the helper's
    litter = land & ~keep & (YY - bank >= 2) & (_hash(XX // 2, YY, 63) < 0.05)
    G.put(litter, 'ar_leaf', whole(5.4 + 2.0 * _hash(XX // 2, YY, 64), 2))
    if P['sacks']:
        G.sprite(SACKS, *P['sacks'], SACK_INK)
    F = Tones()
    sycamore(F, P)
    _STILL[art] = V, T, water, R, line, land, G, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    V, T, water, R, line, land, G, F = still(art)
    out = np.zeros((N, N, 3))
    M = T.copy()
    w = wheel(V, P, p)
    M.put(np.isfinite(w), 'ar_wood', np.nan_to_num(w))
    K = ripple(water, R, line, p)
    shown = water & ~(np.isfinite(w))
    names = [M.index(n) for n in K.names]
    for i, j in enumerate(names):
        on = shown & (K.name == i)
        M.name[on], M.step[on] = j, K.step[on]
    M.lay(out)
    race(out, V, P, p)
    on_water(out, P['lanes'], land, p)
    G.lay(out)
    F.lay(out)
    falling(out, P['drops'], P['lanes'], p)
    A = Tones()
    hx, gx = helper(A, P, p), goose(A, P, p)
    for x, foot, wide in ((hx + 1, P['helper'][1], 5.0), (gx - 1, P['goose'][1], 8.0)):              # their shadows, short and soft, to the left of their feet, away from the sun
        on = land & G.isa('ar_grass', 'ar_leaf') & (((XX - x) / wide) ** 2 + ((YY - foot) / 1.2) ** 2 < 1)
        out[on] = out[on] * 0.74 + np.array([6.0, 8.0, 18.0])
    A.lay(out)
    return out


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'millpond')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_day', i / 10))) for t in TEXT for i in range(29, 101)) >= 4.55
    skies = {'late afternoon': [(y, pk.shade('ar_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
