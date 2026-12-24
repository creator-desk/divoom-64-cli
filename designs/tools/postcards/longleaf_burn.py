"""longleaf-burn: a crew walks a thin line of flame through the grass under longleaf pines at dusk; one tongue creeps toward a woodpecker's tree, two pats put it out, and two taps answer from the trunk. Mississippi, for 20 February 2029, on a 64x64 LED panel.

The picture. A big near pine with plates of bark on the left, raked sand round its foot, a woodpecker's roost and a woodpecker on its edge. Other pines stand far apart and go out of the top. Blue-grey smoke rises in thin threads from the line and from two smouldering places, leans to the right and hangs torn between the trunks, under a slate blue sky with a last pale gold edge. A broken line of low flame bends away to the right: straw-coloured wiregrass before it, black ground behind. The lead, in a cream helmet, carries a drip torch; the mate, in a yellow one, a flapper, over the shoulder when it is not in use; far off on the same line walks a third with a torch.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The lead lets a few burning drops fall in two gaps of the line, and small flames come up there. Meanwhile a tongue creeps toward the woodpecker's tree. The mate turns, pats twice, and it is out, with a puff of smoke. The woodpecker looks round, then taps twice on its bark, and a scale of it falls. The mate looks up.

How the loop closes. The view stands still and the line does not advance, so no burnt ground turns back into grass. The two places the drops light flare, settle and sink to a glow; the tongue starts from the scorched edge and is patted out there. The lead walks back to look, the mate turns round, and the drops fall in the same places again.

The face. The same crew, line and ground; the sky between the near pine and the far one is empty and carries the clock with the light text pair, and nothing changes above row 28. The art version has three more trunks, and the woodpecker sits higher.

Facts, each from a page that was read. Mississippi's wildlife department: dormant-season burns run from mid-November to early March. The Wildland Fire Lessons Learned Center: a crew lit a prescribed burn with a drip torch in the National Forests of Mississippi on 28 January 2023. Mississippi State University Extension: drip torches, fire rakes and flappers are among the tools of a burn. UF/IFAS: a hard hat, leather gloves, and flame-resistant clothes that are usually yellow. Frontiers in Forests and Global Change, on longleaf stands in southern Alabama burned from November to March among other seasons: flame lengths averaged under 1 m. Duke Forest: longleaf pines are 98 to 115 feet high at maturity, trunks up to 30 to 40 inches across. A maker's page for a drip torch: 25.5 inches high in use, 14 inches closed. The CDC's health statistics: women 63.5 inches tall on average, men 68.9. Wikipedia on the red-cockaded woodpecker: it digs its roost only in living pines, prefers longleaf, and keeps resin flowing round the hole.

The hour. The Mississippi Forestry Commission's smoke guidelines of 2022 ask for a burn to be complete at least three hours before sunset where a smoke-sensitive place is near, and to be very cautious of burning at night; night burning needs a permit for the night's air. Most burns are therefore over by dusk. This one is a small one that is not.

Sizes. The lead is 20 px tall in her helmet and the mate 19, about 11 px to the metre. The flapper's pole is 26 px long in use, 2.3 m, and is drawn shorter where it is carried over the shoulder; no source was read for its length. Flames are 2 to 4 px, 0.2 to 0.4 m. The drip torch is 6 px high, 0.55 m, where the real one is 0.65. The trunks at the crew's distance are 1 to 5 px across, the nearest of them 0.5 m. A pine of 30 m would be 330 px high: only its lowest 5 m are in the picture.

Where it departs from them. The near pine is closer and drawn at about 15 px to the metre. The woodpecker is 8 px high with its tail, drawn enlarged, or it would be a few dots. Its roost is placed low on the trunk so that it is in the picture. Heads are larger than life. The third walker is 9 px, for the distance. The trunks carry no scorch marks.

Set here for the series: the ramp ms_pinedusk; `haze` and `threads` (smoke laid over the colours in even strengths with `blend`), `front`, `tongue`, `spot`, `torch`, `trunk`, `big_pine`, and helmeted heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'longleaf-burn'
FRAMES, SPEED = 48, 200
META = {"title": "Good Fire", "category": "nature",
        "description": "Dusk in the Mississippi pine woods, and a crew walks a thin line of flame through the grass to keep the old longleaf pines healthy. One small tongue creeps toward a woodpecker's tree: pat, pat, and it is out. From up on the trunk comes the answer: tap, tap. "
                       "#longleafpine #mississippi #pixelart"}
# the series' light text pair, for night, dusk, dark pines and dim rooms
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ms_shedwall': pk.make_ramp(['#0C1626', '#18303E', '#335052', '#747660', '#C6AA70', '#FBE8B8']),
    'ms_wiregrass': pk.make_ramp(['#1E1A34', '#44383E', '#74624A', '#AE9254', '#E4C678', '#FFF0B8']),
    'ms_bluesmoke': pk.make_ramp(['#222C4C', '#42527A', '#6C80A2', '#9CAEC0', '#CED6D4', '#F6F2E2']),
    'ms_pinedusk': pk.make_ramp(['#101A38', '#1E3658', '#3C5E80', '#7C9AA4', '#D2C49C', '#FFE9B8']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'ms_blackash': pk.make_ramp(['#0E0E1A', '#20202E', '#383844', '#585860', '#868486', '#C4BCB0']),
    'ms_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'ms_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'ms_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ms_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
    'ms_loess': pk.make_ramp(['#382A48', '#6C5054', '#A47E56', '#D0A866', '#ECD098', '#FCF0D0']),
})
# drawn in quarter steps
FINE = ('ms_pinedusk',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# sky: (row, step) stops; near: the big trunk on the left (left and right edge at row 0, and how far the foot spreads); bird: column of the bird's back and row of its cap; hole: its roost;
# trunks: the pines further off as (middle at the foot, width, foot's row, lean, tone)
PLAN = {
    True: dict(sky=[(0, 1.0), (10, 1.8), (20, 3.2), (29, 5.2), (37, 7.4), (42, 8.0)], near=(-1, 11.0), bird=(11, 20), hole=(6, 12),
               trunks=[(19, 2, 46, 1.0, 2.4), (33, 2, 44, -.6, 3.2), (51.5, 1, 43, 0, 3.6), (61.5, 5, 50, 1, 2.2)]),
    False: dict(sky=[(0, 1.0), (12, 1.6), (25, 2.6), (31, 4.6), (37, 7.0), (42, 8.0)], near=(-3, 7.6), bird=(8, 29), hole=(3, 20),
                trunks=[(61.5, 5, 50, 1, 2.2)]),
}
FAR = 42                                                                      # row where the far trees meet the ground


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def disc(x, y, a, b):
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


# ---- the wood

def front(x):
    """The row of the line of flame at column x: it leaves the raked ring round the big pine and bends away to the right."""
    return 59.0 - 6.4 * np.clip((np.asarray(x, float) - 14) / 50, 0, 1) ** 1.35 + .6 * np.sin(np.asarray(x, float) * .33)


TALL = ['...ooo...',
        '..ooooo..',
        '.oo.ooo..',
        '....too..',
        'oooot....',
        '.ooot.oo.',
        '....tooo.',
        '....t....',
        '....t....',
        '....t....',
        '....t....',
        '....t....']
SLIM = ['..oo..',
        '.oooo.',
        'oot...',
        '..tooo',
        '.ot.o.',
        '..t...',
        '..t...',
        '..t...']
FAR_PINES = {True: [(11, SLIM), (48, TALL)], False: [(17, SLIM), (48, TALL)]}


def dusk(T, art):
    P = PLAN[art]
    T.put(YY < FAR, 'ms_pinedusk', sky_steps(P['sky'], YY))
    # the far wood: a low uneven edge, and pines whose whole height is in the picture
    edge = FAR - 2.6 - 2.6 * vn(XX, 0, 4, 3) - 1.8 * _hash(XX, 0, 8)
    wood = (YY >= edge) & (YY < FAR + 3)
    T.put(wood, 'ms_bluesmoke', 2.0)
    T.put(wood & (YY > edge + 1) & (_hash(XX, 0, 14) > .66), 'ms_bluesmoke', 1.0)     # their trunks
    for x, rows in FAR_PINES[art]:
        T.sprite(rows, x, FAR, dict(o=('ms_bluesmoke', 3.2), t=('ms_bluesmoke', 2.8)))


GRASS = [['a..b...',
          '.a.b.a.',
          '.ba.b.a',
          '..aba..',
          '..cbac.'],
         ['...a..b',
          'b..a.b.',
          '.b.aba.',
          '..bab.a',
          '.ccba..'],
         ['.a...a.',
          'b.a.b..',
          '.baab.b',
          '..abb..',
          '.cbac..']]


def ground(T, art):
    line = front(XX)
    burnt = (YY >= FAR + 2.6 * vn(XX, 0, 5, 17) - .8) & (YY < line)
    near = np.clip((line - YY) / 11, 0, 1)                                    # black by the line, greyer with distance
    T.put(burnt, 'ms_blackash', whole(1.4 + 1.7 * near + .7 * (vn(XX / 3, YY, 1.4, 5) - .5), 2))
    for i in range(30):                                                       # stubs of burnt tufts, smaller with distance
        x, y = int(_hash(i, 1, 31) * 52) + 12, int(FAR + 3 + _hash(i, 2, 31) * 12)
        if y < front(x) - 1:
            T.dot(x, y, 'ms_blackash', .6)
            if y > FAR + 6:
                T.dot(x + 1, y, 'ms_blackash', .6)
                T.dot(x, y - 1, 'ms_blackash', .8)
    k = _hash(XX, YY, 21)
    T.put(burnt & (YY > line - 3) & (k > .93), 'ms_ember', 3.4)               # a few embers, which stay
    straw = YY >= line
    lit = 1.8 * np.clip(1 - (YY - line) / 4, 0, 1)
    T.put(straw, 'ms_wiregrass', whole(4.0 + .8 * (vn(XX / 2, YY / 2, 1.5, 9) - .5) + lit, 2))
    # wiregrass: tufts of thin blades that arch over to both sides
    for i, x in enumerate(range(13, 66, 6)):
        T.sprite(GRASS[(i + 1) % 3], x + int(3 * _hash(i, 7, 2)) - 1, int(front(x)) + 9 + int(2 * _hash(i, 8, 2)), dict(a=('ms_wiregrass', 5.4), b=('ms_wiregrass', 4.8), c=('ms_wiregrass', 3.4)))
        T.sprite(GRASS[i % 3], x + int(3 * _hash(i, 3, 2)) - 4, int(front(x)) + 5 + int(3 * _hash(i, 5, 2)), dict(a=('ms_wiregrass', 7.0), b=('ms_wiregrass', 6.0), c=('ms_wiregrass', 2.6)))


def trunk(T, x, w, foot, lean, tone):
    """A pine further off: straight, its foot a little wider, out of the top of the picture."""
    mid = x + lean * (foot - YY) / foot
    a, b = np.round(mid - w / 2), np.round(mid - w / 2) + w
    on = (XX >= a) & (XX < b) & (YY <= foot)
    T.put(on, 'ms_bark', tone)
    if w > 2:
        T.put(on & ((XX == a) | (_hash(XX, YY // 3, 7) > .8)), 'ms_bark', tone - .9)
        T.put(on & (XX == b - 1), 'ms_bark', tone + 1.0)
        T.put(box(a[foot, 0] - 1, foot, b[foot, 0], foot), 'ms_bark', tone - .4)


def big_pine(T, art):
    """The near pine with its plates of bark, a ring of raked sand round its foot, and high on it the roost of a woodpecker."""
    x0, x1 = PLAN[art]['near']
    foot = 60
    T.put(disc((x0 + x1) / 2, foot + 1, 12.5, 3.4) & (YY > 56), 'ms_loess', whole(5.0 + 1.0 * (vn(XX, YY * 2, 2, 4) - .5), 2))
    grow = 2.2 * np.clip((YY - 50) / 11, 0, 1) ** 2
    on = (XX >= x0 - grow) & (XX + .5 < x1 + grow) & (YY <= foot)
    u = np.clip((XX - x0) / (x1 - x0), 0, 1)
    T.put(on, 'ms_bark', whole(3.0 + 2.2 * u + .7 * (_hash((XX + (YY // 5) * 2) // 4, YY // 5, 3) - .5), 2))
    seam = ((XX + (YY // 5) * 2) % 4 == 0) & (_hash(XX, YY, 12) > .12) | (YY % 5 == 0) & (_hash(XX, YY, 2) > .35)
    T.put(on & seam, 'ms_bark', whole(1.4 + 1.2 * u, 2))
    hx, hy = PLAN[art]['hole']
    T.put(box(hx, hy, hx + 1, hy + 1), 'ms_hair', .2)
    for dx, a, b in ((-1, 1, 2), (0, 2, 3), (0, 5, 6), (1, 2, 4)):
        T.put(box(hx + dx, hy + a, hx + dx, hy + b), 'ms_haywood', 6.0 + .4 * dx)              # pale resin that has run down


# ---- smoke, laid over the colours in a few even strengths.
# The haze between the trunks: short torn wisps that climb to the right, each with its own row (middle column, row, half width, half height, strength, seed)
HAZE = {'back': [(17, 40.2, 6, 1.5, .6, 1), (34, 41.4, 6, 1.3, .5, 2), (51, 39.0, 6, 1.5, .55, 3)],
        'front': [(22, 43.6, 5, 1.2, .6, 5), (14, 45.8, 4, .9, .45, 4), (40, 44.4, 5, 1.1, .6, 6), (50, 42.4, 5, 1.2, .55, 7), (62, 39.6, 4, 1.2, .5, 8)]}
# the threads that feed it, from the line of flame and from two smouldering places: (column and row of the foot, height, lean to the right at the top, strength, seed)
THREADS = [(14, 51, 10, 6, .8, 1), (33, 56, 13, 6, .9, 2.6), (52, 54, 14, 3, .8, 4), (50, 43, 6, 4, .6, 5)]


def blend(im, a):
    """Lay smoke of strength a (0 to 1 at each pixel) over the picture."""
    a = np.round(np.clip(a, 0, 1) / .12) * .12
    im[:] = im * (1 - a[..., None]) + colours('ms_bluesmoke', np.array(6.2)) * a[..., None]


def haze(im, where, p):
    t = 2 * np.pi * p / BEATS
    for x, y, w, h, much, seed in HAZE[where]:
        dx = 1.2 * np.sin(t + seed)
        u = (XX + .5 - x - dx) / w
        v = YY + .5 - (y - 1.4 * u)                                               # climbs to the right
        up = h * (.5 + 1.2 * vn(XX - np.round(dx), 0, 2, seed))                    # a torn upper edge
        blend(im, much * np.clip(1.5 * (1 - u ** 2), 0, 1) * np.where(v < 0, np.clip(1.5 * (1 + v / up), 0, 1), np.clip(1.4 * (1 - v / h), 0, 1)))


def threads(im, p):
    t = 2 * np.pi * p / BEATS
    for x, y, tall, lean, much, seed in THREADS:
        q = np.clip((y - YY) / tall, 0, 1)                                         # 0 at the foot, 1 where it is lost in the haze
        mid = np.floor(x + lean * q ** 1.4 + (.2 + 1.1 * q) * np.sin(6.3 * q - t + seed)) + .5
        wide = .85 + 1.3 * q
        a = much * (1 - .6 * q) * np.exp(-((XX + .5 - mid) / wide) ** 2) * (.75 + .25 * np.sin(9 * q - 2 * t + seed))
        blend(im, np.where((YY <= np.minimum(y, front(XX) - 1)) & (YY > y - tall), a, 0))


# ---- the fire: pointed tongues of unequal height, as (column, height, swing, turns a loop, phase, row off the line)
TONGUES = [(19, 2.2, .6, 1, .1, 0), (21, 3.4, .8, 2, .5, 0), (23, 1.8, .5, 1, .8, 0), (29, 1.6, .5, 2, .2, 0), (31, 3.0, .8, 1, .6, 0), (33, 2.0, .5, 2, .9, 0), (39, 2.2, .6, 2, .15, 0), (53, 1.6, .5, 1, .35, 0), (55, 2.8, .7, 2, .75, 0), (57, 2.0, .5, 1, .05, 0), (61, 1.6, .5, 1, .55, 0), (63, 2.4, .6, 2, .3, 0)]
SPOTS = {45: 1, 50: 5}                                                        # the two places where her drops fall, and the pose of the first drop


def tongue(T, x, foot, h):
    """One flame: broad and yellow at its foot, orange, a dark orange tip."""
    n = int(round(h))
    for j in range(n):
        c = 7.6 - 3.0 * j / max(n - 1, 1) if n > 1 else 6.0
        T.dot(x, foot - j, 'ms_ember', whole(c, 2))
        if j < n / 2 - .4:
            T.dot(x + 1, foot - j, 'ms_ember', whole(c - 1.0, 2))
    if n:
        T.dot(x - 1, foot, 'ms_ember', 4.6)


def spot(p, born):
    """How high a place burns that her drops have lit: it flares, settles and is down to a glow before the loop is round."""
    q = (p - born - 2) % BEATS
    return float(np.interp(q, [0, 1, 3, 6, 12, 18, 22, 32], [1, 2, 3.4, 3.8, 2.8, 2.0, 1, 1]))


def fire(T, art, p):
    t = 2 * np.pi * p / BEATS
    for x in range(17, N):                                                    # the glowing edge under the flames, broken
        if _hash(x // 2, 1, 5) > .6:
            T.dot(x, int(front(x)), 'ms_ember', 3.6)
    for x, h, s, k, f, off in TONGUES:
        tongue(T, x, int(front(x)) + off, h + s * np.sin(k * t + 2 * np.pi * f))
    for x, born in SPOTS.items():
        tongue(T, x, int(front(x)), spot(p, born))
        tongue(T, x + 2, int(front(x + 2)), spot(p, born + 1) - 1)
    for x, y in ((14, 51), (50, 43)):                                         # two smouldering places
        T.dot(x, y, 'ms_ember', 3.4)
    for x, y in ((59, 49), (62, 50)):              # the same line far off, where the third one walks
        T.dot(x, y, 'ms_ember', 5.6)


# ---- the crew. Letters: c helmet, C light on it, h hair, s skin, n nose, m mouth, e eye
def ink(skin, hair, helmet):
    return dict(h=('ms_hair', hair), s=('ms_skin', skin), n=('ms_skin', skin + .7), m=('ms_skin', skin - .7), e=('ms_hair', 1.4), c=helmet, C=(helmet[0], helmet[1] + 1.4))


HEADS = {'tied': ['..CCc..',
                  '.Ccccc.',
                  '.cccccc',
                  '.hhses.',
                  'hhssssn',
                  'h.ssmm.',
                  '..ssss.'],
         'short': ['..CCc..',
                   '.Ccccc.',
                   '.cccccc',
                   '.hhses.',
                   '.hssssn',
                   '..ssmm.'],
         'up': ['.CCc...',
                'Ccccc..',
                'cccces.',
                '.hhsssn',
                '.hssmm.',
                '..sss..']}
LEAD = dict(name='lead', ink=ink(3.6, .4, ('ms_paint_cream', 7.0)), skin=3.6, head='tied', tall=20, crown=6.6, half=1.8, bone=3.2, shirt=('ms_paint_yellow', 6.0), legs=('ms_denim', 4.4))
MATE = dict(name='mate', ink=ink(6.0, 7.2, ('ms_paint_yellow', 5.2)), skin=6.0, head='short', tall=19, crown=5.8, half=2.4, bone=3.1, shirt=('ms_paint_yellow', 4.4), legs=('ms_shedwall', 5.2))
LEG = 8.8                                                                     # from the hip to the sole
GLOVE, CUFF = ('ms_haywood', 7.6), ('ms_haywood', 3.6)
GAIT = {'stand': ((-1.4, 0), (1.6, 0)), 0: ((2.2, 0), (-2.2, 0)), 1: ((.6, 0), (-.8, 1.1)), 2: ((-2.2, 0), (2.2, 0)), 3: ((-.8, 1.1), (.6, 0))}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, dim=0.0):
    """An arm of two bones of one length in a long yellow sleeve, and a glove a pixel wider than the wrist."""
    e = elbow(a, c, who['bone'], side)
    ARMS.setdefault(who['name'], set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    n, s = who['shirt']
    on = along(a, e, .8) | along(e, c, .62)
    T.put((shifted(on, 0, 1) | shifted(on, -1, 0) | shifted(on, 1, 0)) & ~on & T.isa(n), n, s - 1.0)       # a darker edge parts the sleeve from the shirt
    T.put(along(a, e, .8) | along(e, (e[0] + .8 * (c[0] - e[0]), e[1] + .8 * (c[1] - e[1])), .62), n, s + 1.6 - dim)
    glove(T, c, dim, e)


def glove(T, c, dim=0.0, e=None):
    """A pale leather glove, and its brown cuff on the side of the elbow e."""
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    if e is not None:
        d = np.hypot(e[0] - c[0], e[1] - c[1])
        T.put(along(c, (c[0] + 1.6 * (e[0] - c[0]) / d, c[1] + 1.6 * (e[1] - c[1]) / d), .7), CUFF[0], CUFF[1] - .5 * dim)
    T.put(box(x, y, x + 1, y + 1), GLOVE[0], GLOVE[1] - .6 * dim)


def person(T, who, x, foot, face, gait, head=None):
    """Legs, body and head of one of the crew, facing right (1) or left (-1), boots on row `foot`. Returns the shoulder."""
    F, tall = foot + 1, who['tall']
    hip, neck = (x, F - LEG), (x + .2 * face, F - tall + who['crown'])
    g = GAIT[gait]
    for k, tone in ((1, -.8), (0, 0)):
        end = (x + face * g[k][0], F - .9 - g[k][1])
        h = (hip[0] + face * (.6 if k else -.4), hip[1])
        kn = elbow(h, end, (LEG + .3) / 2, -face)
        leg = along(h, kn, 1.05) | along(kn, end, .85)
        T.put(leg, who['legs'][0], who['legs'][1] + tone)
        u = int(np.floor(end[0]))
        T.put(box(min(u, u + face), int(end[1]), max(u, u + face), int(end[1])), 'ms_loess', 3.8 + tone)
        T.dot(u, int(end[1]) - 1, 'ms_loess', 3.2 + tone)
    on = along(hip, neck, who['half'], who['half'] + .2) & (YY + .5 >= neck[1] - .6) & (YY + .5 <= hip[1] + .8)
    T.put(on, *who['shirt'])
    T.put(on & (YY + .5 > hip[1] - .3), who['legs'][0], who['legs'][1] + .4)
    rows = HEADS[head or who['head']]
    T.sprite(rows, int(np.floor(neck[0])) - 3, int(neck[1]) - 1, who['ink'], face < 0)
    return neck[0] - .1 * face, neck[1] + 1.0


def torch(T, hand):
    """The drip torch, hanging by its handle from the hand: a small can, and a thin spout that bends down to a burning wick. Returns the wick."""
    x, y = int(np.floor(hand[0])), int(np.floor(hand[1]))
    T.dot(x, y + 2, 'ms_steel', 6.0)
    T.put(box(x, y + 4, x + 2, y + 6), 'ms_paint_red', 4.0)
    T.put(box(x, y + 4, x, y + 6), 'ms_paint_red', 5.6)
    T.put(box(x, y + 3, x + 2, y + 3), 'ms_steel', 6.0)
    for i, j in ((3, 2), (4, 2), (5, 3), (5, 4)):
        T.dot(x + i, y + j, 'ms_steel', 7.4)
    T.dot(x + 5, y + 5, 'ms_ember', 7.4)
    return x + 5, y + 5


# ---- the woodpecker, on the edge of the trunk, its bill to the bark
BODY = ['..gwkk',
        '.ggkGk',
        '.gkGkk',
        '.gkkG.',
        '.kkk..',
        'kk....']
NEAR = ['...kk.', 'bbkww.']
BIRD = {'rest': NEAR + BODY, 'back': NEAR + BODY, 'tap': NEAR + BODY, 'look': ['..kkk..', '..wwkbb'] + BODY}


def bird(T, art, how):
    x, y = PLAN[art]['bird']
    rows = BIRD[how]
    ink_ = dict(k=('ms_barncat', .6), w=('ms_cloth_white', 7.0), g=('ms_steel', 7.4), G=('ms_steel', 6.6), b=('ms_barncat', 2.6))
    T.sprite(rows[2:], x, y + 7, ink_)
    d = dict(tap=-1, back=1).get(how, 0)
    T.sprite(rows[:2], x + d, y + 1, ink_)


# ---- the tale, by pose
LX = {0: 38, 3: 40, 4: 42, 5: 43, 22: 42, 23: 40, 24: 38}
LFACE = {0: 1, 15: -1, 27: 1}
LGAIT = {0: 'stand', 3: 0, 4: 1, 5: 'stand', 22: 1, 23: 2, 24: 'stand'}
POUR = {0: False, 1: True, 3: False, 5: True, 8: False}
MFACE = {0: 1, 6: -1, 26: 1}
FLAP = {0: 'walk', 6: 'lift', 8: 'up', 10: 'down', 11: 'up', 12: 'down', 14: 'rest', 25: 'lift', 26: 'walk'}
MLOOK = {0: None, 16: 'up', 24: None}
STRAY = {0: 0, 1: 1, 3: 2, 5: 3, 6: 4, 10: 2, 12: 0}
PUFF = {12: 0, 13: 1, 14: 2, 15: 3, 16: 4, 17: 5, 18: None}
SAYS = {0: 'rest', 10: 'look', 15: 'back', 16: 'tap', 17: 'back', 18: 'tap', 19: 'rest', 21: 'look', 25: 'rest'}
FLAKE = {17: (0, 3), 18: (0, 8), 19: (1, 14), 20: (0, 20)}                    # a scale of bark that the taps loosen: right and down from the bill
STRAY_X = 15
# of the flapper's pole: where the rear hand is, from the shoulder; which way it points; how far along it the fore hand is
SWING = {'up': ((.6, -.3), (-.775, .632), 4.9), 'down': ((.6, -.3), (-.72, .694), 4.9), 'rest': ((.6, -.3), (-.71, .704), 4.9), 'lift': ((-.4, 1.7), (-.9, -.43), 4.6), 'walk': ((3.0, 1.8), (-.93, -.367), 0)}
REACH = {'lift': (14.4, 6.0), 'walk': (16.6, 2.6)}                            # how far the pole goes from the rear hand to the flap, and how much of it stands out behind that hand


def third(im, p):
    """The third one, far off on the same line, already half in the haze, with a torch as well."""
    x, y = 55, 46
    T = Tones()
    for i, j, n, s in ((0, 8, 'ms_paint_cream', 6.0), (1, 8, 'ms_paint_cream', 6.0), (0, 7, 'ms_skin', 4.4), (1, 7, 'ms_skin', 4.4), (0, 6, 'ms_paint_yellow', 5.4), (1, 6, 'ms_paint_yellow', 5.4), (0, 5, 'ms_paint_yellow', 4.6), (1, 5, 'ms_paint_yellow', 4.6),
                       (0, 4, 'ms_denim', 3), (1, 4, 'ms_denim', 3), (0, 3, 'ms_denim', 3), (1, 3, 'ms_denim', 3), (0, 2, 'ms_denim', 3), (2, 2, 'ms_denim', 3), (0, 1, 'ms_denim', 3), (2, 1, 'ms_denim', 3), (0, 0, 'ms_corkbark', 4), (2, 0, 'ms_corkbark', 4),
                       (2, 6, 'ms_paint_yellow', 5.4), (3, 5, 'ms_paint_yellow', 5.4), (3, 4, 'ms_haywood', 7)):
        T.dot(x + i, y - j, n, s)
    T.lay(im)
    a = np.where(T.step >= 0, .24, 0)
    dx = np.sin(2 * np.pi * p / BEATS)
    shin = np.abs(YY - (y - 2 - .22 * (XX - x - 1))) < .55
    blend(im, np.where(shin, np.maximum(a, .45 * np.clip(1.7 - np.abs(XX - x - 1 - dx) / 3, 0, 1)), a))
    F = Tones()
    for i, j, n, s in ((4, 3, 'ms_paint_red', 4), (5, 2, 'ms_steel', 6), (6, 1, 'ms_ember', 7)):
        F.dot(x + i, y - j, n, s)
    F.lay(im)


def lead(T, p):
    x, face = at_pose(LX, p), at_pose(LFACE, p)
    foot = 53
    B = Tones()
    s = person(B, LEAD, x, foot, face, at_pose(LGAIT, p))
    far = (np.floor(s[0] - 2.6 * face) + .5, np.floor(s[1] + 5.0) + .5)
    arm(T, LEAD, (s[0] + .6 * face, s[1]), far, face, 2.4)
    stack(T, B)
    hand = (np.floor(s[0] + 3.0) + .5, np.floor(s[1] + 2.8) + .5)
    wick = torch(T, hand)                                                     # always on the side away from the others
    arm(T, LEAD, s, hand, 1)
    if at_pose(POUR, p):
        end = int(front(wick[0]))
        for y in range(wick[1] + 1, end):
            if (y - p) % 3 == 0:
                T.dot(wick[0], y, 'ms_ember', 7.0)


def mate(T, p):
    face, does = at_pose(MFACE, p), at_pose(FLAP, p)
    x, foot = 27, 55
    B = Tones()
    s = person(B, MATE, x, foot, face, 'stand', at_pose(MLOOK, p))
    (dx, dy), u, grip = SWING[does]
    rear = (np.floor(s[0] + dx) + .5, np.floor(s[1] + dy) + .5)
    fore = (rear[0] + grip * u[0], rear[1] + grip * u[1])
    out, butt = REACH.get(does, (20.6, 5.2))
    tip = (rear[0] + out * u[0], rear[1] + out * u[1])
    if not grip:                                                              # over the shoulder in one hand, the other arm swings free behind the body
        arm(T, MATE, (s[0] - .6, s[1]), (np.floor(s[0] - 2.6) + .5, np.floor(s[1] + 4.6) + .5), 1, 1.6)
    stack(T, B)
    if grip:
        arm(T, MATE, (s[0] - 1.2, s[1] + .2), fore, -1, .9)
    pole = along((rear[0] - butt * u[0], rear[1] - butt * u[1]), tip, .5)
    under = shifted(pole, 0, 1) & ~pole                                       # a dark edge parts it from the clothes
    T.put(under & T.isa('ms_paint_yellow'), 'ms_paint_yellow', 2.4)
    T.put(under & T.isa('ms_shedwall'), 'ms_shedwall', 2.4)
    T.put(pole, 'ms_blackash', 8.3)
    end = (tip[0] + 1.8 * (u[1] > 0), tip[1])
    lie = (1, 0) if u[1] > 0 else u                                           # the flap lies flat on the grass, and stands out along the pole when it is carried
    T.put(along((end[0] - 1.6 * lie[0], end[1] - 1.6 * lie[1] + .3), (end[0] + 1.6 * lie[0], end[1] + 1.6 * lie[1] + .3), 1.2), 'ms_corkbark', 3.8)
    if grip:
        glove(T, fore, 1.4)
    arm(T, MATE, (s[0] + (1.6 if does == 'lift' else 2.2), s[1] - .8) if grip else s, rear, -1 if grip else 1)       # the elbow hangs down behind the back, or under the pole


def stack(T, B):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    for i, n in enumerate(B.names):
        k = (B.step >= 0) & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    dusk(T, art)
    ground(T, art)
    T.lay(im)
    haze(im, 'back', p)
    T = Tones()
    for t in PLAN[art]['trunks']:
        trunk(T, *t)
    T.lay(im)
    haze(im, 'front', p)
    threads(im, p)
    third(im, p)
    T = Tones()
    big_pine(T, art)
    fire(T, art, p)
    lead(T, p)
    h = at_pose(STRAY, p)
    if h:                                                                     # the tongue that creeps toward the woodpecker's tree
        tongue(T, STRAY_X, 60, h)
        tongue(T, STRAY_X + 1, 60, h - 1)
    mate(T, p)
    bird(T, art, at_pose(SAYS, p))
    if p in FLAKE:
        x, y = PLAN[art]['bird']
        T.dot(x + FLAKE[p][0], y + 1 + FLAKE[p][1], 'ms_bark', 7.0)
    T.lay(im)
    q = at_pose({0: None, **PUFF}, p)
    if q is not None:                                                         # the little smoke of the tongue that is out
        c = colours('ms_bluesmoke', np.array(6.4))
        for k, (dx, dy, w) in enumerate(((0, 0, 1.6), (1.6, -1.4, 1.3), (.4, -2.8, 1.1))):
            on = disc(STRAY_X + 1 + dx + .3 * q, 58 + dy - 1.2 * q, w + .16 * q, w * .8 + .1 * q)
            a = round(.6 - .09 * q, 2) if k < 2 or q > 1 else 0
            im[on] = im[on] * (1 - a) + c * a
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'good fire')


if __name__ == '__main__':
    skies = {'dusk': [(r, pk.shade('ms_pinedusk', s)) for r, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
