"""fossil-butte: Fossil Lake, the stone layers of Fossil Butte with a digger at work, for the Wyoming series on a 64x64 LED panel.

The picture. The hill is cut open: pale beds of cream, honey, rose grey and blue grey run gently wavy and of unlike thickness under a thin strip of silver sagebrush and morning sky, with one long, level-topped butte far off.
In the thickest bed lies a large fossil fish, its ribs, spine, eye socket, fins and forked tail in chocolate brown; three small fish lie about it at unlike slants, and a russet fan palm leaf in the bed below. On a ledge
cut into the layers one small digger in a blue cap kneels with a brush, a bucket and a hammer beside; a sandy lizard suns itself on the rim.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). All the bones are clear. Then the old lake comes back for a moment: a broad sheet of clear blue slides through the stone from left to right, the
net of light that water throws plays over the beds and the small fish flick their tails without leaving their places. The stone is still again; fresh dust sifts down and dims the tail of the large fish, the lizard darts
along the rim and does three push-ups, and the digger brushes the tail clean in short strokes, rib by rib, until all is clear as it was.

The face. The cutaway fills the lower half under an even sky. Nothing at x 10-54 above row 28 changes.

Helpers of its own: `beds` (wavy layers from hand-laid offsets), `fossil` and FISH (fish that can be sheared, turned and dimmed by dust), `palm`, `butte`, `lizard`, `digger` with ARM, `wake` and NET (water passing through stone)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fossil-butte'
FRAMES, SPEED = 48, 200
META = {"title": "Fossil Lake", "category": "nature",
        "description": "A digger brushes a fossil fish clean in the pale stone layers of an ancient lake in Wyoming, and for a moment the old water ripples back. "
                       "#wyoming #fossils #pixelart"}
# the Wyoming series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')

# The series' ramps (from teton_meadow.py), shadow .. full light, 11 steps (0-10), and this design's own.
pk.register_ramps({
    # dawn sky: clear morning blue (0-2), pale blue (3-4), lilac (5-6), alpenglow pink (7-8), peach cream (9-10)
    'wy_dawn': pk.make_ramp(['#4C84DE', '#78AAF0', '#A6CCF8', '#D2D2F2', '#F8C6D0', '#FFE0BC']),
    # travertine, pale stone, bare sand: blue shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'wy_travertine': pk.make_ramp(['#5A64A6', '#8C8CC6', '#C6AECE', '#F0CEBC', '#FFE8C0', '#FFFBEA']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # balsamroot yellow: rust heart (0-1), orange (2-3), gold (4-5), yellow (6-7), pale (8-10)
    'wy_balsam': pk.make_ramp(['#8A3A3C', '#D06E24', '#F6A41C', '#FFCC30', '#FFE76C', '#FFFAC8']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # steel, iron pots, tools, tyres: ink (0-2), slate blue (3-4), steel blue (5-6), pale steel (7-8), glint (9-10)
    'wy_steel': pk.make_ramp(['#0E183E', '#243A6C', '#466298', '#7896C2', '#B6CCE2', '#FFF0DA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # the fossil beds, all from a violet shade so that they sit together: cream, honey, rose grey and blue grey, full light at 8
    'wy_fossil_cream': pk.make_ramp(['#4E4478', '#846A92', '#BE9492', '#E4BE96', '#F8DEB0', '#FFF4DA']),
    'wy_fossil_honey': pk.make_ramp(['#4A3A6E', '#7C5878', '#AC7A6C', '#D49E68', '#F0C480', '#FFE6B4']),
    'wy_fossil_rose': pk.make_ramp(['#443E74', '#6E5C8C', '#9A7C9C', '#C29CA6', '#E2C0BA', '#FAE2D4']),
    'wy_fossil_blue': pk.make_ramp(['#36427C', '#546498', '#7888B2', '#9CACC8', '#C2CEDC', '#EAEEEC']),
    # fossil bone: chocolate (0-3), umber (4-5), the brown stain of the body (6-7), and at 8 the cream of the bed, so that dust hides a bone along one ramp
    'wy_fossil_bone': pk.make_ramp(['#3A1C30', '#5C2E30', '#8A4E3C', '#C08A62', '#E4C298', '#FFF0D0']),
    # fossil palm leaf: russet (0-4), tan (6), cream (8)
    'wy_fossil_palm': pk.make_ramp(['#4A2036', '#863C30', '#B86C40', '#DCA670', '#F8DEB0', '#FFF4DA']),
    # the ancient lake: deep blue where bones are, then clear blue and pale aqua over the stone
    'wy_fossil_lake': pk.make_ramp(['#123A84', '#1E62AC', '#3A90CC', '#6CBCE2', '#A4DCEE', '#DCF6F4']),
})
FINE = ('wy_dawn',)          # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def sagebrush(T, x, foot, wide, tall, light=0.0, seed=0, ramp='wy_sage'):
    """One silver sagebrush: overlapping round tufts, wider than tall, pale at the upper left, dark between the tufts, its lowest row ragged. light=-3 or so in shade."""
    tufts = [(0.0, 0.50, 0.50), (-0.34, 0.36, 0.34), (0.34, 0.34, 0.36), (-0.12, 0.76, 0.32), (0.22, 0.70, 0.28)]
    for i, (u, v, r) in enumerate(tufts):
        cx, cy, rx, ry = x + u * wide, foot + 0.5 - v * tall, max(1.0, r * wide * 0.62), max(0.9, r * tall)
        d = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2
        on = (d <= 1.0 + 0.5 * (_hash(XX, YY, seed + i) - 0.5)) & (YY <= foot - (_hash(XX, 0 * XX, seed + 9) > 0.6))
        lit = -0.7 * (XX - cx) / rx - (YY - cy) / ry
        T.put(on, ramp, whole(np.select([lit > 0.55, lit > -0.15], [6.6, 5.0], 3.2) + light, 1))


# ---- the stone

def beds(T, P):
    """The cut face: beds of unlike thickness along hand-laid lines (PLAN 'beds': offset below the cut's top edge, ramp, step), each with a pale upper row where it is thick enough, long faint layers inside and a thin darker joint that breaks off."""
    top = np.round(curve(P['cut'], XX))
    lines = [(r + curve(P['sag'], XX) * k + 0.9 * (vn(XX, 0 * XX + i, 13, 40 + i) - 0.5), ramp, step) for i, (r, k, ramp, step) in enumerate(P['beds'])]
    on = YY >= top
    for i, (line, ramp, step) in enumerate(lines):
        a = np.round(line)
        b = np.round(lines[i + 1][0]) if i + 1 < len(lines) else np.full((N, N), 99.0)
        here = on & (YY >= a) & (YY < b)
        d, thick = YY - a, b - a
        lam = vn(XX * 0.13 + 7 * i, YY * 1.0 + 3 * i, 1.0, 60 + i)                # long faint layers
        tone = step + 0.5 * (lam > 0.70) - 0.5 * (lam < 0.26)
        tone = np.where((d == 0) & (thick > 3), step + 0.8, tone)
        joint = (d == thick - 1) & (thick > 2) & (vn(XX, 0 * XX + 5 * i, 6.0, 80 + i) > 0.34)
        tone = np.where(joint, step - 1.6, tone)
        T.put(here, ramp, whole(tone, 2))
    return top


def lines_of(P, i):
    return np.round(P['beds'][i][0] + curve(P['sag'], XX[0]) * P['beds'][i][1] + 0.9 * (vn(XX[0], 0 * XX[0] + i, 13, 40 + i) - 0.5))


# ---- the fossils: letters j to s are steps 0 to 9 of wy_fossil_bone (j, k bone, l to n plates, o to q the stain of the body)

FISH = {'big': ['............ln.............m', '..........mlnpn...........lm', '.....lnnnmnnnnnnnn.......lnp', '...lnnnkmqmqmqmqmqnnn...lnp.', '..lnppnkmqmqmqmqmqmqmnnlnp..', '.lnpkkpkmqmqmqmqmqmqmqmln...',
                'nnnpkkpkkkjkjkjkjkjkjkjkl...', 'mnnnppnkqmqmqmqmqmqmqmqln...', '.llmnnnkqmqmqmqmqmqmqnnlnp..', '..mlmnnkqmqmqmqmqmqnnn.lnp..', '....llmkqmqmqmqmnnnmln..lnp.', '......llnnnnnnnnn..nlp...lnm',
                '..........mln.............lm', '...........lm...............'],
        'mid': ['......ln....', '...lnnnnn..l', '.lnnpmpmpnln', 'nknppmpmpmn.', 'nnnkkjkjkkl.', '.lnnpmpmpnln', '...lnnnn...l', '....ln......'],
        'slim': ['....ln.....', '..lnnnnn..l', 'nknpmpmpnln', '.nnkkjkjkl.', '..lnnnnn.ln', '....ln....l'],
        'small': ['...ln....', '.lnnnn..l', 'nknpmpnln', '.nnkjkjl.', '..lnnn.ln', '........l']}


def fossil(T, kind, x0, y0, shear=(), rise=1, flip=False, turn=False, flick=0, dust=None, light=0.0):
    """Lay a fossil fish with its top left corner near (x0, y0). shear: columns of the drawing at which it steps a row (rise 1 down toward the tail, -1 up); flip: head to the right; turn: stood on end;
    flick: rows its tail is swung by; dust(column, row of the drawing): steps toward the bed's own cream, which hides a bone."""
    rows = FISH[kind]
    wide = len(rows[0])
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            s = 'jklmnopqrs'.index(ch) + light
            if dust is not None:
                s = s + (8.0 - s) * dust(i, j)
            a, b = (wide - 1 - i if flip else i), j + rise * sum(i >= q for q in shear) + (flick if i >= wide - 3 else 0)
            if turn:
                a, b = b, a
            T.dot(x0 + a, y0 + b, 'wy_fossil_bone', s)


def palm(T, x, y, reach, rays, heart, stem):
    """A fossil fan palm leaf: a solid heart (its radius) that splits into narrow rays (angles in degrees, counter-clockwise from the right, and their share of the reach), and a thin stem through the points `stem`."""
    for (a, b), (c, d) in zip([(x, y)] + stem, stem):
        for q in pk.line(a, b, c, d):
            T.dot(*q, 'wy_fossil_palm', 1.6)
    way = np.degrees(np.arctan2(y - YY, XX - x)) % 360
    far = np.hypot(XX - x, YY - y)
    T.put((far <= heart) & (way >= rays[0][0] - 8) & (way <= rays[-1][0] + 8), 'wy_fossil_palm', 4.4)
    for i, (angle, share) in enumerate(rays):
        a = np.radians(angle)
        pts = pk.line(x, y, x + reach * share * np.cos(a), y - reach * share * np.sin(a))
        for k, (c, d) in enumerate(pts):
            T.dot(c, d, 'wy_fossil_palm', whole((2.0 if i % 2 == 0 else 2.8) + 1.0 * k / len(pts), 2))


# ---- the hill, the butte, the lizard and the digger

# the far butte, row by row from its flat top: the column where its broken end stands, and the bed (steps of wy_travertine): a short upright rim, then the skirt
BUTTE = [(9, 7.6), (9, 6.8), (9, 5.6), (7, 4.8), (6, 6.0), (4, 6.4), (1, 4.8), (-4, 5.4)]
GULLIES = [(14, -0.9, 3), (17, 0.55, 1), (22, -0.5, 4), (24, 0.75, 2)] # (column, columns it leans a row, row it starts on)


def butte(T, x, top):
    """The long far butte: level-topped, sheer where it breaks off on the left, then a skirt of cream, rose and lilac beds cut by leaning gullies, each with a shaded side that widens downward; on the right it
    runs off the panel. The light comes from the left, and the broken end has one tone all the way down, so that its slope never reads as stairs."""
    for j, (left, bed) in enumerate(BUTTE):
        for c in range(x + left, N):
            step = bed
            for at, lean, start in GULLIES:
                off = c - (x + at + round(lean * (j - start)))
                if j >= start:
                    step += -2.0 if off == 0 else -1.2 if off == -1 and j > start + 1 else 0.7 if off == 1 else 0
            if j > 1 and c < x + left + 2 + j // 3:
                step = 6.8
            T.dot(c, top + j, 'wy_travertine', whole(step, 2))


LIZARD = {'down': ['.......mm.', '..lmmmmxmm', 'll.nnnnn..', '...k..k...'], 'up': ['.......mm.', '....mmmxmm', '.llmmnnn..', 'l..k..k...'],
          'run': ['.......mm.', 'l.lmmmmxmm', '.l.nnnnn..', '..k..k.k..']}


def lizard(T, x, foot, pose, flip=False):
    T.sprite(LIZARD[pose], x, foot, dict(k=('wy_coat', 4.2), l=('wy_coat', 7.2), m=('wy_coat', 8.4), n=('wy_coat', 6.2), x=('wy_coat', 0.4)), flip=flip)


# the digger, kneeling on one knee, facing left: h cap, i its peak, s skin, k hair, r shirt, d its shade, t trousers, q their shade, o boots
DIGGER = {'sit': ['..hhh...', 'iihhhh..', '..sskk..', '..rrd...', '.rrrrd..', '.rrrrd..', '..tttqq.', '.tt.ttq.', '.oo.ttqo'],
          'lean': ['.hhh....', 'ihhhh...', '.sskk...', '.rrrd...', '.rrrrd..', '..rrrd..', '..tttqq.', '.tt.ttq.', '.oo.ttqo']}
# the arm by pose: body, then pixels (column, row from the top, letter) over it; w the brush's handle, e its bristles
ARM = {'rest': ('sit', [(1, 5, 'p'), (0, 6, 's'), (-1, 7, 'w'), (-2, 8, 'e')]),
       'high': ('lean', [(-1, 1, 'i'), (0, 4, 'p'), (-1, 4, 'r'), (-2, 3, 's'), (-3, 2, 'w'), (-4, 1, 'e'), (-5, 1, 'e')]),
       'low': ('lean', [(-1, 1, 'i'), (0, 4, 'p'), (-1, 5, 'r'), (-2, 5, 's'), (-3, 5, 'w'), (-4, 5, 'e'), (-5, 6, 'e')]),
       'far': ('lean', [(-1, 1, 'i'), (0, 4, 'p'), (-1, 4, 'r'), (-2, 4, 'r'), (-3, 3, 's'), (-4, 3, 'w'), (-5, 3, 'w'), (-6, 3, 'e'), (-7, 4, 'e')])}
INK = dict(h=('wy_cool', 4.4), i=('wy_cool', 2.4), s=('wy_skin', 6.0), k=('wy_coat', 1.0), r=('wy_warm', 4.4), p=('wy_warm', 5.2), d=('wy_warm', 2.6), t=('wy_cool', 3.6), q=('wy_cool', 2.2), o=('wy_coat', 1.4), w=('wy_cool', 4.0), e=('wy_coat', 0.6))


def digger(T, x, foot, pose):
    body, arm = ARM[pose]
    T.sprite(DIGGER[body], x, foot, INK)
    for a, b, ch in arm:
        T.dot(x + a, foot - 8 + b, *INK[ch])


def kit(T, x, foot):
    """A bucket and a small hammer lying beside it."""
    T.sprite(['.mm.', 'm..m', 'qqon', 'ponm', '.om.'], x, foot, inks('wy_steel'))
    T.sprite(['..j..', 'wwwjj', '..j..'][1:2], x + 5, foot, dict(w=('wy_log', 2.6), j=('wy_steel', 1.0)))


RAYS = [(40, .70), (64, .92), (88, 1.0), (112, .90), (135, 1.08), (158, .94), (182, .86)]
PLAN = {
    True: dict(
        sky=[(0, 0.5), (4, 2.0), (8, 4.5), (11, 7.0)],
        hill=[(-2, 10), (8, 8.6), (22, 7), (36, 8), (48, 10), (66, 10)], butte=(37, 2),
        cut=[(-2, 14), (10, 13), (26, 12), (42, 12.4), (54, 13.6), (66, 15)],
        sag=[(-2, 1.6), (12, 2.4), (28, 0.4), (44, -1.6), (56, -0.4), (66, 1.6)],
        beds=[(8, 1, 'wy_fossil_honey', 5.6), (16.6, .8, 'wy_fossil_blue', 5.2), (18.6, .9, 'wy_fossil_rose', 5.2), (20.4, .7, 'wy_fossil_honey', 6.4), (22, .6, 'wy_fossil_cream', 5.7),
              (42.6, .5, 'wy_fossil_rose', 4.6), (44.8, .7, 'wy_fossil_blue', 4.6), (48, .7, 'wy_fossil_honey', 4.8), (49.4, .7, 'wy_fossil_cream', 4.5), (59, 1., 'wy_fossil_rose', 4.0), (60.6, 1.1, 'wy_fossil_blue', 4.0), (62.6, 1.2, 'wy_fossil_honey', 4.2)],
        bench=[(30, 46), (33, 45), (36, 44), (66, 44)],
        big=(3, 24, (10, 16, 23)), digger=(35, 44), kit=(46, 44), lizard=(5, 12),
        small=[('mid', 46, 24, (4, 7, 10), -1, True, False), ('slim', 11, 50, (3, 6, 9), 1, False, False), ('small', 55, 49, (3, 6), 1, False, True)],
        palm=(43, 57, 9.0, RAYS, 3.4, [(46, 59), (52, 60)]), sage=[(20, 11, 6, 4, 2), (28, 11, 8, 4, 5), (41, 12, 6, 4, 3), (61, 14, 8, 4, 4)],
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.0), (12, 2.0), (22, 3.5), (30, 6.5)],
    hill=[(-2, 24), (7, 25), (17, 27.6), (30, 27.4), (44, 28), (54, 27.6), (66, 27)], butte=(41, 20),
    cut=[(-2, 32), (10, 32), (26, 31), (42, 31), (54, 31), (66, 30)],
    sag=[(-2, 1.2), (12, 1.8), (28, 0.4), (44, -1.2), (56, -0.4), (66, 1.2)],
    beds=[(20, 1, 'wy_fossil_honey', 5.6), (32.4, .6, 'wy_fossil_blue', 5.2), (33.6, .7, 'wy_fossil_rose', 5.2), (35, .6, 'wy_fossil_honey', 6.4), (36.2, .5, 'wy_fossil_cream', 5.7),
          (51, .5, 'wy_fossil_rose', 4.6), (52.8, .6, 'wy_fossil_blue', 4.6), (54.4, .6, 'wy_fossil_honey', 4.8), (55.4, .5, 'wy_fossil_cream', 4.5), (62, .6, 'wy_fossil_rose', 4.0), (63, .6, 'wy_fossil_blue', 4.0)],
    bench=[(30, 54), (33, 53), (36, 52), (66, 52)],
    big=(3, 36, (10, 16, 23)), digger=(35, 52), kit=(47, 52), lizard=(2, 31),
    small=[('mid', 49, 36, (4, 7, 10), -1, True, False), ('slim', 12, 55, (4, 8), 1, False, False), ('small', 54, 57, (5,), -1, True, False)],
    palm=(43, 61, 6.4, RAYS, 2.4, [(45, 62), (50, 63)]), sage=[(17, 29, 6, 3, 2), (28, 30, 8, 3, 5), (40, 30, 6, 3, 3), (60, 30, 7, 4, 4)])


def bench(T, P):
    """The ledge cut into the layers: a lit level top two rows deep that begins in small broken steps, and a thin shade under its lip."""
    line = P['bench']
    top = np.array([[r for c, r in line if c <= x][-1] if x >= line[0][0] else 99 for x in range(N)], float)
    T.put((YY >= top) & (YY < top + 2), 'wy_fossil_cream', whole(8.0 - 0.8 * (YY > top), 2))
    T.put((YY == top + 2), 'wy_fossil_rose', 2.6)
    return top


def still(art):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    butte(T, *P['butte'])
    crest = np.round(curve(P['hill'], XX))
    T.put(YY >= crest, 'wy_sage', whole(4.4 + 1.0 * (YY == crest) + 1.6 * (vn(XX, YY * 1.5, 3.0, 8) - 0.5), 1))
    cut = beds(T, P)
    T.put((YY == cut - 1) & (YY > crest), 'wy_log', whole(2.6 + 1.4 * (vn(XX, YY, 4, 3) - 0.5), 1))
    T.put((YY == cut) & (vn(XX, YY, 3.0, 4) > 0.55), 'wy_log', 4.0)
    for x, foot, w, h, s in P['sage']:
        sagebrush(T, x, foot, w, h, 0.0, s)
    palm(T, *P['palm'])
    return T


# ---- the story, by pose (32 a loop)

WAKE = dict(start=2, stop=15, first=-32.0, pace=9.9, flat=17.0, soft=15.0)          # the ripple of the old lake
FALL, SWEEP = 16, 20                                                     # fresh dust on the tail, and the first stroke that clears it
STROKES = ['high', 'low', 'far', 'low', 'high', 'far', 'low', 'high', 'far', 'low']
LIZARD_DOES = {16: ('run', 4), 17: ('down', 8), 19: ('up', 8), 20: ('down', 8), 22: ('up', 8), 23: ('down', 8), 25: ('up', 8), 26: ('down', 8), 28: ('back', 4)}


def wake(p):
    """How strongly the ripple of the old lake lies over each pixel at pose p, 0 to 1: a broad soft sheet with a slanting front that slides from left to right."""
    if not WAKE['start'] <= p <= WAKE['stop']:
        return np.zeros((N, N))
    mid = WAKE['first'] + WAKE['pace'] * (p - WAKE['start'])
    way = XX + 0.42 * (YY - 38) + 2.6 * np.sin(YY / 5.2 + 0.6) + 1.2 * np.sin(YY / 2.3 + 2.0) - mid
    return 1 - ease((np.abs(way) - WAKE['flat']) / WAKE['soft'])


NET = np.minimum(np.abs(vn(XX + 2 * np.sin(YY / 3.0), YY * 1.9, 7.5, 21) - 0.5), np.abs(vn(XX, YY * 1.9 + 9, 9.0, 33) - 0.5)) < 0.045          # the net of light that water throws on its bed


def dim(i, p):
    """How much dust hides column i of the large fish at pose p: none, then fresh dust from the tail's root outward, then swept off from the tips inward, a rib at a time."""
    if i < 17:
        return 0.0
    on = np.clip((p - FALL - 0.12 * (i - 17)) / 2.0, 0, 1)
    off = np.clip((p - SWEEP - 0.8 * (27 - i)) / 1.4, 0, 1)
    return 0.76 * round(float(on * (1 - off)) * 4) / 4


# a little puff of dust under the brush, by age: pixels (column, row, light)
PUFF = [[(0, 0, 1), (1, 1, 0)], [(-1, 1, 1), (0, 2, 1), (1, 1, 0)], [(-1, 4, 1), (1, 3, 0)], [(-2, 7, 0), (1, 6, 1)]]
GRAINS = [(0, 0), (3, 1), (1, 2), (6, 1), (4, 0), (8, 2), (7, 0)]        # fresh dust sifting down on the tail: (column, pose later)


def dust(T, P, p):
    x, foot = P['digger']
    for k, stroke in enumerate(STROKES):
        age = p - SWEEP - k
        if stroke == 'far' and 0 <= age < len(PUFF):
            for a, b, up in PUFF[age]:
                T.dot(x - 7 + a - k % 2, foot - 3 + b, 'wy_fossil_cream', 8.6 if up else 7.6)
    bx, by, _ = P['big']
    for a, late in GRAINS:
        q = p - FALL + 1 - late
        if 0 <= q < 3:
            for b in range(2):
                T.dot(bx + 18 + a, by - 1 + 4 * q + b + a % 2, 'wy_fossil_cream', 7.8 - b)


def scene(art, p=0):
    """One pose as a painting of the still stone and fossils, and one of what moves in front of them."""
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
        uncross(_STILL[art])
    T = Tones()
    over(T, _STILL[art])
    glow = wake(p)
    for q in P['small']:
        x, y = q[1] + 5, q[2] + 4
        awake = glow[min(y, N - 1), min(x, N - 1)] > 0.45
        fossil(T, *q, flick=(1 if p % 2 else -1) if awake else 0, light=0.4)
    x, y, shear = P['big']
    fossil(T, 'big', x, y, shear, dust=lambda i, j: dim(i, p))
    F = Tones()
    bench(F, P)
    dust(F, P, p)
    pose, away = [v for q, v in [(0, ('down', 0))] + sorted(LIZARD_DOES.items()) + [(29, ('down', 0))] if p >= q][-1]
    lizard(F, P['lizard'][0] + away, P['lizard'][1] , 'run' if pose == 'back' else pose, flip=pose == 'back')
    kit(F, *P['kit'])
    digger(F, *P['digger'], STROKES[p - SWEEP] if 0 <= p - SWEEP < len(STROKES) else 'rest')
    return T, F


_STILL = {}


def frame_at(p, art):
    P = PLAN[art]
    T, F = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    glow = wake(p)
    stone = YY > np.round(curve(P['cut'], XX))
    bone = np.isin(T.name, [T.index('wy_fossil_bone'), T.index('wy_fossil_palm')])
    luma = im @ np.array([0.299, 0.587, 0.114])
    lake = colours('wy_fossil_lake', whole(np.clip(luma / 255 * 9.2 + 1.3 * (NET & ~bone) + 1.6 * (bone & (luma > 90)), 0, 10), 2))
    k = np.where(stone, np.round(np.clip(glow * np.where(bone, 1.2, 1.0), 0, 1) * 5) / 5, 0)[..., None]
    lilac = colours('wy_fossil_rose', np.clip(luma / 255 * 9.4 + 1.2, 0, 10))          # cream goes to blue by way of lilac, or it greys
    im = im * (1 - k) ** 2 + lilac * 2 * k * (1 - k) + lake * k ** 2
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fossils')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('wy_dawn', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
