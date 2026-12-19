"""calgary-footbridge: rubber rafts float under a red woven footbridge on a fast green river, with runners on the bank and towers behind, for the Alberta series on a 64x64 LED panel.

The picture. A warm, clear evening in Calgary with the sun low on the left. A long, low red tube of crossing bands spans the river from bank to bank, with no pier in the water; its top edge and its deck each lie on one row for their whole width and run into the leaves at both
ends. The bridge is an invention: red bands wound round a tube, the near halves bright and rising to the right, the far halves dark and rising to the left, with the green of the far bank in the gaps. Six plain, invented office towers stand behind, each with a gold edge toward
the sun. Below flows a jade river with level streaks and pale riffles, and at our feet a path runs along the near bank.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A yellow raft with three people and a lilac one with two float down half a lap apart. Each comes out from the leaves upstream, passes under the bridge through its shade, grows as it nears and leaves at the
right; it comes in again only after it has gone. Just below the bridge someone in the yellow raft waves. Two runners, and then a third, cross the other way on a lap of their own. The riffles slide down the river, the near ones faster.

Scale. A person is 1.7 m: 10.5 px on the path (6.2 px a metre), about 7 px on the near rafts' water (4.1) and 5 px at the bridge (3). So a raft of 4 m is 17 px near us and 11 to 13 px under the bridge, and the tube is about 5 m high.

The face. The bridge is lower and slimmer and the towers stand at the sides, so the clock has plain sky. Nothing at x 10-54 above row 28 changes. The clock is deep lake blue and the date canoe wine, the series' dark pair.

The ramps and small helpers come from the series' opener, moraine_lake_canoes.py. This design's own are tower, glass, wood, lattice, bridge, river, raft, drift, runners and bank."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'calgary-footbridge'
FRAMES, SPEED = 48, 200
META = {"title": "Calgary Crossing", "category": "creative",
        "description": "Rubber rafts float down a fast green river under a red woven footbridge in Calgary on a warm evening, as runners pass along the bank and the towers catch the last gold light. "
                       "#alberta #calgary #pixelart"}
# the series' dark pair, for pale skies: a clock in deep lake blue and a date in canoe wine
TEXT = ('#06264E', '#5A1030')
# the lowest step of the sky that may lie behind TEXT (4.55:1 or more)
SAFE = 1.9

# Ramps: shadow .. full light, 11 steps (0-10), the series' own, set by its opener.
pk.register_ramps({
    # clear evening, this design's own: strong blue (0-2), azure (3-4), light blue (5-6), cream (7-8), low gold (9-10)
    'ab_calgary_sky': pk.make_ramp(['#2E80DE', '#489CEE', '#70BAF8', '#A6D8FA', '#FCEED0', '#FFD88C']),
    # fast green river: deep teal (0-1), bottle green (2-4), jade (5-6), pale jade (7-8), broken water (9-10)
    'ab_river': pk.make_ramp(['#0A3250', '#0E5C6A', '#2A8A82', '#70B8A2', '#BCE2CC', '#FCFFF0']),
    # scree and river gravel: violet grey (0-2), taupe (3-5), sand grey (6-7), cream (8-10)
    'ab_scree': pk.make_ramp(['#3C406E', '#646490', '#988CA0', '#C6B0A6', '#E8D2B4', '#FFF2D6']),
    # poplar and river-valley wood: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'ab_poplar': pk.make_ramp(['#0A2E4C', '#105856', '#24844E', '#62B04C', '#B4D862', '#F4F8AC']),
    # prairie grass: teal shade (0-1), green (2-3), sage gold (4-5), straw gold (6-7), pale straw (8-10)
    'ab_grass': pk.make_ramp(['#16505C', '#347C54', '#82A654', '#CCC464', '#F4E08C', '#FFF8C8']),
    # city glass and concrete: deep blue (0-1), glass blue (2-4), blue grey (5-6), pale glass (7-8), cream (9-10)
    'ab_tower': pk.make_ramp(['#14205A', '#264488', '#4C74B0', '#86A6CE', '#C6D4E2', '#FFF0D8']),
    # badlands clay, buff: violet (0-1), mauve brown (2-3), tan (4-5), buff (6-7), cream (8-10)
    'ab_clay': pk.make_ramp(['#4A3A72', '#86608A', '#C8927E', '#EEC08A', '#FFE0AE', '#FFF6DA']),
    # white and cream paint, aprons, hulls: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'ab_white': pk.make_ramp(['#4C6AB4', '#8AA4DA', '#C4D0EC', '#F0EAE4', '#FFF6E0', '#FFFFFA']),
    # bright red: the canoes, a footbridge, a jacket: plum (0-1), deep red (2-3), red (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'ab_red': pk.make_ramp(['#400C3C', '#82103E', '#C61C38', '#F24436', '#FF8E6A', '#FFDCBE']),
    # orange: life jackets, tents, coals: wine (0-1), red (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'ab_orange': pk.make_ramp(['#4A1640', '#A02E3E', '#EC5E30', '#FF9440', '#FFC482', '#FFEED2']),
    # yellow: life jackets, raincoats, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'ab_yellow': pk.make_ramp(['#68304C', '#B86A3C', '#F0A834', '#FFD64A', '#FFEE96', '#FFFCDE']),
    # aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'ab_teal': pk.make_ramp(['#10325E', '#127088', '#22A8A4', '#60D6C2', '#B2F0DC', '#F4FEF0']),
    # blue cloth and denim: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'ab_denim': pk.make_ramp(['#101E58', '#22468C', '#3C74C0', '#70A8E2', '#B0D6F4', '#F2F8F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'ab_plum': pk.make_ramp(['#26145A', '#542C88', '#8A52B8', '#BC8CD8', '#E4C4EE', '#FCF2FA']),
    # brown fur, bark, hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'ab_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'ab_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # honey planks, paddles, gunwales: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    # lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'ab_lamp': pk.make_ramp(['#1A205C', '#5C2C68', '#BC524E', '#FF9A3E', '#FFD470', '#FFF8D8']),
})
FINE = ('ab_calgary_sky',)                                                       # ramps laid in quarter steps; the others in half steps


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


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='ab_calgary_sky'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def leaves(T, clumps, ramp='ab_poplar', light=0.0, seed=2):
    """A broadleaf crown, a poplar or a far grove: clumps of leaf (column, row, radius across, radius up) laid by hand, few, unlike, far ones first; each has a pale ragged top toward the sun and a dark foot."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.40 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = -0.6 * u - 0.8 * v + 0.6 * (vn(XX, YY, 1.9, seed + 20 + k) - 0.5)
        T.put(d < 1, ramp, whole(3.6 + light + np.select([own > 0.55, own > 0.05, own > -0.5], [3.4, 1.6, -0.2], -2.0), 1))


# ---- the city and the banks

def tower(T, x, wide, roof, foot, front, side, top='flat', bands=3):
    """One plain office tower. x: its left column; roof: its top row; front, side: (ramp, step) of the broad face and of the narrow face turned from the sun. The first column is the edge the low sun catches.
    top: flat, a slant falling to the right or the left, or a narrower upper part. Level floors every `bands` rows, one step darker; a few panes hold the sun."""
    side_from = x + wide - max(1, round(wide * 0.3))
    for c in range(x, x + wide):
        i = c - x
        high = roof + {'flat': 0, 'right': i // 2, 'left': (wide - 1 - i) // 2, 'step': 3 * (i < wide * 0.35), 'both': 2 * (i < 1 or i > wide - 3)}[top]
        for r in range(high, foot + 1):
            name, step = side if c >= side_from else front
            floor = (r - roof) % bands == bands - 1
            if i == 0 or (top == 'step' and i == math.ceil(wide * 0.35) and r < roof + 3):
                T.dot(c, r, 'ab_lamp', 8.6)
            else:
                T.dot(c, r, name, step + (0.9 if r == high else 0) - 0.9 * floor)


def glass(T, panes):
    """Panes that hold the evening sun: (column, row, long), level pieces one row high."""
    for x, y, long in panes:
        for i in range(long):
            T.dot(x + i, y, 'ab_lamp', 9.0 - 0.8 * i)


def wood(T, crest, foot):
    """The trees of the far bank, one calm mass behind the bridge: a ragged crest of hand-laid (column, row) points with a lit top row, darker below, so that the open gaps of the lattice all show the same green."""
    line = np.interp(XX, [c for c, _ in crest], [r for _, r in crest]) - 1.4 * (vn(XX, 0 * XX, 2.2, 5) - 0.5)
    deep = YY - line
    T.put((deep >= 0) & (YY <= foot), 'ab_poplar', whole(np.select([deep < 1, deep < 2.2], [6.4, 5.0], 3.8) + 0.7 * (vn(XX, YY, 3.0, 8) > 0.66), 1))


# ---- the bridge

def lattice(T, rows, turn, gap):
    """The helix: red bands wound round a tube, seen square from the side. Each band is a screw line, so it lies flat along the tube's top and bottom and slants between them. The near halves rise to the right, the far halves, darker, to the left.
    rows: (the first row, how many) inside the tube; turn: columns from its bottom to its top; gap: columns from band to band. The far set is the near set turned over about the panel's middle, so the pattern is even and the same from both ends."""
    top, high = rows
    for side, tones in ((1, (2.6, 2.6)), (-1, (6.6, 4.4))):
        for x in range(N):
            for k in range(-2 * N // gap, 2 * N // gap):
                t = (side * (x - (N - 1) / 2) + k * gap) / turn + 0.5
                if 0 <= t <= 1:
                    y = math.floor(high * (0.5 - 0.5 * math.cos(math.pi * t)) - 0.5)
                    for q, step in enumerate(tones):
                        if 0 <= y + q < high:
                            T.dot(x, top + y + q, 'ab_red', step)


def bridge(T, top, high, turn, gap):
    """The footbridge, level from edge to edge: two rows of top rim, the lattice, then the deck: a lit edge, a red beam and its dark underside."""
    lattice(T, (top + 2, high), turn, gap)
    deck = top + 2 + high
    for row, step in ((top, 8.0), (top + 1, 5.0), (deck, 7.0), (deck + 1, 4.6), (deck + 2, 1.4)):
        T.put(YY == row, 'ab_red', step)


# ---- the river

# riffles and streaks: (row below the far bank, first column, long, steps added); all on one level row each, and each row slides right at its own speed
def river(T, P, p):
    """The fast green river: clear jade, lighter far off, in level bands, darker in the bridge's shade. Level streaks and pale riffles slide down it, the near rows twice as fast as the far ones; each row comes round to itself once a loop."""
    top, foot = P['water']
    q = (YY - top) / (foot - top)
    s = np.interp(q, [0, 0.35, 1], P['tones']) + 1.1 * (vn(XX / 7.0, YY / 1.3, 1.0, 3) - 0.5)
    T.put((YY >= top) & (YY <= foot), 'ab_river', whole(s, 1))
    a, b = P['shade']
    on = (YY >= a) & (YY <= b) & ~((YY == a) & (vn(XX, 0 * XX, 3.0, 2) > 0.6)) & ~((YY == b) & (vn(XX, 0 * XX, 3.5, 4) > 0.5))
    T.put(on, 'ab_river', 2.2)
    for row, lap, pieces in P['riffles']:
        for x, long, step in pieces:
            for copy in range(0, 64, lap):
                for i in range(long):
                    c = int((x + copy + i + p * lap // BEATS) % 64)
                    under = a <= row <= b
                    end = 0.8 if i in (0, long - 1) else 0
                    if step > 8.4 and not under:
                        T.dot(c, row, 'ab_lamp', 8.6 - end)                # the low sun on a riffle
                    else:
                        T.dot(c, row, 'ab_river', step - 3.0 * under - end)


# ---- the rafts

# the people of a raft, sitting: h hair, s skin, z skin in shade, v life jacket, w its shaded side; big (near), mid (under the bridge) and far
SITTERS = {
    'big': {'sit': ['.hh', '.sh', '.vw', 'svw'], 'back': ['hh.', 'sh.', 'vww', 'vvs'], 'wave': ['s...', 's.hh', '.vsh', '..vw', '..vw'], 'wave2': ['s....', '.s.hh', '..vsh', '...vw', '...vw'], 'row': ['hh.', 'sh.', 'vvs', 'vws']},
    'mid': {'sit': ['hh', 'sh', 'vw'], 'back': ['hh', 'sh', 'vw'], 'row': ['hh', 'sh', 'vw']},
    'far': {'sit': ['h', 's', 'v'], 'back': ['h', 's', 'v'], 'row': ['h', 's', 'v']},
}
WAVE = (20, 26)                                                         # the poses of its own lap in which someone in the yellow raft waves, just out from under the bridge
# each raft: its rubber, its poses ahead on the lap, and its people: (share of the way along, pose, hair, skin, jacket)
RAFTS = (
    dict(ramp='ab_yellow', ahead=0, crew=((0.0, 'wave', ('ab_fur', 1.4), 7.6, 'ab_orange'), (0.5, 'back', ('ab_fur', 0.6), 3.4, 'ab_plum'), (1.0, 'row', ('ab_fur', 5.0), 8.4, 'ab_teal'))),
    dict(ramp='ab_plum', ahead=16, crew=((0.12, 'sit', ('ab_fur', 0.8), 5.4, 'ab_yellow'), (0.88, 'row', ('ab_fur', 2.6), 8.0, 'ab_orange'))),
)


def raft(T, x, y, long, look, u, shade=0.0):
    """A rubber raft on the water, its waterline on row y: the far tube and a dark floor behind, the people sitting on the floor, the near tube in front of their legs, both blunt ends turned up, and a dark waterline. long: 10 (far) to 17 px (near); u: the pose of its own lap."""
    ramp, big = look['ramp'], 'big' if long >= 14 else 'mid' if long >= 11 else 'far'
    body = 2 if big == 'big' else 1
    rim = y - body - 1
    for i in range(1, long - 1):
        T.dot(x + i, y, 'ab_river', 0.8)
        if 1 < i < long - 2:
            T.dot(x + i, rim - 1 - (big != 'far'), ramp, 6.0 - shade)     # the far tube
            T.dot(x + i, rim - 1, ramp, 1.4 - shade)                   # the floor, in shade
    for i in (1, 2, long - 3, long - 2):
        T.dot(x + i, rim - 1, ramp, (7.6 if i < 3 else 6.4) - shade)   # the blunt ends, where the tube comes round
    for at, pose, hair, skin, coat in look['crew']:
        if pose == 'wave':
            pose = ('wave', 'wave2')[u // 2 % 2] if big == 'big' and WAVE[0] <= u < WAVE[1] else 'sit'
        rows = SITTERS[big][pose]
        ink = dict(h=hair, s=('ab_skin', skin), v=(coat, 6.0), w=(coat, 4.2))
        wide = {'big': 3, 'mid': 2, 'far': 1}[big]                     # a waving arm reaches out to the left of the body's own columns
        T.sprite(rows, x + 2 + int(math.floor(at * (long - 7) + 0.5)) + wide - len(rows[0]), rim - 1, ink, light=-shade * 0.5)
    for i in range(long):                                              # the near tube: a lit top, a round side with its grab line, a shaded foot
        inside = 0 < i < long - 1
        if body == 1:
            T.dot(x + i, rim, ramp, 7.4 - shade)
            if inside:
                T.dot(x + i, rim + 1, ramp, 4.2 - shade)
        else:
            if inside:
                T.dot(x + i, rim, ramp, 8.2 - shade)
                T.dot(x + i, rim + 2, ramp, 3.4 - shade)
            T.dot(x + i, rim + 1, ramp, 5.8 - 1.0 * (i % 4 == 2) - shade)


def drift(art, p):
    """Where each raft is in pose p: (look, column, waterline, long, pose of its lap), the farther one first; None while it is out of the picture. One lap is one loop, half a lap between them."""
    P = PLAN[art]
    out = []
    for look in RAFTS:
        u = (p + P['start'] + look['ahead']) % BEATS
        pts = P['course']
        if u <= pts[-1][0]:
            x, y, long = (int(math.floor(np.interp(u, [q[0] for q in pts], [q[i] for q in pts]) + 0.5)) for i in (1, 2, 3))
            if x + long >= P['clear'] and x <= N - 3:                   # nothing while only a scrap would show
                out.append((look, x, y, long, u))
    return sorted(out, key=lambda q: q[2])


# ---- the runners

# four steps of a run to the left, 11 rows: h hair, s skin, z skin in shade, c top, d its shaded side, t shorts, q shorts in shade, u shoes, p a ponytail (the first runner's only)
RUN = (
    ['..hhh....', '..sshp...', '..ss.p...', '..cccd...', '.scccdz..', 's.cccd.z.', '...ttq...', '..tttqq..', '.ss...zz.', '.s.....zz', 'uu......u'],
    ['..hhh....', '..sshp...', '..ss..p..', '..cccd...', '..sccdz..', '..sscdz..', '...ttq...', '...ttqq..', '...ss.zz.', '...s...zu', '..uu.....'],
    ['..hhh....', '..sshp...', '..ss.p...', '..cccd...', '..zscd...', '.z.scs...', '...ttq...', '..qttq...', '.zzss....', '..z.s....', '..u.uu...'],
    ['..hhh....', '..sshp...', '..ss..p..', '..cccd...', '.zcccds..', 'z.cccd.s.', '...qtt...', '..qqttt..', '.zz..ss..', '..z...s..', '..u...uu.'],
)
# each runner: steps ahead in the run, columns from the first one, and looks
RUNNERS = (
    dict(at=0, step=0, h=('ab_fur', 2.4), p=('ab_fur', 3.0), s=('ab_skin', 8.2), z=('ab_skin', 6.0), c=('ab_white', 8.4), d=('ab_white', 4.6), t=('ab_plum', 3.4), q=('ab_plum', 2.0), u=('ab_orange', 5.0)),
    dict(at=14, step=2, h=('ab_fur', 0.4), s=('ab_skin', 4.4), z=('ab_skin', 2.8), c=('ab_yellow', 7.0), d=('ab_yellow', 4.4), t=('ab_denim', 2.2), q=('ab_denim', 1.0), u=('ab_white', 8.0)),
    dict(at=58, step=1, h=('ab_fur', 5.4), s=('ab_skin', 7.0), z=('ab_skin', 5.4), c=('ab_denim', 6.4), d=('ab_denim', 4.0), t=('ab_denim', 1.4), q=('ab_denim', 0.6), u=('ab_white', 8.0)),
)
ROUND = 96                                                              # the runners' lap in columns, 3 a pose: out at the left before in at the right


def runners(T, first, foot, p):
    for look in RUNNERS:
        x = (first + look['at'] - 3 * p + 16) % ROUND - 16
        for i in range(2, 9):                                          # the low sun's shadow on the path
            T.dot(x + i + 2, foot + (i > 6), 'ab_scree', 4.8)
        T.sprite(RUN[(p + look['step']) % 4], x, foot, look)


# ---- the near bank

def bank(T, rim, path, foot):
    """The near bank: a ragged rim of grass against the water, a level path of pale gravel, and grass below it."""
    edge = rim + 1.8 * (vn(XX, 0 * XX, 2.4, 11) - 0.5) + 1.2 * (_hash(XX, 0 * XX, 3) > 0.72) * -1
    T.put(YY >= edge, 'ab_grass', whole(np.where(YY - edge < 1, 5.4, 3.0) + 0.8 * (vn(XX, YY, 2.0, 4) > 0.6), 1))
    T.put((YY >= path) & (YY <= foot), 'ab_scree', whole(np.where(YY == path, 5.6, np.where(YY == foot, 5.0, 6.6)) + 0.6 * (vn(XX / 3, YY, 2.0, 6) > 0.66), 2))
    low = foot + 1 + (vn(XX, 0 * XX, 2.0, 14) > 0.62)
    T.put(YY >= low, 'ab_grass', whole(np.where(YY - low < 1, 5.0, 2.4) + 0.9 * (vn(XX, YY, 2.2, 9) > 0.62), 1))


PLAN = {
    True: dict(
        sky=[(0, 0.75), (4, 2.0), (9, 4.75), (16, 9.5)],
        towers=((11, 7, 9, 'ab_tower', 5.4, 3.4, 'flat', 3), (46, 8, 10, 'ab_clay', 6.0, 3.2, 'flat', 3), (27, 6, 8, 'ab_clay', 6.6, 3.6, 'step', 4), (19, 7, 2, 'ab_tower', 4.0, 2.4, 'left', 3), (34, 8, 4, 'ab_tower', 6.2, 3.8, 'both', 3), (54, 5, 6, 'ab_tower', 4.4, 2.6, 'right', 3)),
        glass=((21, 8, 2), (36, 10, 3), (49, 13, 2)),
        crest=((0, 10), (8, 14), (14, 15.5), (22, 15), (30, 16), (40, 15), (47, 16), (54, 14), (63, 10)),
        bridge=(17, 12, 32, 16), water=(35, 54), tones=(5.6, 5.0, 3.6), shade=(39, 42),
        riffles=((36, 32, ((3, 5, 7.0), (19, 3, 7.0))), (38, 32, ((11, 6, 7.0), (25, 3, 7.0))), (41, 32, ((6, 4, 6.6), (22, 6, 6.6))), (44, 32, ((2, 7, 7.0), (17, 4, 7.4))), (46, 64, ((9, 9, 7.0), (30, 5, 6.6), (48, 8, 6.6))),
                 (48, 64, ((0, 6, 6.2), (21, 10, 5.8), (43, 5, 6.0))), (50, 64, ((12, 8, 5.6), (34, 9, 5.6), (55, 5, 8.6)))),
        left=((0, 15, 5, 5), (3, 22, 4, 5), (-1, 28, 6, 5), (3, 34, 5, 4.5), (-1, 39, 5, 4)), right=((64, 14, 5, 5), (61, 21, 4, 5), (65, 27, 6, 5), (61, 32, 4.6, 4.5), (65, 37, 5, 4)),
        bank=(53, 56, 60), start=22, clear=14, course=((0, -4, 38, 10), (9, 12, 39, 11), (13, 20, 41, 13), (17, 29, 43, 15), (23, 45, 45, 17), (29, 66, 46, 17)), run=(8, 59)),
}
PLAN[False] = dict(
    PLAN[True],
    sky=[(0, 1.2), (4, 2.0), (14, 2.4), (22, 4.25), (27, 8.0), (30, 9.75)],
    towers=((0, 5, 14, 'ab_tower', 4.2, 2.6, 'right', 3), (4, 6, 20, 'ab_clay', 6.2, 3.4, 'flat', 3), (57, 7, 9, 'ab_tower', 5.8, 3.6, 'left', 3), (54, 5, 19, 'ab_clay', 6.0, 3.2, 'flat', 3)),
    glass=(), crest=((0, 21), (6, 24), (12, 27), (20, 28.5), (30, 27.5), (40, 28.5), (50, 27), (57, 24), (63, 20)),
    bridge=(29, 8, 24, 16), water=(42, 56), clear=15, shade=(45, 46),
    riffles=((43, 32, ((3, 5, 7.0), (19, 3, 7.0))), (45, 32, ((11, 4, 7.0), (25, 3, 7.0))), (47, 32, ((2, 7, 7.0), (17, 4, 7.4))), (50, 64, ((9, 9, 7.0), (30, 5, 8.6), (48, 8, 7.0))), (52, 64, ((0, 5, 8.6), (21, 10, 6.6), (43, 7, 6.6)))),
    left=((0, 29, 5, 4), (2, 34, 4, 4), (-1, 39, 5, 4), (2, 43, 4, 2.8)), right=((64, 28, 5, 4), (61, 33, 4, 4), (65, 38, 5, 4), (62, 42, 4, 2.6)),
    bank=(55, 58, 62), course=((0, -4, 45, 10), (9, 12, 46, 11), (13, 20, 47, 12), (17, 29, 48, 14), (23, 45, 49, 16), (29, 66, 49, 16)), run=(8, 62))


_STILL = {}


def still(art):
    """What never moves behind the water, and in front of it."""
    if art not in _STILL:
        P, T, F = PLAN[art], Tones(), Tones()
        sky(T, P['sky'])
        for x, wide, roof, ramp, a, b, top, bands in P['towers']:
            tower(T, x, wide, roof, P['water'][0], (ramp, a), (ramp, b), top, bands)
        glass(T, P['glass'])
        wood(T, P['crest'], P['water'][0])
        uncross(T)
        bridge(F, *P['bridge'])
        leaves(F, P['left'], seed=2)
        leaves(F, P['right'], light=-0.6, seed=12)
        bank(F, *P['bank'])
        _STILL[art] = T, F
    return _STILL[art]


def scene(art, p=0, only=None):
    """The painting of pose p: the still things behind, the water and the rafts, the bridge, leaves and bank in front of them, and the runners."""
    P, T = PLAN[art], Tones()
    back, front = still(art)
    T.names, T.name, T.step = list(back.names), back.name.copy(), back.step.copy()
    river(T, P, p)
    afloat = [(y > P['shade'][1], x, y, long, look, u) for look, x, y, long, u in drift(art, p)]
    for near in (False, True):                                         # a raft upstream goes behind the deck; once it is through, it is in front
        for past, x, y, long, look, u in afloat:
            if past == near:
                raft(T, x, y, long, look, u, 1.4 if P['shade'][0] < y <= P['shade'][1] + 1 else 0.0)
        if not near:
            for i, name in enumerate(front.names):
                T.put(front.name == i, name, front.step)
    runners(T, *P['run'], p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ab_calgary_sky', i / 10))) for t in TEXT for i in range(round(SAFE * 10), 101)) >= 4.55
    skies = {'evening': [(y, pk.shade('ab_calgary_sky', s)) for y, s in PLAN[False]['sky'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
