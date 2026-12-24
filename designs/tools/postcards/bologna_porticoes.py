"""bologna-porticoes: somebody carries an open umbrella where not a drop falls, and folds it at the one spot where it was needed; Italy, held for 25 May 2029, on a 64x64 LED panel.

The picture. The end of an arcade in Bologna in a spring downpour. On the left a high round arch in orange plaster opens on the arches behind it, four more, each smaller and lighter, all drawn to one vanishing point, with a lamp hanging in the first bay and a polished floor. In the wall on the left glows the slanting window of a delicatessen: a ham, a salami and a wheel of cheese with a wedge cut out, behind a green frame. On the right everything is cool: a strip of wet sky, houses across the street with arches of their own, long streaks of rain that fall evenly, small crowns where drops strike the paving. A verdigris downpipe at the corner is broken off, and its water falls in one rope past the last pier. The arch's light lies in the wet stones in front.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The careful one, about sixty, in a violet coat, teal boots and a rain hat, stands dry under the vault with an open umbrella and holds out a hand to feel for rain. The neighbour in the cream jacket looks up at the umbrella. A cyclist in an azure cape and a pink helmet comes round the corner with a big loaf in the basket. The careful one folds the umbrella, politely, and steps out of the way, which is out of the arcade and right under the broken pipe. The hat fills to its brim and runs over at both ends. The neighbour laughs behind a hand, the cyclist rides on dry shod past the window.

How the loop closes. The umbrella opens again under the pipe, the careful one walks back in below it, step by step, and stands where the vault keeps everything dry, umbrella up, hand out. The cyclist has gone round the block: a pink and blue dot grows down the street and turns the corner again. A customer in green comes out of the shop further in, looks at the rain and goes back. The rain falls six rows a pose with thirty-two from streak to streak, so that after thirty-two poses each streak is where it began. The water dries off hat and coat within a few poses.

Facts and sources, for shape and habit only. Bologna has about 62 km of porticoes, some 42 of them in the old town, and twelve sections of them have been on the World Heritage list since 2021 (UNESCO World Heritage Centre; Bologna Welcome, the city's tourist office). The old rule asked for a height of at least seven Bolognese feet, 2.66 m, so that a rider on horseback could pass (Italia.it). The lanes of the Quadrilatero are known for their food shops, with hanging hams and mortadella (Emilia-Romagna Tourism, the region's tourist office). Departures: this corner is no real place, no shop is meant; the arcade is seen from its end, with the wall that closes it cut open by an arch; no rain is drawn before the arch; the people are larger than the arches would make them; a hat holds less water and dries more slowly. The salami, the cheese and the polished floor are from general knowledge.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bologna-porticoes'
FRAMES, SPEED = 48, 200
META = {"title": "Rain under the Arches", "category": "creative",
        "description": "Rain bounces in the street while people stroll dry under the long orange arcades of Bologna, past a glowing delicatessen window. One of them carries an open umbrella where not a drop falls, and folds it, politely, for a cyclist with a loaf at the one spot where it was needed. "
                       "#bologna #rain #pixelart"}
# the series' text pair for dusk, shade and lamplight
TEXT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_portico': pk.make_ramp(['#2A1C36', '#643038', '#AE5A2C', '#DE9038', '#F8C870', '#FFF0C4']),          # the inside of a lamplit arcade: plum shade (0-1), brown red (2-3), burnt orange (4-5), amber (6-7), lamp cream (8-10)
    'it_rainwall': pk.make_ramp(['#2A2038', '#5C3040', '#9A4A32', '#C46C3C', '#E0A06C', '#F2D0A8']),          # orange plaster outdoors in grey rain light: ink plum (0-1), brick shade (2-3), burnt orange (4-5), pale orange edge (7-10)
    'it_rainstreet': pk.make_ramp(['#16243E', '#2C4460', '#48667E', '#7490A0', '#A8BCC0', '#DCE4DC']),          # houses, sky and air of a wet street under rain: ink blue (0-1), slate blue (2-4), rain grey (6-7), pale wet sky (8-10)
    'it_rainstone': pk.make_ramp(['#141E36', '#263C58', '#3C5A76', '#62849A', '#A2C0CA', '#EEF8F4']),          # wet paving under a grey sky: ink blue (0-1), blue slate (3-5), pale sheen (7-8), splash white (10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_crocus': pk.make_ramp(['#38286A', '#684E9E', '#9A7CCA', '#C4AAE4', '#E4D6F4', '#FCF6FF']),
    'it_wetstone': pk.make_ramp(['#141626', '#2C3048', '#50526A', '#966C5E', '#E09C58', '#FFE0A0']),
    'it_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'it_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'it_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'it_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'it_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'it_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'it_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_greenhole': pk.make_ramp(['#062420', '#0E4A3C', '#1E7A58', '#4CB07C', '#A0DCA8', '#ECFCDC']),
    'it_griddle': pk.make_ramp(['#14141E', '#282A36', '#424652', '#666C76', '#9A9EA2', '#D8D6CE']),
    'it_lemonleaf': pk.make_ramp(['#0A2420', '#16402C', '#2A603A', '#4E8648', '#8CB06C', '#D2DCA8']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'it_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('it_wetstone', 'it_greenhole')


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


# ---- the plan of each version. Near-plane pixels: the arcade ends in the wall that faces us, and its arches run away behind it to one vanishing point
# cx, hw, spring: middle, half width and springing row of the near arch (a half circle above it); floor: the row where the arcade's floor ends; vx, vy: the vanishing point; corner: the last column of our house; opp: where the houses across the street stand and how high
PLAN = {
    True: dict(cx=18, hw=21, spring=29, floor=55, vx=33, vy=34, corner=46, opp=(92, -36)),
    False: dict(cx=17, hw=20, spring=48, floor=56, vx=32, vy=43, corner=47, opp=(92, -26)),
}
SPOUT = {True: 17, False: 23}          # the row of the broken downpipe's mouth
BAY, RIB, FAR = .62, .13, 3.62          # from arch to arch, an arch's thickness, and where the arcade ends, in distances of the near arch from the eye
DEEP = 48.0          # one such distance in near-plane pixels


def arch(P, X, Y, more=0.0):
    """Inside the opening of an arch, widened by `more`."""
    r = P['hw'] + more + .3
    return (np.abs(X - P['cx']) <= r) & ((Y >= P['spring']) | (np.hypot(X - P['cx'], Y - P['spring']) <= r))


_RAYS = {}


def rays(art):
    """What each pixel meets inside the arcade: a kind, its distance z and its place (X, Y) in near-plane pixels. Kinds: 0 nothing, 1 an arch's face, 2 its inner side, 3 wall, 4 vault, 5 floor, 6 the open side, 7 the far end."""
    if art in _RAYS:
        return _RAYS[art]
    P = PLAN[art]
    kind, Z = np.zeros((N, N), int), np.ones((N, N))
    todo = arch(P, XX, YY) & (YY <= P['floor'])
    for z in np.arange(1.0, FAR, .01):
        X, Y = P['vx'] + (XX - P['vx']) * z, P['vy'] + (YY - P['vy']) * z
        k = int((z - 1.0 + 1e-6) / BAY)
        u = z - 1.0 - k * BAY
        low = Y > P['floor'] + .5
        what = np.where(low, 5, 0)
        if u < RIB:
            what = np.where(~low & ~arch(P, X, Y), 1 if u < .0099 else 2, what)
        else:
            side = np.abs(X - P['cx']) > P['hw'] + 4
            what = np.where(~low & ~arch(P, X, Y, 4), np.where(side, np.where(X < P['cx'], 3, 6), 4), what)
        new = todo & (what > 0)
        kind[new], Z[new] = what[new], z
        todo &= ~new
    kind[todo], Z[todo] = 7, FAR
    X, Y = P['vx'] + (XX - P['vx']) * Z, P['vy'] + (YY - P['vy']) * Z
    _RAYS[art] = kind, Z, X, Y
    return _RAYS[art]


def lamps(P):
    """The hanging lamps: one in the middle of every bay, (distance, column, row) on the panel."""
    out = []
    for k in range(5):
        z = 1.0 + BAY * (k + .58)
        out.append((z, P['vx'] + (P['cx'] - P['vx']) / z, P['vy'] + (P['spring'] - 9 - P['vy']) / z))
    return out


def inside(T, art):
    """The arcade: arch behind arch, wall, vault and polished floor in the light of the lamps."""
    P = PLAN[art]
    kind, Z, X, Y = rays(art)
    floor_x = X
    # arch within arch, by hand from near to far: the shaded bay, then the lit face of the next arch
    bays = arch(P, XX, YY) & (YY <= P['floor'])
    T.put(bays, 'it_portico', 2.2)          # the near arch's inner side
    for k, (shade, face, wide) in enumerate(((3.6, 6.2, 2.2), (4.0, 6.6, 1.5), (4.4, 7.0, 1.2), (4.8, 7.4, 1.0))):
        z = 1.0 + BAY * (k + 1)
        near_z = z - BAY + RIB
        X, Y = P['vx'] + (XX - P['vx']) * near_z, P['vy'] + (YY - P['vy']) * near_z
        bay = bays & arch(P, X, Y)
        glow = 1.6 * np.exp(-((XX - P['cx'] + 2 * k) ** 2 + (YY - (P['spring'] - 9 + 2 * k)) ** 2) / (15.0 - 3 * k) ** 2)          # its lamp
        T.put(bay, 'it_portico', whole(shade + glow, 2))
        X, Y = P['vx'] + (XX - P['vx']) * z, P['vy'] + (YY - P['vy']) * z
        T.put(bay & arch(P, X, Y, wide * z), 'it_portico', face)
        if k < 3:
            soffit = bay & arch(P, X, Y)
            Xn, Yn = P['vx'] + (XX - P['vx']) * (z + RIB), P['vy'] + (YY - P['vy']) * (z + RIB)
            T.put(soffit, 'it_portico', 5.4)
            T.put(tidy(soffit & ~arch(P, Xn, Yn)) & soffit, 'it_portico', 3.0 + .4 * k)
    T.put(kind == 5, 'it_portico', whole(3.0 + 1.0 * (np.abs(floor_x - P['cx']) < 11) + .5 * (Z > 1.5), 2))          # polished floor, a paler path down the middle
    X, Y = P['vx'] + (XX - P['vx']) * FAR, P['vy'] + (YY - P['vy']) * FAR
    end = bays & arch(P, X, Y) & (kind != 5)
    T.put(end, 'it_rainstreet', 7.0)          # the wet light at the arcade's far end
    T.put(end & (Y > P['floor'] - 14), 'it_rainstreet', 5.0)
    z, x, y = lamps(P)[0]          # the nearest lamp: a globe on a rod from the crown of the vault
    x, y = int(round(x)), int(round(y))
    if art:          # on the face it would hang in front of somebody's mouth
        T.put(box(x, y - 6, x, y), 'it_portico', 1.0)
        T.put(np.hypot(XX - x - .0, YY - y - 1) <= 1.5, 'it_portico', 10)


# the delicatessen's window, by hand on its slanting wall: w lit wall, k frame, K its light, f shelf; h ham, H its fat; C the top of a cheese wheel with a wedge cut out, c its side; s a salami on a string, S its shade, t and T the twine round it; G panel, g its grooves
DELI = ['kk..........',
        'KKkkk.......',
        'wwwKKkkk....',
        'wwfwwwKKkk..',
        'wwfwwwfwwKk.',
        'whhhwwfwwwk.',
        'whhhHssSwwwK',
        'whhhHssSwwwK',
        'whhhHttTwwwK',
        'wwhHwssSwwwK',
        'wwwwwssSwwwK',
        'wwwwwssSwwwK',
        'wwwwwwswwwwK',
        'wwCCCCCwwwwK',
        'wCCCCCCCwwwK',
        'wcCCCCCcwCwK',
        'wcccccccwCcK',
        'wwcccccwCCcK',
        'ffffffffffwK',
        'KKKKKfffffkk',
        'GGGGGKKKKKkk',
        'GgGGGGGGGgk.',
        'GgGGGGGGGg..',
        'GgGGGGGg....',
        'gggg........']


def deli(T, art):
    x, y = (0, 21) if art else (0, 30)
    ink = dict(w=('it_portico', 7.1), k=('it_lemonleaf', 2.4), K=('it_lemonleaf', 5.0), f=('it_honeywood', 3.4), h=('it_flesh', 4.4), H=('it_flesh', 7.0), c=('it_paint_yellow', 4.0), C=('it_paint_yellow', 6.6),
               s=('it_brick', 4.2), S=('it_brick', 3.2), t=('it_flesh', 5.4), T=('it_flesh', 4.4), G=('it_lemonleaf', 2.6), g=('it_lemonleaf', 1.6))
    T.sprite(DELI, x, y + len(DELI) - 1, ink)


def front(T, art):
    """The end wall of the arcade, with the near arch's ring of bricks and the pier at the corner."""
    P = PLAN[art]
    wall = (XX <= P['corner']) & (YY <= P['floor']) & ~arch(P, XX, YY)
    T.put(wall, 'it_rainwall', 3.8)
    ring = wall & arch(P, XX, YY, 3.0)
    T.put(ring, 'it_rainwall', 5.6)
    T.put(ring & ~arch(P, XX, YY, 2.0), 'it_rainwall', 2.6)
    T.put(wall & (XX == P['corner']), 'it_rainwall', 5.0)
    pier = wall & (XX > P['cx'] + P['hw'])
    T.put(pier & (YY >= P['spring'] - 1) & (YY <= P['spring'] + 1), 'it_rainwall', whole(6.4 - 1.7 * (YY - P['spring'] + 1), 2))          # the moulding the arch springs from
    T.put(pier & (YY >= P['floor'] - 5), 'it_drystone', 3.6)          # a stone foot
    T.put(pier & (YY == P['floor'] - 5), 'it_drystone', 5.4)
    # the copper downpipe at the corner, broken off: a bent spout
    x, y = P['corner'], SPOUT[art]
    T.put(box(x - 1, 0, x, y), 'it_greenhole', 2.6)
    T.put(box(x, 0, x, y), 'it_greenhole', 4.2)
    T.put(box(x, y, x + 2, y + 1), 'it_greenhole', 4.4)
    T.put(box(x - 1, y + 1, x + 2, y + 1), 'it_greenhole', 2.4)


def street(T, art):
    """The street beyond the corner: wet sky, the houses across it with arches of their own, and the paving."""
    P = PLAN[art]
    out = (XX > P['corner'])
    T.put(out, 'it_rainstreet', whole(8.2 - .03 * YY, 4))
    z = (P['opp'][0] - P['vx']) / np.maximum(XX - P['vx'], 1)
    Y = P['vy'] + (YY - P['vy']) * z
    house = out & (Y >= P['opp'][1])
    T.put(house, 'it_rainstreet', whole(4.4 + .5 * (z - 1.8), 2))
    T.put(house & (Y < P['opp'][1] + 5), 'it_rainstreet', 2.6)
    u = np.mod(z - 1.2, BAY) / BAY - .5
    base = P['floor'] + 3
    op = house & (Y > P['spring'] - 2 - np.sqrt(np.maximum(121 - (u * 29.8) ** 2, 0))) & (np.abs(u) < .37) & (Y < base)
    T.put(op, 'it_rainstreet', 2.4)
    T.put(out & (Y >= base), 'it_rainstone', 4.0)


def paving(T, art):
    """The side street in front of us: a stone kerb, wet slabs, the arch's light lying in them."""
    P = PLAN[art]
    f = P['floor']
    on = YY > f
    T.put(on, 'it_rainstone', whole(3.4 + 1.0 * (vn(XX / 3.0, YY, 1.5, 5) - .5), 2))
    glow = np.exp(-((XX - P['cx']) / 15.0) ** 2) * (YY > f + 2)          # the arcade's light in the wet stones, in level strokes
    lit = glow * (vn(XX / 3.4, YY * 1.9, 1.0, 9) + .25) > .52
    T.put(on & lit, 'it_wetstone', whole(5.0 + 3.0 * glow * vn(XX / 3.0, YY * 1.7, 1.0, 19), 2))
    T.put((YY == f + 1) & (XX <= P['corner'] + 1), 'it_drystone', 5.0)
    T.put((YY == f + 2) & (XX <= P['corner'] + 1), 'it_drystone', 2.6)


def scenery(T, art):
    street(T, art)
    inside(T, art)
    deli(T, art)
    front(T, art)
    paving(T, art)


# ---- the rain. Lanes of long slanted streaks; each streak falls the same few rows every pose
FALL, LONG, GAP = 6, 10, 32          # rows a pose, length, distance from streak to streak in a lane


def rain(T, art, p):
    """Streaks a step and a half lighter than what is behind them, over the street and never under the arch; on the face none beside the clock."""
    P = PLAN[art]
    lane = np.floor(XX + YY / 4.0)
    here = np.mod(lane, 3) == 0
    s = np.mod(YY - FALL * p - np.floor(_hash(lane, 0, 3) * 16) * 2, GAP)
    on = here & (s < LONG)
    street_ = (XX > P['corner'] + 2) & (YY < P['floor'] + 4) & (art | (XX > 54) | (YY > 27))
    wall_ = (XX <= P['corner'] - 2) & ~arch(P, XX, YY, 3.0) & (YY < P['floor'] - 5) & art & (np.mod(lane, 6) == 0)
    T.lift(on & street_ & (T.isa('it_rainstreet') | T.isa('it_rainstone')), np.where(YY < 28, 1.2, 1.8))
    T.lift(on & wall_, .8)


# where drops strike the paving: column, rows below the arcade's floor, and in which pose of eight
HITS = [(3, 6, 0), (12, 4, 3), (20, 7, 6), (29, 5, 1), (37, 7, 4), (43, 4, 7), (55, 3, 2), (60, 6, 5), (52, 7, 0), (62, 1, 7), (9, 8, 5)]
CROWN = [['.w.', '.w.'], ['w.w.w', '.uuu.'], ['u.....u', '.uuuuu.']]


def bounce(T, art, p):
    """Rain that strikes the street: a drop, a small crown, a ring, and quiet."""
    P = PLAN[art]
    for x, y, at in HITS:
        k = (p - at) % 8
        if k < 3:
            rows = CROWN[k]
            T.sprite(rows, x - len(rows[0]) // 2, P['floor'] + y, dict(w=('it_rainstone', 6.6), u=('it_rainstone', 5.2)))


def stream(T, art, p, top=None):
    """The water out of the broken pipe: it curves out of the mouth, holds together for a few rows and falls apart into long drops, which slide down three rows a pose; above row 28 nothing moves. top: the row where it strikes something."""
    P = PLAN[art]
    x0, y0 = P['corner'] + 2, SPOUT[art]
    foot = P['floor'] + 4 if top is None else top
    for y in range(y0, foot + 1):
        d = y - y0
        x = x0 + (d > 1) + (d > 5)
        k = (y - 3 * p) % 12
        if y < 29 or d < 7:
            T.dot(x, y, 'it_rainstone', 8.4)
            if d < 6:
                T.dot(x + 1, y, 'it_rainstone', 6.8)
        elif k < 8:
            T.dot(x, y, 'it_rainstone', 8.0 if 1 < k < 7 else 6.4)
            if 3 < k < 8:
                T.dot(x + 1, y, 'it_rainstone', 6.4)
    x = x0 + 2
    k = p % 4 // 2
    for dx, dy in (((-3, -2), (4, -1), (-1, -1), (2, -3)), ((-2, -1), (3, -2), (-4, -1), (1, -1)))[k]:
        if art or foot + dy > 27:          # nothing moves beside the clock
            T.dot(x + dx, foot + dy, 'it_rainstone', 7.6)
    if top is None:
        T.put(box(x - 3, foot, x + 3, foot), 'it_rainstone', 6.6)
        T.put(box(x - 5 + k, foot + 1, x + 5 - k, foot + 1), 'it_rainstone', 5.0)
# ---- people. s skin, S its shade, l lit; n nose, m mouth, c a corner, d a shut eye, e eye; h hair, H its light
def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edge(T, on, up, down):
    """Light along the upper edge of a limb and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .7), S=('it_skin', v - .8), n=('it_skin', v + 1.0), m=('it_skin', v - 1.8), c=('it_skin', v - .8), d=('it_skin', v - 1.6), e=('it_hair', 0))


# the careful one, about sixty: short grey hair, a rain hat with a brim
UHEAD = ['...uUUu....',
         '..uuuuUu...',
         '..uuuuuuu..',
         '..bbbbbbb..',
         'vuuuuuuuuUU',
         '..hhSssss..',
         '..hhSsses..',
         '..hhSsssln.',
         '..hSssssl..',
         '...sssssm..',
         '...Sssss...',
         '....SSs....']
UINK = dict(skin(3.4), h=('it_hair', 6.4), u=('it_cloth_teal', 3.4), U=('it_cloth_teal', 5.4), v=('it_cloth_teal', 2.4), b=('it_paint_cream', 6.4))
# the neighbour, about twenty: brown hair in a plait
BHEAD = ['....hhhh...',
         '..hhHHhhh..',
         '.hhHhhhhhh.',
         '.hHhhhhsss.',
         '.hhhhSssss.',
         '.hhhSsssel.',
         '.hhhSsssssn',
         '..hhSsssss.',
         '..hhssssm..',
         '..hh.ssss..',
         '..rr.SSs...']
BINK = dict(skin(6.4), h=('it_hair', 2.4), H=('it_hair', 3.4), r=('it_neonrose', 6.0))
# the cyclist, about thirty: a helmet, a short dark beardless face, hair wet at the neck
CHEAD = ['....gggg..',
         '..ggooggo.',
         '.ggogggogg',
         '.goggoggog',
         '.OOOOOOOOO',
         '.sssShhh..',
         '.esssShhh.',
         'nllssShhh.',
         '.lsssShh..',
         '.msssSh...',
         '..sssS....',
         '...sSS....']
CINK = dict(skin(4.6), h=('it_hair', 1.0), g=('it_neonrose', 4.8), o=('it_neonrose', 3.6), O=('it_neonrose', 2.6))


def head(T, rows, ink, x, y, eye='on', mood='flat'):
    """A head in profile. Eye: on, up, down, shut; mood: flat, glad, grave."""
    r = [list(q) for q in rows]
    k = next(j for j, q in enumerate(r) if 'e' in q)
    i = r[k].index('e')
    back = -1 if r[k + 1][-1] == 'n' or 'n' in r[k + 1][6:] else 1
    if eye == 'up':
        r[k][i], r[k - 1][i] = 's', 'e'
    elif eye == 'down':
        r[k][i], r[k + 1][i] = 'c', 'e'
    elif eye == 'shut':
        r[k][i] = r[k][i + back] = 'd'
    q = next(j for j, w in enumerate(r) if 'm' in w)
    j = r[q].index('m')
    if mood == 'glad':
        r[q][j + back], r[q - 1][j + back] = 'm', 'c'
    elif mood == 'grave':
        r[q][j] = 'c'
    T.sprite([''.join(w) for w in r], x, y + len(r) - 1, ink)


def limb(T, a, b, c, cloth, v, hand, wide=1.6, cuff=None):
    """A sleeve from shoulder a over elbow b to wrist c, a cuff, and a hand."""
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, cloth, v)
    edge(T, on, .8, -1.4)
    d = np.array(c, float) - np.array(b, float)
    d = d / max(1e-6, np.hypot(*d))
    q = np.array(c, float) + d * 1.3
    if cuff:
        T.put(thick(np.array(c) - d * .1, np.array(c) + d * .1, 1.1, 1.1), *cuff)
    m = q + d * 1.0
    on = thick(q, m, 1.05, 1.0)
    T.put(on, 'it_skin', hand)
    T.lift(on & ~shifted(on, 0, 1), .7)
    return m


# ---- the umbrella: teal and cream panels
def canopy(T, cx, top, half, high, sag=1.0):
    """The open umbrella from the side: a dome of five panels with a scalloped edge, its dark under side, a tip."""
    foot = top + high
    r = half * np.sqrt(np.clip(1 - ((foot - YY) / (high + .5)) ** 2, 0, 1))
    u = (XX - cx) / np.maximum(r, .5)
    a = np.abs(u)
    dome = (YY >= top) & (YY <= foot) & (a <= 1)
    edge_ = foot - sag * (np.abs(a - .5) < .13) - sag * (a < .12)
    dome &= YY <= edge_
    T.put((np.abs(XX - cx) <= half - 1.5) & (YY >= foot - 1) & (YY <= foot + 0) & ~dome, 'it_cloth_teal', 1.4)
    cream = (a < .27) | (a >= .72)
    T.put(dome & ~cream, 'it_cloth_teal', whole(4.6 - 1.5 * (u < -.3) + 1.0 * (YY < top + 2), 2))
    T.put(dome & cream, 'it_paint_cream', whole(6.6 - 2.2 * (u < 0), 2))
    if top > 28 or top < 25:
        T.dot(cx, top - 1, 'it_honeywood', 4.0)


U_COAT, U_V = 'it_crocus', 3.4


def careful(T, art, x, f, how, eye, mood, brolly, step=0):
    """The careful one, facing right. x the hat's left column, f the soles' row. how: feel, hold, shut, lift; brolly: open, half, shut."""
    short = 0 if art else 5
    b = f - 31 + short          # the hat's top row
    hem = f - 6
    # far leg, near leg, boots
    for dx, v, s in ((6 + step, 2.4, 1), (3 - step, 3.6, 0)):
        T.put(box(x + dx, hem, x + dx + 1, f - 3), 'it_denim', v)
        T.put(box(x + dx, f - 3, x + dx + 1, f), 'it_cloth_teal', 3.0 + 1.0 * (s == 0))
        T.put(box(x + dx, f, x + dx + 2, f), 'it_cloth_teal', 2.4 + 1.4 * (s == 0))
    if brolly in ('open', 'half'):
        cx = x + 4
        if brolly == 'open':
            canopy(T, cx, b - (6 if art else 4), 10.6, 7 if art else 6)
        else:
            canopy(T, cx, b - (9 if art else 4), 6.2, 10 if art else 7)
    body = poly([(x + 1, hem + 1), (x + 1.6, b + 14), (x + 3.4, b + 12), (x + 7.4, b + 12), (x + 9.4, b + 14), (x + 10, hem + 1)])
    T.put(body, U_COAT, U_V)
    T.lift(body & ~shifted(body, 1, 0), -1.4)
    T.put(body & ~shifted(body, -1, 0), U_COAT, U_V + 1.2)
    T.lift(box(x, hem, x + 10, hem) & body, -1.4)
    T.put(box(x + 4, b + 11, x + 7, b + 12), 'it_paint_cream', 5.4)          # a scarf
    head(T, UHEAD, UINK, x, b, eye, mood)
    sh = (x + 4.6, b + 15)
    cuff = ('it_paint_cream', 6.0)
    if brolly in ('open', 'half'):          # the shaft leans on the shoulder, the fist round its handle
        for t in np.linspace(0, 1, 6):
            T.dot(x + 8.4 - 1.6 * t, b + 16 - 4.0 * t, 'it_honeywood', 2.6)
        if how == 'feel':
            limb(T, (x + 7, b + 15), (x + 10.4, b + 17.4), (x + 12.6, b + 15.6), U_COAT, U_V + .6, 5.4, 1.4, cuff)
        T.put(box(x + 8, b + 18, x + 8, b + 20), 'it_honeywood', 2.6)
        limb(T, sh, (x + 3.8, b + 18.4), (x + 6, b + 17.6), U_COAT, U_V + .6, 4.0, 1.5, cuff)
    else:          # furled, the tip on the ground
        px = x + 11
        T.put(box(px, b + 18, px, f - 1), 'it_cloth_teal', 5.0)
        T.put(box(px + 1, b + 19, px + 1, f - 4), 'it_paint_cream', 6.6)
        T.put(box(px, b + 15, px, b + 17), 'it_honeywood', 4.4)
        limb(T, sh, (x + 5.4, b + 19), (x + 8.4, b + 17.6), U_COAT, U_V + .6, 4.0, 1.5, cuff)
    return b


def neighbour(T, art, x, f, how, eye, mood):
    """The one who looks on, facing right, in a cream jacket."""
    short = 0 if art else 1
    b = f - 28 + short
    hem = f - 9 + short // 2
    for dx, v in ((6, 2.8), (3, 4.2)):
        T.put(box(x + dx, hem, x + dx + 1, f - 1), 'it_denim', v)
        T.put(box(x + dx, f, x + dx + 2, f), 'it_cloth_plum', 5.0 - 1.4 * (dx == 6))
    coat, v = 'it_paint_cream', 4.6
    body = poly([(x + 1.6, hem + 1), (x + 1.4, b + 13), (x + 3.4, b + 10.6), (x + 7.4, b + 10.6), (x + 9.4, b + 13), (x + 9.6, hem + 1)])
    T.put(body, coat, v)
    T.lift(body & ~shifted(body, 1, 0), -1.6)
    T.put(body & ~shifted(body, -1, 0), coat, v + 1.2)
    for r in range(b + 13, hem, 3):
        T.lift(box(x + 2, r, x + 9, r) & body, -.8)
    head(T, BHEAD, BINK, x, b, eye, mood)
    T.put(box(x + 2, b + 11, x + 3, b + 13), 'it_hair', 2.4)          # the plait's end
    sh = (x + 5, b + 14)
    if how == 'laugh':
        limb(T, sh, (x + 8, b + 16), (x + 9.4, b + 12.6), coat, v + .6, 6.8, 1.4)
    else:
        limb(T, sh, (x + 4.6, b + 18), (x + 6.6, b + 20), coat, v + .6, 6.4, 1.5)


# ---- the bicycle and its rider, riding left. Columns count from the front wheel's left edge
RING = ['...#####...', '.##.....##.', '.#.......#.', '#.........#', '#.........#', '#.........#', '#.........#', '#.........#', '.#.......#.', '.##.....##.', '...#####...']
# a round country loaf standing in the basket: g crust, G its light, k its dark foot, w a cut
LOAF = ['...GGGGG...', '.GGwGGGwGG.', 'GGwGGGwGGGg', 'gwggggwgggk', 'gggggggggkk']


def line(T, a, b, name, v, r=.6):
    T.put(thick(a, b, r, r), name, v)


def cyclist(T, x, f, p):
    """A rider in an azure cape, the loaf in the basket before them. x: the front wheel's left column, f: the wheels' foot."""
    paint = ('it_paint_yellow', 3.2)
    for c in (5, 23):
        T.sprite(RING, x + c - 5, f, {'#': ('it_steel', 1.0)})
        T.dot(x + c, f - 5, 'it_steel', 5)
    m = lambda q: (x + 28 - q[0], f - q[1])
    for a, b in (((5, 5), (13, 5)), ((13, 5), (19, 11)), ((13, 5), (10, 12)), ((18.6, 13), (23, 5)), ((5, 5), (10, 11))):
        line(T, m(a), m(b), *paint)
    # legs: the feet go round
    a = -p * np.pi / 2
    hip = (x + 17, f - 15)
    for far in (True, False):
        t = a + np.pi * far
        fx, fy = x + 15 + 2.6 * np.cos(t), f - 5 + 2.6 * np.sin(t)
        knee = (x + 11.4 + .8 * np.cos(t), f - 10.4 + 1.2 * np.sin(t))
        T.put(thick(hip, knee, 1.8, 1.5) | thick(knee, (fx, fy - 1), 1.5, 1.1), 'it_denim', 2.4 if far else 4.0)
        T.put(box(round(fx) - 2, round(fy), round(fx) + 1, round(fy)), 'it_cloth_plum', 2.4 if far else 4.0)
    # the cape: from the neck over the back, the arms and the handlebar
    b = f - 30          # bent over the bars, out of the rain
    cape = poly([(x + 12, f - 19), (x + 17, f - 20), (x + 21.6, f - 17), (x + 24, f - 9.6), (x + 19, f - 8.4), (x + 13, f - 10.4), (x + 8.4, f - 12.6), (x + 7.4, f - 15.4)])
    T.put(cape, 'it_paint_blue', 4.2)
    T.put(cape & ~shifted(cape, 0, 1), 'it_paint_blue', 5.6)
    T.put(cape & ~shifted(cape, 0, -1), 'it_paint_blue', 3.0)
    line(T, (x + 16, f - 17), (x + 14.6, f - 11.6), 'it_paint_blue', 3.4, .5)
    line(T, (x + 19.4, f - 17), (x + 20.4, f - 10.4), 'it_paint_blue', 3.4, .5)
    near = np.hypot((XX - x - 14) / 6.6, (YY - b - 5) / 7.6) <= 1          # shade round the head on whoever stands behind it, so that two heads stay two
    T.lift(near & T.isa('it_skin', 'it_hair'), -1.4)
    head(T, CHEAD, CINK, x + 10, b, 'on', 'glad')
    # basket and loaf
    T.sprite(LOAF, x - 3, f - 17, dict(g=('it_ginger', 3.8), G=('it_ginger', 5.2), k=('it_ginger', 2.4), w=('it_paint_cream', 4.6)))
    T.put(box(x - 2, f - 16, x + 6, f - 12), 'it_griddle', 5.0)
    T.put(box(x - 2, f - 16, x + 6, f - 16), 'it_honeywood', 3.0)
    for k in range(1, 9, 2):
        T.put(box(x - 2 + k, f - 15, x - 2 + k, f - 12), 'it_honeywood', 2.6)
    T.put(box(x + 7, f - 15, x + 8, f - 14), 'it_skin', 5.0)          # a hand on the bar


# ---- small people. A customer who comes out of the shop, looks at the rain and goes back in, 13 px tall, half way down the arcade
SMALL = ['.hh.', '.hs.', '.ss.', 'cccc', 'cccc', 'cccc', 'cccc', '.tt.', '.tt.']
PACES = [['.tt.', '.tt.', '.kk.'], ['.tt.', 't..t', 'k..k']]


def customer(T, art, p):
    P = PLAN[art]
    q = (p - 14) % BEATS          # comes out while the rider passes, is gone before the next time
    go = min(q, 10) if q < 22 else 32 - q
    z = 2.2
    x = int(round(P['vx'] + (-33 + 1.7 * go) / z))
    foot = int(round(P['vy'] + (P['floor'] - P['vy']) / z))
    walking = 0 < go < 10
    if q in (0,):
        return
    kind, Z, _, _ = rays(art)
    was = T.copy()
    T.sprite(SMALL + PACES[p % 2 if walking else 0], x, foot, dict(h=('it_hair', 3.4), s=('it_skin', 6.0), c=('it_cloth_green', 4.0), t=('it_wool', 3.0), k=('it_hair', 1.4)), flip=q >= 17)
    back = (Z < z) & (kind != 5)          # behind an arch, never in the floor
    T.step[back], T.name[back] = was.step[back], was.name[back]
    T.name[back] = was.name[back]


FARMEN = {5: ['r', 'b', 'b'], 7: ['.r.', '.s.', 'bbb', 'bbb', '.y.'], 9: ['.rr.', '.ss.', 'bbbb', 'bbbb', 'bLLb', '.kk.', '.kk.']}


def far_rider(T, art, p):
    """The same cyclist coming back round the block, small, down the street towards us."""
    P = PLAN[art]
    q = (p - 23) % BEATS
    if not 4 <= q <= 11:          # before that somebody stands in the way
        return
    z = 2.8 - 1.2 * q / 11.0
    foot = P['vy'] + (P['floor'] + 3 - P['vy']) / z
    x = int(round(P['vx'] + 53 / z))
    k = 5 if q < 6 else 7 if q < 9 else 9
    T.sprite(FARMEN[k], x, int(round(foot)), dict(r=('it_neonrose', 5.0), s=('it_skin', 6.4), b=('it_paint_blue', 5.4), y=('it_paint_yellow', 5), L=('it_ginger', 5.0), k=('it_steel', 1.6)))
def brim(T, x, b, p, full):
    """The hat's brim, full to the edge: water stands in it and falls from both its ends."""
    left, right = x, x + 10
    n = 12 if full else max(0, 6 - (p - 21) // 2)          # drops grow fewer
    if full:
        T.put(box(left, b + 4, right, b + 4), 'it_rainstone', 8.6)
        T.put(box(left + 2, b + 3, right - 2, b + 3), 'it_rainstone', 7.4)
    for side, c in ((0, left - 1), (1, right + 1)):
        for r in range(b + 5, b + 29):
            if (r - 3 * p - 5 * side) % (12 if full else 24) < (4 if full else 2) and n > 0:
                T.dot(c, r, 'it_rainstone', 8.0)


# ---- the tale by pose
# the careful one: column of the hat, soles below the arcade's floor, hands, eye, mood, umbrella
U_AT = {0: (27, 0, 'feel', 'up', 'flat', 'open'), 4: (27, 0, 'hold', 'on', 'flat', 'open'), 5: (27, 0, 'hold', 'on', 'flat', 'half'), 6: (27, 0, 'shut', 'on', 'glad', 'shut'), 7: (28, 0, 'shut', 'on', 'glad', 'shut'), 8: (29, 0, 'shut', 'on', 'glad', 'shut'),
        9: (30, 0, 'shut', 'on', 'glad', 'shut'), 10: (33, 1, 'shut', 'on', 'glad', 'shut'), 11: (37, 2, 'shut', 'on', 'glad', 'shut'), 12: (41, 2, 'shut', 'on', 'glad', 'shut'), 13: (44, 2, 'shut', 'shut', 'grave', 'shut'),
        18: (44, 2, 'shut', 'up', 'grave', 'shut'), 23: (44, 2, 'hold', 'up', 'grave', 'half'), 24: (44, 2, 'hold', 'on', 'grave', 'open'), 25: (42, 2, 'hold', 'on', 'flat', 'open'), 26: (39, 1, 'hold', 'on', 'flat', 'open'),
        27: (36, 1, 'hold', 'on', 'flat', 'open'), 28: (33, 1, 'hold', 'on', 'flat', 'open'), 29: (31, 0, 'hold', 'on', 'flat', 'open'), 30: (29, 0, 'hold', 'on', 'flat', 'open'), 31: (27, 0, 'hold', 'on', 'flat', 'open')}
B_AT = {0: ('rest', 'up', 'glad'), 5: ('rest', 'on', 'flat'), 15: ('laugh', 'on', 'glad'), 24: ('rest', 'on', 'glad'), 30: ('rest', 'up', 'glad')}
RIDE = {3: 70, 4: 64, 5: 59, 6: 54, 7: 49, 8: 45, 9: 41, 10: 37, 11: 33, 12: 29, 13: 25, 14: 21, 15: 17, 16: 13, 17: 9, 18: 5, 19: 2, 20: -2, 21: -7, 22: -13, 23: -20, 24: -26}          # the front wheel's left column by pose: slower past the people


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    scenery(T, art)
    far_rider(T, art, p)
    rain(T, art, p)
    customer(T, art, p)
    bounce(T, art, p)
    how, eye, mood = at_pose(B_AT, p)
    neighbour(T, art, 10, P['floor'] - 1, how, eye, mood)
    x, down, how, eye, mood, brolly = at_pose(U_AT, p)
    wet = x > 42
    if not wet:
        stream(T, art, p)
    b = careful(T, art, x, P['floor'] + 1 + (not art) + down, how, eye, mood, brolly)
    if wet:
        stream(T, art, p, b + (0 if brolly == 'shut' else -7 if art else -5))
    if 14 <= p < 31:
        brim(T, x, b, p, wet and brolly == 'shut')
    if p in RIDE and RIDE[p] < N + 3:
        cyclist(T, RIDE[p], 62 + (not art), p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the arcade in the rain')


if __name__ == '__main__':
    skies = {'plaster': [(0, pk.shade('it_rainwall', 3.8)), (25, pk.shade('it_rainwall', 3.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
