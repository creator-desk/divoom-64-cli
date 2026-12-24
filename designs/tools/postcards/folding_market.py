"""folding-market: a railway line runs through a market lane in Samut Songkhram; the awnings fold up like wings, the trays slide back, a small train creeps through with a hand's width to spare, and the whole market opens again behind it. Part of the Thailand series, for 11 April 2028, on a 64x64 LED panel.

The picture. We look down the lane from above, as if from an upper window over the rails. Two thin rails run up the middle over sleepers half under the dust, in cool violet shade. From both sides eight awnings in sky blue, pink, lime and mango lean toward them, each on a thin pole at its outer corner, with hot white light on the roofs of the town behind them. In front three people stand at three low trays: a woman with short grey hair and a lime apron at the greens, a man in a violet T-shirt at the chillies, a girl with a long black plait and an orange shirt at the limes. All three hold the near edge of their tray, and the trays stand right beside the rails.

Why this view. The joke is the width of a hand, so the gap, both sides of it and the front of the train must be seen in one look. From the side the train would hide half the market and the gap could not be seen at all.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Far up the lane the first awning is gathered toward its pole, then the next, one after another toward us; each sags in soft folds on the way and then hangs from its pole as a slim bundle, tied twice. The woman, the girl and the man walk backwards with their trays, both hands on the edge. As the girl's tray moves, one lime rolls off the heap and stays lying by the rail. She leaves it. Warm light runs down the rails, and the train follows: a teal railcar with a door in its middle, two round lamps low down and a calm driver behind the window at the left. It fills the gap from edge to edge and nobody moves: they look at it as one looks at a bus. Its front passes under us, then two long roofs with a folded gangway between them. Behind the last roof the awnings come down again. The lime lies where it lay, unharmed.

How the loop closes. The train is gone and every awning is down before the girl goes round behind her tray to its side by the rail, bends her knees, picks the lime up from above, stands and lays it on the heap. She walks back, the trays go out to the rails once more, and frame 0 finds the market as it was, with the same heap of limes. Nobody reaches toward the train at any time, and nobody is on the rails while it is in the picture.

The face. A big dark shade cloth hangs over the far part of the lane, nearest to the eye, tied at both corners; the clock and the date stand on it with the light text pair. It never moves. Everything the story turns on lies below it at the same size as on the art version: the nearest awnings, the trays, the people, the front of the train and the lime. There the lamps' light on the rails comes out from under the cloth first, for two poses, and then the train.

Facts, each from a page that was read. Wikipedia on the Maeklong Railway: a line of 1,000 mm gauge that ends at Samut Songkhram; four trains a day on this part; where it runs through the market, awnings and shop fronts are moved back from the rails whenever a train comes and are put back after it. The travel site thethailandlife.com: a bell warns the market, the train slows as it enters, and it passes close enough to be a danger to toes. The travel site worldtravelfamily.com: the trains pass eight times a day, counted both ways, and the market shifts back by one or two metres. Wikipedia on the State Railway of Thailand's ASR class: a railcar for this gauge is 2.7 m wide.

Sizes. The people are 18 px high, about 11 px to the metre. The train is 24 px wide at the row where the woman stands, 2.7 m at 9 px to the metre. The space between it and the trays is 1 px at the closest on either side, which is the width of a hand at that scale. The trays are 9 to 11 px long, a little under a metre. The rails are 10 px apart, a metre. The awnings reach 21 to 23 px, about 2 m.

Where it departs from them. The front of the train is 25 px high; from the side it would be taller than that beside the people, but it is seen from above, and any taller it would hide them. A lime is 3 px wide alone and 2 px in the heap, up to six times too large, and so are the chillies and leaves. An awning is drawn in here in three steps, faster than a hand could do it, and no hand is shown on it. The real market has far more stalls, people and wares. The colours of the train are ours, with no railway's mark; there is no writing and no number anywhere, and people, stalls and cloths copy nobody's.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'folding-market'
FRAMES, SPEED = 48, 200
META = {"title": "The Market That Folds", "category": "creative",
        "description": "A market lane in Samut Songkhram, Thailand, on a white bright morning, seen from above. The awnings fold up one after another like wings, the trays of limes, chillies and greens slide back off the rails, and a small train creeps through with a hand's width to spare. One lime has rolled off the heap. The train goes over it, the lime is still there, and the whole market opens again as if nothing had happened. "
                       "#thailand #market #train #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'th_lampwindow': pk.make_ramp(['#5A2A1E', '#A85A1E', '#EC9C2E', '#FFC858', '#FFE89E', '#FFFBE6']),
    'th_awningshade': pk.make_ramp(['#1A1430', '#3A2A46', '#6A4C5E', '#A6807A', '#DEBC9A', '#FDF0D0']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_moatwall': pk.make_ramp(['#42202E', '#7E4040', '#BC7452', '#E6AC74', '#FAD8A6', '#FFF6E0']),
    'th_mangoflesh': pk.make_ramp(['#8C3C10', '#D27412', '#F8A420', '#FFC842', '#FFE684', '#FFFAD8']),
    'th_yardnoon': pk.make_ramp(['#503C46', '#8A6C60', '#C09E80', '#E4CAA4', '#F8EACA', '#FFFDF0']),
    'th_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'th_tinshade': pk.make_ramp(['#142430', '#2E4650', '#587276', '#92A498', '#D2D4B4', '#FBF8E0']),
    'th_birdchilli': pk.make_ramp(['#4C0C20', '#96142A', '#DC2C2C', '#FA6844', '#FFB08A', '#FFECDA']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    # ---- carried over from earlier series, colours unchanged
    'th_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'th_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'th_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'th_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'th_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
})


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 2))[on]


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


# ---- the plan. The eye is above the lane and looks down along it: up the picture is farther off. One projection for the whole market
CX, EYE = 30.5, -60.0                                                         # the middle of the track, and the row to which its sides run together
HALF, TALL = 12.0, 25.0                                                       # half the train's width and its height, in pixels where the ground row is 60


def at(x, g, z=0.0):
    """Screen point of a place x px beside the track and z px up, on the ground row g (both measured where g is 60)."""
    s = (g - EYE) / (60 - EYE)
    return CX + x * s, g - z * s


def poly(pts):
    """The pixels whose centre lies inside a polygon."""
    on, j = np.zeros((N, N), bool), len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the lane
GAUGE = 5.2                                                                   # half the way between the two rails


def rail(side, y):
    """The column, not rounded, of the left (-1) or the right rail at row y. It lies a touch right of the middle, so that the two do not step in the same row."""
    return CX - .2 + side * GAUGE * (y - EYE) / (60 - EYE)


SLEEPERS = [round(EYE + 124 / (1 + .082 * n)) for n in range(13)]             # evenly laid, so they close up with the distance


def lane(T, p):
    """Trodden ground in cool shade that brightens where the cloths above it are folded, sleepers half under the dust, two thin rails, and the darker floor of the stalls."""
    s = (YY - EYE) / (60 - EYE)
    u = (XX - CX) / s
    grain = vn(XX / 3.0, YY / 1.6, 1.0, 3)
    rows, sun = zip(*sorted((c[1] - 4, (0, .9, 1, 1)[folded(p, t)]) for c, t in zip(CLOTHS, TURNS)))
    lit = np.interp(YY, rows, sun)
    T.put(YY >= 0, 'th_awningshade', whole(3.5 + 1.15 * lit + .25 * (grain > .62) - .25 * (grain < .3), 4))
    T.put(np.abs(u) > HALF + 2.0, 'th_awningshade', whole(2.4 + (.4 + 1.8 * lit) * np.clip((50 - YY) / 14, 0, 1) + .25 * (grain > .66), 4))
    for g in SLEEPERS:
        x0, y0 = at(-8.6, g)
        x1, _ = at(8.6, g)
        T.step[box(round(x0), g - (g > 30), round(x1), g)] -= 1.0
    glow = np.zeros((N, N), bool)
    gf = at_pose(FRONT, p)
    if gf is not None and gf < 64:                                            # the warm light of the two lamps on the ground ahead of the train
        far = (YY - gf) / 13
        glow = (far > 0) & (far < 1) & (np.abs(np.abs(u) - 6.5) < 3.2 + 2.2 * far)
        T.put(glow, 'th_yardnoon', whole(2.5 - .5 * far, 2))
    for side in (-1, 1):
        near = np.round(rail(side, YY))
        warm = glow & (XX == near)
        T.step[XX == near + 1] -= .5
        T.put(XX == near, 'th_railshine', 5.0)
        T.put(warm, 'th_lampwindow', 4.6)


# what lies in the stalls farther up: side, ground row, ramp, tone
WARES = ((-1, 14, 'th_orange', 3.6), (-1, 23, 'th_greens', 3.4), (-1, 32, 'th_cloth_white', 2.0), (1, 10, 'th_mangoflesh', 2.2), (1, 18, 'th_cloth_plum', 3.6), (1, 27, 'th_awninglime', 2.8))


ROOFS = {-1: ((-12, 6, 'th_yardnoon', 4.2, .3), (-3, 15, 'th_moatwall', 4.4, .22), (7, 27, 'th_yardnoon', 4.6, .16), (22, 40, 'th_tinshade', 5.4, .1)),
         1: ((-14, 2, 'th_moatwall', 4.6, .3), (-6, 13, 'th_tinshade', 5.6, .25), (4, 25, 'th_yardnoon', 4.6, .18), (19, 40, 'th_moatwall', 4.2, .14))}


def stalls(T, p):
    """The stalls farther up, each a low heap on a plank against the back, and beyond the poles the roofs of the town in the white sun."""
    s = (YY - EYE) / (60 - EYE)
    u = (XX - CX) / s
    for side, g, ramp, tone in WARES:
        x0, x1 = sorted((at(side * (HALF + 4.5), g)[0], at(side * 27, g)[0]))
        x0, x1 = round(x0), round(x1)
        hump = 3 * np.sin(np.pi * np.clip((XX - x0 + .5) / (x1 - x0 + 1), 0, 1)) ** .5 + .8 * (vn(XX / 1.6, 0 * YY, 1.0, g) - .5)
        on = (XX >= x0) & (XX <= x1) & (YY < g) & (YY >= np.round(g - hump))
        T.put(on, ramp, whole(tone + 1.2 * (vn(XX / 1.3, YY / 1.2, 1.0, g + 7) - .5) + .6 * (YY <= np.round(g - hump)), 2))
        T.put(box(x0, g, x1, g), 'th_raftwood', 4.4)
    for side in (-1, 1):
        out = (u * side > 30) & (YY < 34 + 3 * side)
        T.put(out, 'th_yardnoon', 4.4)
        for i, (y0, y1, ramp, tone, lean) in enumerate(ROOFS[side]):                          # each roof slopes toward the lane: a lit ridge, faint seams, a dark eave
            top = y0 + lean * (XX - CX) * side
            on = out & (YY >= np.round(top)) & (YY < np.round(top + y1 - y0))
            T.put(on, ramp, whole(tone + .5 * (np.mod(XX + 2 * i, 4) == 1) + .7 * (YY < np.round(top) + 1), 2))
            T.put(out & (YY == np.round(top + y1 - y0)), 'th_raftwood', 3.4)


# ---- the awnings: side, ground row of the front and the back edge, length of the cloth, how far beside the track its pole stands, ramp, tone
CLOTHS = ((-1, 25, 14, 22.5, 28.5, 'th_awningsky', 3.2), (1, 20, 9, 22, 28.5, 'th_awningpink', 4.2), (1, 30, 20, 22.5, 28.5, 'th_awninglime', 3.0), (-1, 36, 25, 22.5, 28.5, 'th_mangoflesh', 2.3),
          (-1, 47, 37, 21, 28.5, 'th_awninglime', 3.2), (1, 40, 30, 21, 29.0, 'th_mangoflesh', 2.5), (1, 49, 40, 22.5, 30.0, 'th_awningsky', 3.3), (-1, 57, 48, 23, 30.5, 'th_awningpink', 4.4))
# the poses at which each cloth takes its next step up, and its next step down again behind the train
TURNS = [[(1, 3, 4), (17, 19, 21)], [(1, 3, 5), (17, 19, 21)], [(2, 4, 5), (18, 20, 21)], [(2, 3, 5), (18, 19, 20)],
         [(3, 4, 5), (19, 20, 21)], [(5, 6, 7), (19, 20, 21)], [(6, 7, 9), (20, 21, 23)], [(4, 5, 7), (20, 21, 22)]]
VIEWS = ((1.0, -16, .8, 4), (.78, 0, 3.6, 6), (.46, 2, 2.8, 5))                  # down, and twice going up: how much of its length is spread, its slope in degrees, how deep it sags, its folds


BUNDLE = (2, 3, 3, 3, -2, 3, 3, 3, 2, -2, 2, 3, 2, 2)                             # a folded cloth from top to bottom: its width, below nought where it is tied


def folded(p, turns):
    """The view, 0 open to 3 folded, at pose p of what goes one way at the first three poses named and back at the other three."""
    return sum(p >= q for q in turns[0]) - sum(p >= q for q in turns[1])


def awning(T, cloth, v):
    """One cloth with the thin pole at its outer corner: spread and lit from above, or gathered toward the pole in sagging folds, or hanging from the pole as a slim bundle tied twice."""
    side, front, back, length, post, ramp, tone = cloth
    px, foot = at(side * post, front)
    px = max(0, min(N - 1, round(px)))
    T.put(box(px, round(at(0, front, 36)[1]), px, foot), 'th_raftwood', 2.6)
    if v == 3:
        top = round(at(0, front, 34)[1])
        for k, wide in enumerate(BUNDLE[:round(length * .62 * (front - EYE) / 120)]):
            out = px == 0 or side > 0                                         # it hangs on the lane's far side of its pole, or before it at the edge of the picture
            for i in range(abs(wide)):
                T.dot(px + (i if out else -i), top + k, ramp, tone - 1.8 if wide < 0 else tone + (.3 if i == 0 else -.5))
        return
    spread, slope, sag, folds = VIEWS[v]
    a = np.radians(slope)

    def edge(t, g):
        return at(side * (post - length * spread * np.cos(a) * t), g, 27 + length * spread * np.sin(a) * t - sag * np.sin(np.pi * t))
    on = np.zeros((N, N), bool)
    for i in range(folds):                                                    # fold by fold, in two close tones
        ts = np.linspace(i / folds, (i + 1) / folds, 3)
        part = poly([edge(t, front) for t in ts] + [edge(t, back) for t in ts[::-1]])
        T.put(part, ramp, tone + (.5 * i / folds if v == 0 else -.45 if i % 2 else .3))
        on |= part
    top, hem = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    if v == 0:
        T.put(top, ramp, tone + 1.0)                                          # the sun along its upper edge
        T.put(shifted(hem, 0, 1) & (np.mod(XX, 4) < 3), ramp, tone - 1.2)     # soft scallops
    else:
        T.put(top, ramp, tone + .8)
        T.put(shifted(hem, 0, 1) & (np.mod(XX, 5) < 3), ramp, tone - .8)
    T.put(hem, ramp, tone - .8)


# ---- the train: a plain teal railcar with a cream band and a second coach behind it; at which pose its front, and its tail, stands on which ground row
GONE = 130                                                                    # a ground row far under the picture
FRONT = {0: None, 7: 14, 8: 20, 9: 27, 10: 36, 11: 45, 12: 50, 13: 55, 14: 60, 15: 66, 16: 72, 17: 78, 18: 84, 19: 90, 20: 96, 21: GONE}
TAIL = {0: 0, 15: 21, 16: 29, 17: 37, 18: 45, 19: 53, 20: 62, 21: 71, 22: 81, 23: 92, 24: None}
VENTS = ((2.5, 4, .2), (7, 8.5, .2), (16, 17.5, .2), (20.5, 22, .2), (25, 26.5, .2))
DRIVER = ['.hhhhh.',
          '.hsssh.',
          '.seses.',
          '.sssss.',
          '..sss..',
          'ccccccc']


def train(T, p):
    gf, gt = at_pose(FRONT, p), at_pose(TAIL, p)
    if gf is None or gt is None:
        return
    top = lambda x, g: at(x, g, TALL)
    roof = poly([top(-HALF, gf), top(HALF, gf), top(HALF, gt), top(-HALF, gt)])
    if not roof.any():
        return
    # width of the roof at each row, from the ground row under it
    k = 60 - EYE
    g = (YY - TALL * EYE / k) / (1 - TALL / k)
    u = (XX - CX) / (HALF * (g - EYE) / k)
    T.put(roof, 'th_tinshade', whole(4.5 - 1.2 * np.abs(u) ** 3, 2))
    T.put(roof & (np.abs(u) > .9), 'th_cloth_teal', 2.6)
    run = 1 / (g - EYE) - 1 / (gt - EYE)                                      # how far along the train a row of the roof lies, from its tail
    T.step[roof & (np.mod(run * 5200, 9) < 1.2) & (np.abs(u) <= .9)] -= .6
    for a, b, wide in VENTS:
        vent = roof & (-run * 5200 > a) & (-run * 5200 < b) & (np.abs(u - .1) < wide)
        T.put(shifted(vent, 0, 1) & roof, 'th_tinshade', 3.4)
        T.put(vent, 'th_tinshade', 5.0)
    gap = roof & (-run * 5200 > 11) & (-run * 5200 < 13.5)
    T.put(gap, 'th_awningshade', 3.5)
    T.put(gap & (np.abs(u) < .42), 'th_tinshade', np.where(np.mod(YY, 2) < 1, 2.6, 3.4))     # the folded gangway between the coaches
    if gf >= GONE:
        return
    s = (gf - EYE) / k
    x0, x1 = round(CX - HALF * s), round(CX + HALF * s - .3)
    y1, y0 = round(gf), round(gf - TALL * s)
    w, h = x1 - x0 + 1, y1 - y0
    Y = lambda f: round(y1 - f * h)

    def pair(a, b, ya, yb, ramp, step):
        """A box a to b px in from the left side of the front, and its mirror image from the right side."""
        T.put(box(x0 + a, ya, x0 + b, yb) | box(x1 - b, ya, x1 - a, yb), ramp, step)
    T.put(box(x0, y0 + 3, x1, y1 - 2), 'th_cloth_teal', 3.4)
    for i, inset in enumerate((4, 2, 1)):                                     # the rounded edge of the roof
        T.put(box(x0 + inset, y0 + i, x1 - inset, y0 + i), 'th_cloth_teal', 4.0 if i == 0 else 3.4)
    door = 3 + (w % 2 == 0)                                                   # a narrow door in the middle, a window on each side of it
    side = 1 if w < 21 else 2
    pane = (w - 2 * side - 2 - door) // 2
    ya, yb = Y(.87), max(Y(.87) + 5, Y(.5))
    pair(side, side + pane - 1, ya, yb, 'th_denim', 4.0)
    pair(side + pane, side + pane, ya - 1, y1 - 3, 'th_cloth_teal', 2.0)
    m = x0 + side + pane + 1
    T.put(box(m, ya, m + door - 1, yb - 1), 'th_denim', 3.6)
    C = dict(h=('th_hair', .8), s=('th_skintan', 5.0), e=('th_hair', .2), c=('th_cloth_white', 3.4))
    a = side + max(0, (pane - 7) // 2)                                        # the driver, the same in every pose, behind the window at the left
    cutoff = max(0, 7 - pane)
    T.sprite([r[cutoff // 2:7 - (cutoff - cutoff // 2)] for r in DRIVER], x0 + a, yb, C)
    pair(0, side + pane - 1, yb + 2, yb + 3, 'th_yardnoon', 2.6)              # the cream band
    pair(1, w // 2, y1 - 3, y1 - 2, 'th_paint_red', 4.0)                      # the buffer beam with its coupling in the middle, and a wheel on each rail
    T.put(box(x0 + 1, y1 - 1, x1 - 1, y1), 'th_awningshade', 3.6)
    mid = (x0 + x1) // 2
    T.put(box(mid - (door == 3), y1 - 3, mid + 1, y1), 'th_awningshade', 1.4)
    for q in (-1, 1):
        r = round(rail(q, gf))
        T.put(box(r - 1, y1 - 1, r + 1, y1), 'th_awningshade', 2.0)
    ly = y1 - 4                                                               # two round lamps, low down and level
    if w >= 22:
        pair(side, side + 3, ly - 3, ly, 'th_lampwindow', 2.0)
        pair(side + 1, side + 2, ly - 3, ly, 'th_lampwindow', 4.4)
        pair(side, side + 3, ly - 2, ly - 1, 'th_lampwindow', 4.4)
        pair(side + 1, side + 2, ly - 2, ly - 1, 'th_lampwindow', 6.4)
    else:
        pair(side, side + 1, ly - 1, ly, 'th_lampwindow', 5.4)


# ---- the trays. L lit, G middle, g deep; w wood, W its lit edge; o legs
TRAYS = {
    'limes': ['...GL.GL...',
              '..LGGLGGL..',
              '.GLGGLGGLG.',
              'wGgGGgGGgGw',
              'wgGGgGGgGGw',
              'WWWWWWWWWWW',
              'wwwwwwwwwww',
              '.o.......o.'],
    'chillies': ['..gR..gR..',
                 '.qqRRqqRR.',
                 'wgRqqRgRqw',
                 'wqRRqqRRGw',
                 'WWWWWWWWWW',
                 'wwwwwwwwww',
                 '.o......o.',
                 '.o......o.'],
    'greens': ['.L..L..L.',
               'LGLLGLGLG',
               'wGgGLgGLw',
               'wgLGgLgGw',
               'WWWWWWWWW',
               'wwwwwwwww',
               '.o.....o.',
               '.o.....o.']}
GOODS = dict(G=('th_awninglime', 4.4), L=('th_awninglime', 6.4), g=('th_awninglime', 2.0), q=('th_birdchilli', 1.8), R=('th_birdchilli', 4.6), w=('th_raftwood', 4.4), W=('th_raftwood', 6.6), o=('th_raftwood', .8))
LEAVES = dict(GOODS, G=('th_greens', 4.0), L=('th_greens', 6.4), g=('th_greens', 2.4))


# ---- the three stallholders, drawn facing right. h hair, H its light, s skin, m mouth, n nose, e eye, c shirt, C lit, a apron, A lit, p trousers, q the far leg, f shoes, t the tie of the plait; S the hand, d the far one, k the sleeve, K the far sleeve
def ink(ramp, skin, hair, shirt, sleeve, trousers):
    return dict(s=(ramp, skin), d=(ramp, skin - 1.0), n=(ramp, skin + .4), m=(ramp, skin - .6), e=('th_hair', .2), h=hair, H=(hair[0], hair[1] + 1.0), c=shirt, C=(shirt[0], shirt[1] + .8), k=(shirt[0], sleeve), K=(shirt[0], sleeve - .8),
                S=(ramp, skin + .5), a=('th_awninglime', 4.6), A=('th_awninglime', 5.8), p=trousers, q=(trousers[0], trousers[1] - 1.0), f=('th_raftwood', 5.2), t=('th_awningpink', 5.0))


WHO = {'woman': ink('th_skintan', 5.6, ('th_hair', 8.8), ('th_cloth_white', 7.4), 5.2, ('th_cloth_plum', 3.6)),
       'man': ink('th_skinbrown', 5.4, ('th_hair', .8), ('th_parasolviolet', 5.6), 3.6, ('th_denim', 3.4)),
       'girl': ink('th_skinfair', 6.2, ('th_hair', .6), ('th_orange', 5.6), 3.4, ('th_denim', 4.6))}
HEAD = {'woman': ['..hhhh..',
                  '.hHHhhh.',
                  'hhhhsss.',
                  'hhhsses.',
                  '.hsssssn',
                  '..ssmms.',
                  '..ssss..'],
        'man': ['..hhhhh.',
                '.hhhhhh.',
                '.hhhsss.',
                '.hhsses.',
                '..sssssn',
                '..ssmms.',
                '..ssss..'],
        'girl': ['..hhhh..',
                 '.hhHhhh.',
                 '.hhhhss.',
                 '.hhsses.',
                 '.hhssssn',
                 '..ssmms.',
                 '..ssss..']}
TRUNK = {'woman': ['..cccC..', '..ccaA..', '...caA..', '...caA..', '...caA..', '...caA..', '...caA..', '...paA..'],
         'man': ['..cccC..', '..cccC..', '...ccC..', '...ccC..', '...ccC..', '...ccC..', '...ccC..', '...ppp..'],
         'girl': ['..cccC..', '..cccC..', '...ccC..', '...ccC..', '...ccC..', '...ccC..', '...ccC..', '...ppp..']}
LEGS = {'stand': ['...p.q..', '...p.q..', '...ffff.'],
        'step': ['..pp.q..', '..p...q.', '..ff..ff']}
SQUAT = ['..cccC...',                                                          # knees bent, both feet on the ground, leaning forward from the hips
         '.ccccC...',
         '.ccccc...',
         '.cccc....',
         'pppp.....',
         'pppppp...',
         '.pp.ppp..',
         '.pp..pp..',
         '..q..p...',
         '..ff.fff.']
BONE = 4.4                                                                    # upper arm and forearm of all three, in pixels
NEAR, FAR = ((1.4, .6), (4.6, 7.8)), ((4.8, .6), (6.2, 7.2))                  # shoulder and hand of both arms when a tray is held, from the left column and the first row of the trunk


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def arm(T, who, a, c, side, far=False, thumb=(1, -1), cuff=.5):
    """An arm from shoulder a to hand c: two bones, the elbow found, a sleeve in its own tone down to past the elbow (cuff: how far along the forearm), a bare wrist and a hand of two pixels."""
    C, b = WHO[who], elbow(a, c, BONE, side)
    m = (b[0] + (c[0] - b[0]) * cuff, b[1] + (c[1] - b[1]) * cuff)
    for x, y in stroke(m, c):
        T.dot(x, y, *C['d' if far else 'S'])
    for x, y in stroke(a, b) + stroke(b, m):
        T.dot(x, y, *C['K' if far else 'k'])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in ((0, 0), thumb):
        T.dot(x + i, y + j, *C['d' if far else 'S'])


def person(T, who, x, foot, way, legs, far, near, between=None):
    """Somebody whole, from the side: far arm, body, head, then what stands before them, then the near arm. The arms are pairs of points, from the left column and the first row of the trunk, of a figure that faces right."""
    C, flip, top = WHO[who], way < 0, foot - 10
    turn = lambda q: ((x + 7 - q[0]) if flip else (x + q[0]), top + q[1])
    arm(T, who, turn(far[0]), turn(far[1]), way, far=True, thumb=(way, 0))
    T.sprite(TRUNK[who] + LEGS[legs], x, foot, C, flip)
    T.sprite(HEAD[who], x, top - 1, C, flip)
    if who == 'girl':                                                         # the plait down her back
        T.sprite(['hh', 'h.', 'H.', 'h.', 't.'], x + 6 if flip else x, top + 3, C, flip)
    if between:
        between()
    arm(T, who, turn(near[0]), turn(near[1]), way, thumb=(way, 0), cuff=.3)


# who stands where: their column when the tray is back, how far they walk with it, the row of the feet, the way they face, the goods, the poses of the steps back and out again
STAND = {'woman': (0, 9, 58, 1, 'greens', [(1, 2, 3), (26, 26, 30)]), 'man': (53, -8, 45, -1, 'chillies', [(7, 9, 10), (22, 23, 27)]), 'girl': (56, -7, 61, -1, 'limes', [(4, 6, 8), (29, 31, 32)])}
LOST, BACK = 6, 28                                                            # when the lime drops, and when it is back on the heap
LIME = ((44, 59), (41, 61), (38, 62))
LIMEBALL = ['GLg', 'GGG', 'gGg']


def tray(T, who, x, whole_heap=True):
    """The tray of somebody at column x: its near edge lies under their hands."""
    foot, way, goods = STAND[who][2:5]
    rows = list(TRAYS[goods])
    if not whole_heap:                                                        # the heap without the lime on its top
        rows[0] = '......GL...'
    T.sprite(rows, x + 6 if way > 0 else x + 2 - len(rows[0]), foot + (2 if who == 'girl' else 3), LEAVES if goods == 'greens' else GOODS)


def holder(T, who, p):
    x0, walk, foot, way, goods, turns = STAND[who]
    v = folded(p, turns)
    x = round(x0 + walk * (1 - v / 3))
    heap = who != 'girl' or not LOST <= p < BACK
    if who == 'girl' and v == 3 and p in ERRAND:
        ERRAND[p](T, x)
        return
    person(T, who, x, foot, way, 'step' if v in (1, 2) else 'stand', FAR, NEAR, lambda: tray(T, who, x, heap))


# ---- the girl's errand once the train is gone: round behind the tray to its side by the rail, down for the lime, up again, and back
def going(T, x):
    person(T, 'girl', 50, 59, -1, 'step', ((4.0, .6), (6.0, 6.8)), ((1.4, .6), (1.8, 8.6)))
    tray(T, 'girl', x, False)


def coming(T, x):
    person(T, 'girl', 51, 59, 1, 'step', ((4.0, .6), (6.0, 6.8)), ((1.4, .6), (1.8, 8.6)))
    tray(T, 'girl', x)


def squat(T, x, lift):
    """She picks the lime up from above with one hand; the other lies on the edge of the tray."""
    tray(T, 'girl', x, False)
    c, foot = LIME[2], 62
    T.sprite(LIMEBALL, c[0], c[1] - lift, GOODS)
    arm(T, 'girl', (42.8, foot - 8.4), (39.6, foot - 2.6 - lift), -1, far=True, thumb=(-1, 0))
    T.sprite(SQUAT, 40, foot, WHO['girl'], True)
    T.sprite(HEAD['girl'], 39, foot - len(SQUAT), WHO['girl'], True)
    T.sprite(['hh', '.h', '.t'], 46, foot - 8, WHO['girl'], True)
    arm(T, 'girl', (45.6, foot - 8.4), (47.6, foot - 1.0), -1, thumb=(1, 0))


def laying(T, x):
    """Up again at the side of the tray: the lime goes back on the heap."""
    def before():
        tray(T, 'girl', x, False)
        T.sprite(LIMEBALL, 49, 57, GOODS)
    person(T, 'girl', 40, 61, 1, 'stand', ((4.0, .6), (6.9, 6.4)), ((2.6, .6), (9.2, 5.0)), before)


ERRAND = {24: going, 25: lambda T, x: squat(T, x, 0), 26: lambda T, x: squat(T, x, 2), 27: laying, 28: coming}


def lime(T, p):
    if LOST <= p < min(ERRAND) + 1:
        c = LIME[min(2, p - LOST)]
        T.sprite(LIMEBALL, c[0], c[1], GOODS)


# ---- the scene


def shade_cloth(T):
    """The face's quiet wall: the market's one big shade cloth, stretched high over the far part of the lane, nearest to the eye. Its hem sags a little and is tied at both corners."""
    s = np.interp(YY, (0, 12, 25, 28), (1.2, 1.8, 2.6, 3.0))
    hem = 26.5 + 2.6 * np.sin(np.pi * np.clip((XX - 7) / 50, 0, 1)) ** .7
    left, right = 8 + .06 * (26 - YY) - 2.2 * np.exp(-(26 - YY) / 4), 56 - .06 * (26 - YY) + 2.2 * np.exp(-(26 - YY) / 4)
    on = (YY < hem) & (XX >= np.minimum(np.round(left), 10)) & (XX <= np.maximum(np.round(right), 54))
    T.put(on, 'th_awningshade', whole(s, 4))
    T.step[on & (np.isin(XX, (12, 13)) | np.isin(XX, (50, 51)))] -= .25       # two seams, clear of the digits
    T.put(on & ~shifted(on, 0, -1), 'th_awningshade', 4.2)
    for a, b in (((5, 26), (0, 23)), ((58, 26), (63, 22))):
        for x, y in stroke(a, b):
            T.dot(x, y, 'th_raftwood', 3.0)


def scene(p, art):
    p %= BEATS
    T = Tones()
    lane(T, p)
    stalls(T, p)
    lime(T, p)
    train(T, p)
    for c, t in sorted(zip(CLOTHS, TURNS), key=lambda q: q[0][1]):
        awning(T, c, folded(p, t))
    if not art:
        shade_cloth(T)
    for who in ('man', 'woman', 'girl'):
        holder(T, who, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'folding market')


if __name__ == '__main__':
    walls = {'the shade cloth': [(y, pk.shade('th_awningshade', s)) for y, s in ((0, 1.2), (12, 1.8), (25, 2.6), (27, 2.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
