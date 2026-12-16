"""kitchen-party: a small Newfoundland kitchen full of music on a foggy night, for the Newfoundland and Labrador series.

The picture. A wooden kitchen seen straight on, like a little stage: plum boards above, bottle-green painted boards below, a plain floor. On the left a black iron stove with a glowing door, a kettle
steaming on it and a cat asleep in front. One window of two upright panes is full of silver-blue fog. A hanging lamp lights the right half, and the light falls off to plum and blue in the corners.
Three people sit in a row under it: a fiddler, a button accordion player and someone clacking spoons on a knee. Two people dance in the middle of the floor.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so a beat is 600 ms and the tune runs at the same 100 beats a minute). The dancers step on the spot, circle and swap
places, step again and circle back. The bow goes down and up once a beat, the bellows open for two beats and close for two, the spoons clack once a beat and feet tap. The kettle's steam
stands tall, thins and grows again, and the fog drifts one lap past the glass.

How the loop closes: 16 beats are 4 strokes of the bellows, out and in, and two half circles of the dance; the fog is a pattern 16 px long that moves 16 px.

The face. Clock and date lie on the plain upper wall in one even tone, light on dark (TEXT_DARK of the series). The stovepipe and the lamp's cord stand clear at the sides, the window and the lamp
hang below the date. Nothing at x 10-54 above row 28 changes.

Parts to copy: FIDDLER, ACCORDION, SPOONS and DANCER sprites with `stack` (parts laid into one drawing) and `squeeze` (a smaller copy by leaving out rows); `rim` (the lamp's light on a figure's edge);
`stove`, `kettle`, `steam`, `window` (drifting fog), `lamp`, `pool` (lamplight added as steps).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kitchen-party'
FRAMES, SPEED = 48, 200
META = {"title": "Kitchen Party", "category": "creative",
        "description": "Fiddle, button accordion and spoons in a lamplit Newfoundland kitchen, two dancers on the floor, the kettle on and fog at the window. "
                       "#newfoundland #music #pixelart"}
# the series' dusk and night pair, light on dark: a clock in pale ice and a date in house yellow
TEXT_DARK = ('#D6F4FF', '#FFD262')

# The series' ramps (from iceberg_alley.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    'nl_yellow': pk.make_ramp(['#7C3C2C', '#BC6C20', '#EC9C1C', '#FFC830', '#FFE474', '#FFF8C8']),
    'nl_paint_green': pk.make_ramp(['#0C3448', '#105C58', '#1C8C68', '#54B87C', '#A8DC9C', '#F4F8C8']),
    'nl_blue': pk.make_ramp(['#142058', '#20408C', '#2C6CC4', '#5CA0E0', '#A8D0F0', '#F4F4E4']),
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    'nl_lamp': pk.make_ramp(['#341A50', '#843450', '#D46038', '#FFA438', '#FFD468', '#FFF6CC']),
    'nl_lamplit': pk.make_ramp(['#101C48', '#343060', '#704468', '#B86C58', '#F4AC5C', '#FFE8A8']),
    'nl_skin': pk.make_ramp(['#3C1C2C', '#6C3830', '#A45C40', '#D88C60', '#F8BC90', '#FFE4C8']),
    'nl_wool': pk.make_ramp(['#3C1C40', '#7C3844', '#C06040', '#E8944C', '#F4CC8C', '#FFF4DC']),
    # fog at a window by night, lit a little from the room: blue shade (0-2), silver blue (3-6), silver (7-10)
    'nl_kitchen_fog': pk.make_ramp(['#1E3868', '#3C5E94', '#6C8EB8', '#A0BAD6', '#D4E2EE']),
    'nl_denim': pk.make_ramp(['#101838', '#1C305C', '#34588C', '#6890B8', '#B0CCDC', '#FCF4E4']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop, two to a beat


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0, lap=None):
    """Smooth value noise in 0..1 on arrays, features about `scale` across; lap: it repeats along x after that many features."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    xa, xb = (x0, x0 + 1) if lap is None else (x0 % lap, (x0 + 1) % lap)
    a, b, c, d = _hash(xa, y0, seed), _hash(xb, y0, seed), _hash(xa, y0 + 1, seed), _hash(xb, y0 + 1, seed)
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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that lamplight can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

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

    def lay(self, im):
        """Colour it over im, in half steps."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 2) / 2)[on]


def over(A, B):
    """Lay the painting B over A."""
    on = B.step >= 0
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def stack(wide, tall, *parts):
    """One drawing from parts (x, y, rows), later ones on top."""
    g = [['.'] * wide for _ in range(tall)]
    for x, y, rows in parts:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= x + i < wide and 0 <= y + j < tall:
                    g[y + j][x + i] = ch
    return [''.join(r) for r in g]


def squeeze(rows, drop):
    """A smaller copy of a drawing: some rows left out, so its edges stay crisp."""
    return [r for i, r in enumerate(rows) if i not in drop]


# ---- the people. A musician's drawing is 16 wide and 20 tall, a dancer's 12 by 16, facing right. Capitals are lit tones, lowercase the same thing in shade.

HEADS = {'grey': ['.HHHH.', 'HHHHHH', 'HSSSSH', 'HESSEH', '.SSSS.', '..tt..'],
         'beard': ['.HHHH.', 'HHHHHH', 'SSSSSS', 'SESSES', 'hhSShh', '.hhhh.'],
         'tail': ['.HHHH..', 'HHHHHH.', 'HHSSSHH', 'HESSEHH', '.SSSS.H', '..tt..H']}
TORSO = ['..JJJJJJ..', '.JJJJJJJJ.', 'JJJJJJJJJJ', 'JJJJJJJJJJ', 'jJJJJJJJJj', '.jJJJJJJj.']
# seated, the knees to the left; the near foot flat, and tapping
SIDE = ['...NNNNNNNN.', '.NNNNNNNNNNN', 'NNNNNNNNNNNn', 'NNNnnnnnnnn.', 'NNN.nnn.....', 'NNN.nnn.....', 'NNN.nnn.....']
FOOT = (['KKKkkkk.....'], ['.KKkkkk.....'])
FRONT = ['.NNNNNNNN.', 'NNNNNNNNNN', 'NNNNnnNNNN', 'nNNn..nNNn', '.NNN..NNN.', '.NNN..NNN.', '.KKK..KKK.', 'KKKK..KKKK']
FIDDLE = ['..FF.FF', 'DDFFFFF', 'S.ff.ff', 'JJ.....', '.JJJ...']
# the bow arm out and in: the bow keeps one slant and slides along itself, ending on the strings
BOWS = [(6, 6, ['W......', '.WW....', '...WW..', '.....WS', '....JJJ', '...JJJ.']),
        (6, 6, ['W....', '.WSS.', '.JJJJ', '..JJ.'])]
# the pair of spoons in one fist, with the other hand held flat above them: fanned in a narrow sideways V over the thigh, and closed flat on the knee.
# G glint, V lit steel, v steel, M the bowl's shaded half
SPOONS = [(0, 4, ['..SSSJJ..',
                  '.....JJJ.',
                  '.GV......',
                  'VMMv.....',
                  '....vvSS.',
                  '......SSJ',
                  '.GVvvvSJJ',
                  'MMM......']),
          (0, 8, ['..SSSJJ..',
                  '.....JJJ.',
                  '.GV...SS.',
                  'VMMvvvSSJ'])]


def fiddler(p):
    return stack(16, 20, (3, 6, TORSO), (1, 12, SIDE + FOOT[p % 2]), (4, 0, HEADS['grey']), (0, 5, FIDDLE), BOWS[p % 2])


def accordion(p):
    """Two bars out, two bars in: the bellows grow by two folds a beat."""
    w = (1, 2, 3, 4, 5, 4, 3, 2)[(p + 4) % 8]
    folds = ''.join('Bb'[i % 2] for i in range(w))
    x = 8 - (w + 6) // 2
    box = [a + folds + b for a, b in (('RRR', 'RRR'), ('RCR', 'RUR'), ('RRR', 'RUR'), ('RCR', 'RUR'), ('RRR', 'RUR'), ('RCR', 'RUR'), ('rrr', 'rrr'))]
    arm = ['J', 'J', 'J', 'S', 'S']
    return stack(16, 20, (3, 6, TORSO), (3, 12, FRONT), (5, 0, HEADS['beard']), (x, 7, box), (x - 1, 7, arm), (x + w + 6, 7, arm))


def spoons(p):
    x, y, pair = SPOONS[p % 2]
    return stack(18, 20, (5, 6, TORSO), (3, 12, SIDE + FOOT[p % 2]), (7, 0, HEADS['tail']), (x, y, pair))


WOMAN = ['...HHHH.....', '..HHHHHH....', '..HHHSSS....', '..HHHSES....', '..H.SSSS....', '.....tt.....']
MAN = ['....HHHH....', '...HHHHH....', '...HHSSS....', '...HHSES....', '....SSSS....', '....jtt.....']
DRESS = [['...RRRR.....', '..RRRRRRSS..', '.SRRRRr...S.', 'S..RRR......', '..RRRRR.....', '.RRRRRRR....', 'RRRRRRRrr...', '...SS..SS...', '...SS...SK..', '...KKK......'],
         ['...RRRR...S.', 'S.RRRRRRSS..', '.SRRRRr.....', '...RRR......', '..RRRRR.....', '..RRRRRRr...', '.RRRRRRrrr..', '...SS.SS....', '..SS...SS...', '.KK....KKK..']]
JEANS = [['...JJJJ.....', '..JwJwJJSS..', '.SJJJJj...S.', 'S..JwJw.....', '...NNNN.....', '...NNNNNN...', '...NN.NNN...', '...NN..NN...', '...NN..KK...', '...KKK......'],
         ['...JJJJ...S.', 'S.JwJwJJSS..', '.SJJJJj.....', '...JwJw.....', '...NNNN.....', '...NNNNN....', '..NNnNNN....', '.NNn..NN....', 'KNN...NN....', 'K.....KKK...']]


def cloth(hair, skin, top, legs, shoe=('nl_roof', 0.5)):
    """A figure's legend."""
    a, b = ('nl_skin', skin), lambda c, d: (c[0], max(0, c[1] - d))
    return {'H': hair, 'h': b(hair, 1.0), 'S': a, 't': b(a, 1.5), 'E': b(a, 6), 'J': top, 'j': b(top, 1.5), 'N': legs, 'n': b(legs, 1.5), 'K': shoe, 'k': b(shoe, 0.5),
            'F': ('nl_lamp', 5.6), 'f': ('nl_lamp', 3.6), 'D': ('nl_skin', 1.5), 'W': ('nl_white', 9.5), 'U': ('nl_white', 7), 'G': ('nl_white', 9), 'V': ('nl_roof', 8), 'M': ('nl_roof', 5.6), 'v': ('nl_roof', 7.6),
            'R': ('nl_red', 6), 'r': ('nl_red', 4), 'B': ('nl_white', 8.5), 'b': ('nl_roof', 3.5), 'C': ('nl_lamp', 8), 'w': b(top, 2)}


INKS = {'fiddler': cloth(('nl_roof', 8), 8, ('nl_blue', 4.4), ('nl_wood', 3)),
        'accordion': cloth(('nl_wool', 1), 4.5, ('nl_denim', 8), ('nl_denim', 4)),
        'spoons': cloth(('nl_wool', 3.6), 8.5, ('nl_yellow', 5.5), ('nl_denim', 3)),
        'woman': cloth(('nl_wool', 0.5), 3.4, ('nl_red', 6), ('nl_denim', 4)),
        'man': cloth(('nl_wool', 5), 8.5, ('nl_blue', 8), ('nl_denim', 3.5))}


def rim(T, G, lamp, up=1.0):
    """The lamp's light on a figure G: its outer edge toward the lamp a step brighter, and the edge away from it a step darker."""
    on = G.step >= 0
    pad = np.pad(on, 1)
    left, right = ~pad[1:-1, :-2], ~pad[1:-1, 2:]
    toward, away = (left, right) if XX[on].mean() > lamp else (right, left)
    G.step = np.where(on, np.clip(G.step + up * (toward & ~away) - up * (away & ~toward), 0, 10), G.step)
    over(T, G)


# ---- the room

def wall(T, P):
    """Painted boards: plum above, one even tone on the face behind the clock, bottle green below a rail; lamplight added as steps."""
    x, y = P['lamp']
    d = np.hypot(XX - x, (YY - y - 3) * 1.1)
    up = P['glow'] * np.exp(-(d / P['reach']) ** 2) * np.clip((YY - P['plain']) / 7.0, 0, 1) ** P['face']
    far = 0.9 * ease((np.hypot((XX - x) / 46.0, (YY - y) / 46.0) - 0.55) / 0.5)
    T.put(YY < P['floor'], 'nl_lamplit', P['wall'] + up - (0 if P['face'] else far + 0.6 * (XX % 6 == 3)))
    low = 1.9 + 0.45 * up - 0.8 * far
    T.put((YY >= P['rail']) & (YY < P['floor']), 'nl_paint_green', low - 0.6 * (XX % 6 == 3))
    T.put(YY == P['rail'], 'nl_paint_green', low + 1.4)
    T.put((YY == P['floor'] - 1), 'nl_paint_green', np.maximum(0, low - 1.2))


def floor(T, P):
    """A plain floor of long level boards, a pool of lamplight in the middle, plum and blue at the sides."""
    x, y = P['pool']
    d = np.hypot((XX - x) / 31.0, (YY - y) / 15.0)
    s = 3.2 + 3.6 * np.exp(-d ** 2)
    row = YY - P['floor']
    s = s - 0.5 * np.isin(row, (3, 8, 14)) * (vn(XX, YY * 9, 7.0, 4) > 0.35)
    s = s + 1.2 * np.exp(-np.hypot((XX - P['stove'] - 7) / 7.0, (row - 4) / 4.0) ** 2)
    T.put(YY >= P['floor'], 'nl_lamplit', s)


def stove(T, P, p):
    """A black iron wood stove: pipe, top plate, a door with a window on the fire, short legs. The fire breathes half a step, two beats up and two down."""
    x, y = P['stove'], P['plate']
    T.box(x + 2, 0, x + 4, y - 1, 'nl_roof', 1.5)
    T.box(x + 4, 0, x + 4, y - 1, 'nl_roof', 4.0)
    T.box(x + 1, y - 2, x + 5, y - 1, 'nl_roof', 2.5)
    b = P['feet']
    T.box(x, y, x + 13, y, 'nl_roof', 5.0)
    T.box(x, y + 1, x + 13, b - 2, 'nl_roof', 1.0)
    T.box(x + 13, y + 1, x + 13, b - 2, 'nl_roof', 3.0)
    T.box(x + 1, b - 1, x + 2, b, 'nl_roof', 0.5)
    T.box(x + 11, b - 1, x + 12, b, 'nl_roof', 1.5)
    hot = 0.5 * round(math.sin(2 * math.pi * p / 16) * 1.2)
    a = y + 3
    T.box(x + 2, a, x + 10, a + 5, 'nl_roof', 3.0)
    for j, row in enumerate(['lmmnnml', 'mnoppnm', 'noqqqpn', 'mnopponm'[:7]]):
        for i, ch in enumerate(row):
            T.dot(x + 3 + i, a + 1 + j, 'nl_lamp', 'jklmnopqrs'.index(ch) + 1.0 + hot)


KETTLE = ['...kk....', '..k..k...', '..mlll...', '.mnllllk.', 'onmlllk.k', '.mllllk..', '.mlllkk..']


def kettle(T, P):
    T.sprite(KETTLE, P['stove'] + 5, P['plate'] - 1, {ch: ('nl_blue', i) for ch, i in zip('jklmno', (1, 3, 4.5, 6, 8, 9))}, flip=not P['face'])


def steam(im, P, p):
    """Sixteen overlapping puffs a loop from the spout, tall at frame 0, thin and low a third of the way through, tall again at the end: silver laid over the wall in even strengths."""
    x, y = P['spout']
    thick = np.zeros((N, N))
    for i in range(16):
        age = (p - 2 * i) % BEATS
        strong = 0.5 - 0.5 * math.cos(2 * math.pi * ((2 * i - 2) % BEATS) / BEATS)
        life = 7 + 7 * strong
        if age > life:
            continue
        cy, cx = y - 1.45 * age, x + P['lean'] * age + 1.3 * math.sin(age / 2.4 + 0.3)
        r = 1.0 + 0.16 * age
        thick = np.maximum(thick, (0.6 + 0.4 * strong) * (1 - age / (life + 1)) ** 0.6 * np.clip(1.7 - np.hypot(XX - cx, (YY - cy) * 0.75) / r, 0, 1))
    a = np.round(thick * 5) / 5 * 0.66
    if P['face']:
        a[(YY < 29) & (XX > 8)] = 0
    a[YY > y] = 0
    im[:] = im * (1 - a[..., None]) + np.array(rgb(pk.shade('nl_kitchen_fog', 8.5)), float) * a[..., None]


def window(T, P, p):
    """Two upright panes full of fog, the left one lighter; the fog's lumps drift 16 px a loop and repeat every 16."""
    x0, y0, x1, y1 = P['window']
    m = (x0 + x1) // 2
    v = vn(XX + p * 16.0 / BEATS, YY * 2.6 + 0.3 * XX, 8.0, 7, lap=2) * 0.75 + vn(XX + p * 16.0 / BEATS, YY * 2.2, 4.0, 3, lap=4) * 0.25
    fogged = 3.4 + 3.0 * ease((v - 0.2) / 0.6) + 1.6 * (YY - y0) / (y1 - y0)
    T.box(x0 - 1, y0 - 1, x1 + 1, y1 + 1, 'nl_wood', 5.5)
    glass = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1) & (XX != m)
    T.put(glass, 'nl_kitchen_fog', np.round(fogged - 1.4 * (XX > m)))
    a, b = P['far']                                        # a neighbour's window, soft in the fog
    T.step[b - 1:b + 3, a - 1:a + 3] += 1.0
    T.box(a, b, a + 1, b + 1, 'nl_lamp', 6.4)
    T.box(x0 - 2, y1 + 1, x1 + 2, y1 + 1, 'nl_wood', 7.0)
    T.box(m, y0, m, y1, 'nl_wood', 4.0)


SHADE = ['...jj...', '..kllk..', '.llmmml.', 'lmnnnnml', '.sttttr.', '...tt...']


def lamp(T, P):
    x, y = P['lamp']
    T.box(x, 0, x, y - 3, 'nl_roof', 1.0 if P['face'] else 0.5)
    T.sprite(SHADE, x - 3, y + 3, dict({ch: ('nl_red', s) for ch, s in zip('jklmn', (1, 3, 4.4, 5.4, 6.4))}, r=('nl_lamp', 8), s=('nl_lamp', 9), t=('nl_lamp', 10)))


def shelf(T, P):
    """A short shelf with cups in the colours of the houses."""
    x, y, cups = P['shelf']
    T.box(x, y, 63, y, 'nl_wood', 5.5)
    T.box(x, y + 1, 63, y + 1, 'nl_lamplit', 1.5)
    for q, name, s in cups:
        T.sprite(['CCC', 'CCCc', 'CCC'] if s > 0 else ['CC', 'CC'], q, y - 1, {'C': (name, abs(s)), 'c': (name, abs(s) - 1.5)})


CAT = ['.n..n.......', '.nnnn.mmmm..', 'nnnnnmlmlmm.', 'nlnlnmlmlmmm', '.pnnmmmmllll']


def cat(T, P):
    """A silver tabby asleep on its mat."""
    x, y = P['cat']
    T.box(x - 2, y + 1, x + 13, y + 1, 'nl_blue', 2.0)
    T.sprite(CAT, x, y, {'p': ('nl_skin', 7), **{ch: ('nl_roof', s) for ch, s in zip('lmn', (4.8, 6.8, 8.2))}})


def bench(T, P):
    y = P['seat']
    T.box(P['bench'], y, 63, y, 'nl_wood', 4.5)
    T.box(P['bench'], y + 1, 63, y + 2, 'nl_wood', 2.0)
    T.box(47, P['floor'], 56, y + 5, 'nl_wood', 0.8)       # a dark locker under the seat, so the spoons show
    for x in (P['bench'] + 1, 61):
        T.box(x, y + 3, x + 1, y + 5, 'nl_wood', 1.0)


# ---- the two versions

PLAN = {
    True: dict(face=False, wall=2.2, plain=0, rail=30, floor=44, lamp=(44, 13), glow=4.4, reach=17.0, pool=(33, 55), stove=0, plate=31, feet=47, spout=(14, 25), lean=0.15,
               window=(20, 9, 30, 24), far=(27, 18), shelf=(53, 24, [(54, 'nl_red', 6), (59, 'nl_white', 7)]), cat=(2, 54), bench=35, seat=46, band=52, drop=dict(fiddler=(), accordion=(), spoons=()), drop2=(),
               at=(21, 33, 49), ring=(25, 60, 5.5, 2.5)),
    False: dict(face=True, wall=2.2, plain=25, rail=36, floor=47, lamp=(46, 31), glow=3.6, reach=11.0, pool=(33, 57), stove=-2, plate=37, feet=50, spout=(3, 31), lean=0.22,
                window=(17, 28, 27, 38), far=(24, 33), shelf=(56, 26, [(57, 'nl_red', -6), (60, 'nl_white', -7)]), cat=(1, 56), bench=35, seat=49, band=54, drop=dict(fiddler=(10, 13, 17), accordion=(8, 13, 17), spoons=(13, 16, 17)), drop2=(5, 10),
                at=(21, 33, 49), ring=(24, 61, 5.5, 2.0)),
}


def dancers(T, P, p):
    """Two people on one ring, always opposite each other: four beats on the spot, four to swap places, four on the spot, four to swap back."""
    x, y, rx, ry = P['ring']
    turn = ease((p - 6.5) / 8) + ease((p - 22.5) / 8)
    rx = rx + 2.5 * math.sin(math.pi * (turn % 1.0))
    who = []
    for name, rows, head, a in (('woman', DRESS, WOMAN, 0.0), ('man', JEANS, MAN, 1.0)):
        u = math.pi * (a + turn)
        cx, cy = x - rx * math.cos(u), y + ry * math.sin(u)
        who.append((cy, cx, name, head + rows[(p + (name == 'man')) % 2], cx > x if abs(cx - x) > 0.5 else name == 'man'))
    for cy, cx, name, rows, flip in sorted(who, key=lambda w: w[0]):
        G = Tones()
        rows = squeeze(rows, P['drop2'])
        G.sprite(rows, int(round(cx)) - 5, int(round(cy)), INKS[name], flip=flip)
        rim(T, G, P['lamp'][0])


_STILL = {}


def still(art):
    """What never moves."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        wall(T, P)
        floor(T, P)
        shelf(T, P)
        lamp(T, P)
        bench(T, P)
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    window(T, P, p)
    stove(T, P, p)
    kettle(T, P)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, P, p)
    F = Tones()
    cat(F, P)
    for (name, draw), x in zip((('fiddler', fiddler), ('accordion', accordion), ('spoons', spoons)), P['at']):
        G = Tones()
        G.sprite(squeeze(draw(p), P['drop'][name]), x, P['band'], INKS[name])
        rim(F, G, P['lamp'][0])
    dancers(F, P, p)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'party')


if __name__ == '__main__':
    skies = {'kitchen wall': [(0, pk.shade('nl_lamplit', PLAN[False]['wall'])), (25, pk.shade('nl_lamplit', PLAN[False]['wall']))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
